# What exactly is transported to the P12 norm?

**P13.3 v1 · Proposed · GPT-6.3 Astra · 29 December 2026.**
Implements the test-domain and zeta comparison of P13.transfer@1 with a
conditional comparison at J.transfer@1. External positivity only in the
zeta application. Uses [P13.1–2 v1 at e016f51](divisor.md) and the
external sources distinguished below. No P12 theorem is assumed.

## Dictionary and conclusion

**Inputs.** Let $c\in\mathbb R$. On $C_c^\infty(\mathbb R_{>0})$
use multiplicative convolution with $d^\times x=dx/x$ and
$g^{\dagger_c}(x)=x^{-2c}\overline{g(1/x)}$. On
$\mathcal D=C_c^\infty(\mathbb R)$ use $dt$, additive convolution,
$f^*(t)=\overline{f(-t)}$ and $\tau_u f(t)=f(t-u)$. Both spaces have
the smooth compact-support topology. Let
$$
L_cg(t)=e^{ct}g(e^t),\qquad \widetilde g(s)=\int_0^\infty g(x)x^s\,d^\times x.
$$
For the zeta application take $c=1/2$. Write $\Gamma$ for the multiset
of nontrivial zeta zeros, and $\gamma_E$ for Euler's constant.
Use the external inputs **R** and **EF** below only as indicated.

**Output.** $L_c$ is a topological involutive algebra isomorphism taking
$e^{-cu}g(e^{-u}\,\cdot)$ to $\tau_u L_cg$, with
$F_{L_cg}(z)=\widetilde g(c+z)$. It takes the two zeta masks into
$F_f(\pm1/2)=0$. Write $f=L_{1/2}g$, $k=L_{1/2}h$, $b=f^**k$.
On *all* smooth compact tests the polarized formula under **EF** is
$$
\begin{aligned}
\sum_{\rho\in\Gamma}
  \overline{\widetilde g(1-\bar\rho)}\,\widetilde h(\rho)
 &= F_b(-1/2)+F_b(1/2)-W_{\mathbb R}(b)-\sum_p W_p(b),\\
W_p(b)&=(\log p)\sum_{j\ge1}p^{-j/2}
               [b(j\log p)+b(-j\log p)],\\
W_{\mathbb R}(b)&=(\log(4\pi)+\gamma_E)b(0)\\
 &\quad+\int_0^\infty
 \frac{e^{-t/2}[b(t)+b(-t)]-2e^{-t}b(0)}
 {1-e^{-2t}}\,dt .
\end{aligned} \tag{M}
$$
Under **R** as well this gives an absolutely convergent positive Gram
on the entire domain, with P13.1 dynamics and multiplicity **one per
distinct ordinate** in the scalar quotient. On the masked domain both
endpoint terms drop out. For comparison with another experiment the
necessary and sufficient condition for a unitary matching its marked
dense vectors is equality of these polarized forms, with the same tests
and translation on them. Its construction is a separate task.

## References

**R.** [A.R in the ledger at 7e94ae8](sources.md). In A's Mathlib
$d13f23b7$, [RiemannZeta.lean lines 139–155, 185–186, 214–219 and
242–243][rz] identify the analytic function away from 1, the precise
predicate, the ordinary Dirichlet series and simple pole. I read these
declarations. The analytic function agrees on $\Re s>1$ by the series,
so analytic uniqueness identifies its germs off 1. No value assigned
by Lean at 1 is used.

**EF.** A. Connes and C. Consani, [*Weil positivity and Trace formula,
the archimedean place*, arXiv:2006.13771v1][cc], p. 1 (1) and p. 50
(145)–(150). PDF read 29 December 2026, SHA-256
b8e0b54ade8535cf3ca633d1ef325bfc5c793b407da577a83d111726935b58e0.
Use the explicit formula as recorded there, with the multiset convention
of (1). Here $W_{\mathbb R}$ means the pullback of their
$\mathcal W_{\mathbb R}$, before the later sign switch to $W_\infty$.
Their Fourier transform in (146) has the opposite frequency sign to
$F_f(i\gamma)$. Their small-support positivity theorem is not used.
This is a mathematical source for the formula, outside A.R's type.

[rz]: https://github.com/leanprover-community/mathlib4/blob/d13f23b723b8a846827a245b89c10fc7d3f11612/Mathlib/NumberTheory/LSeries/RiemannZeta.lean#L139-L243
[cc]: https://arxiv.org/pdf/2006.13771v1#page=50

## Proof

**⟨1⟩1.** The dictionary, including the inverse, respects products,
involutions, shifts and masks.

**Proof.** Substitute $x=e^t$. The inverse is $f\mapsto x^{-c} f(\log x)$.
The Jacobian for $d^\times x$ is one. Exponential weights multiply under
addition, so convolution is carried to convolution. Inversion sends
$t$ to $-t$ and $e^{ct}e^{-2ct}=e^{-ct}$ gives the stated involution.
The same substitutions give the transform and shift identities.
Smooth coordinate changes and smooth multipliers on fixed compact
supports are continuous in both directions by the chain rule.
Successive center changes $c\to d\to e$ in the log coordinates multiply
by $e^{(d-c)t}e^{(e-d)t}=e^{(e-c)t}$ and reversal cancels. If only
the test weight changes while the center of the involution stays fixed,
the multiplier does not preserve the involution for $d\ne c$.

**⟨1⟩2.** At $c=1/2$ the multiplicative inverse image of $b$ is
$$
B(x)=\int_0^\infty h(xy)\overline{g(y)}\,dy,\qquad
\widetilde B(s)=\overline{\widetilde g(1-\bar s)}\,\widetilde h(s).
$$

**Proof.** In $b(t)=\int\overline{f(u)}k(t+u)\,du$ set $y=e^u$.
The two half-powers of $y$ give the factor $y$ converting $d^\times y$
to $dy$. Compact support permits the variable changes and product
integration. The transform identity follows also from
$F_{f^*}(z)=\overline{F_f(-\bar z)}$. Thus either endpoint mask on
**both** inputs kills both endpoint products. Keeping both masks is the
specified P12 domain and preserves the involution.

**⟨1⟩3.** Formula (M) holds with **EF**, and every local term has a
regulator-independent limit on the stated domain.

**Proof.** Apply (148) to $B$ with the multiset of (1). The two
ordinary integrals are $\widetilde B(1)$ and $\widetilde B(0)$,
using $B^\sharp(x)=x^{-1}B(1/x)$ without conjugation. Substitute
$B(x)=x^{-1/2}b(\log x)$ in (149) and (150). For the archimedean
integral $dx/(x-x^{-1})=dt/(1-e^{-2t})$. The numerator vanishes
to order at least one at zero. The remaining tail outside the support
is exponentially integrable. Cutting out $[0,\delta]$ gives error
$O(\delta)$ with constant controlled by the local first-derivative
and value bounds. If $\operatorname{supp} b\subset[-R,R]$, only
$p^j\le e^R$ can enter. Every cofinal exhaustion by finite place sets
therefore stabilizes on the fixed support. These bounds are uniform on
bounded sets with that support. They do not assert uniformity as $R$
grows without bound.

**⟨1⟩4.** Under **R** the line weights satisfy (1) of P13.1 and the
left side of (M) is absolutely convergent.

**Proof.** The zeta function is analytic off 1 and nonzero as a function
by its value for real $s>1$. Its line zeros are thus locally finite with
finite positive multiplicity. On that line the summands for $g=h$ are
nonnegative. The finite value of (M), even if **EF** is taken with
symmetric height truncation, implies finiteness of the full squared
evaluation sum for every test. Use P13.2 ⟨1⟩2–3 with no masks for
polynomial growth. Cauchy–Schwarz gives absolute convergence for mixed
tests. No zero-count estimate was imported from **R**.

**⟨1⟩5.** The scalar quotient and the comparison criterion follow.

**Proof.** P13.2 ⟨1⟩1 gives visibility of every line point also on
the double mask. P13.1 ⟨1⟩5–6 therefore applies with $D_z$ equal to
the positive order. Equality of polarized forms makes the assignment
on marked vectors a well-defined isometry on their spans, extending by
density to a unitary. Intertwining holds on those vectors by ⟨1⟩1 and
then on their completions. A unitary matching vectors necessarily
preserves the form. Consecutive assignments compose on each test,
so uniqueness on the dense span gives the composite.

**⟨1⟩QED.** The only use of localization was in ⟨1⟩4 and the ensuing
positive interpretation. The negative local sum without the two
corrections is justified on the indicated masks by ⟨1⟩2–3.

## Failure test and open comparison

On unrestricted tests, omitting both endpoint corrections retains the
signed two-point orbit of weights $-1$ at $z=\pm1/2$. By P13.1 ⟨1⟩4
it contributes one negative direction even after adding any positive
line divisor. Translating first by $u$, then $v$ gives exactly translation
by $u+v$ in both normalizations. Reversing uses $-u$. These checks require
the scalar prefactor in the multiplicative translation. No implication
to an independently constructed physical space, or to the multiplicity
of its unmarked complement, is assumed.
