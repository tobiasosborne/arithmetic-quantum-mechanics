# Can coherent changes of coordinates replace the scalar quotient?

**P01.11 v1 · Proposed · GPT-6.3 Astra · 29 December 2026.**
An independent strengthening of the affine arrow part of
`P01.pairs@1`. Requiring consistency with freely adjoined controls
removes the extra orbits of P01.10. This is a different test on the
*family*, not a claim that the original single-device fibre was smaller.

## The operational family

**Definition.** On each passing arithmetic group device choose temporarily
a frame of P01.8 and a pointer origin. Its derived extension in $n$ free
controls uses the torsor $H(A[n])$ of P01.8 (10), with the anonymous
families of P01.7. The coefficient records $A[n]$ and their collapses
are formed by P01.4. At any collapse use the same construction over the
quotient. When two pointers coalesce, interpret a pair ray as their
common ray. In (7) coalescence gives the product pointer. Equivalently
keep distinct-pair preparations partial and test their domains along
with their values. These are formal variations of the original law,
with no additional measured table. Changing the temporary frame can
change the identifications of its extensions with the original device.
The distinction between choices at arity zero and coherent choices
at all arities is retained below.

A **uniform comparison** from the device of $A$ to that of $B$ gives
one total pointer assignment $\sigma_n:H(A[n])\to H(B[n])$ per
arity, with these tests.

1. Pairs in the same relative motion class of P01.7 must map to pairs
   in the same class, including the loop class. For the induced class
   map $F_n$ require (11) of P01.10. Write $f_n$ for its recovered
   centroid response and $f=f_0$.
2. Require $f_n(t_i)=t_i$ for the freely adjoined controls. Require
   constant inclusions and all changes of free controls to commute
   with the assignments. Precisely, for a tuple $p$ of $n$ records
   in $A[m]$ let $[p]$ on pointers mean entrywise evaluation of
   the $n$ variables at those records. Test
   $$
              \sigma_m [p] = [f(p)]\sigma_n ,                        \tag{15}
   $$
   where $f(p)$ applies the *measured* $f$ to the coefficients of $p$.
   This equation makes sense after the arity-zero response test.
   There is no geometric map among the inputs.

A vertical recalibration on the target is an invertible uniform comparison
there with identity centroid response. A morphism between two comparisons
is such a recalibration postcomposing one into the other. Work projectively
on the pointer wires, removing the global scalar phase which fixes every
ray. The underlying groupoid has these comparisons as objects. Arrows of
laboratory systems are its isomorphism classes.

## Uniform comparison theorem

**Inputs.** Any arithmetic devices passing P01.7–8 with these freely
generated contexts and the specified comparison tests. No finiteness,
reducedness or condition on $2$ is assumed.

**Output.** The comparison groupoid is equivalent to the discrete set
of unital homomorphisms $A\to B$. The vertical action is free and
transitive over each map. In particular two composite comparisons
above the same map have a unique coherent recalibration. Every family
preserves the anonymous preparations, exchange readings and open
equations at all pulled-back collapses. The full admissibility criterion
for a single pointer assignment to admit an extension is (16)–(17)
below. Comparison of two extensions uses their entire families.

**Depends.** Local proofs P01.7 v1 at `c43395a`, ⟨1⟩2–⟨1⟩6,
P01.8 v1 at `299d031`, ⟨1⟩3–⟨1⟩6, P01.10 v1 at
`307acf3`, ⟨1⟩1–⟨1⟩8, and P01.4 v1 at `3dbe37e`,
⟨1⟩1–⟨1⟩2 and ⟨1⟩4–⟨1⟩7 for the variable assignments and
collapses. All are applied to the unital rings identified by P01.8.

**⟨1⟩1.** At each arity a class-preserving pointer assignment is
exactly $\sigma_n(w)=F_n(w)b_n$ for a group homomorphism $F_n$ and
one right translation $b_n$.

**Proof.** For any $g$ the class of $(\sigma_n(p),\sigma_n(gp))$
is independent of $p$. Call it $F_n(g)$. Then
$\sigma_n(gp)=F_n(g)\sigma_n(p)$. Applying this twice and using free
transitivity gives $F_n(gh)=F_n(g)F_n(h)$ and $F_n(1)=1$.
Set $p=1$ for the representation with $b_n=\sigma_n(1)$.
Conversely that formula carries equal displacements to equal
displacements. Right translations and $F_n$ are uniquely determined.

**⟨1⟩2.** All translations $b_n$ are the same constant $b$, and
all matrices $M_n$ of P01.10 (13) are one constant matrix $M$.
The centroid maps are the coefficient extensions $f[n]$.

**Proof.** Use (15) with arity zero on the source of the substitution.
Thus $\sigma_n$ restricts to $\sigma_0$ on constants. This forces
$b_n=b_0$ by ⟨1⟩1 and $F_n$ restricts to $F_0$ after cancellation.
The matrix columns in P01.10 ⟨1⟩4 are the images on the quotient
of the constant coordinate vectors. The central value of $F_n$ at the
unit is the same constant determinant. Dividing the other constant
central values by this unit gives $f_n|_A=f$ by P01.10 ⟨1⟩3.
The spectator test and P01.4 ⟨1⟩2 now give $f_n=f[n]$.

**⟨1⟩3.** All families have the form
$$
 \sigma_n(u,z)=
 \big(M f[n](u),\, (\det M) f[n](z)+q(f[n](u))\big)\,b ,             \tag{16}
$$
where the last product is group multiplication on the right, and
$q\in B[X,Y]$ satisfies (14) of P01.10 as a **polynomial identity**
with scalar map the identity of $B$.

**Proof.** Form $q$ by evaluating the central correction $\omega_2$
of P01.10 (13) at $(t_1,t_2)$ in $A[2]$. It is a finite coefficient
record in $B[2]$. Substitute arbitrary records $(p_1,p_2)$ of $A[n]$
in (15). Cancelling the right translation gives
$\omega_n(p_1,p_2)=q(f[n](p_1),f[n](p_2))$. For two pairs of
independent free controls in arity four, (14) reads as an identity
of coefficient records in $B[4]$, precisely the stated polynomial
identity. Conversely such an identity gives (14) after any substitution
by P01.4 ⟨1⟩2, hence a homomorphism satisfying (11) in every arity.
A constant right translation preserves the classes and (15).
The zero source can map only to the zero target by P01.10, in which
case all records are zero and this argument still applies.

**⟨1⟩4.** For $M=\left(\begin{smallmatrix}a&b_1\\c&d\end{smallmatrix}\right)$
the exact condition on $q$ in (16) is
$$
 \begin{split}
 q(X,Y)&=r(X)+s(Y)+b_1c\,XY,\\
 r(0)&=s(0)=0,\qquad 2r_2=ac,\quad 2s_2=b_1 d,\\
 {j\choose k}r_j&={j\choose k}s_j=0
       \quad(j>2,\ 0<k<j),
 \end{split}                                                         \tag{17}
$$
where subscripts are coefficients. Linear coefficients are unrestricted.

**Proof.** In (14) with the identity scalar action, put the two vectors
on opposite coordinate axes. The cross term is
$(ad-\det M)XY=b_1c\,XY$, giving the first line with $r,s$ the two
axis restrictions. On the first axis the polarization of $r$ must
be $ac XX'$, and similarly the second yields $b_1d YY'$.
Coefficient comparison in the binomial expansions gives the remaining
lines. Conversely adding the two polarizations and the cross polarization
gives (14) after multiplication of the matrix entries. No division in
the coefficient ring is made.

**⟨1⟩5.** Over a fixed $f$, the family (16) is uniquely the composition
of the coordinatewise family $H(f[n])$ followed by a vertical
recalibration of the target.

**Proof.** Drop the final right translation for a moment. For the
identity scalar action over $B$, the map
$(u,z)\mapsto(Mu,(\det M)z+q(u))$ has polynomial inverse obtained
by applying $M^{-1}$ to the vector, then subtracting $q$ of that vector
and dividing by the unit determinant. It is an automorphism by
⟨1⟩3–⟨1⟩4. Reinsert right translation by $b$ with inverse right
translation by $b^{-1}$. These maps give a vertical family. Applying
it after $H(f[n])$ gives (16). The right translation and columns
are forced at arity zero, and $q$ is forced at arity two by ⟨1⟩3.
Thus the factorization is unique even for nonsurjective $f$.

**⟨1⟩6.** The resulting groupoid equivalence respects composition, units
and all recalibration coherence.

**Proof.** The standard coordinatewise families compose literally and
realize every unital map. A vertical family with parameters $(M,q,b)$
can be moved through a standard $H(g[n])$ by applying $g$ to all its
coefficients. The determinant remains a unit and (17) is preserved,
so the transported family is vertical. Thus changing either comparison
by a vertical recalibration changes its composite by a vertical
recalibration. Step ⟨1⟩5 gives one and only one recalibration between
families above the same scalar map. Families above different maps have
none by P01.10 ⟨1⟩6. This proves full faithfulness and essential
surjectivity onto the discrete set. For multiple compositions all
parallel recalibration paths coincide by uniqueness. This includes
the two unit triangles and the associativity pentagon.

**⟨1⟩7.** At every target collapse $D$ in $n$ controls the full
preparation and exchange comparison uses the source collapse
$C=f[n]^{-1}D$ and preserves the readings there.

**Proof.** First take the standard family of ⟨1⟩5.

> **⟨2⟩1.** The quotient labels map injectively and preserve
> two-wire supports and the common phase calibration.
>
> **Proof.** P01.4 ⟨1⟩5 gives the ring injection $A[n]/C\to B[n]/D$.
> It acts coordinatewise on the group (10) of P01.8. The induced map
> of pointer bases is an isometry. It carries each pair vector and
> (7) of P01.7 to the same positive combination of two distinct
> pointers in the target whenever they are distinct in the source.
> If they coalesce the two descriptions both use the same common ray.
> The phase convention of P01.7 ⟨1⟩2–⟨1⟩3 is preserved on rays.
>
> **⟨2⟩2.** All indicated readings on matched preparations agree,
> and the index $C$ is forced.
>
> **Proof.** Tensor powers of the isometry commute with permutations.
> The matched rank-one projections and their adjoints intertwine it,
> as do products, finite sums and matrix coefficients on matched
> preparations. The overlap of the pointer at identity with the
> pointer at $(0,0,t)$ tests exactly $t\in C$ for every record $t$.
> In the target the condition is $f[n](t)\in D$. This forces the
> whole collapse, as in P01.4 ⟨1⟩4.
>
> **⟨2⟩3.** Equality of open expressions at all extensions and
> collapses is also preserved on the full target.
>
> **Proof.** For any target basis coefficient adjoin three new source
> scalar variables per pointer on the input and output wires. Assign
> them to the coordinates of the chosen pointers in $B[n+r]/D$
> and assign the original spectators to their images. At the kernel
> of this assignment the quotient injects into the target and includes
> every designated pointer, as in P01.4 ⟨1⟩6. Apply ⟨2⟩1–⟨2⟩2
> to the coefficient. Density of the tensor basis and boundedness
> of finite expressions give the assertion.
>
> **⟨2⟩QED.** The vertical factor in ⟨1⟩5 and its inverse are
> polynomial and therefore descend through every $D$ by applying
> the formulas to classes. They are pointer permutations conjugating
> the displacement classes and hence recalibrations by P01.7 ⟨1⟩6.
> This proves the assertions also for arbitrary uniform comparisons.

**⟨1⟩8.** The formal extension rule has independently detectable
content.

**Proof.** The shear of P01.10 ⟨1⟩8 has $ac=1$ over $\mathbb F_2$,
contradicting $2r_2=ac$ in (17). Thus it has no extension in those
frames, while the standard family does. Even if arity-zero endpoint
recalibrations are allowed there, both endpoint matrices reduce to
permutations by P01.10 ⟨1⟩8. Left and right permutations still leave
a column with two ones, violating one of the two conditions of (17).
In the other direction, omitting the fixed-spectator requirement would
allow entrywise squaring on every $\mathbb F_2[n]$. It preserves addition
since the mixed term $2xy$ vanishes, respects products and substitution
over $\mathbb F_2$, fixes all constants and changes $t$ to $t^2$.
Hence arity-zero agreement by itself does not fix a family.

**⟨1⟩QED.** Steps ⟨1⟩1–⟨1⟩4 give the exact image and extension
test. Steps ⟨1⟩5–⟨1⟩6 give the equivalence with discrete scalar maps
and all composition laws. Step ⟨1⟩7 proves the indexed operational
preservation. Step ⟨1⟩8 separates the assumptions.

## Export and limits

**Adapter.** Any raw device can be calibrated into the standard torsor
by P01.7–8. Extending an *already fixed* raw pointer assignment is
equivalent to (16)–(17) restricting to it, including the translation,
in its specified frames. Arbitrary frame changes at arity zero need
not extend to polynomial vertical recalibrations. When the initial
frames are erased, one must test for existence of compatible choices
and report the resulting fibre, or use abstract standard torsors
constructed from the centroids. These are different contracts.

**Tests.** The shear in ⟨1⟩8 is excluded. A quotient followed by a
second quotient is the ordinary composite on the three coordinates
by ⟨1⟩6. The proof of ⟨1⟩7 uses coefficient records over arbitrary
rings, so equality of evaluated polynomial functions on a small
field cannot substitute for the coefficient tests of ⟨1⟩4.

**Sources.** Direct arguments and the named local proofs only.

**Open.** Free extensions are calculated test models. The theorem does
not supply a physical source of arbitrary additional laboratory carriers.
