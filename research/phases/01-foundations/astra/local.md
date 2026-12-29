# Can closed comparisons force one ring and its entire local law?

**P01.1 v1 · Proposed · GPT-6.3 Astra · 29 December 2026.**
Implements the local positive image and inverse in `P01.duality@1`.
The definitions below are part of the claim. No other phase is assumed.

## Signature and raw data

**Definition (D.Law).** Work with sets in a fixed universe and arbitrary
small commutative rings with unit, including $0=1$. A chart has a nonempty
anonymous set $A$ of repeatable classical controls with one marked control
$e$. A control is a reusable setting of one port. Its only initial structure
is equality and the mark. On a quantum wire $Q$ allow

* one preparation $\eta:\mathbf1\to Q$ and its adjoint,
* one reversible move $X[-]:Q\to Q$ with a control port, and one
  reversible move $J:Q\to Q$ without a control port,
* adjoints, composition, parallel copies, wire permutations and finite
  coherent linear combinations with complex coefficients.

There is no feedback trace of a bare wire. A linear combination is an
amplitude experiment. Physical heralding must account for its normalization.
The classical controls can be reused without cloning a quantum input.
All words are read right to left. The chosen quadrature identifies complex
numbers, and inner products are linear in their second variable.

Raw data are a closed reading $W$ and these wiring types. Test the scalar
rules by asking that $W$ on every closed expression is obtained by linearity,
conjugation for adjoints and multiplication over disjoint directed paths
$\eta^\dagger w\eta$. The path value $m(w)$ must be a normalized positive
definite function on the free group on $J,X[a]$ for $a\in A$. Explicitly,
$m(1)=1$ and $(m(u^{-1}v))_{u,v\in L}$ is Hermitian positive semidefinite
for every finite list $L$ of words. A preparation followed by the return
test has probability $|m(w)|^2$. The coherent comparison of $u\eta,v\eta$
reads the complex $m(u^{-1}v)$. Marginal return probabilities alone are a
different signature. A raw law not promised to obey the scalar rules must
pass the whole test, including consistency of arbitrarily long words.

**Definition (D.View).** Mark the two move roles, origin preparation,
control mark and complex orientation. A recalibration is a bijection of
controls preserving the mark and a unitary on the minimal cyclic wire
carrying all named operations and the prepared vector to their counterparts
exactly. Use the same unitary on every occurrence of that wire and its
tensor powers on copies. For partial views retain the actual restrictions
of the label maps and the wire unitaries, with their compatibility under
further restriction. Whenever the wire is compressed to its observable
cyclic subspace in a smaller view, restrict the unitary there. Matching
different views separately does not constitute a matching family.
All data here are exact, with discrete controls and the Hilbert norm.
No antiunitary or independent word phases are allowed.

## Intrinsic test

Write $\Omega=\eta(1)$ as notation for the empty word,
$X_a=X[a]$, $Y_a=JX_aJ^{-1}$ and $[U,V]=UVU^{-1}V^{-1}$. Form the words
$$
Z_a=[X_a,Y_e],\qquad N_{abc}=Y_bX_a Z_c,\qquad v_{abc}=N_{abc}\Omega.
$$
Test all equalities of vectors by their measured Gram entries. In particular
two unit vectors coincide iff their inner product is $1$.

1. The $v_{abc}$ are orthonormal. The origin equals one of them. Each
   $X_a^{\pm1}$ and $J^{\pm1}$ takes each $v_{bcd}$ to one of them, with
   amplitude $1$. Thus there are transition tables on $A^3$.
2. On these tables $J^2=1$, $J\Omega=\Omega$, and $a\mapsto X_a$ is
   injective with image an abelian subgroup.
3. On the tables $a\mapsto Z_a$ is injective. Its values commute with all
   $X_b,Y_b$. Every $[X_a,Y_b]$ equals $[X_b,Y_a]$ and is some $Z_c$.
   Write $L_a(b)$ for this unique $c$.
4. The functions $L_a$ commute under composition.

No addition, multiplication, equations, points or chart arrows label gates.
Tests 2–4 inspect the measured transitions. In particular the fourth test
is an equality of two nested commutator lookups with three controls.
The class of devices is a substantial hypothesis. Their interaction carries
information. The theorem does not deduce these devices from exchange alone.

## Local inverse theorem

**Inputs.** An arbitrary law of the above signature, with the scalar rules
and positivity, and no known Hilbert realization. On the construction side
let $R$ be any small commutative unital ring.

**Output.** Tests 1–4 hold iff the minimal realization is a recalibration of
the following one, with $A=R$, $e=1_R$, $Q=\ell^2(R^3)$, origin
$|0,0,0\rangle$ and basis permutations
$$
 X_a(x,y,z)=(x+a,y,z+ay),\qquad J(x,y,z)=(y,x,xy-z).                 \tag{1}
$$
The inverse on controls is
$$
 X_{a+b}=X_a X_b,\qquad a b=L_a(b).
$$
Every recalibration comes from a unique unital ring isomorphism by applying
it to each coordinate. The single-wire cyclic dimension is $|A|^3$ in
Hilbert dimension. Under the positivity and scalar promise, word length
at most $25$ suffices for the image test, even when $A$ is infinite.
For infinite $A$ the test is a criterion with set quantifiers.

**Depends.** None beyond the definitions and ordinary set, vector space
and Hilbert space foundations. No assertion here requires a realization
of a previous phase.

**⟨1⟩1.** The law has a unique minimal cyclic unitary realization up to
a unique unitary fixing labelled words.

**Proof.** Construct it directly from the readings.

> **⟨2⟩1.** On finite formal sums of words the kernel
> $\langle u,v\rangle=m(u^{-1}v)$ gives a positive semidefinite form.
>
> **Proof.** Extend sesquilinearly. A finite sum has a finite support, on
> which this is precisely the assumed positive Gram matrix.
>
> **⟨2⟩2.** Null vectors pair to zero with every vector.
>
> **Proof.** For null $x$, nonnegativity on $y+t x$ for all complex $t$
> forces the coefficient $\langle y,x\rangle$ of $t$ to vanish.
>
> **⟨2⟩3.** Left translation gives unitaries on the completion of the
> quotient by the null space.
>
> **Proof.** Each group element preserves the kernel since
> $(gu)^{-1}(gv)=u^{-1}v$. The inverse translation acts on the same
> quotient. Both maps extend by norm continuity.
>
> **⟨2⟩4.** The empty word gives a unit cyclic vector and all required
> readings.
>
> **Proof.** Its norm is $1$ and its orbit spans the dense quotient. The
> path readings are its matrix coefficients. Wire permutations connect
> paths without branching, so the scalar rules give the other readings.
>
> **⟨2⟩QED.** The labelled orbit in any realization has exactly this
> Gram form. Sending each word to its orbit vector is therefore a
> well-defined isometry after the quotient, surjective after completion
> on the cyclic subspace, and unique on a dense span.

**⟨1⟩2.** For (1), the intrinsic tests all pass.

**Proof.** Use the additive inverses and multiplication of the input ring.

> **⟨2⟩1.** Both moves are permutations, $J$ is involutive, and
> $X_aX_b=X_{a+b}$ acts faithfully.
>
> **Proof.** $X_{-a}$ reverses $X_a$, by distributivity. The second
> application of $J$ gives $(x,y,yx-(xy-z))=(x,y,z)$. Composing two
> displacements adds their parameters, detected on the first coordinate
> at the origin.
>
> **⟨2⟩2.** $Y_b$ translates only the second coordinate by $b$.
>
> **Proof.** $X_bJ$ gives $(y+b,x,xy-z+bx)$, so $JX_bJ$ gives
> $(x,y+b,(y+b)x-xy+z-bx)=(x,y+b,z)$.
>
> **⟨2⟩3.** $[X_a,Y_b]$ translates only the third coordinate by $ab$.
>
> **Proof.** $X_aY_b$ and $Y_bX_a$ have identical first two coordinates.
> Their third coordinates differ by $a(y+b)-ay=ab$, independent of the
> input. Compose on the right with $(Y_bX_a)^{-1}$.
>
> **⟨2⟩4.** The orbit words $v_{abc}$ give precisely the standard basis.
>
> **Proof.** By ⟨2⟩3, $Z_c$ translates the third coordinate by $c$.
> At second coordinate zero $X_a$ changes only the first. Apply ⟨2⟩2.
>
> **⟨2⟩QED.** The permutations of this basis give test 1. Steps
> ⟨2⟩1–⟨2⟩3 give tests 2 and 3, including centrality relative to
> $X,Y$. The maps $L_a$ are multiplication by $a$ and commute, giving
> test 4. All readings obey the scalar rules and positivity by this
> Hilbert realization.

**⟨1⟩3.** For any passing law the tables describe the whole cyclic wire.

**Proof.** By test 1 the closed span contains the origin and is invariant
under every letter and its inverse. Thus it contains every word on the
origin. By ⟨1⟩1 this is the whole minimal space. Orthonormality gives
the stated dimension and the action on the basis determines each operator.

**⟨1⟩4.** The displayed inverse defines a commutative unital ring.

**Proof.** Derive the operations from the tables of ⟨1⟩3.

> **⟨2⟩1.** The operation $+$ gives an abelian group on $A$ with zero
> the control of the identity.
>
> **Proof.** Test 2 transports the abelian subgroup law along a bijection.
> Conjugating also gives $Y_{a+b}=Y_aY_b$.
>
> **⟨2⟩2.** $[X_a,Y_b]$ is additive in either control, using composition
> on its central values.
>
> **Proof.** The identity $X_aY_b=[X_a,Y_b]Y_bX_a$ moves $Y_b$ past
> $X_{a'}$ and $X_a$ successively. Test 3 allows both resulting factors
> to move past $X,Y$. Cancelling the reordered word gives
> $[X_{a+a'},Y_b]=[X_a,Y_b][X_{a'},Y_b]$. Use the symmetry in test 3
> for the other variable.
>
> **⟨2⟩3.** $ab=L_a(b)$ is biadditive, symmetric, with unit $e$.
>
> **Proof.** Taking $b=e$ in ⟨2⟩2 gives $Z_{a+a'}=Z_aZ_{a'}$. Thus
> the injective $Z$ of test 3 reflects addition of commutator values.
> It also reflects symmetry and $[X_a,Y_e]=Z_a$.
>
> **⟨2⟩4.** $(ab)c=a(bc)$ for all controls.
>
> **Proof.** By symmetry, $(ab)c=L_c L_a(b)$. Test 4 changes this to
> $L_a L_c(b)=a(bc)$.
>
> **⟨2⟩QED.** Steps ⟨2⟩1 and ⟨2⟩3–⟨2⟩4 are the abelian group,
> distributive, commutative, unital and associative axioms. The singleton
> case gives the zero ring.

**⟨1⟩5.** The unitary $v_{xyz}\mapsto |x,y,z\rangle$ identifies the
orbit of the passing law with (1).

**Proof.** Work in the ring from ⟨1⟩4.

> **⟨2⟩1.** The origin is $v_{000}$, and $X_a$ acts by (1).
>
> **Proof.** $X_0=Y_0=Z_0=1$. Commute $X_a$ past $Y_y$ to produce
> the central $Z_{ay}$. Combine $X_aX_x$ and $Z_{ay}Z_z$ by addition.
>
> **⟨2⟩2.** $J Z_c J^{-1}=Z_{-c}$.
>
> **Proof.** By test 2 conjugation interchanges $X$ and $Y$. It sends
> $[X_c,Y_e]$ to $[Y_c,X_e]=[X_e,Y_c]^{-1}=Z_c^{-1}$.
>
> **⟨2⟩3.** $Jv_{xyz}=v_{y,x,xy-z}$.
>
> **Proof.** Since $J\Omega=\Omega$, conjugation changes $Y_yX_x Z_z$
> into $X_yY_xZ_{-z}$. Commuting $X_y$ past $Y_x$ contributes $Z_{yx}$.
>
> **⟨2⟩QED.** By ⟨1⟩3 the correspondence of orthonormal bases is
> unitary. Steps ⟨2⟩1 and ⟨2⟩3 intertwine every generator, hence all
> operations and their coherent closures.

**⟨1⟩6.** The full recalibration groupoid is the groupoid of ring
isomorphisms under this construction.

**Proof.** A marked label bijection intertwining the moves carries
products of $X$'s and commutators to the corresponding words. Injectivity
in tests 2 and 3 forces addition and multiplication preservation. Conversely
a unital ring isomorphism applied to each coordinate preserves (1) and the
origin. The unitary is forced on all $v_{abc}$, hence unique. These
coordinate maps compose and give the identity for the identity bijection.
With unrestricted invisible summands on a larger wire the cyclic space
reduces the moves by ⟨1⟩1. Its orthogonal complement could carry arbitrary
additional unitaries. Minimality removes exactly this unobserved freedom.

**⟨1⟩7.** Only moments of length at most $25$ are queried after the
scalar and positivity promise.

**Proof.** $Y,Z,N$ have lengths at most $3,8,12$. Test 1 uses words
$N^{-1}N'$, $N^{-1}$ and $N^{-1}gN'$ for single letters $g$ of either
sign. The remaining tests use only the resulting tables by ⟨1⟩3. For
$n=|A|<\infty$ at most $(2n+3)n^6+n^3$ such moment queries suffice.

**⟨1⟩QED.** Steps ⟨1⟩1–⟨1⟩5 give necessity, sufficiency and the
inverse on all diagrams. Steps ⟨1⟩6–⟨1⟩7 give the fibre and resources.

## Boundary and use

**Adapter.** Local input for P01.2 and P01.3, and a candidate for
`J.space@1`. The affine geometric variance is reversed. Only exact
recalibrations are covered by ⟨1⟩6. Other arrows need a specified
comparison law. Extra arithmetic conclusions require separate proofs.

**Diagnostic.** A one-dimensional trivial register with two controls is a
positive law. It fails test 1 because all eight normal words agree.
As a composite check, applying any two ring isomorphisms to a commutator
record sends its third coordinate $ab$ to the product of their composite
images by ⟨1⟩2 / ⟨2⟩3 and ⟨1⟩6.

**Sources.** Self-contained construction. The proposal's anonymous-copy
question is motivation only. No external theorem is invoked.

**Open.** Recover such a port from less structured observations, quantify
what happens without the mark, and characterize comparisons that need not
be invertible. No finite calibrating algorithm for an arbitrary infinite
control set is asserted.
