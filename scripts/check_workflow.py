"""Check the register, review evidence and links on one revision or exported snapshot."""

import argparse
import hashlib
import io
import re
import subprocess
import sys
import tarfile
from contextlib import contextmanager
from datetime import date
from graphlib import CycleError, TopologicalSorter
from pathlib import Path
from tempfile import TemporaryDirectory

ROOT = Path(__file__).resolve().parents[1]
if __package__ in (None, ""):
    sys.path.insert(0, str(ROOT))

from notes.render import validate as validate_edition
from scripts import check_contracts
from scripts.check_contracts import PHASES
from scripts.check_links import check_links, destinations

ARCHIVE_TREE = "0f3a941fd2226f0fb7861fcc17d277b4467fa588"  # 5e21c92:archive
REGISTER = "research/README.md"
INTERFACES = "research/INTERFACES.md"
TARGET_HEADER = "| ID | Claim or target | Scope and supplied inputs | Conditional imports | Status | Evidence |"
CLAIM_HEADER = "| ID | Claim | Scope and supplied inputs | Depends on | Status | Evidence |"
CARD = {phase: f"research/phases/{slug}/README.md" for phase, slug in PHASES.items()}
LEDGER = {phase: f"research/phases/{slug}/astra/README.md" for phase, slug in PHASES.items()}
REQUIRED = {
    "AGENTS.md", "README.md", "CLAUDE.md", "PLAN.md", REGISTER, "NOTICE.md",
    "LICENSE", "notes/formalisation.md", "notes/overview.md", "notes/overview.html",
}
# The central records can be checked during initial parallel setup. Only known
# neighbours can be pending. A misspelt or missing proof never qualifies.
MODULES = {
    *CARD.values(), *LEDGER.values(), INTERFACES, "research/BRIEF.md",
    "research/PROGRAMME.md", "research/phases/README.md", "research/contracts/joins.md",
    "scripts/check_contracts.py",
    "research/phases/13-transfer/astra/sources.md", "proposal/README.md",
    "proposal/Arithmetic-from-interference.pdf", "proposal/READING-GUIDE.md",
}


def git(*args: str) -> bytes:
    return subprocess.check_output(["git", *args], cwd=ROOT, stderr=subprocess.PIPE)


@contextmanager
def committed(revision: str):
    """Pin a commit once. Concurrent writes and commits never enter this export."""
    commit = git("rev-parse", "--verify", "--end-of-options", revision + "^{commit}").decode().strip()
    if git("rev-parse", f"{commit}:archive").decode().strip() != ARCHIVE_TREE:
        raise ValueError(f"{commit}: immutable archive tree changed since 5e21c92")
    data = git("archive", "--format=tar", commit, "--", ".", ":(exclude)archive")
    with TemporaryDirectory(prefix="aqm-check-") as directory, tarfile.open(
        fileobj=io.BytesIO(data)
    ) as archive:
        # Files only. Exports must never follow symlinks out of a snapshot.
        archive.extractall(directory, members=(m for m in archive if m.isfile()), filter="data")
        yield Path(directory), commit


def documents(root: Path) -> dict[str, bytes]:
    """Collect active records and file names. Skip historical and private trees."""
    files = {}
    for folder in ("", "notes", "research", "proposal", "scripts", "tests"):
        base = root / folder
        if not base.is_dir() or base.is_symlink():
            continue
        for path in base.rglob("*") if folder else base.iterdir():
            name = path.relative_to(root).as_posix()
            if any(part.startswith(".") or part == "__pycache__" for part in Path(name).parts):
                continue
            if path.is_symlink() or not path.is_file():
                continue
            active = not name.startswith("proposal/") or name == "proposal/README.md"
            files[name] = path.read_bytes() if active and path.suffix in {".md", ".html"} else b""
    return files


def tables(markdown: str):
    """Require the two register tables, with no free-floating or duplicate rows."""
    rows = {TARGET_HEADER: {}, CLAIM_HEADER: {}}
    seen = set()
    current = None
    separator = False
    for number, line in enumerate(markdown.splitlines(), start=1):
        if separator:
            if not re.fullmatch(r"\|(?:\s*:?-{3,}:?\s*\|){6}", line):
                raise ValueError(f"{REGISTER}:{number}: expected a six-column separator")
            separator = False
        elif line in rows:
            if line in seen:
                raise ValueError(f"{REGISTER}:{number}: repeated header")
            seen.add(line)
            current = rows[line]
            separator = True
        elif not line.lstrip().startswith("|"):
            current = None
        else:
            cells = [v.strip() for v in re.split(r"(?<!\\)\|", line.strip()[1:-1])]
            if current is None or not line.endswith("|") or len(cells) != 6 or not all(cells):
                raise ValueError(f"{REGISTER}:{number}: malformed or detached row")
            label = cells[0]
            if label in current:
                raise ValueError(f"duplicate register ID {label}")
            current[label] = cells[1:]
    if separator or seen != rows.keys():
        raise ValueError(f"{REGISTER}: missing target or claim table")
    return rows[TARGET_HEADER], rows[CLAIM_HEADER]


def check_targets(targets: dict, files: dict[str, bytes]) -> None:
    if list(targets) != list(PHASES):
        raise ValueError(f"{REGISTER}: list P01 through P13 exactly once in order")
    imports = {}
    if INTERFACES in files:
        graph = check_contracts.parse_contracts(files[INTERFACES].decode())
        imports = {c.owner: c.imports for c in graph.values()}
    for phase, (_, _, upstream, status, evidence) in targets.items():
        if status != "Open":
            raise ValueError(f"{phase}: target status must remain Open until formal closure")
        expected = [p.removeprefix("research/") for p in (CARD[phase], LEDGER[phase])]
        if destinations(evidence) != expected:
            raise ValueError(f"{phase}: expected its own card and Astra ledger")
        if phase in imports:
            actual = ", ".join(f"`{name}`" for name in imports[phase]) or "—"
            if upstream != actual:
                raise ValueError(f"{phase}: conditional imports differ from {INTERFACES}, expected {actual}")
        if LEDGER[phase] in files:
            first = files[LEDGER[phase]].decode().split("\n", 1)[0]
            if not re.search(rf"\b{phase}\b", first):
                raise ValueError(f"{phase}: wrong or empty ledger heading")


def check_review(label: str, statement: str, scope: str, deps: str, location: str,
                 report: str, files: dict[str, bytes], commit: str | None) -> None:
    """Check a verdict's evidence, never its mathematical validity or authorship."""
    fields = {}
    for key, value in re.findall(r"^- (.+?) · (.+)$", files[report].decode(), re.M):
        if key in fields:
            raise ValueError(f"{label}: repeated review field {key}")
        fields[key] = value.strip()
    for key in ("Author model", "Reviewer model", "Signed", "Date", "Reviewed commit"):
        if not fields.get(key) or fields[key].startswith("<"):
            raise ValueError(f"{label}: missing {key} in {report}")
    proof = location.partition("#")[0]
    expected = {
        "Claim ID": label, "Claim": statement, "Proof location": location,
        "Verdict": "Accept", "Scope": scope, "Depends on": deps,
        "Proof SHA-256": hashlib.sha256(files[proof]).hexdigest(),
    }
    for key, value in expected.items():
        if fields.get(key) != value:
            raise ValueError(f"{label}: mismatched {key} in {report}")
    if date.fromisoformat(fields["Date"]).isoformat() != fields["Date"]:
        raise ValueError(f"{label}: invalid review date")
    author, reviewer = (re.sub(r"[^a-z0-9]", "", fields[k].lower())
                        for k in ("Author model", "Reviewer model"))
    if "astra" not in author or "astra" in reviewer or reviewer in {"", "gpt63"}:
        raise ValueError(f"{label}: independent review requires a different model from Astra")
    pin = fields["Reviewed commit"]
    if not re.fullmatch(r"[a-f0-9]{40}", pin):
        raise ValueError(f"{label}: expected full reviewed commit ID")
    if commit:
        try:
            git("merge-base", "--is-ancestor", pin, commit)
            if git("show", f"{pin}:{proof}") != files[proof]:
                raise ValueError(f"{label}: proof differs from {pin}")
        except subprocess.CalledProcessError:
            raise ValueError(f"{label}: cannot verify {proof} at ancestor {pin}") from None


def check_claims(claims: dict, files: dict[str, bytes], commit=None) -> None:
    graph = {}
    for label, (statement, scope, deps, status, evidence) in claims.items():
        phase = label[:3]
        if phase not in PHASES or not re.fullmatch(r"P\d\d\.[1-9]\d*", label):
            raise ValueError(f"invalid claim ID {label}")
        if status not in {"Open", "Proposed", "Reviewed"}:
            raise ValueError(f"{label}: unknown status {status}")
        if not re.search(rf"\b{re.escape(label)}\b", files.get(LEDGER[phase], b"").decode()):
            raise ValueError(f"{label}: absent from owning ledger")
        inputs = [] if deps == "none" else [dep.strip() for dep in deps.split(",")]
        if len(set(inputs)) != len(inputs):
            raise ValueError(f"{label}: duplicate dependency")
        for dep in inputs:
            if dep not in claims:
                raise ValueError(f"{label}: unknown dependency {dep}")
            if status == "Reviewed" and claims[dep][3] != "Reviewed":
                raise ValueError(f"{label}: unreviewed theorem dependency {dep}")
        graph[label] = inputs
        if status == "Open":
            continue
        base = f"phases/{PHASES[phase]}/"
        proofs = re.findall(r"\[proof\]\(([^)#]+#[^\s)]+)\)", evidence)
        if len(proofs) != 1 or not proofs[0].startswith(base + "astra/"):
            raise ValueError(f"{label}: link one phase proof including its section")
        location = "research/" + proofs[0]
        proof = location.partition("#")[0]
        if proof not in files or not re.search(rf"\b{re.escape(label)}\b", files[proof].decode()):
            raise ValueError(f"{label}: missing proof or claim ID in {proof}")
        if status == "Reviewed":
            reports = re.findall(r"\[review\]\(([^)#]+)\)", evidence)
            if len(reports) != 1 or not reports[0].startswith(base + "reviews/"):
                raise ValueError(f"{label}: link one independent review")
            report = "research/" + reports[0]
            if report not in files:
                raise ValueError(f"{label}: missing review {report}")
            check_review(label, statement, scope, deps, location, report, files, commit)
    try:
        TopologicalSorter(graph).prepare()
    except CycleError as error:
        raise ValueError("circular proof dependencies: " + " -> ".join(error.args[1])) from None


def check_programme(root: Path, commit: str | None) -> None:
    # A revision can predate today's required contract fields. Use its own
    # checker in the trusted Git export. A directory passed by --snapshot is
    # data only, so never import or execute a script supplied by that directory.
    if not commit:
        check_contracts.check(root)
        return
    result = subprocess.run(
        [sys.executable, "-B", "scripts/check_contracts.py"],
        cwd=root, capture_output=True, encoding="utf-8",
    )
    if result.returncode:
        raise ValueError(f"{commit}: {result.stderr.strip() or result.stdout.strip()}")


def check(root: Path, *, commit=None, complete=False, index=False) -> str:
    files = documents(root)
    if missing := REQUIRED - files.keys():
        raise ValueError(f"missing core records {sorted(missing)}")
    pending = MODULES - files.keys()
    if pending and complete:
        raise ValueError(f"missing programme modules {sorted(pending)}")
    if files["CLAUDE.md"].strip() != b"@AGENTS.md":
        raise ValueError("CLAUDE.md must refer to the common instructions")
    for path in (REGISTER, "AGENTS.md", "README.md"):
        if not any(d.endswith("PLAN.md#current-handoff") for d in destinations(files[path].decode())):
            raise ValueError(f"{path}: missing link to current handoff")
    targets, claims = tables(files[REGISTER].decode())
    check_targets(targets, files)
    check_claims(claims, files, commit)
    validate_edition(files["notes/overview.md"].decode(), files["notes/overview.html"].decode())
    docs = [name for name in files if name.endswith(".md") and
            (not name.startswith("proposal/") or name == "proposal/README.md")]
    if errors := check_links(files, docs, pending):
        raise ValueError("\n".join(errors))
    if not pending:
        check_programme(root, commit)
    counts = ", ".join(f"{sum(row[3] == status for row in claims.values())} {status}"
                       for status in ("Open", "Proposed", "Reviewed"))
    lines = [
        f"{commit or root}: {len(targets)} targets, {len(claims)} indexed claims "
        f"({counts}), {len(docs)} Markdown documents. Overview checked.",
        f"Pending modules: {sorted(pending)}" if pending else "All cards, ledgers and contracts present.",
    ]
    if not commit:
        lines.append("Directory snapshot only. Git history and archive identity not checked.")
    if index:
        lines.append("Local IDs mentioned by each ledger. No verdict inferred.")
        for phase, path in LEDGER.items():
            local = re.findall(rf"\b{phase}\.[1-9]\d*\b", files.get(path, b"").decode())
            ids = sorted(set(local), key=lambda s: int(s.split(".")[1]))
            lines.append(f"{path}  {', '.join(ids) or '—'}")
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    source = parser.add_mutually_exclusive_group()
    source.add_argument("--revision", default="HEAD", help="Git revision to export, default HEAD")
    source.add_argument("--snapshot", type=Path, help="directory with the active files of a snapshot")
    parser.add_argument("--complete", action="store_true", help="require every phase and programme module")
    parser.add_argument("--index", action="store_true", help="list local claim IDs mentioned in ledgers")
    args = parser.parse_args()
    options = {"complete": args.complete, "index": args.index}
    try:
        if args.snapshot:
            print(check(args.snapshot.resolve(), **options))
        else:
            with committed(args.revision) as (root, commit):
                print(check(root, commit=commit, **options))
    except subprocess.CalledProcessError as error:
        print(error.stderr.decode().strip(), file=sys.stderr)
        return 1
    except (OSError, ValueError, tarfile.TarError) as error:
        print(f"Workflow check failed: {error}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
