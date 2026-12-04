"""Export the project's bilingual homepage to the two personal-site entry points."""

import argparse
import os
import re
import stat
from contextlib import ExitStack
from html import escape, unescape
from html.parser import HTMLParser
from pathlib import Path
from shutil import copy2
from tempfile import TemporaryDirectory
from urllib.parse import urljoin, urlsplit, urlunsplit


PROJECT = "https://infaaa.github.io/AhaMetro/"
MARKER = 'data-homepage-mirror="aha-metro"'
SPACE = " \t\n\r\f"
ATTR = re.compile(r"""(\s+)([^\s"'<>/=]+)(?:\s*=\s*(?:"[^"]*"|'[^']*'|[^\s>]+))?""")
LINK_ATTRIBUTES = {"href", "src", "poster", "xlink:href", "action", "formaction", "cite"}
META_IMAGES = {"og:image", "og:image:url", "og:image:secure_url", "twitter:image", "twitter:image:src"}


def project_url(value):
    if not value.strip(SPACE) or value.lstrip(SPACE).startswith(("#", "?")):
        return value
    parts = urlsplit(value)
    return value if parts.scheme or parts.netloc else urljoin(PROJECT, value)


def project_srcset(value):
    """Resolve candidate URLs and retain descriptors, including commas inside a URL."""
    pos, copied, result = 0, 0, []
    while pos < len(value):
        if value[pos] in SPACE + ",":
            pos += 1
            continue
        start = pos
        while pos < len(value) and value[pos] not in SPACE:
            pos += 1
        url = value[start:pos].rstrip(",")
        result.extend((value[copied:start], project_url(url)))
        copied = start + len(url)
        if copied == pos:
            # A comma ends the descriptor list unless it is inside parentheses.
            depth = 0
            while pos < len(value):
                char = value[pos]
                pos += 1
                if char == "(":
                    depth += 1
                elif char == ")" and depth:
                    depth -= 1
                elif char == "," and not depth:
                    break
    return "".join(result) + value[copied:]


def language_url(link, language, path=None):
    parts = urlsplit(link)
    fields = parts.query.split("&") if parts.query else []
    if any(field.partition("=")[0] == "lang" for field in fields):
        fields = ["lang=" + language if field.partition("=")[0] == "lang" else field for field in fields]
    else:
        fields.append("lang=" + language)
    return urlunsplit(parts._replace(path=parts.path if path is None else path, query="&".join(fields)))


def start_tag(raw, changes):
    """Patch selected attributes without reserializing SVG, scripts or surrounding HTML."""
    remaining = changes.copy()

    def change(match):
        key = match[2].lower()
        if key not in remaining:
            return match[0]
        value = remaining.pop(key)
        return "" if value is None else f'{match[1]}{match[2]}="{escape(value, quote=True)}"'

    result = ATTR.sub(change, raw)
    suffix = "/>" if result.endswith("/>") else ">"
    extra = "".join(f' {k}="{escape(v, quote=True)}"' for k, v in remaining.items() if v is not None)
    return result[:-len(suffix)] + extra + suffix


class Mirror(HTMLParser):
    def __init__(self, page, language):
        super().__init__(convert_charrefs=False)
        self.page = page
        self.language = language
        self.lines = [0] + [m.end() for m in re.finditer("\n", page)]
        self.pieces = []
        self.cursor = 0
        self.leaf = None
        self.configured = False

    def source_offset(self):
        line, col = self.getpos()
        return self.lines[line - 1] + col

    def replace(self, start, end, value):
        self.pieces.extend((self.page[self.cursor:start], value))
        self.cursor = end

    def handle_starttag(self, tag, attrs):
        if self.leaf:
            raise ValueError("data-zh translates plain text; put it on a leaf element")
        fields = dict(attrs)
        changes = {}
        if tag == "html":
            if ("data-homepage-mirror" in fields or "data-asset-base" not in fields
                    or fields.get("data-default-lang") != "en"):
                raise ValueError("Use the English project homepage with data-asset-base and data-default-lang")
            self.configured = True
            changes.update({"data-asset-base": PROJECT, "data-default-lang": self.language,
                            "lang": "zh-CN" if self.language == "zh" else "en", "data-homepage-mirror": "aha-metro"})

        for name, value in attrs:
            if not value:
                continue
            if name in LINK_ATTRIBUTES or (tag == "object" and name == "data"):
                changes[name] = project_url(value)
            elif name in {"srcset", "imagesrcset"}:
                changes[name] = project_srcset(value)
            elif tag == "meta" and name == "content" and (fields.get("property") or fields.get("name")) in META_IMAGES:
                changes[name] = project_url(value)

        if tag == "a" and "href" in fields:
            link = fields["href"]
            destination = fields.get("data-language")
            localized = ("lang" in fields or "hreflang" in fields or
                         bool({"note-zh-entry", "note-en-entry"}.intersection(fields.get("class", "").split())))
            paper_link = project_url(link).startswith(PROJECT + "maps/") and not localized
            if destination in {"en", "zh"} and link.startswith("?"):
                # Without JS the language links open the corresponding static document.
                path = "./" if destination == self.language else ("zh/" if destination == "zh" else "../")
                changes["href"] = language_url(link, destination, path)
                changes["aria-current"] = "true" if destination == self.language else None
            elif self.language == "zh" and (paper_link or ("data-choose" in fields and link.startswith("?"))):
                changes["href"] = project_url(language_url(link, "zh"))

        if self.language == "zh":
            if tag == "link" and fields.get("rel") == "canonical" and fields.get("data-href-zh"):
                changes["href"] = project_url(fields["data-href-zh"])
            for key, attr in (("aria", "aria-label"), ("alt", "alt"), ("content", "content"), ("title", "title")):
                if "data-" + key + "-zh" in fields:
                    changes["data-" + key + "-en"] = fields.get("data-" + key + "-en", fields.get(attr, ""))
                    changes[attr] = fields["data-" + key + "-zh"]
        changes = {k: v for k, v in changes.items() if fields.get(k) != v}
        raw, start = self.get_starttag_text(), self.source_offset()
        if self.language == "zh" and "data-zh" in fields:
            self.leaf = (tag, start, raw, fields, changes)
        elif changes:
            self.replace(start, start + len(raw), start_tag(raw, changes))

    def handle_endtag(self, tag):
        if self.leaf is None:
            return
        name, start, raw, fields, changes = self.leaf
        if name != tag:
            raise ValueError(f"Unclosed data-zh element <{name}>")
        end = self.source_offset()
        english = unescape(self.page[start + len(raw):end])
        changes["data-en"] = fields.get("data-en", english)
        self.replace(start, end, start_tag(raw, changes) + escape(fields["data-zh"], quote=False))
        self.leaf = None

    def render(self):
        self.feed(self.page)
        self.close()
        if not self.configured or self.leaf:
            raise ValueError("Incomplete project homepage")
        return "".join(self.pieces) + self.page[self.cursor:]


def export(source, output, check, replace_existing):
    if output.is_symlink() or (output / "zh").is_symlink():
        raise ValueError("The output directory and its zh directory must not be symbolic links")
    source = source.resolve(strict=True)
    page = source.read_text(encoding="utf-8")
    targets = {}
    for lang, target in (("en", output / "index.html"), ("zh", output / "zh" / "index.html")):
        if target.is_symlink() or target.resolve() == source:
            raise ValueError(f"Refusing to replace the source or a symbolic link: {target}")
        new = Mirror(page, lang).render().encode("utf-8")
        if target.exists():
            if not target.is_file() or target.samefile(source):
                raise ValueError(f"Refusing to overwrite {target}")
            old = target.read_bytes()
            if old == new:
                continue
            if not check and not replace_existing and MARKER.encode("ascii") not in old:
                raise ValueError(f"Existing file is not a generated mirror: {target}. Use --replace-existing to migrate it.")
        targets[target] = new
    if check and targets:
        raise ValueError("Mirrors missing or out of date: " + ", ".join(map(str, targets)))

    # Stage the pair on the destination filesystems. Back up an existing first page
    # so a failure committing the other page can restore the previous pair.
    with ExitStack() as cleanup:
        staged = []
        for target, content in targets.items():
            target.parent.mkdir(parents=True, exist_ok=True)
            folder = Path(cleanup.enter_context(TemporaryDirectory(dir=target.parent)))
            fresh = folder / "new"
            fresh.write_bytes(content)
            previous = None
            if target.exists():
                fresh.chmod(stat.S_IMODE(target.stat().st_mode) & 0o777)
                previous = folder / "previous"
                copy2(target, previous)
            staged.append((fresh, target, previous))
        with ExitStack() as undo:
            for fresh, target, previous in staged:
                os.replace(fresh, target)
                if previous is None:
                    undo.callback(target.unlink)
                else:
                    undo.callback(os.replace, previous, target)
            undo.pop_all()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("project_index", type=Path)
    parser.add_argument("output_directory", type=Path)
    parser.add_argument("--check", action="store_true", help="Check both mirrors without writing files")
    parser.add_argument("--replace-existing", action="store_true", help="Allow replacing existing non-generated index pages")
    args = parser.parse_args()
    try:
        export(args.project_index, args.output_directory, args.check, args.replace_existing)
    except (OSError, ValueError) as error:
        parser.exit(1, f"{parser.prog}: {error}\n")


if __name__ == "__main__":
    main()
