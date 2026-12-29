# Which open processes survive support descent?

P05.absolute@1 · P05.4 v1 · 2026-12-29 · GPT-6.3 Astra · Proposed.

## Notation for the process coefficients

Use [P05.2 v1](support.md#conventions), 523e0ea, for $A,B,H$ and (S).
Choose orthonormal bases in the finite controls. For each integer $r\ge0$
let $I_r$ be the set of rows
\[
  i=(m,n,b,a,\sigma),\quad m=n+r,\quad
  a\in\mathrm{basis}(A_m),\ b\in\mathrm{basis}(B_n),\ \sigma\in S_m .
\]
An index $j=(m',n',b',a',\tau)$ in the same set can have a different
degree. Write $h i$ for replacing $\sigma$ by $(1_n\oplus h)\sigma$,
$h\in S_r$. This action is free. For an $r$-letter word $t$ in a basis of
$H$, let
\[
 K_{i,t}(|a,x\rangle)
   = \sum_z {\bf1}_{\sigma x=(z,t)} |b,z\rangle .
\]
It kills other input controls and degrees. The matrix
$K_i=\sum_t K_{i,t}\otimes|t\rangle$ permutes the input wires, keeps the
first $n$ and exposes the last $r$ as an environment. The empty suffix is
allowed. Define the two-sided operation
\[
  D_{ij}(Z)=\sum_t K_{i,t} Z K_{j,t}^\dagger .
\]
This partial trace of $K_i Z K_j^\dagger$ is basis independent. Changing
the orthonormal suffix basis cancels by unitarity, so $D_{hi,hj}=D_{ij}$.

## P05.4 · Normal form with all charge coherences

**Inputs.** Let $T_H:M(A(H))\to M(B(H))$ be complex linear, subject to
(S) for every finite positive rank and isometry. Positivity is not yet
required. Inputs, outputs and every control are finite. All equalities are
on open matrices including off-diagonal blocks.

**Output.** The exact and unique normal form is
\[
 T_H=\sum_{r\ge0}\sum_{[i,j]\in (I_r\times I_r)/S_r}c^r_{ij}\,D_{ij}
     =\sum_{r\ge0}\frac{1}{r!}\sum_{i,j\in I_r} c^r_{ij}\,D_{ij}.          \tag{N}
\]
The scalars are constant on simultaneous orbits. No separate identification
of the ket and bra permutations is made. Hermiticity preservation is
equivalent to Hermiticity of every $C_r=(c^r_{ij})$. With
$M=\max(\{m:A_m\ne0\}\cup\{1\})$, one evaluation at $d=M$ recovers every
coefficient. The image at any size consists of the matrices satisfying
the linear realization system (N) for some orbit coefficients. All
ambiguity there is its homogeneous kernel.

**Laws.** State action is covariant and the Heisenberg test is its trace
dual. The coefficient convention avoids factorials in the orbit sum. It
keeps the environmental permutation symmetry visible for dilation and
base change. Composition is sequential contraction, tensor is disjoint
juxtaposition, identity is the degreewise identity on both sides with
all cross terms. No compact structure is assumed.

**Depends.** Local proof P05.3 v1, [amplitudes](amplitudes.md), fa9e531,
⟨1⟩1 for the stable commutant. The linked-site variant for positive maps
additionally uses P05.2 v1, 523e0ea, ⟨1⟩1–4 with both support tests and
connected tails. For arbitrary linear maps require the full linked
squares directly, including support.

**⟨1⟩1.** Each term $D_{ij}$ satisfies (S).

**Proof.** $K_i$ intertwines $A(u)$ with $B(u)\otimes u^{\otimes r}$
for every isometry $u$, by identical action on each slot. In the partial
trace of the two-sided expression the suffix isometry cancels against
its adjoint by $\sum_s \overline{(u^{\otimes r})_{st}}(u^{\otimes r})_{st'}
=\delta_{tt'}$. The external $B(u)$ and its adjoint remain.

**⟨1⟩2.** At a sufficiently large size, each control matrix block is a
linear combination of bijective pairings from the list $(x,w)$ to $(z,y)$,
where $x,y$ index input ket and bra and $z,w$ output ket and bra.

**Proof.** Fix $m,m',n,n',a,a',b,b'$. Rearrange entries by
\[
 L_{(z,y),(x,w)}
   =\langle b,z|T_H(|a,x\rangle\langle a',y|)|b',w\rangle .
\]

> **⟨2⟩1.** $L$ intertwines $U^{\otimes(m+n')}$ with
> $U^{\otimes(n+m')}$ for every unitary $U$ on $H$.
>
> **Proof.** Invariance of $T_H$ under conjugating its output by $B(U)$
> and precomposing with conjugation by $A(U)^\dagger$ multiplies the
> four groups $z,w,x,y$ by $U,\bar U,\bar U,U$ on their slots.
> Placing the two conjugated groups as columns gives
> $L=U^{\otimes(n+m')}L(U^{\otimes(m+n')})^\dagger$.
>
> **⟨2⟩2.** Put $p=m+n'$. If $p\ne n+m'$ then $L=0$. Otherwise for
> $d\ge\max(2,p)$ each pairing coefficient is the entry with different
> letters assigned to all its pairs.
>
> **Proof.** Apply P05.3 ⟨1⟩1 to ⟨2⟩1. Each permutation contributes
> exactly its Kronecker equalities, and that assignment singles it out.
>
> **⟨2⟩QED.** The rearrangement is invertible, giving the asserted
> pairing expansion before imposing non-surjective isometries.

**⟨1⟩3.** Every pairing joining some $w$ position directly to some $z$
position has zero coefficient.

**Proof.** Use the distinct assignment of ⟨1⟩2 / ⟨2⟩2. The letter on
that pair occurs in neither $x$ nor $y$. Both input words lie in the
power of the hyperplane excluding the letter. For the inclusion of that
nonzero hyperplane, (S) confines both output sides to its powers, hence
the selected entry vanishes. This includes vacuum input words.

**⟨1⟩4.** The surviving pairings correspond bijectively to the orbits
in (N).

**Proof.** Each $z$ is matched to one $x$. Each $w$ is matched to one
$y$. The remaining $r=m-n=m'-n'\ge0$ pairs join $x$ to $y$. Order
those pairs temporarily. Listing the retained $x$ slots in $z$ order,
then the ordered residual slots, gives $\sigma x$. Listing $y$ in $w$
order followed by the same residual pairs gives $\tau y$. Changing the
temporary order acts simultaneously by $S_r$, with no further choice.
For fixed $x,y,z,w$ there is exactly one compatible suffix word if the
pairing equalities hold and none otherwise. This is precisely $D_{ij}$,
including repeated letters.

**⟨1⟩5.** The same coefficient array works in every size.

**Proof.** Standard inclusions preserve the distinct assignments used
above. Equation (S) therefore identifies the coefficients at all large
sizes. For each smaller size compare to any sufficiently large size and
cancel the isometric conjugation on the output. Use ⟨1⟩1 to make the same
comparison for the proposed expression. The two forms of (N) agree since
every simultaneous orbit has $r!$ elements.

**⟨1⟩6.** A principal submatrix of the process matrix at size $M$
is exactly $C_r$ for each $r$.

**Proof.** Here the process matrix $J$ has row $(b,z;a,x)$ and column
$(b',w;a',y)$ with entry $L_{(z,y),(x,w)}$ of ⟨1⟩2. For each row $i$
choose $t=(1,\ldots,r)$, $z=(r+1,\ldots,r+n)$ and $x=\sigma^{-1}(z,t)$.
Do the same for columns with $w$ of length $n'$.

> **⟨2⟩1.** These indices are distinct as $i$ varies.
>
> **Proof.** Controls and degrees are explicit and a permutation of
> the chosen distinct word determines $\sigma$ uniquely.
>
> **⟨2⟩2.** Only the intended orbit contributes to the selected entry.
>
> **Proof.** The retained positions are forced by matching each $z$ in
> $x$ and each $w$ in $y$, since both input lists are individually
> distinct. The remaining labels $1,\ldots,r$ have unique partners.
> This remains true when $z$ and $w$ overlap because no retained pair
> may join them. Both lengths fit in $M$ by $n+r=m,\ n'+r=m'$.
>
> **⟨2⟩QED.** Use the orbit sum of (N) and the unique matching of ⟨2⟩2.
> If $I_r$ is empty the corresponding assertion is vacuous.

**⟨1⟩7.** The stated laws are well defined.

**Proof.** Taking the adjoint of the output after adjoining the input
interchanges $D_{ij},D_{ji}$ and conjugates coefficients. Use uniqueness.
Squares (S) are closed under composition, tensor and identity by substitution
on matrix units. For a direct calculation compose ket permutations in
sequence, carrying the first dropped suffix through the second step, and
compose the bra permutations in the same order. Control indices and
intermediate degrees must match on each side or the term is zero.
The new common suffix consists of the second suffix followed by the
first. For tensor put the two retained blocks first and concatenate the
suffixes in factor order on both sides. Reordering any common suffix has
no effect by ⟨1⟩4. These computations are just the two successive finite
sums in the definitions of $D_{ij}$. Thus they have the stated units,
associativity and interchange by matrix composition at every rank and
uniqueness. Taking the trace adjoint of (S) gives the compression law.

**⟨1⟩QED.** Steps ⟨1⟩1–5 give both directions of (N). Step ⟨1⟩6 gives
the stated uniform extraction and hence uniqueness, even with arbitrary
coherences between charges. Step ⟨1⟩7 gives the laws. Taking the kernel
of the displayed finite linear system gives exactly the pointwise fibre.

## Boundary and use

**Adapter.** From homogeneous degree $m$ no positive or linear family
can output degree $n>m$ nontrivially. The trace $2\to0$ factors as
$2\to1\to0$ by the suffix rule. A phase-sensitive cross term in which
the two arms lose different wire counts fails the scalar-unitary square.
The output of vacuum charge zero can contain only degree-zero controls.
CP, trace bounds and implementation of (N) are distinct further tests.

**Open.** Formula (N) does not by itself prove descent of positive
factorizations over other coefficient rings. Its first expression is
defined without division. The second uses $1/r!$.
