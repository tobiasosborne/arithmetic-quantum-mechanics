# How well can one physical recovery handle different sections?

**Proposed · P02.rings@1 · v1.** This is a quantitative obstruction for
arbitrary recovery channels, including ones unconstrained away from the
section carriers. All costs in this note allow calibrated control.
A shared program means one state independent of the unknown input.
Different contracts apply to a memory that is entangled with the input
or to the witnesses of an open correspondence.

## Results and proofs

### P02.14 · Exact heralding and minimum program size

**Inputs.** A finite nonempty family of isometries
$J_i:H\to K$ between finite nonzero complex Hilbert spaces.
Seek a common successful completely positive trace-nonincreasing
operation $\mathcal R$ with
$\mathcal R(J_i\rho J_i^*)=p_i\rho$ for all states.
For the ring specialization take a retraction $p:S\to R$ with
distinct unital sections $s_i:R\to S$,
$X=R^2$, $Y=S^2$, $\pi=p^2$, $\sigma_i=s_i^2$ and
$J_i|x\rangle=|\sigma_i x\rangle$. These are the coherent section
isometries of P02.10. Define
\[
           n_x=|\{\sigma_i x:i\}|,\qquad n=\max_{x\in X}n_x .
\]

**Output.** The general necessary and sufficient test is existence of a
positive scalar matrix $G$ with diagonal $p_i$ and
\[
                    [J_i^*J_j]_{ij}\ \ge\ G\otimes I_H .          \tag{16}
\]
A deterministic recovery exists exactly when every $J_i^*J_j$ is
scalar. For ring sections all success probabilities must be equal
and the largest is $1/n$. Two different sections preclude a common
deterministic recovery even with arbitrary discarded environment.
If the section selector can transmit an independent program to
the recovery, deterministic recovery of $m$ distinct sections requires
and suffices to have a program of dimension $m$, even allowing mixed
programs. A classical orthogonal label attains this bound.

**Depends.** Local P02.7 ⟨1⟩2–3 at
f10cf813b2b2a712f3897ddbefe1388f64f3c0dc for finite contraction
dilations. P02.10 ⟨1⟩2–3 at
0cfa29ae2bc6b47b0d5292ef0cb8222f98599954 for the section convention.
No constraint of the record-channel form is imposed on the recovery.

**⟨1⟩1.** Criterion (16) is exact.

**Proof.** Use a successful dilation $W:K\to H\otimes E$ with
$W^*W\le I$.

> **⟨2⟩1.** For each $i$, $WJ_i\xi=\xi\otimes\eta_i$ with one
> vector $\eta_i$ of squared norm $p_i$.
>
> **Proof.** The successful operation on the code has a rank-one
> process matrix if $p_i>0$, given by the single operator
> $\sqrt{p_i}I$. By P02.7 ⟨1⟩2 / ⟨2⟩3 all its Kraus operators
> are scalar multiples of the identity. If $p_i=0$ all vanish.
> Stacking them gives the formula.
>
> **⟨2⟩2.** Necessity follows by applying $W$ to
> $\sum_i J_i\xi_i$.
>
> **Proof.** The squared norm cannot increase. By ⟨2⟩1 the two
> quadratic forms being compared are precisely (16) with
> $G_{ij}=\langle\eta_i,\eta_j\rangle$.
>
> **⟨2⟩3.** Conversely (16) defines a successful dilation.
>
> **Proof.** Choose vectors for the Gram matrix $G$. On the span of
> the code spaces send $\sum_iJ_i\xi_i$ to
> $\sum_i\xi_i\otimes\eta_i$. Inequality (16) ensures independence
> of the representation by sending every zero relation to zero,
> and proves contractivity. Extend by zero on the orthogonal
> complement. P02.7 ⟨1⟩3 supplies the failure branch.
>
> **⟨2⟩QED.** The successful and failed outcomes exist exactly as
> asserted.

**⟨1⟩2.** Determinism is equivalent to scalar overlaps.

**Proof.** When every $p_i=1$ the difference in (16) is positive
with zero diagonal, so vanishes. Conversely if all overlaps are
scalar, their scalar matrix is positive with diagonal one by testing
on a fixed unit vector. Step ⟨1⟩1 gives an operation of probability
one on every code. To make it trace preserving elsewhere, direct
the remaining failure to an arbitrary output state. Its probability
vanishes on the codes.

**⟨1⟩3.** The optimal common probability for ring sections is $1/n$.

**Proof.** All sections agree at zero. Thus ⟨1⟩1 / ⟨2⟩1 forces all
$\eta_i$ equal. For any $x$, take one representative from each
of its $n_x$ distinct section outputs and sum their orthogonal
basis vectors. The input to $W$ has squared norm $n_x$. Its output
has squared norm $n_x^2 p_1$. Hence $p_1\le 1/n$. Conversely send
each basis vector $|\sigma_i x\rangle$ to $|x\rangle/\sqrt n$,
and all unused ones to zero. This is well defined since $\pi$
recovers $x$. Distinct output rows have disjoint support and squared
row norms $n_x/n\le1$. This is a contraction and attains equality.

**⟨1⟩4.** Any independent programs allowing deterministic recovery of
distinct sections have mutually orthogonal supports.

**Proof.** Begin with pure programs $v_i$. Apply ⟨1⟩2 to
$\widetilde J_i\xi=J_i\xi\otimes v_i$. Its overlaps are
$\langle v_i,v_j\rangle J_i^*J_j$. For different sections the
last matrix is diagonal, one at the common origin and zero at
some input where they differ. Distinct input indices cannot
have coincident section outputs because $\pi$ recovers the index.
The only way the overlap is scalar is orthogonality of programs.
A mixed program is a positive mixture of orthogonal pure programs.
On any given pure input a convex combination of density matrices
equal to one pure state has every positive-weight term equal to it,
by testing its orthogonal complement. Thus every pure component in
a spectral decomposition must itself work on all inputs. Applying
the preceding argument to these components proves orthogonality of
supports. Conversely $m$ orthogonal labels select $m$ separate
recoveries, each existing by ⟨1⟩2.

**⟨1⟩QED.** Steps ⟨1⟩1–4 give the exact general criterion, sharp
specialization and memory cost. Exactness includes arbitrary reference
systems since the resulting maps agree on matrix units.
### P02.15 · Optimal deterministic approximation by a finite Gram test

**Inputs.** The ring-section specialization of P02.14, or any finite
sets with a common retraction $\pi:Y\to X$ and sections $\sigma_i$.
Use arbitrary deterministic recovery channels $\Phi:M_Y\to M_X$,
without a selector or input-correlated memory. Define the error
\[
 \delta(\Phi)=\max_i\sup_{Z,\rho}
 \tfrac12\left\|\big((\Phi\circ\operatorname{Ad}_{J_i}-\operatorname{id})\otimes
                                      \operatorname{id}_Z\big)(\rho)\right\|_1 ,
\]
where $Z$ is any finite reference and $\rho$ any joint density matrix.
Here $\operatorname{Ad}_{J}(\rho)=J\rho J^*$. Let $s_*$ be the largest
$s\ge0$ for which a **real** Gram matrix exists on vectors
$u_y$ and $v_i$, all unit, with
\[
 \langle u_y,u_{y'}\rangle=0
       \quad(y\ne y',\ \pi y=\pi y'),\qquad
 \langle v_i,u_{\sigma_i x}\rangle\ge s
       \quad(i,\ x\in X).                                        \tag{17}
\]
This is a finite positive semidefinite matrix test with a linear
objective, with no reference dimension in its variables.

**Output.** The exact optimum is
$\min_\Phi\delta(\Phi)=1-s_*^2$. A record channel of P02.12 for
$\pi$ attains it. For any two different ring sections the value is
\[
                              \frac{1-1/\sqrt2}{2}.
\]
Thus approximate deterministic realization of both split identities
has a fixed gap independent of ring size. The Gram optimum is a
mathematical formula. No exact floating-point solver is assumed.

**Depends.** P02.14 above for the isometries. P02.12 ⟨1⟩3 at
9229e753ffa6f74fa66706ad3f69a43635a75f10 for record channels, used
with the arbitrary set map $\pi$, since its proof only uses finite
fibres. P02.7 at the above pin supplies a dilation of any competitor.

**⟨1⟩1.** Given any competitor there is a record channel of no larger
error.

**Proof.** We reduce the worst-case error to finite matrices.

> **⟨2⟩1.** Let $V$ dilate the arbitrary channel. The vectors
> $a_y=(\langle\pi y|\otimes I)V|y\rangle$ can be enlarged to unit
> vectors $u_y$ orthonormal within each fibre, leaving cross-fibre
> inner products unchanged.
>
> **Proof.** On a fixed fibre these vectors are the columns of a
> contraction, the restriction of $V$ followed by projection. Add
> vectors with the missing Gram matrix, positive by contraction,
> in a fresh summand private to this fibre. Do this for every fibre.
>
> **⟨2⟩2.** For every section $i$ and probability vector $p$ on $X$,
> the error of the original competitor is at least the largest
> eigenvalue of
> \[
>      B_i(p)=D_p(\mathbf1\mathbf1^*-C_i)D_p,\quad
>      D_p=\operatorname{diag}(\sqrt{p_x}),\quad
>      (C_i)_{xz}=\langle u_{\sigma_i z},u_{\sigma_i x}\rangle .
> \]
>
> **Proof.** Use input $\sum_x\sqrt{p_x}|x,x\rangle$ with a reference.
> The ideal state minus actual state is traceless Hermitian.
> Half its trace norm is the sum of its positive eigenvalues, hence
> bounds every unit vector expectation. Compress to the span of
> $|x,x\rangle$. The compressed difference is the displayed matrix
> with $a$ in place of $u$. Replacing $a$ by $u$ only subtracts a
> nonnegative diagonal because distinct section indices lie in
> distinct fibres of $\pi$. Thus the bound holds.
>
> **⟨2⟩3.** The record channel with vectors $u_y$ has error exactly
> $\max_{i,p}\lambda_{\max}(B_i(p))$.
>
> **Proof.** By convexity it suffices to consider pure joint inputs.
> Write one as $\sum_x\sqrt{p_x}|x\rangle|r_x\rangle$ with unit
> reference vectors, arbitrary at zero weights. The vectors
> $|x\rangle|r_x\rangle$ are orthonormal due to the first register.
> The full difference is $B_i(p)$ on their span and zero outside.
> The difference has trace zero and at most one positive eigenvalue,
> since it subtracts a positive matrix from a rank-one matrix.
> Hence half its trace norm equals the largest eigenvalue, including
> at zero. Every $p$ is attainable.
>
> **⟨2⟩QED.** Apply P02.12 to ⟨2⟩1. The equality for this channel
> in ⟨2⟩3 and the bound in ⟨2⟩2 prove the reduction.

**⟨1⟩2.** One can take real Gram data. For those data the error on a
section is
\[
            1-\min_{\substack{p_x\ge0\\\sum p_x=1}}
                          \left\|\sum_x p_x u_{\sigma_i x}\right\|^2 .
                                                                    \tag{18}
\]

**Proof.** The conjugate Gram is feasible with the same eigenvalues
in ⟨1⟩1 / ⟨2⟩3. Averaging the two cannot increase the maximum of
the largest eigenvalues by its variational characterization. Factor
the real positive matrix over the reals. Now all entries of
$\mathbf1\mathbf1^*-C_i$ are nonnegative. For any unit complex vector
$z$, replacing $D_p z$ by its entrywise moduli can only increase the
quadratic form. These moduli sum to at most one by Cauchy–Schwarz.
Conversely every probability vector $b$ occurs as $D_p z$ for
$p=b,\ z_x=\sqrt{b_x}$. Since the form has nonnegative entries,
scaling a nonnegative vector up to sum one never lowers it.
The maximum is thus over probability vectors $b$, giving (18).

**⟨1⟩3.** Formula (17) gives the optimum.

**Proof.** For each $i$ let $w$ be a vector of least norm in the
convex hull of the $u_{\sigma_i x}$. Compactness gives a minimizer.
If $w\ne0$, minimality on the segment from $w$ to each vertex $u$
gives $\langle w,u\rangle\ge\|w\|^2$ by the derivative at zero.
Then $v_i=w/\|w\|$ works with $s=\|w\|$. If $w=0$ a fresh orthogonal
unit vector works for $s=0$. Conversely every such $v_i$ has
$\langle v_i,w\rangle\ge s$, forcing $\|w\|\ge s$. Use (18)
simultaneously for all $i$. Compactness of positive Gram matrices
with unit diagonal and $0\le s\le1$ gives attainment.

**⟨1⟩4.** For two distinct sections with a common record the optimum
has the stated closed value.

**Proof.** Put $w_0$ for the unit vector at a common record, and
$w_1,w_2$ for the orthogonal unit vectors at a record where the
sections differ. At least one $\langle w_0,w_i\rangle\le1/\sqrt2$
by the sum of squared projections. The midpoint with this $w_i$ has
squared norm at most $(1+1/\sqrt2)/2$, giving the lower error bound
by (18). Conversely in each differing fibre assign the same two
orthogonal vectors $w_1,w_2$ to the respective sections. In each
coincident fibre assign $(w_1+w_2)/\sqrt2$ to their common record.
Fill out the unused fibre vectors orthonormally in a large enough
space. Each section now uses exactly the two endpoints of a segment
with the stated midpoint norm, minimal at the midpoint. This attains
the bound. Ring sections share zero.

**⟨1⟩QED.** Steps ⟨1⟩1–3 solve the unrestricted finite problem,
and ⟨1⟩4 gives the universal two-section gap.

## Sources

The [companion example of incompatible sections](../../../../proposal/experiments/finite_algebras/README.md)
at 5af2b6838e3e881f43197efa3c01919f4f002a71 motivates this question.
All optimality arguments above are included explicitly. No recovery
criterion from another source is assumed.

## Open scope

The program lower bound concerns states independent of the protected
input. It does not bound protocols in which the first box encodes the
input differently from the prescribed isometries. P02.15 assumes exact
isometric sections and measures the error of the common recovery.

## Diagnostics

One section gives $n=1$, exact correction and zero optimal error.
Two different ring sections give $n=2$. This gives probability $1/2$
for a successful recovery required only on those two codes, distinct
from the normalization of a prescribed quotient matrix on every
input. Demanding the latter changes the problem.
