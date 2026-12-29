"""Offline checks for local Markdown links and heading anchors in a snapshot."""

import html
import posixpath
import re
from urllib.parse import unquote, urlsplit

# An inline destination or reference definition may contain a balanced pair of
# parentheses. Inline examples and formulae with the same shape aren't links.
LINK = re.compile(
    r'(?:\[[^\]\n]*\]\(\s*|^ {0,3}\[[^\]\n]+\]:[ \t]*)'
    r'(?:<([^>\n]+)>|((?:[^\s()<>]|\([^()\s]*\))+))', re.M
)
FENCE = re.compile(r"^ {0,3}(`{3,}|~{3,})")
HEADING = re.compile(r"^ {0,3}#{1,6}[ \t]+(.+?)\s*$", re.M)


def prose(markdown: str) -> str:
    """Strip fenced blocks, HTML comments, inline code and dollar-delimited math."""
    lines = []
    fence = None
    for line in markdown.splitlines():
        match = FENCE.match(line)
        if fence:
            if match and match[1].startswith(fence) and not line[match.end():].strip():
                fence = None
        elif match:
            fence = match[1]
        else:
            lines.append(line)
    body = re.sub(r"<!--.*?-->", "", "\n".join(lines), flags=re.S)
    body = re.sub(r"(`+)[^`\n]*?\1", "", body)
    body = re.sub(r"\$\$.*?\$\$", "", body, flags=re.S)
    return re.sub(r"(?<!\\)\$[^$\n]+?(?<!\\)\$", "", body)


def anchors(markdown: str) -> set[str]:
    """GitHub-style slugs for this notebook's ATX headings, including duplicates."""
    result = set(re.findall(r'<(?:a|span)\s+(?:name|id)=["\']([^"\']+)["\']', markdown))
    # Retain the text of inline code when building the slug.
    visible = prose(re.sub(r"(?<!`)`([^`\n]+)`(?!`)", r"\1", markdown))
    for title in HEADING.findall(visible):
        title = re.sub(r"\[([^]]+)\]\([^)]+\)", r"\1", title)
        title = re.sub(r"\s+#+$", "", title)
        base = re.sub(r"[^\w -]", "", html.unescape(title).lower()).replace(" ", "-")
        slug = base
        n = 0
        while slug in result:
            n += 1
            slug = f"{base}-{n}"
        result.add(slug)
    return result


def destinations(markdown: str) -> list[str]:
    return [html.unescape(a or b) for a, b in LINK.findall(prose(markdown))]


def check_links(files: dict[str, bytes], paths, pending=()) -> list[str]:
    """Check links in the requested files only. Never fetch linked resources."""
    errors = []
    headings = {}
    folders = {"/".join(name.split("/")[:i]) for name in files
               for i in range(1, name.count("/") + 1)}
    for path in sorted(paths):
        for target in destinations(files[path].decode()):
            try:
                link = urlsplit(target)
            except ValueError:
                errors.append(f"{path}: malformed target {target}")
                continue
            if link.scheme in {"http", "https", "mailto"}:
                continue
            name = unquote(link.path)
            dest = posixpath.normpath(posixpath.join(posixpath.dirname(path), name)) if name else path
            if link.scheme or link.netloc or dest.startswith(("/", "../")) or dest == "..":
                errors.append(f"{path}: use a relative repository link for {target}")
            elif dest in pending:
                continue
            elif dest not in files and dest not in folders:
                errors.append(f"{path}: missing {target}")
            elif link.fragment and dest.endswith(".md") and dest in files:
                if dest not in headings:
                    headings[dest] = anchors(files[dest].decode())
                if unquote(link.fragment) not in headings[dest]:
                    errors.append(f"{path}: missing anchor {target}")
    return errors
