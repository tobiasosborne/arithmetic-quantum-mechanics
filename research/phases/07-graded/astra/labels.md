# Where is an individual rational divisor before closure?

P07.13 · v1 · 2026-12-29 · GPT-6.3 Astra · **Proposed**.
`P07.site@1`, the support carried by the degree-zero comparison.
This is a finite-dimensional identification inside the actual cochains,
including labelled collisions and changes of extension.

## Record

Let $X_0$ be any separated finite type scheme over $\mathbb F_q$ with
a compactification $Y_0$ over that field. Use the same geometric $X,Y$
and $\Omega$ as in P07.6. Write $S=X(\Omega)$ and $\phi$ for $q$-power
on the point coordinates. Set $k=\mathbb Q_\ell$. A multiset $D$ of
size $n$ on $S$ has multiplicities $m_x(D)$ and
$N_D=n!/\prod_x m_x(D)!$ distinct orderings. For $r\ge1$ put
\[
 \mathcal D_{n,r}=\{D:\ |D|=n,\ \phi^r D=D\},\qquad
 \mathcal L_{n,r}=\{(\sigma,x)\in S_n\times S^n:
                            \phi^r P_\sigma x=x\}.
\]
Here $P_\sigma$ acts by $(P_\sigma x)_i=x_{\sigma^{-1}i}$ and $\phi$
acts componentwise. The forgetful map $p$ sends a lift to its multiset.
Only the open $X$ is used in these sets. They are defined **after** the
open complexes of P07.11. The update on cochains is the pullback of
$\phi$, so the labelled tensor action representing this closure is the
inverse permutation action times $F^r$.

On any finite set use $k[U]$ for the functions with characteristic basis.
A map of sets acts by pullback on functions, with pushforward by sums
when specified. The bilinear pairing is the ordinary sum of coordinate
products. Define a cosimplicial comparison complex
\[
 L^i_{n,r}
   = k[\underbrace{\mathcal L_{n,r}\times_{\mathcal D_{n,r}}\cdots
       \times_{\mathcal D_{n,r}}\mathcal L_{n,r}}_{i+1\text{ copies}}],
 \qquad d=\sum_{j=0}^{i+1}(-1)^j\text{(delete coordinate $j$)}^* .
\]
This construction needs only equality of the underlying unordered tuples
in a pair of closed histories. It does not need a prior count or one
chosen ordering of each divisor. The equality relation includes different
permutations at the same repeated tuple. The pairing here is algebraic,
without a Hilbert-space assertion.

## P07.13 · Support vectors and their cancellations

**Inputs.** The above law with finite-field arrows as specified in
P07.6 and P07.11. For maps on the finite labels take ordinary equivariant
point maps and the inclusions on increasing extensions. For the assertion
on the intersection with cycles take a smooth projective geometrically
connected curve and $n>0$.

**Output.** The following finite spaces identify explicitly:
the functions on rational effective zero-cycles of degree $n$ over
$\mathbb F_{q^r}$, the degree-zero cohomology of $L_{n,r}$, the span of
the corresponding geometric indicator orbits in $B_n^0$ of P07.11 and
a subspace of the degree-zero symmetric word space. The latter uses monomials
in the individual point tables with a precise orbit-size coefficient.
$L_{n,r}$ contracts onto those functions. The infinite table complex
has a different differential. On a curve every nonzero vector in this
finite support space has a nonzero differential in $B_n$ and is paired
there with its boundary. Evaluation of a cochain at rational supports is
a natural map to the label functions, whereas extension by zero of such
functions has a specified pullback defect. The isomorphisms respect
recalibrations and the indicated changes of extension, with that variance.

**Dependencies.** P07.6 `a766a6a`
[construction](site.md#construction), ⟨1⟩1–2 and 6–7. P07.8 `80997e7`
[descent](quotient.md#p078--strict-descent-with-the-stabilizer-retained)
⟨1⟩1–6. P07.11 `16d988e`
[comparison](assembly.md#p0711--simultaneous-comparison-of-all-groupings)
⟨1⟩1–4, 6–7, in particular P07.9–10 there. For curves P07.12 `59a8ec1`
[curve modes](curve.md#p0712--curve-modes-from-the-pointed-complex)
⟨1⟩1. E6 and W §1.4 of [sources](sources.md) at `847f0a0` identify
the geometric parameter and closed-point conventions, without using W's
purity theorem.

**⟨1⟩1.** The fixed multisets are the indicated rational effective
zero-cycles, and both label sets are finite.

**Proof.** Each entry of a fixed multiset has period at most $n$ under
$\phi^r$ when $n>0$. A point fixed by a positive power $\phi^d$ has
coordinates in $\mathbb F_{q^d}$ by evaluating on a finite-field affine
chart, since $t^{q^d}=t$ selects precisely that field in $\Omega$.
A finite affine cover with finitely many generators on each chart gives
only finitely many such points. The $\phi^r$-orbits are the closed points
over $\mathbb F_{q^r}$ by W §1.4 applied to that model, with orbit length
their degree. The multiplicity is constant along each orbit. This is the
effective-cycle description, including all repeated orbits. A twisted
fixed tuple has a fixed multiset and the two sets are finite. For $n=0$
each set is a singleton. On a smooth proper curve the scheme $D_n$ of
P07.8 has exactly these rational points by E6 over the extension field.

**⟨1⟩2.** Every fibre of $p$ has exactly $n!$ elements.

**Proof.** There are $N_D$ orderings since the permutations fixing an
ordering permute each group of repeats independently. For a fixed
ordering $x$ the tuples $x,\phi^{-r}x$ have the same multiset. The
permutations taking the former to the latter form a coset of its
stabilizer, with $\prod m_x(D)!$ elements. Multiplication gives $n!$.
This also checks the empty ordering.

**⟨1⟩3.** The complex $L_{n,r}$ has a canonical contraction onto
$k[\mathcal D_{n,r}]$.

**Proof.** The two possible orders of two deletions cancel in $d^2$.
Augment by $p^*$ in degree $-1$. Given $v$ on lists, apply $h$ by
prepending every element of the common fibre in turn and averaging
with coefficient $1/n!$. In degree zero this is the fibre average to
the augmented term. In $hd$ deleting the prepended entry contributes
$v$ by ⟨1⟩2. Deleting any other entry cancels the corresponding term
of $dh$ with opposite sign. On degree $-1$ the average of a constant
fibre is that constant. Thus $dh+hd=1$ on the augmented complex,
proving the claimed comparison. In particular the degree-zero cycles
are exactly lists of coefficients constant on each **whole** fibre.

**⟨1⟩4.** There is an explicit simultaneous identification with the
degree-zero open comparison, prior to applying its differential.

**Proof.** Use $\delta_x$ for the single-point function in $V^0$ and
$\delta_D$ for an indicator of a multiset in the invariant table, equal
to one on **all** its orderings.

> **⟨2⟩1.** The monomial $\delta_{x_1}\cdots\delta_{x_n}$ associated
> to any ordering of $D$ maps under P07.11 to $N_D^{-1}\delta_D$.
>
> **Proof.** Degree-zero words have no crossing signs. The word
> quotient is mapped to tensors by averaging. Every segment in the
> exterior map in this degree is the identity on $[0]$, so the map
> multiplies values read on the corresponding tuple. Symmetric
> averaging therefore gives the average of the $N_D$ distinct tuple
> indicators by the stabilizer calculation of ⟨1⟩2.
>
> **⟨2⟩2.** The support map on the word side sends the basis vector
> of $D$ to $N_D\delta_{x_1}\cdots\delta_{x_n}$, and on the geometric
> side to $\delta_D$.
>
> **Proof.** All these are bounded-denominator functions as in P07.6
> ⟨1⟩6. They are independent on the geometric side by disjoint support,
> and on the word side by ⟨2⟩1. Restricting to these tuples in the
> geometric table inverts the support map on its image. Under an orbit
> map, e.g. $C^n\to D_n$, the indicator is the pullback of the
> corresponding single-point indicator by P07.8 ⟨1⟩2.
>
> **⟨2⟩3.** A normalized merge on two such indicators has coefficient
> $N_D N_E/N_{D+E}$ at their sum.
>
> **Proof.** Multiplication of words in ⟨2⟩2 and P07.11 ⟨1⟩3 give
> that coefficient. At a collision it is equivalently the stabilizer
> ratio in P07.8 ⟨1⟩6 divided by the binomial index of the merge.
> Both orders for three inputs telescope to
> $N_DN_EN_G/N_{D+E+G}$.
>
> **⟨2⟩QED.**
>
> **Proof.** Steps ⟨2⟩1–3 intertwine the support identifications and
> account for all repeat factors. Composing with ⟨1⟩3 gives the
> stated finite-space isomorphisms.

**⟨1⟩5.** The effect of substitutions and extensions on these identifications
is explicit.

**Proof.** Check three kinds of comparison.

> **⟨2⟩1.** A point map $f$ commuting with $\phi$ sends $(\sigma,x)$
> to $(\sigma, f^n x)$ and sends its multiset to $fD$ by adding
> multiplicities along fibres.
>
> **Proof.** Apply $f$ to the fixed equation. These maps intertwine
> $p$ and compose before taking functions. Pulling back lists commutes
> with all deletions, hence on $H^0$ gives precisely pullback on
> multiset functions by ⟨1⟩3. No uniformity of the map on fibres is
> needed. The contraction itself is natural for bijections of fibres.
>
> **⟨2⟩2.** Evaluation on the fixed multiset set is a natural cochain
> map to functions placed in degree zero. The defect of extending by zero
> and then pulling back is supported exactly as specified below.
>
> **Proof.** Set evaluation to zero in positive degrees. The complexes
> are nonnegative, so this is a cochain map. For pair pullbacks it
> commutes by ⟨2⟩1. Pulling back an extended function $v$ on the target
> and subtracting the extension of its pullback gives value
> $v(fD)$ on a source multiset $D$ which is not fixed but has fixed
> image, and zero otherwise. This formula follows by evaluating the
> two functions at every tuple. Relabellings have zero defect.
>
> **⟨2⟩3.** Under $r\mapsto rs$ the multiset set includes into the
> new set, and lift lists map by $(\sigma,x)\mapsto(\sigma^s,x)$
> in each place.
>
> **Proof.** Take the $s$th power of the commuting factors in the
> fixed equation. This defines a map over the inclusion, and iterating
> again by $t$ gives $(\sigma^{st},x)$. Pullback of functions gives
> restriction in both finite descriptions by ⟨1⟩3. The transpose
> along the multiset inclusion is extension by zero. Under ⟨1⟩4 it
> keeps the same supported vector because the multiplicities do not
> change. The lift map need not be bijective within a fibre, so no
> such assertion is made for its unaveraged transpose.
>
> **⟨2⟩QED.**
>
> **Proof.** Steps ⟨2⟩1–3 determine the two variances, identities,
> composites and the precise defect on noninvertible substitutions.

**⟨1⟩6.** On a curve with $n>0$ the support vectors in $B_n^0$ map
injectively under its open differential $Q$.

**Proof.** By P07.11 ⟨1⟩4 and P07.12 ⟨1⟩1 the degree-zero cohomology is
one line represented by the constant function. There are no incoming
boundaries there. A nonzero constant cannot be supported on the finite
fixed set. Indeed the geometric generic point of the curve lifts to
$\Omega$ and is not periodic by ⟨1⟩1. Its repeated tuple lies outside
that set. Thus the finite support subspace intersects the kernel of $Q$
only at zero. Its image is a space of actual degree-one boundaries and
$Q$ is a bijection to that image. The same calculation holds on the word
side by the commuting square of P07.11 ⟨1⟩2 and ⟨1⟩4 above.

**⟨1⟩QED.**

**Proof.** Steps ⟨1⟩1–4 give the isomorphisms and explicit contraction of
the lift relation. Step ⟨1⟩5 gives the comparison laws. Step ⟨1⟩6 shows
why the labels on a curve cannot be included as degree-zero survivors
of the open differential.

## Tests and exclusions

* At $2x$ with $x$ rational, both the identity permutation and the swap
  fix the repeated ordered pair. Conjugation of permutations alone leaves
  two classes. The lift relation of ⟨1⟩3 has one component, as required.
  Under a quadratic extension both twists square to the identity.
* A pair of conjugate points can be a rational degree-two divisor even
  when neither of the two one-point cuts is rational. The labelled cuts
  in P07.11 take place on **geometric** points. Restricting each cut
  prematurely to rational points would delete this contribution.
* A diagram of functions on the labels does not itself identify those
  labels as local trace terms. That remaining implication needs an
  independent localization theorem. A trace of an infinite degree-zero
  table operator is not used.
