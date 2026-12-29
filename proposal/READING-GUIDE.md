# Arithmetic from interference

A proposal prepared for Tobias J. Osborne on 29 December 2026.

**The wager is bidirectional.** Recover arithmetic geometry from the ways quantum systems can be compared. Then try to derive arithmetic constraints from the positivity required for those comparisons to coexist. A solution must explain why certain experiments have no compatible global realization, how to recover arithmetic maps and why a normalized Frobenius action ought to be unitary.

Read [the proposal](Arithmetic-from-interference.pdf) first. It is independent of the retired project. The programme and its decision points occupy pages 1–14. Four worked examples occupy pages 15–18. These are exploratory mathematical arguments and exact numerical checks. The conjectural comparison of categories, the geometric construction of a positive primitive space and the proposed arithmetic trace realization are open. There is no claim of priority, a speedup or a proof of RH.

## Suggested reading paths

- **The main vision** runs from the proposal for a duality on page 2 through the motive on page 7 to the reciprocity and positivity targets on pages 12–13. Page 14 gives the first research decisions.
- **Physics** starts on pages 3–4. Page 6 sets out one explicit, conditional interpretation of quantum mechanics before a coefficient field has been chosen. Page 17 gives a test using only two-copy mixing after calibration.
- **A first paper** could start on pages 5, 15 and 16. The recognition theorem should precisely describe what the experiment remembers and when a change of presentation alters the answer.
- **The central risk** is on page 9. A formal zeta numerator passes natural early tests while producing a negative squared norm. Building a positive pairing from the experimental rules without importing the desired inequality is the hard direction.
- **The calibration problem** on pages 10–11 asks which local data can arise together. Arithmetic degrees of freedom can survive in the comparison between places.

## Evidence map

The [replay guide](experiments/REPLAY.md) records the environment, commands, results and limits of the checks. The subfolders are independent working notes from the experiment teams. Each defines its own conventions, which need to be identified before combining its statements with another model.

| Folder | What to look for |
|---|---|
| [global_pair](experiments/global_pair/geometry.md) | Direct recovery of a curve from the null cone and a double cover. See also the integral changes of basis in the same folder. |
| [curve_experiment](experiments/curve_experiment/README.md) | Extension counts and a genus-two example that survives erasing all four laboratory names. |
| [intrinsic_limit](experiments/intrinsic_limit/README.md) | Counterexamples to ignoring markings. An isomorphism of equations can preserve a curve while changing the configuration. |
| [four_bases](experiments/four_bases/README.md) | Three different 49-dimensional systems whose corresponding triples are unitarily equivalent. |
| [finite_algebras](experiments/finite_algebras/EXPERIMENTS.md) | A two-copy discriminator, measurements of ranks, finite rings and obstructions to representing every algebraic map by a channel. |
| [depth](experiments/depth/README.md) | A construction with no a priori bound on the number of participating settings as dimension grows. |
| [blind_protocol](experiments/blind_protocol/DERIVATION.md) | The difference between reusable preparations and drawing fresh anonymous rays. The proposed general arity bounds deserve further review. |
| [absolute_fibre](experiments/absolute_fibre/README.md) | The exchange algebra, natural processes and a heralded Bell experiment. |
| [primitive_cut](experiments/primitive_cut/README.md) | Multiplicity, projected Frobenius graphs, a small positive model and diagnostic failures. |
| [reciprocity](experiments/reciprocity/README.md) | How the relative orientation of two marked Fourier measurements changes the observed sign. |

## Building and sourcing

The PDF source is in [programme/main.tex](programme/main.tex). Run `latexmk -pdf -interaction=nonstopmode -halt-on-error main.tex` from the programme directory with a TeX Live installation containing the listed packages. The [source guide](SOURCES.md) identifies 29 consulted works, their roles and the hashes of the retrieved bodies. It contains links in place of third-party copies.

The proposal and experiment collection are outside the restarted Git repository. This bundle contains no Git history and no archived notebook.
