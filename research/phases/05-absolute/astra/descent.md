# Which coefficient covers recover coherent overlap data?

P05.absolute@1 · P05.19 v1 · 2026-12-29 · GPT-6.3 Astra · Proposed.

## Covers and direction

Let $f:R\to S$ be a homomorphism of commutative unital semirings,
involution-preserving whenever the coefficient category has one.
Use the following condition **Hlin** on its underlying scalar map.

For every finite system of equations
$$
     b_i+\sum_j a_{ij}x_j=d_i+\sum_j c_{ij}x_j
                 \qquad(a_{ij},c_{ij},b_i,d_i\in R),                  \tag{8}
$$
a solution in $S$ implies one in $R$. These are linear equations with
constants. No requirement about inequalities, products of unknowns or
conjugation of unknowns is imposed. Call such $f$ a cover in this note.
A finite family may be tested by its product algebra. All tensor
products without another label are over $R$. Use
$S_k=S^{\otimes k}$ with the componentwise involution, when present.

A descent datum is an $S$-semimodule $M$ with an $S_2$-linear
isomorphism $\theta_{12}:M\otimes S\to S\otimes M$, from the first
pullback to the second. The three pullbacks to $S_3$ obey
$\theta_{23}\theta_{12}=\theta_{13}$. Arrows are $S$-linear maps
commuting with these isomorphisms. The canonical datum on $S\otimes P$
for an $R$-semimodule $P$ identifies both pullbacks with $S_2\otimes P$.
Base extension is forward on coefficients and pullback on affine bases.

## P05.19 · Effective linear descent and the sharp ring boundary

**Inputs.** All $R,S$ as above and Hlin. Semimodules are arbitrary
unital semimodules, with commutative monoid addition. No finiteness,
freeness, cancellation or flatness is assumed of a semimodule.
When using the ring converse, take commutative rings.

**Output.** The assignment $P\mapsto S\otimes P$ with canonical datum is
a symmetric monoidal equivalence from $R$-semimodules to descent data.
The inverse is the fixed subsemimodule explicitly given below. This
works for maps, all stabilizers, units, composites and arbitrary further
base changes. The class of covers contains identities, is closed under
composition and is stable under every base change. Over rings Hlin
is equivalent to injectivity of $N\to S\otimes N$ for every $R$-module
$N$. Among ring maps this is **necessary** even to keep the unit
amplitudes faithful after arbitrary involutive coefficient changes.
Thus it is the largest class for universal effective linear descent
over rings in this sense. No maximality among semiring covers is
assumed.

**Depends.** None. [S5](sources.md#s5--descent-of-modules) compares
the standard ring theorem to this argument. P05.11 v1,
[universal](universal.md), 104c739, defines the unit-amplitude
adapter. The module argument is independent.

**⟨1⟩1.** A finite list of tensor equalities permits simultaneous
replacement of the finitely many $S$-coefficients in one tensor factor
by $R$-coefficients, preserving all those equalities and fixing specified
base scalars.

**Proof.** Consider any finite list of equations in $S\otimes N_l$ for
arbitrary $R$-semimodules $N_l$, with the chosen factor written first.

> **⟨2⟩1.** Each equality of finite sums of pure tensors admits a
> finite chain of applications of additivity, the zero rules and the
> balancing relations, in either direction and inside finite sums.
>
> **Proof.** The tensor is the free commutative monoid on pairs modulo
> these relations. Finite chains form a congruence containing them.
> Every congruence containing them contains all such chains, so this is
> precisely the defining congruence.
>
> **⟨2⟩2.** All relations on the selected first factors used by those
> chains are a finite system of type (8).
>
> **Proof.** Introduce one variable for each different coefficient of
> $S$ occurring in the chains. Addition in that factor requires
> $x+y=z$, balancing requires $rx=y$ for $r\in R$, and zero or a
> specified scalar requires $x=b$. Relations wholly inside $N_l$ need
> no constraint on the first factor except keeping repeated symbols
> identical. Include $1\mapsto1$ and any finite further constraints
> of type (8) already true in $S$.
>
> **⟨2⟩QED.** The original coefficients solve the system in $S$.
> Hlin supplies simultaneous $R$ values. Replay the finite chains in
> $R\otimes N_l=N_l$. This is a finite replacement for these chains,
> not a choice of one global retraction on $S$.

**⟨1⟩2.** Covers are stable as claimed, and base extension is injective
on elements of every semimodule.

**Proof.** Apply ⟨1⟩1 to $1\otimes x=1\otimes y$ to get $x=y$.
Identity and transitivity of (8) give identity covers and composites.
For an $R$-algebra $T$, write a given finite list of solutions in
$S\otimes T$ as sums of tensors. Expand each equation over $T$,
multiplying its known coefficients in the $T$ factor. Apply ⟨1⟩1 to
the first factor, treating all constants as $1\otimes t$. The resulting
sums in $T$ solve the original system there. Thus $T\to S\otimes T$
satisfies Hlin.

**⟨1⟩3.** A datum supplies an $R$-linear map
$\delta:M\to S\otimes M$, $\delta(x)=\theta_{12}(x\otimes1)$,
with the identities
$$
 \delta(sx)=s\delta(x),\qquad \mu\delta(x)=x,\qquad
 (1\otimes\delta)\delta(x)=\sum_i s_i\otimes1\otimes x_i
                \quad\text{if }\delta(x)=\sum_i s_i\otimes x_i,         \tag{9}
$$
where $s$ acts on the first tensor factor and $\mu(s\otimes x)=sx$.

**Proof.** The first equality is $S_2$-linearity. Pull the cocycle back
along multiplication of all three ring factors. The diagonal comparison
is an invertible idempotent and hence the identity, giving the second
equality. Apply the triple equation to $x$ on the first pullback with
two unit factors to obtain the third equality. Conversely the action
$\theta(x\otimes b)=(1\otimes b)\delta(x)$ recovers the given map, so
commuting with $\delta$ is the same as commuting with the datum.

**⟨1⟩4.** For
$P=\{x\in M:\delta(x)=1\otimes x\}$ the canonical map
$\mu:S\otimes P\to M$ is onto.

**Proof.** Fix $x\in M$ and write $\delta(x)=\sum_i s_i\otimes x_i$,
$\delta(x_i)=\sum_j t_{ij}\otimes x_{ij}$. By (9) we have
$$
 \sum_j t_{ij}\otimes\delta(x_{ij})
      =\sum_j t_{ij}\otimes(1\otimes x_{ij}),\qquad
 \sum_{ij}t_{ij}\otimes(s_i\otimes x_{ij})
      =1\otimes\sum_i s_i\otimes x_i .
$$
For the second identity swap the first two factors in (9) for $x$.
Replace the first factors of all these equations simultaneously by
⟨1⟩1, writing $a_{ij}$ for the replacements of $t_{ij}$.
The first equations give $p_i=\sum_j a_{ij}x_{ij}\in P$.
The second gives $\sum_i s_i\otimes p_i=\delta(x)$ in $S\otimes M$.
Apply $\mu$ and (9) to obtain the required expression for $x$.

**⟨1⟩5.** The same map is injective.

**Proof.** Suppose $\sum_i s_i p_i=\sum_j t_j q_j$ in $M$ for
$p_i,q_j\in P$. Applying $\delta$ gives equality of the corresponding
two tensor sums in $S\otimes M$. It remains to justify the equality
in $S\otimes P$ without assuming flatness.

> **⟨2⟩1.** In any finite system of $R$-linear relations with constants in
> $P$ on elements of
> $M$, finitely many designated elements already in $P$ can be held
> fixed while replacing all listed elements by elements of $P$.
>
> **Proof.** Use relations with coefficients in $R$ and constants in
> $P$. For every listed element $y$ choose an expansion
> $\delta(y)=\sum_l b_{yl}\otimes z_{yl}$, choosing $1\otimes y$ for
> the designated elements. Apply $\delta$ to the finite relations.
> Include also
> $\sum_l b_{yl}\otimes\delta(z_{yl})=
> \sum_l b_{yl}\otimes(1\otimes z_{yl})$
> for every $y$, by (9). Step ⟨1⟩1 replaces the first factors
> simultaneously in both groups of equations. The resulting elements
> $\sum_l b'_{yl}z_{yl}$ satisfy the relations by the first group
> and belong to $P$ by the second. The designated ones are unchanged.
>
> **⟨2⟩2.** Replay a finite chain witnessing the above tensor equality
> in $S\otimes M$, now with second factors in $P$.
>
> **Proof.** The $M$-side requirements in such a chain are just finitely
> many additions, zero identities and $R$-scalar multiplications. Apply
> ⟨2⟩1 fixing all the endpoints $p_i,q_j$. All $S$ factors are left
> unchanged. The translated chain is an equality in $S\otimes P$.
>
> **⟨2⟩QED.** This proves injectivity directly, including semimodules
> whose addition is not cancellative.

**⟨1⟩6.** The equivalence and its inverse are natural and monoidal.

**Proof.** The map $\mu$ is an isomorphism by ⟨1⟩4–5. On each $s\otimes p$,
(9) gives $\delta(sp)=s\otimes p$, exactly the transport of the
canonical datum. For a canonical datum on $S\otimes N$, its invariant
element $z=\sum s_i\otimes n_i$ satisfies
$\sum s_i\otimes1\otimes n_i=1\otimes z$.
Use ⟨1⟩1 on the first factor to obtain
$z=1\otimes\sum a_i n_i$, uniquely by ⟨1⟩2. Thus $N$ is recovered.
An arrow of data restricts to the invariants and is determined by them
by surjectivity. Conversely every map of invariants extends by tensor
and commutes with the canonical data. The two composites of the unit
and counit are identities on $n$ and $s\otimes p$ by these formulas.
The tensor comparison sends $(s\otimes p)\otimes(t\otimes q)$ to
$st\otimes(p\otimes q)$. This commutes with the overlap maps, preserves
the unit and has both triple composites $stu\otimes(p\otimes q\otimes z)$.
The same reasoning for further base changes proves coherence by uniqueness
on the pullback. Restriction and extension are inverse on automorphisms
as well as on all arrows.

**⟨1⟩7.** Over rings Hlin is the sharp condition stated.

**Proof.** We already have universal module injectivity by ⟨1⟩2.

> **⟨2⟩1.** Conversely if every $N\to S\otimes N$ is injective,
> write (8) as a matrix equation $Ax=b$ by subtraction over $R$.
>
> **Proof.** The class of $b$ in $\operatorname{coker}A$ becomes zero
> after tensoring because of the supplied solution. Injectivity makes
> it zero already, which supplies the desired solution. In particular
> faithfully flat maps satisfy Hlin since after extension the map
> $N\to S\otimes N$ becomes split injective by multiplication and
> faithful flatness detects kernels.
>
> **⟨2⟩2.** Failure of universal module injectivity causes a failure
> of faithfulness on the unit after an involutive scalar extension.
>
> **Proof.** Choose nonzero $v\in N$ killed by extension. Form the
> square-zero algebra $D=R\oplus(N\oplus\bar N)$ where $\bar N$ is
> the additive copy with $a$ acting by $\bar a$, and multiplication
> is $(r,x)(s,y)=(rs,ry+sx)$. Involution conjugates $R$ and swaps
> the two additive copies. The scalar $(0,(v,0))$ is nonzero and maps
> to zero in $S\otimes D$, by distributivity of tensor over direct sums.
> These are different endomorphisms of the amplitude unit over $D$
> and equal after the pulled-back comparison. This implication also
> works on semirings using any two different elements with equal image.
>
> **⟨2⟩QED.** Necessity for universal faithfulness and sufficiency for
> full effective descent agree on rings. No conclusion that ordinary
> ring injectivity alone suffices follows.

**⟨1⟩QED.** Steps ⟨1⟩1–2 establish the cover laws. Steps ⟨1⟩3–6 prove
effectivity and full ambiguity, using the triple overlap. Step ⟨1⟩7
proves the converse on rings.

## Boundary and use

**Failure test.** The injection $\mathbb Z\to\mathbb Q$ kills
$\mathbb Z/2$ after tensoring, so the square-zero test detects missing
arrows. In contrast any coefficient map split as an $R$-semimodule
inclusion by a unital linear retraction satisfies Hlin by applying that
retraction to (8). Two successive split inclusions work by composing
their retractions, even when neither has been assumed flat.

**Adapter.** On finite free coefficient charts the amplitude and
orbit arrays glue entrywise by ⟨1⟩6 applied to their underlying
semimodules. Descent of projective systems with metric, compatible
contractions, and the positivity of a glued process are additional
questions handled separately.
