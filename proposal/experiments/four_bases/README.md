# Four measurements distinguish three algebras of order 49

This is a self-contained experiment and derivation for the greenfield proposal.
It makes no priority claim. All definitions, tests and proofs are given here
and in `four_bases.py`. Run `python3 four_bases.py` with standard Python 3.10+
to reproduce `results.txt`. Every computation uses integers. No project
library or archived result is an input.

## What is compared

A measurement consists of an unordered set of mutually orthogonal rank-one
projections summing to the identity on a complex Hilbert space. Equivalence of
an ordered list of measurements means that a *single* complex unitary carries
each set to its counterpart, with arbitrary independent permutations and
phases of the rays. The comparison also tests allowing permutations of the
measurements and antiunitary maps.

Let $p=7$, $V=\mathbb F_7^2$, $q=49$, $H=\ell^2(V)$ and
$\zeta=\exp(2\pi i/p)$. Use the following three rings
$R=\mathbb F_7[t]/(t^2-st+d)$.

| $(s,d)$ | Ring | Discriminant | Support drops at |
|---|---|---|---|
| $(2,2)$ | $\mathbb F_{49}$ | $3$ | none |
| $(1,1)$ | $\mathbb F_7\times\mathbb F_7$ | $4$ | $3,5$ |
| $(4,4)$ | $\mathbb F_7[\varepsilon]/(\varepsilon^2)$ | $0$ | $2$ |

The small integer calculation of the discriminants and the roots gives this
table directly. For the split case use evaluation at the two distinct roots.
For the double root put $\varepsilon=t-2$.

Let $\ell$ take the coefficient of $t$ in the basis $(1,t)$. Write $B$ and
$C$ for the matrices of $\ell(xy)$ and $\ell(txy)$, respectively. Reduction
of $t^2$ gives

$$
 B=\begin{pmatrix}0&1\\1&s\end{pmatrix},\qquad
 C=\begin{pmatrix}1&s\\s&s^2-d\end{pmatrix},\qquad
 T=B^{-1}C=\begin{pmatrix}0&-d\\1&s\end{pmatrix}.
$$

Take the delta measurement $\mathcal B_\infty$ and three measurements
$\mathcal B_A$ with $A=0,B,C$ whose basis vectors are

$$
 u_{A,k}(x)=q^{-1/2}\zeta^{x^TAx/2+k^Tx},\qquad k\in V.
$$

The exponents use arithmetic in $\mathbb F_7$ and $1/2=4$. Each such
measurement is a Fourier basis multiplied by a common diagonal unitary.
The delta basis is unbiased to all of them. For two finite slopes the squared
overlap is $1/q$ since the slope difference is nonsingular. The character-sum
argument proving this is also the support calculation below.

## Every proper restriction is equivalent

Multiplication by $\zeta^{x^TDx/2}$ translates every finite slope by $D$ and
fixes infinity. The positive Fourier transform exchanges infinity and zero,
and takes an invertible slope $A$ to $-A^{-1}$. Completing the square gives
the latter directly. The script checks the integer phase histograms for all
finite slope differences. For every linear term the histogram has one entry
13 and six entries 6, giving a Gauss sum of $7\zeta^m$ with exactly the
predicted phase $m$.

For any ordered triple, translate and Fourier transform to move its first
two measurements to infinity and zero. If the first is already infinity,
only translate. The remaining slope $Q$ is invertible. A coordinate change
$f(x)\mapsto f(gx)$ fixes the first two measurements and sends $Q$ to
$g^TQg$. The script enumerates all $2{,}016$ invertible $2\times 2$ matrices
over $\mathbb F_7$. Exactly 12 such changes carry the first world's $B$ to
each of the 72 normalized ordered triples from the three worlds. This supplies
a unitary witness for every triple, hence for its restrictions. The allowable
identification can depend on the chosen triple.

## A decoder intrinsic to the projections

Choose a delta outcome $o$ and a Fourier outcome $f$ arbitrarily. For any
ray $b$ in one of the finite-slope measurements take the phase

$$
 h_b(x)=\frac{\langle x|b\rangle\langle o|f\rangle}
 {\langle x|f\rangle\langle o|b\rangle}
 =q^2\operatorname{tr}(P_xP_bP_oP_f).
$$

All phases of representatives cancel, and conjugation by a common unitary
leaves the trace invariant. A cyclic shift taking a four-register pure product
$(x,b,o,f)$ to $(b,o,f,x)$ has this trace as its expectation before
multiplication by $q^2$. Measuring $X$ and $Y$ on an ancilla that coherently
controls this shift gives its real and imaginary parts. Rank-one sequential
measurement probabilities with no additional coherent operations are
insufficient. This is an identifiability result. With independent copies the
small amplitude $q^{-2}$ can make sampling expensive.

As $v$ runs over the Fourier rays, the rows $(h_v(x))_v$ form a group under
entrywise multiplication. Indeed their entries are
$\zeta^{(v-f)^T(x-o)}$ in the displayed construction. This recovers addition
on the delta labels with origin $o$. Write it as $+$ below. For a chosen
ray $b$ from the $B$ basis set

$$
 D_b(x,y)=\frac{h_b(x+y)}{h_b(x)h_b(y)}
          =\zeta^{(x-o)^T B(y-o)}.
$$

The second expression uses the original vector coordinates. Polarization
cancels the linear term coming from $o,f,b$. Likewise $D_c$ recovers the
pairing for $C$. The equation $D_b(x,Ty)=D_c(x,y)$ for all $x$ determines
$Ty$ uniquely by nondegeneracy. This recovers $T$ on the reconstructed group
without choosing a primitive root. A common complex conjugation leaves this
equation unchanged. The algebra generated by $T$ is $R$, since
$T^2-sT+dI=0$ and $Te_1=e_2$. Hence no unitary or antiunitary identifies
two different ordered worlds. This step uses shared outcomes across triples.

For an independent check on the remaining gauge group, a unitary preserving
the ordered delta and Fourier measurements has
$U\delta_x=a_x\delta_{\sigma x}$ and $Uu_{0,k}=c_k u_{0,\pi k}$ with
$|a_x|=|c_k|=1$. Divide the Fourier coefficient equations at $k$ by those
at $0$, then divide by the resulting equations at $x=0$. This gives

$$
 k^Tx=(\pi k-\pi 0)^T(\sigma x-\sigma 0)
$$

in the prime field. The covectors $\pi k-\pi 0$ span the dual, so $\sigma$
is affine linear. The $k=0$ equation makes $a_x$ a character times a constant.
Translations and characters merely permute rays of each finite-slope basis.
Only simultaneous congruence remains, because a quadratic difference that is
linear up to a constant has zero polar form. This proves that the finite
congruence search exhausts arbitrary unitary identifications after the
normalization above. Complex conjugation negates finite slopes.

## A numerical witness requiring no coordinates

For each $t\in\{0,\ldots,6\}$ compute

$$
 P_t(v)=\left|\frac1q\sum_x h_c(x)h_b(x)^{-t}\overline{h_v(x)}\right|^2
$$

over the Fourier rays $v$. Inside the sum is a quadratic phase with matrix
$A=C-tB$ and a linear term ranging over every covector as $v$ varies.
To square its modulus, let the two summation variables differ by $u$.
The inner sum over the other variable vanishes unless $Au=0$, since
translating a nontrivial character by a point of nonunit value multiplies the
sum by that value. On the radical the quadratic part vanishes. Summing the
remaining linear character over the radical gives either zero or its size.
Therefore $P_t$ is uniform on precisely $7^{\operatorname{rank} A}$ outcomes.
The support drops to 7 at each root of $t^2-st+d$ because $C-tB$ has upper
left entry 1 and determinant $-(t^2-st+d)$. The number of drops separates
the three rings. This is also the support pattern computed from integer
autocorrelations of the phase tables, without using the determinant as input
to the decoder. All 24 permutations of each measurement family retain that
count after normalization.

The direct congruence check finds respectively 8, 24 and 4 self-identifying
measurement permutations in the three worlds. With an antiunitary it finds
8, 0 and 4. No cross-world identification occurs.

## Scope of the interpretation

The matrices use a distinguished generator and coefficient functional to
*construct* the family. For the displayed families, unlabelled projectors
*recover* an isomorphic algebra. Reconstructing an intrinsic assignment from
an arbitrary bare algebra would require separate choice-independence results.
For other degrees the support count alone only reports prime-field roots
and their eigenspace dimensions. Polarization recovers the full operator,
hence, for a cyclic multiplication operator, its full defining polynomial.

## Extension

The accompanying [finite-ring note](finite_rings.md) removes the restriction
to odd characteristic and presents a related construction for all finite
commutative unital rings. The additional tests use no external dependencies.
