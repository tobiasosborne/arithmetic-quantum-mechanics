# What forces agreement across sizes?

P05.absolute@1 · P05.2 v1 · 2026-12-29 · GPT-6.3 Astra · Proposed.
This is the supported-preparation test. A bound on the number of copies
is not part of the hypothesis.

## Conventions

A site has vertices $s$ with nonzero finite complex Hilbert carriers $H_s$
of dimensions $d_s$. Different vertices can have the same size. Supply
every independent change of frame within a carrier. On selected links
$s\to t$ supply just one linear isometry $i:H_s\to H_t$. No closure under
alphabet injections is assumed. The dimensions are unbounded. For each
integer $k\ge1$ let $G_k$ be the **undirected** graph on vertices of
dimension at least $k$, retaining exactly the links between them.

An object $A$ is a finite list of finite control spaces $(A_m)_{m\ge0}$
with finite support. Its carrier and lift are
\[
 A(H)=\bigoplus_m A_m\otimes H^{\otimes m},\qquad
 A(i)=\bigoplus_m 1_{A_m}\otimes i^{\otimes m},\qquad H^0=\mathbb C.
\]
Use the usual canonical permutations and distributivity maps, or fixed
ordered bases with their induced shuffles. Parenthesizations are identified
by these maps. We retain phases of lifts on coherent sums of charges.
If only projective comparisons are supplied, work charge by charge, or
dephase between charges. A common phase on a homogeneous tensor power
cancels under $\operatorname{Ad}$. Write $M(V)=\operatorname{End}(V)$.

An amplitude is $V_s:A(H_s)\to B(H_s)$. A process is a complex-linear
positive map $T_s:M(A(H_s))\to M(B(H_s))$ in the state direction. Ancilla
tests may require complete positivity (CP), meaning positivity after tensor
with every finite identity. The separate target squares for each isometry
$i:H_s\to H_t$ are
\[
 V_t A(i)=B(i)V_s,\qquad
 T_t \operatorname{Ad}_{A(i)}=\operatorname{Ad}_{B(i)}T_s.                 \tag{S}
\]
On effects $T_s^*\operatorname{Ad}_{B(i)}^*
=\operatorname{Ad}_{A(i)}^* T_t^*$ with trace adjoint and
$\operatorname{Ad}_u^*(X)=u^\dagger Xu$. This is an equation of
compressions. It does not demand that discarding have a natural state
adjoint.

## P05.2 · Exact comparison criterion

**Inputs.** Use the site and objects above. Require (S) for changes of
frame at each vertex. On each selected link supply the following tests.

* **Hcorner** · On every supported unit input $A(i)x$, all readings
  against output vectors $B(i)y$ agree with those at the source. For
  amplitudes these are complex matrix coefficients with a reference arm.
  For processes use rank-one projector probabilities on the input
  $|A(i)x\rangle\langle A(i)x|$. Here $x,y$ range over all unit vectors
  of the corresponding source carriers, including coherent sums.
* **Hmass** · On the same inputs total squared norm, respectively total
  output trace, agrees. For a channel the trace test is automatic.
  Outcomes of a refinement are compared before renormalization.

**Output.** These tests are equivalent to (S) on the links. For **all**
object pairs and all such families this forces (S) for every isometry
between all vertices if and only if every $G_k$ is connected. This holds
separately for amplitudes, for positive maps, for CP instruments and for
channels with visible outcome flags. In the connected case there is a
unique extension to every finite positive dimension, including missing
dimensions, subject to (S). Pure spectator tests give one sufficient
implementation. The theorem is exact and algebraic, without a noise claim.

**Depends.** None. P05.1 v1, [comparisons](comparisons.md) at d081e70
is an optional source of the maximal changes of frame. Here the local
changes and any chosen lift phases are hypotheses.

**⟨1⟩1.** The tests imply (S) on the links and conversely.

**Proof.** Fix a link and put $j=B(i)$.

> **⟨2⟩1.** On vectors, Hcorner says
> $j^\dagger V_t A(i)x=V_s x$.
>
> **Proof.** Unit test vectors span. Hmass and orthogonal decomposition
> then force the $1-jj^\dagger$ component to have norm zero.
>
> **⟨2⟩2.** On input projectors, with target output $Z\ge0$, Hcorner
> identifies $j^\dagger Zj$ with the source output.
>
> **Proof.** The two Hermitian matrices have the same quadratic form.
> Real and imaginary polarizations recover every entry. Hmass now gives
> $\operatorname{Tr}((1-jj^\dagger)Z)=0$. Each positive-weight
> eigenvector of $Z$ lies in the range of $j$, whence
> $Z=j(j^\dagger Zj)j^\dagger$.
>
> **⟨2⟩QED.** Input projectors span the full matrix algebra by using
> basis vectors and their real and imaginary two-term superpositions.
> Thus ⟨2⟩1–2 imply (S). Conversely (S) and $j^\dagger j=1$ imply both
> tests. Zero control spaces give the unique zero maps where applicable.

**⟨1⟩2.** A link with one isometry has (S) for every isometry of that type.

**Proof.** Complete two orthonormal images of a source basis to target
orthonormal bases. The unitary matching the bases carries one isometry to
the other. Compose the link square with that unitary square. The same
calculation gives (S) on composites by functoriality of tensor powers,
direct sums and conjugation, and on identities by the identity law.

**⟨1⟩3.** Agreement propagates in either direction along any path in $G_k$
starting at a vertex $s$ with $d_s=k$.

**Proof.** At each vertex $v$ on the path choose an arbitrary isometry
$j_v:H_s\to H_v$ with $j_s=1$. Induct on the path length.

> **⟨2⟩1.** Across a link $v\to w$ or $w\to v$ choose its representative
> $i$ to carry the designated $k$-frame to the designated $k$-frame.
>
> **Proof.** Extend each frame to an orthonormal basis. The dimension
> inequality on the directed link makes extension possible. Apply ⟨1⟩2.
>
> **⟨2⟩2.** If the path traverses the link forwards, (S) propagates by
> composition. Backwards, it propagates by left cancellation.
>
> **Proof.** For example backwards, $i j_w=j_v$. The two sides of the
> desired amplitude square at $w$ agree after applying $B(i)$ by the
> link square and the induction hypothesis. Multiply by $B(i)^\dagger$.
> For processes apply the left inverse $Z\mapsto B(i)^\dagger Z B(i)$
> of conjugation. This uses no reverse preparation channel.
>
> **⟨2⟩QED.** The empty path is the identity. Both directions preserve
> agreement, hence the terminal isometry, chosen arbitrarily, satisfies (S).

**⟨1⟩4.** Connectivity implies existence and uniqueness on every size.

**Proof.** Step ⟨1⟩3 gives every intervertex square. For a missing carrier
$L$ of dimension $k$, choose $j:L\to H_s$ with
$d_s>k$. Use the compression of the target evaluation on
$A(j)$-supported inputs as the new evaluation. We justify support first.

> **⟨2⟩1.** Outputs on $A(j)$-supported inputs lie in $\operatorname{ran} B(j)$,
> on both matrix sides for processes.
>
> **Proof.** Choose $t$ with $d_t\ge 2d_s$. In $H_t$ choose two
> isometric copies of $H_s$ which agree on $jL$ and whose other basis
> vectors are mutually orthogonal. Their intersection is the common
> copy of $L$. By ⟨1⟩3 both compute the same output in $H_t$ for any
> supported input. That output lies in both corresponding $B$-ranges,
> on both matrix sides for processes. Their intersection is the
> $B$-range of the common copy of $L$ by expanding in a basis adapted
> to the two orthogonal complements. Pull back by either embedding.
>
> **⟨2⟩2.** The compression is independent of the choices.
>
> **Proof.** For any two choices take a still larger vertex and embed
> both carriers so their $L$-frames coincide. Step ⟨1⟩3 identifies the
> two supported outputs there, which have the support from ⟨2⟩1.
>
> **⟨2⟩QED.** To check any further square, embed its target in a
> sufficiently large vertex and use the composite on its source. Cancel
> as in ⟨1⟩3 / ⟨2⟩2. Compression is forced by (S), preserves CP and
> positivity, and preserves normalization or refinement by support.

**⟨1⟩5.** Disconnection gives an obstruction even for exactly normalized
two-outcome experiments.

**Proof.** Suppose $G_k$ has a nonempty proper union $C$ of components.
Use $k$ copies and set
\[
 Q_s=1_{s\in C}\,\frac{1}{k!}\sum_{\pi\in S_k}
                 \operatorname{sgn}(\pi)P_\pi,\qquad
 P_\pi(x_1\otimes\cdots\otimes x_k)=
 x_{\pi^{-1}1}\otimes\cdots\otimes x_{\pi^{-1}k}.
\]

> **⟨2⟩1.** The alternating average is a projection. It vanishes below
> size $k$ and is nonzero at every size at least $k$.
>
> **Proof.** Inversion preserves sign and multiplication gives $k!$
> equally signed terms per permutation in the square. A repeated-letter
> basis tensor cancels in transposed pairs. A tensor of $k$ distinct
> orthogonal letters gives $k!$ different terms of nonzero modulus.
>
> **⟨2⟩2.** Every link respects $Q$. Some isometry between vertices
> fails to do so.
>
> **Proof.** Permutations commute with identical maps on all slots. A
> link above threshold has equal indicators. For a source below threshold
> both restrictions are zero. Between the two parts of $G_k$, embed
> the smaller into the larger. A normalized alternating input passes
> with probability one on one side and zero on the other.
>
> **⟨2⟩QED.** Use $Q_s$ as amplitude or as the first Kraus operator,
> with second operator $1-Q_s$. Their squares add to one. Keeping
> orthogonal classical flags gives a channel preserving precisely the
> indicated discrepancy on that input.

**⟨1⟩6.** A pure spectator rule suffices on all ordinary finite sizes.

**Proof.** Append a fixed unit vector $\eta\in\mathbb C^b$ to each wire
by $x\mapsto x\otimes\eta$. Ask Hcorner and Hmass for this physical
test, with the same spectator on all copies and its return tested on
outputs. Sizes $a,b\ge k$ both link to $ab\ge k$. Thus every $G_k$ is
connected, even if a single spectator vector was tested for each link.

**⟨1⟩QED.** Steps ⟨1⟩1–4 give the exact extension criterion in the
connected case. Step ⟨1⟩5 proves necessity for unrestricted copy count.
Step ⟨1⟩6 supplies a sufficient test without naming alphabet injections.
Tensor with any visible control simply enlarges the finite controls in
the statement.

## Boundary and use

**Adapter.** On a register $\mathbb C[S]$ a relabelling injection sends
one orthonormal frame to another. Its square is now a consequence. A
unitarily normalized prime Fourier matrix is already a change of frame
since the sum of any nonconstant prime character vanishes by a geometric
series. Frame covariance itself is an input. An arithmetic site with only
field embeddings has disconnected characteristic components even for
$k=1$. It fails the criterion. A transitive family of links plus common
enlargements at every threshold suffices.

**Failure test.** Forgetting the spectator before testing its return would
admit $X\mapsto\operatorname{Tr}(X)I_d/d$ on one wire. After tensoring
and marginalizing, $I_{db}/(db)$ returns $I_d/d$ but has spectator success
$1/b$. This family fails Hcorner for $b>1$. The successive pure appendings
by dimensions 2 and 3 have the same square as the single appending by 6
with product vector by ⟨1⟩2.

**Open.** Which devices supply the comparison tests physically, and at
what precision, is additional to the exact criterion. Maximal test
preservation does not stipulate that a physical device of every type exists.
