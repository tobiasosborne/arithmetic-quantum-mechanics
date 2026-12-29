# External comparison records

D.Source · 2026-12-29 UTC · GPT-6.3 Astra. **Comparison only.** Each
record below identifies the primary PDF actually read in local scratch,
with SHA-256 of those bytes, using text extracted by pdftotext with
layout preserved. Links select the source, section and PDF page where
possible. No source here supplies a premise of P05.1–7. No cited proof
has been formally replayed. No novelty inference is intended.

## S1 · Reading a cycle

M. Oszmaniec, D. J. Brod and E. F. Galvão,
[Measuring relational information between quantum states, and applications](https://arxiv.org/pdf/2109.10006v1#page=2),
arXiv 2109.10006v1, Fig. 1 and “Measuring Bargmann invariants”, p. 2
(PDF 2). SHA-256
`1237b66a336f2985c1ba26484a38340d7f51f1cde3424a0150a0a2d0ca5b39ab`.

I checked the ancillary control, conditional cycle and the two quadrature
probabilities in the caption and paragraph. P05.1 ⟨1⟩1 computes its own
orientation using a left shift on a tensor of density operators. A reversed
cycle conjugates the product trace for Hermitian inputs. The source does
not supply the hypothesis that every state is physically available.

## S2 · Affine reflection

M. Huot and S. Staton,
[Universal Properties in Quantum Theory](https://arxiv.org/pdf/1901.10117#page=3),
EPTCS 287 (2019), [DOI](https://doi.org/10.4204/EPTCS.287.12), §3,
Theorem 5 and Lemma 6, pp. 215–216 (PDF 3–4), with Definitions 2–3,
p. 214 (PDF 2). SHA-256
`6b83a519016e37a04d84e0f8c4de67585e758e1de672ea044d25bbfbd6b75285`.

I checked the theorem, ancilla common-enlargement formulation and proof
by interpreting an isometry followed by discard. Its source category is
the ordinary finite-dimensional isometries, its arrow target the ordinary
CPTP maps, and the receiving monoidal category has terminal unit.
[P05.7](discard.md) follows this factorization argument with typed
environment maps. Applying that theorem pointwise cannot produce a
uniform amplitude or uniform equality witness in (A). The independent
work for those two inputs is [P05.5](positivity.md) ⟨1⟩2 and
[P05.6](environment.md) ⟨1⟩4, also used for the noncausal rows.

## S3 · A one-element convention without addition

L. N. Chang, Z. Lewis, D. Minic and T. Takeuchi,
[Quantum Fun, the q = 1 limit of Galois field quantum mechanics, projective geometry and the field with one element](https://arxiv.org/pdf/1312.4191v3#page=11),
arXiv 1312.4191v3, §3.2, pp. 11–12 (PDF 11–12), equation (34) and
the subsequent no-addition discussion. SHA-256
`9799a2d9566840921cf6bc51317b632475b81f0fb0aa65a3d1888a28935b955e`.

I checked the single nonzero component restriction, the permutation
automorphisms and the authors' explanation of the loss of superposition.
Here the finite set of basis elements belongs to a single carrier. In (A)
the symmetric group instead permutes the wires and the carrier may vary.
These roles should not be identified.

## S4 · Monomial unitaries

K. Thas,
[Absolute quantum theory (after Chang, Lewis, Minic and Takeuchi), and a road to quantum deletion](https://arxiv.org/pdf/1808.09694v1#page=5),
arXiv 1808.09694v1, §3.5, p. 5 (PDF 5), (9)–(10), and Theorem 4.2,
p. 7 (PDF 7). SHA-256
`52f3cc735a1af7712b6e6721bd6f27993316b8abb27d8803a210b166502ce2c6`.

I checked the signed permutation matrices of the two-element phase
extension and the wreath-product statement for the indicated higher
extensions. The paper's hypotheses impose strong matrix sparsity.
A complex coherent envelope of wire exchanges requires separate scalar
and superposition rules. No probability prescription or transfer to a
new coefficient system is inferred from this comparison.
