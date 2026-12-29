# Can rational dilations find their own completions?

**P09.8 v1 · Proposed · GPT-6.3 Astra · 29 December 2026.**
An intermediate decomposition for P09.adelic@1. Uses
[P09.6](blocks.md#statement) at f687705 and
[P09.7](constants.md#noetherian-property) at a6851c8, as proposed local
proofs. No structure theorem for locally compact rings or dynamical
splitting theorem is imported.

## Statement

**Inputs.** Let $A$ satisfy P09.6, Chart and O. Let a unital subfield
$k\subset A$ be either $\mathbb Q$ or $\mathbb F_p(t)$, with $p$ prime
and $t$ transcendental. The first is forced by a unital field of
characteristic zero. The second is available from the application in
P09.7 for the reconstructed field, with all its hypotheses retained.
The present proof only needs $k$, and never assumes that the field acts
by a prescribed local representation.

**Output.** Canonically over $k$,
$$
 A=\prod_w'(S_w,C_w).
$$
Here $w$ runs over the positive prime numbers or the monic irreducible
polynomials in $t$, and one symbol $\infty$. At a finite $w$ let
$O_w$ be the inverse limit of $\mathbb Z/(w^n)$ or
$\mathbb F_p[t]/(w^n)$ and put $k_w=O_w[1/w]$. At infinity use
$k_\infty=\mathbb R$ or $k_\infty=\mathbb F_p((t^{-1}))$.
Each $S_w$ is a finite-dimensional commutative $k_w$-algebra, possibly
zero. At finite $w$, $C_w$ is a compact open full $O_w$-lattice, a
unital subring for all but finitely many $w$. The topology is the
restricted product topology, with the entire infinity component
included. Each $S_w$ is intrinsic, and the lattice family is needed
only up to changing finitely many members. No equality of dimensions,
occurrence of every $w$, or absence of nilpotents has been assumed.

## A bounded part and two contractions

**Inputs.** In positive characteristic take one block $R=A_j$,
$U=U_j$ from P09.6, with $T$ multiplication by the image of $t$.
It is an additive homeomorphism since $t\in k^\times$. P09.6, Why the
product is restricted ⟨1⟩1 and Splitting the finite quotients ⟨1⟩5 give
the local hypotheses of P09.7. Let $I$ be its ideal of definition.

**Output.** $R$ splits into at most three topological ring factors.
Each has a compact open additive subgroup preserved respectively by
$t$, $t^{-1}$ or both. On the first factor $t^n\to0$, on the second
$t^{-n}\to0$, and on the third $(t^m-1)^n\to0$ for some $m>0$.
These limits are elements of the factor ring, using its unit.

**⟨1⟩1.** Put $U_{a,b}=\{x:T^i x\in U\ (a\le i\le b)\}$ for
integers $a\le b$. The indices $d_n=[U_{0,n}:U_{0,n+1}]$ are finite
and eventually constant.

**Proof.** Each group is compact open by finite intersection. Applying
$T$ gives an injection of the quotient for $n+1$ into the one for $n$.
Its kernel condition is exactly the additional test $T^{n+2}x\in U$.

**⟨1⟩2.** The compact $U$-ideals
$D=\{x:T^i x\in U\ (i\ge0)\}$ and
$E=\{x:T^{-i}x\in U\ (i\ge0)\}$ have open sum.

**Proof.** They are ideals in $U$ by commutativity and closed by
continuity. Take $N$ after stabilisation of ⟨1⟩1.

> **⟨2⟩1.** For $a,b\ge0$,
> $U_{0,N}=U_{-a,N}+U_{0,N+b}$.
>
> **Proof.** The index of $U_{0,N+b}$ in $U_{0,N}$ is $d_N^b$ by
> multiplying successive indices. The image of $U_{-a,N}$ in this
> quotient has size $[U_{-a,N}:U_{-a,N+b}]=d_N^b$ by shifting the
> interval to start at zero and using stabilisation.
>
> **⟨2⟩QED.** For each fixed element on the left, its decompositions
> on the right with $a=b$ form nested nonempty compact sets of pairs.
> Intersect them to obtain a sum from $E+D$. Thus $D+E$ contains
> an open subgroup.

**⟨1⟩3.** For $M=D,S=T$ or $M=E,S=T^{-1}$, the map $S$ preserves
$M$ and splits it as the sum of its contracting part and
$\bigcap_{i\ge0} S^i M$ by a continuous $U$-linear projection.

**Proof.** Stability is immediate from the definitions.

> **⟨2⟩1.** The $I^n M$ form a basis of open subgroups of $M$.
>
> **Proof.** P09.7, Noetherian property, gives finite generators for
> the ideal $M$. The subgroups are compact sums of finitely many
> images of $I^n$, of finite index by finite generation over $U/I^n$
> after reduction, hence open. They lie in $I^n$ and are cofinal by
> P09.7, An ideal of definition ⟨1⟩4.
>
> **⟨2⟩2.** The limit $P=\lim_{\ell\to\infty} S^{\ell!}$ exists on
> $M$ and is a continuous idempotent.
>
> **Proof.** On each finite quotient by ⟨2⟩1 the image chain
> stabilises and $S$ permutes the eventual image. Large factorial
> powers are identical projections onto that image, since their
> exponent exceeds the stabilisation index and is divisible by the
> order there. These projections agree under the quotient maps.
> Use compactness and separation to lift their values. The finite
> quotient formulas prove continuity, $U$-linearity and idempotence.
>
> **⟨2⟩3.** Its kernel consists exactly of $x$ with $S^n x\to0$.
>
> **Proof.** On each finite quotient the kernel is the set eventually
> sent to zero. Apply ⟨2⟩1.
>
> **⟨2⟩4.** Its image is $\bigcap_{i\ge0} S^i M$.
>
> **Proof.** Each $S^i M$ is closed and contains all sufficiently late
> images in ⟨2⟩2. Conversely every element in the intersection lies
> in the eventual image modulo every $I^n M$ and is fixed by $P$.
>
> **⟨2⟩QED.** Split each $x$ as $(x-Px)+Px$ by ⟨2⟩2–4.

**⟨1⟩4.** Write $D_0,E_0$ for the contracting parts in ⟨1⟩3.
The two intersection parts equal $F=D\cap E$, and
$D_0,E_0,F$ are pairwise annihilating ideals of $U$.

**Proof.** In $D$ the intersection condition is membership in $D$
after every backward iterate, precisely two-sided boundedness in $U$.
The reverse direction on $E$ has the same intersection. The kernels
are ideals by $U$-linearity. For $x\in D_0,y\in E$,
$xy=(t^n x)(t^{-n}y)\to0$ by compactness of $U$ and continuity of
multiplication uniformly at $\{0\}\times U$. Thus $D_0E=0$.
Reversing the powers gives $E_0D=0$.

**⟨1⟩5.** The ideals of $R$ generated by $D_0,E_0,F$ split $R$
as a topological ring product.

**Proof.** They sum to $R$ by ⟨1⟩2–4 and absence of proper open
ideals. Their pairwise products vanish by ⟨1⟩4. Write $1$ as the
sum of one element from each ideal. Each summand acts as the identity
on its own ideal and zero on the others, so defines the corresponding
continuous idempotent projection. Addition gives the continuous
inverse. Projection of the compact open subgroup $D+E$ gives exactly
$D_0,E_0,F$, each compact open in its factor.

**⟨1⟩6.** The indicated scalar powers converge to zero on the three
factor units.

**Proof.** For the first two, write the unit as a finite $R$-linear
combination of generators from the corresponding contracting ideal
and apply ⟨1⟩3 / ⟨2⟩3. On $F$ both $T$ and its inverse preserve
$F$, hence also $IF$. This quotient $F/IF$ is finite by the argument
of ⟨1⟩3 / ⟨2⟩1, using P09.7 for the ideal $F$. Choose $m>0$ with
$T^m=1$ on that quotient. Then $(t^m-1)^nF\subseteq I^n F$ by
commutativity. Use the same expression for the third unit and
cofinality. The polynomial $t^m-1$ is nonzero and acts invertibly
on the ambient factor by the field hypothesis.

**⟨1⟩QED.** Steps ⟨1⟩5–6 give the product and the scalar limits.
The contracting parts are stable under the respective operators by
their definitions. The third is stable in both directions by ⟨1⟩4.

## From contraction to finite rank

**Inputs.** Take a nonzero factor $R'$ with compact open additive
subgroup $C'$ stable under $B_0=\mathbb Z$ or $\mathbb F_p[z]$
inside its rational field of fractions. The latter acts unitally on
$R'$. Let a nonconstant polynomial or integer of absolute value $>1$
be denoted by $d\in B_0$, and assume $d^n1_{R'}\to0$.
Use $d$ monic in the polynomial case.

**Output.** The factor splits into finite-dimensional algebras at
the distinct prime divisors of $d$, allowing zero algebras. The
components of $C'$ are full lattices. The construction extends the
given scalar action.

**⟨1⟩1.** $\widehat B_d=\varprojlim B_0/(d^n)$ acts through a
continuous unital ring map to $R'$ preserving $C'$.

**Proof.** The stabiliser of $C'$ is a compact open subring by
P09.6, Real and compact directions ⟨1⟩5–6 (apply its stabiliser
argument inside this factor, which inherits O). It contains $B_0$.
Thus $d^n B_0$ tends uniformly to zero by compactness. Representatives
of a compatible tuple are Cauchy in the compact stabiliser, hence have
a unique limit. Congruence modulo $d^n$ bounds all differences by
$d^n$ times the compact stabiliser. This gives independence, continuity
and extension of the ring operations.

**⟨1⟩2.** The source is the product of $O_w=\varprojlim B_0/(w^n)$
over distinct irreducible divisors $w$ of $d$.

**Proof.** At every level the relatively prime prime powers give the
product by Bézout's identity, which constructs the complementary
idempotents and unique lift modulo the product. Their exponents for
each divisor are cofinal in positive integers. Pass to compatible
records. The maps are continuous in both directions by finite levels.

**⟨1⟩3.** Each $O_w$ has uniformiser $w$, fraction field
$k_w=O_w[1/w]$ and finite residue field. Its nonzero elements are
uniquely $w^n$ times units.

**Proof.** Representatives for $B_0/(w)$ give unique successive
digits in the powers of $w$ by repeated division in $B_0$. Multiplying
by $w$ shifts the digits with no kernel. A nonzero leading digit at
degree zero gives compatible inverses by Bézout at every level.
This proves the assertion and the valuation topology, and truncating
digits after a common denominator shows density of the fraction field
of $B_0$.

**⟨1⟩4.** The images of the coordinate idempotents of ⟨1⟩2 give
a topological product of algebras over $k_w$ with compact open
$O_w$-submodules $C'_w$.

**Proof.** Orthogonality and sum one give the continuous projections
and additive inverse as in the preceding splitting. By ⟨1⟩1 they
preserve $C'$. On each nonzero factor the uniformiser is a unit
of that factor by the rational action, so ⟨1⟩3 gives the unital
field action. Continuity follows from ⟨1⟩1 on $O_w$, an open
subring of $k_w$, local rescaling by powers of $w$ and continuity
of multiplication in $R'$.

**⟨1⟩5.** Each component has finite rank over $k_w$ and its
$C'_w$ has an $O_w$-basis that is a $k_w$-basis of the component.

**Proof.** Omit a zero component. By ⟨1⟩1–4 the powers $w^n$ on
this component converge to zero, uniformly on the compact $C'_w$.

> **⟨2⟩1.** Lift a basis of the finite vector space
> $C'_w/wC'_w$ to elements $b_1,\ldots,b_m$.
>
> **Proof.** Multiplication by $w$ is a homeomorphism, so $wC'_w$
> is open in $C'_w$. Use compactness and the residue action.
>
> **⟨2⟩2.** The map $O_w^m\to C'_w$ taking the standard basis to
> these lifts is a topological isomorphism of modules.
>
> **Proof.** Reduce any element using ⟨2⟩1, divide the remainder by
> $w$ in $C'_w$ and repeat. The successive coefficient digits converge
> in $O_w$ and the remainders after multiplication back by $w^n$
> tend to zero uniformly. This gives surjectivity. In a nonzero
> relation divide by the least coefficient power of $w$ and reduce
> to contradict ⟨2⟩1. Compactness and the Hausdorff property give
> the continuous inverse.
>
> **⟨2⟩QED.** Each element of the component enters $C'_w$ after
> multiplication by a sufficiently high power of $w$. Extend ⟨2⟩2
> by inverse powers and use the open subgroups for the topology.

**⟨1⟩QED.** Steps ⟨1⟩1–5 give the claim, including the topology
and the action on the dense rational scalars.

## Assembly and independence

**Inputs.** The above hypotheses on $A,k$ and the P09.6 decomposition.

**Output.** The canonical rational factors and comparison law in the
statement.

**⟨1⟩1.** In characteristic zero every profinite block is of the
type in From contraction to finite rank with $d$ the residue prime
and $C'=U_j$.

**Proof.** The rational action is unital in every nonzero block.
Integers preserve $U_j$. The residue prime belongs to the maximal
ideal and its powers converge to zero, since its image in every finite
local quotient is nilpotent by P09.6, Splitting the finite quotients
⟨1⟩2 / ⟨2⟩1. The real factor is already an algebra of finite real
dimension by P09.6, Real and compact directions ⟨1⟩4, with the
required action of the rationals by unitality.

**⟨1⟩2.** In positive characteristic all but finitely many blocks
are of the same contraction type with $B_0=\mathbb F_p[t]$ and $d$
a single monic irreducible.

**Proof.** The real factor vanishes since $pA=0$. The control $t$
lies in $U_j$ almost everywhere by P09.6, Why the product is restricted.
In each such block take the minimal polynomial of its residue in
the finite residue field. Its value belongs to the maximal ideal,
so the same finite-quotient argument as ⟨1⟩1 applies, with $C'=U_j$.

**⟨1⟩3.** The exceptional blocks also yield only finitely many
rational factors.

**Proof.** Apply A bounded part and two contractions to each. In
From contraction to finite rank use $(z,d)=(t,t)$, $(t^{-1},t^{-1})$
or $(t,t^m-1)$ respectively and the subgroup obtained by projection
there. The inverse parameter gives exactly the Laurent series field
at infinity by its digits. In particular only finitely many pieces
contribute to infinity.

**⟨1⟩4.** Only finitely many nonzero blocks contribute at each
finite $w$.

**Proof.** In the unexceptional cases ⟨1⟩1–2, $w^{-1}$ cannot be
in $U_j$ wherever $w$ is the chosen prime, since $w$ reduces to zero
in the residue field. The global control $w^{-1}$ is integral in
all but finitely many $U_j$ by P09.6. Use ⟨1⟩3 on the exceptions.

**⟨1⟩5.** Grouping the pieces with the same $w$ gives the asserted
restricted product and topology.

**Proof.** By ⟨1⟩1–4 the exceptional changes affect finitely many
coordinates. On all others the previous compact open factors remain
unchanged. Regrouping finite fibres preserves both finite exception
sets and the product topology on their complements. At every finite
$w$ take the product of the projected compact open lattices, using
From contraction to finite rank ⟨1⟩5. Outside the exceptional set
these are products of subrings.

**⟨1⟩6.** The full $S_w$ is the set
$\{a\in A:\pi_w^n a\to0\}$, where $\pi_w=w$ at a finite $w$,
$\pi_\infty=1/2$ over $\mathbb Q$ and $\pi_\infty=t^{-1}$ otherwise.

**Proof.** In its own factor $\pi_w$ contracts, by the local vector
space descriptions. At every other factor it is a scalar unit of
modulus one or expands, by the digit valuations, degree at infinity
or the real absolute value. No nonzero coordinate there can converge
to zero. Projection is continuous and the individual factor has its
own topology as a subspace by ⟨1⟩5.

**⟨1⟩7.** The compact open lattices in this assertion are unique up
to finitely many changes between any two decompositions so obtained.

**Proof.** The factors have been identified by ⟨1⟩6. Each compact
product of finite lattices with zero infinity component is covered
by increasing open restricted products allowing finitely many exceptions
relative to the other decomposition. Compactness gives a single finite
exception set. Project to see inclusion of all other lattices and
reverse roles for equality.

**⟨1⟩QED.** The assembled description follows from ⟨1⟩5–7. A
topological unital isomorphism carrying the rational parameter to the
corresponding parameter preserves each contraction set and carries
its unit to the corresponding unit. It intertwines the $k_w$-action
by density and continuity. This also proves that the maps for identity
and two successive such isomorphisms are the componentwise identity
and composite. The zero and pole labels may change with the parameter.
Independence of the final field places needs a later identification.

## Diagnostics

An integral parameter can be a unit on infinitely many blocks.
Treating only its strictly contracting powers would lose all the
places with nonzero finite residue of $t$. The bounded part uses
residue polynomials, with no assumption that $t^m-1$ is squarefree.
Omitting the inverse control $w^{-1}$ would invalidate Assembly
⟨1⟩4. The integral tails here need not yet be maximal orders.
