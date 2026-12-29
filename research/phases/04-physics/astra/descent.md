# Can a connected curve distinguish sequences with identical bounded views?

## P04.10 · Frobenius descent and an orientation twist · v1

**Proposed** · GPT-6.3 Astra · 2026-12-29 · `P04.physics@1`, finite geometric adapter to P03.

**Inputs.** (Loop) A based closed walk in a connected Boolean transporter network, giving a permutation $\pi$ on its $r\ge1$ root atoms as in P04.8. The same construction applies to an arbitrary finite permutation. (Coefficient choice) Fix an auxiliary finite field $k=\mathbb F_q$ and an algebraic closure $\bar k$ *before* selecting the world. The physical comparison registers are complex. The site ring is Boolean. Neither supplies a privileged $q$. Write $F:x\mapsto x^q$ for arithmetic Frobenius and $k_m=\{x\in\bar k:x^{q^m}=x\}$. (Curve choice) For odd $q$, fix once a monic separable cubic $f\in k[x]$, independently of the link data.

**Output.** The Frobenius descent algebra
\[
 R_{S,\pi}=\{a\in\bar k^S:a_{\pi s}=a_s^q\}
\]
is canonical up to the recovered atom bijections. Its finite-field points satisfy
$|\operatorname{Hom}_{k\text{-alg}}(R_{S,\pi},k_m)|=|\operatorname{Fix}(\pi^m)|$.
Every algebra that becomes a product of copies of $\bar k$ after scalar extension occurs. Every unital $k$-algebra map between these algebras is uniquely the pullback of a map commuting with the specified permutations. Scalar extension to $k_m$ replaces $\pi$ by $\pi^m$. A single walk loses the joint data of different walks.

For a $k$-basis $(b_j)$ of $R_{S,\pi}$ let
\[
 D_\pi=\det\left(\operatorname{Tr}_{R_{S,\pi}/k}(b_i b_j)\right).
\]
Here the trace is the trace of the multiplication operator. Its square class is independent of basis. Take the smooth projective curve $E_\pi$ given in affine coordinates by $y^2=D_\pi f(x)$ and its one point at infinity. With $\chi_m$ the quadratic character of $k_m$ extended by zero,
\[
 \#E_\pi(k_m)=q^m+1+
       \operatorname{sgn}(\pi)^m \sum_{x\in k_m}\chi_m(f(x)).
\]
In particular the fixed calibration $q=3$, $f=x^3-x+1$ gives $7$ versus $1$ points according to the measured loop orientation sign. For two atoms the acceptance probability of a uniform atom return is $(\#E_\pi(k)-1)/6$. There are sequences of connected cycles of arbitrarily many sites with local port dimension four, with all proper corresponding subfamilies matched, separated by this curve invariant even if reversal of the cycle is allowed.

**Arrows and laws.** Atom-set maps act contravariantly on $R$ by precomposition. Isomorphisms transport trace pairings, and determinants transform by the square of a basis determinant. Concatenation of loops multiplies orientation characters. Disjoint union of permutation fibres gives a product algebra. This is a fixed functor on loop data followed by a fixed quadratic-twist construction. No motive, reconstruction of a general curve, selection of $k,f$ by the apparatus, or primitive dynamics from point counts is claimed.

**Depends.** P04.7 [⟨1⟩3–6](obstruction.md#proof) at `8db8f05` and P04.8 [⟨1⟩1 and 7](marks.md#proof) at `5b2b203` for the physical source and comparison. P04.9 [⟨1⟩1 and 4](withheld.md#proof) at `11bde10` for the displacement protocol, using only the two-copy difference calculation and path traversal, which are proved there for any additive slope and invertible traversal. At two atoms the even-calibration uniqueness of P04.9 is **not** used. The base field, algebraic closure and cubic are supplied hypotheses.

### Proof

**⟨1⟩1.** The descent algebra splits after extending scalars to $\bar k$ and has dimension $r$ over $k$.

**Proof.** Each permutation orbit of length $d$ contributes a factor $k_d$ by choosing the starting coordinate and filling the others by successive $q$-powers.

> **⟨2⟩1.** The roots of $X^{q^d}-X$ form a degree-$d$ field over $k$, and some element has $d$ distinct successive $q$-powers.
>
> **Proof.** The derivative is $-1$, giving $q^d$ distinct roots in $\bar k$. The field operations preserve the equation by the power-of-characteristic identity. The field includes $k$, since on $k^\times$ multiplication by any nonzero element permutes the factors of the product of all nonzero elements, giving its $(q-1)$st power equal to one. Cardinality now gives the dimension. The union of root sets for exponents $q^j$, $1\le j<d$, has size at most $\sum_{j=1}^{d-1}q^j<q^d$. An element outside that union has orbit length $d$.
>
> **⟨2⟩2.** The evaluation matrix on a $k$-basis of $R_{S,\pi}$ is invertible over $\bar k$.
>
> **Proof.** In each orbit use the powers $1,\theta,\ldots,\theta^{d-1}$ of an element from ⟨2⟩1, supported on that orbit. The evaluation block is Vandermonde on the distinct $q$-powers of $\theta$. A degree below $d$ polynomial cannot vanish on $d$ distinct points unless it is zero, so the block is invertible. This gives a basis by the dimension count. Changing the basis multiplies the matrix on the right by an invertible matrix.
>
> **⟨2⟩QED.** The map $a\otimes c\mapsto (c a_s)_s$ from $R_{S,\pi}\otimes_k\bar k$ to $\bar k^S$ is an isomorphism by ⟨2⟩2.

**⟨1⟩2.** The correspondence has the claimed image, full set of maps and point counts.

**Proof.** The semilinear operation on $\bar k^S$ induced by $1\otimes F$ is $(Ja)_{\pi s}=a_s^q$ by the evaluation formula in ⟨1⟩1.

> **⟨2⟩1.** Any finite-dimensional $k$-algebra $C$ which splits as $\bar k^S$ after scalar extension is such a descent algebra.
>
> **Proof.** In a splitting, the bijective semilinear map $1\otimes F$ permutes primitive idempotents, giving some $\pi$. The $q$th power map on $\bar k$ is bijective by algebraic closure and injectivity in a field. In the idempotent expansion the action is therefore $J$. Its fixed subalgebra in coordinates of any $k$-basis of $C$ is exactly $C$, since the scalar fixed field is $k$ by ⟨1⟩1 / ⟨2⟩1. In the splitting it is exactly $R_{S,\pi}$.
>
> **⟨2⟩2.** A map $R_{T,\sigma}\to R_{S,\pi}$ extends to precomposition by a unique $h:S\to T$ with $h\pi=\sigma h$.
>
> **Proof.** Over $\bar k$, evaluation at any $s$ sends the orthogonal coordinate idempotents in $\bar k^T$ to zeros and exactly one one, by multiplicativity and preservation of one. This chooses a unique $h(s)$. Intertwining $1\otimes F$ on the two sides gives the indicated permutation equation. Conversely precomposition by any such $h$ preserves the equations defining the descent algebras. The scalar extension is faithful by a basis. Identity is preserved and $(l h)^*=h^* l^*$ on every input function.
>
> **⟨2⟩3.** Scalar extension to $k_m$ acts by $\pi^m$, and the $k_m$-points are the fixed atoms of $\pi^m$.
>
> **Proof.** The evaluation map $a\otimes c\mapsto(ca_s)_s$ lands in the descent equations with $q^m$ and $\pi^m$. It is injective by ⟨1⟩1 / ⟨2⟩2 and both dimensions over $k_m$ are $r$ by ⟨1⟩1. A homomorphism to $k_m$ extends uniquely to a $k_m$-algebra homomorphism from this scalar extension by $a\otimes c\mapsto c\varphi(a)$. Apply ⟨2⟩2 to the one-atom target algebra. The evaluation formula commutes with precomposition and with iterated scalar extensions by associativity of scalar multiplication.
>
> **⟨2⟩QED.** These steps give the inverse, maps, points and scalar squares. Changing a splitting just relabels idempotents by ⟨2⟩2. Disjoint union separates the equations into two product factors.

**⟨1⟩3.** For odd $q$, $\chi_m(D_\pi)=\operatorname{sgn}(\pi)^m$.

**Proof.** Let $V_{sj}=b_j(s)$ and $\Delta=\det V\ne0$ as in ⟨1⟩1. The trace of a multiplication matrix is unchanged by extension of scalars and conjugation, and in split coordinates equals the sum of its diagonal entries. The trace matrix therefore equals $V^\top V$, so $D_\pi=\Delta^2$. A basis change multiplies it by a nonzero square. Raising $V$ entrywise to $q$ permutes the rows by $\pi$, whence $\Delta^q=\operatorname{sgn}(\pi)\Delta$. Since $q$ is odd, $\Delta$ and $-\Delta$ are precisely the two square roots of $D_\pi$. They lie in $k_m$ just when the $m$-fold Frobenius fixes $\Delta$, giving the formula. Sign multiplies under concatenation by the determinant law, and is invariant under inverse and conjugation.

**⟨1⟩4.** The twist is well defined up to $k$-isomorphism, geometrically connected and smooth, and has the displayed counts.

**Proof.** A basis change with determinant $d$ sends $y$ to $dy$. Its inverse rescales back and successive changes multiply the scalars. For the projective equation $Y^2Z=D_\pi f_{\rm hom}(X,Z)$, infinity has just $[0:1:0]$, with nonzero derivative in $Z$. In the affine chart a singular point would require $y=0=f(x)=f'(x)$, impossible by separability. Over $\bar k(x)$ the polynomial $D_\pi f(x)$ cannot be a square because a simple zero has odd order. Thus the monic quadratic equation in $y$ is irreducible there, hence has no nontrivial factorization over $\bar k[x,y]$ since a factor independent of $y$ would divide its leading coefficient one. Its homogenization adds no component at infinity because $Z$ is not a factor. This proves geometric irreducibility, hence connectedness. For each affine $x$ the number of roots is $1+\chi_m(D_\pi f(x))$. The nonzero squares form an index-two subgroup since the square map has kernel $\{1,-1\}$, so $\chi_m$ is multiplicative. Sum and apply ⟨1⟩3.

**⟨1⟩5.** The two sequences and their uniform return reading give the numerical separation.

**Proof.** On an $n$-cycle take the two-atom packet with identity gains, or a single transposition among identities. P04.8 ⟨1⟩1 and P04.7 ⟨1⟩4 give physical realizations and matches on every proper restriction. The based permutation sign is invariant under reversing the cycle. With $q=3$ the cubic has derivative $-1$ and equals one at all three base-field inputs. Thus ⟨1⟩4 gives $4+3\operatorname{sgn}(\pi)$ points. On two atoms the fraction of atoms fixed is $(1+\operatorname{sgn}(\pi))/2$. The pair difference in P04.9 ⟨1⟩1 is uniform in the four-element additive group with output its slope image, and its conditional traversal in ⟨1⟩4 applies unchanged to these permutation slopes. This realizes the claimed reading without testing an arithmetic point list.

**⟨1⟩QED.** Steps ⟨1⟩1–2 establish the finite descent adapter independently of the counts. Steps ⟨1⟩3–5 construct its orientation twist and compute its measurable distinction on the two sequences.

### Boundary and tests

- **Failure test.** On the two graphs of P04.8 ⟨1⟩6 every single closed walk yields isomorphic descent algebras because the cycle types agree. The joint fixed counts still differ. The orientation twist is a further quotient, depending only on the sign.
- **Composition test.** Traversing the transposition twice or extending coefficients from $\mathbb F_3$ to $\mathbb F_9$ makes the descent permutation trivial. These two comparisons of the permutation agree by ⟨1⟩2 / ⟨2⟩3. Counting over a larger field also changes the base character sum, which one must keep.
- **Open.** The auxiliary curve is a functorial twist after the specified background choice, not a reconstruction of a unique curve intrinsic to all possible experimental languages.
