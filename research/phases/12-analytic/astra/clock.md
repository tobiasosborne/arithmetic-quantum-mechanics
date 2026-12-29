# Can an order become a state-space dimension?

## Contract · P12.3 v1 · Proposed

GPT-6.3 Astra, 2026-12-29. A multiplicity-bearing `P12.analytic@1`
output on [data G](response.md). Local proofs used below are P12.2
v1 at `7cc7d8b`, ⟨1⟩1–8, and [P12.1 v1](local.md)
at `598a78c`, data L and ⟨1⟩1,4,8. No other theorem
about arithmetic or divisors is assumed. The controls $z=x+iy$
and the additive test unit are unchanged. The output will distinguish
the unitary clock from the possibly nonunitary action of test translation.

### Preparation rule

Use the positive readings of P12.2 on $S_c$. In addition to coherent
changes of control, allow finitely many independent reference arms,
copy access to the gluing procedure, and a finite marked label wire.
At each reference strength $\epsilon$ choose $N=N_\epsilon\in\mathbb N$
and $\delta=\delta_\epsilon>0$ with

$$
N\to\infty,\quad \delta\downarrow0,\quad N\delta^2\to0,\quad
\epsilon^\eta/\delta\to0\quad\text{for every }\eta>0.
$$

For example take $N=\lceil 1+|\log\epsilon|\rceil$, $\delta=1/N$.
Define
$$
a_r(z)=\prod_{j=1}^r
   \frac{\delta^2}{\delta^2+|X^{(j)}(z)/j!|^2},\qquad
p_r(z)=\frac{a_r(z)}{\sum_{k=0}^{N-1}a_k(z)}
\quad(0\le r<N).
$$
Here $a_0=1$, and $p_r=0$ outside the indicated range. The derivatives
are open variations of the *same* amplitude. They can be taken as
limits of complex linear differences before $\epsilon$ is changed.
Prepare a uniform label $0\le r<N$. On label $r$ test the reference
outcomes of the first $r$ auxiliary rays
$(\delta,X^{(j)}/j!)$ normalized as in P12.2. Testing each on its
own copy gives probability $a_r$ by the Born rule. Conditioned on
those outcomes, the label distribution is $p_r$ with success
$\sum a_k/N\ge 1/N$, **after** individual ray preparations. Their own
success weights are separate, as in P12.2. Coherent control of the
normalized rays, with first component real positive, gives the marked
superposition with amplitudes $\sqrt{p_r}$. This latter implementation
uses calibrated preparation, not cloning an unknown state.

The probes are finite tuples $\varphi_r\in C_c^\infty(\mathbb C)$ of
complex masks on the label and control. Their open vectors at resolution
$\epsilon$ have components $\sqrt{p_r}\varphi_r$ in the area experiment
of P12.2. Equivalently multiply by the projected derivative in P12.2
and use the fixed area norm $dx\,dy/\pi$. Define

$$
 B(\varphi,\psi)=
 \lim_{\epsilon\downarrow0}\int_{S_c}
       \sum_{r\ge0} p_r(z)\overline{\varphi_r(z)}\psi_r(z)
             \,d\mu_\epsilon(z).
$$

Let $K$ be the completion after removing vectors of zero length.
Define $A,H$ initially by multiplication by $x,y$ on these probes.
The full domain of $H$ consists of vectors on which multiplying by $y$
converges in norm under smooth compact exhaustion. Test responses
$T_h$ act by $F_h(z)$ on all labels. This definition has no frequency
or dimension parameter selected from the desired answer.

## Result and proof · P12.3

**Inputs.** G and the preparation rule above. Tests $h\in\mathcal D$
with the conventions of P12.1. Use linearity in slot two.

**Output.** $B$ exists and is positive semidefinite. $A$ is bounded
self-adjoint, $\|A\|\le c_0$. $H$ is self-adjoint on the indicated
domain with core the probes. The strongly continuous unitary group
$U_t=e^{itH}$ commutes with $A$, and
$$
 T_h=\int h(t)e^{tA}U_t\,dt,\qquad
 \operatorname{Tr}_K T_h=W(h),\qquad
 \Psi(h)=T_h\in\operatorname{HS}(K).
$$
The integral is strong on vectors. Write $\mathscr J$ for the unitary
mapping $\varphi_r(z)$ to $\varphi_r(Jz)$. Then
$$
 T_{h^\dagger}=\mathscr J T_h^*\mathscr J,\qquad
 W(f^\dagger*g)=
 \langle\mathscr J\Psi(f)\mathscr J,\Psi(g)\rangle_{\rm HS}.
$$
If $A=0$, $\mathscr J=1$, translation acts by $U_t$ and the
**ordinary** Hilbert-Schmidt pairing equals the formula. An invariant
normal state is given below. The joint multiplicity of $(A,H)$ at a
point of order $m$ is $m$, with one physical label for each
$0\le r<m$.

**⟨1⟩1.** At a point $\alpha$ of order $m$, the limiting label
masses are each one for $r<m$ and zero otherwise.

**Proof.** This is a verification of the device, after its definition.
Choose a small disk $D$ containing no other root and with closure
inside $S_c$. This is possible by P12.2 ⟨1⟩4,8.

> **⟨2⟩1.** The part of the reading on
> $D\setminus D(\alpha,\epsilon^{1/(2m)})$ tends to zero.
>
> **Proof.** Taylor factorization as in P12.2 ⟨1⟩8 gives
> $|X|\ge b\,d^m$ and $|X'|\le C d^{m-1}$ there, with
> $d=|z-\alpha|$, $b>0$. P12.2 ⟨1⟩1 bounds the radial integral
> by $C'\epsilon^2\int_{\epsilon^{1/(2m)}}^\infty
> d^{-2m-1}\,dd=O(\epsilon)$.
>
> **⟨2⟩2.** On the inner disk $a_r\to1$ uniformly for every
> $r<m$ and $\sum_{r=m}^{N-1}a_r\to0$ uniformly.
>
> **Proof.** Each derivative of order $1\le j<m$ divided by $j!$
> is $O(\epsilon^{(m-j)/(2m)})=o(\delta)$ by the hypothesis on
> $\delta$. The $m$th divided derivative has modulus at least $b'>0$
> for sufficiently small $\epsilon$. Every $r\ge m$ thus gives
> $a_r\le\delta^2/(b')^2$. The sum is $O(N\delta^2)$.
>
> **⟨2⟩3.** For each $r<m$ the probability tends uniformly to $1/m$
> on the inner disk, with all remaining probabilities of vanishing
> sum.
>
> **Proof.** Divide by the sum in ⟨2⟩2, using $N\ge m$ eventually.
>
> **⟨2⟩QED.** The disk has limiting mass $m$ by P12.2 ⟨1⟩8.
> Apply ⟨2⟩1 to the outside and ⟨2⟩3 to the inside. The same limit
> works against any continuous weight by its small oscillation.

**⟨1⟩2.** The probe quotient has an isometric description
$$
 K\simeq\bigoplus_{\alpha:X(\alpha)=0}
    \mathbb C^{m_\alpha},\qquad
 [\varphi]\longmapsto(\varphi_r(\alpha))_{\alpha,\,0\le r<m_\alpha}.
$$

**Proof.** Only finitely many disks meet any fixed compact support.
The mass outside them in that support tends to zero by P12.2 ⟨1⟩1.
Step ⟨1⟩1 therefore computes $B$ as the displayed coordinate pairing.
In particular its null space is exact pointwise vanishing in all the
active labels. A compact bump supported in one disk and equal to one
at its center, on a single label, gives a coordinate vector. Finite
linear combinations are dense in the displayed Hilbert sum, proving
surjectivity after completion. This argument proves completeness of
the **predefined** probes. It is not the rule for selecting controls.

**⟨1⟩3.** The coordinate operators have the stated domains and
generate the indicated actions.

**Proof.** Fix the isometry of ⟨1⟩2 for verification.

> **⟨2⟩1.** $A$ is bounded self-adjoint and $H$ has domain
> $\{\xi:\sum_\alpha|\Im\alpha|^2\|\xi_\alpha\|^2<\infty\}$.
>
> **Proof.** Both coordinates are real and the first is bounded by
> $c_0$ by P12.2 ⟨1⟩4. On the displayed domain every bounded smooth
> compact exhaustion converging pointwise to one converges in graph
> norm by domination of the series. Conversely norm convergence of
> the second-coordinate truncations forces their pointwise limit to
> belong to the Hilbert sum. Finite coordinates approximate in graph
> norm and belong to the probe domain by ⟨1⟩2.
>
> **⟨2⟩2.** $H=H^*$.
>
> **Proof.** Testing the adjoint on one coordinate forces its image
> to have components $(\Im\alpha)\xi_\alpha$. Such an image exists
> in $K$ exactly on the domain of ⟨2⟩1, where the adjoint identity
> follows by summing the coordinate identities.
>
> **⟨2⟩3.** $U_t$ is strongly continuous, with strong derivative
> $iH$ at zero exactly on that domain.
>
> **Proof.** Each diagonal factor $e^{it\Im\alpha}$ has modulus one,
> multiplies under addition, and tends to 1 at zero. Dominate the
> squared difference by $4\|\xi_\alpha\|^2$. The divided difference
> is bounded in modulus by $|\Im\alpha|$, giving the asserted
> derivative by the domain condition. Existence of a norm derivative
> forces the coordinate derivative to be square summable.
>
> **⟨2⟩QED.** Both act diagonally so they commute, preserve the
> common core and have the asserted domains and laws. The adjoints
> are $U_{-t}$ and $A$.

**⟨1⟩4.** $T_h$ is trace class and depends continuously on $h$
in trace norm. Its trace is $W(h)$.

**Proof.** On each point of ⟨1⟩2 its norm equals $|F_h(\alpha)|$.
The sum with the dimensions as weights is finite by P12.2 ⟨1⟩2,5,8,
using the same absolute dyadic bound as for the integrals there.
For fixed test support it is bounded by a constant times
$\|h\|_{C^{p+1}}$. The finite diagonal truncations thus converge in
trace norm, with trace $\int F_h\,d\mu=W(h)$ by P12.2 ⟨1⟩7–8.
The operator is the strong integral in the output since its coordinates
are the given integrals and $\|e^{tA}U_t\|\le e^{c_0|t|}$ on a
bounded support. In particular it belongs to the Hilbert-Schmidt space.

**⟨1⟩5.** The adjoint and convolution laws have exactly one reflection.

**Proof.** G2 matches orders under $J$. By ⟨1⟩2 $\mathscr J$ is
therefore a linear unitary involution. P12.1 ⟨1⟩1 acts on these
multipliers as
$T_{f*g}=T_fT_g$, $T_{f^\dagger}=\mathscr J T_f^*\mathscr J$.
Taking the trace of the product proves the claimed Hilbert-Schmidt
formula by ⟨1⟩4, with linearity in the second variable.
$T_{\tau_t h}=e^{tA}U_t T_h$ follows by substitution. The multiplier
$\delta_0$ acts as the identity. If $A=0$, all active labels are
fixed by $\mathscr J$, so the positive formula follows.

**⟨1⟩6.** The comparison also gives a normalized quantum state for
$K\ne0$.

**Proof.** For $q>p/2$ use
$$
 D=(1+H^2)^{-q},\qquad \rho=D/\operatorname{Tr}D .
$$
The sum of its diagonal entries is finite and strictly positive by
⟨1⟩2 and P12.2 ⟨1⟩2,4,8 with dyadic tails $O(2^{j(p-2q)})$.
Thus $L\mapsto\operatorname{Tr}(\rho L)$ on bounded operators is a
positive unital countable sum of vector states, normal by monotone
convergence and invariant under $U_t$. It is faithful because every
diagonal weight is positive. For the actual preparation of a square,
the purification $\sqrt\rho\in\operatorname{HS}(K)$ has norm one.
The bounded multiplier
$T_h(\operatorname{Tr}D)^{1/2}(1+H^2)^{q/2}$ initially on the core
extends by rapid decay in P12.1 ⟨1⟩4. It sends the purification, acting
on the left, to $\Psi(h)$. Dividing that multiplier by any positive
upper bound $B$ on its norm at least as large as the norm gives a
contraction with success probability $\|\Psi(h)\|_{\rm HS}^2/B^2$.
The missing output can be taken coordinatewise as
$\sqrt{1-|b_\alpha|^2}$ for each normalized diagonal entry $b_\alpha$.
The case $K=0$ has zero trace and no normalized state on $B(K)$.
One may keep a decoupled unit reference with all $T_h$ zero there,
but it is outside the physical count.

**⟨1⟩7.** Gauge changes preserving the glued amplitude up to a
constant act coherently and isometrically on the quotient.

**Proof.** By ⟨1⟩1–2 every such choice and every admissible
$\epsilon,\delta,N$ scheme give exactly the same limiting $B$. The
identity on masks induces a unitary, preserves the operators and
sends the state of ⟨1⟩6 to the corresponding state for the same $q$.
Two such identifications compose to the direct identity. Dropping
the marks leaves the full unitary freedom on each joint eigenspace,
since intertwining both coordinates forces preservation of each
joint kernel $\ker(A-x)\cap\ker(H-y)$. Conversely every such
block unitary intertwines. Fixing every probe removes this freedom
by density. An arbitrary unitary change of bases on the finite wires
in P12.1 is one of these gauge changes.

**⟨1⟩QED.** The construction and domain follow from ⟨1⟩1–3, the
trace and polarized relations from ⟨1⟩4–5, and the state and gauge
laws from ⟨1⟩6–7. The physical norm is positive for every G even
if the reflected reading differs from it.

## Tests and limitations

- A scalar vector observable restricted to the commuting algebra of
  all $T_h$ sees at most one direction per joint eigenspace. At
  multiplicity two, every $T_h$ acts there by a single scalar on both
  labels. A marked projection distinguishes them. The trace here is
  the ordinary sum of diagonal elements on the multiplicity space,
  not a fitted coefficient on a one-dimensional cyclic space.
- The two successive scale actions on an off-axis label multiply by
  $e^{(t+u)\alpha}$. Their Hilbert adjoints multiply by
  $e^{(t+u)\bar\alpha}$, while inversion multiplies by
  $e^{-(t+u)\alpha}$. Their equality for every scale is precisely
  absence of the real part. On $\operatorname{HS}(K)$ the unitary
  clock acts by left multiplication, with generator obtained by
  weighting each matrix row by its value of $y$ on the domain of
  finite squared weighted row norm. The coordinate argument of
  ⟨1⟩3 applies to the double sum.
- The success circuit is an ideal comparison model with variable
  finite copy count and controlled amplitudes. Take smooth test and
  area integration, finite preparation accuracy and all divided
  differences at fixed $N,\delta,\epsilon,T$ first. Local uniform
  holomorphic convergence controls those finitely many derivatives
  by Cauchy's formula as in P12.2. The reference and height limits
  can then be joint, using $0\le p_r\le1$ and P12.2 ⟨1⟩5. No finite
  cost bound uniform in unknown multiplicity or small separations
  follows. The device does not identify a basis of a different
  arithmetic multiplicity space.
