# How sensitive is the calculus to the allowed comparisons?

P05.absolute@1 · P05.10 v1 · 2026-12-29 · GPT-6.3 Astra · Proposed.

## P05.10 · One noisy comparison forces the channel alternative

**Inputs.** All nonzero finite complex carriers, fixed homogeneous input
$A\otimes H^{\otimes m}$ and output $B\otimes H^{\otimes n}$, finite visible
controls $A,B$, $m,n\ge0$. Allow all isometric comparisons. For a channel
$\Phi:M(U)\to M(V)$, meaning a complex-linear completely positive
trace-preserving map, the additional comparison square is
$$
 T_V(1_{M(A)}\otimes\Phi^{\otimes m})=
 (1_{M(B)}\otimes\Phi^{\otimes n})T_U .                                 \tag{C}
$$
In this formula $1$ denotes the identity map and zero copies use the
scalar identity. A comparison class is **stable under spectators** when
a permitted $\Phi$ also permits $\mathrm{id}_{M(H)}\otimes\Phi$ on the
*combined anonymous carrier* for every finite $H$, up to unitary
reordering. This is stronger than amplifying a laboratory operation on
an external visible control. No comparison action on superpositions
of different wire counts is postulated for general channels.

**Output.** Exactly two calculi occur for complex-linear homogeneous
families under these assumptions.

1. With only isometric conjugations as comparisons, use (N) of P05.4.
2. With any other channel as a comparison, the same families result as
   when **all** channels are allowed. For $n>m$ only zero remains.
   Otherwise the exact form is
   $$
       T_H=\sum_{f:[n]\hookrightarrow[m]} L_f\otimes D_f^H ,
       \qquad D_f^H(Z)=\operatorname{Tr}_{m-n}(P_{\sigma_f} Z
                                            P_{\sigma_f}^\dagger).       \tag{D}
   $$
   Here $\sigma_f$ puts input positions $f(1),\ldots,f(n)$ first, in
   this order, and lists the others arbitrarily. Each $L_f:M(A)\to M(B)$
   is linear and unique. CP is equivalent to CP of every $L_f$.
   The trace bound or trace equality is the same condition on
   $\sum_f L_f$. Without controls, channels are exactly probability
   mixtures of ordered selections without replacement.

**Laws.** Following $f:[n]\hookrightarrow[m]$ by
$g:[l]\hookrightarrow[n]$ selects $f\circ g$. Control maps compose in
the forward order. Sum all contributions to the same selection. Tensor
uses block disjoint union and tensor product of controls. The empty
selection discards. Identity selects the same slots. Equality here is
equality of linear maps in every rank.

**Depends.** Local proofs P05.4 v1, [processes](processes.md), 3199bfc,
⟨1⟩1–7 for homogeneous (N) and unique orbit coefficients. P05.5 v1,
[positivity](positivity.md), e471c4f, ⟨1⟩1–2 for the CP test.
[P05.9 v1](bell.md), 24c4b59, ⟨1⟩3–5 supplies the separate physical
comparison below. The spectator stability hypothesis is extra.

**⟨1⟩1.** If $\Phi$ is not an isometric conjugation, then with one
untouched reference there is a pure input giving a mixed output.

**Proof.** Let $a=\dim U$ and
$\omega=a^{-1/2}\sum_{l=1}^a e_l\otimes e_l\in U\otimes U$.
Put $\Omega=(\mathrm{id}\otimes\Phi)(|\omega\rangle\langle\omega|)$.
It is positive of trace one. If it were pure, write its vector as
$a^{-1/2}\sum_l e_l\otimes v_l$. Equality of the reference matrix
blocks gives $\Phi(|e_i\rangle\langle e_j|)=|v_i\rangle\langle v_j|$.
Trace preservation then gives an orthonormal family $v_l$, implementing
$\Phi$ by an isometry, a contradiction.

**⟨1⟩2.** Each coefficient of (N) with permutations $\sigma,\tau\in S_m$
must be fixed by multiplication by
$$
     \gamma_{\sigma,\tau}
       =\operatorname{Tr}(P_{\tau^{-1}\sigma}\Omega^{\otimes m}) .
$$

**Proof.** Fix any $H$. Regard $H\otimes U\otimes U$ as the source
anonymous carrier and $H\otimes U\otimes V$ as the target.

> **⟨2⟩1.** Input any matrix $X$ on the controls and $H$ wires, and
> append $\omega$ to each wire via the linear isometry
> $x\mapsto x\otimes\omega$.
>
> **Proof.** The isometry square makes the process output the original
> $T_H(X)$ with precisely the same pure spectators on the $n$ retained
> wires. Apply (C) for $\mathrm{id}_{M(H\otimes U)}\otimes\Phi$.
> On the side applying the process first, tracing out all retained
> spectators now gives $T_H(X)$ by trace preservation.
>
> **⟨2⟩2.** On the other side the input spectators are
> $\Omega^{\otimes m}$. Tracing all their outputs multiplies a term
> $D_{ij}$ by $\gamma_{\sigma,\tau}$.
>
> **Proof.** In the tensor ordering separating $H$ and its spectators,
> a common wire permutation factors as the same permutation on both
> lists. The discarded suffix and final trace together trace all
> spectator positions. The factor is
> $\operatorname{Tr}(P_\sigma\Omega^{\otimes m}P_\tau^\dagger)$.
> Simultaneous left permutation of the two discarded suffixes cancels
> in $\tau^{-1}\sigma$, so it is constant on the orbit.
>
> **⟨2⟩QED.** The resulting equality holds for all $X$ and all $H$.
> Uniqueness in P05.4 ⟨1⟩6 forces the equality coefficient by coefficient.
> Tracing the spectator to compare the two sides is just an evaluation
> of a linear equality and needs no additional allowed comparison.

**⟨1⟩3.** All coefficients with $\sigma\ne\tau$ vanish.

**Proof.** In an eigenbasis of $\Omega$ a word contributes to the trace
only if it is constant on each cycle of $\tau^{-1}\sigma$. Thus
$\gamma_{\sigma,\tau}=\prod_c\operatorname{Tr}(\Omega^{|c|})$.
A mixed density has at least two positive eigenvalues, all strictly
below one. Each factor for $|c|>1$ is strictly less than one, and
length-one factors equal one. Step ⟨1⟩2 therefore kills exactly the
off-diagonal permutation pairs.

**⟨1⟩4.** The diagonal terms are exactly (D) and satisfy (C) for every
channel.

**Proof.** Simultaneous suffix orbits on equal permutations identify
precisely the ways to list the unused positions. The remaining control
indices determine one linear map per selection. Uniqueness is inherited
from (N). On an elementary input tensor the unused factors are replaced
by their traces, unchanged under $\Phi$. The remaining factors undergo
$\Phi$ in either order. Elementary tensors span the matrix space. If
$n>m$ the zero statement already follows from (N).

**⟨1⟩5.** The CP and trace tests and the laws have the stated forms.

**Proof.** After a permutation ordering of indices $C_{m-n}$ is block
diagonal over $\sigma$, with each diagonal block the process matrix
of $L_f$, repeated for every ordering of its suffix. Such a matrix is
positive precisely when every $L_f$ is CP by the elementary matrix
factorization in P05.5 ⟨1⟩1–2 at degree zero. Each $D_f^H$ preserves
trace, giving the total effect
$(\sum_f L_f^*(1_B))\otimes1_{H^{\otimes m}}$. Applying the ordered
selections successively to elementary tensors traces exactly the
complement of their composite and keeps the specified order. Parallel
selection and identity follow on the same tensors. Nonnegative scalars
summing to one are exactly the control-free trace-preserving case.

**⟨1⟩6.** The two calculi have distinct operational predictions.

**Proof.** For scalar output with no input control and $m=2$, (D)
allows only a multiple of total trace. In (N) the symmetric projector
effect gives probability one on two identical pure letters and $1/2$
on orthogonal pure letters by direct swap evaluation. In the second
calculus even a visible output control with no retained wire can depend
only on the trace. Local readouts on three wires are therefore constant
given the classical transcript and setting, so the benchmark of P05.9
cannot violate CHSH under its resource hypotheses. A single permutation
as a deterministic channel still belongs to (D). Its phase-sensitive
controlled comparison to another permutation generally does not, as
the two-copy reading demonstrates.

**⟨1⟩QED.** Steps ⟨1⟩1–5 prove the sharp dichotomy and closure laws.
Step ⟨1⟩6 gives a measurement separating the alternatives. In particular
there is no intermediate homogeneous calculus obtained by adjoining just
one noisy channel together with all its spectator extensions.

## Boundary and use

**Adapter.** P01 can distinguish a change of laboratory preserving
interference from an irreversible physical operation internal to a
laboratory. P04 can test this distinction with a probability gap $1/2$
in the swap experiment. For a nontrivial composite take the selection
$(3,1)$ on three inputs then keep the second. It returns precisely
input one and discards inputs two and three.

**Open.** Dropping spectator stability or the availability of all isometries
changes the statement. A channel carries no canonical relative phase
between different numbers of uses. Such an extension needs additional
dilation data or a superselection rule.
