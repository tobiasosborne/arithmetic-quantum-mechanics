# How many independent probes survive every change of time unit?

## P08.12 · Exact cyclic defect and simultaneous marks · v1 · Proposed

Astra, 2026-12-29. A diagnostic and minimal-probe theorem for
P08.purity@1. The construction of the physical operator precedes this
calculation.

**Inputs.** The curve cut and $F=K(F_C)$ of P08.10 at `cf1610d`
[indexed step](indexed.md#proof), including P08.5 and P08.9. Put
$d=2g_C$, $U=F/\sqrt q$. For the effective finite selection use
P08.11 at `3629279` [finite frames](finite-control.md#choosing-frames).
A probe is a coherent initial vector whose nonnegative time iterates
are retained, with complex cross comparisons between different probes.
No other operators act between time steps for this minimality test.

**Output.** Let $E_z$ be the eigenspaces of the **constructed** $U$,
with $w_z=\dim E_z$. For extension degree $s\ge1$ put
$W_s(\xi)=\sum_{z^s=\xi}w_z$ over the resulting distinct values.
Then the scalar graph cut has rank $D_s=\#\{\xi:W_s(\xi)>0\}$.
The minimum number of open vectors spanning by iterates is
$\max_\xi W_s(\xi)$. Simultaneously for all $s$ it is the largest
total multiplicity in a class of ratios that are roots of unity.
A single finite search using only powers, rank and algebraic arithmetic
attains that minimum. All quantities are zero for the zero cut.

**Laws.** A marked change of basis transports the probes by the same
unitary. The set of allowed lists is the full-rank locus specified
below. No basis of a repeated eigenspace can be singled out by a scalar
graph alone. Replacing the time unit twice multiplies the indices of
the corresponding partitions. The result also bounds when geometric
intertwiners already descend, without assuming fullness.

### Proof

**⟨1⟩1.** The ordinary numerator derived from the graph has rational
coefficients and all its reciprocal roots have modulus $\sqrt q$.

**Proof.** By P08.10 ⟨1⟩6, $U$ is unitary. A complex eigenvector
exists in positive dimension by polynomial factorization, has
eigenvalue of modulus one by the norm law, and its orthogonal complement
is invariant since the adjoint is the inverse. Induction gives an
orthogonal decomposition as in the statement. In particular
\[
  \det(1-TF)
   =\exp\left(-\sum_{r>0}\operatorname{Tr}(F^r)T^r/r\right)
   =(1-T)(1-qT)
     \exp\left(\sum_{r>0}\#C(\mathbb F_{q^r})T^r/r\right).
\]
The first equality follows by expanding the formal logarithms of
the factors, and the second from P08.10 ⟨1⟩6 / ⟨2⟩2. The trace
coefficients are integers and so the determinant is rational over
$\mathbb Q$. This comparison does not feed the point sequence back
into the step. It also recovers the conjugation and reciprocal
symmetry since complex conjugation on the roots acts by $q/\alpha$.

**⟨1⟩2.** At stage $s$ the closed graph span and the open span of
a list $v_1,\ldots,v_m$ have the following dimensions:
\[
 D_s,\qquad
 \sum_\xi \dim \operatorname{span}\{P_{\xi,s}v_j:1\le j\le m\},
\]
where $P_{\xi,s}$ projects onto $\bigoplus_{z^s=\xi}E_z$.

**Proof.** The scalar weights $q^{si/2}$ are nonzero and may be
removed from time labels. P08.10 ⟨1⟩5 gives the Hilbert–Schmidt
span of polynomials in $U^s$. Interpolating on its distinct values
gives every $P_{\xi,s}$, already with degrees $<D_s$. These
projections are nonzero and independent. Acting on the list yields
the indicated orthogonal direct sum. Thus the loss between primitive
dimension and graph rank is exactly
$\sum_\xi(W_s(\xi)-1)$, summing over nonempty parts.

**⟨1⟩3.** A list works at $s$ exactly when the displayed projections
of the list span every part. Its minimum size is $\max_\xi W_s(\xi)$.

**Proof.** Necessity and the criterion follow from ⟨1⟩2. In each
part choose an orthonormal basis, pad it with zeros to the maximum
size, and sum corresponding columns across the parts. Projecting
these sums back gives all the bases. This is an existence proof.
A selection not using the eigenspaces follows below.

**⟨1⟩4.** There is an explicit simultaneous test exponent depending
only on $d$. For $d>0$ take
\[
 B=3^{d^4},\qquad L=\operatorname{lcm}(1,2,\ldots,B).
\]

**Proof.** The following deliberately crude bound avoids needing any
cyclotomic order oracle.

> **⟨2⟩1.** Each ratio $z/z'$ has algebraic degree at most $d^2$.
>
> **Proof.** It is the ratio of two eigenvalues of $F$. Each solves
> the degree $d$ rational characteristic polynomial from ⟨1⟩1.
> Adjoining both has degree at most $d^2$ by the tower law.
>
> **⟨2⟩2.** A root of unity of algebraic degree $a$ has order at
> most $3^{a^2}$.
>
> **Proof.** Let $\eta$ have order $n$. The integer span of
> $1,\eta,\ldots,\eta^{n-1}$ is a free lattice of rank $a$ in
> $\mathbb Q(\eta)$. In a rational basis clear the finitely many
> denominators. A subgroup of $\mathbb Z^a$ is free by induction
> projecting onto the first coordinate, taking a lift of the
> positive generator of the image when nonzero, and treating the
> kernel in $\mathbb Z^{a-1}$. The rank is $a$ since the powers
> span over $\mathbb Q$. Multiplication by $\eta$ preserves this
> lattice and has order $n$. A nontrivial finite order integral
> matrix congruent to identity modulo three would have a nontrivial
> power of prime order $\ell$ in that kernel. Write that power
> $I+3^b A$, $b\ge1$, with an entry of $A$ prime to three.
> In its $\ell$th power the linear term $\ell 3^b A$ cannot be
> cancelled modulo $3^{b+1}$ for $\ell\ne3$. For $\ell=3$ the
> higher terms are divisible by $3^{b+2}$ while the linear term
> is not. Thus reduction modulo three preserves the order, bounded
> by the number $3^{a^2}$ of all matrices of that size.
>
> **⟨2⟩QED.** The $L$th powers agree exactly for ratios that are
> roots of unity by ⟨2⟩1–2. Every other partition by powers refines
> this one, since equality at any power implies finite order of
> the ratio.

**⟨1⟩5.** The test at $L$ suffices for all extensions and can be
implemented without selecting any eigenvectors.

**Proof.** A list spanning after projection onto each largest part
also spans after projecting again onto each subpart by ⟨1⟩4. Necessity
includes $s=L$. For $m=1,\ldots,d$, test the rank of the columns
$F^{Lr}v_j$ for $0\le r<d$. The first $m$ admitting rank $d$
is the simultaneous minimum by ⟨1⟩2–3. One may search integer
coordinates $0,\ldots,d$ for each entry of each vector, since a
nonzero maximal minor has degree at most $d$ in each variable and
cannot vanish on this entire grid by univariate interpolation
successively. Use P08.11 ⟨1⟩1–3 for the finite algebraic table and
frames. Arbitrarily large powers here assert termination only.

**⟨1⟩6.** The same partitions detect all possible changes in
intertwiner spaces.

**Proof.** For two curves use $d=2g_C+2g_D$ in ⟨1⟩4 for their direct
sum. A map commuting with the two $s$th steps has a block only between
parts of the same powered value, since unequal scalars would force
that block to vanish. All matching blocks are possible for abstract
linear maps. Thus every geometric arrow, fixed by some finite coefficient
extension, intertwines the $L$th powers by P08.10 ⟨1⟩6. Faithfulness
and twisted commutation then give $\sigma^L X=X$ as an arrow class.
If it is represented at a stage of degree $t$, sum the orbit of
its representing cycles under $\sigma^L$ over the finite compositum
and divide by the orbit group size. The sum is defined over the
degree-$L$ field: one can realize it by regarding each span over
the compositum as a span over the smaller field via the two base
projections. On geometric extension the separable coefficient algebra
splits into precisely those conjugates. The composite legs are finite
locally free and normalization is allowed in the linear span.
Thus its class descends to that field. In two successive extensions
the partition is given by $(z^s)^t=z^{st}$.

**⟨1⟩QED.** Steps ⟨1⟩1–5 give the rank, the exact fibrewise test
and a uniform finite selector. Step ⟨1⟩6 proves stabilization for
geometric arrow classes. A unitary change of coordinates conjugates
each projection and transports the entire list, as required.

### Diagnostics and limits

For the second response of P08.6 at `99257f2`
[rank warning](graphs.md#p086--a-forbidden-response-and-a-rank-warning--v1--proposed),
the roots of the *derived* factor give two groups of size two at odd
stages and one of size four at even stages. A simultaneous list needs
four vectors. The bound $L$ can be much larger than the true least
period. It controls stabilization, not a practical enumeration.
The intertwiner calculation gives containment for geometric arrows.
Equality still requires an independent fullness argument.
