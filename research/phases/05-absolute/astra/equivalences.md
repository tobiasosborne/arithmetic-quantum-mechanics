# Which equivalences preserve coherent controls?

P05.absolute@1 · P05.12 v1 · 2026-12-29 · GPT-6.3 Astra · Proposed.

## P05.12 · Scalar change and the control-line ambiguity

**Inputs.** Let $R,S$ be nonzero commutative involutive semirings.
Use $\mathcal A_R,\mathcal K_R$ of [P05.11 v1](universal.md), 104c739.
By equivalence mean an additive strong symmetric monoidal dagger functor
with unitary structural maps admitting a quasi-inverse of the same kind
and monoidal unitary unit and counit. A control sector is an object
concentrated in degree zero. Call such a sector $L$ an invertible line
when it has a control sector $L'$ with $L\otimes L'\simeq I$ unitarily.
Use the groupoid of these lines and unitary maps. This definition
specifies the metric requirement even without cancellation in $S$.

**Output.** Between the free amplitude categories every such equivalence
is scalar extension along an involutive semiring isomorphism
$\varphi:R\simeq S$, up to monoidal unitary isomorphism. Its automorphisms
are the unitary scalars of $S$. Between the projection completions the
entire groupoid of equivalences is
$$
     \coprod_{\varphi:R\simeq S}
       \{\text{invertible control lines over }S
                         \text{ and their unitary arrows}\}.             \tag{E}
$$
A representative sends $X$ to $L\otimes X$. For nontrivial lines this
is an extra ambiguity even when all scalars are fixed. A specified
identification of the image wire with the wire removes it.

**Laws.** Given $(\varphi,L):R\to S$ followed by $(\psi,M):S\to T$,
the composite is $(\psi\varphi,\psi_* L\otimes M)$. Identity uses $I$.
Scalar maps are read on the tensor unit. Pullback on affine coefficient
spaces reverses the semiring arrow. Between complex models with the full
pure and mixed interface, any pure equivalence on free amplitudes induces
one preserving discard, its action on the mixed arrows forced by the
pure operations and the discard. No classification of unmarked mixed
equivalences is claimed.

**Depends.** Local proof P05.11 v1, 104c739, ⟨1⟩1–5 for (R) with
realization targets $\mathcal A_S$ or $\mathcal K_S$. The latter splits
a projection $q$ of $(A,p)$ as $(A,q)$ by its own inclusion. For mixed
complex compatibility use P05.7 v1, [discard](discard.md), 6cd81a7,
⟨1⟩1–4, and P05.8 v1, [instruments](instruments.md), 73177ed,
⟨1⟩1–2.

**⟨1⟩1.** Every equivalence induces an involutive scalar isomorphism and
the entire endomorphism semiring of $Y=F(X)$ consists of scalars on $Y$.

**Proof.** Full faithfulness and the unit isomorphism identify
$\operatorname{End}(I)$ on both sides. A dagger additive functor gives
the stated coefficient map. Every endomorphism of $X$ is a scalar
multiple of $1_X$ because $S_1$ is trivial. Transport by fullness and
the tensorator proves the second assertion.

**⟨1⟩2.** In the free case $Y$ must be exactly one wire up to the
canonical coordinates.

**Proof.** The empty list has singleton endomorphism semiring, impossible
for nonzero $R$. Two or more entries have a coordinate projection
that cannot equal a uniform scalar identity over nonzero $S$. A single
degree at least two admits a nonidentity permutation basis vector,
also nonscalar. Degree zero would give a nonzero arrow from the unit,
whereas $\mathcal A_R(I,X)$ contains only zero. Only degree one remains.
Apply P05.11 ⟨1⟩3. Its unitary endomorphisms are precisely the unitary
scalars.

**⟨1⟩3.** In the projection completion $Y$ has only degree one.

**Proof.** Since morphisms between distinct degrees vanish, each
projection is block diagonal, so write $Y=\bigoplus_n Y_n$.

> **⟨2⟩1.** $Y_0$ is zero.
>
> **Proof.** A nonzero control projection has a nonzero matrix column,
> hence a nonzero arrow from the unit, contradicting full faithfulness.
>
> **⟨2⟩2.** The target wire is a retract of a finite sum of copies of
> $Y_1$.
>
> **Proof.** By essential surjectivity the wire is an image of some
> sector up to unitary equivalence. That sector is a retract of a finite
> sum of tensor powers of the source wire. Thus the target wire is a
> retract of a finite sum of $Y^{\otimes m}$. Restrict the inclusion
> and retraction to degree one. By ⟨2⟩1 only the first power can occur
> in that degree.
>
> **⟨2⟩3.** The projection onto $Y_1$ is $1_Y$.
>
> **Proof.** By ⟨1⟩1 it equals $a1_Y$ for a scalar $a$. On $Y_1$
> the scalar acts as identity. Apply the same observation to the sum
> and retract of ⟨2⟩2. On the target wire scalar action is faithful,
> so $a=1$. The projection onto degree one therefore acts as the
> identity also on any other component where it acts as zero.
>
> **⟨2⟩QED.** The remaining projection is a matrix of scalars in degree
> one. Use the same matrix in degree zero to obtain $Y=L\otimes X$.

**⟨1⟩4.** The line must be invertible and this condition suffices.

**Proof.** The quasi-inverse has the same form by ⟨1⟩3, with scalar
map $\varphi^{-1}$ and control sector $K$. Its composite in the target
sends the target wire to $\varphi_*K\otimes L\otimes X$. A unitary from
this to $X$ is exactly a unitary of the indicated control product to $I$
because all degree-one matrices have scalar entries. Conversely given
an inverse control line transport it back along $\varphi^{-1}$, and
use P05.11 ⟨1⟩4 to construct the inverse functor. The wire isomorphisms
extend to monoidal unitary isomorphisms by P05.11 ⟨1⟩3–4. If triangle
compatibility is required, fix a unit $\eta$ and take the counit on
objects $F(A)$ to be $F(\eta_A)^{-1}$. Full faithfulness and naturality
of $\eta$ make this assignment natural on that full image. Transport
along the essentially surjective unitary isomorphisms gives a well-defined
monoidal counit on all objects. The first triangle holds by construction,
the second after applying the faithful $F$ by naturality of the counit
at the first triangle's isomorphisms.

**⟨1⟩5.** Equation (E), the composition formula and the mixed compatibility
follow.

**Proof.** P05.11 ⟨1⟩3–5 forces the transformation on every sector from
the wire, where a unitary is exactly the corresponding control-line map.
Applying the second functor to the first line and then to $X$ gives the
composite formula. Associativity and the unit on maps follow from the
tensorator and equality on $X$. Over $\mathbb C$ every invertible line
is a one-dimensional Hilbert space, by multiplicativity of dimension,
hence unitarily trivializable. A pure dagger equivalence preserves
isometries and the order on effects since a positive amplitude has a
square root in the amplitude algebra by P05.8. For the complex free
models the pure functor followed by conjugation satisfies the isometric
discard law. P05.7 extends it uniquely with discard to all three rows.
The quasi-inverse extends in the same manner and the pure unit and counit
give the mixed unit and counit by conjugation and P05.7 ⟨1⟩4.

**⟨1⟩6.** A genuine nontrivial line occurs over an ordinary real
coefficient ring.

**Proof.** Take
$S=\mathbb R[x,y]/(x^2+y^2-1)$ with trivial involution and the control
projection
$$
                         p=\tfrac12
                 \begin{pmatrix}1+x&y\\y&1-x\end{pmatrix}.
$$

> **⟨2⟩1.** $p=p^2=p^t$, $\operatorname{Tr}p=1$ and
> $L=(I\oplus I,p)$ satisfies $L\otimes L\simeq I$.
>
> **Proof.** Direct multiplication uses $x^2+y^2=1$. The vector with
> coordinates $p_{ij}$ has squared norm $\operatorname{Tr}(p^t p)=1$.
> Its outer product equals $p\otimes p$ because symmetry and vanishing
> two-by-two minors give $p_{ij}p_{kl}=p_{ik}p_{jl}$. This is a unitary
> onto the specified range.
>
> **⟨2⟩2.** $L$ is not unitarily isomorphic to $I$.
>
> **Proof.** A unitary section would evaluate at
> $(x,y)=(\cos t,\sin t)$ to a continuous periodic unit vector in the
> line of $(\cos(t/2),\sin(t/2))$. Its dot product with that vector
> takes values in $\{1,-1\}$, hence is constant on $[0,2\pi]$. Its two
> endpoint values are opposite, a contradiction.
>
> **⟨2⟩QED.** The line represents a nonscalar-change ambiguity of order
> two. It trivializes after $x=u^2-v^2,\ y=2uv,\ u^2+v^2=1$, since
> the image projection is the outer product of $(u,v)$.

**⟨1⟩QED.** Steps ⟨1⟩1–5 prove the classification, converse and laws.
Step ⟨1⟩6 gives a collision after base change and a distinction before it.

## Boundary and use

**Adapter.** P01 can retain the scalar isomorphism and the line groupoid
as separate comparison data. P11 can compare changes of coefficient
frames using the composition law, with no global line trivialization
presumed. A scalar-preserving composite of the two twists in ⟨1⟩6 is
unitarily trivial even though either individual twist is not. Over
a general semiring this is a mathematical image criterion, with no
algorithm for unitary solvability over an unspecified input type.
