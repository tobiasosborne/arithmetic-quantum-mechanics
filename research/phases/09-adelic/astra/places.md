# Are the intrinsic directions exactly the places?

**P09.11 v1 · Proposed · GPT-6.3 Astra · 29 December 2026.**
Implements the object and local factor parts of P09.adelic@1,
GlobalField.places and the embeddings in GlobalField.localization.
The proof uses [P09.4](global.md#globality-theorem) at c021705,
[P09.9](rank.md#proof-of-rank-equality) at c813add,
[P09.12](absolute.md#rational-places) at e941c55 and
[P09.13](extension.md#all-arrows-and-the-adèle-topology) at 7754df1
as proposed local proofs. Their listed inputs remain in force.

## Place theorem

**Inputs.** In the inverse direction take exactly the ring and
response hypotheses of P09.4, including Chart, O, a discrete cocompact
response subgroup $L$ and I. The subgroup can be *derived* by P09.10
at 7802db2, Proof ⟨1⟩2–4, from its continuous joint reading, or
P09.3 at 676f43f, Lattice test ⟨1⟩4 and Multiplier test ⟨1⟩3–6,
from the sharp tests there. In the latter case use P09.2 at 0c87d9c
as specified in P09.3. These are alternative hypotheses for this
application. For the converse take any global field $F$, and a unit
$b$ of its adèle ring with no chosen coordinates for the observer.

**Output.** The following procedure is intrinsic.

1. Form the scalar multiplier field $K\subset A$.
2. Form the minimal nonzero idempotents of $A$ for the order
   $e\le e'$ iff $ee'=e$. For each such $e$ take the topological
   ring $A_e=eA$ and the map $K\to A_e$, $x\mapsto ex$.
3. On a disconnected factor take the elements with relatively compact
   nonnegative powers as $O_e$ and their nonunits **in this subring**
   as $\mathfrak m_e$. Use its powers for the integer valuation and
   the finite levels. On a connected factor test whether $-e$ has a
   square root.
4. Use these factors in the restricted product relative to the $O_e$,
   with every connected factor included.

The maps in step 2 are exactly the completions at **all** places of $K$,
one per place. The connected factors are real and complex, the latter
exactly those passing the square-root test. The map $a\mapsto(ea)_e$
is a canonical topological ring isomorphism identifying $K$ with its
diagonal and $L$ with $bK$ for a unit scale, defined up to $K^\times$.
The valuations, finite rings, residue characteristics and degrees, and
absolute product formula in the normalisation of P09.12 follow. Neither
a pole in positive characteristic nor a complex orientation is required
to get these unlabelled outputs. Conversely every $(\mathbb A_F,bF)$
is in the image. No relative ramification index in equal characteristic
is declared without its base map.

## Proof of reconstruction

**⟨1⟩1.** There is an isomorphism $J:\mathbb A_K\to A$ of
topological unital rings agreeing with the recovered inclusion on $K$.

**Proof.** P09.4, Proof ⟨1⟩2–5 gives the global field, unit scale and
$\Theta_k$ for a rational base $k$ inside $K$. Use P09.13, All arrows
⟨1⟩3–5 for the **same** inclusion $k\to K$. Its source is
$\mathbb A_k\otimes_k K$ with the same finite-basis topology, and
$1\otimes x$ maps to the diagonal of $x$. Compose its inverse with
$\Theta_k$.

**⟨1⟩2.** On $\mathbb A_K$ the minimal nonzero idempotents are the
single-place coordinate projections.

**Proof.** In a field an idempotent is zero or one. Every tuple of
these values is an adèle since each finite entry is integral. The
given order is inclusion of supports, so its atoms are the singletons.

**⟨1⟩3.** For $e=J(1_v)$ the ring $A_e$ with unit $e$ is the
completion $K_v$ under the actual projection of $K$.

**Proof.** On the adèle side the single-factor inclusion and
projection are continuous with the given local topology by the
restricted product charts. Restrict $J$ from ⟨1⟩1 to that factor.
Multiplication by $e$ on $K$ now gives the original dense embedding.
P09.13, Recognising factors as completions ⟨1⟩1–4, includes the
exhaustiveness and uniqueness over each rational place.

**⟨1⟩4.** Step 3 detects the archimedean factors, their metric
topologies and their exact coordinate ambiguity.

**Proof.** P09.12 gives real or complex factors at infinity over
$\mathbb Q$. These are connected, whereas finite-residue factors
have an open proper subgroup and are totally disconnected by
valuation balls. Only the complex field admits a square root of
negative one. A continuous field identification is forced on
the rational subfield, hence on its closure $\mathbb R$. In the
complex case it then has exactly the two choices for $i$ by P09.12,
Archimedean factors ⟨1⟩2.

**⟨1⟩5.** The other factors have exactly the finite levels and
normalised valuations in step 3.

**Proof.** In P09.12, Complete finite-residue extensions ⟨1⟩3–5,
powers stay in the compact integer ring for valuation at least zero
and have unbounded modulus for negative valuation. The nonunits in
that ring form its unique maximal ideal. With $v(0)=+\infty$, read
$v(x)$ for $x\ne0$ in the ring as the largest $n$ with
$x\in\mathfrak m_e^n$, and use $v(x)=-v(x^{-1})$ outside it.
The quotients $O_e/\mathfrak m_e^n$ have size $q_e^n$ by the
successive uniformiser quotients, $q_e=|O_e/\mathfrak m_e|$.
The prime $p$ is the additive order of $1$ in the residue field and
$f=\log_p q_e$ its prime-field degree. In characteristic zero
$v(p)$ is the ramification index over the rational prime. The
additive characteristic of the ambient factor is detected by the
full integer action, or by the intersection of the powers.

**⟨1⟩6.** The field of constants of a recovered function field is
intrinsic and gives the degree convention over the full constants.

**Proof.** Put $C=K\cap\prod_e O_e$ in positive characteristic.
It is finite by compactness of the product and discreteness of $K$
(the compact intersection argument of P09.9, Rank equality ⟨1⟩1).
It is a finite domain with unit, hence a field since multiplication
by a nonzero element is injective and therefore onto. Every element
algebraic over $\mathbb F_p$ belongs to a finite field and its
nonzero powers have finite order, giving valuation zero everywhere.
Thus $C$ is exactly the algebraic constant field. It embeds in
each residue field by the same unit argument. The geometric degree
of the place over these constants is $\log_{|C|}q_e$.

**⟨1⟩7.** The procedure gives the restricted product itself, without
a choice of rational parameter.

**Proof.** Apply ⟨1⟩3–5 componentwise to $J$. Each local map is a
homeomorphism preserving the finite integer ring. Products of such
maps preserve the finite exceptional sets and the product charts
in both directions. The resulting map out of $A$ is exactly
$a\mapsto(ea)_e$, independent of $J$. The restriction of each
local identification on dense $K$ fixes the place and the map to
the abstract completion, even when a choice of complex coordinate
is retained separately.

**⟨1⟩8.** Each $x\in K^\times$ satisfies
$\prod_e |ex|_e=1$ with $q_e^{-v_e}$ at finite places and ordinary
real or squared complex values at infinity.

**Proof.** P09.4, Proof ⟨1⟩6 gives the rational determinant identity.
For each rational $w$, use P09.13, All arrows ⟨1⟩3, to split the
local regular representation into the finite direct sum of the
multiplication maps in the factors over $w$. Their determinants
multiply. P09.12, Complete finite-residue extensions ⟨1⟩5 and
Archimedean factors ⟨1⟩3 identify each determinant modulus with
the specified value. Finite support follows from P09.13, All arrows
⟨1⟩1.

**⟨1⟩QED.** Steps ⟨1⟩1–8 establish the inverse, including the
diagonal, all local factors and the product formula.

## Converse and calibrations

**Inputs.** A global field $F$ and $b\in\mathbb A_F^\times$.
The topology of the unit group when used as a parameter space is the
subspace topology of $a\mapsto(a,a^{-1})$ in the product of two
additive rings. A calibration between such pairs is a topological
unital ring isomorphism $\sigma$ and a target unit $s$ with
$L'=s\sigma L$.

**Output.** The ring and line pass exactly the tests of the place
theorem. The construction recovers $F$ and transports its places
and towers by the induced isomorphism of fields.

**⟨1⟩1.** $\mathbb A_F$ satisfies Chart and is Hausdorff second
countable.

**Proof.** The rational base has countably many places. Each has
finitely many extensions by P09.13, All arrows ⟨1⟩3. Each factor is
Hausdorff second countable by P09.12 and its finite-dimensional
basis topology. The product of integral balls is profinite, with
a countable basis by finite support and finite levels. The ring
is covered by countably many open product charts by permitting
finite exception sets. Combine the finitely many archimedean real
coordinates with the profinite subgroup. This also proves local
compactness. Ring operations are continuous by enlarging the
finite exceptional set for any two inputs and using closure of the
other integer rings.

**⟨1⟩2.** There is no proper open ideal.

**Proof.** Such an ideal would meet each single factor in an open
additive neighbourhood of zero, containing a nonzero element since
the local fields are nondiscrete. It would contain every single
factor by field multiplication. Finite-support tuples are dense by
the product charts, and an open additive subgroup is closed.

**⟨1⟩3.** $bF$ is discrete cocompact with irreducible scalar action.

**Proof.** Use P09.13, All arrows ⟨1⟩5 over a rational base to
identify the diagonal with the finite-dimensional vector-space model
of P09.9, Rank equality ⟨1⟩10 and its QED. Multiplication by $b$ is
a homeomorphism. P09.4, Proof ⟨1⟩7 gives exactly $F$ for the
multipliers and the transitive scalar action.

**⟨1⟩4.** Calibration restricts to the field and acts on every
integer level by the same coordinate map.

**Proof.** P09.4, Isomorphism law ⟨1⟩1, gives the field restriction.
The ring map preserves minimal idempotents, their projected field
elements, connectedness and compactness of the powers. Thus it
preserves the integer rings and powers of their maximal ideals.
For $l\ge m\ge n$ all routes on a residue class give the image of
the same representative reduced at level $n$.

**⟨1⟩QED.** Steps ⟨1⟩1–3 give the converse and ⟨1⟩4 gives the
comparison. The identity acts trivially. For $(\tau,u)$ following
$(\sigma,s)$ the new scale is $u\,\tau(s)$ but the place maps
come solely from $\tau\sigma$, so the finite-level and line
comparisons compose with the same intermediate frames.

## Boundary

The converse here concerns the ring and line. Realising them by a
specific joint preparation with an accessible measurement and proving
its convergence are separate. A place over a ramified extension
requires the base embedding before it has a relative $e$ or an
inertia group. An isomorphism of the unmarked topological rings alone
need not carry the multiplier field. The latter is the next
adversarial test.
