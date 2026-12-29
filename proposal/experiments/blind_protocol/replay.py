#!/usr/bin/env python3
"""Replay the five green checks and their five explicit failures."""
from pathlib import Path
import subprocess
import sys

ROOT=Path(__file__).resolve().parent
CASES={"blind_seed":"seed", "alignment":"alignment", "extension_probe":"probe",
       "matched_curves":"matched", "five_rays":"five"}

for script, stem in CASES.items():
    for red in (False,True):
        args=[sys.executable,"-B",str(ROOT/(script+".py"))]+(["--red"] if red else [])
        reference=ROOT/(stem+("-red" if red else "")+".txt")
        run=subprocess.run(args,cwd=ROOT,stdout=subprocess.PIPE,stderr=subprocess.STDOUT)
        if run.returncode!=int(red) or run.stdout!=reference.read_bytes():
            raise SystemExit(f"Unexpected result for {script} red={red}, exit {run.returncode}\n{run.stdout!r}")
        print(f"{reference.name} exactly reproduced (exit {run.returncode})",flush=True)
