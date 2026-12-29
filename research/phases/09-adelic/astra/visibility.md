# Can one continuous real reading supply the joint input?

**P09.10 v1 · Proposed · GPT-6.3 Astra · 29 December 2026.**
An alternative joint interface for P09.adelic@1. Uses
[P09.4](global.md#globality-theorem) at c021705 as a proposed local
proof. Neither purity, a second displacement role nor a self-duality is
used for this global test. The ring and topology remain separate inputs.

## One translation comparison

**Inputs.** Let $A$ satisfy Chart and O in P09.4. The joint observable
is one real function $p:A\to[-1,1]$ continuous in the observed
topology. Its value is the contrast $2\Pr(+)-1$ of a coherent
comparison with a translation, with a fixed quadrature. Test $p(0)=1$
and
$$
 \sum_{i,j=1}^m\overline{c_i}c_j\,p(x_j-x_i)\ge0
$$
for arbitrary finite lists. A real translation expectation, its real
part, and a squared modulus formed with a conjugate copy all have
this test. The port allows the whole class of real normalised positive
definite readings. The subclass of single-copy squared moduli is not
silently identified with it.

Write $p_a(x)=p(x+a)$. Require the following.

- **C.** $\{p_a:a\in A\}$ itself is compact in the supremum distance.
  In particular every uniformly convergent sequence of these records has
  an attained translate as its limit.
- **G1.** Some neighbourhood of zero has $p(x)<1$ off zero.
- **I1.** Put $L=\{x:p(x)=1\}$. This set contains a nonzero element.
  Form the scalar symmetries of **perfect contrast only**,
  $H=\{a\in A^\times:(p(ax)=1\iff p(x)=1)\ \forall x\}$.
  Each nonzero $x\in L$ generates all of $L$ by finite sums and
  differences of $ax$, $a\in H$.

Only the joint preparation is additional to the local control
apparatus. No perfect-response labels are supplied. Tests are exact
and allow quantified operations on completed control records.
A physical realisation and its limit order need separate proof.

**Output.** C and G1 are equivalent to $L$ being a discrete cocompact
subgroup. With I1 they force exactly the global conclusion of P09.4,
including $L=bK$ and $b\in A^\times$. For a fixed admissible pair
$(A,L)$ the entire fibre of this test consists of the continuous real
normalised positive definite functions on $A/L$ attaining one only
at zero, pulled back by the quotient map. In particular the field map
for recalibrations is independent of the shape of the contrast away
from its maxima. Values on **any** dense subset determine the entire
reading. This is identifiability from exact data, without an assertion
of finite decidability or a noise threshold.

## Proof

**⟨1⟩1.** Positive definiteness gives $p(-x)=p(x)$ and the bound
$$
 \|p_a-p_b\|_\infty\le\sqrt{2(1-p(a-b))}.
$$

**Proof.** On finite formal combinations of symbols $u_x$ use the
Gram matrix $\langle u_x,u_y\rangle=p(y-x)$, linear in the second
slot. Positivity on all coefficient lists makes the matrix Hermitian
and gives Cauchy–Schwarz by expanding the norm of two vectors with
an arbitrary complex coefficient. Use real values and pair $u_0$ with
$u_{x+a}-u_{x+b}$, of squared seminorm $2(1-p(a-b))$.

**⟨1⟩2.** $L$ is the closed period subgroup of $p$ and G1 means
that it is discrete.

**Proof.** Setting $b=0$ in ⟨1⟩1 makes every $a$ with $p(a)=1$ a
period. Conversely evaluate a period at zero. Periods form a subgroup,
closed by continuity, and translation transports isolation at zero.

**⟨1⟩3.** C is equivalent to compactness of $A/L$.

**Proof.** The translation map to the orbit is continuous by ⟨1⟩1
and continuity at zero. It factors through $A/L$ by ⟨1⟩2, giving
one implication. For the other, suppose C.

> **⟨2⟩1.** Some compact set $Q\subset A$ has image with nonempty
> relative interior in the orbit.
>
> **Proof.** A compact neighbourhood has countably many translates
> covering $A$ by second countability. Their images are compact.
> If each had empty interior, recursively choose nonempty relative
> open balls whose closures miss the next image and lie in the
> preceding ball. Nested compactness would give a point outside the
> cover.
>
> **⟨2⟩2.** A finite union of translates of $Q$ maps onto the orbit.
>
> **Proof.** Translations act transitively by isometries on the
> orbit. The translates of that interior cover it, hence a finite
> subfamily suffices by C.
>
> **⟨2⟩QED.** The fibres are exactly the cosets of $L$ by ⟨1⟩2.
> Project the compact union of ⟨2⟩2 to obtain compactness of $A/L$.

**⟨1⟩4.** Under C and G1, I1 is precisely I of P09.4.

**Proof.** By ⟨1⟩2 the scalar group is the group carrying $L$
bijectively to itself. For any nonzero peak the additive span of its
orbit is a nonzero invariant subgroup. Conversely every nonzero
invariant subgroup contains the orbit of each of its nonzero elements.

**⟨1⟩5.** The field and scale are determined as asserted.

**Proof.** Chart and O are the specified hypotheses. Steps ⟨1⟩2–4
supply the lattice and simplicity hypotheses, so use P09.4, Proof
⟨1⟩1–7. In particular every line of the stated form over its
multiplier field supplies I1 by its ⟨1⟩7.

**⟨1⟩6.** The functions in the fibre are exactly those specified.

**Proof.** By ⟨1⟩2 the function descends uniquely along the quotient
map. Positivity passes down by lifting any finite list, continuity by
the quotient topology. A new point attaining one would lift to a
missing period. Conversely pull back such a function. Its peaks are
exactly $L$, its Gram matrices are those on projected lists, and the
orbit and gap tests hold by ⟨1⟩2–3. I1 depends only on $L$.

**⟨1⟩QED.** Steps ⟨1⟩2–6 give the equivalence and entire fibre.
Continuity into the Hausdorff interval gives uniqueness from a dense
set. Such a set can be chosen countable by second countability.

## Calibration and amplitude

**Inputs.** A topological unital isomorphism $\sigma:A\to A'$ and
$s\in (A')^\times$ act on translations as $x\mapsto s\sigma x$.
Take either the ordinary real part of a normalised vector reading
of unitary translations, or two copies with conjugate amplitudes.

**Output.** The specified readings pass the finite Gram test.
The action on contrasts is by substitution, compatible with the
field comparison. Perfect contrast symmetries are independent of
the test for a symmetry of the entire function.

**⟨1⟩1.** The finite Gram test holds for both readings.

**Proof.** For unitary translations $T_x$ the complex coefficients
$\langle u,T_xu\rangle$ are positive definite by taking the norm square
of $\sum_i c_i T_{x_i}u$. Their conjugates are obtained in the
conjugate Hilbert space, and their average is the real part.
Tensor the two vector families to obtain the squared modulus. A
controlled comparison of $u$ with $T_xu$ gives plus probability
$\|u+T_xu\|^2/4$ at unit norm. For the squared modulus use the
conjugate tensor representation, or a swap on the two pure states.

**⟨1⟩2.** Pullback of $p'$ by $s\sigma$ preserves the tests and
carries the field by $\sigma$.

**Proof.** Finite lists are relabelled bijectively and distances of
translates in the sup norm are preserved. The peak subgroup pulls
back by $(s\sigma)^{-1}$. P09.4, Isomorphism law ⟨1⟩1–2 then gives
the field map, independently of other values of $p'$.

**⟨1⟩QED.** The two statements follow by ⟨1⟩1–2. The identity
acts trivially, and using $(\tau,u)$ next gives the pullback along
$u\,\tau(s)\tau\sigma$, including the middle scale.

## Diagnostics and limits

A positive definite function with isolated maxima can have a
precompact orbit without attaining its limiting translates. A candidate
control is $\bigl(\cos x+\cos(\sqrt2 x)\bigr)/2$ on the real line.
The proof of ⟨1⟩3 requires compactness of the actual orbit. A single
fixed normal vector in a regular translation representation should
not supply such a nontrivial compact orbit on a noncompact group.
Physical approximants, control of the limiting topology and the
distinction from the sharp P09.2 law remain to be established.
