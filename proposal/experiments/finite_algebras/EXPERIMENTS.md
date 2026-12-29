# Reading finite arithmetic by coherent experiments

The constructions here are mathematical proposals with exact finite checks. No external classification theorem is needed for the rank calculations below. An ideal experiment can prepare repeated copies of selected rays, apply reversible linear combinations on registers in calibrated coordinates, and read the named rank-one measurements. Access to destructive measurements alone would be a different model.

## 1. Two copies distinguish three 49-dimensional systems

Fix \(p=7\), \(V=\mathbb F_7^2\), \(D=49\) and \(\zeta=e^{2\pi i/7}\). Consider four measurements. The first is the coordinate basis. The other three have rays
\[
 h_{S,k}(x)=D^{-1/2}\zeta^{x^t Sx/2+k^t x},\qquad S=0,B,C.
\]
Use \(B=\left(\begin{smallmatrix}0&1\\1&s\end{smallmatrix}\right)\) and \(C=\left(\begin{smallmatrix}1&s\\s&s^2-d\end{smallmatrix}\right)\), the pairings taking the \(t\)-coefficient of \(xy\) and \(txy\) in \(R=\mathbb F_7[t]/(t^2-st+d)\). Different settings have no shared outcome names. In this experiment we know the roles of the four settings.

The coordinate and Fourier pair supplies the same calibration in every world. A chosen Fourier ray \(f\) fixes phases of the coordinate kets by requiring its amplitudes to be flat positive. The normalized transition table then recovers the additive group of coordinates by multiplying rows pointwise after dividing by a chosen origin row. A new origin just translates a quadratic phase and introduces a character. This calibration assumes coherent access or characterization of the reference pair. An arbitrary character on the \(B\) ray and arbitrary permutations of the \(C\) outcomes are immaterial.

For nonzero \(u=a^2+b^2\), take two copies of the same ray from \(B\). Apply the unitary whose action on wavefunctions is pullback along
\[
 (m,y)\longmapsto(am+by,\;bm-ay).
\]
Its determinant on the two register indices is \(-u\). For a ray \(h_{B,k}\) the output factors into a ray \(h_{uB,(a+b)k}(m)\) and a ray \(h_{uB,(b-a)k}(y)\), since the mixed terms cancel. Discard the second register and measure \(C\) on the first. Repeat independently using the same input ray. The probability of equal readouts is
\[
 M(u)=\frac{|\ker(C-uB)|}{D}.
\]

To see this identity, the readout probabilities are squared Fourier amplitudes of a normalized quadratic phase, shifted by a character. For a finite abelian label group \(W\) and unit-modulus phase \(Q\) with bicharacter \(b(v,w)=Q(v+w)/(Q(v)Q(w))\), let \(N=\{v:b(v,w)=1\;\forall w\}\). Expanding a squared normalized Fourier amplitude at \(\chi\) and setting \(v=x-y\) yields
\[
 |\widehat Q(\chi)|^2
  =\frac{1}{|W|^2}\sum_{v,y}Q(v)b(v,y)\overline{\chi(v)}
  =\frac{1}{|W|}\sum_{v\in N}Q(v)\overline{\chi(v)}.
\]
Here \(\widehat Q(\chi)=|W|^{-1}\sum_x Q(x)\overline{\chi(x)}\). On \(N\) the function \(Q\) is a character. The probabilities are therefore either zero or \(|N|/|W|\). Their sum is one, so the collision probability is also \(|N|/|W|\).

Take \((a,b)=(1,1)\) for \(u=2\), and \((1,3)\) for \(u=3\). All gates are fixed before the choice of world. The following exact values are obtained in `moments.py`.

| World | \((s,d)\) | \(M(2)\) | \(M(3)\) |
|---|---|---|---|
| \(\mathbb F_{49}\) | \((2,2)\) | \(1/49\) | \(1/49\) |
| \(\mathbb F_7\times\mathbb F_7\) | \((1,1)\) | \(1/49\) | \(1/7\) |
| \(\mathbb F_7[\epsilon]/\epsilon^2\) | \((4,4)\) | \(1/7\) | \(1/49\) |

For a separate postselected control, start with \(u\) copies of the ray \(h\) and coherently project onto the subspace with all computational readings equal. Project the last \(u-1\) registers onto \(f\). The normalized amplitude at coordinate \(x\) on the remaining register is \(h(x)^u/f(x)^{u-1}\), which has the same chirp matrix \(uB\). The success probability of this control is \(D^{-2(u-1)}\). The two-copy method succeeds deterministically.

## 2. A universal rank experiment

Use the finite \(\mathbb F_p\)-algebra construction in `README.md` with \(V=R\oplus\widehat R\), \(D=|V|\), or any finite \(\mathbb F_p\)-vector space equipped with quadratic phases. Treat additive characters as exponents in \(\mathbb F_p\) with a fixed primitive root. Write \(B_i:V\to V^*\) for the symmetric polar matrices of the available chirp settings. No division by 2 is needed. The hyperbolic phases \(Q_i(x,\lambda)=\lambda(a_i x)\) work also at \(p=2\). The settings denoted \(0\) and \(1\) are the Fourier and perfect-pairing settings.

**Target.** For any known symmetric \(m\times m\) matrices \(A_i\) over the prime field, measure the nullity of
\[
 S=\sum_i A_i\otimes B_i.
\]

Write each \(A_i\) as a sum of row squares \(l^t l\). This is always possible by using the coordinate rows and expanding \((e_j+e_k)^t(e_j+e_k)\), then subtracting the two diagonal squares. Integer repetition realizes every prime-field coefficient. Let \(h\) be the total number of rows, and \(i(j)\) the setting associated to row \(l_j\).

1. Prepare \(m\) registers in the flat Fourier ray and \(h\) more in selected rays of settings \(i(j)\). Use the same choices on repetition.
2. Apply the reversible shear on wavefunctions, replacing \(y_j\) by \(y_j+l_jx\) with \(x\in V^m\) unchanged.
3. Read the \(h\) registers \(y\) in the coordinate basis and the \(m\) registers \(x\) in the Fourier basis. Record the entire joint outcome.

The marginal on \(y\) is uniform. Conditioned on \(y\), the phase of \(x\) is quadratic with polar matrix \(S\). The linear term depends affinely on \(y\). By the Fourier calculation above, the joint distribution is uniform on an affine subspace with
\[
 \Pr[\text{two full readouts coincide}]
   =p^{\dim\ker S}\,D^{-(m+h)}.
\]
No projection onto a rare branch is needed. One can also infer the support dimension by fitting the affine span of the samples in calibrated coordinates. For a uniform affine support of dimension \(s\), the probability that \(N\) samples fail to span it is at most \((p^s-1)p^{-(N-1)}/(p-1)\). Condition on the first point and take a union bound over linear hyperplanes for the remaining differences. This quantifies ideal shot cost for one query. Calibration, gate cost, robustness under noise and the number of queries are separate issues.

For a rectangular pencil \(H=\sum_i U_i\otimes B_i\), use coefficient matrices \(\left(\begin{smallmatrix}0&U_i\\U_i^t&0\end{smallmatrix}\right)\). The resulting symmetric matrix has rank \(2\operatorname{rank}H\) over any characteristic, by its two separate output blocks. A perfect \(B_1\) allows the experiment to test dimensions of solution spaces involving \(T_i=B_1^{-1}B_i\) by multiplying each output equation with \(B_1\).

## 3. Count points from the same settings

Let \(a_1,\ldots,a_s\) generate \(R\) as a unital \(\mathbb F_p\)-algebra. Fix \(K=\mathbb F_{p^k}\) and a tuple \(u_1,\ldots,u_s\) in \(K\). Use known prime-field matrices \(U_i\) of multiplication by \(u_i\) in any common basis of \(K\). Ask whether there is a nonzero \(\mathbb F_p\)-linear map \(L:K\to V\) with
\[
 T_i L=L U_i\quad\text{for all }i.
\]
This is a rectangular pencil test. With the columns of \(L\) stacked, its blocks after multiplying by the perfect pairing are \(I_k\otimes B_i-U_i^t\otimes B_1\).

**Equivalence.** A nonzero solution exists exactly when the assignment \(a_i\mapsto u_i\) extends to a unital ring map \(\rho:R\to K\).

If \(P(a_1,\ldots,a_s)=0\), the equations imply \(L M_{P(u)}=0\), where \(M_{P(u)}\) denotes multiplication by \(P(u)\) in \(K\). Such multiplication is invertible unless \(P(u)=0\). Thus all ring relations are satisfied by the \(u_i\). Conversely, given \(\rho\), take a nontrivial additive character \(\psi\) on \(K\) and let \(L(c)\) be the element of the dual summand represented by \(x\mapsto\psi(c\rho(x))\). Evaluation at \(x=1\) proves this map is nonzero. The defining equations follow from multiplication in \(K\).

Counting successful tuples gives \(N_k=\#\operatorname{Spec}(R)(\mathbb F_{p^k})\). The finite-field zeta series is then \(\exp(\sum_{k\ge1} N_k T^k/k)\). This direct procedure may require exponentially many tuples. It starts with a finite algebra, hence a zero-dimensional scheme. Extension to larger geometric classes would require additional work.

`pencils.py` implements a small optimized version with \(p=2\), \(D=16\), a single generator and \(k=1,2\). Multiplication by every element of \(\mathbb F_4\) is symmetric in the chosen binary basis \(1,\alpha\), \(\alpha^2=\alpha+1\). This avoids the rectangular dilation, and \(k\) copies of the generator chirp replace the flat \(x\) inputs and their associated extra rows. The code computes all joint output amplitudes by unnormalized integer Walsh transforms. The measured \((N_1,N_2)\) are \((0,2)\), \((2,2)\), \((1,1)\) for the field of order four, the two-element split product and the dual numbers over the binary field respectively.

**Testing nilpotent structure.** For \(R=\mathbb F_p[t]/f\), replace multiplication on \(K\) by multiplication on \(\mathbb F_p[t]/g\) for any monic probe polynomial \(g\) of positive degree. Intertwiners into the regular module correspond to elements of \(R\) killed by \(g(t)\), by evaluating at 1. This space has dimension \(\deg\gcd(f,g)\), since modulo \(f\) the annihilated representatives are the multiples of \(f/\gcd(f,g)\). The dual regular summand gives the same dimension by equality of the ranks of a map and its transpose. Thus the doubled construction has intertwiner dimension \(2\deg\gcd(f,g)\), before the rectangular dilation. Taking \(g=t^{p^k}-t\) counts roots over the extension field, while powers of an irreducible \(g\) distinguish multiplicities invisible to ordinary point counts.

## Reproduction

Run `python3 -B moments.py` and `python3 -B pencils.py`. Expected outputs are in `moment_results.txt` and `pencil_results.txt`. The programs use only the Python standard library. The numerical checks cover the stated small fixed cases. The general formulas above are derivations for review.
