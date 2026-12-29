# Does every compatible comparison come from a unique geometric arrow?

**P01.3 v1 · Proposed · GPT-6.3 Astra · 29 December 2026.**
Implements the all-map, unit, counit and recalibration fields of
`P01.duality@1` for ordinary small schemes. The physical inputs are
the [network signature](atlas.md#raw-inputs-and-the-test). Passing to its
theory allows joint evaluation of records and changes of presentation.
A comparison can move the finest observation to a coarser one. It need
not be a deterministic channel.

## Operational category

**Definition.** Objects $L,M,N$ are passing networks of P01.2. Charts
of $L$ have control rings $A_i$, those of $M$ have $B_j$. To describe a
comparison $L\to M$, use the following records on **each** chart $j$
of $M$.

1. Choose a finite basic cover at controls $s_{jd}\in B_j$, as in P01.6.
   For each member give one chart $i=i(j,d)$ of $L$ and a passing
   P01.4 comparison
   $$
                    A_i\longrightarrow (B_j)_{s_{jd}} .                 \tag{4}
   $$
   A cover member can be empty. Every localization here can be built by
   one free control and a collapse.
2. For every joint device $r:j\to j'$ of $M$ with receiver ring $C_r$
   and matches $l_r,r_r$, compare the two records indexed by $d,d'$ in
   $$
               (C_r)_{l_r(s_{jd})\,r_r(s_{j'd'})}.                    \tag{5}
   $$
   Require the **agreement** test of $L$ on the resulting two maps,
   with identity and reversed links of $M$ also included. The extensions
   to (5) are unique by basic inversion.
3. Identify two record families if, on every common refinement
   $(B_j)_{s_{jd}s'_{je}}$ within one chart, the two assignments pass
   agreement in $L$. This compares every $d,e$. Write
   $\operatorname{Comp}(L,M)$ for the resulting classes.

Use the unit cover and the identity on the same chart for the identity.
To compose $L\to M\to N$, start on a member $T$ of the second cover
with its assignment $B_j\to T$. Localize $T$ in turn at the images of
the first cover's $s_{jd}$. On these pieces substitute (4) and extend
on fractions. Nested basic restrictions are again basic. All of these
instructions are on the recovered control operations and mixed tests.
There is no allowed gate indexed by the arrow to be recovered.

**Definition (windows).** For any single passing chart with ring $T$ write
$\mathcal A(T)$ also for its network with one chart and no actual links.
An assignment of the laboratory $T$ in $L$ is a class
$$
          \mathcal P_L(T)=\operatorname{Comp}(L,\mathcal A(T)).
$$
The word *window* below means $T$ together with such an assignment.
Assignments permit specified control tests on a variable common device.
Given a comparison of laboratories $T\to T'$, pull the cover into $T'$
and apply the extension rule of composition. The family of assignments
is **derived**, never included in the observed data.

The indexed operations on a chart include all the operations of P01.4.
A chart word is usable on a window whose assignment is represented
by a single map $A_i\to T$ on the unit cover of the named chart.
A joint-device word uses a factorization through its two-port matches.
One can also work after a cover of the window, with the compatibility
test (5). For controls required jointly on the whole window, first
descend them by P01.6 and form the reading only afterwards. The same
rule applies to each chosen joint subexperiment in a disjoint parallel
product. The theory includes all spectator extensions and collapses of
the window and their exact complex readings as in P01.4. Thus it has
both the original experiments on their own devices and their evaluations
in compatible contexts. A translation of a partial experiment pulls back
its **domain of availability** together with its readings.

## Global comparison theorem

**Inputs.** Any passing networks $L,M,N$. Write $X_L,X_M,X_N$ for the
schemes reconstructed by P01.2. Let $\mathsf{Sch}$ be the category of
all small schemes and ordinary morphisms. Mapping spaces are discrete
sets. No extra quotient by arithmetic automorphisms is taken.

**Output.** The above prescription is a category $\mathsf{Op}$, with
natural bijections
$$
 \operatorname{Comp}(L,M)
 \ \cong\ \operatorname{Nat}(\mathcal P_M,\mathcal P_L)
 \ \cong\ \operatorname{Hom}_{\mathsf{Sch}}(X_M,X_L).
 \tag{6}
$$
Naturality here is for the intrinsic comparisons of P01.4. Operations,
refinements, tensor, adjoints, and complex closed tests are preserved by
pullback on their indicated domains. The construction gives an adjoint
equivalence $E:\mathsf{Sch}^{op}\rightleftarrows\mathsf{Op}:R$ with
triangle identities, in particular
$$
     \operatorname{Hom}_{\mathsf{Sch}}(X,Y)
       \cong \operatorname{Comp}(E(Y),E(X)).
$$
Changing presentations, restricting to a base and computing points are
functorial. No claim concerns arbitrary higher stacks at this stage.

**Depends.** Local proofs P01.1 v1 at `28371cc`, ⟨1⟩5–⟨1⟩6,
P01.4 v1 at `3dbe37e`, ⟨1⟩3–⟨1⟩7, P01.6 v1 at
`c1dcfc9`, ⟨1⟩1–⟨1⟩7 and P01.2 v1 at `6c5a3e0`,
⟨1⟩1–⟨1⟩8. External [G0–G5](sources.md) at `4d0fa3d`. All
schemes used below have the affine charts produced in P01.2, and all
chart maps are unital maps in the variance required by G3.

**⟨1⟩1.** A passing record family defines a unique scheme morphism
$X_M\to X_L$ with the indicated restrictions.

**Proof.** Work on the actual basic open cover of each $U_j$ in $X_M$.

> **⟨2⟩1.** Each member gives a scheme arrow from that basic open
> into $X_L$.
>
> **Proof.** By P01.6 and G2 the member has ring $(B_j)_{s_{jd}}$.
> Equation (4) is a unital map by P01.4, hence gives the affine arrow
> to the chosen chart of $X_L$ by G3. Compose with its inclusion.
>
> **⟨2⟩2.** The arrows agree on every intersection of two members.
>
> **Proof.** In one chart use the formal identity link. Between charts,
> their overlap is covered by the joint opens by P01.2 ⟨1⟩7. On
> each joint open the two further restrictions have precisely the
> ring (5) by G1–G2. The test in (5) means equality there by
> P01.2 ⟨1⟩3, hence equality on the whole intersection by separation
> of maps on a domain cover.
>
> **⟨2⟩QED.** The members cover $X_M$. Apply the gluing proof of
> P01.2 ⟨1⟩5 / ⟨2⟩2 to the maps into $X_L$.

**⟨1⟩2.** Two passing record families yield the same arrow exactly
under the stated identification.

**Proof.** For each $j$ the pairwise intersections of the two covers
cover $U_j$ and have rings $(B_j)_{s_{jd}s'_{je}}$. On these opens
P01.2 ⟨1⟩3 says agreement is equality in $X_L$. Apply the same
separation used in ⟨1⟩1 / ⟨2⟩2. This also proves that the
identification is an equivalence relation.

**⟨1⟩3.** Every morphism $f:X_M\to X_L$ gives a passing family.

**Proof.** For each $U_j$ the inverse images of the target charts cover
it by opens. Refine to a finite basic cover by G1. On a member mapping
into one target chart the factorization is unique by G3 and gives the
unital map (4) by G2–G3. P01.4 turns it into a comparison. The arrows
on (5) are restrictions of the same $f$ so P01.2 ⟨1⟩3 gives the
required tests. For an empty chart the empty cover suffices.
Applying ⟨1⟩1 recovers $f$. Step ⟨1⟩2 removes every choice, including
the choice of a chart on a member.

**⟨1⟩4.** The prescribed composition and identities give the first
and last terms of (6) contravariantly in the reconstructed schemes.

**Proof.** For two passing families let $f:X_M\to X_L$ and
$g:X_N\to X_M$ be their arrows from ⟨1⟩1.

> **⟨2⟩1.** The composite records cover every chart of $N$.
>
> **Proof.** A comparison $B_j\to T$ takes a unit equation to a unit
> equation, so the first cover pulls back to a cover of $T$ by
> P01.6 ⟨1⟩2. If $T=C_s$ and a new control is $a/s^d$, the
> composite basic restriction is at $sa$ on $C$. Union gives the cover.
>
> **⟨2⟩2.** On each such piece the composite before descent is the
> restriction of $fg$.
>
> **Proof.** The second map carries this piece into the first one's
> chosen domain by G1. The unique extension to fractions gives the
> composite of affine ring maps by G0 and G3. P01.4 ⟨1⟩7 makes
> every translated word and every inverse-image collapse agree with
> the direct composite, before gluing.
>
> **⟨2⟩3.** The composite passes (5) and is independent of
> representatives.
>
> **Proof.** Its restrictions come from $fg$ by ⟨2⟩2. Apply the
> agreement argument of ⟨1⟩3 and the equality criterion of ⟨1⟩2.
>
> **⟨2⟩QED.** Identity records give the identity morphism by ⟨1⟩1.
> Both bracketings of three families give the same threefold composite
> by ⟨2⟩2 and hence the same class by ⟨1⟩2. Refinement witnesses can
> be compared on the common products of all denominators. Their maps
> there are forced by localization, so all further associativity and unit
> diagrams agree on that refinement.

**⟨1⟩5.** The assignments recover every natural comparison and impose
no extra ones.

**Proof.** By ⟨1⟩1–⟨1⟩4 a single laboratory $T$ gives exactly
$\operatorname{Hom}(\operatorname{Spec}T,X_L)$. This describes derived
data, not the definition of the laboratory test. Here is the inverse
on transformations using only chart assignments.

> **⟨2⟩1.** A comparison $L\to M$ yields a natural transformation
> $\mathcal P_M\to\mathcal P_L$.
>
> **Proof.** Compose a window on the right of that comparison.
> Associativity in ⟨1⟩4 gives naturality for every tested $T\to T'$.
>
> **⟨2⟩2.** Conversely, let $\alpha$ be natural. For every chart $j$
> of $M$ apply $\alpha_{B_j}$ to its identity assignment into $M$.
> Representatives of the results give a passing record family.
>
> **Proof.** The two assignments on any joint device of $M$ given
> by its two charts are equal in $\mathcal P_M(C_r)$ by the actual
> link. Naturality for $l_r,r_r$ makes their images equal there.
> Using the definition of equality of representatives yields exactly
> the tests on (5), also for identity links. The choices change the
> family only by ⟨1⟩2.
>
> **⟨2⟩3.** This family induces $\alpha$ on every window.
>
> **Proof.** Each window has a basic cover on which its assignment
> is obtained by change of laboratory from one of the chart identity
> assignments. Naturality there forces agreement with the family of
> ⟨2⟩2. The cover criterion of ⟨1⟩2 gives equality on the original
> window. Conversely extracting records from ⟨2⟩1 at each identity
> assignment gives the original class by the same criterion.
>
> **⟨2⟩QED.** Steps ⟨2⟩1–⟨2⟩3 identify both sides of the first
> bijection of (6). In particular all natural comparisons can already
> be specified by finitely many local choices per domain chart.

**⟨1⟩6.** Pullback preserves the specified operations and all their
readings in the indexed sense.

**Proof.** Fix the transformation of ⟨1⟩5, a window of $M$ with
assignment $z$ on $T$, and an available expression of $L$ at its image.

> **⟨2⟩1.** A factorization of the image through a particular chart
> or joint open is unique on its domain.
>
> **Proof.** For two assignments into one chart, agreement there is
> equality by P01.2. For a joint open, use one of its endpoint
> charts and uniqueness of extension on fractions. On a covering
> domain use P01.6 ⟨1⟩3. This also shows that the domain pulls back
> to an open in the window, since locally the test is factorization
> through open embeddings in the schemes of ⟨1⟩1–⟨1⟩3.
>
> **⟨2⟩2.** On a piece where (4) applies, pulling an expression
> back and evaluating on $z$ gives its evaluation at the image of
> $z$, with the same spectators and target resolution.
>
> **Proof.** Every original letter uses the composite of the control
> matches. An extra receiving letter is the displacement determined
> by its joint match by P01.2 ⟨1⟩1. Composition on controls, the
> pullback of a target ideal, and the coordinate isometry for the
> composite are exactly P01.4 ⟨1⟩5 and ⟨1⟩7. Apply P01.4
> ⟨1⟩6 for open equations tested against additional controls.
>
> **⟨2⟩3.** This evaluation is independent of every presentation
> choice on the whole indicated window.
>
> **Proof.** A common refinement compares factorizations by ⟨2⟩1.
> Compatible controls on the window lift uniquely by P01.6 ⟨1⟩3.
> Compatible ideals lift by P01.6 ⟨1⟩4, and inverse images commute
> with restriction by P01.6 ⟨1⟩7. Joint returns are computed as
> in P01.6 ⟨1⟩5. For open terms compare matrix coefficients by
> inserting arbitrary input and output normal words of the window
> before making the same joint comparison. Their span is dense by
> P01.1. No gluing of already combined scalar values is used.
>
> **⟨2⟩QED.** The evaluations on all windows agree letter by letter
> in the named contexts, including their adjoints. Hence composition,
> contraction against the preparation, tensor, permutations, finite
> coherent sums and their complex closures commute with pullback.
> Normalized probabilities then agree as well. This does not identify
> the two *finest* indices when a control vanishes under the comparison.

**⟨1⟩7.** The reconstruction and forward construction have canonical
unit and counit satisfying the two triangle laws.

**Proof.** Use $\mathsf{Sch}^{op}$ for the source of $E$. In the
calculations below, an operational arrow $a:L\to M$ has ordinary
geometric representative $r(a):X_M\to X_L$.

> **⟨2⟩1.** Set $RL=X_L$, and send $a$ to $r(a)$ viewed in the
> opposite category. For $E(X)$ take all affine opens and one link
> for each common principal open for each ordered pair of distinct
> charts. There is a canonical isomorphism $c_X:X_{E(X)}\to X$.
>
> **Proof.** Step ⟨1⟩4 gives functoriality of $R$. The chosen charts
> and links are small collections of subsets and satisfy the forward
> rule by P01.2 ⟨1⟩2. The glued isomorphism follows from P01.2
> ⟨1⟩7. No such complete atlas is required as input to reconstruction.
>
> **⟨2⟩2.** For $f:X\to Y$ in schemes define $E(f):E(Y)\to E(X)$
> by $r(E(f))=c_Y^{-1}f c_X$. This gives a functor and a natural unit
> $\eta_X:X\to RE(X)$ in $\mathsf{Sch}^{op}$ represented by $c_X$.
>
> **Proof.** Existence and uniqueness follow from ⟨1⟩1–⟨1⟩3.
> In composites the intermediate $c$ cancels. Naturality is
> $c_Y r(E(f))=f c_X$, which also gives the identity law.
>
> **⟨2⟩3.** Define the counit $\varepsilon_L:E(RL)\to L$ by
> $r(\varepsilon_L)=c_{X_L}^{-1}$. It is a natural isomorphism.
>
> **Proof.** Again use ⟨1⟩1–⟨1⟩4. For $a:L\to M$ the two routes
> from $E(RL)$ to $M$ have geometric maps
> $c_{X_L}^{-1}r(a)$ and
> $c_{X_L}^{-1}r(a)c_{X_M}c_{X_M}^{-1}$, respectively. Their
> equality gives naturality, and the inverse map is represented by
> $c_{X_L}$.
>
> **⟨2⟩4.** Both triangles commute.
>
> **Proof.** In $\mathsf{Sch}^{op}$ the composite
> $R(\varepsilon_L)\eta_{RL}$ is represented by
> $c_{X_L}c_{X_L}^{-1}=1$. In $\mathsf{Op}$ the composite
> $\varepsilon_{E(X)} E(\eta_X)$ is represented by
> $c_{X_{E(X)}}c_{X_{E(X)}}^{-1}=1$ by ⟨2⟩2. Use the faithfulness
> in ⟨1⟩2 for the second equality of arrows.
>
> **⟨2⟩QED.** The two functors and the natural isomorphisms form
> the claimed adjoint equivalence. Passing from any raw presentation
> to the complete one and back is the counit and its inverse.

**⟨1⟩8.** The comparison group of a presented space is its geometric
automorphism group in opposite order. The equivalence restricts to
every fixed base and recovers points and covers as diagrams.

**Proof.** The inverse criterion follows from equality, units and
composition in ⟨1⟩2–⟨1⟩4. The homomorphism in forward group order
sends $g$ to $E(g^{-1})$. Raw symmetries from P01.2 ⟨1⟩8 act through
their induced scheme maps, so permutations over the identity disappear.
A structural arrow $X\to B$ gives $E(B)\to E(X)$. Commuting triangles
are preserved and reflected by (6). In particular $T$-points over $B$
are exactly comparisons $E(X)\to E(T)$ commuting with the two arrows
out of $E(B)$. A section has composite $1_{E(B)}$. A specified cover
over $X$ and its automorphisms are recovered by this same slice
construction. Basic open covering families are detected by P01.6.
Additional geometric properties of a cover can be checked on the
recovered morphism. No decision procedure for arbitrary properties
of infinite inputs is implied.

**⟨1⟩QED.** Steps ⟨1⟩1–⟨1⟩5 prove (6) by two explicit inverse
constructions. Steps ⟨1⟩6–⟨1⟩8 give the operational laws, triangles
and recovered symmetries and points. The assignment and comparison
sets have no residual higher automorphisms. Isomorphisms of **objects**
retain precisely the indicated geometric groups.

## Boundary and use

**Adapter.** On one-chart laws the unit-cover representatives give
P01.4 exactly. Indeed (6) and G3 identify both sides with the same
map of rings. In the other direction a choice of compatible assignments
on chart windows gives a comparison by ⟨1⟩5 / ⟨2⟩2. This second
description has no geometric test-object oracle. The joint positive
readings and the comparison criterion build those assignments.

**Tests.** The inclusion and residue of the dual numbers from P01.5
compose correctly on every further restriction by ⟨1⟩4. A disagreement
on one triple of common windows prevents passing (5) or the cycle test
of P01.2. The sharp obstruction to a stronger unindexed reading
requirement is [P01.5](obstruction.md).

**Sources.** External uses are [G0–G5](sources.md).

**Open.** General base-change calculations and composition of
correspondences are treated separately. The equivalence concerns a
specified language and its derived contexts. A derivation of the port
access from a less structured apparatus needs another argument.
