# P01 source checks

**D.Source · 29 December 2026 · GPT-6.3 Astra.** External inputs below are
mathematical conventions and theorem statements checked against the local
primary text. They carry no review of the proposed operational arguments.

## G · Geometry conventions

A. Grothendieck, with J. Dieudonné, [Éléments de géométrie algébrique I,
Le langage des schémas](https://www.numdam.org/item/?id=PMIHES_1960__4__5_0),
Publ. Math. IHÉS **4** (1960), pp. 5–228.
[NUMDAM PDF](https://www.numdam.org/item/PMIHES_1960__4__5_0.pdf),
227 PDF pages, downloaded and read locally on 29 December 2026. SHA-256
`9aba23020217535977e279bdd06a0413f48da703086865ba4c00766c85df4ae6`.
The declared chapter precedes each locator. In the cited main text the PDF
page is the printed page minus one. The primary text calls a general scheme
a *préschéma*. No separation or finiteness hypothesis is imposed here.

| Pin | Exact locations checked, printed pages | Statement and application |
| --- | --- | --- |
| G0 | [0 §§1.0.1, 1.0.6–7, 1.1.1, 1.2.1–4, 1.2.6, pp. 11–14](https://www.numdam.org/item/PMIHES_1960__4__5_0.pdf#page=10) | Unital commutative convention, proper primes, radical, localization, its kernel and universal property. Apply to the recovered ring, the multiplicative set of powers of a control or the complement of a prime. Zero divisors are allowed. |
| G1 | [I §§1.1.1–5, 1.1.9–12, 1.2.1–3, pp. 80–83](https://www.numdam.org/item/PMIHES_1960__4__5_0.pdf#page=79) | Prime spectrum, basic opens, intersection and radical, quasi-compact basis, inverse images under a unital map. A family $D(s_i)$ covers exactly when $(s_i)=R$. Use only finite subcovers on one affine at a time. |
| G2 | [I §§1.3.1–7, pp. 84–87](https://www.numdam.org/item/PMIHES_1960__4__5_0.pdf#page=83) | Apply Proposition 1.3.6 and Theorem 1.3.7 to the module $M=R$. The restricted ringed space on $D(s)$ is affine, sections are $R_s$, the stalk at $p$ is $R_p$. The case $s=1$ gives all controls back. |
| G3 | [I §1.6.1, pp. 93–94](https://www.numdam.org/item/PMIHES_1960__4__5_0.pdf#page=92) and [I §§1.7.1–4, 2.1.1–3, 2.1.7, 2.2.1–4, pp. 96–99](https://www.numdam.org/item/PMIHES_1960__4__5_0.pdf#page=95) | Schemes are locally affine and maps induce local stalk maps. Theorem 1.7.3 and Corollary 1.7.4 identify affine maps contravariantly with unital maps, with action on sections by localization. Proposition 2.2.4 allows arbitrary source and affine target. Open inclusions are monomorphisms. |
| G4 | [0 §3.3.1, p. 28](https://www.numdam.org/item/PMIHES_1960__4__5_0.pdf#page=27), [0 §4.1.7, pp. 38–39](https://www.numdam.org/item/PMIHES_1960__4__5_0.pdf#page=37), [I §2.3.1, p. 101](https://www.numdam.org/item/PMIHES_1960__4__5_0.pdf#page=100) | Open gluing of sheaves and ringed spaces along isomorphisms satisfying the domain and cocycle conditions. Section rings form a category with small limits, computed as compatible tuples. The result is a scheme when locally affine. The actual ringed-space passage on p. 38 is labelled **4.1.7**, despite the cross-reference on p. 101. |
| G5 | [I §§3.2.2–7, pp. 105–108](https://www.numdam.org/item/PMIHES_1960__4__5_0.pdf#page=104) | For affine schemes over an affine base use Proposition 3.2.2, the relative tensor product. For general schemes over a common scheme use Theorem 3.2.6 and Corollary 3.2.7 for existence and restriction to opens. The universal property fixes both projections. |

**Check performed.** Downloaded the PDF, checked metadata and digest, used
local layout text extraction and read the named passages including their
hypotheses and the affine and product arguments. The extraction reported a
PDF number formatting warning and has OCR noise. No formal proof replay is
claimed. The theorem statements above concern commutative rings and
schemes, with no assertion about an operational recognition test.

## Internal background only

Read the programme proposal chapters 01–18 in the prescribed working bundle
and the standing repository documents. The proposal and archived calculations
supply no proof steps. The analytic targets have no role in the claims above.
