# When do all levels come from a single quantum representation?

**P13.12 v1 · Proposed · GPT-6.3 Astra · 29 December 2026.**
Implements an image and uniqueness criterion for the tower of
P13.transfer@1. No RH or arithmetic input. Uses
[P13.1–2 v1 at e016f51](divisor.md) as indicated.
[P13.10–11 at 0b985fa](growth.md) supply one application below.
Everything concerns the **trace** type of closed reading. An unmarked
amplitude has a different inverse.

## Contract

**Inputs.** Let $G$ be a profinite group with a countable basis of open
normal subgroups at the identity. For every open $H\le G$ use the
category $\mathcal R(H)$ of finite-dimensional unitary complex
representations factoring through a finite quotient of $H$, with all
linear intertwiners and Hilbert adjoints. Objects are tested up to
unitary isomorphism. Use induction with the **sum** Hilbert norm on
cosets. Supply a linear functional $\Theta_{H,V}$ on
$\mathcal D=C_c^\infty(\mathbb R)$ for each object. This can in
particular be a corrected local expression on closed tests.

**Output sought.** One strongly continuous unitary action $R$ of $G$
on a Hilbert space $\mathcal W$, commuting with a strongly continuous
unitary time action $U$ there. For each open $H$ and $V$ put
$$
\mathcal K_H(V)=\operatorname{Hom}_H(V,\mathcal W),\quad
 \langle A,B\rangle=\operatorname{tr}_V(A^*B),\quad
 U_H(t)A=U(t)A,\quad
 D_{H,V}(h)=\int h(t)U_H(t)\,dt. \tag{1}
$$
Integrate on vectors using Lebesgue measure. Require trace class for
every $D_{H,V}(h)$ and
$\Theta_{H,V}(h)=\operatorname{Tr}D_{H,V}(h)$.
The probe action is contravariant by precomposition. No global
trace-class condition on $\mathcal W$ is required.

**Image theorem.** A solution exists exactly under these conditions.

1. $\Theta$ is isomorphism invariant and additive on orthogonal direct
   sums, and
   $\Theta_{H,V}=\Theta_{G,\operatorname{Ind}_H^G V}$.
2. For every irreducible $\pi\in\mathcal R(G)$ the top reading is
   $$
   \Theta_{G,\pi}(h)=\sum_{\gamma\in S_\pi}
      m_{\pi,\gamma} F_h(i\gamma),\qquad
   m_{\pi,\gamma}\in\mathbb Z_{>0},\quad
   \sum_{\gamma\in S_\pi}m_{\pi,\gamma}(1+|\gamma|)^{-N_\pi}<\infty .
   \tag{2}
   $$
   Here $S_\pi\subset\mathbb R$ is locally finite, possibly empty.
   The exponent may vary with $\pi$. Set missing weights to zero.

There is one unitary equivalence class of solutions. After a choice of
irreducible models the full automorphism group preserving $G$ and time
is $\prod_{\pi,\gamma} U(m_{\pi,\gamma})$. If the data are given by
signed strip expansions, the test for (2) is exact on full smooth tests.
One needs nonnegative **integral** net weights on the imaginary axis
and no other support. In general (2) is an infinite image criterion,
not a finite decision procedure.

## Proof of P13.12

**⟨1⟩1.** A solution forces pure point time spectrum of locally finite,
finite multiplicity on each space in (1).

**Proof.** Fix one such space $B$ and denote its time group by $U_B$.
It is strongly continuous since $V$ is finite-dimensional. For the
following argument write $D(h)=D_{H,V}(h)$.

> **⟨2⟩1.** Every nonzero reducing subspace for the time group contains
> a nonzero common eigenvector.
>
> **Proof.** Choose smooth nonnegative bumps of integral one with
> supports tending to zero. Strong continuity gives $D(h_n)x\to x$
> for every vector. Thus on a nonzero reducing subspace some $D(h_n)$
> is nonzero and compact by the trace-class requirement. Its square
> $D(h_n)^*D(h_n)$ is positive compact and commutes with the time
> group. It has a nonzero finite-dimensional top eigenspace. Indeed
> for a positive operator of norm $b>0$, take unit vectors with
> quadratic forms tending to $b$. Their images under the operator
> minus $b$ times the vector tend to zero in norm, by expanding the
> square and bounding the image norms by $b$. Compactness extracts a
> convergent subsequence of images, hence of vectors. An infinite
> orthonormal family with eigenvalue $b$ would contradict compactness.
> The top eigenspace is time invariant. A commuting family of unitaries
> there splits into common eigenlines by diagonalizing any nonscalar
> member and repeating on the smaller invariant spaces.
>
> **⟨2⟩2.** All eigencharacters are $t\mapsto e^{i\gamma t}$ with
> $\gamma\in\mathbb R$, and the eigenvectors span densely.
>
> **Proof.** Near zero a continuous unit-circle character has a continuous
> argument vanishing at zero and of absolute value below $\pi/3$.
> The group law makes this argument locally additive, since no nonzero
> multiple of $2\pi$ can occur. Subdivision, rational multiples and
> continuity give linearity there, then subdivision extends the
> character to the whole line. Distinct eigencharacters are orthogonal
> by unitarity. A nonzero orthogonal complement to their closed span
> would contradict step 1.
>
> **⟨2⟩3.** A compact interval of frequencies supports only finitely
> many eigenvectors in an orthonormal eigenbasis.
>
> **Proof.** Choose one nonnegative bump of integral one sufficiently
> near zero for the real part of its transform to exceed $1/2$
> throughout the interval. On an eigenvector $D(h)$ acts by
> $F_h(i\gamma)$. Infinitely many such orthogonal vectors contradict
> compactness of this single $D(h)$.
>
> **⟨2⟩QED.** The conclusion follows from steps 2 and 3. No discreteness
> of a time spectrum was assumed on this side of the theorem.

**⟨1⟩2.** Its multiplicities are the unique coefficients in (2) and
satisfy its growth condition.

**Proof.** Trace class gives absolute summability of the diagonal
entries for each $h$, including $h=f^**f$, where they equal
$|F_f(i\gamma)|^2$. Apply P13.2 ⟨1⟩2–3 with no masks.
For uniqueness fix a frequency $\lambda$ and a bump modulated
to have $F_h(i\lambda)=1$. Then
$$
m_\lambda=\lim_{T\to\infty}\frac1T\int_0^T
   e^{-i\lambda u}\Theta(\tau_u h)\,du.
\tag{3}
$$
Each other frequency averages to zero and the absolutely summable
majorant is independent of $T$. Thus even coincident weights are
uniquely recovered as totals. A signed bounded-strip expansion with
polynomial growth yielding the same distribution must have identical
coefficients. Subtract the expansions, fix $h$, apply translations
and the Laplace argument of P13.1 ⟨1⟩2 to the absolutely summable
coefficients $c_z$ equal to the differences times $F_h(z)$.
For each particular $z$ choose $h$ with that evaluation nonzero.

**⟨1⟩3.** The required induction is implemented by a natural unitary
for every $H\subseteq L\subseteq G$ open.

**Proof.** Write $n=[L:H]$. In the sum-of-cosets model
$gh\otimes v=g\otimes h v$. The map
$$
\mathcal F_H^L:\mathcal K_H(V)\longrightarrow
\mathcal K_L(\operatorname{Ind}_H^L V),
\qquad (\mathcal F_H^L A)(g\otimes v)
    =n^{-1/2}R(g)A(v) \tag{4}
$$
respects this relation by $H$-equivariance and is $L$-equivariant.
Restrict to the identity coset and multiply by $\sqrt n$ for its
inverse. Every coset contributes $\|A\|_{\rm HS}^2/n$ to the
squared norm. It commutes with time and with precomposition by
intertwiners, the latter induced coset by coset. In a tower, products
of representatives label the composite cosets and the square roots
of the indices multiply. Thus the unitary for a composite agrees
with the composite under the natural induction associator. The
identity has index one. Sums in (1) split isometrically by restricting
to the summands, and isomorphic probes are identified by their given
unitaries. Taking traces proves condition 1.

**⟨1⟩4.** Under conditions 1 and 2, construct
$$
\mathcal W=\widehat{\bigoplus}_{\pi\in\widehat G_{\rm fin}}
 V_\pi\otimes M_\pi,\qquad
 M_\pi=\widehat{\bigoplus}_{\gamma\in S_\pi}
       \mathbb C^{m_{\pi,\gamma}},
\quad R(g)=\pi(g)\otimes1,\quad U(t)=1\otimes e^{it\gamma}1 .
\tag{5}
$$
Here the last formulas are componentwise. This is a solution.

**Proof.** There are countably many finite-quotient irreducibles,
since each quotient has finitely many and a countable normal basis
is cofinal. The commuting unitary actions are continuous on finite
sums and thus strongly continuous by approximation. On $\mathcal W$
the self-adjoint time generator multiplies by $\gamma$, with domain
$\sum_{\pi,\gamma}\gamma^2\|\xi_{\pi,\gamma}\|^2<\infty$ by the
coordinate argument of P13.1 ⟨1⟩6. For an irreducible top probe,
$$
 M_\pi\longrightarrow\mathcal K_G(\pi),\qquad
 u\longmapsto[v\mapsto v\otimes u/\sqrt{\dim V_\pi}]
\tag{6}
$$
is unitary by the Hilbert–Schmidt norm and the irreducible
intertwiner calculation in P13.10 ⟨1⟩2 (elementary calculation only).
The trace is (2) with absolute convergence by integration by parts.
Every other probe induces to a finite-dimensional representation
factoring through a finite quotient. Indeed take the intersection of
the finitely many conjugates of an open kernel under coset representatives
to obtain an open normal subgroup acting trivially. Split the induced
representation into irreducibles. Step 3 and condition 1 give (1)
and its trace-class assertion on the original probe.

**⟨1⟩5.** There are no additional summands or ambiguities.

**Proof.** For any solution, invariants under open normal subgroups
span densely. To see this, given $x$ and $\epsilon>0$, choose such
a subgroup $N$ moving $x$ by less than $\epsilon$. The closed convex
hull of its orbit lies within the closed $\epsilon$-ball about $x$
and has a unique point of least norm by the midpoint argument. That
point is fixed by $N$. The orbit span of each $N$-fixed vector is
finite-dimensional since $G/N$ is finite. Splitting that span and
using orthogonality of inequivalent types gives a dense isotypic
decomposition. On a type $\pi$ the inverse of (6) is encoded by
$$
 V_\pi\otimes \mathcal K_G(\pi)\longrightarrow\mathcal W,\qquad
 v\otimes A\longmapsto\sqrt{\dim V_\pi}\,A(v).
$$
Indeed $A^*B$ is scalar with value
$\langle A,B\rangle_{\rm HS}/\dim V_\pi$. This proves isometry,
and the preceding density proves surjectivity after summing and
completing. Steps 1–2 now recover (5). A joint unitary intertwiner
must preserve type and frequency. The same scalar-intertwiner argument
leaves exactly an arbitrary unitary on each multiplicity space.

**⟨1⟩QED.** Steps 1–3 prove necessity, step 4 proves sufficiency and
step 5 computes the fibre. Isomorphisms of profinite groups preserving
the probe data transport types by pullback. Applying (1) and (4)
commutes with this relabeling, since both formulas use only the actions
and coset indices. Choices of representative models are absorbed by the
unitaries in step 5.

## P13.13 v1 · The arithmetic tower

**Proposed · same author, date and port.** Uses P13.12 above and
P13.10–11 at 0b985fa with their specified external inputs.

**Inputs.** Fix $\overline{\mathbb Q}\subset\mathbb C$,
$G=\operatorname{Gal}(\overline{\mathbb Q}/\mathbb Q)$ with the
finite-quotient topology, $H_K$ the subgroup fixing the embedded
number field $K$. For every finite-image probe $V$ use the strip
functional
$$
\Theta_{H_K,V}(h)=\sum_\gamma
 n_{K,V}(1/2+i\gamma)F_h(i\gamma). \tag{7}
$$
An equivalent presentation by local readings may be substituted only
after identifying it with (7). No anonymous reconstruction is assumed.

**Output.** One representation (5) works simultaneously for every
number field and all the indicated Artin functions, including finite
order Hecke and all Dirichlet cases through P13.11. At a fixed field,
$\mathcal W^{H_K}$ has the true **zeta multiplicities** at all ordinates.
All the readings are traces of integrated dynamics. The positive
quadratic form is a Hilbert–Schmidt squared norm. There is no claim
of a Hamiltonian selected by intrinsic physical postulates.

**⟨1⟩1.** The group and probes meet the countability and quotient
hypotheses.

**Proof.** Enumerate algebraic numbers and take successive finite normal
closures. Their Galois groups give a cofinal sequence. Open subgroups
contain a kernel in this sequence. In a finite quotient the fixed-field
correspondence identifies each such subgroup with the subgroup fixing
an intermediate field. One elementary verification of this correspondence
is to take a primitive element for the finite Galois field, form the
polynomial of its orbit under the subgroup, and note that an automorphism
fixing the coefficients must send that element to a member of its orbit.
A primitive element exists by choosing a rational linear combination of
a basis avoiding the finitely many hyperplanes where two embeddings
agree. Thus no extra open levels are needed.

**⟨1⟩2.** Conditions 1–2 of P13.12 hold.

**Proof.** Descend any finite list of probes and maps to a common finite
Galois quotient by taking normal cores and intersection. A larger
choice inflates all data. P13.10 ⟨1⟩1–2 proves invariance and
induction, as well as additivity, nonnegativity and integrality by
analytic orders. Step 5 there gives the bound in (2) with exponent 2.
In particular the chosen overfield does not affect (7). Apply P13.11
for linear characters and remember that a norm twist also translates
the dynamics. Such twists are additional time characters, not in
general finite-image probes of the profinite group.

**⟨1⟩3.** For $h=f^**g$ one obtains
$$
\Theta_{H_K,V}(h)
 =\operatorname{Tr}(D_{H_K,V}(f)^*D_{H_K,V}(g)).
$$

**Proof.** Translation composition is addition, so integrating first
in either order gives convolution by Fubini with bound
$\|f\|_1\|g\|_1$. Taking adjoints reflects and conjugates the test.
Apply P13.12. For $V=1$, evaluation at $1\in\mathbb C$ identifies
$\mathcal K_{H_K}(1)$ isometrically with $\mathcal W^{H_K}$, and
P13.10 ⟨1⟩1 identifies the trace with the zeta functional.

**⟨1⟩QED.** Apply the construction and uniqueness of P13.12 to
steps 1–3. The global strong action is defined without assuming that
the union of frequencies across all levels is locally finite.

## Diagnostics and limits

A positive weight $1/2$ at a single frequency gives a valid amplitude
quotient by P13.1 and fails the trace criterion by (3). Giving one
level two copies and a supposedly induced level one copy at the same
frequency violates (4). A larger representation cannot repair either
defect while keeping every marked reading. Dimension and ordering of
the spectral blocks are determined, with unrestricted rotations of each
unmarked multiplicity space. A simultaneous realization of them by
local experiments is not supplied by the trace theorem.
