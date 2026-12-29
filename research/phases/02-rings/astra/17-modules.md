# Can the same physical vocabulary recover modules and their arrows?

**Proposed · P02.rings@1 · v1.** A module can be supplied as an
anonymous split infinitesimal extension. This requires another device
of the very same kind and two tested transmissions. No gate indexed
by a scalar action or a module homomorphism is assumed. The construction
also enumerates module presentations from the ring when no separate
module is given.

## Results and proofs

### P02.28 · Split square-zero devices and semilinear maps

**Inputs.** Accepted finite devices and maps
$R\xrightarrow{s}E\xrightarrow{p}R$ satisfying $ps=1_R$ and
$(\ker p)^2=0$. Both are measured equalities in the P02.11 arithmetic
quotient, with composition in synchronized frames. A morphism to a
second such object consists of decoded maps
$f:R\to S$, $F:E\to E'$ with
$p'F=fp$, $Fs=s'f$. Test these equations. Use unital modules over
the finite commutative rings.

**Output.** The accepted arithmetic diagrams are equivalent to all
pairs $(R,M)$ with $M$ a finite $R$-module, with arrows
$(f,h)$ where $h:M\to M'$ is additive and
$h(rm)=f(r)h(m)$. The functors are
\[
  M=\ker p,\quad rm=s(r)m,\qquad
  E=R\oplus M,\quad
          (r,m)(u,n)=(ru,rn+um).                                  \tag{26}
\]
The meaning of the kernel action is independent of the lift of $r$.
Automorphisms in this quotient are exactly invertible pairs.
A fixed module over a fixed ring has automorphism group
$\operatorname{Aut}_R M$. The whole physical calibration fibre is the
simultaneous P02.11 test on the two arrows and any commuting squares.
The triple imposes a splitting. Forgetting the section admits an
extra derivation in the split case and larger object classes when
no section exists.

**Depends.** Local P02.9 at 5b308ec021c3ab1d1b7da2fa5f798ea328e7dca2
and P02.11 at 0cfa29ae2bc6b47b0d5292ef0cb8222f98599954 supply
ring arrows, composition and calibration. Local P02.20 ⟨1⟩5 at
c08d73ea2e942625f2ebfb550dfa932355661df2 gives finite ideal tests.
All extra data are accepted devices and their incidence, with no
external module structure.

**⟨1⟩1.** The kernel is a unital module independent of lifts.

**Proof.** It is an additive ideal. Two lifts differ by an element
of that ideal, which kills it by the square-zero test. Thus
multiplying by any lift is well defined. Sums and products of lifts
are lifts of the sums and products, and the unit lifts the unit.
The ring laws then give the module axioms.

**⟨1⟩2.** Formula (26) constructs the inverse on objects.

**Proof.** For a given module the product in (26) is distributive,
commutative and unital with unit $(1,0)$. For three factors the second
coordinate in either association is the sum of each module coordinate
multiplied by the product of the other two scalar coordinates.
The projection and zero-section satisfy the tests. In a passing
diagram $(r,m)\mapsto s(r)+m$ is an additive bijection with inverse
$e\mapsto(p(e),e-s(p(e)))$. Multiplying two images gives exactly
(26) since $mn=0$. This carries both arrows to the specified ones.

**⟨1⟩3.** The map correspondence and the two inverse laws are exact.

**Proof.** A commuting square sends the kernel to the kernel and
its restriction $h$ is additive. Applying $F$ to $s(r)m$ gives
$s'(f(r))h(m)$, proving semilinearity. Commutation with the section
forces $F(r,m)=(f(r),h(m))$ in (26). Conversely any such formula
respects products by semilinearity, sends the unit to the unit and
respects both arrows. Composition is componentwise, with identities
the identity maps. This also proves naturality of the inverse
bijection of ⟨1⟩2, giving the asserted automorphisms.

**⟨1⟩4.** For split objects with the sections no longer required to
commute, the extra freedom is exactly a derivation.

**Proof.** In chosen split coordinates write
$F(r,0)=(f(r),d(r))$. The additive and multiplicative requirements
on these elements give $d(r+u)=d(r)+d(u)$ and
$d(ru)=f(r)d(u)+f(u)d(r)$. These imply $d(1)=0$.
The restriction to the kernel remains semilinear by ⟨1⟩1.
Conversely these equations make $(r,m)\mapsto(f(r),h(m)+d(r))$
a ring map over $f$ by expansion of (26). For a second pair with
correction $d'$ the composite correction is $h'd+d'f$.

**⟨1⟩QED.** Steps ⟨1⟩1–3 prove the module equivalence and ⟨1⟩4
identifies the section loss. The raw diagram has no further hidden
choice beyond the frame and scalar conditions of its given physical
edges by P02.11.

### P02.29 · Operations, coefficient change and arbitrary modules

**Inputs.** Any decoded finite commutative ring $R$, finite decoded
modules as above, and a decoded map $f:R\to S$. If infinite modules
are considered, specify a small directed system of finite modules
with injective linear transitions, or a family of finite submodules
with tested inclusions. Additional systems are supplied data. Every
infinite assertion is at the level of algebraic colimits.

**Output.** From this finite vocabulary one can enumerate all finite
modules and their arrows, compute submodules, intersections, kernels,
images, cokernels, finite sums, internal Hom, tensor product, restriction
and extension of scalars. The semilinear arrows agree with the
adjunction
\[
 \operatorname{Hom}_S(S\otimes_R M,N)
       \simeq \operatorname{Hom}_R(M,f_*N).                         \tag{27}
\]
Repeated base change and finite tensor products commute with the
explicit identifications below. A module map on the additive labels
has the doubled realization and adjoint of P02.22. Every unital
module of arbitrary size in the chosen universe is recovered from
a directed system as above, with maps the compatible eventual maps
on finite stages. No single finite device is claimed for an
infinite module.

**Depends.** P02.28 above, P02.22 at
3a3ef6ce6d59982254bd311b3f78936f9254576e for additive transmissions.
The P02.9–11 control hypotheses remain for module diagrams.

**⟨1⟩1.** The finite enumeration and additive constructions are
effective.

**Proof.** For each finite $n$, form $R^n$. Enumerate additive
subgroups closed under all scalars and take quotients.
Every finite module occurs, since a finite generating list gives
a surjection from such a free module and each fibre is a kernel
coset. Submodules and intersections use the same closure tests.
Linear maps are the additive maps commuting with each scalar.
Kernel, image and quotient by the image then give the kernel, image
and cokernel by direct factorization through cosets. Finite products
with coordinate inclusions and projections give finite direct sums,
since a tuple is uniquely the sum of its included components.
The pointwise module of linear maps gives internal Hom by
commutativity. All these finite modules have split devices by P02.28.

**⟨1⟩2.** The tensor constructions have their claimed universal
properties.

**Proof.** Form the finite free $R$-module on $M\times N$ and divide
by the submodule generated by additivity in both entries and the
relations $(rm,n)=r(m,n)=(m,rn)$. A bilinear map extends uniquely
to this quotient because its linear extension kills precisely the
required relations, meaning it kills their span with possibly a
larger kernel. Conversely every map on the quotient induces a
bilinear map. Evaluation at the first argument identifies these
also with maps from $M$ to the internal Hom into the given target.
Associating, swapping or inserting $R$ in tensor products sends
each pure tensor to the corresponding reordered tensor or scalar
multiple. These maps respect the relations, and inverse composites
and all rebracketing diagrams agree on the generating pure tensors.

**⟨1⟩3.** Formula (27) and the base-change comparisons hold.

**Proof.** Give $S$ the $R$-action via $f$ and let $f_*N$ use the
same restriction. In (27) one direction evaluates at $1\otimes m$,
the other sends $s\otimes m$ to $s h(m)$. The balancing relations of
⟨1⟩2 and $R$-linearity of $h$ give well-defined inverses which
commute with composition in $M,N$. For $S\to T$ the comparison
$T\otimes_S(S\otimes_R M)\to T\otimes_R M$ multiplies the first
two factors in $T$, inverse by inserting one. The tensor comparison
\[
 (S\otimes_R M)\otimes_S(S\otimes_R N)
                     \simeq S\otimes_R(M\otimes_R N)
\]
multiplies the $S$ entries, inverse by putting the second coefficient
one. The relations in ⟨1⟩2 show both orders of a change and
a tensor comparison multiply the same coefficients. In a pushout
$S'=R'\otimes_R S$, the restriction of $S'\otimes_S N$ to $R'$
identifies with $R'\otimes_R f_*N$ by
$(r'\otimes s)\otimes n\mapsto r'\otimes sn$, inverse by taking
$s=1$. This gives the base-change square without assuming flatness.
It does not assert preservation of kernels by extension.

**⟨1⟩4.** The additive transmission of a semilinear arrow is
compatible with the module comparison.

**Proof.** For the additive graph of $h$ the doubled relation (23)
transports ordinary elements forward and additive characters backward.
A scalar pair $r,f(r)$ preserves the ordinary graph exactly by
$h(rm)=f(r)h(m)$, and then preserves the dual relation by pulling
back this identity. The two middle multiplicities in P02.22 are one
for graphs, so all compositions and identities agree. Reversing
the relation gives the adjoint, without claiming a module map in
reverse. Nonfaithful modules need not determine the base map from
this relation alone. P02.28 supplies the base edge separately.

**⟨1⟩5.** The directed description recovers all modules and all maps.

**Proof.** A finite subset of any module generates an image of some
finite $R^n$, so the finitely generated submodules are finite and
directed under sums. Conversely identify elements of a directed
system at a common later stage when their images agree. Directedness
makes this an equivalence relation, and common-stage addition and
scalar multiplication are independent of representatives by linearity.
Injective transitions embed each stage in the resulting union.
For two such systems the map sets are
\[
   \operatorname{Hom}_R(\varinjlim_i M_i,\varinjlim_j N_j)
         \simeq\varprojlim_i\varinjlim_j\operatorname{Hom}_R(M_i,N_j).
\]
Indeed the image of each finite source stage lies in one target
stage. Two choices agree in a common stage by finiteness of the
source and the elementwise equality relation. Conversely the
stated compatibility makes the elementwise map independent of
representatives and linear on every finite list. These constructions
are inverse and preserve composition by passage to common stages.
The same reasoning applies to semilinear maps by first restricting
the target scalars.

**⟨1⟩QED.** Steps ⟨1⟩1–4 construct and compare the finite operations.
Step ⟨1⟩5 gives the precise extra input needed to go beyond a single
finite wire.

## Sources

No classification of finite modules is assumed. The
[proposal p. 5](../../../../proposal/programme/05.tex) at
5af2b6838e3e881f43197efa3c01919f4f002a71 motivates recovering
modules together with their rings.

## Open scope

A module over an infinite base need not be a union of finite
submodules. This section uses the finiteness of the coefficients.
A separate analysis of nonsplit extensions retains more than the
kernel module.

## Diagnostics

A zero module makes every scalar invisible on its additive graph.
For a base ring map killing an ideal, the induced tensor quotient
may kill an inclusion. Multiplication by $2$ identifies
$\mathbb Z/2$ with the ideal $(2)$ in $\mathbb Z/4$, whose inclusion
becomes the zero map on extension to $\mathbb Z/2$. This cautions
against inserting a flatness assertion in ⟨1⟩3.
