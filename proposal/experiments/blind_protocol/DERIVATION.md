# How many rays does a finite place cost?

Research note, 29 December 2026. These are exploratory derivations and finite checks for the proposed programme. No literature priority or project status is claimed. All experiments use exact arithmetic. The distinction between an idealized data model and its cost in shots matters throughout.

## A bounded experiment

Let \(p\) be an odd prime. Let \(f\) be a monic polynomial of degree \(n\), with \(f(0)f(1)\ne0\). On \(V=\mathbf F_p[t]/f\) write \(\ell\) for the coefficient of \(t^{n-1}\), \(T\) for multiplication by \(t\), and
\[
B(x,y)=\ell(xy),\qquad C(x,y)=\ell(txy),\qquad D=C-B.
\]
Use the power basis and column vectors. The matrix of \(B\) has zeros before the antidiagonal and ones on it, so \(\det B=(-1)^{n(n-1)/2}\). Also \(C=BT\), \(D=B(T-I)\), and \(\det(tI-T)=f(t)\). The three matrices are invertible. This includes nonreduced algebras.

Set \(N=p^n\) and \(\psi(x)=\exp(2\pi i x/p)\). The four ordered measurements in \(\mathbf C^V\) have ray sets given by the coordinate basis \(\infty\) and the three bases
\[
|S,k\rangle(x)=N^{-1/2}\psi(x^TSx/2+k^Tx),\qquad S=0,B,C.
\]
The recipient knows the measurement ports, \(p,n\), and the promises about the construction. All coordinates, polynomial coefficients, ray phases and outcome names are hidden.

An experiment of order \(R\) samples \(R\) rays independently and uniformly, with a chosen allocation across the four ports. Repeated draws from one port are allowed. The experiment sees their Gram matrix modulo independent changes of vector phase. Equivalently it sees all overlaps in modulus and cyclic products of overlaps. To see the equivalence, fix phases successively on a spanning tree of the nonzero overlaps. Products on the fundamental cycles determine all remaining entries. Equal Gram matrices give an isometry between the two spans by linearity, extending to a unitary because the ambient dimensions agree.

This model permits arbitrarily precise coherent comparisons within one sample. It has no reference shared between separate samples and no ability to name an outcome from elsewhere. Retaining a ray or comparing it coherently across samples consumes an additional slot in the joint experiment. Ordinary destructive projective readout is weaker. With maximally mixed input, all transitions between different ports are uniform by mutual unbiasedness, and immediate repetition of a port repeats its outcome.

## One sample from each port

For rank-one projectors let \(T_{ijk}=N^{3/2}\operatorname{tr}(P_i P_j P_k)\) when the three ports are distinct. These are gauge-invariant phases. Write
\[
g_A=N^{-1/2}\sum_{x\in V}\psi(x^TAx/2),\qquad
h=p^{-1/2}\sum_{z\in\mathbf F_p}\psi(z^2/2).
\]
For invertible symmetric \(A\), diagonalization by congruence gives \(g_A=h^n\chi(\det A)\), where \(\chi\) denotes the quadratic character, including \(\chi(0)=0\). In one variable counting square fibres gives the factor \(\chi(a)\) under a nonzero rescaling by \(a\). Taking the absolute square of the raw Gauss sum and changing to the sum and difference variables gives \(p\) by character orthogonality. Complex conjugation rescales by \(-1\), hence \(h^2=\chi(-1)\). Completing the square now gives every cross-port overlap modulus \(N^{-1/2}\).

Let \(x,k,m,l\) denote the independent draws in \(\infty,0,B,C\). Put \(u=m-k+Bx,\ v=l-k+Cx\). Conditional on \(x,k\), the vectors \(u,v\) are independent uniform. Completing the square gives
\[
\begin{aligned}
T_{\infty 0 B}&=g_B\psi(-u^TB^{-1}u/2),\\
T_{\infty 0 C}&=g_C\psi(-v^TC^{-1}v/2),\\
T_{\infty B C}&=g_D\psi(-(v-u)^TD^{-1}(v-u)/2).
\end{aligned}
\]
The constant of each triangle is observable as \(T_{ijk}^{p^2}\), since \(g_A^4=1\) and \(p^2\equiv1\bmod4\). Divide out the three constants to get phases \(U,V',W\). For \(a,b,c\in\mathbf F_p\) the moment \(\mathbf E[U^a(V')^b W^c]\) is the normalized negative-half quadratic sum with matrix
\[
H=\begin{pmatrix}aB^{-1}+cD^{-1}&-cD^{-1}\\-cD^{-1}&bC^{-1}+cD^{-1}\end{pmatrix}.
\]
Applying the determinant lemma first with formal invertible \(a,b\), then using polynomial identity, gives
\[
\det H=\frac{\det(k C+j B)}{\det B\det C\det D},
\qquad k=a(b+c),\quad j=b(c-a).
\]
If \(abk\ne0\), write \(z=-j/k\). With \(w=D^{-1}(v-u)\), the null equations are \(u=(c/a)Bw,\ v=-(c/b)Cw\) and \((C-zB)w=0\). A root, however multiple, gives corank exactly one since multiplication by \(t-z\) on the cyclic quotient has one-dimensional cokernel. At a nonroot the moment is
\[
 N^{-1}\chi\!\left(\frac{k^n f(z)}{f(0)f(1)}\right).
\]
Indeed \(\det(C-zB)=(-1)^n\det(B)f(z)\), and \(\bar h^{2n}=\chi(-1)^n\) cancels the determinant sign. At a root its modulus is \(\sqrt p/N\). Its real part multiplied by \(N\) has absolute value \(0\) for \(p\equiv3\bmod4\) and \(\sqrt p\) otherwise. Thus the real part alone separates zeros and retrieves the other two character values, using \(\chi(f(0)f(1))=\chi(-1)^n g_Cg_D\).

Take \(a=1\), \(b\notin\{0,-1,-z\}\), \(c=b(1-z)/(b+z)\). This works at every \(z\) for \(p\ge5\). For the missing \(z=-1\) at \(p=3\) one may instead use an odd extension of degree three, where the base-field character agrees on the subfield.

### The 49-dimensional experiment

For \(f=t^2-st+d\), the forms are
\[
 B=\begin{pmatrix}0&1\\1&s\end{pmatrix},\qquad
 C=\begin{pmatrix}1&s\\s&s^2-d\end{pmatrix}.
\]
Over \(\mathbf F_7\) take \((s,d)=(2,2),(1,1),(4,4)\). These give a field, two split factors, and dual numbers. All have \(g_B=g_C=g_D=1\). With \(a=b=1,c=2\), the probe has \(z=2\). The three values of
\[
 \operatorname{Re}\mathbf E[T_{\infty 0 B}T_{\infty 0 C}T_{\infty B C}^2]
\]
are \(1/49,-1/49,0\). The direct simulator checks all \(49^4\) quadruples for each source and verifies matching marginal histograms of all four triangles. The full phase distributions before averaging appear in `seed.txt`.

A physical realization uses coherent access to the sampled rank-one projectors and their sums. For adjacent projectors \(P,Q\) from different ports, let \(r=N^{-1/2}\). On the span of their two rays \((P+Q-I)^2=r^2 I\), and \((P+Q-I)|P\rangle=Q|P\rangle\). Therefore
\[
 \exp\left(\frac{i\pi}{2r}(P+Q-I)\right)|P\rangle
   = i\,\frac{\langle Q|P\rangle}{r}|Q\rangle.
\]
Start in the sampled coordinate ray. Apply the ten pulses controlled by one ancilla, along
\[
 \infty,C,B,0,\infty,C,0,\infty,C,B,\infty.
\]
The branch returns to the initial ray with phase \(i^{10}\) times the desired product. Negating the ancilla \(X\) readout removes the known minus sign. A different permitted resource is repeated preparation of each sampled ray and three-copy controlled cyclic permutations to estimate the complex trace of each triangle. Multiplying the calibrated phases is then classical. There is no assumption that a destructive measurement alone supplies these resources.

For the specified single-word model ten steps are minimal. Net oriented edge multiplicities of any closed walk on the four sampled rays form a circulation. In a triangle basis the six weights up to signs are \(a,b,c,a+b,c-a,b+c\). If one vanishes modulo seven, the remaining word modulo seven is supported on two triangles sharing an edge. Their phases are conditionally independent given the shared pair and their conditional laws are constant. The latter follows since translations and modulations act transitively on pairs of outcomes from distinct ports, preserving the four sets of rays. Those two-triangle statistics coincide across the three sources. Among triples with all six weights nonzero modulo seven the smallest sum of their absolute integral weights is ten. The finite check searches every coefficient in \([-10,10]\), which suffices since the first three weights are the coefficients themselves.

## A bound on the arithmetic seen by any R rays

**Claim in this sampling model.** Suppose \(f,g\) are monic of the same degree, \(R\ge4\), and for all elements \(z\) of degree \(d\le R-3\) over the prime field one has
\[
 \chi_{p^d}(f(z))=\chi_{p^d}(g(z))\ne0.
\]
Then all Gram laws through order \(R\) agree.

**Argument.** It suffices to treat a sample meeting all four ports, or a sample meeting only three. In the latter case the configurations of those three entire bases are unitarily equivalent. Subtract the first finite chirp using a diagonal unitary. If no coordinate port occurs, Fourier transform maps the resulting zero form to the coordinate port and the other two invertible forms to their negative inverses. Subtract a finite chirp again. This leaves coordinate, Fourier and a single quadratic basis. Its matrix is a difference of forms or a difference of inverses. Its determinant square class depends only on \(\det B,\det C,\det D\). Over \(\mathbf F_p\), nonsingular symmetric forms of a given dimension and determinant square class are congruent. To verify the last assertion, diagonalize, scale each entry to \(1\) or a fixed nonsquare \(d\), and replace each pair \(d,d\) by \(1,1\). Indeed \(d=x^2+y^2\) by intersection of the two sets of squares and \(d\) minus squares, each of size \((p+1)/2\). The matrix with columns \((x,y),(-y,x)\) has Gram matrix \(dI\). A change of coordinates implements congruence on the Hilbert space.

Write \(r\le R\) for the number of draws meeting all four ports. A simultaneous translation and modulation sets one coordinate and one Fourier draw to zero. Conditional on the two anchors the remaining \(r-2\) labels are independent uniform. For each ray we may choose the standard chirp phase after this displacement since the Gram data quotient individual phases. Write each finite label as \(By\) and each coordinate label as \(x\). Set \(s=0,1,t\) for the three finite ports. Apart from known Gauss constants, the cross-port phases have exponents
\[
 \frac12(sx^2+2xy),\qquad
 -\frac12 (y'-y)^2/(s'-s).
\]
In this symbolic notation a term \(h(t)vw\) means \(v^TBh(T)w\). The allowed denominators are invertible. The constants match because their determinant square classes match. Any joint Fourier coefficient of the phases is a quadratic sum defined by a symmetric matrix \(H(t)\) on \(r-2\) scalar variables over \(\mathbf F_p(t)\).

Take a maximal nonsingular principal minor \(H_J\) of order \(e\), including the empty determinant if \(e=0\). Its order equals the rank since a basis of the quotient by the radical can be chosen from the coordinate vectors. Let \(x,k,u,v\) now denote counts of retained variables in the coordinate, Fourier, \(B,C\) ports. The numerator degree of \(\det H_J\) in lowest terms is bounded as follows.

* At \(0\), only Fourier-to-\(C\) differences contribute poles. All entries have at most a simple pole. Their polar part is supported on \(k+v\) rows, so the determinant pole order is at most \(k+v\).
* At \(1\), the same reasoning gives \(u+v\). When all \(B,C\) variables are retained, the polar part annihilates their joint all-ones vector because only differences occur. This improves the bound by one. The pole order of a determinant of an entrywise simple-pole matrix is bounded by the rank of the polar part, by multilinearity.
* At infinity, multiply all retained coordinate rows by \(1/t\) and all retained \(C\) columns by \(t\). Every entry becomes bounded at infinity. In particular a \(C\) column at a coordinate row has constant cross term before scaling, and its finite rows are \(O(1/t)\). The growth exponent before scaling is thus at most \(x-v\).

Summing gives at most \(e\), improved to \(e-1\) if all \(B,C\) variables occur. If \(e=r-2\), the improvement applies. Otherwise \(e\le r-3\) already. Thus the numerator degree is always at most \(R-3\).

All factors of this numerator have degrees covered by the hypothesis. Hence \(\det H_J(T)\) is a unit in the quotient ring for both sources. The Schur complement of \(H_J\) vanishes identically over \(\mathbf F_p(t)\) and still vanishes on both quotients after inverting that determinant. The two induced quadratic forms therefore have the same rank \(ne\). The determinant of the surviving principal block, for source \(f\), is
\[
 \det(B)^e \prod_{\alpha:\ f(\alpha)=0}\det H_J(\alpha),
\]
with algebraic multiplicities. This follows by simultaneously triangularizing the rational functions of \(T\) over a splitting field. For a monic irreducible numerator factor \(P\) of degree \(d\) with root \(z\), its factor in the product equals \((-1)^{nd}\operatorname{Norm}_{p^d/p}(f(z))\). This follows by reversing the two products of root differences. The character of the norm is the extension-field character, by the finite-field norm exponent. Denominator factors at 0 and 1 satisfy the same comparison. The determinant square classes agree. Thus every joint harmonic agrees and Fourier inversion proves equality of the cross-port laws.

Within one port, overlaps are orthogonal except at coincidences. Conditioning on specified label equalities amounts to sampling the collapsed tuple, with identical probability in both worlds. Inclusion-exclusion recovers all exact coincidence patterns along with their cross-port laws. This completes the comparison.

## Sharp witnesses from interpolation

Take one sampled ray at each of \(\infty,0,C\) and \(m\) independent \(B\) rays. Use the same two anchors. Form the product of calibrated triangles \(\infty 0 B_i\) to powers \(a_i\), \(\infty B_i C\) to powers \(c_i\), and \(\infty 0 C\) to power \(b\). In the \(B\)-coordinates of the argument above the negative-half form is
\[
 \sum_i a_i y_i^2 + b z^2/t + \sum_i c_i(y_i-z)^2/(t-1).
\]
When all \(a_i\ne0\), put \(r_i=1-c_i/a_i\). Eliminating the \(y_i\) over the rational function field gives determinant
\[
 \frac{\prod_i a_i}{t(t-1)^m}\,
 P(t),\qquad
 P(t)=b\prod_i(t-r_i)+ t\sum_i c_i\prod_{j\ne i}(t-r_j).
\]
This is a rational identity and needs no inversion of \(T-r_i I\) in the source algebra.

For any monic irreducible \(P\) of degree \(2\le m\le p-2\), take distinct \(r_i\) outside \(\{0,1\}\) and put
\[
 b=\frac{P(0)}{\prod_i(-r_i)},\qquad
 c_i=\frac{P(r_i)}{r_i\prod_{j\ne i}(r_i-r_j)},\qquad
 a_i=\frac{c_i}{1-r_i}.
\]
Interpolation at \(0,r_1,\ldots,r_m\) proves the displayed polynomial is exactly \(P\). The determinant argument therefore reads the character of \(f\) at a root of \(P\), up to explicitly calibratable factors. A shared factor is detected by the strictly larger modulus of the quadratic sum because the rank drops. More precisely at full rank \(L=n(m+1)\), the raw calibrated moment is
\[
 N^{-(m+1)/2}\bar h^{\,L}
 \chi_p\left(
    \det(B)^{m+1}
    (\prod_i a_i)^n
    \frac{(-1)^{nm}}{\det(T)\det(T-I)^m}
 \right)\chi_{p^m}(f(r)).
\]
The square classes of the denominators are given by the three Gauss constants. For \(m=1\) use the four-ray identity under its stated restrictions.

**Sharp examples at arbitrarily large orders, varying \(p\).** Fix \(2\le m\le p-2\) and a monic irreducible \(P\) of degree \(m\), with root \(r\). Set \(D_0(t)=\prod_{j=1}^{m-1}(t^{p^j}-t)\). Put
\[
 f=1+t(D_0P)^p,\qquad g=1+t(D_0Y)^p.
\]
Choose \(Y=P+J,\ \deg J<m\), with \(1+r(D_0(r)Y(r))^p\) a chosen nonzero nonsquare. This is possible since evaluation of \(J\) spans the extension, \(rD_0(r)\ne0\), and Frobenius is bijective. Both polynomials are monic, of the same degree, and squarefree. Indeed the derivative of \(1+tA^p\) is \(A^p\), so no root is shared with the derivative. At every element of smaller degree both take the value one. Their laws agree through \(m+2\) draws, and the witness above separates them at \(m+3\).

**Small matched control.** Take \(p=5\), \(f=t^6+2\), \(g=f+t^5-t\). Their derivatives are \(t^5\) and \((t-1)^5\). Both are squarefree, and over the prime field they have the common nonzero value \(t^2+2\). Their full single-quartet laws agree. For two \(B\) draws use \(a=(1,-1),\ c=(-1,-2),\ b=1\). The numerator is proportional to \(t^2-t+1\), irreducible over \(\mathbf F_5\). At its root \(r\), \(f(r)=3\) and \(g(r)=4-2r\) have norms \(4\) and \(2\). Their real five-ray means are \(-5^{-9}\) and \(+5^{-9}\). The product of raw Gauss prefactors is one. The corresponding smooth projective double covers have point counts \(6,46,126,526\) and \(6,16,126,676\) over extension degrees one through four.

## Arbitrary extension probes

There is a second protocol which does not require \(m\le p-2\). First allow reusable outcome handles across measurements from the same port. Fix arbitrary anchors \(x_0,k_S^0\). The measured four-cycle
\[
 N^2\operatorname{tr}(P_{\infty,x}P_{S,k}P_{\infty,x_0}P_{S,k_S^0})
     =\psi((k-k_S^0)^T(x-x_0))
\]
gives the same set \(L\) of functions of \(x\) on all three finite ports. Pointwise multiplication identifies their additive difference groups without a supplied alignment. Write \(\tau_A(w)\) for the triangle with \(\infty\) and the first finite port fixed, shifting the second endpoint by \(w\in L\), with \(A=B,C,D\) according to its ordered ports. The phase
\[
 \rho_A(u,v)=\frac{\tau_A(u+v)\tau_A(0)}{\tau_A(u)\tau_A(v)}
       =\psi(-u^TA^{-1}v)
\]
is independent of the anchors. In particular \(\rho_C((CB^{-1})u,v)=\rho_B(u,v)\), so a full table already determines the polynomial from the characteristic polynomial of the relative operator.

For a direct extension probe, choose a public basis \(e_i\) of \(K=\mathbf F_{p^m}\). Take independent uniform \(u_i,v_i\in L\) for \(1\le i\le m\). Form the product, over \(i,j\), of
\[
 \rho_B(u_i,u_j)^{\operatorname{Tr}(a e_i e_j)/2}
 \rho_C(v_i,v_j)^{\operatorname{Tr}(b e_i e_j)/2}
 \rho_D(v_i-u_i,v_j-u_j)^{\operatorname{Tr}(c e_i e_j)/2}.
\]
All exponents belong to \(\mathbf F_p\), including the division by two. This is precisely the four-ray quadratic sum over \(K\), using \(\psi\circ\operatorname{Tr}_{K/\mathbf F_p}\) and \(a,b,c\in K\). It accesses extension frequencies unavailable through mere integer powers of the original triangles. Orthogonality in the argument holds because finite-field trace is nonzero and the trace pairing is nondegenerate. For example trace is a polynomial of degree \(p^{m-1}\) with a nonzero leading term, so it cannot vanish on every element. Now \(\chi_K(f(0)f(1))=\chi_p(f(0)f(1))^m\). The decoded quantities yield affine point counts \(p^m+\sum_{z\in K}\chi_K(f(z))\) for \(y^2=f(x)\). For squarefree monic \(f\) of degree at least three, the smooth projective count adds one point at infinity for odd degree, two for even. In the chart \(t=1/x\), \(Y=y t^{\lceil n/2\rceil}\), the equation has right-hand side \(t\) times a unit or a unit of constant term one, respectively.

**Finite blind bound.** The same observable up to a known factor is accessible using only \(10m+4\) independently sampled rays. Take four anchors and \(2m\) further rays per finite port. For each index impose the two matches of Fourier-to-\(B\) and Fourier-to-\(C\) difference labels. Use one fresh coordinate ray \(x\) for each of the \(4m\) constraints. Multiplying one four-cycle by the conjugate of the corresponding other cycle and averaging over \(x\) gives the equality indicator by character orthogonality. After matching, the shared \(2m\) differences give the independent \(u_i,v_i\). Mixed second differences of a triangle in its two finite ports give \(\psi(u^TA^{-1}v)\). Their conjugates and products supply the displayed phase, expanding differences bilinearly. Averaging this observable times the matching cycles gives the desired moment times \(N^{-4m}\). The small signal is a serious experimental limitation.

## Reproduction and limits

Run `python3 -B replay.py` in this directory with Python 3.10 or later to compare the complete output and exit code of every check with the recorded files. Alternatively, run the experiments separately. Each accepts `--red` for an intentionally failing mutation.

```sh
python3 -B blind_seed.py
python3 -B alignment.py
python3 -B extension_probe.py
python3 -B matched_curves.py
python3 -B five_rays.py
```

`blind_seed.py` computes every overlap from explicit wavefunctions and enumerates all independent quartet draws. `alignment.py` reconstructs the quadratic polynomial using four-cycles and mixed triangle differences from scrambled ray data in dimension 49, including complex-conjugate controls. `extension_probe.py` simulates the phase data by exact Fourier sums after a common difference-coordinate calibration, then computes the quadratic sums by congruence. `matched_curves.py` checks all one-quartet harmonics for two matched pairs. `five_rays.py` checks the raw five-ray witness and interpolation against independent square counts. The higher-degree tests evaluate an ideal phase experiment algebraically. They do not sample its tiny mean at finite shot count, simulate a noisy instrument, or test all possible arities. The reported fourth-degree polynomials are reconstructed by Newton recursion on four counts for the specified genus-two examples. A proof of rationality of the curve zeta function is outside this calculation.

