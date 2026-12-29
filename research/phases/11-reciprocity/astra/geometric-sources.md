# Which comparison applies to an everywhere unramified elliptic pair?

## Reference audit v1 · 2026-12-29

GPT-6.3 Astra. D.Source records for `P11.reciprocity@1`, **no review
verdict**. Read the indicated sections in local PDF copies using
`pdftotext -layout`. SHA-256 digests are for the PDFs. Printed and PDF
page numbers agree at the cited sections. The inputs below are paper
statements. No proof assistant check is reported for them. A label denotes
only the stated projection, including its hypotheses. The comparison
between two constructions of the action is separated at the end.

### Lie and geometric hypotheses

- **BMR.** M. Bate, B. Martin, G. Röhrle,
  [A geometric approach to complete reducibility, v2](https://arxiv.org/pdf/math/0408109v2#page=5),
  §§2.1–2.2 pp. 4–5 and Lemma 2.4 pp. 5–6.
  `6d0342a79f8178a51f0dcded98d02952453238136a709eec0cfbc0fce9caae58`.
  For a connected reductive group over an algebraically closed field,
  parabolic–Levi pairs are obtained from cocharacters. The parabolic is
  the locus admitting the conjugation limit, its Levi the cocharacter
  centralizer and the unipotent radical the kernel of that limit.
  In characteristic zero a reductive identity component gives complete
  reducibility of rational modules. Used for split special orthogonal
  groups and reductive Zariski closures only.
- **A1.** D. Arinkin, D. Gaitsgory, D. Kazhdan, S. Raskin, N. Rozenblyum,
  Y. Varshavsky, [The stack of local systems with restricted variation
  and geometric Langlands theory with nilpotent singular support, v2](https://arxiv.org/pdf/2010.01906v2#page=163).
  `4910555c0e2b6ba1bd2d8ef6107019e48f9b28b2c8af0bd872d971476c1837fe`.
  §§14.4.1 and D.1.1, pp. 163, 293 give the characteristic assumptions
  specified below as F. Also §§22.5.10, 24.2–24.4, pp. 244, 251–254 on
  the **conditional** excursion comparison, particularly Remark 24.4.7.
- **GR.** D. Gaitsgory and S. Raskin,
  [Geometric Langlands in positive characteristic from characteristic zero, v1](https://arxiv.org/pdf/2508.02237v1#page=11).
  `a4a37e0b9b9279f5690bbdb0303efdfcb77cafdce84e6f5519dc6fa0759745b7`.
  §0.1.9 p. 3, Main Theorem 1.3.9 p. 11, Corollaries 1.5.6 and 1.5.8
  pp. 13–14. Under A1 the restricted equivalence reaches an open and
  closed union of components, all of them for $GL_n$. The resulting
  automorphic comparison on this union gives **at most one** dimension
  for an irreducible Weil parameter of a semisimple group. Do not deduce
  existence on an omitted component.
- **F.** OpenAI, [The restricted geometric Langlands equivalence in
  positive characteristic](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/The-Restricted-Geometric-Langlands-Equivalence-in-Positive-Characteristic-September-24-2026/paper.pdf),
  24 September 2026, Hypotheses 1.1–1.2 and Theorem 1.4 pp. 3–4,
  Corollary 8.2 p. 31.
  `52c37d4f70f505c0685f98e590d93f629bb686b0436b645a820d5d3efeb67ea0`.
  In regime A, $X$ smooth projective geometrically connected over
  $\mathbb F_q$, $G$ split connected reductive there, work over
  $\overline{\mathbb F}_q$ with $\overline{\mathbb Q}_\ell$, $\ell\ne p$.
  Require a nondegenerate invariant symmetric Lie form nondegenerate on
  all Levi Lie centers, Chevalley restriction for every Levi, scheme
  centralizers of semisimple Lie elements Levi, and nilpotents over
  every extension in the Lie radical of a rational parabolic. The last
  means the Lie algebra of its **unipotent** radical. The manuscript
  asserts the missing component inclusion is equality. Its arithmetic
  formula uses the dualizing object on the derived fixed-point stack.
  We treat F explicitly as a manuscript input whenever used. The
  [repository's status statement](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/README.md#readme)
  distinguishes levels of verification. No automatic transfer of the
  RH verification status is available.

### Automorphic and spectral inputs

- **AR.** D. Gaitsgory, V. Lafforgue, S. Raskin,
  [The unramified Arthur–Ramanujan conjecture, v1](https://arxiv.org/pdf/2612.29494v1#page=27),
  arXiv stamp 17 December 2026, title-page date 21 December.
  `3b987765e3d804669f60025647c73d846f7c48bfd63d3246bcdda5eb6d6e94e2`.
  Use the split form convention of the same authors'
  [Tempered vs generic automorphic functions, v3](https://arxiv.org/pdf/2603.26925v3#page=8)
  §0.5.1 p. 8, `3de50fb2060c1ebbbf316fda7b380e8a12258e64a135bd7c8c522ed60e43e9b5`.
  In AR §§0.3.1–4 pp. 7–8, §§1.1.1–9 pp. 17–19 and §§2.4–2.6
  pp. 26–30, the coefficient field for the geometric comparison is
  $\overline{\mathbb Q}_\ell$. Spherical Hecke acts via Frobenius
  evaluation in the geometric excursion algebra. For split semisimple
  $G$ and no level the locally finite vectors in compactly supported
  automorphic functions give cuspidal functions. The filtration is by
  closed invariant nilpotent supports. The orbit terms are **subquotients**.
  Lemma 2.1.3 and §2.1.4 on p. 23 and Proposition 2.2.3 p. 24 identify
  the elliptic locus by irreducibility and finite automorphism group.
  Corollary 2.5.5 and Remark 2.5.7 p. 27 give a line for each elliptic
  Weil system in $H_{\mathcal O}=Z_{\widehat G}(\phi_{\mathcal O})$
  in the locally finite part of the corresponding graded term. For
  this direction retain F by Remark 1.1.2 pp. 17–18 and footnote 9.
  Without it the upper bound is at most one. For nonzero orbits the
  actual cusp subquotient only injects into this space, see (2.9) and
  Remark 2.6.3 p. 28. Corollary 2.6.7 pp. 29–30 and §2.6.5 distinguish
  orbits by the disjoint Weil-type loci even at one point. No general
  one-dimensionality for an entire spherical eigenspace follows.
- **E.** D. Gaitsgory, K. Lin, W. Reeves,
  [On the excursion algebra, v2](https://arxiv.org/pdf/2602.11343v2#page=49).
  `7b82b5f385c27698024f06b2092c446092b883fe92f1f8cece43ca4da5f1d01f`.
  §0.1.1 p. 3, §§4.1–4.2 pp. 45–47, §§4.3–4.4 pp. 47–50. For a
  geometrically connected scheme in the stated smooth setting over
  $\mathbb F_q$ and a reductive target over $\overline{\mathbb Q}_\ell$,
  bound ramification at infinity. We use a smooth projective curve
  (no boundary). Arithmetic points are Weil systems, with continuous
  action on the geometric subgroup. Equation (4.7) and Theorem 4.4.2(b)
  say that the global Hecke algebra surjects onto this algebra for
  $GL_n$. Thus two such vector systems with the same Frobenius classes
  have equal word traces, including on the Weil group. This avoids
  assuming a Weil system extends to the profinite group. Theorem 4.4.2(a)
  gives finiteness over a single spherical algebra, not surjectivity for
  arbitrary groups. Corollary 4.3.11 p. 48 supplies the spanning tuple
  functions. The source studies an abstract algebra, not a proof of
  equality between two actions.

### Comparing the two actions

- **V.** V. Lafforgue, [Chtoucas pour les groupes réductifs et
  paramétrisation de Langlands globale, v10](https://arxiv.org/pdf/1209.5352v10#page=148).
  `b37715f9c42862b7560d8b71da07924376e3cbbbe862ef9e89a57d8c91a64295`.
  Theorem 0.1 pp. 2–3, Notation 8.22 and Lemmas 8.24–25 pp. 117–118,
  Definition-Proposition 11.3 pp. 141–142, Proposition 11.7 pp. 143–147
  and Theorem 11.11 pp. 147–148. For a split connected reductive
  group over a global function field with full finite level $N$, a
  lattice in the adelic center modulo the rational center, and finite
  $\ell$-adic coefficient extension containing $\sqrt q$ ($\ell\ne p$),
  the cusp space is finite, carries commuting excursions and splits over
  $\overline{\mathbb Q}_\ell$ into generalized eigenspaces. Its characters
  give unique continuous semisimple parameters unramified off $N$, over
  finite extensions, recovering all invariant tuple evaluations. The
  spherical action is scalar there. Level limits are compatible.
  Proposition 12.5 pp. 152–153 and proof p. 166 give compatibility on
  the tower by pullback for group maps with normal image and compatible
  central lattices. We will use an automorphism preserving the split
  integral model. No reducedness of the entire image algebra follows
  in this generality.
- **A3.** A1 authors, [Automorphic functions as the trace of Frobenius,
  v2](https://arxiv.org/pdf/2102.07906v2#page=30).
  `7ddb4a08ce4cae463d9e68f982a1b07147208dabc9411a6bfd9c4da2056c9da5`.
  Theorem 4.1.2 and Corollaries 4.1.4, 4.1.10 pp. 30–31 give the
  trace and shtuka identifications without level. The partial Frobenius
  compatibility needed in A1 Remark 24.4.7 is **asserted** in A3
  §§4.5.5–7 p. 36 with a reference to a related calculation. We have
  not replayed the categorical compatibility. Call it **PF** and
  retain it separately for a literal identification on the same vectors.
  The result on dimensions and splitting for the orthogonal pair can
  instead use V Proposition 12.5. A3 §4.5.8 does not give the positive-level
  trace comparison.

## Scope of this audit

The local applications must still check the group, curve, orbit, Hecke
normalization and every characteristic condition. The assertions above
do not by themselves recover any parameter from anonymous experiments.
No inference from AR to arbitrary levels, from categorical equivalence to
a unitary isometry, or from the abstract algebra E to an operator with a
specified physical cost is made.
