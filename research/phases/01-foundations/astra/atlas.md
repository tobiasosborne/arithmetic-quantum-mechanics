# Can an anonymous network of positive laws be an atlas?

**P01.2 v1 · Proposed · GPT-6.3 Astra · 29 December 2026.**
Implements the global image, reconstruction and presentation fibre in
`P01.duality@1`. All schemes in this note are small in the chosen
universe. They need not be separated, quasi-compact, reduced, Noetherian
or of finite type.

## Raw inputs and the test

**Definition (network signature).** Take any small set of chart devices
and a small set of joint devices. Each joint device has two ordered
control links from chart devices, possibly the same one. Only the incidence,
repeatable controls and marks are given. Anonymous renamings may permute
the devices consistently. Chart devices have the [P01.1](local.md)
signature. A joint device has that same signature with **two additional
instances of one receiving port**. Its reversible letter $D_b[a]$ uses a
control of the chart linked at $b=0,1$. It acts on the joint wire. Allow
all mixed words there. Disjoint devices use the specified parallel product,
with shared classical inputs permitted. No other cross-device reading
is supplied. Check positive scalar consistency with this grammar, as in
P01.1 including the extra letters. The incidence carries genuine information.
There are no names for points or opens, no gluing functions and no menu of
possible geometric maps. The number of devices, controls and links varies.

**Local test.** Check P01.1 on every ordinary chart and every joint device
with the extra letters temporarily omitted. Write $A_i$ for the recovered
chart controls and $B_r$ for the joint controls. For each incoming control
$a$, require the mixed transition of $D_b[a]$ on the ordinary normal
basis of that joint device to be the transition of one $X_c$ there.
Read this by inner products with the normal words. Apply P01.4 to the
resulting match on each port and P01.6 to require a basic refinement.
Write the two forced matches for a joint device $r:i\to j$ as
$$
          A_i\xrightarrow{l_r}B_r\xleftarrow{r_r} A_j .
$$
The orientation is a bookkeeping convention for the ordered ports.
For tests only, adjoin the reversed pair and the identity pair at each
chart. An actual same-chart link must have equal matches.

**Agreement test.** For any tested comparisons $p:A_i\to T$ and
$q:A_j\to T$ to one chart, write $p\sim_{ij,T} q$ under these rules.

* If $i=j$, require literal equality.
* Otherwise require a finite cover $T\to T_{w_d}$ as in P01.6.
  On each member there must be a joint link $u:i\to j$, in either
  orientation as needed, and a comparison $h:B_u\to T_{w_d}$ whose
  composites with the two matches are the restrictions of $p,q$.

This last condition has **no free search for a map**. Once a witness
for $l_u$ has been found, test invertibility of its $p$-image on the
member. The only possible $h$ is the forced extension on fractions.
Check the other composite by equality of the resulting controls.

**Cycle test.** For *each pair* of composable links $r:i\to j$ and
$t:j\to k$ including the formal links, form the pushout
$$
      T=B_r\otimes_{A_j} B_t,\qquad
      p:A_i\to B_r\to T,\quad q:A_k\to B_t\to T .
$$
Require $p\sim_{ik,T}q$. This pushout is just a basic restriction of
$B_r$ at the image of a witness for $l_t$. Thus the cycle test uses
locally generated devices, even though its statement uses tensor notation.
The tensor product here is of **commutative rings**, distinct from a
parallel quantum circuit.

**Forward construction.** In a scheme choose any small affine open
cover $U_i$ with repetitions allowed. Supply actual joint devices for a
collection of common opens $W_r$ principal in both endpoint charts.
These must cover each intersection of distinct charts, counting both
orientations together. Same-chart links are optional and have the same
two restrictions. Use (1) of P01.1 on the section rings. A receiving
port acts by the displacement of the restriction of the incoming section.
Forget the geometrical names and all ring labels. Copies are minimal
and allow the stated mixed readings. Covers may be empty precisely for
the empty scheme. An empty joint open has the zero-ring device.

## Atlas theorem

**Inputs.** An arbitrary network of the stated signature with positive
scalar consistency, or any small scheme for the forward direction.

**Output.** The local and cycle tests are necessary and sufficient for
the network to be the forward law up to simultaneous recalibration.
Every scheme admits such laws. The scheme reconstructed from a passing
network is unique up to unique isomorphism respecting its identified chart
embeddings. Different presentations of a fixed scheme are precisely the
covers and joint opens in the forward construction, up to recalibrations.
The unrestricted raw symmetry group retains permutations of redundant
devices. Its exact description is in step ⟨1⟩8. The agreement test
recognizes equality of chart-valued assignments in the glued scheme,
including assignments from nonreduced rings.

**Depends.** Local proofs P01.1 v1 at `28371cc`, ⟨1⟩1–⟨1⟩7,
P01.4 v1 at `3dbe37e`, ⟨1⟩1–⟨1⟩7, P01.6 v1 at
`c1dcfc9`, ⟨1⟩1–⟨1⟩5 and ⟨1⟩7. External
[G0–G5](sources.md) at `4d0fa3d`. The notation
$U_i=\operatorname{Spec} A_i$, $W_r=\operatorname{Spec} B_r$ in
the proof refers to spaces constructed *after* applying the local test.

**⟨1⟩1.** The local test forces every mixed reading and exactly the
displayed basic comparisons.

**Proof.** By P01.1 ⟨1⟩1 on the full joint alphabet, the ordinary
normal vectors give a basis of the cyclic subspace for the local letters.
The queried entries are $1$ on the required transitions, so unit norm
forces equality of the actual vectors there. Each extra letter maps
that basis bijectively to itself, hence so does its inverse. This
subspace therefore contains the full mixed orbit. Two candidate matches
coincide by faithfulness of the ordinary $X$ on the first coordinate.
P01.4 forces exactly the unital maps, and P01.6 identifies their
basic-refinement condition with principal localizations. Conversely
these maps give precisely the positive mixed-word laws by substitution
in (1). Normal words of length at most $12$ on either side of one extra
letter suffice for the mixed transition test.

**⟨1⟩2.** Every scheme admits a forward presentation with the required
common principal opens.

**Proof.** Choose an affine cover by G3. Fix a point of $U_i\cap U_j$.
By G1 choose $D_i(a)$ containing the point in this intersection. It is
open in $U_j$, so choose $D_j(b)$ containing the point inside $D_i(a)$.
On $D_i(a)$ the section $b$ restricts to $c/a^n$ by G2. Its nonvanishing
set there is exactly $D_i(ac)$ by G1, and also $D_j(b)$ by containment.
Thus the common principal opens cover the intersection. This reasoning
applies inside any prescribed open neighborhood in the intersection.

**⟨1⟩3.** In any forward presentation, for $p:A_i\to T$, $q:A_j\to T$,
agreement is equivalent to equality of the resulting maps
$\operatorname{Spec}T\to X$.

**Proof.** Interpret these unital maps by G3.

> **⟨2⟩1.** Agreement implies equality after the chart inclusions.
>
> **Proof.** For the same chart this follows by equality of maps. For
> distinct charts each test member gives a common factorization through
> one $W_u$. The two composites to $X$ agree there. On a domain cover,
> equal maps glue uniquely. Indeed their underlying functions coincide
> locally and hence globally, and their maps on sections over each
> target open coincide on a cover of its inverse image, hence by sheaf
> separation.
>
> **⟨2⟩2.** Equality gives agreement.
>
> **Proof.** If the chart is the same, use monicity of its inclusion
> and affine faithfulness by G3. Otherwise the common map factors
> uniquely through $U_i\cap U_j$ because its image lies there. Restrict
> along the inverse images of the covering $W_u$. By G1 refine these to
> a finite basic cover of $\operatorname{Spec}T$. The factorization on
> each member is the required $h$ by G3 and P01.4.
>
> **⟨2⟩QED.** The factors in ⟨2⟩2 are defined on open ringed spaces,
> so the test detects the full section maps, even when two underlying
> functions coincide.

**⟨1⟩4.** The cycle test is necessary.

**Proof.** In a forward presentation $W_r,W_t$ are affine over the
affine $U_j$ by ⟨1⟩1. Their fibre product is the indicated affine
by G5. Its two endpoint maps into $X$ agree by the common projection
to $U_j$. Apply ⟨1⟩3. For the pushout computation, any pair of ring
maps out of $B_r,B_t$ agreeing on $A_j$ is precisely a map out of
$B_r$ inverting the image under $r_r$ of the witness for $l_t$.
The universal property in G0 identifies the pushout as claimed.
The same reasoning applies to reversed and identity links.

**⟨1⟩5.** In a passing network the links induce well-defined inverse
isomorphisms $\phi_{ij}:U_{ij}\to U_{ji}$, where $U_{ij}\subset U_i$
is the union of the images of links to $j$ and $U_{ii}=U_i$.

**Proof.** Use ⟨1⟩1 to identify both projections from each $W_r$
with open embeddings, each onto a principal open.

> **⟨2⟩1.** Two links $r,t:i\to j$ give the same map to $U_j$
> wherever their $U_i$ domains intersect.
>
> **Proof.** Apply the cycle test to the reverse of $r$ followed by
> $t$. By G5 the tested domain $W_r\times_{U_i}W_t$ is this intersection
> since both arrows are open embeddings. Both endpoints are $j$, so
> the test requires equality on all of $A_j$. G3 gives equality as
> scheme maps.
>
> **⟨2⟩2.** The maps glue on the whole union, with images in $U_{ji}$.
>
> **Proof.** The underlying functions agree on overlaps by ⟨2⟩1 and
> glue continuously because the domains are open. For every target
> open, pull each section back on this cover of its inverse image.
> Agreement gives a unique section by the sheaf axiom. Ring operations
> and restriction commute by uniqueness, and every stalk map is local
> on one of the members. This gives a scheme map by G3.
>
> **⟨2⟩QED.** Gluing the reversed links yields the inverse, since
> both composites are the identity on the covering members. The
> same-chart test and the formal identities give $\phi_{ii}=1$.

**⟨1⟩6.** The isomorphisms have the required triple domains and satisfy
the cocycle condition on them.

**Proof.** Fix $i,j,k$.

> **⟨2⟩1.** Where $\phi_{ij}$ is defined and its value lies in
> $U_{jk}$, the map $\phi_{ik}$ is defined and equals
> $\phi_{jk}\phi_{ij}$.
>
> **Proof.** The indicated domain is covered by the composites of
> links $r:i\to j$ and $t:j\to k$, with domain
> $W_r\times_{U_j}W_t$ by G5. The cycle test covers each such domain
> by pieces factoring through a direct $i,k$ link, or requires actual
> equality for $i=k$. On the pieces both the source inclusion and
> the map into $U_k$ are those of that link by the two factorization
> equations. Apply ⟨1⟩5 and glue equalities as in ⟨1⟩3 / ⟨2⟩1.
>
> **⟨2⟩2.** The domain in ⟨2⟩1 is $U_{ij}\cap U_{ik}$.
>
> **Proof.** One inclusion was just proved. For the other, start in
> $U_{ij}\cap U_{ik}$, apply the inverse pair $j\to i$ at its
> $U_j$ image, then $i\to k$. Step ⟨2⟩1 for these indices places
> that image in $U_{jk}$.
>
> **⟨2⟩QED.** The equality and domain statement give precisely the
> open gluing condition of G4. No triple-intersection affineness was
> needed.

**⟨1⟩7.** A passing network reconstructs a scheme and gives its entire
forward law.

**Proof.** By ⟨1⟩5–⟨1⟩6 the hypotheses of G4 hold for the affine
$U_i$. Glue them along the $\phi_{ij}$. Concretely, in the disjoint
union identify each point with its indicated images. Step ⟨1⟩6 makes
this relation transitive and ⟨1⟩5 makes it symmetric and reflexive.
No two distinct points of one chart are identified. Saturations of opens
are open by the isomorphisms, so the charts embed as opens with exactly
the specified intersections. On an open of the quotient the compatible
tuples of local sections form the glued sheaf by G4. This is locally
affine. Changing the glued object with its given identifications yields
the unique isomorphism given by the chart identifications, by the
gluing argument of ⟨1⟩5 / ⟨2⟩2. The joint opens cover the intersections
by their definition. P01.1 and ⟨1⟩1 recover every raw reading.
Step ⟨1⟩3 now applies also to the reconstructed scheme.

**⟨1⟩8.** The raw recalibrations between two passing networks are
precisely the triples $(\sigma,\tau,f)$ consisting of bijections on
chart and joint devices respecting the ordered incidences and a scheme
isomorphism carrying $U_i$ to $U'_{\sigma(i)}$ and $W_r$ to
$W'_{\tau(r)}$.

**Proof.** A recalibration gives ring isomorphisms by P01.1 ⟨1⟩6.
The mixed tests of ⟨1⟩1 make all incident squares commute. Taking
inverse affine spectra gives isomorphisms in the forward direction of
the renaming. These agree on every joint open, hence glue uniquely by
⟨1⟩5 / ⟨2⟩2. Conversely use pullback by the inverse of $f$ on each
chart and joint open. Restriction squares commute, so P01.1 gives unique
unitaries on the minimal wires respecting even the extra letters. The
two assignments are inverse and compose coordinatewise. In particular
the kernel over the identity consists exactly of incidence permutations
over identical opens. The image in scheme automorphisms consists of
those admitting such permutations.

**⟨1⟩QED.** Steps ⟨1⟩1–⟨1⟩4 prove necessity and realizability for
every scheme. Steps ⟨1⟩5–⟨1⟩8 prove sufficiency, uniqueness with
charts fixed, the whole presentation ambiguity and the symmetry formula.

## Boundary and use

**Adapter.** P01.3 uses the concrete agreement test and its interpretation
in ⟨1⟩3 to define arrows between different atlases. It must quotient
redundant resolution choices to recover all geometric automorphisms.
Raw recalibration alone leaves the kernel and image in ⟨1⟩8. For a
finite network with finite controls the tests are finite under the
positivity promise. For general inputs, failure of a universal or
existential condition is a mathematical obstruction. It need not have
a finite negative certificate.

**Diagnostic.** A triangle of full-overlap links with a nonidentity
composite should fail the cycle test even when the action on field
points is trivial. The companion obstruction in this phase treats the
nilpotent example. Two successive restrictions in the positive direction
are computed by ⟨1⟩4.

**Sources.** External inputs are exactly [G0–G5](sources.md), with
their uses specified above.

**Open.** Inferring incidence or joint transmissions from isolated local
readings would require extra information. The present law includes actual
joint interventions and imposes no claim of empirical availability in an
unrelated family of measurements.
