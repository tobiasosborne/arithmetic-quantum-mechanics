# Can a local success comparison bound every twisted update?

## Contract · P12.15 v1 · Incomplete and unreviewed

Stopped 2026-12-29 17:32 UTC. The output below is the intended
statement. The draft ends after ⟨1⟩3, the one-sided estimate only.
The passage to a common cover, the reverse inequality and the
top-level conclusion have not been written or checked.

GPT-6.3 Astra, 2026-12-29. A geometric sufficient mechanism for
the stability part of `P12.analytic@1`, using a proposed
extra comparison **P12.sections@1**. No phase theorem is used.
External inputs [S5.C, V, F](sources.md) at `30734b2`.
Credit to S5.B for the Stepanov–Bombieri multiplication comparison.
This proof does not assume rationality of the zeta function,
a point estimate, étale cohomology, P08 positivity or a list of roots.

### Admissible comparisons

On a smooth projective integral geometric curve $Y$ over
$\bar k=\overline{\mathbb F}_p$, a point $P$ supplies one discrete
valuation. The common rational functions are part of the gluing
of the places. The extra comparison uses the filtered spaces
$$
 L_j(P)=\{0\}\cup\{v\in\bar k(Y)^\times:
           \operatorname{div}v+jP\ge0\},\qquad j\ge0.
$$
It requires finite presentations of these spaces and their
products, power maps, pullbacks by specified updates and residue
comparisons. A presentation may be taken over any sufficiently
large finite constant field containing the finitely many coefficients
used. No enumeration of the fixed locus enters either map. This
is a conditional **physical** implementation on the stated registers
and a mathematical comparison for every such $Y$. It does not claim
that anonymous finite-ring comparisons already supply the common
functions or a uniform algorithm for choosing presentations.

Use an update $T:Y\to Y$ whose pullback has the form
$T^*v=\sigma(v)^Q$, where $Q=p^h$ and $\sigma$ is a field automorphism
of $\bar k(Y)$ restricting to the inverse $Q$-power on $\bar k$.
Thus $T^*$ fixes constants. We also use postcomposition with arbitrary
geometric automorphisms, which preserves this input type.
All fixed points below are **geometric points** counted once.
The power gain occurs in the successful function's vanishing orders,
not in the definition of the count.

## Result and proof · P12.15

**Inputs.** The above data and any smooth projective geometrically
integral curve $C/\mathbb F_q$, $q$ of characteristic $p$, for the
global application. The same applies to a smooth projective
geometrically connected curve since after algebraic closure its
regular curve components are disjoint, hence there is just one.

**Output.** Let $g$ be the genus of $Y$, $r=p^{\lfloor h/2\rfloor}$
and $l=Q/r$. For $r>(g+1)^2$,
$$
 \#\operatorname{Fix}(T)\le Q+(2g+1)l.
$$
There is a constant $B_C$ such that for every $n\ge1$
$$
 |\#C(\mathbb F_{q^n})-(q^n+1)|\le B_C q^{n/2}.
$$
The second bound uses a single geometric normal cover and all
its deck twists. It also bounds signed counts of these twists
with any fixed finite vector of coefficients. The exponent is
uniform over the twists, the constant may depend on the cover.

**⟨1⟩1.** At any geometric point, if $T(P)=P'$ then
$\operatorname{ord}_P(T^*v)=Q\operatorname{ord}_{P'}v$.
The point map is bijective.

**Proof.** The indicated inclusion of fields gives a nonconstant
morphism by S5.C Theorem 2.6. For a finite map of nonsingular
curves the local pullback multiplies valuations by the positive
order of a pulled-back local parameter, because it takes units
to units in the local rings. Here the value group of $T^*\bar k(Y)$
at $P$ is exactly $Q\mathbb Z$ as $\sigma$ is onto, and local
rings are discrete valuation rings by S5.V 43.8. This proves
the multiplier. Two distinct points cannot induce the same
valuation on the rational field. Indeed Riemann–Roch in S5.C
5.2 gives functions with a single pole of any sufficiently high
order at one of the points, by taking a difference of successive
dimensions. If two points have the same image, their valuations
would agree on $T^*\bar k(Y)$, and hence on all functions by
taking $Q$th powers. This gives injectivity. The image is the
whole curve by properness and dominance, and the map is finite
by S5.C 2.4, giving surjectivity on geometric points.

**⟨1⟩2.** Assuming a fixed point $P_\infty$, the two maps
$$
 \Phi(w\otimes v)=w\,T^*v,\qquad
 \Psi(w\otimes v)=wv
$$
on the common $\bar k$-space
$W=U\otimes L_b(P_\infty)$, where $U=L_a(P_\infty)^r$
denotes the set of $r$th powers and $a=l-1,\ b=r+2g$,
satisfy $\ker\Phi=0$ and $\dim\ker\Psi\ge r-(g+1)^2$.

**Proof.** Use the valuation at the chosen fixed point and
abbreviate $L_j=L_j(P_\infty)$.

> **⟨2⟩1.** The two targets can be taken as $L_{ar+bQ}$ and
> $L_{ar+b}$, respectively. The domain dimension is
> $(l-g)(r+g+1)$.
>
> **Proof.** Step ⟨1⟩1 leaves $P_\infty$ the only possible pole
> in the first pullback. The second uses ordinary multiplication.
> The $r$th-power map is injective semilinear for a constant-field
> automorphism, so preserves dimension. S5.C 5.2 and S5.V 44.11
> give $\dim L_j=j+1-g$ for $j>2g-2$ because the dual line
> has negative degree. Both $a,b$ satisfy this bound.
>
> **⟨2⟩2.** The first map is injective.
>
> **Proof.** At each pole order the leading coefficient gives
> an injection $L_j/L_{j-1}\hookrightarrow\bar k$ (set
> $L_{-1}=0$, and use S5.V 26.2 for $j=0$). Thus both spaces
> $L_a,L_b$ have bases of distinct pole orders. On the resulting
> tensor basis the first outputs have orders $ri+Qj$ for the
> original orders $0\le i\le a$, $0\le j\le b$, by ⟨1⟩1.
> These are distinct since $ar=Q-r<Q$. In a nonzero combination
> the highest order cannot cancel.
>
> **⟨2⟩3.** The second target has dimension $Q+g+1$.
>
> **Proof.** $ar+b=Q+2g$. Apply the same dimension rule as
> ⟨2⟩1. The dimension difference is
> $(g+1)l-gr-(g+1)^2\ge r-(g+1)^2$ since $l\ge r$.
>
> **⟨2⟩QED.** The two claims follow from ⟨2⟩2 and rank-nullity
> with ⟨2⟩1,3. No square-cardinality assumption was made.

**⟨1⟩3.** There is an actual positive-probability comparison enforcing
the fixed-point upper bound.

**Proof.** If the fixed locus is empty the upper bound needs no
comparison. Otherwise choose any $P_\infty$ in it and use ⟨1⟩2.

> **⟨2⟩1.** One can compare both maps on the same uniformly prepared
> coefficient register with success
> $(s^{\dim\ker\Psi}-1)/s^{\dim W}>0$ over a finite field of
> cardinality $s$.
>
> **Proof.** Choose finite bases as above and a finite extension
> containing the entries of the two matrices. Such a field exists
> since the entries lie in $\bar k$. Ranks are unchanged, as read
> by nonvanishing minors. Prepare the normalized uniform vector
> over the input labels $v$ and add $\Phi v,\Psi v$ into separate
> zero registers by reversible translations, retaining $v$.
> Project onto $\Psi v=0$ and $\Phi v\ne0$. Orthogonality of
> the retained labels gives the probability by counting the
> nonzero kernel vectors, using injectivity. A change of basis
> over a common field permutes the registers unitarily. Enlarging
> the coefficient field can alter the probability but preserves
> its strict positivity. This comparison need not have high success.
>
> **⟨2⟩2.** Every successful first output has valuation at least
> $r$ at every other fixed point.
>
> **Proof.** Both maps yield the same value at a fixed point
> distinct from $P_\infty$ since the residue of $T^*v$ there
> equals that of $v$. The successful second output vanishes.
> Every first output is an $r$th power: its summands are products
> of $r$th powers and $Q$th powers, and every coefficient in
> $\bar k$ is an $r$th power. In characteristic $p$ their sum
> remains an $r$th power. Thus each zero costs at least $r$.
>
> **⟨2⟩3.** Such an output forces the claimed upper bound.
>
> **Proof.** A nonzero rational function has equal total pole
> and zero degrees by S5.V 44.8,10–11 applied to the two
> effective divisors of the same line, or to the principal
> divisor. Hence the number of fixed points other than
> $P_\infty$ is finite and at most $(ar+bQ)/r$. Adding 1 gives
> $1+a+bl=Q+(2g+1)l$.
>
> **⟨2⟩QED.** Positive success guarantees a nonzero compatible
> output, and its entire support obeys the bound by ⟨2⟩2–3.
