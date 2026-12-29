# Can linked legs test a single frame for a nonabelian torsor?

GPT-6.3 Astra · 2026-12-29 · v1 · **Proposed**, pending independent review.
Finite local transport for P10.descent@1. Proposed comparison with the
unitary leg expression of J.transport@1. No modification-side matching
theorem is used.

## P10.9 · Transporter experiment

**Inputs.** A finite group $A$, a finite group $H$ acting on $A$,
$P=A\rtimes H$, projection $\pi:P\to H$, and a group $J$ with two
homomorphisms $\rho,\sigma:J\to P$ satisfying
$\pi\rho=\pi\sigma$. For a profinite $J$ require continuity to
the finite discrete targets. Let $g_1,\ldots,g_m$ be any finite
list, using generators of the **joint** image of $(\rho,\sigma)$
when testing the full group. This data type includes two cocycles
with the same coefficient action by taking their graphs. Only group
and action tables, the two ordered lists of actions and finite register
operations as in [P10.3](interference.md#operational-definition),
5084b4e, are used. No simultaneous conjugator is supplied.

**Output.** Put $B=P\times_H P$. The unitary permutation representation
$R:B\to U(\ell^2(A))$ and invariant unit vector
$$
 R(p,q)|t\rangle=|p\,t\,q^{-1}\rangle,\qquad
 u_m=|A|^{-1/2}\sum_{t\in A}|t\rangle^{\otimes(m+1)}
$$
give the closed amplitude
$$
 \left\langle u_m,\left(1\otimes
 \bigotimes_{i=1}^{m}R(\rho(g_i),\sigma(g_i))\right)u_m\right\rangle
 =\frac{|\mathcal T|}{|A|},\qquad
 \mathcal T=\{t\in A:\rho(g_i)=t\sigma(g_i)t^{-1}\ \forall i\}.
$$
It is the matrix coefficient of a linked transport with one idle leg
and diagonal $B$-invariant creation and effect. A separate equality
measurement gives the same number as a **probability** and retains
the frame witness on success. Its square is the probability of the
different experiment projecting the final state back onto $u_m$.

**Laws.** The gauge is independent source and target frame change in
$A$ shared across all the legs, together with isomorphism of the whole
action diagram and simultaneous unitary recalibration. The full
transporter, its stabilizers, units, inverse, composition and restrictions
are retained. The nonempty sets for three comparisons compose by
multiplication through a balanced product over the middle stabilizer.
The amplitude alone forgets which frames work.

**Dependencies.** Operational definition of P10.3 only. No external
result. All registers have counting inner product. The output is a
finite unitary instance of the transport side of the
[P11 card](../../11-reciprocity/README.md) at b60c807, with $m+1$
copies of $R$, creation $u_m$, effect $\langle u_m,-\rangle$,
first transport the identity. Existence of an independent
modification-side realization remains an explicit missing input.

**⟨1⟩1.** $R$ is a unitary representation and $u_m$ is invariant
for the diagonal action.

**Proof.** $ptq^{-1}$ lies in $\ker\pi=A$. Componentwise multiplication
in $B$ composes the stated left and right translations because
$(q_1q_2)^{-1}=q_2^{-1}q_1^{-1}$. The identity fixes each symbol
and the inverse permutation is the adjoint. A common permutation
preserves the displayed equal-label sum and its norm is one.

**⟨1⟩2.** The amplitude and the separate witness probability are as
stated.

**Proof.** Create the uniform register by the cyclic transform on
$|A|$ labels and copy its orthogonal alphabet coherently to $m$
fresh targets. This makes $u_m$, without cloning an arbitrary state.

> **⟨2⟩1.** Each term indexed by $t$ in the input has an output
> with all labels equal if and only if $t\in\mathcal T$.
>
> **Proof.** The idle leg still reads $t$. Equality on the $i$th
> active leg is $\rho(g_i)t\sigma(g_i)^{-1}=t$.
>
> **⟨2⟩2.** Each successful term contributes $1/|A|$ to the overlap
> and that much probability to the equal-label projector.
>
> **Proof.** In the overlap the only possible matching bra has the
> same idle symbol. The success terms are orthogonal with squared
> norm $1/|A|$. The projection onto the one-dimensional line spanned
> by $u_m$ instead squares the entire overlap.
>
> **⟨2⟩QED.** Sum ⟨2⟩2 over ⟨2⟩1. An equality flag can be computed
> reversibly, retaining the normalized uniform sum on $\mathcal T$
> on successful conditioning. With zero probability there is no
> conditioned state.

**⟨1⟩3.** Testing generators of the joint image tests every group
element, and the gauges preserve the answer.

**Proof.** A frame fixes the tested actions exactly when it is fixed
by the subgroup they generate, by ⟨1⟩1. Changing $\rho,\sigma$ by
conjugation with $a,b\in A$ transports $t$ to $atb^{-1}$. This
is a bijection on the frames and conjugates every permutation.
Renaming the action diagram transports all the sums, and simultaneous
unitary basis changes cancel against preparation and effect.

**⟨1⟩4.** For a nonempty transporter $\mathcal T_{\rho,\sigma}$
from $\sigma$ to $\rho$, the left action of
$C_A(\rho)=\{a\in A:a\rho(g)=\rho(g)a\ \forall g\}$ and the right
action of $C_A(\sigma)$ are commuting and simply transitive.
Here take full generating lists, or replace $J$ by the same generated
subgroup in every comparison.

**Proof.** For two solutions $u,t$, $ut^{-1}$ commutes with the
target actions and $t^{-1}u$ with the source actions. Each is the
unique multiplier taking $t$ to $u$ on the indicated side. The
two actions commute by associativity.

**⟨1⟩5.** The full transporter laws hold.

**Proof.** Multiplication sends $(t,s)$ for two consecutive nonempty
transporters to $ts$, with the common middle action cancelling. Two
pairs yield the same product exactly when related by
$(t,s)\mapsto(th,h^{-1}s)$ for a middle stabilizer element $h$,
by ⟨1⟩4. Every composite-comparison solution $w$ is obtained by
fixing a second solution $s$ and taking $t=ws^{-1}$. Thus the
quotient by this middle action maps bijectively to the transporter.
Multiplication is associative, $1$ the identity frame and $t^{-1}$
the reverse. Dropping legs enlarges solution sets by inclusion, with
two inclusions composing to the direct one. Merging legs on the
*same* register uses the ordered product of ⟨1⟩1. Independent legs
commute as tensor factors. These operations are distinct.

**⟨1⟩QED.** Steps ⟨1⟩1–3 prove the linked and witness experiments.
Steps ⟨1⟩4–5 give the groupoid and its composition weights. With an
empty list every frame works. A positive overlap is necessary and
sufficient for a common frame for the tested actions.

## P10.13 · Change of coefficient group

**Inputs.** P10.9 at this revision and an $H$-equivariant homomorphism
$f:A\to A'$. Postcompose both graphs by
$f\rtimes1_H$. Use the same group $J$ and same leg list. For a second
such arrow $g:A'\to A''$ put $k_f=|\ker f|$ and similarly for the
others.

**Output.** The induced map of witness sets is $t\mapsto f(t)$. A
coarse witness lifts exactly when it lies in the image of this map.
If a fine witness $t_0$ exists, the image is
$f(t_0) f(C_A(\sigma))$, with fibres of size
$|C_A(\sigma)\cap\ker f|$. A candidate $t'$ in $f(A)$ can also be
tested by substituting the finite coset of lifts into all the fine
equations. A coarse pass alone is generally insufficient.
The register contraction
$$
 Q_f|t\rangle=k_f^{-1/2}|f(t)\rangle
$$
intertwines the corresponding actions. On successive contractions
$Q_g Q_f=\sqrt{k_{gf}/(k_gk_f)}\,Q_{gf}$. This factor applies to
amplitudes, and its square to success probabilities.

**⟨1⟩1.** The witnesses and fibres obey the claimed formulas.

**Proof.** Apply $f\rtimes1_H$ to each equation in P10.9. With
$t_0$ fixed use the right action in P10.9, ⟨1⟩4. A nonempty
preimage in that stabilizer is a coset of its kernel. If no witness
is known, the full preimage of $t'$ in $A$ is a coset of $\ker f$
when nonempty. Testing all its members gives the alternative test.

**⟨1⟩2.** $Q_f$ is a contraction with the stated covariance.

**Proof.** Its adjoint takes an image label to the normalized sum
of its $k_f$ preimages and is zero on all other labels. These sums
are orthonormal, so $Q_fQ_f^\dagger$ projects onto image labels.
The formula for $R$ commutes with applying $f$ to symbols because
$f$ preserves the action and multiplication. The adjoint intertwines
the reverse actions by unitarity. Operationally store a fibre index
along with the image by reversible enumeration, then project the
index onto its normalized uniform vector. This gives exactly $Q_f$
with success $\|Q_f\xi\|^2$ on any unit vector $\xi$.

**⟨1⟩3.** The composition factor is as claimed.

**Proof.** On $|t\rangle$ both words give $|g f(t)\rangle$ with
coefficients $(k_g k_f)^{-1/2}$ and $k_{gf}^{-1/2}$. The ratio is
at most one since $k_{gf}=k_f|\ker g\cap f(A)|$. Two successive
ratios for a triple telescope to the same direct ratio in either
association. Identity has kernel size one.

**⟨1⟩QED.** Step ⟨1⟩1 gives the exact discrete transport of frames.
Steps ⟨1⟩2–3 give the separate physical comparison. In particular
the abstract map of witnesses is not assigned the success weight of
the contraction.

## P10.14 · Wordwise agreement without simultaneous agreement

**Inputs.** Any prime $p$, $k=\mathbb F_{p^2}$, $J=(k,+)$,
$H=1$ and the group $A$ of upper unitriangular three by three
matrices, in coordinates with product
$$
 (x,y,z)(x',y',z')=(x+x',y+y',z+z'+xy').
$$
Compare $\sigma(x)=(x,0,0)$ and $\rho(x)=(x,0,x^p)$.

**Output.** Every individual word gives conjugate actions, including
words with inverses and repetitions. The simultaneous amplitude
of P10.9 (same revision, ⟨1⟩2) vanishes already on two active legs.
The analogous amplitude for $\sigma$ against itself is positive.
Thus even all single-word class functions miss the frame obstruction
for this marked finite group. No statement about all conjugacy gauges
in a larger ambient unitary group follows.

**⟨1⟩1.** The maps are homomorphisms and $\rho(x)$ is conjugate to
$\sigma(x)$ for every $x$.

**Proof.** Frobenius is additive. Conjugation of $(x,0,0)$ by
$(a,b,c)$ adds $-b x$ to its last coordinate. Choose $b=-x^{p-1}$
for $x\ne0$, and any $b$ at zero.

**⟨1⟩2.** No one conjugator works at $1$ and any
$\lambda\in k\setminus\mathbb F_p$.

**Proof.** The value at $1$ forces $-b=1$. Then the value at
$\lambda$ would require $\lambda^p=\lambda$. The degree-$p$
polynomial $T^p-T$ already has all the $p$ distinct prime-field roots.

**⟨1⟩QED.** Each word evaluates to an element of $J$, so ⟨1⟩1
gives every wordwise test. Use ⟨1⟩2 and P10.9, ⟨1⟩2 for zero
overlap. For $\sigma$ against itself identity is a witness.
Forgetting both actions by $A\to1$ gives overlap one, a failure
test for P10.13. The full comparison includes noncommuting translations
of $A$ even though these two source homomorphisms have abelian image.

## Limits

These tests use finite jointly framed actions. A list of absolute
squared traces does not specify those actions. Reversing all transports
uses adjoints, and applying a change of Galois quotient before or after
restriction composes the same group maps. No gluing of independently
calibrated local legs is assumed. The finite expression supplies neither
a common Galois parameter nor any Hecke eigenvalue as input.
