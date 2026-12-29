# Can full span access remove the auxiliary multiplicity register?

## P08.15 · Fullness and a stopping certificate · v1 · Proposed

Astra, 2026-12-29. A separate **post-construction** result for
P08.purity@1 on P08.span@1. The external algebraic input T is isolated
here. Every earlier graph norm, point bound, integer rank and primitive
step was derived without it.

**Inputs.** All span presentations over a finite field $k$ for a finite
list of curves as in P08.14, with coherent combinations, exact
finite Boolean tests, gluing and symbolic algebraic control. For
enumeration the curves themselves suffice. The simultaneous statement
uses the union over finite lists and coefficient extensions.
A unit of time is the relative $q$-power graph at the indicated stage.

**Output.** For every pair of these curves the image of the span cut is
\[
 K(\mathcal A_k(C,D))=
 \{T:K_C\to K_D\text{ complex linear}\mid
         T K(F_C)=K(F_D)T\}.
\]
Each minimal identity piece has trace one, including on the geometric
union. The full primitive fibre can be taken **inside the original
endomorphism cut**, with no repeated control copies. There is a finite
certificate of completion for any finite list of curves over a finite field.
Its search uses algebraic relations and the genera from coherent
presentations, without measuring any time trace or projection weight.
This is termination, not a practical bound on cost.

**Arrows and equivalence.** All maps are covariant, with Hilbert adjoints.
A base-stage realization uses stage-defined columns. There are unitary
comparisons through every tower, including mergers of scalar blocks.
No literal inclusion of the selected column spaces under extension is
required. Unmarked natural unitary freedom on a fixed stage is one
phase per represented simple type. The finite filters, label control
and coherent linear combinations of P08.11 are still resources.

**Dependencies.** Local P08.10 at `cf1610d`
[indexed action](indexed.md#proof), P08.11 at `3629279`
[finite control](finite-control.md#choosing-frames),
P08.12 at `4e7d9c1` [stabilization](coalescence.md#proof),
P08.13 at `795985a` [Boolean test](kernel.md#proof)
and P08.14 at `e975876` [identification](jacobian.md#proof).
External [source T](sources.md#jacobian-comparison-after-construction)
for the centre and the size of the full rational algebra. The
centre-and-size test is also the comparison proposed in
[P06.3](../../06-motives/astra/detectors.md) at `201f174`.
We use no output of that phase.

### Proof

**⟨1⟩1.** On a finite list form the direct sum $H=\bigoplus_C K_C$,
the block algebra $A=(\mathcal A_k(C,D))_{D,C}$ acting on $H$ and
the block diagonal $F$ of graph arrows. For any **generated** unital
dagger subcategory containing these steps, the analogous algebra $B$
satisfies
\[
   B=\operatorname{End}(H)^F
   \quad\Longleftrightarrow\quad
   Z(B)=\mathbb C[F]\ \text{ and }\
   \sum_{\lambda}r_\lambda=\dim H ,
\]
where $r_\lambda$ are the matrix sizes of its simple blocks, counted
once each. The named object projections are included. For $H=0$
use empty sums and the zero unital algebra.

**Proof.** By P08.8 ⟨1⟩7 the indicated $F$ is central at this stage.
P08.10 ⟨1⟩1–4 and ⟨1⟩7, applied to the restricted category, write
$B=\bigoplus_\lambda M_{r_\lambda}(\mathbb C)\otimes I_{m_\lambda}$
on $H$ in a unitary frame, with $r_\lambda=\sum_C r_\lambda(C)$
and positive integers $m_\lambda$.

> **⟨2⟩1.** The two right conditions mean that the scalar actions
> of $F$ on distinct blocks are distinct and every $m_\lambda=1$.
>
> **Proof.** Commuting with the matrix units forces each central block
> to be scalar. Polynomials in a list of scalars separate the positions
> exactly when the scalars are distinct, by interpolation. Also
> $\dim H=\sum_\lambda r_\lambda m_\lambda$, giving the second test.
>
> **⟨2⟩2.** These conditions suffice and are necessary.
>
> **Proof.** With distinct scalars a commuting endomorphism is arbitrary
> within each scalar space and zero between them. The algebra $B$
> fills those spaces exactly when $m_\lambda=1$. If a scalar repeats,
> a nonzero map between the corresponding summands commutes with $F$
> but is absent from $B$.
>
> **⟨2⟩QED.** Use ⟨2⟩1–2. This sufficiency argument has used no T.

**⟨1⟩2.** The full algebra $A$ passes both tests.

**Proof.** By P08.14 ⟨1⟩2–5 the blocks and all their products identify
$A$ with $\operatorname{End}^0_k(J)\otimes_{\mathbb Q}\mathbb C$
for $J=\prod_C J_C$, carrying $F$ to $\pi_J$. This uses the
inclusions and projections of the abelian product, for which the
sum of the individual inclusion-projection composites is identity.

> **⟨2⟩1.** $Z(A)=\mathbb C[F]$.
>
> **Proof.** Use T(3) with the abelian variety $J$ over the specified
> finite field. Centre commutes with scalar extension because it
> solves the finite linear system of commuting with a rational
> basis, and scalar extension preserves the kernel.
>
> **⟨2⟩2.** The sum of the matrix sizes of $A$ is $2\dim J$.
>
> **Proof.** By T(1) split $J$ up to $k$-isogeny as a product of
> pairwise nonisomorphic simple types $S$ with multiplicities $n_S$.
> Between distinct simple types a map has zero image or would be an
> isomorphism, so the rational algebra splits as
> $\prod_S M_{n_S}(E_S)$ with division algebras
> $E_S=\operatorname{End}_k^0(S)$. Let $L_S$ be their centres.
> For each $S$, the complexified centre has $[L_S:\mathbb Q]$
> scalar factors: by T(2) it is generated over $\mathbb Q$ by
> $\pi_S$ with a separable minimal polynomial. The corresponding
> pieces of the complexified matrix algebra each have dimension
> $n_S^2[E_S:L_S]$ by extending an $L_S$-basis. Each is a single
> full matrix algebra by P08.10 ⟨1⟩3–4 and its one-dimensional
> centre. Thus the sum of their sizes equals
> $n_S[L_S:\mathbb Q]\sqrt{[E_S:L_S]}=2n_S\dim S$ by T(2).
> Sum over $S$. An isogeny is finite surjective and preserves
> dimension, so this gives $2\dim J$.
>
> **⟨2⟩QED.** Since $\dim J_C=g_C$ by J1 as used in P08.14,
> this sum is exactly $\dim H$. Use ⟨2⟩1.

**⟨1⟩3.** All Frobenius intertwiners are represented and no auxiliary
multiplicity factor is needed.

**Proof.** Apply ⟨1⟩1–2 and compress by the two named object
projections. Every minimal projection has trace one by ⟨1⟩1 /
⟨2⟩1 and P08.10 ⟨1⟩4, also for the single-object algebra.
Any geometric minimal projection occurs at a finite stage since it
uses finitely many labels. It is minimal there by inclusion. Conversely
a finite-stage minimal projection cannot split later since its trace
is one and all nonzero projections have positive integral trace.
P08.10 ⟨1⟩7 now gives the asserted phase freedom.

**⟨1⟩4.** There are stage-local column realizations and coherent
unitary transitions between them.

**Proof.** Use P08.10 once on the geometric category. For every class
$\Sigma$ choose the common representative $p_\Sigma$ of that proof.
Each has trace one by ⟨1⟩3.

> **⟨2⟩1.** At stage $k$ take on each $C$ one minimal projection
> $p_{\lambda,C}$ in each block of $\mathcal A_k(C,C)$. The direct
> sum of the right-cut columns
> \[
>   H_{C,k}=\bigoplus_\lambda\mathcal A_k(C,C)p_{\lambda,C}
>                 \ \subset\ \mathcal A_k(C,C)
> \]
> is orthogonal and has dimension $2g_C$.
>
> **Proof.** Different blocks multiply to zero. A column in an
> $r$ by $r$ block has dimension $r$. Use ⟨1⟩2 with this single
> curve. Here the column is a left module selected by a projection
> on the right.
>
> **⟨2⟩2.** There is an isometry $W_{C,k}$ from this sum onto the
> common geometric fibre.
>
> **Proof.** For each chosen $p_{\lambda,C}$ take a geometric partial
> isometry $u_{\lambda,C}$ from its representative $p_\Sigma$ onto
> it by P08.10 ⟨1⟩2–3 and ⟨1⟩3 above. Send $w$ in that column to
> $w u_{\lambda,C}$. Cyclicity and $u u^\dagger=p_{\lambda,C}$
> preserve its products. Even if two columns join the same geometric
> class, their ranges in $C$ lie under distinct orthogonal stage
> central projections. Thus their products remain zero. Both spaces
> have dimension $2g_C$.
>
> **⟨2⟩3.** The induced action
> $W_{D,k}^\dagger K(X)W_{C,k}$ for $X:C\to D$ over $k$ can be
> realized by stage arrows alone.
>
> **Proof.** Match the two objects' blocks using the category over
> $k$. If a block is absent in $D$, all corresponding columns
> map to zero. Otherwise the formula on it is
> $w\mapsto Xw u_{\lambda,C}u_{\lambda,D}^\dagger$.
> The last connector lies in the corner from $p_{\lambda,D}$
> to $p_{\lambda,C}$. This corner contains a nonzero stage arrow
> by the meaning of matching blocks. Its geometric dimension is
> one by minimality and P08.10 ⟨1⟩2, so the connector belongs
> to the complex stage span. Any stage choice of coherent normalized
> connectors from a common representative gives the same realization
> up to P08.10 ⟨1⟩7.
>
> **⟨2⟩QED.** Between two stages $k\subset k'$ use
> $W_{C,k'}^\dagger W_{C,k}$. The middle factors cancel in successive
> transitions. By ⟨2⟩3 all arrow squares commute and by P08.10
> ⟨1⟩6 the step changes by the appropriate power. These are
> isometries of selected columns, not necessarily literal inclusions
> of those columns in the common endomorphism algebra.

**⟨1⟩5.** The criterion gives a terminating search on any finite
curve list at a specified finite stage.

**Proof.** Start with the graph steps, identities and daggers.

> **⟨2⟩1.** Span data over the specified curves can be enumerated
> with finite witnesses.
>
> **Proof.** Enumerate finite principal covers of the standard
> affine charts, finite free algebra tables on each cover, overlap
> isomorphisms and inverse maps with the cocycle equations.
> Covers are witnessed by expressions for one in the ideal of the
> covering functions. Associativity, commutativity, units and overlap
> identities are polynomial equalities in localizations. This constructs
> a total finite locally free scheme over each end. Enumerate also
> isomorphisms between the two total presentations with inverse
> by maps of coordinate rings on finite principal refinements.
> Maps land in proposed target opens by exhibiting the required
> invertibilities. Compare restrictions on common refinements and
> witness the identity on the two composites. Such maps and overlap
> equalities are finite data: every preimage of a chart can be
> covered by principal opens, finite subcovers suffice on the
> Noetherian schemes, and equality of regular functions on an affine
> chart is equality in its presented ring. A map into two target
> charts is compared in their intersection using the supplied
> transitions. These tests are sound by affine gluing and every
> finite locally free span has such data by local freeness.
> Enumerate by total description length including certificates,
> so failed searches never block a valid later presentation.
>
> **⟨2⟩2.** The two conditions of ⟨1⟩1 can be checked at each
> finite stage of enumeration without reading the traces in question.
>
> **Proof.** Use P08.11 ⟨1⟩1–3 with the Boolean substitution of
> P08.13 ⟨1⟩6. Stop the frame algorithm **before** its weight
> measurement. The centre is the solution of linear commutation
> equations. The powers of $F$ span a computable algebra by iterating
> until their span stabilizes. Count equivalent pieces in the
> algebraic splitting for the matrix sizes. Obtain $g_C$ as
> $\dim H^1(\mathcal O_C)$ by P08.4 applied to the separate input
> curve and ordinary finite linear elimination. No time comparison
> or genus-dependent polynomial for Frobenius enters these tests.
>
> **⟨2⟩3.** The search eventually succeeds and cannot stop early
> with missing intertwiners.
>
> **Proof.** The full algebra is finite-dimensional by P08.10
> ⟨1⟩2. Finitely many individual span words span it, so some
> enumerated stage contains them all. It then passes by ⟨1⟩2.
> If an earlier stage passes, ⟨1⟩1 gives the full commutant already.
>
> **⟨2⟩QED.** On success the control counts are all one by ⟨1⟩3.
> Apply P08.11 ⟨1⟩5–7 to the resulting columns. P08.12 ⟨1⟩6
> also supplies a finite extension for the whole geometric algebra
> on this list, taking a common multiple of its pairwise bounds.

**⟨1⟩QED.** The implication from the two certificate tests to fullness
is internal. The assertion that all full finite-field span algebras
pass uses T in ⟨1⟩2. Steps ⟨1⟩3–5 give the removal of repeated
controls, coherent stages and the finite stopping rule. None of those
conclusions is used to prove the earlier norm or weight theorem.

### Diagnostics and limits

A scalar block acting twice passes the centre test with a scalar step
but fails the size test. Two distinct one-dimensional blocks at the same
time value pass the size test but fail the centre test. After extending
the field to coalesce two eigenvalues one must search for the new
connecting arrows. Iterating only the old step loses them. The
exhaustive presentation search, possible auxiliary fields and heralded
coherent controls are real costs. No direct recovery of all these
resources from four anonymous settings is asserted.
