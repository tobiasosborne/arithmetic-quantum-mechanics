# Which compact spherical systems actually occur?

## P11.8 · Zero-orbit inverse and its finite-image part v1 · Proposed

GPT-6.3 Astra, 2026-12-29. A **classical comparison** implementing the
unramified packet and multiplicity fields of `P11.reciprocity@1`.
This is also an obstruction to confusing an entire joint spherical
eigenspace with one parameter. It does not construct an anonymous dual.

**Inputs.** Let $X/\mathbb F_q$ be smooth projective geometrically
connected, $F=\mathbb F_q(X)$, $p=\operatorname{char}F$, $\ell\ne p$,
$k=\overline{\mathbb Q}_\ell$. Let $G/\mathbb F_q$ be split connected
semisimple, subject to all four conditions F(i)–(iv) of the
[source audit](geometric-sources.md#lie-and-geometric-hypotheses). Take
no level, trivial central lattice (the center is finite) and the split
dual group $H/k$ with fixed root data, a faithful closed embedding
$j:H\hookrightarrow GL(V)$ and a choice of $\sqrt q$. Use the same
normalized classical Satake isomorphism throughout. Fix geometric
Frobenius at each closed point $x$, of residue size $q_x$.
For other conventions invert all local semisimple classes simultaneously.
Use $W=\pi_1(X)\times_{\widehat{\mathbb Z}}\mathbb Z$ with the Weil topology.
The geometric subgroup has its profinite topology. All group representations
on algebraic probes are covariant, all class functions pull back.

Take the compactly supported cusp space $C$ on
$G(F)\backslash G(\mathbb A_F)/\prod_x G(\mathcal O_x)$ over $k$, with
constant terms zero for each proper parabolic. Use the actual spherical
actions, Haar volume one on each maximal compact. For a tuple $s=(s_x)$
of semisimple $H$-classes write $C_s$ for its simultaneous spherical
eigenspace, possibly zero. The test tuple specifies a question about the
spectrum. It is not used to define any operator.

**Depends.** D.Source pins [geometric-sources.md](geometric-sources.md)
at `dad047c`. Use AR, E and V at the cited steps. Keep the recent
manuscript F as an external hypothesis for **existence**. For standard
module semisimplicity use BMR §2.1 over characteristic zero. The only
local proof inputs are P11.2 at `1efb873`, [trace.md](trace.md)
⟨1⟩3–5, and P11.3 at `0fc1f4b`, [positivity.md](positivity.md)
⟨1⟩5–8 for the physical clause. We do not assume PF.

**Output.** Suppose $s_x$ is of Weil type of orbit zero at even one
point. This means a semisimple algebraic class compact at all complex
embeddings and all finite embeddings away from $p$ in AR §0.2.
Then the geometric excursion action gives a direct sum of lines
\[
 C_s=\bigoplus_{\substack{[\sigma:W\to H]\ {\rm elliptic}\\
                    \sigma(\operatorname{Frob}_x)^{ss}=s_x\ \forall x}}
      L_\sigma .
\]
Here use Weil local systems as in E §4.2, modulo one $H(k)$ conjugation.
Elliptic means no reduction to a proper R-parabolic and finite centralizer.
On $L_\sigma$ every geometric excursion acts by the corresponding linked
coefficient. The formula is a two-way spectral assertion. It claims no
basis of any line. Without F retain the upper bound and the assertion for
the components known to be present in GR.

If a single semisimple Weil representation $\tau:W\to GL(V)$ with the
faithful classes $j(s_x)$ is given or obtained independently, the index
set is computed by the following quotient, with each orbit retaining its
stabilizer. Form
\[
 {\cal A}=\{a\in GL(V):a\tau(W)a^{-1}\subseteq j(H),\
  \sigma_a=j^{-1}\operatorname{Ad}(a)\tau
  \text{ elliptic with all classes }s_x\}.
\]
Take $j(H)\backslash{\cal A}/Z_{GL(V)}(\tau)$. Require $\sigma_a$ to be
a Weil system. When $\tau$ comes from a finite quotient of $\pi_1(X)$
this is automatic, all these lifts are finite, and the same finite
test on centralizers decides ellipticity. In this case every occurring
**shtuka** parameter for the spherical system is finite as well. If a
faithful profinite realization of a parameter is required to have
inverse-adjoint loops, the criterion on that parameter is exactly finite
image. No line orthogonality in the original metric is assumed.

### Proof

**⟨1⟩1.** The two automorphic spaces used by AR and V have the same
spherical action here.

**Proof.** AR (0.1) and §2.4 use finitely supported functions on
$\operatorname{Bun}_G(\mathbb F_q)$ and the usual Hecke action. V
Remark 8.21 and Notation 8.22 pp. 116–117 identify these classes with
the displayed adelic quotient for the split group, and use the same
constant terms. The unit is the indicator of the maximal compact in
each case, as in V p. 2. Both identify the spherical algebra by
normalized Satake (AR §0.1.1 and §0.3.3, the same authors' antecedent
§3.1.5 (3.2) p. 31, V pp. 1, 51–52 Remark 1.21). Choose the same
positive roots, uniformizer convention, square root and direction of
translation. The inversion convention applied at a place pulls a character
$\chi_U$ back to $\chi_{U^\vee}$ since the dual acts by inverse transpose.
All statements below about V use its corresponding Frobenius convention.
V Theorem 0.1 gives a finite direct sum on which the spherical operators
are scalar, so joint eigenspaces exhaust $C$.

**⟨1⟩2.** $C_s$ lies in the actual zero-orbit piece of compactly
supported functions.

**Proof.** Apply AR §2.6.5 and Corollary 2.6.7(a) to the stipulated
point. The disjoint Weil loci preclude any other orbit there. The
cusp filtration term for the closed orbit $\{0\}$ is an intersection
with the actual filtration subspace by AR §2.6.2. The smaller closed
support is empty, with zero category and zero trace, so projection onto
the associated graded term has no kernel here.

**⟨1⟩3.** In this particular orbit the locally finite part of the
graded piece is exactly the corresponding cusp subspace.

**Proof.** For $\{0\}$ pull a vector back by the inverse of the
identification in ⟨1⟩2, using injectivity and equivariance of the filtration
in AR Sections 1.1.8–9. Its spherical cyclic space is unchanged by this inclusion.
Every locally finite vector in compact support is cuspidal by AR §2.6.1
(or V Lemma 8.24 on the finite-dimensional cyclic space over a finite
coefficient extension). Conversely $C$ is finite-dimensional and invariant.
Thus the inclusion (2.9) is onto here. This argument would fail if the
lower filtration term were nonzero.

**⟨1⟩4.** The asserted lines and evaluations describe this locally
finite space.

**Proof.** In AR §1.2.1 the zero homomorphism at Lie level corresponds
to the trivial $SL_2$ map, so $H_{\{0\}}=H$ and the map on parameters
is the identity. Apply AR Corollary 2.5.5 and Remark 2.5.7. The hypotheses
on the curve, characteristic, split group and coefficients are precisely
the regime A inputs of F Theorem 1.4 and AR Remark 1.1.2. The elliptic
coarse locus is a finite disjoint union of points. Sections of the
indicated line bundle on it are one line per point with the action
by evaluation. For spherical functions the evaluation is at Frobenius
by AR (2.6). For a Weil tuple it is the invariant coefficient by E
Sections 4.3.7–9 p. 48. Restrict to the joint classes $s$ and use ⟨1⟩2–3.
Without F the same argument applies on the primed union, as in AR
footnote 9 and GR Corollary 1.5.8.

**⟨1⟩5.** The double quotient gives exactly the announced indexing
groupoid in the presence of $\tau$.

**Proof.** Work in the same vector space $V$ for all parameters.

> **⟨2⟩1.** For every parameter in ⟨1⟩4, $j\sigma$ and $\tau$ are
> isomorphic as Weil representations.
>
> **Proof.** The former is semisimple since its Zariski closure is
> reductive and invariant subspaces are unchanged by taking closure
> (BMR §2.1). The latter is semisimple by hypothesis. All $GL(V)$
> Frobenius classes agree: applying $j$ to a semisimple part gives the
> semisimple part, as can also be seen by restricting to the commuting
> diagonalizable and unipotent parts. By E (4.7) and Theorem 4.4.2(b)
> the two evaluations on the arithmetic $GL(V)$ excursion algebra agree.
> The curve is projective, so the common ramification bound is empty.
> E §4.3.1 gives every word trace. Apply P11.2 ⟨1⟩3–5 to $W$.
>
> **⟨2⟩2.** All possible intertwiners are represented in $\mathcal A$,
> and changing one without changing the map amounts to right action
> of $Z_{GL(V)}(\tau)$.
>
> **Proof.** Choose an intertwiner from ⟨2⟩1. The equality
> $a\tau a^{-1}=b\tau b^{-1}$ is exactly that $b^{-1}a$ commutes
> with all images. The right action is free. Conversely each member
> of the defined set gives an admissible map.
>
> **⟨2⟩QED.** The remaining left action is precisely $H$-conjugation,
> by faithfulness of $j$. Its stabilizer on the right quotient is the
> centralizer of the resulting parameter in $H$. This proves ⟨1⟩5.

**⟨1⟩6.** A finite $\tau$ as in the statement imposes the same finite
quotient on all lifts and on the shtuka parameters in $C_s$.

**Proof.** The right side in ⟨1⟩5 factors through $\tau(W)$, so faithfulness
gives the identical kernel. These finite continuous representations
are Weil systems, and extend using the stated quotient. Their finite
centralizer is equivalent to ellipticity by AR Lemma 2.1.3 and §2.1.4:
a cocharacter commuting with the action would otherwise have positive
dimensional image. For V use Theorem 11.11. Its parameters are continuous
on $\pi_1(X)$ with reductive closure. Restriction to $W$ preserves that
closure since $W$ contains the geometric subgroup and maps onto the
dense integers in $\widehat{\mathbb Z}$. Indeed the degree quotient is
open, so the inverse image of that dense set is dense. Apply ⟨1⟩5 /
⟨2⟩1 to the restriction using just semisimplicity and the same spherical
classes. If V uses the inverse Frobenius lift for its classical
Satake generators, compare its vector image to $\tau^\vee$ instead.
The dual has the inverse individual eigenvalues, hence the required
$GL(V)$ classes, and exactly the same kernel. There is no inversion of
a nonabelian homomorphism element by element. Continuity extends the
intertwining identity to the profinite group. Thus $j$ of every such parameter factors through the same finite
quotient. This step alone makes no assertion of ellipticity for V.

**⟨1⟩7.** The stated physical criterion holds.

**Proof.** Apply P11.3 to the faithful finite-dimensional profinite wire.
Every finite image makes all other algebraic probes factor through the
same finite quotient, so each admits the averaged form with compatible
tensor and dual metrics. Necessity follows already on the faithful wire.
This is a statement about transport. A metric equating independently
given automorphic adjoints still requires comparison.

**⟨1⟩QED.** Steps ⟨1⟩1–4 give the exact spectral comparison, ⟨1⟩5–6
give the finite lifting test and ⟨1⟩7 specifies its reversible range.

## Laws and boundaries

Simultaneous changes of frame act on $\mathcal A$ by left and right
translation as in ⟨1⟩5, with multiplication implementing successive
changes. On each geometric line functions multiply pointwise, the empty
reading is $1$, and merging three legs in either order substitutes the
same group element in all three slots. For two maps of dual groups,
class functions pull back by substitution in reverse order. Restriction
can change ellipticity, so these identities on functions alone are
not a functorial lift between arbitrary cusp spaces.

**Failure check.** Using (2.9) as an isomorphism for all orbits is
excluded by AR Remark 2.6.3, citing $\mathbb P^1$ and $PGL_2$ at the
nonzero orbit. A joint character need not separate the geometric lines.
The next test is a family where it provably does not.

**Open.** Equality of the geometric and V actions on the very same
vectors is a different claim. The comparison route using PF in the
audit is not needed for ⟨1⟩1–7. The construction of operators from
unlabelled finite lattice experiments is independent of this classical
dimension calculation.
