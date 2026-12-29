# Replay the ten experiments

Extract the ZIP, keep the directory tree and LF line endings intact, then run
the following command from the directory containing `experiments/`.

```sh
python3 -B experiments/replay_all.py
```

From inside `experiments/`, use `python3 -B replay_all.py`. The driver resolves
paths relative to itself, checks raw bytes and exit codes, and stops on the
first mismatch. It never rewrites the saved outputs.

## Environment

Tested on Linux x86-64 with CPython 3.12.3, Bash 5.2.21, NumPy 1.26.4,
SymPy 1.14.0 and SymPy's dependency mpmath 1.3.0. Use a POSIX environment with
`bash`, `dirname` and `python3` on PATH. If needed, install the packages in
a Python 3.12.3 virtual environment with the following command.

```sh
python3 -m pip install numpy==1.26.4 sympy==1.14.0 mpmath==1.3.0
```

The driver sets UTF-8 output and a fixed Python hash seed, disables bytecode
writes, and clears inherited `PYTHONOPTIMIZE` before explicit `-O` reruns.

## Results

The replay on 2026-12-29 matched all **28 saved transcripts**. All **10 suites**
passed, covering 26 green checks, three additional optimized runs and 16
expected mutation failures. Each green command exited 0. Each mutation exited 1
at its expected check. The table lists commands relative to each suite. Run
each listed Python file separately with `python3 -B`.

| Suite | Commands or Python files | Green | Extra `-O` | Mutations |
|---|---|---:|---:|---:|
| absolute_fibre | `bash check.sh` | 4 | 0 | 10 |
| blind_protocol | `replay.py` | 5 | 0 | 5 |
| curve_experiment | `curves.py`, `setting_erasure.py`, `global_certificates.py` | 3 | 0 | 0 |
| depth | `depth.py`, `-O depth.py`, `depth.py --red` | 1 | 1 | 1 |
| finite_algebras | `unmarked.py`, `interfaces.py`, `moments.py`, `pencils.py` | 4 | 0 | 0 |
| four_bases | `four_bases.py`, `finite_rings.py`, `ring_maps.py` | 3 | 0 | 0 |
| global_pair | `global_pair.py`, `geometry.py` | 2 | 0 | 0 |
| intrinsic_limit | `intrinsic_limit.py`, `unmarked_probe.py`, each also with `-O` | 2 | 2 | 0 |
| primitive_cut | `check.py` | 1 | 0 | 0 |
| reciprocity | `check.py` | 1 | 0 | 0 |

## Comparison details and limits

- The fibre shell runner checks each rejection's exit status and gate. Its saved
  transcript contains the ten rejection summaries and all green output.
- The blind runner checks the combined stdout and stderr of each of its five
  scripts with and without `--red`. Its comparison now uses bytes to prevent
  text-mode newline conversion. This was the only change to an existing file.
- The depth mutation has no saved transcript. It must produce empty stdout
  and exactly `FAILED: 256 distinct cross-ratios` followed by one LF on stderr.
- All other green runs require empty stderr and exact stdout. The three
  optimized reruns use the same references as their normal runs.
- The archive includes the optional exploratory `primitive_cut/search.py`,
  which the driver skips. The replay covers the documented finite checks.
  It does not establish the general claims in the accompanying notes.
