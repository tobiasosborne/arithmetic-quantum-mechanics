# A global family with identical three-setting experiments

These are independent working notes and an exact finite experiment. No novelty or project admission is claimed. Run `python3 global_pair.py` with Python 3 and SymPy. The reference output is in `results.txt`.

## The family

Use the monic cubics

\[
 f_a(t)=t^3+a t^2-(a+1)t+1,\qquad E_a:y^2=f_a(t).
\]

All have \(f_a(0)=f_a(1)=1\). At \(a=0,1,-1\), the cubic discriminants are respectively \(-23,-31,-23\). The projective curves are smooth at every odd prime outside the corresponding discriminant, and each has one point at infinity. To see the only affine singularities require a simultaneous root of \(f_a\) and \(f'_a\), use the partial derivative \(2y\). At infinity \([0:1:0]\), the partial derivative with respect to the homogenizing coordinate is 1.

Fix any finite field \(k\) of odd characteristic, a nontrivial additive character \(\psi\), and write \(d=|k|^3\). Use coordinates \(1,t,t^2\) in the three-dimensional space \(V=k[t]/(f_a)\). Let \(B(x,y)=[t^2](xy)\) and \(C(x,y)=B(x,ty)\), taking remainders modulo \(f_a\). These matrices have integer models

\[
 B=\begin{pmatrix}0&0&1\\0&1&-a\\1&-a&a^2+a+1\end{pmatrix},
 \quad T=\begin{pmatrix}0&0&-1\\1&0&a+1\\0&1&-a\end{pmatrix},
 \quad C=BT.
\]

Define four settings on \(\ell^2(V)\), the delta basis \(\infty\) and the three bases

\[
 |S,j\rangle(x)=d^{-1/2}\psi(x^TSx/2+j^Tx),\quad S=0,B,C,\quad j\in V.
\]

A setting consists of its unordered rank-one projectors. Every outcome name and every phase of a vector may be discarded. The four settings are ordered unless stated otherwise. The zero setting is Fourier. Character orthogonality proves each family is an orthonormal basis. All pairs are mutually unbiased because the finite slope differences are nonsingular. Indeed for any nonsingular symmetric \(Q\), completing the square removes the linear term in a Fourier coefficient, and the quadratic sum has modulus \(\sqrt d\) by the difference calculation below.

## Triple equivalence is integral

Each corresponding triple across any two parameters is related by a unitary, with a different unitary allowed for each triple. Subtracting a finite slope means applying its inverse diagonal chirp. Fourier transformation interchanges \(\infty,0\) and sends each nonsingular slope \(S\) to \(-S^{-1}\), by completing the square. These operations bring each triple to the ordered form \((\infty,0,Q)\). For the triples in their original order the four matrices are

\[
 B,\quad C,\quad C-B,\quad B^{-1}-C^{-1}.
\]

Their respective determinants are \(-1,1,1,-1\). The first three have first rows \((0,0,1),(0,1,-a),(0,1,-a-1)\). The inverse of the fourth has second row \((-1,0,-a)\). In each case we have an integral coordinate \(e\) of norm zero paired to another signed coordinate \(h\) with pairing 1. Subtract multiples of these two coordinates from the remaining coordinate to make it orthogonal to the plane. This is integral since the plane has determinant \(-1\). The Gram matrix becomes

\[
 \begin{pmatrix}0&1\\1&m\end{pmatrix}\oplus [u],\qquad u=-\det Q\in\{1,-1\}.
\]

If \(z\) is the orthogonal coordinate and \(\delta\in\{0,1\}\) is the parity of \(m\), the simultaneous replacements

\[
 h\mapsto h+\delta z-\tfrac12(m+\delta^2u)e,\qquad z\mapsto z-\delta u e
\]

give the hyperbolic plane plus \([u]\) by an integral unimodular transformation. Dualize the last matrix if the computation used its inverse. Each triple therefore has an integral congruence with its counterpart, uniform across all odd primes and finite extensions. A change of variables in \(V\) realizes such a congruence unitarily and preserves delta and Fourier settings as sets. No compatible choice for all four settings follows.

## Detecting the curve with coherent experiments

The following data require the ability to estimate complex cyclic traces of projectors, for instance by a controlled cyclic permutation on prepared pure states and measurements of both ancilla quadratures. Destructive sequential projective measurements starting from a prepared basis state only see the same uniform pair transitions between different settings. The coherent resource is essential to this test.

Use a fixed delta outcome \(P_o\) and any fixed Fourier projector \(F\). For any projector \(G\) of any finite setting form

\[
 h_G(x)=d^2\operatorname{Tr}(P_xG P_oF).
\]

All factors have unit modulus after normalization. In hidden coordinates, if \(G\) has slope \(S\) and label \(j\), and \(F\) has label \(\ell\), this is

\[
 \psi\!\left((x^TSx-o^TSo)/2 + (j-\ell)^T(x-o)\right).
\]

In particular for a uniformly chosen Fourier projector \(J\), the average of \(h_J(x)h_J(x')\) is the indicator of \(x+x'=2o\). For fixed rays \(G_B,G_C\), let \(H_G=h_G(x)h_G(x')\). Draw \(x,x'\) independently uniformly from delta outcomes, and \(J\) uniformly from Fourier outcomes. Define

\[
 U=d\,\mathbb E[H_J H_{G_B}],\quad W=d\,\mathbb E[H_J H_{G_B}H_{G_C}].
\]

These are products of four and six four-projector loops, with only the stated label identifications. They require no access to the hidden additive structure. Averaging over \(J\) forces \(x'=2o-x\), canceling each remaining linear term, so

\[
 U=L(B),\quad W=L(C+B),\qquad
 L(Q)=d^{-1}\sum_{v\in V}\psi(v^TQv).
\]

For symmetric \(Q\), expand the squared modulus of the unnormalized sum into pairs and use \(v=w+z\). The inner sum over \(w\) vanishes unless \(Qz=0\), when it equals \(d\). Hence \(|L(Q)|^2=|\ker Q|/d\). For nonsingular forms, diagonalization and the identity \(\#\{x:x^2=y\}=1+\eta(y)\) for the quadratic character \(\eta\), extended by zero, give \(L(Q)/L(B)=\eta(\det Q/\det B)\). The scalar identity follows by replacing \(y\) with \(c^{-1}y\) in \(\sum_y\eta(y)\psi(cy)\).

Over \(\mathbb F_3\), the ratio \(W/U\) therefore equals \(-\eta(f_a(-1))\) in the nonsingular case, since \(\det(T+I)=-f_a(-1)\). If singular, its modulus exceeds 1, indicating \(\eta(f_a(-1))=0\). Only three inputs occur in the point count. Two, 0 and 1, are fixed by the family. Thus

\[
 a_3(E_a)=4-\#E_a(\mathbb F_3)=-2-\eta(f_a(-1)).
\]

The program computes the observable directly from anonymized basis entries and compares against separate point counts. Five independently scrambled trials per parameter agree exactly for \(\psi(t)=e^{2\pi it/3}\).

| Parameter | Signal/control | Trace at 3 | Points at 3 |
|---:|---:|---:|---:|
| 0 | −1 | −3 | 7 |
| 1 | \(-i\sqrt3\) | −2 | 6 |
| −1 | 1 | −1 | 5 |

The count is read within this specified family. The sums are exact ideal expectations. No efficient sample-complexity claim is implied. Over a general odd prime field one may replace \(H_{G_B}\) in the signal by \(H_{G_B}^{-b}\), obtaining \(L(C-bB)\) for any prime-field element \(b\). Integer powers alone access only prime-field coefficients over a nonprime field.

## Why the mismatches persist

At \(q=3^r\), reduce the integer trace \(a_q(E_a)=-\sum_x\eta_q(f_a(x))\) modulo 3. Since \(\eta_q(y)=y^{(q-1)/2}\) in the field and the degree of \(f_a^{(q-1)/2}\) is below \(2(q-1)\), the field sum retains only the monomial of degree \(q-1\), with the two minus signs canceling. Its coefficient in

\[
 f_a(x)^{(q-1)/2}=\prod_{j=0}^{r-1} f_a(x^{3^j})
\]

is \(a^r\). All base-three digits of \(q-1\) are 2. In the least digit, only the exponent 2 from the choices \(0,1,2,3\) is possible. Continue by induction. Hence \(a_q(E_a)\equiv a^r\pmod3\). The parameter-zero trace differs from each of the other two over every extension of \(\mathbb F_3\), even though all corresponding triples are equivalent there. The program counts points independently through \(r=7\) and checks the recurrence with characteristic polynomial \(X^2-a_3 X+3\) at these lengths. The elementary residue proof carries the unbounded mismatch.

## What changes if the settings themselves are anonymous?

For an ordered quartet, the \(h_J(x)\) as \(J\) ranges over Fourier form the character table of \(x-o\) with permuted columns. Pointwise row multiplication therefore recovers addition with origin \(o\). Polarizing each \(h_{G_S}\) by division along this group law gives \(\psi(v^TSw)\). Nondegeneracy of \(B\) makes \(T\) the unique operator satisfying \(\psi(v^TBTw)=\psi(v^TCw)\) for every \(v,w\). Over the prime field this determines the characteristic polynomial up to the recovered change of coordinates.

At 3, \(f_0\) is irreducible, whereas \(f_1=(t+1)(t^2+1)\). Normalizing every one of the 24 orders gives zero prime-field eigenvalues for the first diagram and one for the second. They remain distinct with anonymous settings. By contrast, \(f_{-1}(t)=t^3 f_0(1/t)\). Their quotient algebras are isomorphic by inversion of \(t\) over the integers and under reduction. The traces still differ when instrument choices have an order. At 3, reordering the parameter-minus-one settings as \((B,C,0,\infty)\), then normalizing to first two settings \((\infty,0)\), gives a simultaneous congruence with the parameter-zero quartet. The program exhibits this additional equivalence. A trace of the curve in this family cannot generally be recovered after erasing all instrument roles.

The [intrinsic double-cover construction](geometry.md) extracts the curve itself from the unlabelled loop data for any monic cubic at odd prime level.
