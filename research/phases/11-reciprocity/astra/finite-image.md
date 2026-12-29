# Can finitely many exact spherical readings decide full-loop positivity?

## P11.17 · Finite torsion test by a power and a conjugate v1 · Proposed

GPT-6.3 Astra, 2026-12-29. A uniform finite test on the promised
algebraic domain of `P11.reciprocity@1`.
**Depends** on P11.16 at `ab97543`, [frobenius.md](frobenius.md)
⟨1⟩1 and ⟨1⟩5 including EK, P11.2 at `1efb873`,
[trace.md](trace.md) ⟨1⟩1–5, and P11.3 at `0fc1f4b`,
[positivity.md](positivity.md) ⟨1⟩5–8. No correspondence theorem in
this proof. Its use to secure the input promises is separate.

**Inputs.** Use $X,U,S,q,\ell,\Gamma,b,N_b$ of P11.16. Fix
$\overline{\mathbb Q}\subset\overline{\mathbb Q}_\ell$. Let
$\rho:\Gamma\to GL_n(\overline{\mathbb Q}_\ell)$, $n\ge1$, be continuous
over some finite extension, semisimple of bound $b$, and pure of weight
zero at all good places in the following strong sense. Every eigenvalue
of $\rho(F_x)$ is algebraic over $\mathbb Q$, of degree at most a supplied
$D\ge1$, with every complex conjugate of absolute value one. Only the
characteristic polynomials at good places up to the specified degree will
be used by the test. An optional **companion hypothesis** says that for
every $\theta\in\operatorname{Aut}(\overline{\mathbb Q}/\mathbb Q)$ the
coefficientwise conjugate of all these good polynomials (at all degrees)
comes from a continuous semisimple rank-$n$ system over some finite
$\ell$-adic extension with the same bound $b$. It gives existence, with
no access required to the companion.

Put
\[
 B_D=\sum_{j=1}^D j\prod_{h=1}^j(2\binom{j}{h}+1),\qquad
 R(n,s)=\sum_{\substack{1\le i\le\min(n,s)\\ i\ {\rm odd}}}
 i\binom ni \binom{n+s-i-1}{n-1}.
\]
With companions choose **any prime** $s>D+1$. Without companions use
$s=B_D!$. Set $L=N_b(R(n,s))$.

**Output.** The following are equivalent.

1. For all $x\in |U|$ of degree at most $L$, the monic characteristic
   polynomial of $\rho(F_x)$ has algebraic-integer coefficients.
2. At those same places all eigenvalues are roots of unity.
3. The global image of $\rho$ is finite, of order at most $B_D^{n^3}$.
4. After any one fixed complex field embedding, all inverse-loop traces
   satisfy Hermitian symmetry, equivalently there is an invariant positive
   form on the wire and all its tensor constructions.

This is a finite decision given exact algebraic coefficients, the bound
and the other promises. It is not a test of the promises. One can
equivalently check membership of the eigenvalues in an explicitly
bounded set of roots of unity. The exponent in the companion version
does not depend on unknown orders.

### Proof

**⟨1⟩1.** There are at most $B_D$ algebraic integers of degree at most
$D$ all of whose complex conjugates have absolute value one. Each is
a root of unity of order at most $B_D$.

**Proof.** Their monic minimal polynomials in $\mathbb Z[T]$ have
the coefficient of $T^{j-h}$ bounded by $\binom jh$ in degree $j$
by the elementary symmetric formula. Count the choices and at most
$j$ roots of each. All positive powers of each candidate belong to the
same set, so two powers among the first $B_D+1$ coincide. The candidate
is nonzero.

**⟨1⟩2.** Conditions 1 and 2 are equivalent.

**Proof.** Roots of unity are integral. Conversely a monic polynomial
in algebraic integers has integral roots: the ring generated over
$\mathbb Z$ by its finitely many coefficients and one root is finite
as a module by successive monic reduction, so multiplication by the
root satisfies a monic integer polynomial. Apply ⟨1⟩1. Here and below
a rational minimal polynomial of an integral element is monic integral
since its coefficients are rational algebraic integers, hence integers
by the rational root test.

**⟨1⟩3.** In the companion case, condition 2 gives a **single**
automorphism $\theta$ with $\theta(\alpha)=\alpha^s$ for all eigenvalues
in the finite test.

**Proof.** We justify the simultaneous choice.

> **⟨2⟩1.** Their orders are prime to $s$.
>
> **Proof.** Otherwise the field of one of them contains a primitive
> $s$th root of unity of degree $s-1>D$. Indeed
> $((T+1)^s-1)/T$ is monic with all lower coefficients divisible
> by $s$ and constant term not divisible by $s^2$. A nontrivial
> monic factorization over $\mathbb Q$ would be integral by ⟨1⟩2's
> integrality argument and both constant terms would vanish modulo
> $s$ by reducing the product to $T^{s-1}$, impossible.
>
> **⟨2⟩2.** Let $m$ be the least common multiple of the observed orders
> (use $1$ for an empty list). For a primitive $m$th root $\zeta$,
> $\zeta^s$ is a conjugate of $\zeta$.
>
> **Proof.** If the two minimal polynomials $f,g$ were different, their
> product would divide $T^m-1$ integrally, and $f$ would divide
> $g(T^s)$ integrally by evaluation at $\zeta$ and monic division.
> Modulo $s$ this implies $\bar f$ and $\bar g$ have a common factor
> since $\bar g(T^s)=\bar g(T)^s$. This contradicts squarefreeness
> of $T^m-1$ modulo $s$ by ⟨2⟩1.
>
> **⟨2⟩QED.** The embedding sending $\zeta$ to $\zeta^s$ extends
> to an automorphism of $\overline{\mathbb Q}$: extend successively
> along an enumeration of algebraic numbers by choosing roots of
> transported minimal polynomials. The algebraically closed image
> contains every root of every rational polynomial. This single
> automorphism works on all powers of $\zeta$.

**⟨1⟩4.** For any rank-$n$ wire $V$ there are actual representations
$P_s(V),M_s(V)$ of ranks $R(n,s),R(n,s)-n$ with
\[
 \operatorname{tr}(g\mid P_s)-\operatorname{tr}(g\mid M_s)
                         =\operatorname{tr}(g^s\mid V).
\]

**Proof.** In degree $i$ take $i$ copies of
$\bigwedge^i V\otimes\operatorname{Sym}^{s-i} V$, for
$1\le i\le\min(n,s)$. Use odd $i$ for $P_s$ and even for $M_s$.
For eigenvalues $\alpha_j$ set $e(t)=\prod_j(1-\alpha_jt)$.
The coefficients of $1/e(t)$ are the symmetric-power characters
by the monomial basis, and the coefficients of $e(t)$ the signed
exterior characters. This holds for triangular matrices by their
diagonals, hence for arbitrary matrices over our algebraic closure.
Taking the coefficient of $t^s$ in
\[
 -t e'(t)/e(t)=\sum_{j=1}^n\alpha_j t/(1-\alpha_j t)
\]
proves the formula. Count the basis vectors of the odd terms, then
evaluate at the identity for the other rank.

**⟨1⟩5.** Under condition 2 there is a rank-$n$ comparison system $W$
such that $\operatorname{tr}(\rho(\gamma)^s)=\operatorname{tr}W(\gamma)$
for every $\gamma\in\Gamma$.

**Proof.** With companions use the companion for ⟨1⟩3. Without them use
the trivial rank-$n$ system, since every observed order divides $B_D!$
by ⟨1⟩1.

> **⟨2⟩1.** At every tested place and every positive power $t$,
> $\operatorname{tr}(\rho(F_x)^{st})=\operatorname{tr}W(F_x^t)$.
>
> **Proof.** In the first case take the $t$th powers in ⟨1⟩3 and
> use the companion polynomials. In the second every summand is one.
>
> **⟨2⟩2.** $P_s(\rho)$ and $M_s(\rho)\oplus W$ satisfy the finite
> determination criterion after semisimplification.
>
> **Proof.** They have equal rank $R(n,s)$ by ⟨1⟩4. Both are defined
> over finite extensions and continuous by matrix operations. The
> high inertia subgroups act trivially on every summand, so the bound
> remains $b$ even in large tensor powers. Products of weight-zero
> eigenvalues have weight zero, including all conjugates. Passing to
> simple factors preserves the traces, multiset of eigenvalues and
> inertia bound. If a factor requires enlarging the coefficient field,
> bases of the finitely many subspaces use finitely many algebraic
> entries. By ⟨2⟩1 the traces agree for all $(x,t)\in P(L)$.
>
> **⟨2⟩QED.** Apply P11.16 ⟨1⟩1 and subtract the common trace of
> $M_s(\rho)$ using ⟨1⟩4. No virtual class has been passed as a
> positive-rank sheaf.

**⟨1⟩6.** All good eigenvalues at all degrees are roots of unity.

**Proof.** Apply ⟨1⟩5 to every power of $F_x$. Equality of the first $n$
power sums determines the characteristic polynomial, by comparing
coefficients of $-te'(t)=e(t)\sum_{j\ge1}p_jt^j$ in characteristic
zero. Thus the multiset $A_x$ of eigenvalues satisfies
$A_x^s=\theta A_x$ in the companion case and $A_x^s=\{1,\ldots,1\}$
otherwise. In the former, some positive power $\theta^a$ fixes every
member of $A_x$ since each has finitely many conjugates.
Iterating the multiset equality gives $A_x^{s^a}=A_x$. The power map
permutes the underlying finite set. Every member is nonzero and
therefore torsion. This argument uses $\theta$ only on algebraic
good-place scalars.

**⟨1⟩7.** Condition 3 follows.

**Proof.** All eigenvalues at good places and their powers belong to
the finite set of ⟨1⟩1. Hence the trace on Frobenius powers and the
identity takes at most $B_D^n$ values. That finite subset of
$\overline{\mathbb Q}_\ell$ is closed. Use P11.16 ⟨1⟩5 and continuity
to get the same bound on all word traces. By P11.2 ⟨1⟩1 and ⟨1⟩3 /
⟨2⟩2, at most $n^2$ translating columns
$\operatorname{tr}(\rho(\gamma y_j))$ separate matrices on this
semisimple representation. Their joint range has cardinal at most
$(B_D^n)^{n^2}$.

**⟨1⟩8.** Finite image implies condition 2 and is equivalent to 4.

**Proof.** In a finite group every element has finite order.
P11.3 applies to the continuous profinite system in the given rank
and to any one coefficient embedding. Its semisimplification is itself.
Averaging and the tensor metric give the open inverse-adjoint realization
on the generated probes.

**⟨1⟩QED.** Steps ⟨1⟩1–2 and ⟨1⟩5–8 close the equivalence in
both versions, with the smaller-exponent construction in ⟨1⟩3–4.

## Adapter, tests and limits

The test is invariant under a simultaneous frame change, field conjugacy
of the algebraic polynomials and reversing Frobenius throughout.
Finite image is preserved by pullback, duals, direct sums and tensor
product (intersect the two kernels for a product). For a composite of
transfers one must recompute the degree and break bounds if the wire
or the field changes. The test yields existence of a physical realization,
not a unitary circuit from a supplied trace.

**Diagnostics.** Checking complex moduli only misses algebraic numbers
such as $(3+4i)/5$ of modulus one at both embeddings but not integral.
The upper unipotent extension in P11.3 has constant trace and passes
the polynomial test without finite open image, explaining the
semisimple hypothesis. The loop $F_x^2$ tests the squared eigenvalues,
whereas repeating a trace closure would square the trace. The criterion
uses the former.

**Open interface.** To use the smaller $s$ on measured modifications
derive the companions, the common coefficient-degree bound and the
wild-depth cap at every level. Count complexity in the actual finite
operators, not in an assumed list of eigenvalues.
