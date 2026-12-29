# Arithmetic from interference

**Research programme · 29 December 2026.** What arithmetic can laboratories
recover from the ways they compare unnamed quantum systems? Which joint
experiments would then be impossible, required or protected? We seek a
single theory that answers both questions on arbitrary inputs.

Start with the [phase cards and live ledgers](phases/README.md).
The [standing brief](BRIEF.md) governs proofs and durable work.
The [interfaces](INTERFACES.md) fix the signatures and later comparisons.
The [register](README.md) records mathematical status. The
[proposal](../proposal/Arithmetic-from-interference.pdf) and
[reading guide](../proposal/READING-GUIDE.md) motivate the questions.
No mathematical result is inherited. **All thirteen aims are open.**

## The central conjecture

Fix a vocabulary of preparations, coherent comparisons, open connections,
refinement and closure **before** choosing the arithmetic space. Vary only
the permitted inputs. State which outcomes can be reused, which roles are
marked and whether both quadratures are measurable. A raw law records all
accessible readings and the ways to connect experiments. Recalibration must
respect these connections and their restrictions to smaller experiments.

Seek the following together, with explicit bridges between independently
constructed objects. A separate theory tailor-made for each conclusion
leaves the central conjecture open.

### Recover the space and all its arrows

For every arithmetic space X in scope construct a theory E(X). Starting
with finite affine schemes, include nilpotent directions, covers of
curves, global fields, higher schemes and variation in families. Demand an
intrinsic test for the essential image and a natural equivalence

$$
\operatorname{Map}(X,Y)\simeq
\operatorname{Comp}(E(Y),E(X)).
$$

Recover both inverse laws and every ambiguity. Specify the operational
tests defining the right side independently of the left. Explain the
descent of a calibration on every overlap, including its automorphisms.
Passing tests on all proper subsets may still leave no joint calibration.
Detect when that happens, and when a positive law has no arithmetic origin.

### Recover open responses, signs and positivity

Pass to geometric correspondences. Test their equality in **every**
complementary experiment under gluing. Compare this trace quotient after
sums and projection sectors with numerical motives. Determine exactly
what disappears on passing from a space to its corresponding motive and
from there to its closed spectra.

Construct cohomology on open cuts, derive the local differential and
exchange statistics on histories, and independently identify a physical
pairing. For each curve over a finite field demand the full primitive space
of dimension twice the genus, every extension trace, normalized Frobenius,
all multiplicities and the operational Tate correspondence. Extend to
all cohomological weights, families and base changes. Meet first on the
open wires, with operators, adjoints and composition. Never choose a
rotation to reproduce a previously measured trace. A scalar moment
sequence can hide entire copies of a sector.

### Recover global arithmetic and reciprocity

Find the places, local towers, archimedean systems and diagonal field from
joint comparisons. Characterize which local preparations come from one
global object. Derive measurable descent defects, their exact scope and
any need for noncommuting probes. Build transport through covers and
weighted local modifications independently. Match every linked experiment,
including fusion, ramification, level change and dual symmetry, and recover
the inverse correspondence with its multiplicities. Derive the global
explicit-formula pairing and dynamics by local gluing, with every measure,
pole, limit and domain specified.

### Return a falsifiable prediction to physics

Classify robust arity, complexity, quantum error correction and phases
under bounded local resources. Determine when a recovered arrow is
reversible, deterministic, heralded or only a coherent amplitude. Predict a
withheld joint reading, degeneracy or forbidden transformation with finite
separation or a sharp scaling law. Identify which extra arithmetic or
physical assumption would fail in a competing realization. Justify the
apparatus itself through descent and universality, including the status
of $\mathbb F_1$, locality, statistics, the choice of coefficients and
the probability rule.

## Current analytic objective

The [23 December Clay update](https://www.claymath.org/news/millennium-prize-problems-update-2/)
records the announcement of a formally verified proof of RH. Its account
of further evaluation is distinct from a theorem statement. We may use
all recent advances. **A proof of ordinary RH is no prerequisite.**
The historical framing on proposal p. 13 has been superseded. The
physical norm there remains a precise target.

The [community Lean project](https://github.com/leanprover-community/riemann-hypothesis)
lists RH and Dirichlet statements. A separate
[verification record for family 384](https://math.mit.edu/~drew/erh/index.html)
reports checks of five formal targets, including the 24 December repeat.
The scopes differ, even at the boundary of the critical strip. Respect
the hypotheses on the Dedekind continuation, the finite order of the
Hecke character, the Artin representation and the omitted factors.
The Artin target allows poles on the line. Do not silently assume an
unsigned divisor or extend these scopes to arbitrary L-functions.
Use the [source ledger](phases/13-transfer/astra/sources.md) and
[dated handoff](../PLAN.md#2026-rh-results-supersede-the-original-framing)
as locators. Read the actual pinned statements before using them.

- **Independent construction.** P12 must build the physical space, norm
  and evolution from admissible local operations without using zeros or
  the desired positivity to define them. A borrowed zero-location theorem
  cannot establish that origin.
- **Transfer of theorems.** P13 should use the strongest verified inputs
  to derive consequences and transferable mechanisms, spelling out each
  additional analytic hypothesis. These results may be used conditionally
  by any phase. Give such uses their own dependency lists.
- **Comparison.** Identify both forms on a common test domain with the
  same involution, polar subtractions, signs and multiplicity. Distinguish
  local factors, a thermal partition function, a channel's spectrum and a
  zero distribution. A numerical coincidence supplies no comparison.

## Coverage and decisions

| Proposal pages | Primary questions and responsibility |
| --- | --- |
| 1–3 | P01 fixes the operational language and duality. P04 measures compatible restrictions. P05 asks which operations are forced. |
| 4–6 | P04 handles physics, P02 and P03 handle finite recognition and geometry, P05 handles absolute operations and descent. |
| 7–9 | P06 builds motives, P07 the complex and P08 the independent physical pairing. |
| 10–12 | P09 reconstructs global data, P10 solves the marginal problem and P11 compares transport and modification. |
| 13 | P12 constructs the norm and P13 transfers current results. The two routes have a separate comparison. |
| 14 | P03 and P04 separate blind identification from precision. P06–P08 supply independent open constructions. P05 tests padding. All comparisons have a scheduled join. |
| 15–18 | P03 owns pencil geometry, twists and role erasure. P04 owns hierarchy and cost. P02 owns the ring and arrow problem. These examples test general arguments. |

A failure must locate the precise lost information, prove the scope of
the obstruction and construct the strongest replacement. Compare the
replacement to the original target and account for the price of any extra
probe. The [seven joins](INTERFACES.md#integration-schedule) separate
genuinely dependent applications from the thirteen simultaneous proofs.
A human or advisor will handle integration. A successful declaration
check supplies no proof of any of these conjectures.
