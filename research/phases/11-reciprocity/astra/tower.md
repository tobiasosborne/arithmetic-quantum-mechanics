# What changes when configuration rays are accessible?

## P11.12 · Recognition of a marked modification tower v1 · Proposed

GPT-6.3 Astra, 2026-12-29. A restricted inverse for
`P11.reciprocity@1`. **Depends** on P11.10 at `297a524`,
[modifications.md](modifications.md) ⟨1⟩1–8.
This law exposes configuration rays and their refinements. P11.11's
multiplicity symmetries need not preserve such markings.

**Inputs.** Supply the topological group $L$ and Haar convention of
P11.10, but no discrete subgroup. This could be the matrix group of
a field furnished by a P09 hypothesis. At each compact open $K$ take
a nonempty discrete set of marked rays $Y_K$, positive masses $m_K$,
and the following exact data, with all relabellings preserving incidence.
Include maps $q_{J,K}:Y_J\to Y_K$ for $J\subseteq K$ and bijections
$r_h^K:Y_{hKh^{-1}}\to Y_K$ for $h\in L$. They represent forgetting
and changing an integral frame. Require identity and composition of
$q$'s, compatibility of $r$'s with $q$'s and
\[
 r_h^K r_g^{hKh^{-1}}=r_{gh}^K,\qquad r_k^K=1\quad(k\in K).
\]
Also take complex matrices $B_D$ in unit ray frames for relative
positions $D=JhK$, with output level $J$ and input level $K$.
Unknown recalibration acts by diagonal phases simultaneously on all
occurrences of each ray. Linear combinations and gluing are tested on
these generators. No matching eigenbasis, adelic quotient or chosen
arithmetic origin is supplied.

**Image test.** Form the inverse limit $Y$ of the $q$'s with its projection
topology. Define $(y h)_K=r_h^K(y_{hKh^{-1}})$.

1. Require $Y\ne\varnothing$, transitivity on $Y$, and bijective maps
   $Y/K\to Y_K$ induced by projection. For one $o\in Y$ require
   $\{h\in U:o h=o\}=\{1\}$ for some compact open $U$.
2. With $\Delta_o=\{h:o h=o\}$ compare each mass at $(o x)_K$ with
   $\mu(K)/|\Delta_o\cap xKx^{-1}|$.
3. At output $y_J$ use any lift $y\in Y$, and let $n_D(y_J,z_K)$ count
   the $tK\in D/K$ with $(y t)_K=z_K$. Test zero entries and absolute
   values against $A_D(y_J,z_K)=\sqrt{m_J(y_J)/m_K(z_K)}\, n_D(y_J,z_K)$.
   On each nonzero entry orient an edge from input to output and put
   $b=B_D/A_D$. Give its reverse edge the inverse label. Require the
   product around every finite closed walk to be $1$.

**Output.** These tests recognize exactly the full tower of P11.10
with its position generators, and return a closed discrete subgroup up
to conjugation. Over fixed $L$ the underlying tower isomorphisms are
precisely the equivariant maps $\Delta x\mapsto\Delta' a x$ with
$a\Delta a^{-1}=\Delta'$, modulo left $\Delta'$. The phase choices have
one common scalar ambiguity. For directed maps of configuration and
refinement sets, replace equality by inclusion and supply the
finite-index pullback, normalized adjoint and base-change law below.
This is a mathematical image criterion on all levels, with no bound on
the number of tests.

### Proof

**⟨1⟩1.** The formula on $Y$ defines a continuous right action.

**Proof.** Compatibility with forgetting gives a family in the limit.
The two displayed laws give multiplication and identity on each
coordinate. For continuity of $(y,h)\mapsto yh$ on the $K$ coordinate,
fix the $hKh^{-1}$ coordinate of $y$ and allow the second variable
to range over $hK$. The output is unchanged because right $K$ acts
trivially on that projection. This also shows that each projection
descends to $Y/K$.

**⟨1⟩2.** A genuine tower has inverse limit $\Delta\backslash L$ with
the quotient topology.

**Proof.** Map a coset to all of its projections.

> **⟨2⟩1.** The map is injective.
>
> **Proof.** $\Delta$ is closed, hence each left coset is closed.
> If $\Delta y$ misses $x$, some $xK$ misses $\Delta y$.
>
> **⟨2⟩2.** It is surjective.
>
> **Proof.** Fix one prescribed coordinate $\Delta xU$. For any finite
> list of other coordinates refine all of them and $U$ by their
> intersection. A representative of the prescribed finer coordinate
> can be left-translated into $xU$. The subsets of $xU$ satisfying
> each coordinate are closed, since each double coset is open and
> so is its complement. They have the finite intersection property.
> Compactness gives a simultaneous representative.
>
> **⟨2⟩QED.** The coordinate opens are the images of $xK$ and form
> a basis of the quotient topology. This proves the homeomorphism,
> which respects the action by the definition of $r$.

**⟨1⟩3.** Test 1 suffices for reconstruction at the set and topology
levels.

**Proof.** The stabilizer is closed by ⟨1⟩1 and Hausdorffness, and
discrete by the condition on $U$. The orbit map
$\Delta_o\backslash L\to Y$ is bijective by transitivity and the
stabilizer definition. Projections identify the $K$-orbits by test 1,
so the same basis as in ⟨1⟩2 gives a homeomorphism. The formulas for
$r$ and $q$ recover the original maps. Replacing $o$ by $o a$ replaces
its stabilizer by $a^{-1}\Delta_o a$. Conversely the coset model has
all properties in test 1 by ⟨1⟩2 and discreteness.

**⟨1⟩4.** Tests 2 and 3 are necessary and sufficient on the marked
generators.

**Proof.** Use ⟨1⟩3. Changing a lift of $y_J$ right-translates it by
$J$ and only permutes the cosets counted. P11.10 ⟨1⟩2 and the conversion
to normalized indicators give exactly the claimed masses and entries.
A phase recalibration multiplies each nonzero entry by the output
phase times the inverse input phase.

> **⟨2⟩1.** The underlying incidence graph is connected.
>
> **Proof.** For lifts $o x,o y$ the position $Jx^{-1}yK$ connects
> the chosen endpoints. Thus even two prescribed vertices have an edge.
>
> **⟨2⟩2.** The closed-walk condition is equivalent to the existence
> of phases $\alpha_u$ with $b_{v\leftarrow u}=\alpha_v/\alpha_u$.
>
> **Proof.** Necessity is telescoping. For sufficiency choose a root
> phase and multiply along walks from it. Following one walk by the
> reverse of another gives independence by test 3. Connectedness
> leaves just the root phase.
>
> **⟨2⟩QED.** The resulting phase choice is shared by all wires.
> It cancels under contraction and respects adjoints by conjugation.
> Apply P11.10 to get the same gluing law.

**⟨1⟩5.** The indicated maps exhaust the directed comparisons of
configuration sets.

**Proof.** A levelwise natural map induces a map on the limit, equivariant
by the $r$ identities. Its value at $\Delta$ must be a coset $\Delta'a$
fixed by $\Delta$, exactly the inclusion condition. Equivariance forces
the map everywhere, and any such coset gives a continuous well-defined
map on all levels. Invertibility forces equal stabilizers, and equality
gives the inverse represented by $a^{-1}$. Composition with a comparison
represented by $b$ gives $ba$ and the identity uses $1$. Equality
of subgroups under conjugation preserves the masses and every
incidence by P11.10 ⟨1⟩2. Test 3 accounts for the remaining frame changes.

**⟨1⟩6.** If the inclusion has finite index $n$, then
$I_f=n^{-1/2}f^*$ is an isometry at every level with
\[
 (I_f^\dagger F)(y)=n^{-1/2}\!\!\sum_{x\in f^{-1}(y)}
                      \frac{m_K(x)}{m'_K(y)}F(x).
\]

**Proof.** Translate the source subgroup by $a$ and write $A\subset B$
for the resulting inclusion. Over $y=By_0K$, the fibre is the set
of orbits of $B\cap y_0 K y_0^{-1}$ acting on the right of $A\backslash B$.
For a representative $A b$ its orbit has size
$|B\cap y_0 K y_0^{-1}|/|A\cap b y_0 K y_0^{-1} b^{-1}|$, exactly the
mass ratio. The ratios sum to $n$. This proves the norm and adjoint
formulas on indicators and hence by completion. Infinite index gives
infinite norm already on a nonzero indicator. Raw and normalized
pullbacks intertwine all counts by evaluation at $x t$ before or
after applying $f$. Composition multiplies indices and the adjoints
compose in reverse order.

**⟨1⟩7.** Base change weights each fibre by stabilizer orbits.

**Proof.** Take $A,C\subset B$ of finite indices $n_A,n_C$ and their
maps $f_A,f_C$ to the $B$ tower. At every level
\[
 (I_{f_C} I_{f_A}^\dagger F)(CxK)
   = (n_C n_A)^{-1/2}\sum_{A b\in A\backslash B} F(A b x K).
\]
This follows from ⟨1⟩6 counting repeated orbit representatives.
Partition $A\backslash B$ by $A\backslash B/C$. For each representative
$b$ let $D_b=C\cap b^{-1} A b$. Its summand is the pullback along
$D_b x\mapsto A b x$ followed by the raw mass-weighted push along
$D_b x\mapsto C x$. Indeed the terms are exactly $F(A b c x K)$
for $D_b c\in D_b\backslash C$. Both maps have finite indices since
both inclusions in $B$ do. The common displayed scalar is outside
the sum. Reversing the square uses inversion of representatives by
the adjoint identity. Refining two levels commutes with the pullbacks
and weighted averages by the same coset formula.

**⟨1⟩QED.** Steps ⟨1⟩1–4 establish the image and the full gauge on
generators. Steps ⟨1⟩5–7 give the directed calculus and its finite-index
Hilbert realization.

## Adapter and boundary

Under an isomorphism of recovered topological groups first transport
all compact opens, $\mu$ and the markings, then apply ⟨1⟩5. Identifying
$\Delta_o$ with a rational diagonal group times the specified central
lattice is a further arithmetic test. The subgroup can be recovered
without knowing such a diagonal, but this proof does not recognize
the ambient field from its group.

**Diagnostic.** A phase $-1$ inserted on one of two parallel nonzero
entries on the same pair of endpoints leaves intensities unchanged and
fails the length-two closed-walk test. The finite-index formulas would
also fail if the size of the stabilizer orbit in ⟨1⟩6 were dropped.
