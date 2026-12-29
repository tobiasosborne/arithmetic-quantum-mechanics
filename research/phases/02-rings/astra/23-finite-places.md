# Can finite windows realize the nonarchimedean displacement experiment?

**Proposed · P02.rings@1 · v1 · adapter toward P09.** The input is a
countable product of recognized valuation towers. Real and complex
places, a joint lattice reading and the existence of a global field
are independent of this construction. The wire is first defined on a
dense family of actual finite-resolution states. All integrals below
are finite sums on a suitable window before completion.

## Results and proofs

### P02.39 · Finite windows, full duality, Fourier and norm factors

**Inputs.** A compact limit decomposed by P02.34, all factors
satisfying P02.35, with countably many indices $v$. Write
$O=\prod_v O_v$, $q_v=|k_v|$, $K_v=\operatorname{Frac}(O_v)$,
$A=\prod'_v(K_v,O_v)$ with $O$ open and its product topology.
Choose uniformizers $\pi_v$ only for coordinates. For a finitely
supported tuple of integers $r$ write
$B_r=\prod_v\pi_v^{r_v} O_v$. A window consists of
$D=B_{-m}$, $U=B_n$ with $m,n$ nonnegative finitely supported.
Its vectors are functions on $A$ supported in $D$ and constant on
$U$-cosets. Allow any fixed finite list of translations, continuous
modulations, idèle multiplications, their inverses, Fourier
transformations, finite linear combinations and inner products on
these states. A control on the completed system is specified by its
compatible finite restrictions, not a string encoding arbitrary
infinite precision in a finite gate.

**Output.** The windows and their operations are recovered on finite
additive groups
\[
           D/U\simeq\prod_v O_v/\mathfrak m_v^{m_v+n_v},
        \qquad \operatorname{vol}(B_r)=\prod_v q_v^{-r_v}.          \tag{36}
\]
Exponents zero contribute a trivial factor. Every window has a
counting-space register in the P02.38 calibration. The completion
carries the full Weyl operators of the [P09.1 signature](../../09-adelic/astra/controls.md)
at f08e495eb8456136c671d9ec192cbcecadc9f632 on the finite places.
Choose a continuous character $\psi$ with $O$ its own annihilator.
The labels of all continuous additive characters are then uniquely
$y\in A$ with character $x\mapsto\psi(xy)$, a topological
identification. The full ambiguity of this character choice is a
factor in $O^\times$. The operators are
\[
 T_x u(t)=u(t-x),\qquad M_y u(t)=\psi(ty)u(t),\qquad
 D_a u(t)=|a|^{-1/2}u(a^{-1}t),\quad
 |a|=\prod_v q_v^{-v_v(a_v)}
\]
for idèles $a$, meaning invertible elements of $A$.
The Fourier operator with positive sign
$\mathcal F u(y)=\int_A\psi(ty)u(t)\,dt$ is unitary,
$\mathcal F^2 u(t)=u(-t)$. The window target for Fourier is
$U^\perp/D^\perp=B_{-n}/B_m$. All comparison words above have
exact finite implementations on chosen inputs with calibrated
ancillary control or the recorded heralding scale of P02.8.
A choice of two scalar boxes for an inverse commutant theorem is an
additional calibration as specified below.

**Depends.** Local P02.34–35 at d675b41d1192162305cdce177004b1980d602819
for distinct local factors, compactness and valuation rings.
P02.38 at 4efafdb88cce4e16f84fd83a1bd84fbaf86288c6 for compact
cylinders and its P02.2, P02.8 pins for character extension and
synthesis. P09.1 is used as a **definition** of measured words and
their ordering only. No theorem about the global model is assumed.

**⟨1⟩1.** The windows with the stated volume give a consistent
inner product on all compactly supported locally constant functions.

**Proof.** Each $B_r$ is a compact open additive subgroup by the
product of the local identifications, with only finitely many
changes to $O$. The $B_n$ form a basis at zero. The $B_{-m}$ cover
$A$ and are directed, hence contain any given compact set in one of
them. A locally constant function on such a subgroup is constant
on cosets of one $B_n$ by a finite subcover, and zero outside if
the subgroup contains its support. Multiplication by the respective
$\pi_v^{m_v}$ induces the quotient isomorphism in (36). The index
$[B_r:B_s]=\prod_v q_v^{s_v-r_v}$ for $s\ge r$ follows from the
layers of P02.35. Thus integration of a window function is
$\operatorname{vol}(U)$ times the sum over $D/U$, unchanged under
refinement or extension by zero. Taking the integral of
$\overline u w$ gives the inner product. The orthonormal basis is
$1_{t+U}/\sqrt{\operatorname{vol}(U)}$.

**⟨1⟩2.** A character giving the asserted duality exists.

**Proof.** First work at one place, dropping $v$.

> **⟨2⟩1.** There is a character $\psi_v$ trivial on the local
> integer ring and nontrivial on $\pi^{-1}O_v$.
>
> **Proof.** Choose any nontrivial character on
> $\pi^{-1}O_v/O_v$ and extend it successively to
> $\pi^{-j}O_v/O_v$ by the finite character extension proof P02.2.
> Their union gives a character continuous because its kernel
> contains the open subgroup $O_v$.
>
> **⟨2⟩2.** For the product pairing of this character the annihilator
> of $\pi^j O_v$ is $\pi^{-j} O_v$ for each integer $j$.
>
> **Proof.** Inclusion follows by the valuation. For any element
> outside the proposed annihilator, multiplying $\pi^j O_v$ by
> that element contains $\pi^{-1}O_v$, where the character is
> nontrivial by ⟨2⟩1.
>
> **⟨2⟩3.** The global character $\psi(x)=\prod_v\psi_v(x_v)$ is
> well defined, with $B_r^\perp=B_{-r}$.
>
> **Proof.** Each element has only finitely many nonintegral
> components, and $O$ lies in the kernel. Testing a single component
> and then multiplying the equalities proves the annihilator formula
> by ⟨2⟩2.
>
> **⟨2⟩QED.** The pairing between $D/U$ and $U^\perp/D^\perp$ is
> perfect. Both finite groups have order $\prod_v q_v^{m_v+n_v}$
> by ⟨1⟩1, and ⟨2⟩3 gives nondegeneracy.

**⟨1⟩3.** This pairing identifies the entire dual topologically
and the character choices differ exactly by $O^\times$.

**Proof.** A continuous character on $A$ is trivial on some $U=B_n$
by the open-half-circle argument of P02.33 ⟨1⟩5. For each
$D=B_{-m}$ its restriction thus corresponds uniquely to a coset of
$B_m$ in $B_{-n}$ by ⟨1⟩2. The cosets agree under restriction.
Compactness of $B_{-n}$ and directedness give a common element $y$,
unique since $\bigcap_m B_m=0$. It represents the character on all
of $A$. In the compact-open topology, characters trivial on $D$
form a neighbourhood of the identity by requiring their values on
$D$ in the open half-circle. Conversely every compact set is in some
such $D$. Thus the annihilator neighbourhoods correspond exactly to
$B_m$, giving the homeomorphism. If $\psi(xy)$ has $O$ as its own
annihilator, each component of $y$ must be a unit by ⟨1⟩2 / ⟨2⟩2,
since a zero component would annihilate the whole local field and
a different valuation would change the annihilator ideal.
Conversely all such tuples work.

**⟨1⟩4.** Fourier transformation is unitary on the indicated windows
and then on their completion.

**Proof.** Character orthogonality on any sufficiently fine finite
quotient gives
\[
     \mathcal F1_{t+U}(y)=
            \operatorname{vol}(U)\psi(ty)1_{U^\perp}(y).
\]
Indeed a nontrivial character sum on $U$ is zero after a translation
on which the character is nontrivial. Thus the transformed function
is constant modulo $D^\perp$. On the two orthonormal coset bases
the matrix entries are
$\sqrt{\operatorname{vol}(U)\operatorname{vol}(D^\perp)}\psi(ty)$,
with common modulus $|D/U|^{-1/2}$. P02.2 and ⟨1⟩2 prove unitarity
and squaring gives reflection by the same orthogonality. Refinements
give the same integral by ⟨1⟩1. The union is dense by definition,
and the inverse on it extends as well.

**⟨1⟩5.** The Weyl words and finite compilation follow.

**Proof.** Each operator preserves the stated dense core.

> **⟨2⟩1.** A translation requires only enlarging the compact
> support subgroup to contain the translating element. A modulation
> requires only refining $U$ until $y\in U^\perp$.
>
> **Proof.** At that common resolution translation permutes cosets,
> and modulation multiplies each by its one character value.
> These are the single-coordinate operators of P02.38 on the finite
> quotient in (36).
>
> **⟨2⟩2.** Multiplication by an idèle sends compact cosets to compact
> cosets with volume scaled by $|a|$.
>
> **Proof.** Both $a$ and $a^{-1}$ are integral off a finite set,
> so only finitely many valuations are nonzero. The image of
> $B_r$ is $B_{r+v(a)}$. Use (36), enlarging the target window
> or refining its cosets as necessary. This proves unitarity of
> $D_a$ including the Jacobian factor. Idèle products compose
> strictly by multiplication of the moduli.
>
> **⟨2⟩3.** The comparison tables are $B(x,y)=\psi(xy)$ and
> $B_i(x,y)=\psi(a_i xy)$ for the chosen idèles $a_i$.
>
> **Proof.** Substitute to obtain
> $M_y T_x M_y^{-1}T_x^{-1}=\psi(xy)I$,
> $D_{a_i}T_x D_{a_i}^{-1}=T_{a_i x}$ and
> $D_{a_i}M_y D_{a_i}^{-1}=M_{a_i^{-1}y}$.
> This fixes the word orientation. The adjoints use the corresponding
> inverse labels.
>
> **⟨2⟩4.** Any finite sequence on specified window vectors uses
> only finite gates and readings.
>
> **Proof.** Propagate its finitely many support and invariance
> subgroups by ⟨2⟩1–2 and ⟨1⟩4. At any sum or comparison take one
> common enlargement and refinement. These embeddings agree for
> both orders of passage to a common window by ⟨1⟩1 and (34).
> Use P02.38 on the factors of (36). Under exchange access the
> anchored matrix for each resulting finite map has the exact
> successful implementation of P02.8. For a coherent sum or comparison
> one may compile all its finite matrix entries in the same bank to
> retain relative phases. Calibrated control instead realizes the
> window isometries at scale one. Infinite coefficients of an element
> are needed only through the specified finite restrictions at each
> of these steps.
>
> **⟨2⟩QED.** The maps are isometries with inverses on the dense
> union, hence are unitary after completion. For translations and
> modulations the formulas are locally constant on each fixed
> window vector, giving strong continuity by density.

**⟨1⟩QED.** Steps ⟨1⟩1–5 construct precisely the finite-place
displacement and Fourier systems and the stated comparison law.
All weights are fixed by $\operatorname{vol}(O)=1$.
Countability gives a countable base since the finite tuples of
exponents and coset representatives over finite windows form a
countable union of finite sets.

## P09 comparison boundary

The operational words and normalizer order are those of
[P09.1, Signature and image tests](../../09-adelic/astra/controls.md)
at f08e495eb8456136c671d9ec192cbcecadc9f632, by the P09 Astra author.
That inverse also tests a simultaneous commutant and cyclic evaluation.
P02.39 supplies the words for **any chosen** idèles. It does not say
that an arbitrary pair passes the commutant test. A hypothesis about
choosing such a pair on global models is addressed separately in
[P09.14, Statement](../../09-adelic/astra/normalisers.md) at
b0c67e56e66916a5e7b09d936fa77ed86b1cb063. That proposed theorem
is a comparison only here. Infinite archimedean controls, the joint
state identifying a global field, and a common physical realization
of those with the finite windows are not assumptions of P02.39.

## Sources

The [proposal p. 10](../../../../proposal/programme/10.tex) at
5af2b6838e3e881f43197efa3c01919f4f002a71 requests finite-resolution
preparations. No analytic duality or measure theorem is imported.
The normalization is derived on the locally constant compact core.

## Open scope

Finite windows alone do not mark a global character on a diagonal
subgroup. For any compatible scalar control the data give its
restrictions, whereas producing such a control as a new independent
device at every place is extra hardware.

## Diagnostics

Taking both scalar boxes to be the identity can leave endomorphisms
between isomorphic additive factors in their commutant. The comparison
cannot silently count this as an inverse. Fourier followed by Fourier
gives reflection on every window, a sign test independent of the
choice of integral units.
