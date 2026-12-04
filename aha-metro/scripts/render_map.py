"""Render a paper map from local JSON with the bundled offline template."""
import argparse
import json
import os
import re
import stat
from pathlib import Path
from tempfile import NamedTemporaryFile
from urllib.parse import urlsplit


SLOT = re.compile(r'(<script\b(?=[^>]*\bid="map-data")(?=[^>]*\btype="application/json")[^>]*>).*?(</script>)', re.DOTALL)
KINDS = {"build", "inspire", "compare", "context", "parallel", "pending"}


def index(rows, name):
    result = {}
    for row in rows:
        key = row["id"]
        if not isinstance(key, str) or not key.strip() or key in result:
            raise ValueError(f"Each {name} entry needs a distinct ID")
        result[key] = row
    return result


def read_structure(pack):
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
    return (
        pack["seed"], set(lanes),
        {k: (n["year"], n["lane"], frozenset(n["sources"])) for k, n in nodes.items()},
        {k: (e["from"], e["to"], e["kind"], frozenset(e["sources"])) for k, e in edges.items()},
        {k: s["url"] for k, s in sources.items()},
        [(s.get("key"), s["target"], frozenset(s.get("sources", []))) for s in steps],
        frozenset(pack.get("outlook", {}).get("sources", [])),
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
        if target.exists():
            examples = (template, root / "examples" / "resnet.html", args.data)
            protected = any(path.exists() and target.samefile(path) for path in examples)
            in_package = any(parent.samefile(root) for parent in target.parents)
            if protected or (in_package and target.suffix.lower() not in {".htm", ".html"}):
                raise ValueError("Choose an output path outside the bundled files and the input JSON")
        data = json.loads(args.data.read_text(encoding="utf-8"))
        versions = [data[k] for k in ("zh", "en") if k in data] or [data]
        layouts = [read_structure(v) for v in versions]
        if len(layouts) == 2 and layouts[0] != layouts[1]:
            raise ValueError("The language versions differ in stations, connections, tour order, or sources")
        encoded = json.dumps(data, ensure_ascii=False).replace("<", r"\u003c")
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
