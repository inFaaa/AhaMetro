"""Render a paper map from local JSON with the bundled offline template."""
import argparse
import json
import os
import re
import stat
from calendar import monthrange
from datetime import date
from pathlib import Path
from tempfile import NamedTemporaryFile
from urllib.parse import unquote, urlsplit


SLOT = re.compile(r'(<script\b(?=[^>]*\bid="map-data")(?=[^>]*\btype="application/json")[^>]*>).*?(</script>)', re.DOTALL)
KINDS = {"build", "inspire", "compare", "context", "parallel", "pending"}
PARTIAL_DATE = re.compile(r"([0-9]{4})(?:-([0-9]{2})(?:-([0-9]{2}))?)?")
FULL_DATE = re.compile(r"[0-9]{4}-[0-9]{2}-[0-9]{2}")
ARXIV_PATH = re.compile(r"/(?:abs|pdf|html)/(\d{4}\.\d{4,5}|[a-z.-]+/\d{7})(?:v\d+)?(?:\.pdf)?", re.I)


def index(rows, name):
    result = {}
    for row in rows:
        key = row["id"]
        if not isinstance(key, str) or not key.strip() or key in result:
            raise ValueError(f"Each {name} entry needs a distinct ID")
        result[key] = row
    return result


def last_possible_day(value, field, exact=False):
    parts = PARTIAL_DATE.fullmatch(value) if isinstance(value, str) else None
    if not parts or (exact and not parts[3]):
        shape = "YYYY-MM-DD" if exact else "YYYY, YYYY-MM, or YYYY-MM-DD"
        raise ValueError(f"{field} needs a date in {shape} format")
    year, month = int(parts[1]), int(parts[2] or 12)
    try:
        day = int(parts[3]) if parts[3] else monthrange(year, month)[1]
        return date(year, month, day)
    except ValueError:
        raise ValueError(f"{field} contains an invalid calendar date: {value}") from None


def available_by(value, cutoff, field):
    if last_possible_day(value, field) > cutoff:
        raise ValueError(f"{field} ({value}) is not known to be public by {cutoff}")
    return value


def dated_sources(refs, sources, cutoff, field):
    if not isinstance(refs, list) or not refs:
        raise ValueError(f"{field} needs at least one source ID")
    evidence = {}
    for ref in refs:
        if not isinstance(ref, str) or ref not in sources:
            raise ValueError(f"{field} refers to an unknown source: {ref!r}")
        source = sources[ref]
        url = urlsplit(source["url"])
        if not url.hostname or any(char.isspace() for char in url.netloc) or url.port == 0:
            raise ValueError(f"{field} needs a usable HTTP(S) source URL for {ref}")
        evidence[ref] = available_by(source.get("date"), cutoff, f"source {ref}.date")
    return frozenset(evidence.items())


def future_rows(rows, field):
    if not isinstance(rows, list) or not rows:
        raise ValueError(f"{field} needs at least one entry")
    return index(rows, field)


def require_text(row, field, name):
    if not isinstance(row.get(field), str) or not row[field].strip():
        raise ValueError(f"{name}.{field} needs nonempty text")


def horizon_date(steps):
    publication = None
    for step in steps:
        value = step.get("asOf")
        if step.get("key") == "horizon" and isinstance(value, str) and FULL_DATE.fullmatch(value):
            day = last_possible_day(value, "story.horizon.asOf", exact=True)
            if publication is not None and day != publication:
                raise ValueError("The horizon steps disagree on the first public date")
            publication = day
    return publication


def paper_keys(record):
    """Identify a work across passages, versioned arXiv links, and DOI links."""
    keys = set()
    title = record.get("title") or record.get("label")
    if isinstance(title, str):
        name = " ".join(re.findall(r"[^\W_]+", title.casefold()))
        if name:
            keys.add(("title", name))
    if not record.get("url"):
        return keys
    url = urlsplit(record["url"])
    host = (url.hostname or "").lower()
    path = unquote(url.path).rstrip("/")
    match = ARXIV_PATH.fullmatch(path) if host == "arxiv.org" or host.endswith(".arxiv.org") else None
    if match:
        keys.add(("arxiv", match[1].lower()))
    elif host in {"doi.org", "dx.doi.org"}:
        doi = path.casefold()
        keys.add(("doi", doi))
        prefix = "/10.48550/arxiv."
        if doi.startswith(prefix):
            keys.add(("arxiv", re.sub(r"v\d+$", "", doi[len(prefix):])))
    else:
        keys.add(("url", host, url.port, url.path, url.query))
    return keys


def reading_structure(pack, seed, sources, run_day):
    if "reading" not in pack:
        return None
    reading = pack["reading"]
    if not isinstance(reading, dict):
        raise ValueError("reading needs a publication date, a survey date, and an eras list")
    published = last_possible_day(reading.get("published"), "reading.published", exact=True)
    as_of = last_possible_day(reading.get("asOf"), "reading.asOf", exact=True)
    if published.year != seed["year"]:
        raise ValueError("reading.published must use the seed node's first public year")
    if not published <= as_of <= run_day:
        raise ValueError("reading.asOf must fall between first publication and today")

    story_dates = {"horizon": published.isoformat(), "today": as_of.isoformat()}
    for step in pack.get("story", []):
        expected = story_dates.get(step.get("key"))
        if expected is not None and "asOf" in step and step["asOf"] != expected:
            raise ValueError(f"story.{step['key']}.asOf must match the reading date {expected}")

    cutoffs = [as_of] if published.year == as_of.year else [published, as_of]
    eras = reading.get("eras")
    if not isinstance(eras, list) or len(eras) != len(cutoffs):
        raise ValueError("reading.eras needs both dates in order, or just the survey date for a same-year paper")
    seed_keys = paper_keys(seed)
    seed_aliases = set(seed_keys)
    for source in sources.values():
        keys = paper_keys(source)
        if source["id"] == seed["id"] or seed_keys & keys:
            seed_aliases.update(keys)
    layouts = []
    for era, cutoff in zip(eras, cutoffs):
        name = f"reading era {cutoff}"
        if not isinstance(era, dict) or era.get("date") != cutoff.isoformat():
            raise ValueError(f"Expected {name}")
        require_text(era, "context", name)
        context_refs = dated_sources(era.get("sources"), sources, cutoff, f"{name}.sources")
        previous_year = cutoff.year - 1
        recent_start = date.min
        if previous_year:
            day = min(cutoff.day, monthrange(previous_year, cutoff.month)[1])
            recent_start = date(previous_year, cutoff.month, day)
        if cutoff.year > published.year:
            context_dates = [first_possible_day(value) for _, value in context_refs]
            if not any(day > published and day >= recent_start for day in context_dates):
                raise ValueError(f"{name}.sources needs recent evidence from after the seed's publication")
        directions = {}
        used_works = set(seed_aliases)
        for kind in ("trend", "revival"):
            if kind not in era:
                continue
            direction = era[kind]
            field = f"{name}.{kind}"
            if not isinstance(direction, dict):
                raise ValueError(f"{field} needs a direction with a cited work")
            for key in ("title", "body", "work"):
                require_text(direction, key, field)
            status = direction.get("status")
            if status not in ("documented", "proposal"):
                raise ValueError(f"{field}.status must be documented or proposal")
            work = direction["work"]
            work_refs = dated_sources([work], sources, cutoff, f"{field}.work")
            refs = dated_sources(direction.get("sources"), sources, cutoff, f"{field}.sources")
            keys = paper_keys(sources[work])
            if used_works & keys:
                raise ValueError(f"{field}.work must be distinct from the seed and the other direction")
            used_works.update(keys)
            work_date = sources[work]["date"]
            if kind == "trend" and first_possible_day(work_date) < recent_start:
                raise ValueError(f"{field}.work must be public within the 12 months ending {cutoff}")
            if kind == "revival" and not 20 <= cutoff.year - int(work_date[:4]) <= 30:
                raise ValueError(f"{field}.work must date from 20 to 30 calendar years before {cutoff.year}")
            directions[kind] = status, work_refs, refs
        layouts.append((cutoff, context_refs, directions))
    return published, as_of, layouts


def climate_structure(climate, sources, horizon, run_day):
    if climate is None:
        return None, set()
    published = last_possible_day(climate["published"], "climate.published", exact=True)
    if published != horizon or published > run_day:
        raise ValueError("climate.published must match the first public date in story.horizon.asOf and be no later than today")
    years = climate["years"]
    if not isinstance(years, list):
        raise ValueError("climate.years needs a list of years")
    layouts, ids = {}, set()
    for entry in years:
        year = entry["year"]
        if type(year) is not int or not 1 <= year <= published.year or year in layouts:
            raise ValueError(f"Use distinct calendar years through the year of first publication: {year!r}")
        year_end = min(date(year, 12, 31), run_day)
        trends = {}
        for key, trend in future_rows(entry["trends"], f"climate year {year} trends").items():
            name = f"climate trend {key}"
            if key in ids:
                raise ValueError(f"{name} needs an ID distinct across years")
            ids.add(key)
            require_text(trend, "label", name)
            require_text(trend, "note", name)
            relation = trend["relation"]
            if relation not in {"documented", "plausible", "none"}:
                raise ValueError(f"{name} has an unknown relation: {relation!r}")
            signals = dated_sources(trend["signals"], sources, year_end, f"{name}.signals")
            days = [last_possible_day(value, ref) for ref, value in signals]
            if not any(day.year == year for day in days):
                raise ValueError(f"{name} needs a public signal from {year}")
            if relation != "none" and not any(day <= published for day in days):
                raise ValueError(f"{name} needs a signal already public at first publication")
            paper_refs = trend.get("paperSources", [])
            evidence = frozenset()
            if paper_refs != [] or relation == "documented":
                limit = run_day if relation == "none" else published
                evidence = dated_sources(paper_refs, sources, limit, f"{name}.paperSources")
            trends[key] = relation, signals, evidence
        layouts[year] = trends
    return (published, layouts), ids


def first_possible_day(value):
    # The source date has already passed full Gregorian validation in dated_sources.
    if len(value) == 4:
        value += "-01"
    if len(value) == 7:
        value += "-01"
    return last_possible_day(value, "result source date", exact=True)


def branch_trend(trend, sources, cutoff, publication, history_ids, branch_name):
    name = f"{branch_name}.trend"
    for field in ("id", "label", "mechanism"):
        require_text(trend, field, name)
    status = trend["status"]
    if status not in {"observed", "proposal"}:
        raise ValueError(f"{name} must be observed or proposal")
    evidence = dated_sources(trend["sources"], sources, cutoff, f"{name}.sources")
    if status == "observed" and not any(first_possible_day(value) > publication for _, value in evidence):
        raise ValueError(f"{name} needs a result source demonstrably published after the seed paper")
    history = trend.get("historyIds", [])
    if not isinstance(history, list) or any(not isinstance(ref, str) or ref not in history_ids for ref in history):
        raise ValueError(f"{name}.historyIds must list known climate trend IDs")
    return trend["id"], status, evidence, frozenset(history)


def problem_structure(problems, sources, run_day):
    if problems is None:
        return None
    items = problems["items"]
    if not isinstance(items, list):
        raise ValueError("problems.items needs a list of questions")
    layouts = {}
    station_names = {}
    for key, item in index(items, "field questions").items():
        name = f"field question {key}"
        require_text(item, "label", name)
        require_text(item, "origin", name)
        origin = dated_sources(item["sources"], sources, run_day, f"{name}.sources")
        steps = []
        previous = None
        for step_id, step in future_rows(item["steps"], f"{name}.steps").items():
            step_name = f"{name}, step {step_id}"
            when = last_possible_day(step["date"], f"{step_name}.date", exact=True)
            if when > run_day or (previous is not None and when < previous):
                raise ValueError(f"{step_name} needs an observation date in chronological order, no later than today")
            previous = when
            for field in ("keyword", "operation", "result", "remaining"):
                require_text(step, field, step_name)
            station = (when, step_id)
            keyword = step["keyword"].strip()
            if station_names.setdefault(station, keyword) != keyword:
                raise ValueError(f"Shared question station {step_id} on {when} has conflicting method names")
            status = step["status"]
            if status not in {"tested", "proposal", "unlinked"}:
                raise ValueError(f"{step_name} must be tested, proposal, or unlinked")
            evidence = dated_sources(step["sources"], sources, when, f"{step_name}.sources")
            steps.append((step_id, when, status, evidence))
        layouts[key] = origin, steps
    return layouts


def question_links(pack, questions, history_ids):
    """Check explicit transfers from a question station to the other two views."""
    transfers = (pack.get("problems") or {}).get("transfers", [])
    if not isinstance(transfers, list):
        raise ValueError("problems.transfers needs a list")
    available_steps = {
        when.isoformat() + "~" + step_id
        for _, steps in (questions or {}).values()
        for step_id, when, _, _ in steps
    }
    available_routes = {
        (stage["id"], branch["id"])
        for stage in pack.get("future", {}).get("snapshots", [])
        for branch in stage["branches"]
    }
    links = {}
    for transfer in transfers:
        key = transfer["step"]
        if key not in available_steps or key in links:
            raise ValueError(f"Unknown or repeated question station in a transfer: {key}")
        previous = transfer.get("historyIds", [])
        routes = transfer.get("routes", [])
        if not isinstance(previous, list) or not isinstance(routes, list):
            raise ValueError(f"Supply lists of annual terms and routes for {key}")
        branches = frozenset((route["snapshot"], route["branch"]) for route in routes)
        terms = frozenset(previous)
        if not terms <= history_ids or not branches <= available_routes:
            raise ValueError(f"Unknown annual term or route in transfer {key}")
        links[key] = terms, branches
    return links


def future_structure(pack, sources, seed_year, horizon, history_ids, run_day):
    if "future" not in pack:
        return None
    snapshots = future_rows(pack["future"]["snapshots"], "future.snapshots")
    publication = horizon
    if "publication" in snapshots:
        publication = last_possible_day(snapshots["publication"]["asOf"], "publication.asOf", exact=True)
        if horizon is not None and publication != horizon:
            raise ValueError("publication.asOf must match the first public date in story.horizon.asOf")
    cutoffs, layouts = {}, {}
    for key, snapshot in snapshots.items():
        name = f"snapshot {key}"
        cutoff = last_possible_day(snapshot["asOf"], f"{name}.asOf", exact=True)
        if cutoff > run_day:
            raise ValueError(f"{name}.asOf cannot be after today ({run_day})")
        if key not in {"publication", "today"} and key != cutoff.isoformat():
            raise ValueError(f"{name} ID must be publication, today, or its exact asOf date")
        cutoffs[key] = cutoff
        require_text(snapshot, "era", name)
        era_refs = dated_sources(snapshot["sources"], sources, cutoff, f"{name}.sources")
        branches = {}
        for branch_id, branch in future_rows(snapshot["branches"], f"{name}.branches").items():
            branch_name = f"{name}, branch {branch_id}"
            for field in ("bridge", "outcome", "condition", "test"):
                require_text(branch, field, branch_name)
            if "why" in branch:
                require_text(branch, "why", branch_name)
            paper = branch["paper"]
            require_text(paper, "label", f"{branch_name}.paper")
            paper_date = available_by(paper["date"], cutoff, f"{branch_name}.paper.date")
            paper_refs = dated_sources(paper["sources"], sources, cutoff, f"{branch_name}.paper.sources")
            refs = dated_sources(branch["sources"], sources, cutoff, f"{branch_name}.sources")
            trend = None
            if "trend" in branch:
                seed_date = publication or date(seed_year, 12, 31)
                trend = branch_trend(branch["trend"], sources, cutoff, seed_date, history_ids, branch_name)
            branches[branch_id] = paper_date, paper_refs, refs, trend
        layouts[key] = era_refs, branches

    today = cutoffs.get("today")
    if today is not None and publication is not None and today < publication:
        raise ValueError("today.asOf cannot be before the first public date")
    for key, cutoff in cutoffs.items():
        if key in {"publication", "today"}:
            continue
        # Without an exact publication date, only the seed's year is known.
        earliest = publication or date(seed_year, 12, 31)
        if cutoff < earliest or (today is not None and cutoff > today):
            raise ValueError(f"Custom observation {key} falls outside the known publication-to-today interval")
    return cutoffs, layouts


def read_structure(pack, run_day=None):
    if run_day is None:
        run_day = date.today()
    nodes, edges, lanes, sources = (index(pack[k], k) for k in ("nodes", "edges", "lanes", "sources"))
    if pack["seed"] not in nodes or nodes.keys() & edges.keys():
        raise ValueError("Use a valid seed and distinct IDs for stations and connections")
    for node in nodes.values():
        if node["lane"] not in lanes or type(node["year"]) is not int:
            raise ValueError(f"Invalid lane or year for {node['id']}")
    for edge in edges.values():
        if edge["from"] not in nodes or edge["to"] not in nodes or edge["from"] == edge["to"]:
            raise ValueError(f"Invalid endpoints for {edge['id']}")
        if edge["kind"] not in KINDS or edge["kind"] == "build" and not edge["sources"]:
            raise ValueError(f"Check the relationship and its evidence for {edge['id']}")
    for source in sources.values():
        url = urlsplit(source["url"])
        if url.scheme not in {"https", "http"} or not url.netloc or not source["where"].strip():
            raise ValueError(f"Provide a public source URL and passage for {source['id']}")
    steps = pack.get("story", [])
    for step in steps:
        if step["target"] not in nodes and step["target"] not in edges:
            raise ValueError(f"Unknown tour target {step['target']}")
    for item in [*nodes.values(), *edges.values(), *steps, pack.get("outlook", {})]:
        if set(item.get("sources", [])) - sources.keys():
            raise ValueError("A station, connection, or tour step refers to an unknown source")
    reading = reading_structure(pack, nodes[pack["seed"]], sources, run_day)
    horizon = None
    survey_day = run_day
    if reading:
        horizon, survey_day, _ = reading
    elif "future" in pack or pack.get("climate") is not None:
        horizon = horizon_date(steps)
    climate, history_ids = climate_structure(pack.get("climate"), sources, horizon, survey_day)
    questions = problem_structure(pack.get("problems"), sources, survey_day)
    future = future_structure(pack, sources, nodes[pack["seed"]]["year"], horizon, history_ids, survey_day)
    if reading and future and future[0].get("today", survey_day) != survey_day:
        raise ValueError("The today snapshot must match reading.asOf")
    return (
        pack["seed"], set(lanes),
        {k: (n["year"], n["lane"], frozenset(n["sources"])) for k, n in nodes.items()},
        {k: (e["from"], e["to"], e["kind"], frozenset(e["sources"])) for k, e in edges.items()},
        {k: s["url"] for k, s in sources.items()},
        [(s.get("key"), s["target"], frozenset(s.get("sources", []))) for s in steps],
        frozenset(pack.get("outlook", {}).get("sources", [])),
        future, climate, questions, question_links(pack, questions, history_ids), reading,
    )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("data", type=Path, help="JSON for a single map or two language versions")
    parser.add_argument("output", type=Path, help="A new HTML file in your project")
    args = parser.parse_args()
    root = Path(__file__).resolve().parents[1]
    template = root / "assets" / "lineage-map.html"
    try:
        target = args.output.resolve()
        in_package = any(parent.exists() and parent.samefile(root) for parent in target.parents)
        if in_package and target.suffix.lower() not in {".htm", ".html"}:
            raise ValueError("Choose an HTML output inside the skill directory")
        if target.exists():
            examples = (template, root / "examples" / "resnet.html", args.data)
            protected = any(path.exists() and target.samefile(path) for path in examples)
            if protected:
                raise ValueError("Choose an output path outside the bundled files and the input JSON")
        data = json.loads(args.data.read_text(encoding="utf-8"))
        versions = [data[k] for k in ("zh", "en") if k in data] or [data]
        run_day = date.today()
        layouts = [read_structure(v, run_day) for v in versions]
        if len(layouts) == 2 and layouts[0] != layouts[1]:
            raise ValueError("The language versions differ in stations, connections, tour order, sources, snapshots, climate, field questions, or reading eras")
        encoded = json.dumps(data, ensure_ascii=False, allow_nan=False).replace("<", r"\u003c")
        html, count = SLOT.subn(lambda m: m[1] + "\n" + encoded + "\n" + m[2], template.read_text(encoding="utf-8"))
        if count != 1:
            raise ValueError("The template must contain one map-data block")
        args.output.parent.mkdir(parents=True, exist_ok=True)
        if args.output.exists():
            mode = stat.S_IMODE(args.output.stat().st_mode) & 0o777
        else:
            mask = os.umask(0)
            os.umask(mask)
            mode = 0o666 & ~mask
        temp = None
        try:
            with NamedTemporaryFile(mode="w", encoding="utf-8", dir=args.output.parent, delete=False) as stream:
                temp = Path(stream.name)
                stream.write(html)
            temp.chmod(mode)
            temp.replace(args.output)
        finally:
            if temp is not None and temp.exists():
                temp.unlink()
    except (OSError, KeyError, ValueError, TypeError, AttributeError) as error:
        parser.exit(1, f"Cannot render this map: {error}\n")


if __name__ == "__main__":
    main()
