# What do all marked word traces determine?

## P11.2 · Trace inverse v1 · Proposed

GPT-6.3 Astra, 2026-12-29. Implements the transport recognition and
ambiguity fields of `P11.reciprocity@1` for one based group. **Depends**
on no programme result. Definitions D.Law, D.View and D.Map use
`INTERFACES.md` at `3306a7d`. Ordinary vector spaces, no positivity assumed.

**Inputs.** Let $k$ be an algebraically closed field of characteristic zero,
$\Gamma$ any group, $n\ge1$. We can multiply and invert marked loops.
The reading $t:\Gamma\to k$ is exact, with the *unnormalized* convention.
One way to obtain this reading is to close a single wire. With normalized
cups one must supply the dimension and multiply by $n$. An optional group
topology and Hausdorff field topology are fixed before asking for continuity.
There is no bound on the number of loops, no independent re-framing per word,
no parameter or eigenvalue list. A simultaneous based change of marking is
a group isomorphism. Pullback along $u:\Delta\to\Gamma$ substitutes $u$ on
all loops.

**Test.** Require $t(1)=n$ and $t(xy)=t(yx)$. Extend $t$ linearly to
$R=k[\Gamma]$ (finite sums). Compute
\[
 J=\{a\in R:t(ab)=0\ \forall b\in R\},\qquad A=R/J.
\]
Require the rank of the matrix $(t(xy))_{x,y\in\Gamma}$ to be $\le n^2$,
meaning the supremum of finite submatrix ranks. In $A$ require a basis
$e^i_{ab}$ in nonempty square blocks of sizes $d_i$ with
\[
 e^i_{ab} e^j_{cd}=\delta_{ij}\delta_{bc}e^i_{ad},
 \qquad t(e^i_{ab})=\delta_{ab}m_i,\qquad
 m_i\in\mathbb Z_{>0},\quad\sum_i d_i m_i=n.
\]
For unequal blocks the right side of the product is zero. This last test
is finite, with bounded integer choices and polynomial equations, once the
rank and a basis have been certified. It uses no matrices indexed by unknown
transports. For continuous reconstruction also require continuous $t$.

**Output.** The test is necessary and sufficient for an $n$-dimensional
representation with trace $t$, and returns a unique semisimple one up to
simultaneous conjugation. It returns the actual algebra spanned on that
object. The automorphism group is $\prod_i GL_{m_i}(k)$. The entire fibre
without semisimplicity consists of representations with these simple
factors with these multiplicities, with representation isomorphisms as
arrows. In the topological version keep just continuous representatives.
Every coefficient on a tensor expression in the returned wire and its
dual contracted against simultaneous frame invariants is then determined.
This includes mixed words with repetitions and different orders.

**⟨1⟩1.** $A$ is a unital algebra of dimension the stated rank, with
nondegenerate pairing $(a,b)\mapsto t(ab)$.

**Proof.** Cyclicity makes $J$ a two-sided ideal, contained in $\ker t$
by $b=1$. The row map $a\mapsto(t(ay))_y$ has kernel $J$. A finite set
of independent rows stays independent on finitely many columns since
the common annihilator in its finite coefficient space is zero and
intersection can drop dimension only finitely often. This identifies the
dimension, and cyclicity identifies the two radicals.

**⟨1⟩2.** For any finite family of pairwise nonisomorphic finite-dimensional
simple $R$-modules $S_i$, the action map
$R\to\prod_i\operatorname{End}_k(S_i)$ is onto.

**Proof.** Consider any list of vectors, each assigned to one $S_i$,
independent within each $i$. We show an element of $R$ can send the list
simultaneously to arbitrary targets in the assigned modules.

> **⟨2⟩1.** A module map between two such simples is zero or an isomorphism,
> and endomorphisms are scalar.
>
> **Proof.** Kernel and image are submodules. Subtract an eigenvalue from an
> endomorphism, available over $k$, and use its nonzero kernel.
>
> **⟨2⟩2.** Assume surjectivity on the preceding vectors, vacuously for
> the empty list. The left ideal killing them has nonzero image on the
> next vector $v\in S_j$.
>
> **Proof.** If the image were zero, the map $(a v_r)_r\mapsto a v$ on
> the preceding targets would be well defined, linear and $R$-linear.
> By the induction hypothesis its domain is their entire direct sum.
> By ⟨2⟩1 it is a linear combination of coordinates assigned to $S_j$.
> Taking $a=1$ contradicts the independence of $v$.
>
> **⟨2⟩3.** The next target can be prescribed without changing the others.
>
> **Proof.** The image in ⟨2⟩2 is a submodule, hence all of $S_j$.
> Add an element of that ideal to correct the last target.
>
> **⟨2⟩QED.** Induction using ⟨2⟩2–3 applies to the concatenation of
> bases of the $S_i$. Arbitrary target columns give the claimed surjection.

**⟨1⟩3.** Every representation with trace $t$ passes the algebraic test.

**Proof.** Use a composition series, obtained by induction on dimension.

> **⟨2⟩1.** The trace is $\sum_i m_i\operatorname{tr}_{S_i}$ on $R$,
> with the distinct simple subquotients $S_i$ counted $m_i$ times.
>
> **Proof.** Take a basis adapted to the series and sum diagonal blocks.
>
> **⟨2⟩2.** The kernel of the action on the sum of the $S_i$ equals $J$.
>
> **Proof.** One inclusion follows from ⟨2⟩1. For the other, pair a
> nonzero matrix entry against the opposite matrix unit supported on
> its block, lifted by ⟨1⟩2. Its value is that entry times $m_i\ne0$.
>
> **⟨2⟩QED.** By ⟨1⟩2 and ⟨2⟩2, $A$ is precisely this product of
> matrices. Their standard units satisfy the table by ⟨2⟩1. The dimension
> $\sum_i d_i^2$ is at most $(\sum_i d_i m_i)^2$. Trace is cyclic and
> $t(1)=n$.

**⟨1⟩4.** A passing table yields a representation
$V=\bigoplus_i k^{d_i}\otimes k^{m_i}$ with the claimed character.

**Proof.** Let the indicated matrix units act on the first factors, by
zero on other blocks. The sum of diagonal units acts as the identity in
the algebra by the table. The classes $[g]$ act invertibly with inverse
$[g^{-1}]$, and $[g][h]=[gh]$. The table computes the trace of the
action on a basis, hence on $[g]$. Each column module is simple since
its matrix units move any nonzero vector onto a spanning set.

**⟨1⟩5.** The fibre and automorphisms are as asserted.

**Proof.** For any semisimple solution, ⟨1⟩3 / ⟨2⟩2 makes it an $A$-module.
On any such module $W$ the map
\[
 \bigoplus_i k^{d_i}\otimes e^i_{11}W\longrightarrow W,\qquad
 b_a\otimes w\longmapsto e^i_{a1}w
\]
has inverse $z\mapsto\sum_{i,a} b_a\otimes e^i_{1a}z$ by the table,
where $b_a$ is a column basis vector in its indicated block. The trace
of $e^i_{11}$ is the dimension of $e^i_{11}W$, forcing $m_i$. A module
map acts by arbitrary linear maps between the multiplicity spaces in
these coordinates, since it commutes with every $e^i_{a1}$. For any
solution, passing to the direct sum of its composition factors keeps the
trace by ⟨1⟩3 / ⟨2⟩1. Conversely all extensions with these factors have
that trace. This also proves independence of the chosen series here.

**⟨1⟩6.** The construction respects the stated continuity requirement.

**Proof.** The trace of a continuous representation is continuous.
Conversely in finite dimension choose columns $y_j$ giving independent
coordinate functionals on $A$ as in ⟨1⟩1. Then $[g]$ has coordinates
given by fixed linear combinations of $t(gy_j)$, continuous when $t$ is.
The maps in ⟨1⟩4 are linear on $A$.

**⟨1⟩7.** All specified contractions on the semisimple object are unique
and respect relabelling and fusion.

**Proof.** Apply ⟨1⟩5. Conjugate every $[g]$ by the same basis change and
use the inverse transpose change on dual wires. Internal changes cancel
under contraction. The exterior changes fix simultaneous invariants.
Merging two indices assigns them the same $g$, which acts by the tensor
product by definition. Substituting words composes by associativity, with
the empty word the identity. Substitution along $u$ respects these formulas
on actual representatives and composing two substitutions precomposes by
their composite. Recognition after restriction returns the semisimplification
of the restriction by ⟨1⟩5, even if it is no longer semisimple.

**⟨1⟩QED.** Necessity is ⟨1⟩3 and ⟨1⟩6. Sufficiency, ambiguity and
the linked comparison are ⟨1⟩4–7.

## Adapter and limits

Given readings for additional closed contractions on the semisimple domain,
test equality with ⟨1⟩7 using the specified tensors and normalization.
The trace is itself a cup-cap contraction, so restriction and this extension
are inverse on the passing image. The test is mathematical. Certifying
identities over all words may take infinite access. An operator norm or
adjoint is extra structure over a general field. Independent gauges for
different legs need not cancel. This is a closure theorem at a *fixed*
base, with no assertion that a laboratory supplies all loops.

## Diagnostics

- A nonzero upper unitriangular shear and the identity give the same traces
  on the infinite cyclic group in dimension two. An open matrix entry
  distinguishes them. The extension is invisible to the trace inverse.
- On the free group with letters $a,b$, send $a$ to
  $D=\operatorname{diag}(1,-1)$, and $b$ to either $D$ or $-D$.
  Each separate generator has the same marginal power traces in both
  systems. The linked contraction $\operatorname{tr}(ab)$ is $2$ or $-2$.
  This does not obstruct access to *all* one-loop words.
- Rank and normalization alone do not ensure integrality. On the order-two
  group, $t(1)=2$, $t(s)=1$ gives multiplicities $3/2$ and $1/2$.
  The idempotents $(1\pm s)/2$ would have nonintegral ranks.

## Open question

How much of the marked word access can be compiled from covers and from
local modifications with a shared topology? Equality at a list of places
without such a topology gives no prescribed value on a new loop.
