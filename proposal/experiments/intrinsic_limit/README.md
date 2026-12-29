# Which arithmetic survives forgetting the measurement order?

This is a self-contained experiment and derivation for the greenfield proposal. It makes no claim of novelty.

**Finding.** Even a coherent observer can fail to recover the specific elliptic trace attached to a polynomial when the order of the four measurements has been erased. One example below matches every corresponding ordered triple, and its entire unmarked quadruples are simultaneously unitarily equivalent. The elliptic traces have different absolute values. An intrinsic replacement is a six-element packet of arithmetic data. A second replacement is a single, explicitly constructed invariant polynomial.

Run with Python 3.9 or later and the standard library only.

    python3 intrinsic_limit.py
    python3 -O intrinsic_limit.py | diff -u results.txt -

The output in [results.txt](results.txt) comes from the optimized run. Every check uses exact integers. The tested measurement phases are exponents of a fixed primitive root, represented modulo the prime. All cubic coefficient tuples omit the leading one and start with the constant term.

## Model and observables

Write \(V_f=\mathbb F_p[t]/f\) for monic \(f\) of degree \(n\), with \(p\) odd. Put \(\ell_f(x)=[t^{n-1}]x\) on the power-basis representative and

\[
 B_f(x,y)=\ell_f(xy),\qquad C_f(x,y)=\ell_f(txy).
\]

Use the coordinate rays \(\infty\) of \(\ell^2(V_f)\) and three further sets of rays, indexed by \(S=0,B_f,C_f\). Their coefficients are
\[
  \langle x|S,k\rangle=|V_f|^{-1/2}
  \zeta^{S(x,x)/2+k(x)},\qquad k\in V_f^*,
  \qquad \zeta=\exp(2\pi i/p).
\]
Assume \(f(0)f(1)\ne0\). The three differences \(B_f,C_f,C_f-B_f\) are nonsingular. The first is anti-triangular with ones on its anti-diagonal, and the other two are it times multiplication by \(t\) or \(t-1\). Every inter-setting transition probability is \(1/|V_f|\). For the non-coordinate pairs, square the modulus of the quadratic sum and translate one variable by the other. The sum in the base variable vanishes for every nonzero displacement by nonsingularity.

Coherent access here means exact complex traces of projector words, for example through a cyclic permutation on several prepared copies with an interferometric control. No outcome names, vector phases, or coefficient basis need be supplied. Such access is stronger than repeating destructive projective measurements starting from the maximally mixed state. The latter data are identical for these systems, even with adaptive setting choices.

With the four *roles* supplied, pick an arbitrary coordinate origin \(o\) and a Fourier reference ray \(r\). Set
\[
 h_v(x)=|V_f|^2\,\mathrm{Tr}(P_xP_vP_oP_r).
\]
For Fourier \(v\), the rows \((h_v(x))_v\) are precisely a character table with shifted origin and independently permuted rows and columns. Multiplication of rows determines addition, denoted \(\oplus\). For any ray \(v\) of either chirped basis,
\[
 K_v(x,y)=h_v(x\oplus y)/(h_v(x)h_v(y))
          =\zeta^{S(x-o,y-o)}.
\]
Thus \(K_B(x,Ty)=K_C(x,y)\) determines multiplication by \(t\) on that additive group. No discrete logarithm and no choice of root are needed for column matching. The minimal polynomial is \(f\), since \(1,t,\ldots,t^{n-1}\) is a basis in the original model. Simultaneously complex-conjugating all the loop data leaves the decoded operator unchanged.

The code reconstructs the cubic using only these tables, with scrambled outcomes and independent row and column phase gauges. It tests the unique monic cubic annihilating the decoded additive map. This is a reconstruction on the stated family, with ideal coherent data. It does not certify that an arbitrary four measurements come from this family.

## Two exact failures of unmarked reconstruction

### Keeping both coordinate and Fourier settings marked still leaves the reciprocal ambiguity

Let
\[
 f=t^3+t^2-1,\qquad g=u^3-u-1=-u^3 f(1/u).
\]
The integral substitution \(\phi(u)=t^{-1}=t^2+t\), \(\phi(u^2)=1+t\) has determinant \(-1\). On \(1,u,u^2\) one checks \(\ell_g(z)=\ell_f(t\phi(z))\). Consequently \(B_g=\phi^*C_f\) and \(C_g=\phi^*B_f\). The permutation unitary \(|x\rangle\mapsto|\phi(x)\rangle\) fixes the coordinate and Fourier roles and exchanges the two remaining settings. This works over every odd prime. Both cubics are irreducible modulo 3. There \(y^2=f(t)\) has 3 projective points and \(y^2=g(u)\) has 1. Their traces \(p+1-\#E(\mathbb F_p)\) are \(1\) and \(3\).

### All ordered triples can agree while the unmarked *whole* agrees too

Use
\[
 f=t^3-t^2-5t+4,\qquad g=u^3-4u^2-2u+1.
\]
Now \(g(u)=-u^3f(1-1/u)\). The substitution
\(\phi(u)=(1-t)^{-1}=5-t^2,\ \phi(u^2)=21+t-4t^2\)
has determinant \(1\). On the same three basis elements one checks
\(\ell_g(z)=\ell_f((t-1)\phi(z))\). Hence
\[
 B_g=\phi^*(C_f-B_f),\qquad C_g=-\phi^*B_f.
\]
The monomial unitary
\[
  U|x\rangle=\zeta^{B_f(\phi x,\phi x)/2}|\phi x\rangle
\]
takes the ordered list \((\infty,0,B_g,C_g)\) to \((\infty,B_f,C_f,0)\), with Fourier-frequency labels transformed by \(\phi^{-T}\). This is one coherent transformation for all the measurements. The arithmetic identities reducing the forms are integral, so the equivalence works at every odd prime. At \(p=5\), all 46,875 finite-setting amplitude entries match exactly. Both quotient rings are fields of size 125. The two projective point counts are 5 and 9, so the traces are \(+1\) and \(-3\).

All corresponding *ordered* triples also agree over every odd prime, as follows.

* For triples containing \(\infty\), subtracting the first finite slope by a diagonal quadratic unitary leaves the pair \(0,Q\), with \(Q=B,C,C-B\). The determinants are respectively \(-1,f(0),f(1)\) or \(-1,g(0),g(1)\) in degree three. The two lists are \((-1,4,-1)\) and \((-1,1,-4)\). In each pair the determinants agree up to a nonzero square. Each form has \(e_0\) isotropic, paired to 1 with \(e_2\) for \(B\) or \(e_1\) otherwise. Replacing that partner \(w\) by \(w-Q(w,w)e_0/2\) and orthogonalizing the remaining coordinate gives the hyperbolic plane plus the line \(-\det Q\). The basis-change determinant is \(\pm1\). Rescaling the last line yields the required congruences.
* For the all-finite triple, the displayed \(U\) cyclically permutes the settings. Every ordered triple with nonsingular differences is unitarily reducible to \((\infty,0,Q)\). Subtract a finite slope and use the Fourier transform, which interchanges \(\infty,0\) and sends each nonsingular \(S\) to \(-S^{-1}\) by completing the square. A cyclic permutation of the normalized triple, \((0,Q,\infty)\), normalizes to \((\infty,0,Q^{-1})\). Since \(Q^{-1}\) is congruent to \(Q\), the cyclic reordering is itself unitarily implemented.

These triple equivalences are allowed to depend on the omitted measurement. Any single unitary aligning all four *ordered* settings would contradict the loop decoder, since its recovered cubics differ modulo 5.

## What survives without the four roles

Let \(T=B^{-1}C\) in an ordered chart. Exchanging the first two settings gives \(BC^{-1}\), which is similar to \(T^{-1}\). Exchanging the middle two subtracts \(B\) and gives \(I-T\). Exchanging the last two gives \(T^{-1}\) directly. These adjacent transpositions generate every reordering. Hence the eigenvalue divisor in the projective line is defined up to the six fractional-linear maps generated by \(z\mapsto 1-z\) and \(z\mapsto z^{-1}\). The Klein four subgroup acts trivially on the similarity class. An ordering modulo this subgroup suffices to recover the particular monic polynomial. Special symmetric divisors can need fewer markings.

Two intrinsically meaningful constructions follow.

1. **Keep the packet.** For each of the six transformations \(m\), take the monic polynomial \(\det(xI-m(T))\). The multiset, including multiplicity, is independent of the order. The elliptic traces for the second pair modulo 5 are twice \(+1\) and four times \(-3\). For squarefree odd-degree \(f\), one can alternatively adjoin all three punctures \(0,1,\infty\) to its root divisor and take the double cover \(y^2=x(x-1)f(x)\). A change of chart can change its quadratic twist, but over \(\mathbb F_{p^2}\) the constant twisting factor is a square.
2. **Use an invariant rational function.** Define
   \[
    J(T)=(T^2-T+I)^3[T^2(T-I)^2]^{-1},\qquad H(u)=\det(uI-J(T)).
   \]
   Direct substitution shows that \(J\) is fixed by both generating maps. Thus \(H\) is exactly invariant. If squarefree, it gives a monic curve \(y^2=H(u)\) without choosing a twist or an ordering. This construction may lose information, since it can forget relative choices between different roots and can make distinct roots coalesce. It is an invariant, with no assertion of completeness.

For the reciprocal pair, \(H=u^3-25u^2+167u-343\), giving trace \(-1\) modulo 3. For the cyclic pair, \(16H=16u^3-573u^2+6336u-21952\), giving trace \(1\) modulo 5. The code checks the integral determinant polynomials at four integer inputs, enough to certify their coefficients in degree at most three. It also recomputes \(H\) directly for all 24 orderings of both examples.

## A positive experiment with all four roles erased

Run with the same standard-library Python.

    python3 -B unmarked_probe.py
    python3 -B -O unmarked_probe.py | diff -u unmarked_results.txt -

The two monic cubics
\[
 f(t)=t^3-t+1,\qquad g(t)=t^3-3t^2+2t+1=f(t-1)
\]
give *isomorphic input curves*, even over the integers. Their cubic algebras are also isomorphic by the same translation. They both take the value 1 at the two calibration points 0 and 1.

The three ordered triples containing the coordinate setting agree by the same explicit congruence argument as above. For the remaining triple the form to compare is \(Q=B^{-1}-C^{-1}\). Its inverse is \(B\,T(T-I)^{-1}\), satisfying
\[
 Q^{-1}(t,t)=\ell_f(t^3/(t-1))=0,\qquad
 Q^{-1}(t,1)=\ell_f(t^2/(t-1))=-1.
\]
Indeed \((t-1)^{-1}=-(f(t)-f(1))/(t-1)\) in the quotient and \(f(1)=1\). These identities also hold with \(g\) in place of \(f\). The determinants match because those of \(B,C,C-B\) match. Split off a hyperbolic plane as above and dualize the congruence. This works over every odd prime, and the basis changes in the forms can be chosen over \(\mathbb Z[1/2]\).

The program checks each of the 24 orders separately. It randomly permutes rays and changes phase gauges. No order, polynomial, or outcome labels are passed from the generator to the decoder. For a finite slope pair \(S,R\), the generator computes the overlap of their rays by completing the square. In the exponent of the four-projector loop the corresponding Gauss phase cancels. The coordinate setting is handled directly. The second setting supplies three independent columns by sampling until all rows have distinct signatures in \(\mathbb F_p^3\). Those signatures become coordinates. One column from each remaining setting determines the associated quadratic form by polarization. All rows must satisfy the fitted quadratic and linear terms. The code checks that a corrupted loop is detected.

The resulting unmarked polynomials are
\[
 H_f(u)=u^3-7u^2-u-1,\qquad H_g(u)=u^3-25u^2+167u-343.
\]
At 13, both input cubics are irreducible, both input curves have 19 projective points, and the two unmarked outputs have 21 and 15 points respectively. Their traces are \(-7\) and \(-1\). Full output is in [unmarked_results.txt](unmarked_results.txt).

**Interpretation.** The unmarked measurement diagrams can remember the placement of a root divisor relative to a calibration triple even when the input curves and their finite algebras are isomorphic. A proposed quantization of an abstract curve would have to prove independence of this extra structure, or to declare this placement part of its input.
