# Arithmetic from interference · 29 December 2026

The [18-page proposal](Arithmetic-from-interference.pdf) is a historical
design input. **No result in this collection has been admitted.** The
[current programme](../research/PROGRAMME.md) and
[interfaces](../research/INTERFACES.md) define the work. The
[claim register](../research/README.md) records its status.

The original [reading guide](READING-GUIDE.md) maps pages 1–14 to the
questions, pages 15–18 to worked examples and each experiment to its notes.
Its location and extraction instructions describe the original distribution.
See the [TeX source](programme/main.tex) and [29 source records](SOURCES.md).

## The RH objective on page 13 is superseded

On 29 December 2026 the project owner authorised use of recent advances,
including the Riemann hypothesis (RH). Proving classical RH is no longer
a programme target. [Clay's 23 December update](https://www.claymath.org/news/millennium-prize-problems-update-2/)
records Levent Alpöge's 20 November announcement of a formally verified
proof of RH. It describes ongoing evaluation.

The [community Lean declarations](https://github.com/leanprover-community/riemann-hypothesis/blob/cd181234705059a5719c24808d66945e79a23cab/src/Main.lean#L8-L26)
include Mathlib's RH and [the statement](https://github.com/leanprover-community/riemann-hypothesis/blob/cd181234705059a5719c24808d66945e79a23cab/src/Statements.lean#L14-L16)
that for every Dirichlet character, each zero of its L-function with
0 < Re s < 1 has Re s = 1/2.
[Andrew Sutherland's MIT record](https://math.mit.edu/~drew/erh/index.html)
reports checks of a separate development, `openai/math` at `0a7d702ba75d`,
including [RH](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/ExtendedRiemannHypothesis/Main.lean#L23-L25)
in the `ExtendedRiemannHypothesis` challenge. We inspected the statements
and published checks without rerunning Lean.

**Open question.** Can local quantum data produce the [proposed norm](programme/13.tex)
without using the zeros or assuming positivity?
[P12](../research/phases/12-analytic/astra/README.md) asks for that construction.
[P13](../research/phases/13-transfer/astra/README.md) studies what transfers
from each theorem in its [proposed source audit](../research/phases/13-transfer/astra/sources.md).

## Integrity and diagnostics

Run from this directory using the [replay environment](experiments/REPLAY.md).

```sh
sha256sum --strict -c SHA256SUMS
python3 -B experiments/replay_all.py
```

All 94 files matched the release manifest. [SHA256SUMS](SHA256SUMS) changes
only the path of the original `README.md` to `READING-GUIDE.md`. All 72
experiment files also matched the separate ZIP. The ten suites reproduced
28 transcripts. The replay checks finite computations only.

All 29 references agree by page and URL across the guide, TeX and PDF.
At import, the source hashes matched the saved response bodies, which are
omitted here. A clean TeX rebuild matched the text and all 18 page images
at 150 dpi. Only timestamps and the PDF cross-reference stream differed.
The original PDF is preserved byte for byte.

| Original distribution, omitted here | SHA-256 |
| --- | --- |
| `Arithmetic-from-interference.zip` | `682e94a87ee65f899b02d9ab118747c79ccdb71bbdd2b857821dc6841d21a729` |
| `experiments.zip` | `30c468a24ff1f106ce105b6e8823fba857f7fb11d691df2bdffff22bc4db4c11` |
| Original `SHA256SUMS` | `bd1b3cafdd0b12f2ec057e7ccf52df54bf76ebaaf0a98ac66760c0adf15e657f` |
