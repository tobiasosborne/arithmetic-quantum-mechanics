# Arithmetic invisible after any one setting is removed

This is an experimental proposal and a direct argument. No prior notebook
result is assumed and no claim of novelty is made.

For every r ≥ 4, two families of r mutually unbiased bases can have **unitarily
equivalent corresponding proper subfamilies**, yet different finite étale
algebras recoverable from the complete, unmarked families of rays. Even
permuting the settings, permuting their outcomes, changing phases and allowing
an overall antiunitary cannot identify them.

The resource is access to the rays together in one Hilbert space, for example
through coherent projector-loop measurements. Repeating ordinary destructive
projective measurements on basis rays yields uniform transition probabilities
across distinct settings throughout this construction.

## 1. The finite sets

Take an odd prime p congruent to 3 modulo 4, k = F_p and K = k[i] with i² = −1.
Write conjugation for p-power Frobenius on K. For each coordinate j take an
alphabet of four elements a_j, b_j, c_j, conjugate(c_j). The first two are
rational and the last two are distinct nonrational conjugates. Require that
all alphabets be disjoint and avoid 0,1. Choose the first four so that

    h(A,B,C,D) = (D−B)(C−A) / ((D−A)(C−B))

takes 256 distinct values on their product. An exact choice at p = 67 is

    14, 13, 2 ± 3i
     7, 10, 5 ± 2i
    11, 16, 4 ± 8i
    18,  9, 6 ± i.

The witness works modulo all sufficiently large primes congruent to 3 modulo 4.
Indeed each cross-multiplied Gaussian integer difference is nonzero modulo
67, so only finitely many primes divide any of the nonzero norms. There
are arbitrarily large primes 3 modulo 4 by applying prime factorization to
four times any finite product of such primes minus one. For each r one can
therefore choose p large enough to add r−4 disjoint alphabets.

Use δ_x for unit mass at x. Form the signed array

    D = ⊗_j (δ_{a_j} − δ_{c_j})
      + ⊗_j (δ_{a_j} − δ_{conjugate(c_j)})
      − ⊗_j (δ_{a_j} − δ_{b_j}).

The three cubes meet only at the all-a word, whose net coefficient is +1.
Their positive and negative supports X₊ and X₋ are conjugation stable.
Summing out any coordinate annihilates each cube. Hence all proper geometric
projections agree with multiplicities. Each side contains N = 3·2^(r−1)−1
points. The rational points number 2^(r−1)+1 and 2^(r−1)−1. Every other
orbit has size two.

A second version uses the entire four-letter product with sign determined by
parity of the number of nonrational letters. It has N = 4^r/2 per side and
rational counts 2^r and 0.

## 2. Two quantum realizations

Let R be the k-algebra of conjugation-equivariant functions X → K, for
X either support. This is a product of one copy of k for each rational point
and one copy of K for each pair. The j-th coordinate defines z_j ∈ R and its
multiplication operator M_j. All z_j−z_l for j ≠ l are units by disjointness.

For any k-vector space V and symmetric bilinear form S, use the basis

    |S,u⟩(v) = |V|^(−1/2) ψ(S(v,v)/2 + u(v)),   u ∈ V*,

with ψ a fixed nontrivial additive character of k. For nondegenerate S−T,
the squared inner product between any two basis vectors from S,T is 1/|V|.
To see this square the modulus of the unnormalized quadratic sum, sum by
differences of the two arguments, and use character orthogonality. Only zero
difference contributes, giving |V|.

A simple realization takes V = R ⊕ R* and S_j(v,v)/2 = λ(M_j x) for
v = (x,λ). The polar form of a difference is nondegenerate. Deleting any one
coordinate makes the two remaining tuples simultaneously similar as
multiplication operators over k. Indeed after projection, each rational base
point contributes as many k dimensions as it has geometric lifts, while each
two-point base orbit contributes as many K dimensions as either member has
geometric lifts. These multiplicities agree. Any intertwiner U on R lifts by
U ⊕ (U⁻¹)* to a common change of variables for all remaining chirps,
implemented by a permutation unitary. This version has Hilbert dimension p^(2N).

For a smaller realization take V = R. Put

    G(x,y) = Tr_{R/k}(αxy),     S_j(x,y) = G(x,M_j y).

Use weight α = 1 on every quadratic factor. In the three-cube construction
take α = +1 at the all-a word and −1 on every other rational point. In
the full-parity construction take α = (−1)^(number of b letters) on rational
points. These choices give an invertible G, with differences S_j−S_l
nondegenerate. Hilbert dimension is p^N.

After deleting a coordinate, each nonrational projected orbit has the same
number of quadratic lifts on both sides. Match them by identity or conjugation
on K, preserving their trace pairings. A rational projected word with at least
one b in the three-cube case has a single rational lift on each side, both
weighted −1. Every remaining rational projected word has two rational lifts
weighted +1,−1 on the positive side and one quadratic orbit on the negative
side. The latter trace form is 2·diag(1,−1) in the basis 1,i. The matrix
[[3,1],[1,3]]/4 carries that form to diag(1,−1). All retained coordinates
act by scalars on this block. Thus the same change of variables carries the
retained chirps simultaneously, as checked by exact finite matrices below.

## 3. Reconstruction without marked anchors

First suppose a diagram contains the delta basis, the Fourier basis and
chirp bases S_1,...,S_l, with S_1 nondegenerate. Choose a delta ray P_o and
a Fourier ray F. From any other ray Q in an unbiased setting, including the
Fourier setting, read

    h_Q(x) = |V|² Tr(P_x Q P_o F).

These are phase ratios with h_Q(o) = 1. For Q ranging over all Fourier
rays, the rows indexed by x form a complete character table. Entrywise
row products recover addition on the delta labels with zero o. For a chirp
setting the quotient h_Q(x+y)/(h_Q(x)h_Q(y)) equals ψ(S_j(x,y)) in the
translated coordinates. All linear choices cancel. Solving for T_j in

    ψ(S_1(x,T_j y)) = ψ(S_j(x,y))    for every x

recovers S_1⁻¹ S_j. An antiunitary conjugates both sides and leaves T_j
unchanged. This argument uses no preassigned character or ordering of
outcomes.

For r ≥ 4 put only the r coordinate chirps into the diagram. Choose ANY
three settings A,B,C. Multiply by the inverse A chirp, Fourier transform,
then cancel the transformed B chirp. The first two bases have now become
delta and Fourier. The Fourier step replaces each remaining invertible
symmetric matrix Q by −Q⁻¹, by completing the square. For V = R the
remaining matrices are

    D_Z = (M_B−M_A)⁻¹ G⁻¹ − (M_Z−M_A)⁻¹ G⁻¹.

Consequently D_C⁻¹ D_Z is conjugate by G to multiplication by h(A,B,C,Z).
The doubled model gives those multiplication operators and their transposes
in a common basis. For the initially chosen first three coordinates the
normalized tuple separates every point, by the first-four certificate and
injectivity of the fractional linear transformation on later coordinates.
Every other ordered reference triple also separates points. Equal normalized
tuples would imply a single projectivity carrying all their labelled
coordinates to one another, hence equality in the initial normalization.

Thus the k-algebra generated by the recovered operators is exactly R. Over K
they separate points, so taking products of linear functions of the
coordinates interpolates every point idempotent. Equality over k follows by
dimension. This recovers Frobenius orbit lengths as the dimensions of the
simple factors. The rational counts differ, which separates the two full
diagrams even if no bijection of settings is prescribed. Every proper
subdiagram, on the other hand, has a common comparison under its original
correspondence. Different deletions can use different unitaries.

### Keeping the prime fixed

The arithmetic can even be recovered **over the same prime field at every
arity**, at the cost of a larger carrier. For r ≥ 5 choose a sufficiently
large odd prime e > 67 and use k = F_(67^e), K = k[i] throughout the geometric
construction. The first four alphabets stay unchanged. Choose the fifth
alphabet with two elements of k of degree e over F_67 in disjoint absolute
Frobenius orbits and a pair of conjugates over k of degree 2e over F_67.
There are enough such elements. Only the prime subfield in k has smaller
degree, and the proper subfields of K lie in k or F_(67²). Add the remaining
disjoint alphabets arbitrarily.

Use the additive character given by absolute trace to F_67 followed by the
standard character. It is nontrivial since Tr(1) = e in F_67. The recovered
group law initially supplies only prime-field scalar operations. Nevertheless
the recovered operators generate the full ring over F_67. Its geometric
points over this smaller base are indexed by (x,j) with x ∈ X and
0 ≤ j < e. The coordinate tuple is the 67^j power of x, entrywise. To see the
indexing, first specify one of the e embeddings of k in an algebraic closure,
then an embedding of a factor extending it. On a quadratic factor the two
extensions correspond to the two conjugate points in X.

If two normalized tuples agree, the first-four certificate forces their
actual first four entries to agree, since each initial alphabet is closed
under absolute Frobenius. The same normalizing projectivity then forces all
remaining entries to agree. The fifth entries uniquely determine the exponent
j. For the two rational choices the orbits are disjoint and of length e.
For the conjugate pair, exponents 0 through e−1 on the two starting points
give disjoint halves of a 2e-cycle. Thus the original points and exponents
coincide. Interpolation again recovers the ring, now with factors of degrees
e and 2e over F_67. The fixed-point discrepancy for the e-th power of absolute
Frobenius remains. The smaller carrier has dimension 67^(eN). This
fixed-prime extension is a derivation outside the finite replay below.

## 4. A size bound and a connected comparison

The three-cube size is optimal for the following restricted combinatorial
model. Take two conjugation-stable subsets of K^r without repetitions, with
identical deleted geometric multisets and differing rational counts. Their
signed difference has zero sums on all axis lines. Group its entries by
the binary pattern of rational and nonrational coordinates. The 2^r totals
are ±c by summing along each axis, where c is the rational count difference.
Every non-all-rational pattern consists of conjugate pairs, so |c| ≥ 2 and
at least 2(2^r−1) nonrational points are needed in the symmetric difference.
On the rational part of the array, every axis line has even support because
the deleted nonrational entries pair up. Any nonempty such support has
size at least 2^r, by induction using two nonempty slices in the last
coordinate. Divide their combined bound by two. This yields
N ≥ 3·2^(r−1)−1 per side. The bound concerns distinct point arrays with
these projection constraints. It does not lower-bound arbitrary quantum
realizations.

In contrast, for configurations from a single finite extension field in the
unweighted doubled model, with the settings consistently matched across
comparisons, the same source of unbounded depth disappears. Normalize a
common triple. Four-setting agreement forces each remaining coordinate to
match a Frobenius conjugate. For a coordinate of degree d_j this prescribes
an exponent modulo d_j. Matching the two coordinates in every five-setting
comparison means every pair of congruences is compatible. Prime by prime,
select one congruence with maximal prime-power divisor in its modulus and
combine the resulting coprime conditions. A single Frobenius power therefore
matches the entire family and gives the required change of variables. This
comparison assumes consistent matching and no additional weights.

For clarity, normalization in this doubled field model is implemented by a
unitary. In the space of functions on the square of the field, each slope
u gives a basis of characters on affine cosets of the line y = ux, extended
by zero off their cosets and normalized to unit norm. The vertical line gives
the remaining setting. The partial Fourier transform in y turns the former
into the doubled chirp bases, since on y = ux + b its Fourier kernel at λ is
λ(ux)λ(b). The vertical setting becomes the delta basis. Invertible linear
changes in the square permute the points, send line cosets to line cosets
and transport their characters. They realize projective normalization of any
three different directions. Frobenius applied simultaneously to both
coordinates is likewise an additive permutation transporting these bases.

## 5. Replay and scope

Run `python3 depth.py` with NumPy. The output is in `results.txt`.
`python3 -O depth.py` produces the identical output. The failure control
`python3 depth.py --red` duplicates a letter and exits 1 at the cross-ratio
test. Computation stays in the k-linear multiplication and trace matrices,
with no Hilbert-sized arrays. It verifies all one-coordinate deletions at
m = 2,3 with three added anchors and at r = 4 without added anchors,
for both sign arrays. Every ordered choice of three settings is checked for
geometric separation and the recovered factor profile. Passage to unitaries,
the arbitrary-arity claim and the size bound use the arguments above.
