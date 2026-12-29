# Do new closing experiments change equality under extension?

**P06.8 · v1 · Proposed.** GPT-6.3 Astra, 2026-12-29.
P06.motives@1 on P06.matrix@1, descent on all arrows and the complete
graded trace before assigning physical degrees.

## Field and update theorem

**Inputs.** The signed covariant category $\mathcal N_k$ of
[P06.7](numerical.md#correspondence-theorem), 7182838. Fix
$k=\mathbb F_q$ inside an algebraic closure, $k_s=\mathbb F_{q^s}$
and $s,r\ge1$. Use $R=\mathbb Q$ or $\mathbb C$. A subscript
$s$ on a wire denotes pullback of its presentation, not a new
scalar coefficient field. Write $\sigma$ for the action on
$k_s$-equations applying $u\mapsto u^q$ to their geometric
coefficients. It fixes $R$. For $A=(X,m)$ write $F_X$ for the
$q$-power endomorphism over $k$ and
$\pi_A=q^m[\Gamma_{F_X}]$. On $A_s$ distinguish the extension
of this arrow, still denoted $\pi_A$, from its own update over $k_s$.

**Output.** Extension is faithful, preserves products, duals, the trace
and all indicated reversals, with image on each Hom between extended
objects the $\sigma$-fixed space. In the category on all such wires every object over $k_s$ is a
summand of an extended object. Composition of extensions uses the tensor
associator on charts. The updates are invertible tensor automorphisms
of the identity over their own field, with
$$
  \pi_{A_s}=(\pi_A)^s,\qquad
  \pi_B a=\sigma(a)\pi_A\quad(a:A_s\longrightarrow B_s),\qquad
  t_A(\pi_A^r)=q^{mr}\#X(k_r).
$$
The last formula is for the unsplit geometric wire. On the same labels
the conjugate transpose gives
$\pi_A^\dagger\pi_A=q^{d_X+2m}1_A$.
This is an algebraic identity. A positive dagger interpretation on
*all* of that wire is obstructed for positive dimension.

**Depends.** Local proposed P06.7 ⟨1⟩1–8, hence the matrix controls
and convergence clauses there. External [I](sources.md#i--intersection-operations)
at 7182838, [F](sources.md#f--regular-local-rings-and-frobenius)
at the revision of this statement. The comparison with the algebraic
closure uses I, Weil Cohomology Theories 8.2 and 8.4.

**⟨1⟩1.** Base change on the presentations induces flat extension
of cycle classes, compatible with composition, exterior product,
transpose, scalar conjugation and degree.

**Proof.** Write $p:V_s\to V$ for the projection on any geometric
product. It is finite locally free of rank $s$. By I, Lemma 14.4
extension of a presentation gives $p^*[M]_a$ as its leading cycle.
Products of smooth schemes over $k_s$ are smooth over $k$, since
the field extension is finite separable. The rational intersection
on $V_s$ is the same over either field. Indeed on a pair of integral
representatives it is the leading term of the derived tensor product in
the support filtration by P06.6 ⟨1⟩2 (8653fff), independent of the
ground field. Now apply I, Lemmas 59.5, 62.3 and 15.1 to the products
and projections in P06.7. The diagonal pulls back to the diagonal in
the product over $k_s$. Degree over $k_s$ of $p^*\alpha$ for
a zero-cycle equals its degree over $k$, since extending a finite
$k$-algebra preserves vector dimension over the new base. Permutation
and conjugation commute with this operation.

**⟨1⟩2.** Extension and transfer $p_*$ preserve numerical nullity,
even with arbitrary new complementary cycles.

**Proof.** For complementary $a$ on $V$, $b$ on $V_s$,
the projection formula and residue degrees give
$$
    s\deg_{k_s}(p^*a\cdot b)=\deg_k(a\cdot p_*b).
$$
Indeed the $k$-dimension of every finite $k_s$-space is $s$
times its $k_s$-dimension. If either class is numerically zero, the
corresponding side vanishes for all tests on the other scheme. This
proves both assertions.

**⟨1⟩3.** Extension on arrows is injective with image exactly the
invariants. It respects towers of extensions.

**Proof.** Apply the two identities
$$
        p_*p^*=s,\qquad p^*p_*=\sum_{i=0}^{s-1}\sigma^i .
$$
The first is I, Lemma 15.2. The second follows by flat base change
in I, Lemma 15.1 on $V_s\times_V V_s$. The algebra
$k_s\otimes_k k_s$ is the product of $s$ copies of $k_s$:
the minimal polynomial of a field generator splits there into its
distinct Frobenius conjugates. For existence when $s>1$, elements
in proper subfields lie among the solutions of $x^{q^i}=x$ with
$1\le i\le\lfloor s/2\rfloor$. The sum of the corresponding degrees
is less than $q^s$. An element outside this union generates. Its first
$s$ orbit entries are distinct since any power fixing it fixes the
whole field, impossible for an exponent $q^i<q^s$ with $i>0$. The two projections on these components
differ by all the Galois actions. By step 2 both identities descend.
The first gives injectivity. Every extended class is invariant and
each invariant $b$ is the extension of $p_*b/s$ by the second
identity. For $s\mid t$ the two pullbacks compose by flat functoriality
and both scalar associators send $(a\otimes b)\otimes c$ to
$a\otimes bc$. Their restrictions to any finite sum or idempotent
corner agree by matrix multiplication. Invariance of a corner arrow
in the ambient Hom gives a descended arrow still in that corner by
injectivity.

**⟨1⟩4.** In the category on all such wires every object over $k_s$ is a summand of some extended
object. The analogous arrow conclusions over $\bar k$ hold by
filtered union.

**Proof.** Regard the given $k_s$-scheme as a $k$-scheme by
composition. It remains smooth proper of the same dimension. Extending
it splits off the original as the identity component of the disjoint
union indexed by embeddings, by the tensor product calculation in step 3.
Here identity means the summand indexed by the identity embedding.
Take finite sums first and then any idempotent on this summand. In
the projective case the composite with the finite base map is again
projective, since that map is a closed subscheme of a projective line
defined by the homogenized minimal polynomial, and products admit the
pair-coordinate embedding of P06.5 ⟨1⟩5 (500a657). Over $\bar k$,
any cycle and rational relation is defined over some finite extension
by I, Lemma 8.2. Any extra complementary test meets a given class
over a common finite extension. Steps 2–3 therefore give the union
on numerical Hom and the invariant description for classes coming
from $k$, with no topological completion.

**⟨1⟩5.** The absolute $q$-power pushforward on the $j$-cycles
of a finite type $k$-scheme multiplies by $q^j$.
On its scalar extension, applying the $k$-defined coordinate
$q$-power with $k_s$ held fixed sends $b$ to $q^j\sigma(b)$.

**Proof.** On an integral component of a cycle the absolute Frobenius
fixes its underlying subset. Its function field $L$ has a transcendence
basis of size $j$ over the finite coefficient field, by source A at
0b3cf7c. Write $E$ for the rational function field in that basis.
The coordinate monomials with exponents between zero and $q-1$
form an $E^q$-basis of $E$, by sorting exponents and clearing
denominators. Since $[L:E]=[L^q:E^q]$, computing $[L:E^q]$
in two ways gives $[L:L^q]=q^j$. Frobenius is finite by F,
or by the same bounded monomial spanning argument on affine rings.
For $k_s$ the map with constants held fixed factors on schemes as
the absolute $q$-power followed by the isomorphism taking coefficients
of equations to their $q$-th powers. On rings the latter sends constants
to their inverse Frobenius images and fixes the original $k$-chart.
This proves the asserted direction of $\sigma$ and the degree
multiplicity by I, Definition 12.1.

**⟨1⟩6.** Forward and backward graph actions on an arrow class are
pushforward and refined pullback, respectively, on the indicated factor.

**Proof.** In the convolution of P06.7 ⟨1⟩4, postcomposition by
$\Gamma_h$ imposes $y'=h(y)$. Eliminating that equation by
P06.7 ⟨1⟩3 gives $(1\times h)_*$ on the original class since the
outer projection retains $y'$. Precomposition by $\Gamma_f$
imposes $x=f(x')$, with $x'$ retained. The same step gives
$(f\times1)^!$. Reversing ports gives the two corresponding rules
for transposed graphs. These arguments use the graph immersions and
remain valid for inseparable maps.

**⟨1⟩7.** For $A=(X,m), B=(Y,n)$, the equivariance formula holds
on every $a:A_s\to B_s$.

**Proof.** Put $f=F_X\times1,\ h=1\times F_Y$ over $k_s$.
Write $j=d_X+m-n$ and take a generator in that cycle dimension,
the zero case being immediate.

> **⟨2⟩1.** On these cycles $f_*$ is injective after passage to
> numerical classes.
>
> **Proof.** The composition $h_* f_*$ equals $q^j\sigma$ by
> step 5 and is invertible. Both pushes act on numerical classes by
> step 6 and P06.7. The coefficient action is invertible and preserves
> tests by geometric transport.
>
> **⟨2⟩2.** The fundamental class push by $f$ multiplies by
> $q^{d_X}$, hence $f_* f^! b=q^{d_X} b$.
>
> **Proof.** Over $k$ the fundamental class push on $X$ is given
> by step 5. Take flat base change through the projection with factor
> $Y$ and then through $k_s/k$, using I, Lemma 15.1. Apply the
> projection formula of I, Lemma 62.4.
>
> **⟨2⟩3.** The classes $q^n h_*a$ and $q^m f^!\sigma(a)$
> have equal push by $f$.
>
> **Proof.** By step 5 the former gives $q^{n+j}\sigma(a)$. By
> ⟨2⟩2 the latter gives $q^{m+d_X}\sigma(a)$. The exponents agree.
>
> **⟨2⟩QED.** Apply ⟨2⟩1 and step 6. This is precisely
> $\pi_B a=\sigma(a)\pi_A$. Matrices and corners defined over $k$
> inherit the formula by step 3.

**⟨1⟩8.** The updates are natural tensor automorphisms with the
stated transpose law and tower compatibility.

**Proof.** Over the original field take $s=1$ in step 7. The graph
of a product is the reordered product of the graphs, and shifts add.
The unit update is identity. For $P=[\Gamma_{F_X}]$,
$PP^t=(F_X,F_X)_*[X]=q^{d_X}[\Delta_X]$ by steps 5–6.
By naturality $P^t P=PP^t$ as well. This gives
$\pi_A^{-1}=q^{-m-d_X}P^t$ and the asserted norm equation.
The dual update is the transpose of the inverse by the dual shift.
Over $k_s$ the $q^s$-power is the composite of $s$ extended
coordinate $q$-powers. Multiply by $(q^s)^m$ and use the graph
composition of P06.7. For two successive relative degrees $s,u$
this gives $(\pi_A^s)^u=\pi_A^{su}$ on every extended object.
The action on an idempotent image is the compression by its projector,
which commutes with the update over its own definition field.

**⟨1⟩9.** The trace formula holds in every positive degree $r$.

**Proof.** The graph of $F_X^r$ intersects the diagonal in the fixed
scheme. On a $k$-affine chart with generators $t_1,\dots,t_b$
the equations are $t_i^{q^r}=t_i$. Over $k_r$ each polynomial
is a product of distinct linear factors with exactly the entries
of $k_r$ as roots. The simultaneous quotient of the polynomial
algebra is a product of copies of $k_r$. Imposing the chart equations
keeps precisely the solution factors. The local descriptions glue,
so the intersection is zero-dimensional and reduced after extension,
with one factor at each $k_r$-point of $X$. Both graph and diagonal
are smooth of dimension $d_X$. I, Lemma 62.5 applies componentwise
by F, giving their actual scheme intersection cycle. Take degrees
by step 1 and multiply by the shift scalar $q^{mr}$. The point
description is used only here to verify the predicted trace.

**⟨1⟩10.** For a geometrically connected positive-dimensional $X$
there is no faithful Hilbert action on the entire unshifted wire
respecting the unchanged-label transpose as the Hilbert adjoint.

**Proof.** Choose any closed point and divide its zero-cycle by its
degree to obtain $e$. Such a point exists in a nonempty finite type
chart by a maximal ideal, whose residue is finite over $k$ by F.
The resulting point is closed in $X$ since a finite residue field
extension is proper over $k$ and $X$ is separated.
The correspondence $c=X\times e$ on $X$ is nonzero since its
pairing with $e\times X$ is one. Step 6 and step 5 in dimension
zero give $Pc=c$. In a faithful Hilbert action the nonzero image
of $c$ would consist of fixed vectors, although step 8 multiplies
all squared norms by $q^{d_X}>1$. This contradicts positive
definiteness.

**⟨1⟩QED.** Steps 1–4 test all new contexts, steps 5–8 prove
equivariance, the tensor law and iterated base change, and step 9
computes the graded geometric trace. Step 10 excludes the unmodified
Hilbert adjoint on that full wire. The obstruction uses the fixed
sector and does not apply after removing it.

## Uses and diagnostics

The extension comparison fixes geometric coefficients via the chosen
tower. A different embedding conjugates the geometric presentation.
The scalar involution on complex combinations is independent of that
choice. Transfer is an additive operation and has the displayed degree
factor. It is not a normalized tensor inverse. No descent of arbitrary
objects with action data is asserted by the invariant Hom statement.

A two-point scheme $\operatorname{Spec} k_2$ has the permutation
update over $k$ and two separately marked components over $k_2$.
A single component projection is a new operator. Conjugation by the
old update exchanges the two projections and their sum descends.
Thus preservation of every old class can coexist with many new tests.
