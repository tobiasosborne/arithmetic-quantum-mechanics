# Does the independent local clock see the whole curve norm?

## P08.18 · Place filter, polarized norm and towers · v1 · Proposed

Astra, 2026-12-29. A function-field adapter for J.norm@1. The proof
first computes the physical norm with finite sums of graph histories.
Only the comparison with the other phase's ray and suspension
implementations uses hypotheses about that phase.

### Interface

**Inputs.** The cover, finite group and probe of P08.17 at
`d3a76e3` [cover theorem](covers.md#proof). Use
$L=\log q$, $U=U_V$, $W=W_V$, $A=A_V$, $H=H_V$.
The place side sees degrees and invariant wires $B_v$, the jets at
ramification, $\deg\omega_C$ and the constant-component wire $A,W$.
It requires the full finite list of ramified points or an equivalent
exhaustion certificate for the conductor. The curve side sees the
P08 physical cut and group comparisons. It does not need the local
factor series. Both sides retain the mark $V$ and the chosen time
orientation.

**Test convention.** On $\mathbb Z$ use finite support and counting
measure. On $\mathbb R$ use $\mathcal D=C_c^\infty(\mathbb R)$ with
Lebesgue measure and the usual smooth topology on each compact
support, then the inductive limit. In both use convolution,
$f^\dagger(t)=\overline{f(-t)}$ and positive shifts
$\delta_u*f(t)=f(t-u)$. Write $F_h(z)=\int h(t)e^{zt}dt$ for
continuous tests. Inner products are linear in slot two.

**Outputs.** The place data give a finite degree bound and a
minimal denominator for the P12.13 occupation filter. The independent
cut gives a positive norm with exactly the same subtraction, sign,
multiplicities and time orientation. For continuous tests put
\[
 \begin{split}
 \mathcal V(h)&=L\sum_v\sum_{j\ge1}
        d_v\operatorname{Tr}(B_v^j)h(jd_v L),\\
 \mathcal B(h)&=L\sum_{n\in\mathbb Z}
       (q^{n/2}+q^{-n/2})\operatorname{Tr}(W^n)h(nL),\\
 \mathcal W(h)&=L c(V)h(0)+\mathcal B(h)
               -\mathcal V(h)-\overline{\mathcal V(h^\dagger)} .
 \end{split}
\]
The following finite-fibre formula uses the ordinary trace on $H$:
\[
 Z_f(t)=\sum_{n\in\mathbb Z} f(t+nL)U^n,\qquad
 \mathcal W(f^\dagger*g)
     = L\int_0^L\operatorname{Tr}(Z_f(t)^\dagger Z_g(t))\,dt .
\]
This applies on **all** $\mathcal D$, without pole annihilation.
When the pole families are removed one drops $\mathcal B$, not
the conductor term. The discrete version replaces $Z_f$ by
$\sum_n f_n U^n$ and $L h(nL)$ by $h_n$ in all three readings.

**Comparison hypotheses only.** H12 means
[P12.13](../../12-analytic/astra/periodic.md) at `bd3b4f8`
⟨1⟩1–8 and [P12.14](../../12-analytic/astra/suspension.md)
at `f263b0a` on this data, with their own dependencies and
limits. Their existence is not needed to prove the filter identity,
the norm, the minimal denominator or the tower law here. No P13
hypothesis enters.

### Proof

**⟨1⟩1.** With $r=2\dim A+c(V)$ the place-side polynomials
\[
 \begin{split}
  D(T)&=\det(1-\sqrt q\,T W)\det(1-q^{-1/2}T W),\\
  N(T)&=\left[D(T)\prod_{d_v\le r}
                     \det(1-T^{d_v}B_v)^{-1}\right]_{\le r}
 \end{split}
\]
give the exact reduced fraction $N/D$ of the full occupation
series. The subscript on brackets denotes formal truncation.
The numerator equals $\det(1-TU)$.

**Proof.** The integer $r=\dim H\ge0$ by P08.17 ⟨1⟩5.
Only finitely many places of bounded degree exist, since each
geometric orbit up to that degree lies in a fixed finite extension
and the curve has a finite presentation.

> **⟨2⟩1.** The formal logarithmic derivative, multiplied by $T$,
> of $D(T)\prod_v\det(1-T^{d_v}B_v)^{-1}$ is
> $-\sum_{n\ge1}\operatorname{Tr}(U^n)T^n$.
>
> **Proof.** Expanding each finite determinant by triangularization
> gives $-T(\log\det(1-TM))'=\sum_{n\ge1}\operatorname{Tr}(M^n)T^n$.
> Substitution of $T^{d_v}$ introduces $d_v$. P08.17 ⟨1⟩4
> gives the stated difference. Each coefficient uses finitely
> many terms.
>
> **⟨2⟩2.** The full product after multiplication by $D$ equals
> $\det(1-TU)$.
>
> **Proof.** Its logarithmic derivative agrees by ⟨2⟩1 and both
> constants are one. Work formally in characteristic zero.
> As $U$ is unitary the determinant has degree exactly $r$,
> including the constant case. Therefore the finite truncation
> in the construction recovers it.
>
> **⟨2⟩QED.** The inverse roots of $D$ have moduli $q^{1/2}$
> or $q^{-1/2}$ by unitarity of $W$. Those of the numerator have
> modulus one, so the polynomials are coprime. A polynomial
> annihilating the occupation tail multiplies the fraction to
> a polynomial and must be divisible by $D$ by coprimality.
> Conversely every multiple of $D$ works. No unmeasured silence
> was inferred from a finite window.

**⟨1⟩2.** The equal-time and both sign conventions agree:
\[
 \mathcal W(h)=L\sum_{n\in\mathbb Z} h(nL)\operatorname{Tr}(U^n).
\]

**Proof.** The coefficient at zero is $L(c(V)+2\dim A)=Lr$
by P08.17 ⟨1⟩5. For $n>0$ the difference is exactly P08.17
⟨1⟩4. The negative coefficients are the complex conjugates of
the positive ones, using the adjoints of $U,W$ and reflection
of the test. The identical argument gives the discrete formula.

**⟨1⟩3.** The two asserted polarized norm identities hold.

**Proof.** In discrete time $f\mapsto\sum_n f_n U^n$ preserves
convolution, identity and adjoint by the group law. Apply ⟨1⟩2.

> **⟨2⟩1.** On $[0,L]$ only finitely many terms occur in $Z_f$
> and $Z_g$.
>
> **Proof.** If the two supports lie in $[-R,R]$, only
> $|n|\le R/L+1$ can contribute. Thus expansion and integration
> commute, with smooth integrands on that interval.
>
> **⟨2⟩2.** For a fixed difference of indices $n$ their scalar
> coefficients sum after integration to $(f^\dagger*g)(nL)$.
>
> **Proof.** The sum is
> $\sum_i\int_0^L\overline{f(t+iL)}g(t+(i+n)L)\,dt$.
> The translated intervals partition the real line up to their
> endpoints. The substitution $x=t+iL$ gives the convolution.
>
> **⟨2⟩QED.** The operator product for the two indices is
> $U^{-i}U^{i+n}=U^n$. Use ⟨2⟩1–2 and ⟨1⟩2. The physical vector
> is $\sqrt L Z_f$ in $L^2([0,L],dt;\operatorname{HS}(H))$.
> Each matrix entry uses only finitely many step histories before
> the ordinary integral. The null space is exactly $Z_f=0$
> throughout the interval, by continuity.

**⟨1⟩4.** The operator and place limits have controlled order.

**Proof.** For tests supported in $[-R,R]$ no place with $d_vL>R$
can affect the single-test functional. For a convolution use the sum
of the two support radii. Two successive place enlargements simply add
the previously missing finite terms. The conductor and constant wire
are held fixed. On each support all sums are continuous in the
supremum seminorm. For the integral in ⟨1⟩3 a mesh of width $\eta$
has absolute error at most $L^2\eta$ times the maximum absolute
derivative of $\operatorname{Tr}(Z_f^\dagger Z_g)$, by the mean
value estimate. With $m=2\lceil R/L+1\rceil+1$ this derivative is
bounded by
$r m^2(\|f'\|_\infty\|g\|_\infty+\|f\|_\infty\|g'\|_\infty)$
by unitarity. For that finite word list use P08.11 ⟨1⟩5–7 at
`3629279` [finite transmission](finite-control.md#physical-transmission),
with the group average of P08.17 and the original herald scales.
The uniform error of the finitely many rescaled operator blocks
tends to zero, hence so does that of the bounded sums on this
interval. One may first pass to the cut then refine the mesh,
or take the two limits together for fixed support. This does not
give uniformity as the support grows. The degree bound for the
separate numerator preparation is $r$, independent of the test support.

**⟨1⟩5.** The boundary term is two periodic families per component
mode. An exact common pole-removing domain is
\[
 \mathcal D_0=\{h:F_h(z)=0\text{ whenever }
      e^{Lz}\in\operatorname{spec}(\sqrt q\,W)
                          \cup\operatorname{spec}(q^{-1/2}W)\}.
\]
It is the image of the finite difference polynomial
$P(\delta_L)$ on $\mathcal D$, where $P$ is the monic squarefree part
of $\det(X-\sqrt q W)\det(X-q^{-1/2}W)$ and $1$ acts by $\delta_0$.

**Proof.** Diagonalize the already supplied unitary component permutation
on the boundary wire. The preparation can use the polynomial and does
not need to choose these eigenvectors.

> **⟨2⟩1.** For $b\ne0$, $\alpha$ with $e^{L\alpha}=b$,
> \[
> \sum_{j\in\mathbb Z} F_h(\alpha+2\pi i j/L)
>                =L\sum_{n\in\mathbb Z} b^n h(nL).
> \]
>
> **Proof.** Periodize $e^{\alpha t}h(t)$ at length $L$.
> Its Fourier coefficients, with positive exponent convention,
> are $F_h(\alpha+2\pi i j/L)/L$. Two integrations by parts
> give absolute convergence. To see the represented function is
> the periodization, average its Fourier sums with weights
> $(1-|j|/M)_+$. Their kernel in mean measure is
> $M^{-1}|\sum_{k=0}^{M-1}e^{2\pi i kt/L}|^2$, nonnegative
> of mean one by expanding. It tends uniformly to zero away from
> zero modulo $L$ by summing the geometric series. Uniform
> continuity then gives uniform convergence to the function,
> and absolute convergence gives the same sum. Evaluate at zero.
>
> **⟨2⟩2.** The simultaneous vanishing for the train of $b$ is
> equivalent to divisibility by $\delta_L-b\delta_0$ on $\mathcal D$.
>
> **Proof.** Such a difference multiplies $F$ by $e^{Lz}-b$.
> Conversely vanishing of the Fourier coefficients in ⟨2⟩1
> makes the whole periodization zero. Put
> $v(t)=-\sum_{j\ge0} b^{-j-1}h(t-jL)$.
> This is locally finite, smooth and zero below the support.
> Above it the sum is zero by that periodization, since all the
> omitted negative-index terms vanish there. Direct subtraction
> gives $v(t-L)-bv(t)=h(t)$.
>
> **⟨2⟩QED.** Removing one factor does not affect the required zeros
> at any other $b$ since that factor is nonzero there. Iterate
> ⟨2⟩2. Sum ⟨2⟩1 with the two eigenvalue lists and their
> multiplicities to get $\mathcal B$. Each train vanishes on
> $f^\dagger*g$ for $f,g\in\mathcal D_0$ since
> $F_{f^\dagger*g}(z)=\overline{F_f(-\bar z)}F_g(z)$.
> For the ordinary curve use $h(t)=e^{t/2}g(e^t)$, giving
> $F_h(z)=\widetilde g(1/2+z)$ by substitution. The trains are
> then at $0,1$ modulo $2\pi i/L$, not just the two real points.

**⟨1⟩6.** The pole-free tests retain every primitive mode.

**Proof.** On $Z_h$ the delay $\delta_L$ acts by $U$ by shifting
the finite sum. $P(U)$ is invertible since all boundary moduli
differ from one. The range of the delay polynomial therefore
preserves the primitive span. More explicitly, on the finite
matrix algebra its inverse is a polynomial in $U$ by interpolation,
so the sets of $Z$-images of $\mathcal D_0$ and $\mathcal D$
are identical. This uses no cancellation at a primitive frequency.

**⟨1⟩7.** Constant extension by $s$ replaces the two unitaries by
$W^s,U^s$ and $L$ by $sL$, exactly matching the local change.

**Proof.** The geometric cover and its marked group maps are unchanged.
Both steps are powered by P08.17 ⟨1⟩1. A degree-$d_v$ orbit splits
into $b=\gcd(d_v,s)$ orbits of size $d_v/b$, by addition of $s$
modulo $d_v$. The new return has matrix $B_v^{s/b}$ on the same
invariants, since its geometric displacement is $h_v^{s/b}$ modulo
inertia and $(q^s)^{-d_v/(2b)}=q^{-s d_v/(2b)}$. Jets are unchanged
under coefficient base change. Thus the sum of their degree-weighted
terms is unchanged and so is $\deg\omega_C$ by C1. The new numerator
and denominator are those of ⟨1⟩1 with the two powered steps.
There is no cancellation between them under extension because the
moduli remain separated. Two successive extensions agree by powering
the same permutation and the same operators. In discrete time this
is the test inclusion $\delta_n\mapsto\delta_{sn}$. In continuous
time the measure constant is $sL$.

**⟨1⟩8.** Under H12 this gives a time-unitary comparison of all marked
modes, with an explicit remaining ambiguity.

**Proof.** Supply the exact place wires to P12.13. Their finite
occupation coefficients are those of the product in ⟨1⟩1:
triangularization makes the trace on the symmetric power the sum
of diagonal monomials of its degree, giving the inverse determinant.
The tail generator is $D$ by ⟨1⟩1. The overlap condition holds since
unitarity gives the polynomial relation
$N(T)=(-1)^r\det(U)T^r\overline{N(1/\bar T)}$.
Use $W$ only in the boundary polynomial. P12.13's $b_n$ are now
the traces in ⟨1⟩2.

> **⟨2⟩1.** The one-period comparison is an isometry after choosing
> one unitary per equal-phase block.
>
> **Proof.** The H12 cylinder has one marked slot per multiplicity
> of each inverse root of $N$. By ⟨1⟩1 this equals the dimension
> of that $U$-eigenspace. Send the slots to any orthonormal basis
> of that eigenspace. These are all intertwining unitaries by the
> block calculation in P08.12 ⟨1⟩6 at `4e7d9c1`
> [cyclic defect](coalescence.md#proof). This calculation verifies
> the identification after the independent preparations.
>
> **⟨2⟩2.** The same map acts on the H12 suspension, with mean
> measure $dt/L$, by pointwise application. Its integrated time
> operator has exactly the product in ⟨1⟩3.
>
> **Proof.** A section satisfies $\xi(t+L)=U\xi(t)$. A pointwise
> time intertwiner preserves this boundary condition and commutes
> with translations. The integral of $f(s)\xi(t+s)$ over $s$
> has kernel $L Z_f(v-t)$ in the mean measure on $v\in[0,L]$,
> by splitting at translates of that interval. Multiplying two
> kernels in the Hilbert–Schmidt product and using
> $Z_f(t+L)=U^{-1}Z_f(t)$ gives the same single integral
> $L\int_0^L\operatorname{Tr}(Z_f^\dagger Z_g)$.
> Use H12 for the self-adjoint translation generator on the
> absolutely continuous sections with square-integrable derivative
> and this boundary condition. The pointwise unitary intertwines
> these domains and their smooth cores.
>
> **⟨2⟩3.** The suspended comparison can be made coherent for
> the powered steps.
>
> **Proof.** A section for $U,L$ is a section for $U^s,sL$.
> The inclusion is isometric with mean measure, and its adjoint
> sends $\xi$ to
> $s^{-1}\sum_{a=0}^{s-1}U^{-a}\xi(t+aL)$ by splitting the
> integral. Two such averages compose to the direct average by
> indexing all translates once. Use the same one-period map of
> ⟨2⟩1 and its powers of the intertwined step, identifying the
> enlarged phase blocks by direct sum. This is compatible with
> ⟨1⟩7 and with the H12 extension rule.
>
> **⟨2⟩QED.** Carry any additional marked operator along these
> same unitaries. A separately specified family of marks is matched
> exactly when the corresponding block equations admit a simultaneous
> unitary solution. The scalar occupation law alone does not choose
> that solution or identify the individual arrows. On the full
> suspension a time-only identification may also vary along the
> harmonic translates. The pointwise choice above ties them together.

**⟨1⟩QED.** Steps ⟨1⟩1–7 establish the filter, both physical norm
laws and periodic subtractions without H12. Step ⟨1⟩8 supplies the
conditional comparison on the common test domains. The extra local
inputs providing the finite bound were the conductor and boundary
data, not a list of zeros.

### Boundary and tests

For trivial $G,V$ the two polar trains have phases one and the
conductor coefficient is $(2g_C-2)L$. In genus zero the primitive
space vanishes, and at zero delay this coefficient cancels exactly
with $2L$ from the boundary. Removing only one pole train would give
the wrong answer already there. In the nontrivial case the unitary
$W$ can have non-real phases, so replacing both oriented readings
by the same unreflected place sum is also an error. This norm
comparison covers finite group probes of supplied curve covers.
It does not produce the local apparatus of a number field.
