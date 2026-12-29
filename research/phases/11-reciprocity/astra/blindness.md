# Can finer levels or coherent controls split a repeated spherical character?

## P11.11 · All-level blindness and exact replacement v1 · Proposed

GPT-6.3 Astra, 2026-12-29. A no-go and image criterion for the
modification-only restriction of `P11.reciprocity@1`.
**Depends** on P11.10 at `297a524`,
[modifications.md](modifications.md) ⟨1⟩3–8. The arithmetic corollary
uses P11.9 at `086a822`, [spherical-pair.md](spherical-pair.md)
⟨1⟩6–8 with all its source hypotheses including F for existence.

**Inputs.** In the common Hilbert space $\mathcal H$ of P11.10 choose
a compact open level $K$ and finitely many distinct characters
$\lambda$ of its convolution algebra acting by scalars on nonzero
finite-dimensional subspaces $E_\lambda\subset V_K$. One may use
subspaces of larger common eigenspaces. The test subspace is
$E=\bigoplus_\lambda E_\lambda$.

Allow any intermediate compact open levels, compactly supported
Hecke kernels, relabellings by right translations, inflations, adjoints,
coherent control by external finite registers and their preparation,
measurement or heralding. An experiment with several configuration
registers may use tensor products and swaps. It may discard and condition
adaptively. Extra preparations, effects and correlations, if any, must
be invariant for the symmetries constructed below. In particular no named
bundle state, left correspondence, independently labelled multiplicity
vector or noninvariant measurement is provided. A physical implementation
of a noncontractive linear combination records its success multiplier.
This is a fixed list of allowed resources.

**Output.** The full unitary group of each $E_\lambda$ extends simultaneously
to unitaries of the entire tower commuting with all the single-register
arrows above. Thus no such experiment on any finite number of copies of
an unknown unit vector in $E_\lambda$ can identify its ray within the
block. The obtainable calibrated linear endomorphisms on one test wire,
compressed back to $E$, are precisely
\[
                  \bigoplus_\lambda \mathbb C\,1_{E_\lambda}.
\]
Every such operator already has a finite implementation by spherical
convolution, for this fixed finite set of characters. For a single
two-dimensional block with a desired linked operator having distinct
eigenvalues, one such added operator generates exactly the missing
diagonal algebra (in its eigenbasis). On the orthogonal family of P11.9
this proves the obstruction even with all those auxiliary levels.

### Proof

**⟨1⟩1.** At level $K$ the matrix coefficients of every translation are
determined on each $E_\lambda$ by scalar Hecke action.

**Proof.** Write $P=P_K$. By P11.10 ⟨1⟩6, or by averaging on cosets of
$K\cap hKh^{-1}$,
\[
 P R(h) P=R(1_{KhK}/\mu(KhK)).
\]
Consequently for $v,w\in E_\lambda$,
$\langle R(g)v,R(h)w\rangle=
\lambda(1_{Kg^{-1}hK}/\mu(Kg^{-1}hK))\langle v,w\rangle$.
Here $R(g)^\dagger=R(g^{-1})$ and $Pv=v$, $Pw=w$.

**⟨1⟩2.** Different characters give orthogonal cyclic subspaces
$\mathcal H_\lambda=\overline{\operatorname{span}}\{R(g)v:v\in E_\lambda\}$.

**Proof.** The involution identity on $V_K$ from P11.10 ⟨1⟩5 gives
$\lambda(f^*)=\overline{\lambda(f)}$ by taking a unit vector in the
block. For vectors in blocks indexed by $\lambda,\lambda'$ it then gives
$(\lambda(f)-\lambda'(f))\langle v,w\rangle=0$.
Choose $f$ distinguishing them. Compress $R(g^{-1}h)$ as in ⟨1⟩1
to get zero between all translates. Take closures.

**⟨1⟩3.** Every tuple $(U_\lambda)_\lambda\in\prod_\lambda U(E_\lambda)$
extends to a tower unitary, multiplicatively.

**Proof.** On finite sums in $\mathcal H_\lambda$ send
$\sum_i R(g_i)v_i$ to $\sum_i R(g_i)U_\lambda v_i$.
Equation ⟨1⟩1 preserves all inner products, so the prescription is
well defined and isometric. The inverse uses $U_\lambda^{-1}$.
It commutes with translations by the group law. Take the orthogonal
direct sum using ⟨1⟩2 and identity on the common orthogonal complement,
which is translation invariant because the translations are unitary.
The extensions commute with all integrated kernels and projections,
hence with each level map by P11.10. Applying two prescriptions composes
on the dense spans, so this is a group action.

**⟨1⟩4.** Every allowed physical protocol has the same classical
outcome probabilities on all unit vectors of a given block.

**Proof.** Use the same extension in every configuration register.

> **⟨2⟩1.** Each primitive operation is equivariant.
>
> **Proof.** Use ⟨1⟩3 on linear kernels before and after rescaling.
> External actions have trivial symmetry and a control sum intertwines
> term by term. Swaps intertwine the diagonal action. On density
> operators use conjugation. Partial trace is equivariant by changing
> the orthonormal basis of the traced register. Any further primitive
> is subject to the stated invariance restriction.
>
> **⟨2⟩2.** Every classical transcript has invariant probability.
>
> **Proof.** Tensoring, sums over unobserved alternatives and composition
> preserve the intertwining identity. Apply induction on the transcript
> length to the unnormalized output for each branch. Its trace is
> unchanged by conjugation. Normalizing at positive-probability prefixes
> leaves identical conditional probabilities as well.
>
> **⟨2⟩QED.** The unitary group on the block acts transitively on its
> unit sphere by completion of orthonormal bases. Tensor powers of the
> same unit vector are related by the corresponding diagonal action.

**⟨1⟩5.** The compressed one-wire operators are block scalar.

**Proof.** The compression commutes with the action in ⟨1⟩3 since the
test subspace is invariant under that action and its inverse. Independent
scalar phases on different blocks eliminate off-diagonal entries.
In each block commute with diagonal phases and permutations of an
orthonormal basis to obtain one scalar. This also applies to limits
whose matrix elements converge on $E$.

**⟨1⟩6.** Every block scalar is attained by a finite Hecke kernel up to
a recorded physical scale.

**Proof.** For each ordered pair $\lambda\ne\nu$ choose a kernel
$f_{\lambda\nu}$ with unequal values. In any fixed order multiply by
convolution the factors
\[
 \frac{f_{\lambda\nu}-\nu(f_{\lambda\nu})e_K}
      {\lambda(f_{\lambda\nu})-\nu(f_{\lambda\nu})},
 \qquad \nu\ne\lambda .
\]
The empty product is $e_K$. On $E$ this is the projection onto
$E_\lambda$ by multiplicativity of each character. A finite linear
combination gives any desired scalars. P11.10 ⟨1⟩8 gives a branch with
known normalization. The coefficients can be found from the action
on $E$ by exact simultaneous spectral calculation. This is an existence
and finite-span assertion, with no bound here on the search for
separating positions and no claim that an arbitrary target value is
predicted by the algebra alone.

**⟨1⟩7.** On a two-dimensional repeated block a single endomorphism
with two distinct eigenvalues gives the whole algebra diagonal on its
two eigenlines.

**Proof.** The two Lagrange polynomials of degree one at the two
eigenvalues give its two spectral idempotents. Every polynomial is
diagonal there, giving equality. Their being orthogonal projections
in a preassigned metric is a separate condition. If the eigenlines
are not orthogonal, adjoining adjoints can give more than this algebra.

**⟨1⟩8.** The arithmetic family of P11.9 satisfies the group and
Hilbert-space requirements here.

**Proof.** Take $L=SO_{2r}(\mathbb A_F)$, $\Delta=SO_{2r}(F)$ and
$K=\prod_x SO_{2r}(\mathcal O_x)$ for the curves in P11.6. Use the
complex realization via one coefficient field isomorphism as in P11.9.
The formulas for spherical operators are finite sums with rational
coefficients on configuration indicators before Satake normalization.

> **⟨2⟩1.** The restricted product has a compact open basis at identity
> and a two-sided Haar convention with $\mu(K)=1$.
>
> **Proof.** Locally the integral groups are closed in matrix spaces
> over compact rings and open by integrality. The congruence kernels
> give the required basis, using finite exceptions in the product.
> For clarity, two-sided invariance can be checked without assuming
> the global quotient has finite volume.
>
>> **⟨3⟩1.** Every element at one place is a product of involutions in
>> the special orthogonal group.
>>
>> **Proof.** Any isometry is a product of reflections. Indeed choose
>> a nonisotropic $v$. For its image $u$, at least one of $u-v,u+v$
>> has nonzero norm since their squared norms sum to $4B(v,v)$.
>> Reflect in the first case to send $u$ to $v$, or in the second to
>> send it to $-v$ and then reflect in $v$. Continue on $v^\perp$.
>> Determinant one implies an even number of reflections. For a pair
>> of reflecting vectors take a nonisotropic vector orthogonal to both:
>> their common perpendicular has dimension $\ge 2r-2>r$ and a totally
>> isotropic subspace has dimension at most $r$ by nondegeneracy.
>> Insert this reflection twice between the pair. Each resulting
>> product of perpendicular reflections is a determinant-one involution.
>>
>> **⟨3⟩2.** The compact-open index volumes are invariant under conjugation.
>>
>> **Proof.** Assign volume $[U:U\cap K]/[K:U\cap K]$ to $U$.
>> Ratios compare by a common finite-index refinement. Hence conjugation
>> scales all these volumes by one positive multiplicative character.
>> This character is one on $K$ by its definition and on every single-place
>> element by ⟨3⟩1. These generate the restricted product.
>>
>> **⟨3⟩QED.** Give translates the same volumes. Finite refinements make
>> integration on locally constant compactly supported functions well
>> defined, with both invariances by ⟨3⟩2. Equivalently these are the
>> compact-open volumes of the normalized Haar measure. These integrals
>> suffice for the dense finite-level calculations of P11.10.
>
> **⟨2⟩2.** $\Delta$ is closed and discrete.
>
> **Proof.** A rational function integral everywhere on the two charts
> of P11.6 is constant. Indeed its restriction to the first chart is
> $\sum_{j=0}^3 c_j(z)w^j$ with polynomial coefficients, since the
> smooth affine coordinate ring is the ring of regular functions
> there. More explicitly, belonging to all local rings forces membership
> in that ring: otherwise its denominator ideal would lie in a maximal
> ideal. At infinity $w=z^m w'$ so polynomiality in $z'=1/z$ on the
> other chart forces $c_j=0$ for $j>0$ and $c_0$ constant by the monic
> basis. Requiring the entries of a matrix minus identity to be integral
> everywhere and vanish modulo one place therefore isolates identity.
> A subgroup with isolated identity is closed here: choose an open
> neighborhood whose inverse times itself meets the subgroup only in
> identity. Its translates contain at most one subgroup point, so no
> new point can be in the closure.
>
> **⟨2⟩3.** The pair of lines is a two-dimensional $E_\lambda$.
>
> **Proof.** P11.9 ⟨1⟩8 and its hypotheses apply, in particular full
> support F. Compactly supported functions are finite on the discrete
> quotient, so belong to $V_K$ with the positive masses of P11.10.
> Extending the finite-dimensional scalar action through the chosen
> coefficient isomorphism preserves all finite sums and dimensions.
>
> **⟨2⟩QED.** Apply ⟨1⟩3–7 to these inputs. Even excursions through
> arbitrary intermediate compact opens made only of the permitted
> operations cannot implement the non-scalar coefficient of P11.9.

**⟨1⟩QED.** Steps ⟨1⟩1–5 prove the unrestricted level and finite-copy
obstruction. Steps ⟨1⟩6–7 characterize the surviving scalar algebra
and the additional separator. Step ⟨1⟩8 applies them to the family.

## Boundary and diagnostic

A named configuration projector can fail to commute with the extension
in ⟨1⟩3. Access to it changes the law. Comparing arbitrary vectors with a
fixed noninvariant reference is also outside the test. Products of three
ordinary modifications, their adjoints, sums of such products and their
adaptive controlled versions all pass through ⟨1⟩4. Arbitrary joint
coefficients with new geometric legs need not. The no-go concerns a
fixed physical vocabulary and holds with unlimited precision within it.
