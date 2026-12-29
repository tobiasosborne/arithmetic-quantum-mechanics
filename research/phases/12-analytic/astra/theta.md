# Does finite Fourier gluing pass the pulse test?

## Contract · P12.6 v1 · Proposed

GPT-6.3 Astra, 2026-12-29. Implements G of `P12.analytic@1`
for the ordinary and primitive Dirichlet comparisons. Local proofs
[P12.1](local.md) at `598a78c`, ⟨1⟩1–8,
[P12.5](gluing.md) at `5697d58`, ⟨1⟩1–9.
The output is exactly its centered G input to
[P12.2](response.md) at `7cc7d8b` and
[P12.3](clock.md) at `6ee8c2b`.
No RH, completed formula or Poisson summation theorem is imported.

**Place and matching hypotheses.** The operational supplier must
identify the rational lattice with its residue refinements, the
real Gaussian at the marked scale, $\exp(2\pi i ab/q)$ on oriented
residues, and the same integer in the global and finite comparisons.
The multiplicative channel is a unitary character of the units mod
$q$ extended by zero to nonunits. One may supply its return on the
generators and relations, or a full finite multiplication action
and a marked simultaneous eigenline. Here $q\ge1$ is the **minimal**
conductor, $e\in\{0,1\}$ is determined by
$\chi(-1)=(-1)^e$. At $q=1$ the convention is $\chi(n)=1$ even
at zero. A P09 or P11 application would have to exhibit these
data with the same orientations. No anonymous reconstruction or
unmarked choice of character is asserted.

## Result and proof · P12.6

**Inputs.** The preceding comparisons and no boundary data. Put
$B_p=\chi(p)p^{-1/2}$ at every rational prime, with zero factors
omitted, $\ell_p=\log p$ and $(\lambda,b)=(1,\tfrac12+e)$.

**Output.** The pulse test recovers $Q=q$, $P=1$ for $q>1$ and
$P(z)=z^2-1/4$ for $q=1$. The minimal return on the right is
$$
 X_\chi(z)=e^{(\log q)z/2}P(z)\Gamma_\mathbb R(\tfrac12+e+z)
       \sum_{n\ge1}\chi(n)n^{-1/2-z}.
$$
Its reflection phase is $(-i)^e q^{-1/2}
\sum_{a\bmod q}\chi(a)e^{2\pi i a/q}$. For the trivial conductor,
the centered pulse after subtraction is strictly positive on the
real time axis, so $X_1(x)>0$ at every real control $x$. This
last fact will suffice for a real mean test. It gives no statement
yet at a nonreal control.

**⟨1⟩1.** The right bounds hold for $c_0>1/2$, and the raw sum is
$$
 K_\chi(t)=2 e^{(1/2+e)t}
        \sum_{n\ge1}\chi(n)n^e e^{-\pi n^2 e^{2t}} .
$$

**Proof.** Bound the prime sum at $c_0$ by
$\sum_{n\ge2} n^{-1/2-c_0}<\infty$ by integral comparison. Each
ratio is strictly less than one. Unique factorization identifies
the finite paths in P12.5 with positive integers of length $\log n$
and coefficient $\chi(n)n^{-1/2}$, allowing zero coefficients.
Substitute the translated real pulse of P12.5. The same absolutely
convergent expansion on the right gives the displayed series symbol.

**⟨1⟩2.** With $\tau=\sum_{a\bmod q}\chi(a)e^{2\pi i a/q}$ the
unitary finite Fourier comparison is
$$
 \sum_{a\bmod q}\chi(a)e^{2\pi i am/q}=\bar\chi(m)\tau,\qquad
 |\tau|=\sqrt q .
$$

**Proof.** The case $q=1$ is immediate. Suppose $q>1$.

> **⟨2⟩1.** The first equality holds at each unit $m$.
>
> **Proof.** Change variables $a\mapsto am$ in the sum.
>
> **⟨2⟩2.** At a nonunit $m$ the sum vanishes.
>
> **Proof.** With $d=q/\gcd(q,m)<q$ the additive phase only sees
> $a\bmod d$. Reduction from units modulo $q$ onto units modulo $d$
> is onto. Indeed a representative prime to $d$ can be adjusted
> by a multiple of $d$ to be 1 modulo each prime dividing $q$ but
> not $d$, by the elementary Chinese remainder construction.
> If $\chi$ were trivial on the kernel of that reduction it would
> factor through the smaller modulus on units. Primitivity therefore
> gives a unit $u=1\bmod d$ with $\chi(u)\ne1$. Multiplication by
> $u$ preserves the phase and multiplies the sum by $\chi(u)$.
>
> **⟨2⟩3.** The absolute value of $\tau$ is $\sqrt q$.
>
> **Proof.** Sum the squared absolute values in the first equality
> over $m$. The geometric sum over $m$ kills unequal residues,
> giving $q\sum|\chi|^2=|\tau|^2\sum|\chi|^2$ and $\chi(1)=1$.
>
> **⟨2⟩QED.** The three steps justify the normalized Fourier phase
> without reading any global zero.

**⟨1⟩3.** For $f_e(u)=u^e e^{-\pi u^2}$ and $h>0$ the arithmetic
progression comparison is
$$
 \sum_{n\equiv a\bmod q} f_e(hn)=
 \frac{(-i)^e}{qh}\sum_{m\in\mathbb Z}
       e^{2\pi i ma/q} f_e(m/(qh)).
$$

**Proof.** Use real Lebesgue measure and the transform with kernel
$e^{-2\pi i u\xi}$.

> **⟨2⟩1.** The transform of $f_e$ is $(-i)^e f_e$.
>
> **Proof.** At parity zero use the Gaussian integration in P12.1
> ⟨1⟩4, rescaled so its value at zero is 1. Differentiating in
> $\xi$ and dividing by $-2\pi i$ gives parity one.
>
> **⟨2⟩2.** The $q$-periodic function
> $\sum_k f_e(h(x+kq))$ has Fourier coefficients
> $(-i)^e f_e(m/(qh))/(qh)$.
>
> **Proof.** The series and every derivative converge uniformly on
> a period by Gaussian decay. Unfold the integral on $[0,q]$ and
> apply ⟨2⟩1.
>
> **⟨2⟩3.** The coefficient series equals that periodic function.
>
> **Proof.** It converges absolutely by Gaussian decay. The continuous
> difference has zero coefficients. Its convolution with
> $n^{-1}|\sum_{j=0}^{n-1}e^{2\pi i j x/q}|^2$ against $dx/q$
> vanishes since this kernel has finite Fourier support. The kernels
> are nonnegative, have integral one by orthogonality and tend
> uniformly to zero away from the zero residue by the geometric
> series formula. Uniform continuity implies convergence of the
> convolutions to the difference.
>
> **⟨2⟩QED.** Evaluate at $x=a$. This proves the progression formula
> including its measure factor.

**⟨1⟩4.** For $a=\frac12\log q$ and $\omega=(-i)^e\tau/\sqrt q$,
$$
 D_\chi(t):=K_\chi(t-a)+1_{q=1}e^{t/2}
   =\omega\,\overline{D_\chi(-t)} .
$$

**Proof.** The parity condition pairs $n$ and $-n$, and the zero
term is present only for $q=1$. Thus
$D_\chi(t)=q^{-1/4}e^{t/2}\sum_{n\in\mathbb Z}
\chi(n) f_e(n e^t/\sqrt q)$.
Apply ⟨1⟩3 with $h=e^t/\sqrt q$ on each residue and then ⟨1⟩2.
The new argument is $m e^{-t}/\sqrt q$, and the prefactor becomes
$\omega q^{-1/4}e^{-t/2}$. The pulse $f_e$ is real.

**⟨1⟩5.** The minimal boundary polynomial is exactly the one stated
and the recovered displacement equals $a$.

**Proof.** For $q>1$ the right tail in P12.5 ⟨1⟩2 and ⟨1⟩4 give
rapid decay against every exponential on the left as well, including
derivatives. Thus $1\in\mathcal I$. For $q=1$ the identity is
$K_1(t)=K_1(-t)+e^{-t/2}-e^{t/2}$. At $-\infty$ the first term
is rapidly decreasing with all derivatives. The remaining two
terms require $D(1/2)=D(-1/2)=0$ for an annihilator $D$, since
the growing term must vanish first and the other fails the bound
with $d=1$. Their product polynomial $P$ suffices. The resulting
$(\partial_t^2-1/4)K_1$ is even by the same identity. In either
case the translated cleared pulse has even squared modulus,
so its centered first moment is zero. Nonvanishing and uniqueness
follow from P12.5 ⟨1⟩3–4,7.

**⟨1⟩6.** The cleared rational pulse is positive everywhere.

**Proof.** For $t\ge0$ each term of $K_1$ in ⟨1⟩1 is positive.
Applying $\partial_t^2-1/4$ multiplies that term by
$4u^2-6u$ with $u=\pi n^2 e^{2t}\ge\pi>3/2$. This is strictly
positive. Derivative convergence holds by P12.5 ⟨1⟩2. Reflect
by ⟨1⟩5 for $t<0$. Integrating against the strictly positive
$e^{xt}$ gives $X_1(x)>0$.

**⟨1⟩QED.** The overlap test of P12.5 follows from ⟨1⟩2,4,5.
Its ⟨1⟩3–4 give the required symbol and entire G return. Step
⟨1⟩6 supplies the additional real-control test. P12.2 and P12.3
therefore apply with all hypotheses checked on these data.

## Laws and boundaries

Conjugating the character conjugates the pulse and maps $z$ to
$\bar z$ in the transform with output conjugation. The phase also
conjugates, since changing the sign in the finite sum contributes
$\chi(-1)=(-1)^e$. Two reversals compose to the identity.
Changing finite lifts without changing their residues preserves
the readings. Applying the normalized positive-phase Fourier matrix
twice reverses the residue, by the geometric sum in ⟨1⟩2.
The real transform squared reverses $u$ on $f_e$ by ⟨1⟩3.
The two parity signs cancel in the gluing. A reversal of only one
orientation can change that phase. P12.5 also specifies how successive
changes of scale origin compose.

**Obstruction.** Inflating a primitive character to a larger modulus
and declaring it zero on all new nonunits may remove factors. The
kernel step ⟨1⟩2 / ⟨2⟩2 then fails for a modulus of descent.
This calculation proves G for the minimal conductor law. Restoring
or accounting for omitted factors is a separate comparison. Even
the positive pulse in ⟨1⟩6 proves only the absence of real zeros.
Gain at complex controls still has to be excluded.
