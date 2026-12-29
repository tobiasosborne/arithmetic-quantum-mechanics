#!/usr/bin/env python3
"""Replay the ten suites from any working directory. Never update references."""
import os
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parent
PY = [sys.executable, "-B"]
ENV = dict(os.environ, PYTHONDONTWRITEBYTECODE="1", PYTHONIOENCODING="utf-8",
           PYTHONHASHSEED="0")
# check.sh invokes python3 by name. Prefer the interpreter's own directory.
ENV["PATH"] = str(Path(sys.executable).parent) + os.pathsep + os.getenv("PATH", os.defpath)
ENV.pop("PYTHONOPTIMIZE", None)

# Script and transcript stems, in addition to the two bundled runners.
CASES = {
    "curve_experiment": [("curves", "results"), ("setting_erasure", "erasure_results"),
                         ("global_certificates", "global_results")],
    "depth": [("depth", "results")],
    "finite_algebras": [("unmarked", "results"), ("interfaces", "interface_results"),
                        ("moments", "moment_results"), ("pencils", "pencil_results")],
    "four_bases": [("four_bases", "results"), ("finite_rings", "ring_results"),
                   ("ring_maps", "map_results")],
    "global_pair": [("global_pair", "results"), ("geometry", "geometry-results")],
    "intrinsic_limit": [("intrinsic_limit", "results"), ("unmarked_probe", "unmarked_results")],
    "primitive_cut": [("check", "results")],
    "reciprocity": [("check", "results")],
}


def check(folder, cmd, stdout, code=0, stderr=b""):
    run = subprocess.run(cmd, cwd=ROOT / folder, env=ENV, capture_output=True)
    label = f"{folder} / {' '.join(cmd[1:])}"
    if run.returncode != code:
        raise SystemExit(f"{label}: expected exit {code}, got {run.returncode}\n"
                         f"stdout={run.stdout!r}\nstderr={run.stderr!r}")
    for stream, got, want in (("stdout", run.stdout, stdout), ("stderr", run.stderr, stderr)):
        if got != want:
            i = next((i for i, (a, b) in enumerate(zip(got, want)) if a != b),
                     min(len(got), len(want)))
            raise SystemExit(f"{label}: {stream} differs at byte {i}\n"
                             f"expected {want[i:i+100]!r}\nreceived {got[i:i+100]!r}")


def main():
    fibre = (ROOT / "absolute_fibre/results.txt").read_bytes()
    check("absolute_fibre", ["bash", "check.sh"], fibre)
    print("PASS absolute_fibre", flush=True)

    # replay.py compares each combined byte stream and exit status itself.
    blind = ("seed", "alignment", "probe", "matched", "five")
    report = "".join(f"{stem}{suffix}.txt exactly reproduced (exit {code})\n"
                     for stem in blind for code, suffix in enumerate(("", "-red")))
    check("blind_protocol", PY + ["replay.py"], report.encode())
    print("PASS blind_protocol", flush=True)

    optimized = 0
    for folder, cases in CASES.items():
        for script, stem in cases:
            expected = (ROOT / folder / (stem + ".txt")).read_bytes()
            check(folder, PY + [script + ".py"], expected)
            if folder in {"depth", "intrinsic_limit"}:
                check(folder, PY + ["-O", script + ".py"], expected)
                optimized += 1
        if folder == "depth":
            check(folder, PY + ["depth.py", "--red"], b"", 1, b"FAILED: 256 distinct cross-ratios\n")
        print(f"PASS {folder}", flush=True)

    standalone = sum(map(len, CASES.values()))
    transcripts = 1 + 2 * len(blind) + standalone
    greens = 4 + len(blind) + standalone
    mutations = fibre.count(b"Rejected ") + len(blind) + 1
    print(f"PASS {len(CASES)+2} suites, {greens} green checks, {optimized} optimized reruns, "
          f"{mutations} expected mutation failures, {transcripts} transcripts matched")


if __name__ == "__main__":
    main()
