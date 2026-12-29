# Four measurements, two curves

This is an experimental note with independent, exact checks. It offers a constructive example and a proposed normalization. It makes no claim of novelty or complexity advantage.

## What survives when labels disappear?

The two integral cubics
\[
 f=x^3+2x^2+1,\qquad g=x^3+4x^2+3x+1
\]
give four measurements each on a single complex Hilbert space of dimension \(p^3\), for every prime \(p>3\). For each choice of three settings, a single unitary transports the entire triple from one world to the other, up to outcome relabelling and ray phases. The unitary can depend on the omitted setting. Its defining rational congruence works for every such prime.

The complete collections differ. In dimension 125 they determine distinct genus-two local zeta functions, even when both the four setting names and all outcome labels are erased. Each recovered curve has three points over \(\mathbb F_5\). Over \(\mathbb F_{25}\) the counts are 25 and 33. Their numerator polynomials are
\[
 1-3T+4T^2-15T^3+25T^4,\qquad
 1-3T+8T^2-15T^3+25T^4 .
\]
Here the curve uses the harmonic normalization defined below. Even the two configuration rings at 5 are isomorphic, since both cubics are irreducible there.

The decoder needs access to complex cyclic overlaps of rank-one projectors. Every ordinary inter-setting Born probability equals \(1/p^3\). The latter data cannot do the job. A cyclic permutation test on four independently prepared ray states gives the real and imaginary parts of the projector trace, using a controlled permutation and two ancilla readouts. This statement concerns exact expected values. The checks do not simulate finite shots or bound measurement cost.

## Reproduce

Run the following from this directory. The programs read no external data.

```sh
python3 -B curves.py
python3 -B setting_erasure.py
python3 -B global_certificates.py
```

- **curves.py** needs only Python 3. It tests a smaller example over \(\mathbb F_3\), including extensions of degrees two and three, singular members of a pencil and the necessity of setting roles in that example. The transcript is in [results.txt](results.txt).
- **setting_erasure.py** uses NumPy for integer arrays. It constructs the actual pairwise overlap tables of the two dimension-125 systems. It independently scrambles outcomes, evaluates all 24 assignments to the settings for all four nontrivial additive characters, and compares each answer with direct enumeration of curve points. See [erasure_results.txt](erasure_results.txt). The additional monic and elliptic results in that transcript are separate variants. Their invariance for this pair at 5 implies no general setting independence for those variants.
- **global_certificates.py** uses SymPy for rational identities. It checks all four triple equivalences and all 24 normalized binary sextics. See [global_results.txt](global_results.txt).

## Construction of the measurements

For an odd prime \(p\), let \(h\) be monic of odd degree \(n\), squarefree with \(h(0)h(1)\ne0\). In \(V=\mathbb F_p[t]/h(t)\) let \(\ell\) select the coefficient of \(t^{n-1}\), and define
\[
 B(x,y)=\ell(xy),\qquad C(x,y)=\ell(txy).
\]
The matrix of \(B\) in the power basis is anti-triangular with anti-diagonal entries 1. Thus \(T=B^{-1}C\) is multiplication by \(t\), with characteristic polynomial \(h\). The hypotheses at 0 and 1 make \(C\) and \(C-B\) invertible.

Use \(N=p^n\) and a nontrivial additive character \(\psi\). Take the delta basis \(D\) in \(\mathbb C^V\), and three bases whose vectors are
\[
 u_{A,k}(x)=N^{-1/2}\psi\big( A(x,x)/2+k(x)\big),
 \qquad k\in V^*,\quad A\in\{0,B,C\}.
\]
Each measurement is the set of its rank-one projectors. Orthogonality within a basis follows by summing a linear character. Between finite bases the absolute square of the relevant quadratic sum is \(N\) by the orthogonality argument below. All four settings are mutually unbiased.

Multiplication by a common quadratic phase shifts the three finite slopes while preserving \(D\). Fourier exchanges \(D\) and zero, and sends an invertible slope \(A\) to \(-A^{-1}\), by completing the square. In this way the four triples each reduce to \((D,0,Q)\), with
\[
 Q=B,\ C,\ C-B,\ B^{-1}-C^{-1}
\]
in the order \(D0B,D0C,DBC,0BC\). A congruence \(M^\top Q_gM=Q_f\) gives a transport of rays by \(\delta_x\mapsto\delta_{Mx}\). The [rational certificates](global_results.txt) have denominators and determinants invertible away from 2 and 3. Consequently the matched triples are equivalent in every characteristic greater than 3. Smoothness of the genus-two reductions additionally excludes 31 and 59, since the respective cubic discriminants are \(-59,-31\).

## Decoding from ratios

Give the settings temporary roles \((D,0,B,C)\). Choose any delta outcome \(o\) and Fourier ray \(e\). For a ray \(b\) of any of the three other settings use only
\[
 h_b(x)=N^2\operatorname{tr}(P_xP_bP_oP_e)
 =\frac{\langle x|b\rangle\langle o|e\rangle}
 {\langle x|e\rangle\langle o|b\rangle}.
\]
When \(b\) runs through the Fourier basis, the rows indexed by \(x\) multiply pointwise as the additive group of \(V\) with origin \(o\). Characters separate all outcomes. For a ray of slope \(A\), polarization in that group gives the phase
\[
 K_A(x,y)=h_b(x+y)\big/(h_b(x)h_b(y))=\psi(A(x-o,y-o)).
\]
The notation \(x+y\) on the left uses the recovered group operation, while \(x-o,y-o\) on the right use original coordinates. This cancels all ray choices. The rule \(K_B(x,Ty)=K_C(x,y)\) determines \(T\) in the recovered group because \(B\) is nonsingular. Changing coordinates conjugates \(T\). Replacing the additive character scales both forms by the same nonzero factor. The recovered polynomial is unchanged.

## Why forgetting the settings still gives a curve

The three adjacent swaps of the four temporary roles act on \(T\) as follows.

1. Swapping \(D,0\) by Fourier gives \(BC^{-1}=BT^{-1}B^{-1}\).
2. Swapping \(0,B\) by translating slopes gives \(I-T\).
3. Swapping \(B,C\) gives \(T^{-1}\).

Thus any permutation has the effect, up to similarity, of one of the six fractional linear maps permuting \(0,1,\infty\). Write
\[
 F(X,Y)=XY(X-Y)\det(XI-YT),\qquad
 L(F)=F(2,1)+F(-1,1)+F(1,2).
\]
For a new order \(F'=c F\circ M\) for a nonzero scalar \(c\), since the projective roots are exactly the three reference points together with the eigenvalues. The matrices \((X,Y)\mapsto(Y,X)\) and \((X,Y)\mapsto(Y-X,Y)\) permute the three displayed test vectors up to signs, which disappear because \(\deg F=n+3\) is even. Therefore \(L(F')=c L(F)\). On the open \(L(F)\ne0\) the smooth projective double cover
\[
                   y^2=F(x,1)/L(F)
\]
descends up to isomorphism under arbitrary setting permutations. Indeed, the change in denominator from a fractional linear change of variable is an even power, absorbed by rescaling \(y\). This is one uniform choice of normalization. Without it the same branch divisor can describe a curve and a quadratic twist. For the two integral inputs \(L(F)\) equals 12 and 6 respectively.

For sextics there is a small uniqueness statement in characteristic greater than 3. Write
\[
 F=XY(X-Y)(aX^3+bX^2Y+cXY^2+dY^3).
\]
The two generator substitutions displayed above send the coefficient tuple to
\[
 (-d,-c,-b,-a),\qquad (-a,3a+b,-3a-2b-c,a+b+c+d).
\]
Invariance under the first forces any invariant linear functional to be of the form \(u(a-d)+v(b-c)\). Invariance under the second requires \(u=2v\). The harmonic sum equals \(6(2a+b-c-2d)\). This proves uniqueness up to a common scalar **among invariant linear normalizations on this four-dimensional space**. A nonsquare common scalar twists all curves together. The normalization is undefined on its zero locus.

## Extracting point counts directly

Given the polarized phase tables, a count can also be evaluated before reconstructing polynomial coefficients. For a finite extension \(k/\mathbb F_p\) of degree \(r\), choose any basis \(e_i\). Use auxiliary matrices of known field scalars
\[
 H_{ij}=\operatorname{Tr}_{k/\mathbb F_p}(e_i e_j),\qquad
 A_{ij}(a)=\operatorname{Tr}_{k/\mathbb F_p}(a e_i e_j).
\]
For a fixed \(a\in k\) sum
\[
 G(a)=\sum_{x\in V^r}\prod_{i,j}
 K_C(x_i,x_j)^{H_{ij}} K_B(x_i,x_j)^{-A_{ij}(a)},\qquad
 G_B=\sum_{x\in V^r}\prod_{i,j}K_B(x_i,x_j)^{H_{ij}} .
\]
These sums use the original phase tables and known scalar probes only. The indexing tuples are the coordinates of \(V\otimes k\). Changing basis merely permutes the tuples. The character \(\psi\circ\operatorname{Tr}\) remains nontrivial, even for extension degree divisible by \(p\), since the finite-field trace polynomial is a nonzero polynomial of degree less than \(|k|\).

For a symmetric form \(Q\) over \(k\), squaring the absolute value of its quadratic sum and changing variables to \(u=x-y,v=x+y\) gives \(|k|^n\,|\mathrm{rad}(Q)|\) by character orthogonality. Consequently a larger norm than \(|G_B|\) detects a root and contributes zero. Otherwise diagonalization gives
\[
 G(a)/G_B = \eta_k\big(\det(C-aB)/\det(B)\big)
           = \eta_k\big((-1)^n h(a)\big),
\]
where \(\eta_k\) is the quadratic character, extended by zero. The one-variable identity follows by replacing the square map by its fibre count \(1+\eta_k\), then scaling the summation variable. Thus each contribution is recovered with its sign. For the harmonically normalized double cover, multiply \(\eta_k(h(a))\) by \(\eta_k(a(a-1)/L(F))\). The nonzero scalar \(L(F)\) comes from three determinant ratios on the recovered forms. Adding \(|k|+1\) to the sum includes the unique point at infinity. This construction needs no coordinate action by unknown extension-field elements on the measured system.

For a smooth genus-two curve over \(\mathbb F_p\), let \(N_1,N_2\) be the two counts and \(a=p+1-N_1\). Its numerator is
\[
 1-aT+\tfrac12(a^2+N_2-p^2-1)T^2-paT^3+p^2T^4 .
\]
This follows by comparing coefficients of \(\exp(\sum_{r\ge1}N_rT^r/r)\) with the standard reciprocal form over \((1-T)(1-pT)\), as summarized by [Andrew Sutherland, Definitions and Notation, sections on the zeta function and L-polynomial](https://math.mit.edu/~drew/Definitions.html).

## Negative control

Over \(\mathbb F_3\), the cubics \(x^3-x+1\) and \(x^3-x^2+1\) give 7 and 5 points on their respective elliptic curves. The ordered measurements distinguish them despite equivalent triples. The two polynomials are reciprocals. The program finds an explicit unitary correspondence once the roles are erased. This demonstrates why an arbitrary choice of the point at infinity affects a proposed invariant, and why the anonymous construction above uses all three reference points.

## The reverse construction and its ambiguity

For a squarefree monic polynomial \(h\) of odd degree \(n\) with \(h(0)h(1)\ne0\), the construction realizes the branch divisor \(\{0,1,\infty\}\cup\{h=0\}\). Conversely, given a reduced divisor of \(2g+2\) geometric points on the projective line defined over the prime field and containing a distinguished triple of distinct rational points, take those three points to \(0,1,\infty\). The remaining points define a monic polynomial of degree \(2g-1\). This inverse construction realizes the marked branch divisor. The choice of twist of its double cover still requires attention.

Even a fixed polynomial can support several quantum systems. Keep the four roles marked, including the first delta and Fourier settings. For a fixed companion operator \(T\), any nonsingular symmetric pairing \(D\) with \(T\) self-adjoint satisfies
\[
 D(x,y)=D(1,xy)=\ell(u xy)
\]
for a unique unit \(u\) of the ring \(R=\mathbb F_p[t]/h(t)\). Indeed polynomials in \(T\) are self-adjoint. The perfect top-coefficient pairing identifies each linear functional with multiplication by a unique \(u\), and nondegeneracy makes that multiplication invertible. Every linear map commuting with \(T\) is determined by the image of 1, so the invertible ones act by multiplication by units \(r\). Their congruence action replaces \(u\) by \(r^2u\). This gives a residual set \(R^\times/(R^\times)^2\) of simultaneous congruence classes for the pair \((D,DT)\).

This classification also applies to unitary equivalence of the ordered measurement systems at a fixed nontrivial character. Unitary equivalence preserves the loop decoder, inducing an additive isomorphism taking the two polarized phase tables to each other. Over the prime field this is a linear isomorphism, and the character is faithful, so it implements simultaneous congruence. Conversely, a congruence gives a permutation unitary on the delta rays transporting both quadratic phases. Thus the extracted branch divisor forgets information even within this explicit family. This last result is an algebraic deduction, independent of the finite numerical tests.
