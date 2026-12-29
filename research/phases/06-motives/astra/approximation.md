# Which precision can finite control gates reach?

**P06.17 · v1 · Proposed.** GPT-6.3 Astra, 2026-12-29.
P06.exchange@1 with a fixed set of control gates. Error is measured
before discarding work, including entangled references.

## Finite gate theorem

**Inputs.** The exchange resources of
[P06.16](exchange.md#resources-and-comparison), 1496d33, excluding the
exact scalar option. Let $A$ be an algebraic matrix on the padded
control spaces, padded by zeros for rectangular maps. On the unitary
branch let $U$ have size $D$ with identity on unused directions.
Use exact input presentations and a rational tolerance $0<\epsilon<1$.

**Output.** General maps admit a success block $Q/L$ with dyadic
complex $Q$, $L$ a power of two, $\|Q-A\|\le\eta$ for any
specified rational $\eta>0$. For unitary $U$ take
$\eta=\epsilon/10$ and a power of two $L$ as in step 3 below.
After a successful initialization there is a deterministic isometry
on code inputs within operator norm $\epsilon$ of the clean update.
At most $3L$ applications of the block circuit and its inverse are
needed. The bound also holds after tensoring an arbitrary reference
identity. A chain of $r$ updates has norm error at most $r\epsilon$
with fresh work. The exact limiting update is that of P06.15.
No projection on a branch of vanishing probability is needed for this
unitary approximation.

**Depends.** Proposed P06.16 steps ⟨1⟩1–5, and
[P06.15](synthesis.md#synthesis-theorem), 7a78984, step ⟨1⟩1
for interval approximations. The probability model is ideal coherent
control once words are recovered. No physical noise model is assumed.

**⟨1⟩1.** Approximate the real and imaginary parts of every entry by
integer multiples of $2^{-m}$ with coordinate error $\le2^{-m}$.
For size $D$ choose $2D\,2^{-m}\le\eta$. This gives
$\|Q-A\|\le\eta$.

**Proof.** Use rational intervals of length below $2^{-m-1}$ and
round their midpoints. Each complex error has modulus at most
$2\cdot2^{-m}$. Cauchy–Schwarz on the rows bounds the operator
norm by the square root of the sum of squared entry moduli.
For rectangular inputs use the common padded size. An entangled
reference preserves the bound by expanding along its orthonormal
basis, applying the bound componentwise and summing squared lengths.

**⟨1⟩2.** For any power of two
$L\ge\sum_{ij}(|\Re Q_{ij}|+|\Im Q_{ij}|)$ the finite control
can realize a unitary $W$ with successful compression $Q/L$.

**Proof.** Allocate a register of $m+\log_2 L$ fair bits. Among
its $2^m L$ equally weighted labels, assign
$2^m|\Re Q_{ij}|$ copies of $(i,j)$ with real sign and
$2^m|\Im Q_{ij}|$ with the signed $i$ phase. Unassigned
labels flip a failure flag. Use the transition permutations and
flags of P06.16 ⟨1⟩3 / ⟨2⟩2. Preparation and its inverse are
Hadamards. On the all-zero work block the compression is precisely
$Q/L$, with success $\|(Q\otimes I)\psi\|^2/L^2$ for an input
unit vector. Reversal and composition obey P06.16 ⟨1⟩4, including
the scalar factors.

**⟨1⟩3.** For $A=U$ and $\eta=\epsilon/10$ take the least power
of two $L$ at least
$$
          \max\{4,\ 8/\epsilon,\
                 \textstyle\sum_{ij}(|\Re Q_{ij}|+|\Im Q_{ij}|)\}.
$$
One can select a positive odd integer $k=2a+1\le 3L$ with
$|k-\pi L/2|\le2$.

**Proof.** Approximate $\pi L/2$ with rational error less than $1/2$,
then round to a nearest odd integer. For instance integrate the finite
geometric expansion of $1/(1+x^2)$ on $[0,1]$. The integral
is $\pi/4$ and the tail after the term $x^{2j}$ in absolute
value is at most $1/(2j+3)$. The elementary bound $\pi<4$
and $L\ge4$ suffice for the size claim. This choice uses only $L$.

**⟨1⟩4.** For $P$ the clean control projection and
$G=(2WPW^*-I)(I-2P)$, there exists a unitary $V$ on the
label space for which
$$
      \|G^a W|_{\rm clean}-J V\|\le 4/L+3\eta,\qquad
      \|V-U\|\le2\eta ,
$$
where $J$ includes clean work in the output.

**Proof.** The following decomposition is for bounding the error.
It is unnecessary for the gates.

> **⟨2⟩1.** There are orthonormal bases $x_j,y_j$ with
> $Q x_j=s_j y_j,\ 1-\eta\le s_j\le1+\eta$.
> Set $Vx_j=y_j$.
>
> **Proof.** For unit $x$, $|\|Qx\|-1|\le\eta$ by step 1.
> Diagonalize $Q^*Q$ in an orthonormal basis, as justified in
> P06.2 ⟨1⟩1 at 2f44064. Each eigenvalue is $s_j^2>0$ in the
> stated range after taking the positive square root. Dividing the
> mutually orthogonal outputs by $s_j$ gives the second basis.
> Thus $\|V-Q\|\le\eta$ and the triangle inequality gives
> $\|V-U\|\le2\eta$.
>
> **⟨2⟩2.** On each $x_j$, $G^aW$ acts into the plane spanned
> by $Jy_j$ and a unit vector $z_j\perp\operatorname{im}P$,
> with coefficients $\sin(k\theta_j),\cos(k\theta_j)$ where
> $\theta_j=\arcsin(s_j/L)$. These planes are mutually orthogonal.
>
> **Proof.** The clean component of $WJx_j$ is
> $s_j Jy_j/L$ by step 2. Since $W$ is unitary the residuals
> are orthogonal with lengths $\sqrt{1-(s_j/L)^2}>0$.
> Normalize them as $z_j$. As in P06.16 ⟨1⟩5, $WPW^*$ on
> this plane projects onto the line of $WJx_j$. The two reflections
> increase the angle by $2\theta_j$ at every iteration.
>
> **⟨2⟩3.** $|k\theta_j-\pi/2|\le4/L+3\eta$.
>
> **Proof.** For $0\le x\le1/2$,
> $0\le\arcsin x-x\le x^3$, by integrating
> $0\le(1-x^2)^{-1/2}-1\le2x^2$. Here $x=s_j/L\le(5/4)/L$.
> By step 3 the angle error is bounded by
> $2/L+(k/L)|s_j-1|+k(s_j/L)^3\le2/L+3\eta+6/L^2$,
> at most the claimed bound for $L\ge4$.
>
> **⟨2⟩QED.** The norm of the difference from $Jy_j$ is the
> chord length, bounded by the angle difference in ⟨2⟩3. Orthogonality
> of the planes in ⟨2⟩2 extends the bound from basis vectors to the
> operator. Step ⟨2⟩1 supplies the other assertion.

**⟨1⟩5.** The resulting isometry has all the asserted unitary error
and composition bounds.

**Proof.** Combine step 4 with $4/L+5\eta\le\epsilon$.
Use $k=2a+1$ applications of $W,W^*$ and reversible reflections
controlled only on clean work. Apply the label transfers of P06.16 on
either side. Tensoring a reference identity preserves this bound by
the basis expansion of step 1. For a chain with separate workspaces,
telescope the difference by replacing the first gate, then the second,
and so on in time order, leaving all earlier gates ideal. Every term
has ideal clean input at the replaced gate and unitary evolution
afterwards, hence norm at most $\epsilon$. The same proof gives a
sum of the individual errors for disjoint tensor operations. For
two resulting unit vectors at distance $d$, any norm-one effect
has expectation difference at most $2d$, by expanding the two
terms of the difference and using Cauchy–Schwarz.

**⟨1⟩6.** General maps have controlled rescaled errors through products.

**Proof.** With approximations $Q_i$ to $A_i$ of errors
$\eta_i$, the joint block is $\prod_i L_i^{-1}$ times the
ordered product of the $Q_i$. For sequential composition use
$$
 \| Q_r\cdots Q_1-A_r\cdots A_1\|
 \le\sum_{j=1}^r
   \left(\prod_{i>j}(\|A_i\|+\eta_i)\right)
      \eta_j\left(\prod_{i<j}\|A_i\|\right).
$$
Insert one difference at a time with $Q$'s on the left and $A$'s on
the right. Submultiplicativity and the triangle inequality give the
formula. Tensor products satisfy the same estimate by applying the
reference bound to each factor. Conditional output directions require
a separate lower bound on success. A zero input response gives none.

**⟨1⟩QED.** Steps 1–2 and 6 give the general block assertions.
Steps 3–5 give the deterministic approximation to the actual normalized
update. For any fixed diagram take the precision to zero before
claiming exact equality. For increasing lengths choose precisions
whose accumulated error goes to zero.

## Diagnostics

Reading the success probability alone cannot discriminate $U$ from
$-U$. The successful *amplitude* and the amplified operation preserve
the relative sign. Conversely rounding a general zero matrix to a
small nonzero matrix gives arbitrarily small operator error but no
valid control of the normalized postselected state. These two failure
modes are why the step-5 and step-6 conclusions have different types.
