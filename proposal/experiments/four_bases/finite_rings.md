# A finite-ring reconstruction statement

An elementary extension of the four-measurement experiment. This note is a
derivation for discussion. It makes no claim to novelty.

## From a ring to an unordered set of measurements

Let $R$ be a nonzero finite commutative ring with unit, $A$ its additive
group, $\widehat A$ its complex character group, and $V=A\oplus\widehat A$.
For $z=(x,\chi)$ set $Q_r(z)=\chi(rx)$. On $H=\ell^2(V)$ take the delta
basis and all the bases of rays

$$
 \mathcal B_r=\{\mathbb C\cdot [z\mapsto |R|^{-1}k(z)Q_r(z)]:
 k\in\widehat V\},\qquad r\in R .
$$

Forget every label. Only the family of measurements on the same Hilbert space
is retained, considered up to a common unitary or antiunitary transformation.
This family determines the isomorphism class of $R$. Conversely, an
isomorphism of rings transports the family by the induced permutation of
$V$ with inverse pullback on the dual. No primitive root, additive
identification $A\simeq\widehat A$, division by two or generating character
is needed.

For the elementary character facts used below, one can proceed as follows.
A character of a subgroup $B$ of a finite abelian group extends to
$B+\langle x\rangle$ in exactly $m=[B+\langle x\rangle:B]$ ways by choosing
an $m$-th root of its value on $mx$. Iterating proves the character count and
separation by extending a faithful character on each cyclic subgroup.
A nontrivial character sums to zero by translating the sum. This proves
orthogonality and completeness of the normalized character basis.

## The pairing and the reference measurements

The polar pairing of $Q_r$ is

$$
 D_r((x,\chi),(y,\eta))=\chi(ry)\eta(rx)
 = D_1((x,\chi),T_r(y,\eta)),\qquad
 T_r(y,\eta)=(ry,\eta\circ L_r),
$$

where $L_r x=rx$. The formula follows by division of $Q_r(z+w)$ by
$Q_r(z)Q_r(w)$. The pairing $D_1$ is perfect by character separation. The
map $T$ is a faithful unital ring representation in additive endomorphisms of
$V$. It is additive because addition on the character coordinate is pointwise
multiplication. It is multiplicative because the transposed multipliers
commute. Evaluation of the first component on $1$ proves faithfulness.
In particular, $D_r=1$ identically only when $r=0$, so distinct $r$ yield
distinct measurements.

The delta measurement is unbiased to every other measurement. Two finite
measurements $r,s$ are mutually unbiased exactly when $s-r$ is a unit.
Indeed, writing $u=s-r$, the overlap between their vectors for character
ratio $k(x,\chi)=\rho(x)\chi(y)$ is

$$
 |R|^{-2}\sum_{x,\chi}\rho(x)\chi(y+ux)
   =|R|^{-1}\sum_{x:ux=-y}\rho(x).
$$

For a unit every overlap has modulus $|R|^{-1}$. A nonunit has a proper
image under multiplication and gives a vanishing overlap for some $y$.
All the character ratios have the displayed form by separation and counting.

If $R$ has a nonzero nonunit, the delta measurement is therefore the unique
universally unbiased member. Otherwise $R$ is a field and every measurement
can serve as that reference. To see the latter, multiplication by $Q_{-r}$
translates slope $r$ to zero and fixes delta. Fourier transform with kernel
$|R|^{-1}D_1$ then exchanges zero with delta and takes $\mathcal B_u$ to
$\mathcal B_{-u^{-1}}$ for every unit $u$. This follows by the same character
sum above with the transform variable added to both coordinates. Thus an
internal symmetry moves any field reference to the delta position. This
also avoids requiring any classification theorem for finite fields.

## The inverse

Choose any universally unbiased member and use it as delta. Among the
remaining measurements choose an ordered unbiased pair $r_0,r_1$. Multiply
by $Q_{-r_0}$ in the proof, taking the first to the character basis. This
operation is unnecessary in a decoding experiment because it leaves all
projector traces unchanged.

Recover $V$ and the polar pairings exactly as in the four-basis calculation.
Explicitly, choose an outcome $o$ of delta and $f$ of the first anchor. For
each ray $b$ of any other measurement and for the rays of the first anchor,
form $h_b(z)=|V|^2\operatorname{tr}(P_zP_bP_oP_f)$.
The rows of this table restricted to the rays of the first anchor recover
the additive group of $V$ by entrywise multiplication, with origin $o$.
Polarization of the column for any ray of each finite measurement gives
$D_{r-r_0}$ in the translated group. This follows from the quadratic identity
for $Q_r$ above. The linear character and the origin terms cancel.

Finally solve for $U_r$ in
$D_{r_1-r_0}(z,U_rw)=D_{r-r_0}(z,w)$ for all $z,w$. The reference pairing
is perfect, so this uniquely gives
$U_r=T_{(r_1-r_0)^{-1}(r-r_0)}$. The recovered set of additive endomorphisms
is the full image of $R$ under $T$. Give this set pointwise addition and
composition. This recovers the ring. Changing the first two anchors
permutes the operators as a set. Complex conjugation conjugates both
pairings in the defining equation, leaving its solution unchanged.

This is a reconstruction of isomorphism classes in the supplied family.
It does not assert that every symmetry of a family comes from a ring
automorphism. For instance, translations and characters can relabel rays.

## A correspondence on maps

For a unital homomorphism $f:R\to S$ define

$$
 K_f|x,\chi\rangle=
 \sum_{\eta\in\widehat S,\;\eta\circ f=\chi}|f(x),\eta\rangle .
$$

Then $K_gK_f=K_{g\circ f}$ because each final character fixes its unique
intermediate pullback. With $M_r$ the unitary multiplication by $Q_r$,
$M^S_{f(r)}K_f=K_fM^R_r$. Conversely, suppose $f$ is additive with $f(1)=1$.
If for each $r$ some $s$ satisfies $M^S_sK_f=K_fM^R_r$, applying this relation
to each $x$ and $\chi=\eta\circ f$ yields $\eta(sf(x))=\eta(f(rx))$ for every
$\eta$. Hence $sf(x)=f(rx)$, so $s=f(r)$ and $f$ is multiplicative. This
correspondence uses the displayed polarization. Reconstruction of maps
without that choice is a further question.

For $P_f|x\rangle=|f(x)\rangle$ and the unitary additive Fourier transform
$F_R|y\rangle=|R|^{-1/2}\sum_\chi\chi(y)|\chi\rangle$, direct substitution gives

$$
 (1\otimes F_S^*)K_f(1\otimes F_R)
 =\sqrt{|S|/|R|}\,P_f\otimes P_f.
$$

Since every nonempty fibre has $|\ker f|$ points,
$\|P_f\|=\sqrt{|\ker f|}$. For injections,
$\sqrt{|R|/|S|}\,K_f$ is therefore a composable isometry. A simultaneous
scalar rescaling to composable contractions on *all* maps is impossible for
this prescription. For the diagonal $i:R\to R\times R$ and first projection
$\pi$, one has $\pi i=1_R$ and $\|K_i\|\,\|K_\pi\|=|R|>1$. The product of
the two rescaling moduli would have to be both unity and at most $1/|R|$.

## Exact checks

Run `python3 finite_rings.py` to reproduce `ring_results.txt`. It checks all
ordered unbiased choices of the two finite anchors with the delta reference,
using fourth-root exponent arithmetic, for five rings. For the order-eight
example use $\mathbb F_2[e,f]/(e,f)^2$. The decoder gets scrambled overlap
phases. It reconstructs addition and multiplication and compares them with
the source ring after removing the anchor permutation. The test covers 64
ordered anchor pairs in total.

There is an instructive pair among these checks. The additive groups of
$\mathbb Z/4$ and $\mathbb F_2[\varepsilon]/(\varepsilon^2)$ have different
exponents, yet their entire families of rank-one transition probabilities
agree after relabelling. In each ring there is one nonzero nonunit $u$.
The two disjoint pairs of finite slopes differing by $u$ are the only
non-unbiased pairs. The overlap sum above is nonzero precisely when
$y\in uR$ and $\rho$ is trivial on $\ker L_u$, whereupon its modulus is
$1/2$. These ratios form a subgroup of order four in $\widehat V$. The
transition matrix therefore has four uniform four-by-four blocks, aligned
by any choice of bijections on the four cosets. Since the exceptional
pairs are disjoint, those choices can be made independently. All remaining
transitions between distinct measurements are uniform on 16 outcomes.
Coherent loop data recover the two different characteristics.

Run `python3 -B ring_maps.py` to reproduce `map_results.txt`. For the same
five rings, enumerate every additive map preserving the multiplicative unit.
Such a map from $\mathbb Z/4$ is fixed by the image of $1$, and no unital
additive map from an exponent-two group to $\mathbb Z/4$ exists. For the
remaining maps, the images of binary basis elements other than $1$ are
arbitrary. The phase intertwining condition selects exactly the 47 ring
maps from the 177 candidates. All 667 composable pairs have the prescribed
product, including multiplicities of intermediate witnesses. These finite
checks are independent of the proofs above.
