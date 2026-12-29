#!/usr/bin/env python3
"""Build the offline overview with fmd. See NOTICE.md for workflow attribution."""

import argparse
import hashlib
import re
import subprocess
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE = HERE / "overview.md"
EDITION = HERE / "overview.html"

STYLE = """
:root {
  color-scheme: light dark;
  --paper: #fcfaf4; --ink: #152f3d; --quiet: #4a606a; --hair: #b6c8c8;
  --link: #006c68; --wash: #e8f2ef; --accent: #984324;
  --sans: system-ui, sans-serif;
}
@media (prefers-color-scheme: dark) {
  :root {
    --paper: #10232c; --ink: #f0eee5; --quiet: #b8cacf; --hair: #46636d;
    --link: #88ded4; --wash: #16363d; --accent: #ffb695;
  }
}
* { box-sizing: border-box }
body {
  margin: 0; background: var(--paper); color: var(--ink);
  font: clamp(1.09rem, 1rem + 0.3vw, 1.27rem)/1.62 Georgia, Cambria, serif;
  overflow-wrap: anywhere;
}
main { max-width: 41rem; margin: auto; padding: 3.8rem 1.25rem 5rem }
header { border-top: 4px solid var(--link); margin-bottom: 2rem }
header p {
  margin: 1.1rem 0; text-transform: uppercase; letter-spacing: 0.11em;
  font: 650 0.76rem/1.6 var(--sans); color: var(--quiet);
}
h1, h2 { text-wrap: balance; break-after: avoid }
h1 { margin: 0.65rem 0 0; font: 500 clamp(2.4rem, 8vw, 4.1rem)/1.02 Georgia, serif;
     letter-spacing: -0.035em }
h2 { font-size: 1.48em; line-height: 1.15; margin: 2.4em 0 0.65em; color: var(--ink) }
p { margin: 0 0 1.1em; text-wrap: pretty; orphans: 3; widows: 3 }
header + p { font-size: 1.12em; line-height: 1.53 }
a { color: var(--link); text-underline-offset: 0.16em; text-decoration-thickness: 1px }
a:hover { color: var(--accent) }
a:focus-visible { outline: 2px solid var(--accent); outline-offset: 0.15rem }
blockquote {
  margin: 1.9em 0; padding: 1em 1.1em; background: var(--wash);
  border-left: 3px solid var(--link); font-size: 1.11em; line-height: 1.4;
  break-inside: avoid;
}
blockquote p { margin: 0 }
nav { font: 0.9rem/1.55 var(--sans); border-block: 1px solid var(--hair); padding: 0.9rem 0 }
nav ol { margin: 0; padding-left: 1.9rem; list-style: decimal-leading-zero }
nav li { margin: 0.14rem 0; padding-left: 0.28rem }
nav li::marker { color: var(--accent); font-variant-numeric: tabular-nums }
math { font-family: "STIX Two Math", "Cambria Math", "Latin Modern Math", math, serif }
math[display="block"] { display: block math; text-align: center; margin: 1.3em 0;
  overflow-x: auto; padding: 0.25em 0; font-size: 1.11em; break-inside: avoid }
footer { margin-top: 3rem; padding-top: 1rem; border-top: 1px solid var(--hair);
  font: 0.9rem var(--sans) }
@media (max-width: 28rem) {
  main { padding: 2.25rem 1rem 3rem }
  math[display="block"] { font-size: min(1.06em, 4.4vw) }
}
@media print {
  :root { --ink: #000; --paper: white; --link: #134a49; --quiet: #444; --wash: white }
  main { padding: 0; max-width: none }
  body { font-size: 11pt; line-height: 1.45 }
  nav, footer { display: none }
  h1 { font-size: 29pt }
  h2 { margin-top: 1.6em; font-size: 15pt }
  a { text-decoration: none }
}
"""


def render_markdown(source: str) -> str:
    """Keep the rendered article only. No font downloads or embedded font files."""
    try:
        process = subprocess.run(
            ["fmd", "render", "-", "--no-config", "--font", "serif", "--out", "-"],
            input=source, capture_output=True, encoding="utf-8", check=True,
        )
    except FileNotFoundError as error:
        raise ValueError("install fmd (tested with 0.4.2) to rebuild the overview") from error
    except subprocess.CalledProcessError as error:
        raise ValueError(f"fmd could not render the overview: {error.stderr.strip()}") from error
    match = re.search(r"<main\b[^>]*>(.*?)</main>", process.stdout, re.S)
    if not match:
        raise ValueError("fmd output has no article")
    return match[1].strip()


def build(source: str) -> str:
    article = render_markdown(source).replace("<mi>.</mi>", "<mo>.</mo>")
    header = re.match(r'<h1[^>]*>([^<]+)</h1>\s*<p><em>([^<]+)</em></p>', article)
    if not header:
        raise ValueError("start the overview with a title and an italic dateline")
    title, date = header.groups()
    introduction, divider, rest = article[header.end():].strip().partition("<h2 ")
    headings = re.findall(r'<h2 id="([^"]+)">([^<]+)</h2>', article)
    if not divider or len(headings) != article.count("<h2 "):
        raise ValueError("use plain second-level headings with unique anchors")
    contents = "\n".join(f'<li><a href="#{key}">{text}</a></li>' for key, text in headings)
    digest = hashlib.sha256(source.encode()).hexdigest()
    document = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8" />
<meta name="viewport" content="width=device-width, initial-scale=1" />
<meta name="source-sha256" content="{digest}" />
<title>{title}</title>
<style>{STYLE}</style>
</head>
<body>
<main id="start">
<header>
<p>{date}</p>
<h1>{title}</h1>
</header>
{introduction.rstrip()}
<nav aria-label="Contents">
<ol>
{contents}
</ol>
</nav>
{divider}{rest}
<footer><a href="#start">Back to the beginning</a></footer>
</main>
</body>
</html>
"""
    validate(source, document)
    return document


def validate(source: str, document: str) -> None:
    """Check the committed edition without requiring a Markdown executable."""
    try:
        root = ET.fromstring(document)
    except ET.ParseError as error:
        raise ValueError(f"malformed HTML or MathML: {error}") from error
    digest = hashlib.sha256(source.encode()).hexdigest()
    if root.find(f'head/meta[@name="source-sha256"][@content="{digest}"]') is None:
        raise ValueError("overview source changed, run python3 notes/render.py")
    if not source.startswith("# ") or root.findtext("head/title") != source.splitlines()[0][2:]:
        raise ValueError("overview title differs from its source")
    headings = root.findall("body/main/h2")
    if not headings or [node.text for node in headings] != re.findall(r"^## (.+)$", source, re.M):
        raise ValueError("overview headings differ from the source")
    menu = root.findall("body/main/nav/ol/li/a")
    if [(node.text, node.get("href")) for node in menu] != [
        (node.text, "#" + node.get("id", "")) for node in headings
    ]:
        raise ValueError("overview contents do not match the headings")
    ids = [node.get("id") for node in root.iter() if "id" in node.attrib]
    if len(set(ids)) != len(ids):
        raise ValueError("duplicate HTML anchor")
    for link in root.iter("a"):
        target = link.get("href", "")
        if target.startswith("#") and target[1:] not in ids:
            raise ValueError(f"missing destination {target}")
    if re.search(r'<(?:script|link|iframe|object|embed)\b|\bsrc\s*=|@import|url\s*\(', document, re.I):
        raise ValueError("overview must be self-contained")
    if re.search(r'<span\b[^>]*class="[^"]*\bmath\b', document):
        raise ValueError("unparsed formula")
    formulas = root.findall(".//{*}math")
    if "$" in "".join(root.find("body").itertext()):
        raise ValueError("unparsed formula delimiter")
    if len(formulas) != len(re.findall(r"\$\$.*?\$\$|\$[^$\n]+\$", source, re.S)):
        raise ValueError("formula count differs from the source")
    for formula in formulas:
        if formula.find(".//{*}merror") is not None or not any(
            node.tag.rsplit("}", 1)[-1] in {"mi", "mn", "mo"} for node in formula.iter()
        ):
            raise ValueError("invalid or empty MathML")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="compare without writing")
    args = parser.parse_args()
    try:
        result = build(SOURCE.read_text(encoding="utf-8"))
        if args.check:
            if EDITION.read_bytes() != result.encode():
                raise ValueError("stale edition, run python3 notes/render.py")
            print("notes/overview.html matches the source and renderer")
        else:
            EDITION.write_bytes(result.encode())
            print(f"Wrote notes/overview.html ({result.count('<math ')} formulae, offline)")
    except (OSError, ValueError) as error:
        print(f"render.py: {error}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
