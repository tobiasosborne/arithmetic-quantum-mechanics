# The curve inside four quantum measurements

This is an independent derivation for the greenfield proposal. It concerns a specified family of quantum measurements. No novelty or project admission is claimed. Run `python3 geometry.py` with Python 3 and SymPy, keeping `global_pair.py` in the same folder. The reference output is in `geometry-results.txt`.

## Statement

Let \(k=\mathbb F_p\) for an odd prime \(p\), and let
\[
 f(t)=t^3+a t^2+b t+c,\qquad f(0)f(1)\ne0.
\]
Assume the cubic is separable for the smooth-curve conclusion. In \(V=k[t]/(f)\) with coordinates \(1,t,t^2\), use the symmetric forms
\[
 B(x,y)=[t^2](xy),\qquad C(x,y)=[t^2](txy)
\]
with products reduced modulo \(f\). Use four ordered settings on \(\ell^2(V)\), the delta basis and the three bases
\[
 |S,j\rangle(x)=d^{-1/2}\psi(x^TSx/2+j^Tx),
 \quad S=0,B,C,\quad j\in V,\qquad d=p^3,
\]
where \(\psi\) is a common nontrivial additive character. Outcomes inside each setting are anonymous rank-one projectors. All three finite slopes are compared against delta and the Fourier setting \(S=0\).

The collection of complex four-projector traces with shared outcomes determines a projective curve isomorphic over \(k\) to the smooth projective model of \(y^2=f(t)\). Here the decoder receives no arithmetic labels, scalar phase unit, polynomial, or choice of volume form. It can also be given the four sets of rays in arbitrary common Hilbert coordinates, since those supply the trace data. The decoder uses instrument roles and the ability to reuse a given output. Ordinary destructive transitions between bases would lose the relevant phases.

## Recover the additive group and two forms

Choose an origin outcome \(P_o\) in delta and an arbitrary Fourier outcome \(F\). For a ray projector \(G\) in one of the finite settings and any delta outcome \(P_x\), form
\[
 h_G(x)=d^2\operatorname{Tr}(P_xG P_oF).
\]
This is independent of the phases of all four rays. If the hidden labels on \(G,F\) are \(j,\ell\), the defining amplitudes give
\[
 h_G(x)=\psi\!\left(\tfrac12(x^TSx-o^TSo)+(j-\ell)^T(x-o)\right).
\]

Let \(G\) range over the Fourier setting. The row indexed by \(P_x\) is the list of all additive characters evaluated at \(x-o\), in some common order. The rows are distinct because for nonzero \(x-o\), the pairings with the possible \(j-\ell\) range over the field. Componentwise multiplication of rows recovers the additive group of displacements, with identity the row of \(P_o\). Over the prime field this is the full vector space structure. Changing the origin shifts the torsor of delta outcomes while leaving its vector space of displacements isomorphic.

Take any single ray \(G\) in either remaining setting. In the recovered row coordinates write \(h_G(v)\) for its value at displacement \(v\). Polarization gives
\[
 \frac{h_G(v+w)}{h_G(v)h_G(w)}=\psi(v^TSw).
\]
Thus the two settings determine symmetric bilinear forms \(B,C\) taking values in the same line \(L=\mu_p\), with phase multiplication as addition and exponentiation by \(k\) as scalar multiplication. Choosing a primitive root of unity identifies \(L\) with \(k\). A different root multiplies both displayed Gram matrices by one common nonzero scalar. The choice of \(o,F\), and the rays used to recover \(B,C\) disappears on polarization. An arbitrary basis of the recovered vector space is sufficient.

## A coordinate-free double cover

Consider the following two quadrics in \(\mathbb P(V\oplus M)\) with \(M=\det(V^*)\otimes L^{\otimes 2}\):
\[
 B(v,v)=0,\qquad Y^{\otimes 2}=\det(B)\otimes C(v,v).
\]
The determinant of a ternary symmetric form with values in \(L\) belongs to \((\det V^*)^{\otimes2}\otimes L^{\otimes3}\), so the second equation takes values in \(M^{\otimes2}\). Both equations are homogeneous of degree two.

In numbers, under \(B'=\lambda A^T B A\), \(C'=\lambda A^T C A\), the right hand side becomes
\[
 \det(B')C'(v,v)=(\lambda^2\det A)^2\det(B)C(Av,Av).
\]
The map \([v:Y']\mapsto[Av:Y'/(\lambda^2\det A)]\) identifies the two constructed curves. The determinant factor removes the possible quadratic twist from changing the unit of phase. The construction uses no fitted polynomial.

## Identify the curve explicitly

In the original coordinates the companion matrix of multiplication by \(t\) and the form matrices are
\[
 T=\begin{pmatrix}0&0&-c\\1&0&-b\\0&1&-a\end{pmatrix},\qquad
 B=\begin{pmatrix}0&0&1\\0&1&-a\\1&-a&a^2-b\end{pmatrix},
 \qquad C=BT.
\]
These formulas follow by reducing \(t^3,t^4,t^5\) modulo \(f\). In particular \(\det B=-1\), \(\det C=c\) and \(\det(C-B)=f(1)\). The endpoint assumptions ensure all three differences of finite slopes are nonsingular. The quadratic-sum calculation in [the companion note](README.md) then proves that every pair of bases is mutually unbiased.

For \(v=(u,z,w)\) change coordinates to \(r=z-aw\), \(S=bw-2u\). This is invertible in odd characteristic. Direct substitution yields
\[
 B(v,v)=r^2-wS,\qquad \det(B)C(v,v)=rS+a r^2+b rw+c w^2.
\]
The recovered model in \([w:r:S:Y]\) is therefore
\[
 r^2=wS,\qquad Y^2=rS+a r^2+b rw+c w^2.
\]
On \(w=1\) it is exactly \([1:t:t^2:y]\), with \(y^2=f(t)\). At \(w=0\) there is one point \([0:0:1:0]\). On \(S=1\) the local equations are \(w=r^2\) and \(Y^2=r(1+a r+b r^2+c r^3)\), smooth at that point since the coefficient of \(r\) is 1.

For a direct projective isomorphism take plane coordinates \([X:Z_1:Z]\) satisfying
\[
 Z_1^2 Z=X^3+aX^2 Z+bX Z^2+c Z^3.
\]
Away from infinity send this point to \([Z^2:XZ:X^2:Z_1 Z]\). Near infinity use \(Z_1=1\) and \(D=1-aX^2-bXZ-cZ^2\). Since \(Z=X^3/D\), dividing the four coordinates by \(X^2\) gives
\([X^4/D^2:X^2/D:1:X/D]\), regular at the origin. Conversely \([w:r:S:Y]\mapsto[r:Y:w]\) off infinity extends near infinity on \(S=1\) by setting \(U=1+a r+b r^2+c r^3\), hence \(r=Y^2/U\). After dividing by \(Y\), the map is \([Y/U:1:Y^3/U^2]\). These maps agree with the inverse affine charts and send the two infinity points to each other.

## Observable output and limitations

Counting the double cover over each projective point of the conic gives
\[
 a_p=p+1-\#E(\mathbb F_p)
 =-\sum_{[v]\in\mathbb P(V),\ B(v,v)=0}
    \eta_p\big(\det(B) C(v,v)\big).
\]
Indeed, the conic \(r^2=wS\) has \(p+1\) rational points. A representative on each line contributes \(1+\eta_p\) solutions above it, including a single solution at a branch point. The summand is invariant under scaling the representative and under the changes of coordinates and phase unit above. The same count over extensions of the recovered curve gives its whole sequence of local point counts.

The prime-field assumption matters. A single additive character over a nonprime field directly reveals only a prime-field-valued trace pairing. A larger scalar structure requires separate data or a reconstruction theorem. The algebraic identification of the quadrics is valid over any field of odd characteristic once the two forms over that field are supplied. Erasing the *order of the settings* also changes the problem, as the reciprocal pair in [the experiment](README.md) illustrates.

## Verification

The exact script `geometry.py` constructs fresh vector columns, independently scrambles each outcome set, rephases outcome vectors and coordinate rows, and uses an arbitrary primitive phase unit in each trial. The decoder receives only the phase exponents of four-projector traces. It reconstructs the additive group by row multiplication and the forms by polarization. Projective counting on the resulting two quadrics agrees with separate point counting on the cubics for 27 trials across \(p=3,5,7\) and \(a=0,1,-1\) in \(f_a(t)=t^3+a t^2-(a+1)t+1\). The script also checks the symbolic identity for arbitrary \(a,b,c\) and direct projective counts at every odd good prime through 47. See [the captured results](geometry-results.txt). These calculations establish no efficiency bound or robustness to shot noise.
