# Which changes of laboratory preserve exchange?

P05.absolute@1 · D.Law, D.View, D.Map · P05.1 v1 · 2026-12-29 ·
GPT-6.3 Astra · Proposed, pending signed different-model review.

## P05.1 · Maximal comparison class from two readings

**Inputs.** H and K range over nonzero finite complex Hilbert spaces, inner
products linear in slot two. Write $M(H)=\operatorname{End}(H)$,
$D(H)=\{\rho\ge0:\operatorname{Tr}\rho=1\}$. Supply the following hypotheses.

* **Hlab** · An anonymous preparation of each density operator, reproducible
  independently on request. A candidate comparison is any function
  $f:D(H)\to D(K)$, applied to each slot. No affinity, continuity, alphabet,
  linear lift, ancilla or dimension relation is promised.
* **Hpair** · For all supplied $\rho,\sigma$ the real number
  $\operatorname{Tr}(\rho\sigma)$ is unchanged.
* **Horient** · For all supplied $\rho,\sigma,\tau$ the oriented complex
  number $\operatorname{Tr}(\rho\sigma\tau)$ is unchanged. The sign of the
  imaginary quadrature is shared. In a second version replace Horient by
  **Htwo** · $f$ extends to a complex linear map $F:M(H)\to M(K)$ with
  $\mathrm{id}_{M_2}\otimes F$ positive.

**Output.** Under Hlab and Hpair, either Horient or Htwo is equivalent to
$f=\operatorname{Ad}_u$ on states, for a linear isometry $u:H\to K$,
$\operatorname{Ad}_u(X)=uXu^\dagger$. The fibre of lifts is exactly
$U(1)u$. Thus the largest allowed category of such changes is the category
of isometries modulo phase. A phase reference for an open arm chooses a
lift. If $\dim H>\dim K$ the fibre is empty.

**Laws and equivalence.** Exact equality of density comparisons. Composition
is covariant. Tensor uses independently supplied registers, with the
extension to entangled states determined by linearity. The dual action on
effects is compression, contravariant. The single-wire comparison has no
label attached to an arithmetic map.

**Depends.** None. The observations are supplied. Their implementation is
checked directly below. Only finite matrix arithmetic is used.

**⟨1⟩1.** The two indicated readings are closed exchange readings.

**Proof.** If $L$ cyclically sends $x_1\otimes\cdots\otimes x_k$ to
$x_2\otimes\cdots\otimes x_k\otimes x_1$, summing diagonal entries of
$L(X_1\otimes\cdots\otimes X_k)$ gives
$\sum_{i_1,\ldots,i_k}(X_1)_{i_k i_1}(X_2)_{i_1 i_2}\cdots
(X_k)_{i_{k-1} i_k}=\operatorname{Tr}(X_1\cdots X_k)$.
With a plus control and $L$ on the one arm, the control's lower left entry
is half this number for product density inputs. Measuring Pauli $X,Y$
gives its real and imaginary parts. For $k=2$ only $X$ is needed.

**⟨1⟩2.** Hpair forces a unique trace-preserving, adjoint-preserving
complex-linear Hilbert–Schmidt isometry $F$ extending $f$.

**Proof.** Consider finite formal complex combinations of the preparations.

> **⟨2⟩1.** States span $M(H)$.
>
> **Proof.** In an orthonormal basis the projectors onto $e_i$ supply the
> diagonal matrix units. The projectors onto
> $(e_i+e_j)/\sqrt2,(e_i+i e_j)/\sqrt2$ and the diagonals supply both
> off-diagonal units by addition and complex scalar multiplication.
>
> **⟨2⟩2.** Every relation between states persists in the target.
>
> **Proof.** The squared Hilbert–Schmidt norm of $\sum_i c_i\rho_i$ is
> $\sum_{i,j}\bar c_i c_j\operatorname{Tr}(\rho_i\rho_j)$.
> Hpair preserves it, and zero norm is equivalent to zero in either matrix
> space.
>
> **⟨2⟩QED.** The extension exists and is unique by ⟨2⟩1–2. The same
> pairings give the isometry. States have trace one and are self-adjoint,
> so linear extension preserves trace and commutes with the adjoint.

**⟨1⟩3.** The range of $F$ is the entire corner $P M(K)P$ for an
orthogonal projection $P$ of rank $d=\dim H$.

**Proof.** Fix the basis of ⟨1⟩2 / ⟨2⟩1 and write $E_{ij}=|e_i\rangle
\langle e_j|$.

> **⟨2⟩1.** The $F(E_{ii})$ are projectors onto mutually orthogonal unit
> vectors $v_i$.
>
> **Proof.** Each density matrix has nonnegative eigenvalues of sum one.
> The sum of their squares is one by Hpair on a repeated input.
> Thus only one eigenvalue is nonzero. Pairing two different projectors
> gives $|\langle v_i,v_j\rangle|^2=0$.
>
> **⟨2⟩2.** Every $f(\rho)$ is supported by $P=\sum_i F(E_{ii})$.
>
> **Proof.** $\operatorname{Tr}(P f(\rho))=\operatorname{Tr}\rho=1$
> by Hpair. Every positive eigenvector term with positive weight must
> therefore have unit projection norm for a normalized eigenvector.
>
> **⟨2⟩QED.** Extend the inclusion linearly by ⟨1⟩2. The image and corner
> both have complex dimension $d^2$ by injectivity and the rank of $P$.

**⟨1⟩4.** In the Horient case $F$ is multiplicative.

**Proof.** Extend the triple identity trilinearly by ⟨1⟩2. The difference
$F(A)F(B)-F(AB)$ pairs to zero with every $F(C)^\dagger$ under trace by
the triple and pair identities. It lies in the corner of ⟨1⟩3. Choose
$F(C)$ equal to that difference to conclude that its squared norm is zero.

**⟨1⟩5.** In the Htwo case $F$ is also multiplicative.

**Proof.** Use the unique extension of ⟨1⟩2 and the vectors of ⟨1⟩3.

> **⟨2⟩1.** $F(E_{ij})=a_{ij}|v_i\rangle\langle v_j|$ with
> $|a_{ij}|=1$, $a_{ii}=1$.
>
> **Proof.** Apply Htwo to the positive block matrix
> $(E_{kl})_{k,l=i,j}$, the outer product of the column $(e_i,e_j)$.
> Each vector in the kernel of either diagonal block, placed in that
> summand, has zero quadratic form and hence belongs to the kernel of
> the positive block matrix. This forces the indicated supports.
> Hilbert–Schmidt isometry gives the modulus.
>
> **⟨2⟩2.** There are phases $b_i$ with $a_{ij}=b_i\bar b_j$.
>
> **Proof.** The image of the projector on $d^{-1/2}\sum_i e_i$ is pure
> by Hpair and has matrix $(a_{ij}/d)$ in the $v_i$ basis. Write its
> unit vector as $d^{-1/2}\sum_i b_i v_i$ and use the diagonal entries.
>
> **⟨2⟩QED.** The coefficients multiply as matrix units by ⟨2⟩2, giving
> multiplicativity on the basis and therefore everywhere.

**⟨1⟩6.** A multiplicative extension here is implemented by an isometry,
unique up to one phase.

**Proof.** Take $u e_i=F(E_{i1})v_1$. By ⟨1⟩2–5 the inner products are
$\langle v_1,F(E_{1i}E_{j1})v_1\rangle=\delta_{ij}$ and
$|u e_i\rangle\langle u e_j|=F(E_{i1})F(E_{11})F(E_{1j})=F(E_{ij})$.
Two implementations agree on all rank-one diagonal units, so their columns
differ by phases. Agreement on each $E_{i1}$ makes these phases equal.

**⟨1⟩7.** All isometries pass both tests, compose, and give the claimed
tensor and dual actions.

**Proof.** Cancel $u^\dagger u=1$ in products and use trace cyclicity.
Conjugation by $1\otimes u$ is positive on every ancilla. Identities act
as identities, $\operatorname{Ad}_v\operatorname{Ad}_u=\operatorname{Ad}_{vu}$
and on tensor units the product action is $\operatorname{Ad}_{u\otimes v}$.
Product matrices span the full tensor algebra, forcing this extension.
The trace dual $Y\mapsto u^\dagger Yu$ reverses composites. All these maps
are unchanged by the lift phase.

**⟨1⟩QED.** Steps ⟨1⟩2–6 force the implementation, and ⟨1⟩7 supplies the
converse and laws. Step ⟨1⟩3 excludes smaller targets. Maximality means
including every test-preserver. No assertion that a particular network
implements all such arrows is needed.

## Boundary and use

**Adapter.** P01 can use the projective comparison and the oriented triple
as a test of D.View. P04 can implement the two readings by ⟨1⟩1 with one
control qubit and one controlled cycle per shot. A coherent superposition
of different wire counts needs extra phase data. The test assumes access
to all densities, or a separately justified extension, beyond the four
specific readouts of programme §3.

**Failure test.** Transposition preserves every pair reading. In dimension
two use vectors $e_1,(e_1+e_2)/\sqrt2,(e_1+i e_2)/\sqrt2$ in that order.
The triple is $(1+i)/4$ by multiplying the three overlaps and conjugates
under transposition. Thus Hpair alone cannot fix complex orientation.
For a nontrivial composite include two coordinates into three, rotate and
include into five. Step ⟨1⟩7 predicts the same two readings in every frame.

**Open.** Recovering the preparation and quadrature hypotheses from an
arbitrary sparse laboratory signature. Neither copying unknown states nor
a coefficient field for the arithmetic input has been inferred.
