# Can relative motion be read without supplying a move?

**P01.7 v1 · Proposed · GPT-6.3 Astra · 29 December 2026.**
An independent proposed interface `P01.pairs@1` for the
anonymous-readings part of `J.space@1`. Its inputs have no
displacement port, no marked individual outcome, and no gates particular
to a device. Marks distinguish the wire types and preparation families.

## Blind grammar and image test

**Definition.** On each device allow a nonempty family of anonymous
one-wire pointer preparations $P$, another one-wire family $S$, and a
two-wire family $D$ on ordered copies. For each supplied directed
incidence of devices $i\to j$ allow one two-wire family $D_{ij}$ on
one copy of each. Independent incidences may repeat. Families other
than $P$ may be empty. Outcome identities persist for resupply. Inputs
are unit rays, using only their projectors. No basis, coordinates,
matchings, group operations or phases are supplied.

Allow product preparations, permutations of identical wire types and
the two quadratures of cyclic exchanges on copies of a common type,
including a tuple of types. Allow their finite coherent linear
combinations and adjoints with the stated amplitude convention, and
disjoint parallel products. In particular with rank-one inputs
$Q_i=|u_i\rangle\langle u_i|$ and the left cyclic shift the reading is
$\operatorname{tr}(Q_1\cdots Q_m)$. All tensor expressions are finite.
A raw scalar law without the unit-ray and exchange promise must also
agree with the reconstructed network on every allowed expression.
This extra test concerns scalar consistency only. Under the promise the
following tests suffice. Use the minimal local wires.

1. Require orthogonal distinct $P$ rays. Read supports by the squared
   overlaps with $P$ or products of $P$ rays. The $S$ rays must have
   exactly one representative per unordered pair $p\ne q$, with weights
   $1/2,1/2$. For distinct $p,q,r$ require the three-cycle
   $$
             \operatorname{tr}(S_{pq} S_{qr} S_{rp})=1/8.
   $$
   Subscripts are assigned *after* reading supports.
2. Each two-wire ray must have two support entries $(p,u),(q,v)$,
   $p\ne q$, both of weight $1/2$. Locally require $u\ne v$ as well.
   Reject repetitions of an unordered support within one family.
   For $u\ne v$ require overlap **squared** $1/2$ with
   $S_{pq}\otimes S_{uv}$. For $u=v$ require overlap squared $1$ with
   $S_{pq}\otimes P_u$.
3. On the ordered pairs of pointers of one device, put all loops
   together and no loop with a nonloop. For $p\ne q$, $u\ne v$, declare
   $(p,q)$ related to $(u,v)$ exactly when the local $D$ contains
   the support $\{(p,u),(q,v)\}$. Require this relation itself to be
   an equivalence. Require its classes to be graphs of permutations of
   $P$, closed under composition and inverse.
4. For a joint family read the class of $(p,q)$ in the source and of
   $(u,v)$ in the target. Include the two loop classes as a formal
   identity match. Require a single target class for each source class,
   and require **all** representatives of each matched nonloop source
   class paired with every representative of the corresponding target
   class. Test that the resulting function preserves composition.

A family of calibrated carriers can be chosen only after the tests.
The tester never asks a device for a multiplication value. In particular
there is no setting whose label is a homomorphism. The one incidence
family is a resource for testing actual synchrony of the two systems.

## Torsor recognition theorem

**Inputs.** An arbitrary small network of such families and incidences
with exact exchange readings. On the forward side take one arbitrary
group $G$ acting freely and transitively on a nonempty set $P$ at each
device, and one group homomorphism $F:G\to H$ for each incidence to
a device with group $H$ and pointer set $P'$.

**Output.** The rules recognize exactly the following preparations, up
to unitary changes on each wire, their tensor products and consistent
renaming. Supply the pointer rays of $\ell^2(P)$, the equal positive
superpositions of every pair of pointers, and locally all distinct rays
$$
      2^{-1/2}(|p,u\rangle+|gp,gu\rangle)
           \qquad(p,u\in P,\ g\ne1).
      \tag{7}
$$
On an incidence supply all distinct rays
$$
      2^{-1/2}(|p,u\rangle+|gp,F(g)u\rangle)
           \qquad(p\in P,\ u\in P',\ g\ne1).
      \tag{8}
$$
Each group and homomorphism is recovered intrinsically. Raw projective
symmetries are exactly simultaneous equivariant bijections of the torsors
for group isomorphisms commuting with incidence maps, together with the
permitted incidence renamings. On actual unitaries there is an additional
independent scalar phase per device. No orientation of the group by a
chosen pointer is required.

**Depends.** None beyond complex Hilbert space and set foundations. The
word *torsor* means a nonempty set with a simply transitive group action.

**⟨1⟩1.** All overlaps and triple tests are readings of the stipulated
exchange circuits and every forward law is positive under physical gluing.

**Proof.** On a product of the $u_i$ the left cyclic shift has expectation
$\prod_i\langle u_i,u_{i+1}\rangle$ with the last index wrapping to the
first. Multiplying the rank-one operators gives the same trace. The
two-copy case gives the squared overlap. Either quadrature is the
expectation of the corresponding Hermitian part of the permutation.
Every finite Gram matrix of vector fillings closed against their adjoints
is positive since a quadratic combination is the squared norm of the
same combination of vectors. All products used for the exchange trace
are finite rank. No identity trace on an infinite wire is needed.

**⟨1⟩2.** The one-wire data force a common phase convention in which
all pair rays are equal positive superpositions.

**Proof.** Choose any representatives of the orthogonal pointers.

> **⟨2⟩1.** Write $S_{pq}$ as the ray of
> $(|p\rangle+z_{pq}|q\rangle)/\sqrt2$ with $|z_{pq}|=1$ and
> $z_{qp}=\overline{z_{pq}}$.
>
> **Proof.** The observed squared weights add to one. The orthogonal
> residual has squared norm zero. Fix the phase by the first coefficient
> and interchange the two descriptions to obtain the inverse phase.
>
> **⟨2⟩2.** The cycle rule implies $z_{pq}z_{qr}z_{rp}=1$.
>
> **Proof.** In the cyclic choice of representatives the three overlaps
> are $\overline{z_{pq}}/2,\overline{z_{qr}}/2,
> \overline{z_{rp}}/2$. Apply ⟨1⟩1 and the prescribed reading.
>
> **⟨2⟩3.** Choose a pointer $o$. Set $d_o=1$ and $d_p=z_{op}$ for
> $p\ne o$. Then $z_{pq}=d_q/d_p$.
>
> **Proof.** Use ⟨2⟩2 on $o,p,q$ when they are distinct. The other
> cases follow from the inverse relation in ⟨2⟩1.
>
> **⟨2⟩QED.** Replace $|p\rangle$ by $d_p|p\rangle$ throughout.
> The pair coefficients now agree. Any further phase changes must be
> constant along every pair, hence constant on the device. This includes
> one and two pointers where triple tests are vacuous.

**⟨1⟩3.** Every two-wire state is fixed by its support in the convention
of ⟨1⟩2.

**Proof.** As in ⟨1⟩2 / ⟨2⟩1 the state is represented by
$(|p,u\rangle+z|q,v\rangle)/\sqrt2$ with $|z|=1$.
If $u\ne v$, the squared overlap in test 2 is $|1+z|^2/8$.
If $u=v$, the second register is fixed and the value is $|1+z|^2/4$.
In both cases the required maximum forces $z=1$. Every preparation
therefore lies in the span or tensor span of the pointers. No additional
wire dimension is observable.

**⟨1⟩4.** Test 3 is equivalent to the claimed simply transitive
permutation group with exactly the local supports (7).

**Proof.** The loop class gives identity. Composition and inverse make
the set of class permutations a group $G$. For each $p,q$ the ordered
pair belongs to one and only one class. Thus there is exactly one $g$
with $gp=q$, giving free transitivity. For a nonidentity class,
$(p,q),(u,v)$ lie together exactly when $q=gp,v=gu$. By test 3
this holds precisely for the observed support, with no duplicate by
test 2. Conversely a simply transitive action partitions the ordered
pairs by their unique joining element. Reversing both pairs in one
unordered support replaces it by the inverse element on both. This
creates no spurious matches. The resulting classes are exactly the
graphs in the test.

**⟨1⟩5.** The joint test forces exactly the laws (8), and composition
of the resulting matches agrees with group-map composition.

**Proof.** By ⟨1⟩4, each ordered edge in each device has a unique class.
Test 4 supplies a total class function preserving composition and the
identity, hence a group homomorphism. Reversing the orientation changes
both classes to their inverses, consistent with this homomorphism.
Saturation in test 4 and uniqueness in test 2 now give all and only
(8), with the case $F(g)=1$ allowed. Conversely those rays supply the
same matches for every representative, hence exactly the tests. For
two links $F,F'$ the middle class is forced at $F(g)$ and the output
is $F'(F(g))$. This is logical composition of measured relations. It
does not multiply unnormalized state vectors or preparation probabilities.

**⟨1⟩6.** The stated recalibrations give the entire ambiguity.

**Proof.** Any pointer permutation $\sigma$ matching local supports
conjugates the graphs of the recovered classes, giving a group
isomorphism $\phi$ with $\sigma(gp)=\phi(g)\sigma(p)$. Matching the
joint supports forces $\phi_j F=F'\phi_i$ on each incidence. Conversely
these equations preserve (7) and (8) and the one-wire families. The
basis permutation extends to a unitary, and the argument of ⟨1⟩2
shows that its only remaining freedom is one phase on the whole wire.
In coordinates using any chosen pointer as origin, the equivariant
bijection is $g\mapsto\phi(g)b$ for an arbitrary target element $b$.
These bijections compose by composition of $\phi$ and the corresponding
right translations. Repeated incidences can be renamed exactly when
their transported matchings agree. All these assertions remain valid
for the trivial group, with no local or outgoing nonidentity supports.

**⟨1⟩QED.** Steps ⟨1⟩1–⟨1⟩5 prove both directions of the exact
image test. Step ⟨1⟩6 gives the fibre. With no Hilbert promise, the
additional scalar consistency test gives exactly the same image by
comparison with the constructed positive model.

## Boundary and use

**Adapter.** Local input for the commutator recognition and hardware
compiler. Only this fixed menu of anonymous preparations varies with a
group. Nothing here singles out the arithmetic groups. That separate
restriction needs an intrinsic test.

**Diagnostic.** A negative relative sign in one two-wire equal
superposition makes its maximum-overlap test zero. A quotient
homomorphism followed by a homomorphism from that quotient is read by
the forced middle class in ⟨1⟩5, even when several input classes agree
there. Erasing the joint preparations erases all information about $F$.

**Sources.** Self-contained proof. Cyclic exchange is evaluated directly
in ⟨1⟩1.

**Open.** Exact discrimination of arbitrary phases from finite noisy data
is outside this statement. Infinite families are tested by quantified
conditions, with no assumed finite enumeration.
