"""Check the launch contracts, conditional proof graph and integration schedule."""

import argparse
from dataclasses import dataclass
from graphlib import CycleError, TopologicalSorter
from pathlib import Path
import re
import sys
from urllib.parse import unquote, urlsplit

if __package__:
    from .check_links import anchors, destinations
else:
    from check_links import anchors, destinations

ROOT = Path(__file__).resolve().parents[1]
PHASES = {
    f"P{n:02}": f"{n:02}-{name}"
    for n, name in enumerate(
        "foundations rings geometry physics absolute motives graded purity "
        "adelic descent reciprocity analytic transfer".split(), 1
    )
}
JOINS = {f"J.{name}" for name in "space physics cut transport norm transfer programme".split()}
PORT = r"(?:P\d\d|J)\.[a-z][a-z0-9-]*@[1-9]\d*"
TYPE = r"[A-Z][A-Za-z0-9]*"


@dataclass(frozen=True)
class Contract:
    name: str
    domain: str | None
    output: str
    imports: dict[str, str]

    @property
    def owner(self):
        return self.name.split("@")[0] if self.name.startswith("J.") else self.name[:3]


def parse_contracts(source):
    """The two contracts fences in INTERFACES.md are the single graph source."""
    blocks = re.findall(r"^```contracts\n(.*?)^```$", source, re.M | re.S)
    if len(blocks) != 2:
        raise ValueError("expected phase and join contracts blocks")
    graph = {}
    owners = set()
    for is_join, block in zip((False, True), blocks):
        for line in block.strip().splitlines():
            match = re.fullmatch(rf"({PORT}) : (?:({TYPE}) -> )?({TYPE}) \| (.+)", line)
            if not match:
                raise ValueError(f"invalid contract declaration {line!r}")
            name, domain, output, uses = match.groups()
            if name.startswith("J.") != is_join or (domain is None) != is_join:
                raise ValueError(f"{name} has wrong block or domain")
            imports = {}
            for item in [] if uses == "-" else uses.split(", "):
                entry = re.fullmatch(rf"({PORT}) : ({TYPE})", item)
                if not entry or entry[1] in imports:
                    raise ValueError(f"{name} invalid or repeated input {item!r}")
                imports[entry[1]] = entry[2]
            contract = Contract(name, domain, output, imports)
            if contract.owner in owners:
                raise ValueError(f"duplicate provider for {contract.owner}")
            owners.add(contract.owner)
            graph[name] = contract
    diff = owners ^ (PHASES.keys() | JOINS)
    if diff:
        raise ValueError(f"missing or unexpected providers {sorted(diff)}")
    return graph


def assumptions(graph):
    """Return all upstream declarations, including unresolved indirect premises."""
    for name, contract in graph.items():
        for dep, expected in contract.imports.items():
            if dep not in graph:
                raise ValueError(f"{name} unknown input {dep}")
            if graph[dep].output != expected:
                raise ValueError(f"{name} expects {dep} as {expected}, found {graph[dep].output}")
            if contract.owner in PHASES and graph[dep].owner in JOINS:
                raise ValueError(f"{name} cannot require integration join {dep}")
    try:
        order = TopologicalSorter({k: c.imports for k, c in graph.items()}).static_order()
        result = {}
        for name in order:
            direct = graph[name].imports
            result[name] = set(direct).union(*(result[dep] for dep in direct))
    except CycleError as error:
        raise ValueError("circular assumptions " + " -> ".join(error.args[1])) from None

    upstream = {graph[k].owner: {graph[d].owner for d in deps} for k, deps in result.items()}
    for phase in ("P06", "P07", "P08"):
        if upstream[phase] & {"P06", "P07", "P08"}:
            raise ValueError(f"{phase} must construct its cut independently")
    for owner in ("J.cut", "J.norm", "P12"):
        if "P13" in upstream[owner] or "J.transfer" in upstream[owner]:
            raise ValueError(f"{owner} must be independent of transfer")
    if upstream["P13"]:
        raise ValueError("P13 must not assume a programme output")
    required = {
        "J.cut": {"P06", "P07", "P08"},
        "J.norm": {"J.cut", "J.transport", "P12"},
        "J.transfer": {"J.norm", "P13"},
        "J.programme": (PHASES.keys() | JOINS) - {"J.programme"},
    }
    for owner, needed in required.items():
        if missing := needed - upstream[owner]:
            raise ValueError(f"{owner} missing upstream {sorted(missing)}")
    return result


def check_links(root, file, source):
    """Resolve local programme links using the notebook's Markdown conventions."""
    for link in destinations(source):
        url = urlsplit(link)
        if url.scheme in {"http", "https"} and url.netloc:
            continue
        target = (file.parent / unquote(url.path)).resolve() if url.path else file
        if url.scheme or url.netloc or not target.is_relative_to(root) or not target.is_file():
            raise ValueError(f"{file} broken local link {link!r}")
        if url.fragment and target.suffix == ".md":
            if unquote(url.fragment) not in anchors(target.read_text(encoding="utf-8")):
                raise ValueError(f"{file} missing section {link!r}")


def check_card(card, contract, graph):
    phase = contract.owner
    slug = PHASES[phase]
    if not card.startswith(f"# {phase} · ") or f"`research/phases/{slug}/astra/`" not in card:
        raise ValueError(f"{phase} wrong card identity or write scope")
    expected = {
        "Export": f"`{contract.name} : {contract.domain} -> {contract.output}`",
        "Assume": ", ".join(f"`{p} : {kind}`" for p, kind in contract.imports.items()) or "none",
        "Later joins": ", ".join(f"`{j}`" for j, v in graph.items()
                                 if v.owner in JOINS and contract.name in v.imports),
    }
    for field, value in expected.items():
        declarations = re.findall(rf"^\*\*{field}\*\* (.*)$", card, re.M)
        if declarations != [value]:
            raise ValueError(f"{phase} incompatible {field}, expected {value}")
    for field in ("Inputs", "Output", "Arrows and equivalence", "First question",
                  "Adapter", "Obstruction", "Composition"):
        if not re.search(rf"^\*\*{field}\.\*\* \S", card, re.M):
            raise ValueError(f"{phase} missing {field} field")
    for field, kind in (("Inputs", contract.domain), ("Output", contract.output)):
        if not re.search(rf"^\*\*{field}\.\*\* {kind}\b", card, re.M):
            raise ValueError(f"{phase} {field} must describe {kind}")


def check_joins(text, graph):
    """Each gated join needs its own typed comparison and failure test."""
    sections = re.split(r"^## ", text, flags=re.M)[1:]
    needed = {name for name, c in graph.items() if c.owner in JOINS}
    for section in sections:
        name, _, body = section.partition("\n")
        if name not in needed:
            raise ValueError(f"unknown or duplicate integration record {name}")
        needed.remove(name)
        if not body.strip().startswith(f"**{graph[name].output}.** ") or "\n**Test.** " not in body:
            raise ValueError(f"{name} incompatible output or missing integration test")
    if needed:
        raise ValueError(f"missing integration records {sorted(needed)}")


def projections(source, graph):
    """Resolve each conditional phase import to one documented output field."""
    expected = {(c.owner, dep): kind for c in graph.values() if c.owner in PHASES
                for dep, kind in c.imports.items()}
    fields = {}
    row = rf"^\| (P\d\d) \| `({PORT})` · `({TYPE})\.([a-z]\w*)` \| [^|]+ \|$"
    for phase, dep, kind, field in re.findall(row, source, re.M):
        key = phase, dep
        if expected.get(key) != kind or key in fields:
            raise ValueError(f"{phase} incompatible or repeated projection of {dep}")
        fields[key] = f"{kind}.{field}"
    if missing := expected.keys() - fields.keys():
        raise ValueError(f"missing input projections {sorted(missing)}")
    return fields


def check(root=ROOT):
    root = root.resolve()
    research = root / "research"
    phases = research / "phases"
    interface = research / "INTERFACES.md"
    index = phases / "README.md"
    joins = research / "contracts/joins.md"
    files = [interface, index, joins, research / "PROGRAMME.md", research / "BRIEF.md"]
    cards = {p: phases / slug / "README.md" for p, slug in PHASES.items()}
    if set(phases.glob("[0-9][0-9]-*/README.md")) != set(cards.values()):
        raise ValueError("missing or unexpected phase card")
    docs = {p: p.read_text(encoding="utf-8") for p in [*files, *cards.values()]}
    graph = parse_contracts(docs[interface])
    closure = assumptions(graph)
    projections(docs[interface], graph)
    check_joins(docs[joins], graph)
    definitions = set(re.findall(r"^\| (D\.\w+) \|", docs[interface], re.M))
    for file, text in docs.items():
        check_links(root, file, text)
        for ref in re.findall(r"\b(?:P\d\d|D\.[A-Z]\w*|J\.[a-z]+@\d+)\b", text):
            if ref not in PHASES and ref not in definitions and ref not in graph:
                raise ValueError(f"{file} unknown reference {ref}")

    for name, c in graph.items():
        if c.owner in JOINS:
            if docs[interface].count(f"- `{name}` — ") != 1:
                raise ValueError(f"{name} missing or duplicate comparison law")
            continue
        phase = c.owner
        slug = PHASES[phase]
        rows = [r for r in docs[index].splitlines() if r.startswith(f"| {phase} |")]
        if len(rows) != 1 or any(f"]({slug}/{s}README.md)" not in rows[0] for s in ("", "astra/")):
            raise ValueError(f"{phase} missing or misdirected card or ledger in phase index")
        check_card(docs[cards[phase]], c, graph)
    return graph, closure


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--assumptions", metavar="ID", help="show direct and inherited imports for a phase or join")
    args = parser.parse_args()
    try:
        graph, closure = check()
    except (ValueError, OSError) as exc:
        print(f"Contract check failed: {exc}", file=sys.stderr)
        return 1
    print(f"Checked {len(PHASES)} phase cards and {len(JOINS)} joins. No proof status inferred.")
    if args.assumptions is not None:
        key = next((k for k, c in graph.items() if args.assumptions in (k, c.owner)), None)
        if key is None:
            parser.error(f"unknown phase or join {args.assumptions!r}")
        direct = set(graph[key].imports)
        print(f"{key} conditional imports")
        print("Direct     ", ", ".join(sorted(direct)) or "none")
        print("Additional ", ", ".join(sorted(closure[key] - direct)) or "none")
        source = (ROOT / "research/INTERFACES.md").read_text(encoding="utf-8")
        fields = projections(source, graph)
        for node in sorted(closure[key] | {key}):
            phase = graph[node].owner
            if phase in PHASES:
                for dep in graph[node].imports:
                    print(f"  {phase} uses {fields[phase, dep]} from {dep}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
