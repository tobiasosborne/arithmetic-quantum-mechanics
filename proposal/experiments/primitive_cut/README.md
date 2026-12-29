# A finite test for a proposed Frobenius cut

The input consists of point counts $N_r$ and a genus $g>0$ over
$\mathbb F_p$. Put $a_0=2g$, $a_r=p^r+1-N_r$ for $r>0$,
$m_r=a_r/p^{r/2}$ and $m_{-r}=\overline{m_r}$.
For $0\le i,j<n$, put

$$
 G^{(n)}_{ij}=m_{j-i},\qquad
 H^{(n)}_{ij}=p^{\min(i,j)}a_{|i-j|}.
$$

The second matrix is the first conjugated by the diagonal matrix
$\operatorname{diag}(p^{j/2})$, and has integer entries.
Run `python3 check.py` to reproduce `results.txt` with integer and rational
arithmetic. The first three examples are the elliptic cubics and genus-two
sextic also sampled by the curve and blind-protocol experiments. The
extension counts here were computed independently. These tests make no
claim of priority or proof of a geometric purity theorem.

## Which assumption carries purity?

Assume one has already derived $P(T)=\prod_{j=1}^D(1-\alpha_j T)^{w_j}$
of degree $2g$ with $\alpha_j$ distinct and nonzero, positive integer
multiplicities $w_j$, and $a_r=\sum_j w_j\alpha_j^r$. Suppose that the
normalized roots $z_j=\alpha_j/\sqrt p$ are invariant with multiplicities
under $z\mapsto 1/\overline z$, as follows from a real reciprocal numerator.
Write $\sigma$ for this permutation, $J$ for its permutation matrix,
$W=\operatorname{diag}(w_j)$, and $V_{jk}=z_j^k$ for $0\le k<n$. Then

$$
 G^{(n)}=V^*JWV.
$$

Indeed $\overline{z_{\sigma(j)}}=z_j^{-1}$, and the symmetry identifies
the negative-index sums with conjugates of the positive ones. At $n=D$
the Vandermonde matrix is invertible. Every two-cycle of $\sigma$ contributes
one negative and one positive direction to $JW$. Each fixed point
contributes one positive direction. Thus **positivity of the single
$2g\times 2g$ matrix is equivalent to purity under these hypotheses**.
The first $D\times D$ block already suffices. If the numerator or the
symmetry has not been earned, the argument cannot begin.

A coherent cutting construction must supply vectors and their gluing law
before positivity is used. Factoring a matrix only after finding it positive
would assume the desired result. The classical geometric comparison is the
negative intersection form on projected Frobenius graphs. For the graph
$\Gamma_i$ of the $i$-th Frobenius and $H=C\times\{o\}$, $V=\{o\}\times C$,
the projected class is $\Gamma_i-H-p^iV$. The resulting unnormalized Gram
is exactly $H^{(n)}$ above. The off-diagonal graph intersections have
multiplicity $p^{\min(i,j)}$ at each fixed point, and the self-intersections
are $p^i(2-2g)$. See [Hallouin and Perret, Lemma 3 and equations
(2)–(5)](https://arxiv.org/pdf/1409.2357#page=5). Their unit-normalized
Gram is $G^{(n)}/(2g)$. A physical construction should identify what supplies
the centering, multiplicities and sign.

## What survives a scalar cut?

In the positive case the scalar moment sequence gives the distinct
frequencies and their weights. The first $2g$ positive powers determine
$P$ by the Newton identities. Alternatively at full rank $D$, the shifted
columns of a Gram factor determine the cyclic unitary. Concretely, the
vectors $(\sqrt{w_j} z_j^r)_{j=1}^D$ span $\mathbb C^D$ and have these
inner products. The scalar cyclic dimension is therefore $D$, even when
the operator whose trace was recorded had dimension $2g>D$.

One can manufacture a $2g$-dimensional diagonal unitary using those integer
weights as multiplicities. Such a unitary is determined up to abstract
unitary equivalence. The scalar record selects neither a natural basis in
the multiplicity spaces nor any further action on them. More general trace
data of powers cannot even distinguish a Jordan block from its
semisimplification.

For $P=(1+5T^2)^2$ the two frequencies $i,-i$ have weight two. The scalar
cyclic space is two dimensional. A family of marked cuts with
$M_r=(i^r+(-i)^r)I_2$ has the same scalar trace as
$M'_r=\operatorname{diag}(m_r,0)$, yet their two-time block Grams have
ranks four and two. In general with $M_r=\sum_z z^r W_z$, $W_z\ge0$, the
limiting block rank is $\sum_z\operatorname{rank}W_z$ by the Vandermonde
argument applied to the frequency blocks. Extra probes must be supplied by
the experiment.

For $C:y^2=x^6+2$ over $\mathbb F_5$ there are unusually direct candidates.
The two maps $(x,y)\mapsto(x^2,y)$ and $(x,y)\mapsto(x^{-2},y/x^3)$ give
the elliptic quotients $A:Y^2=u^3+2$ and $B:Z^2=1+2w^3$, with the second
formula read on $x\ne0$. Pullbacks of $du/Y$ and $dw/Z$ are $2x\,dx/y$
and $-2\,dx/y$, of opposite parity under $x\mapsto -x$.
Over $Q=5^r$, let $\chi$ be the quadratic character with $\chi(0)=0$.
Counting fibres of $x\mapsto x^2$ gives

$$
 \sum_x\chi(x^6+2)
 =\sum_u \chi(u^3+2)+\sum_w\chi(1+2w^3)-1
$$

because the second contribution before inversion is
$\sum_u\chi(u(u^3+2))$, and $w=1/u$ omits the term 1 at $w=0$.
The sextic has two points at infinity, the cubics one each, giving
$N_C=N_A+N_B-(Q+1)$. Both cubic sums vanish for odd $r$ by bijectivity of
cubing, and are equal for even $r$ because
$1+2w^3=-2((-w)^3+2)$ and $-2$ is then a square. Thus the duplication is
visible directly in two quotient diagrams. A claim of independent Hilbert
sectors would still need an inner-product construction.

## A finite-order stress test and a tiny positive cut

At $p=3$, $P=1+3T+3T^2$ has normalized roots $e^{\pm5\pi i/6}$.
The modes 5 and 7 of a 12-cycle realize these on an invariant subspace.
For $P=1+T+3T^2$, instead, $z+z^{-1}=-1/\sqrt3$. If $z$ were a root of
unity, $(z+z^{-1})^2=1/3$ would be an algebraic integer, impossible for a
rational noninteger. Thus the ratio $z^2$ also has infinite order.

A permutation of a finite basis has finite order. A unitary normalizing a
finite Pauli group whose representation spans the matrix algebra has finite
projective order, since some power acts trivially on that finite group and
hence commutes with the full matrix algebra. Both restrictions persist on
invariant subspaces. Consequently the second example cannot be realized
by iterating any such single reversible gate, even with arbitrary global
phase. This leaves coherent combinations and more general maps open.

For the two cubics $f=x^3-x+1$ and $x^3-x^2+1$ on $\mathbb F_3$, define
the unit vectors

$$
 a=(1,1,1,0)/\sqrt3,\qquad
 b=(-\chi(f(0)),-\chi(f(1)),-\chi(f(2)),1)/2.
$$

Neither cubic has a root in $\mathbb F_3$. Thus $c=\langle a,b\rangle
=a_1/(2\sqrt3)$ from the point count. Let $R_u$ be reflection through the
line of $u$, defined by $2uu^*/\|u\|^2-I$. Then $U=R_{a+b}R_a$ acts on
the plane by $Ua=b$ and $Ub=2cb-a$. Its characteristic polynomial there
is $X^2-2cX+1$. The unnormalized basis $\sqrt2a,\sqrt6b$ has Gram
$H=\left(\begin{smallmatrix}2&a_1\\a_1&6\end{smallmatrix}\right)$,
with determinant 3 or 11, and $\sqrt3U$ has matrix
$F=\left(\begin{smallmatrix}0&-3\\1&a_1\end{smallmatrix}\right)$
satisfying $F^THF=3H$. This is a genuine small plane constructed from the
sign data. The padding exploits $3\le4$. It gives no uniform construction
for large primes, where the direct bound on a sum of $p$ signs is
insufficient.

## A counterexample to trusting small windows

Set $p=5$ and take a formal degree-four numerator
$P=1-T-6T^2-5T^3+25T^4$. Its traces from degree zero are
$4,1,13,34,17,261,\ldots$. The first five point counts are
$5,13,92,609,2865$. They pass the scalar bound through degree four. But

$$
 H^{(4)}=\begin{pmatrix}
 4&1&13&34\\1&20&5&65\\13&5&100&25\\34&65&25&500
 \end{pmatrix}
$$

has leading determinants $4,79,4550,-422500$. Already the vector
$(-7,-3,1,1)$ has squared norm $-10$. Consequently three cut times pass
while four are impossible. The second test case in the code, at $p=19$,
passes the scalar bound through degree 24 but also fails at four cut times.

In fact the first impostor has strictly positive integer closed-point counts
at **every degree**. The series $P/((1-T)(1-5T))$ has integral coefficients
and constant 1. Its exponents $b_d$ in the product
$\prod_d(1-T^d)^{-b_d}$ are integers by cancelling each successive term of
the residual series. Taking the logarithmic derivative gives
$N_r=\sum_{d\mid r}d b_d$. To check positivity factor the numerator as
$(1-uT+5T^2)(1-vT+5T^2)$ where $u,v=(1\pm\sqrt{65})/2$.
Here $2\sqrt5<u<3+5/3$ and $|v|<2\sqrt5$, so the four reciprocal roots
have moduli below 3. Thus
$N_r\ge5^r+1-4\cdot3^r$ and $N_r\le6\cdot5^r$.
The first orbit counts are $b_1=5, b_2=4, b_3=29$.
Inductively $d b_d\le N_d$ for preceding positive counts. For $r\ge4$,

$$
 \sum_{d\mid r,\;d<r}d b_d
 \le\sum_{d\le r/2}N_d
 <7.5\cdot5^{r/2}<5^r-4\cdot3^r<N_r.
$$

The middle strict inequality holds at $r=4$ and persists after dividing by
$5^r$. This proves positivity and gives an actual locally finite permutation
with the prescribed fixed-point counts by taking $b_d$ cycles of length $d$.
Thus integer recurrence, reciprocity, all orbit counts, and small positive
windows do not by themselves establish the desired cut pairing.
