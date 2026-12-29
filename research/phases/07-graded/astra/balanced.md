# Which support spaces carry the localized determinant calculation?

P07.15 · v1 · 2026-12-29 · GPT-6.3 Astra · **Proposed**.
`P07.site@1`, a vector comparison before the scalar sum, extended from
divisors to finite weighted correspondences. The intermediate trace
record keeps the named permutation and the fixed tuple.

## Record

Use the proper pairs, arrows $a,b$, open $U$ in the middle, coefficient
$k=\mathbb Q_\ell$, exponent bound $q^r>d$ and notation of
[P07.14](localization.md#record), `ae71ec8`. Regard $z\in U(K)$ as an
edge with tail $t(z)=\pi^r a(z)$ and head $h(z)=b(z)$ in $X(K)$.
Parallel edges retain their names and their weights. An **ordered list at
each vertex** is a finite collection of lists $(z_{v,1},\ldots,z_{v,m_v})$,
one finite list of outgoing edges for each $v$, empty except at finitely
many vertices. It is balanced if there are also exactly $m_v$ entries
with head $v$ over all the lists. Let $E_{n,r}$ be the set of balanced
lists of total length $n$. An empty collection contributes the unit.
The operation for reading a list is the product of the weights of its
entries, denoted $\lambda(e)$. The weight is determined before closure.

Set $L=\coprod_{\sigma\in S_n} W_{\sigma,r}^\circ(K)$. Use the natural
order on $n$ slots to read the lists below. A relabelling of the slots
transports this order too. On actual vector spaces use pullback of
functions and the transpose sum with the characteristic bases. For
general edges the map to ordered lists depends on the reading order.
We claim invariance of the resulting weight vector and scalar, and
equivariance of the map with the order marked. For the identity
correspondence the order mark can be removed entirely.

## P07.15 · Balanced histories and the localized vector

**Inputs.** The above records. For the comparison with divisor schemes
use any smooth projective geometrically connected curve and both legs
the identity. For that specialization use weight one. Weighted identities
on arbitrary schemes still have the same support sets.

**Output.** There is an explicit map $p:L\to E_{n,r}$ with $n!$ elements
in each fibre, and a canonical identification of the localized trace
record with $k[L]$ by the integrated point coordinates. Its vector of
local terms is $p^*\lambda$. Equality of the underlying ordered lists
defines a contractible resolution over each fibre, giving
\[
  k[E_{n,r}]\ \xrightarrow{\ \sim\ }\
  \ker\big(k[L]\rightrightarrows k[L\times_{E_{n,r}} L]\big)
\]
where the kernel means equalizer. Its inverse is the fibre average.
The symmetric word trace of $T_r$ is $\sum_{e\in E_{n,r}}\lambda(e)$.
For the identity correspondence this is the support comparison of
P07.13. On a curve it identifies the entire fixed-divisor trace class
of the independent coarse scheme with the equalizer vector of the
twisted tensor calculation, with coefficient one for **each** rational
divisor. The ordinary trace is obtained by integration after the
comparison. No vector-space equality between a fixed locus and the
cohomology of the ambient scheme is claimed.

**Dependencies.** P07.14 `ae71ec8`
[localization](localization.md#p0714--uniform-localization-on-products)
⟨1⟩1–7, P07.13 `1c35efa`
[lift contraction](labels.md#p0713--support-vectors-and-their-cancellations)
⟨1⟩1–5, P07.8 `80997e7`
[divisors](quotient.md#p078--strict-descent-with-the-stabilizer-retained)
⟨1⟩5–6, E1–E2, V §§0.2–3 and V2 at `1c35efa`
[local classes](sources.md#v2--the-local-class-itself). Use compatible
finite levels, inverse limit and inversion as in P07.14, not a division
by $n!$ in the finite rings.

**⟨1⟩1.** On each fixed component the integral of a local class is an
isomorphism to a coefficient line, including for nonreduced fibres.

**Proof.** By P07.14 ⟨1⟩3 the connected component is a finite local
scheme over the algebraically closed field with residue field $K$.
For its finite structure map $f$ to the point, $f_*=f_!$ is exact and
has, by E2, a single geometric stalk summand. E1 identifies the unit
and counit of $f^{-1},f_*$ with isomorphisms on the indicated stalks,
hence on sheaves. In detail the counit takes the germ indexed by the
unique lift back to that same germ. All other lifts over larger
geometric fields give the same stalk by E1. Thus $f_!$ is an equivalence
on the finite coefficient complexes under consideration. Its right
adjoint $f^!$ is its inverse, by the defining adjunction (V §§0.2–3).
The integration of $H^0(f^!\Lambda_m)$ is the counit after applying
$f_!$, hence an isomorphism by V2. This identifies the local coordinates
canonically at all levels. In the rational record use their compatible
limits as in P07.14 ⟨1⟩6. Direct sums over the finitely many tagged
components identify the open record with $k[L]$.

**⟨1⟩2.** A twisted fixed tuple gives a balanced system of lists.

**Proof.** For $(\sigma,(z_i))$ put $v_i=h(z_i)$. The fixed equation
is $t(z_{\sigma^{-1}i})=v_i$. Visit the indices $i$ in order and append
$z_{\sigma^{-1}i}$ to the outgoing list at $v_i$. Every indexed edge
appears exactly once. The number of heads equal to $v$ and number of
entries in the list at $v$ are both $\#\{i:v_i=v\}$. This defines $p$.

**⟨1⟩3.** Every system of balanced lists has exactly $n!$ lifts.

**Proof.** The inverse enumeration has two independent stages.

> **⟨2⟩1.** Choose the sequence $v_1,\ldots,v_n$ with the specified
> multiplicities. It uniquely determines a sequence $e_i$ read from
> the lists.
>
> **Proof.** There are $n!/\prod m_v!$ choices. At visit $i$ take
> the next unused entry $e_i$ at $v_i$, necessarily with tail $v_i$.
> This uses every list entry, without labelling equal entries anew.
>
> **⟨2⟩2.** Exactly $\prod m_v!$ choices complete the lift for this
> sequence.
>
> **Proof.** For each $v$ choose a bijection from the indices $i$
> with $h(e_i)=v$ to the indices $j$ with $v_j=v$. Both sets have size
> $m_v$ by balance. Write the combined bijection as $j=\sigma^{-1}i$
> and put $z_j=e_i$. It has $h(z_j)=v_j$ and satisfies the fixed
> equations. Conversely the indexed permutation of any lift recovers
> precisely these bijections. Distinct bijections remain distinct even
> for repeated edges because $\sigma$ is part of the record.
>
> **⟨2⟩QED.**
>
> **Proof.** Multiply the counts of ⟨2⟩1–2. In particular $E_{n,r}$ is
> finite because $L$ is finite by P07.14 ⟨1⟩3.

**⟨1⟩4.** The weight vector descends to the equalizer with the stated
inverse and scalar.

**Proof.** Each entry is used once by ⟨1⟩2, so the product on the list
is precisely the local term of P07.14 ⟨1⟩5–6 at every lift. Apply
the proof of P07.13 ⟨1⟩3 to $L\to E_{n,r}$, using ⟨1⟩3 for the common
denominator. Explicitly prepend each possible lift of the same list
and average. Deleting the prepended entry is the identity and the
other deletions cancel the homotopy after the differential. Thus
degree-zero cycles are the equalizer and the fibre average inverts
pullback there. Summing this inverse over lists equals $1/n!$ times
summation over the full record, the symmetric trace of P07.14 ⟨1⟩7.

**⟨1⟩5.** The construction has the stated gauge and order dependence.

**Proof.** Transporting the slot order by a permutation transports the
sequence of visits, hence every chosen edge in ⟨1⟩2. Relabelling the
underlying diagram by a base-field isomorphism takes $t,h,w$ and the
lists entrywise to their images. Both actions preserve the coefficient
products, both have identity and composite laws by substitution and
they commute. Even if one changes just the reading order, each lift
retains its own product and the pulled-back vector is unchanged.
The whole function space for arbitrary list functions has no such
order-independence assertion.

**⟨1⟩6.** For $a=b=1$ the support comparison reduces canonically to
rational zero-cycles and, on curves, to the actual divisor trace class.

**Proof.** A vertex $v$ has only one outgoing edge, $\pi^{-r}v$, because
$\phi$ is a bijection on $K$-points. The list is then determined by the
multiplicities $m_v$ alone. Balance says these are constant on $\phi^r$
orbits. The multiset of heads is exactly the one in P07.13, and the
support map is now independent of the order. The changes $r\mapsto rs$
and two successive extensions give precisely the inclusion, restriction
and power of permutation from P07.13 ⟨1⟩5 / ⟨2⟩3. For a curve $D_n$
is smooth proper by P07.8 ⟨1⟩5. Its fixed scheme under $\pi^r$ is finite
reduced by P07.14 applied in one slot with both legs the identity **on
$D_n$**. Its points are the divisors of P07.13 ⟨1⟩1. By P07.14 ⟨1⟩5
each point has coefficient one. Under ⟨1⟩1 and the equalizer isomorphism
of ⟨1⟩4 this is the vector constant one on the twisted record, which
is the vector of the individual local terms of the labelled calculation.
Both integrations send a single supported divisor to one, since its
lift has cardinal $n!$. All arguments for $n=0$ reduce to the point
and the empty product.

**⟨1⟩QED.**

**Proof.** Steps ⟨1⟩1–4 give the isomorphism on the independent local
records and the weighted scalar formula. Steps ⟨1⟩5–6 give the exact
order, gauge and extension claims and the curve specialization.

## Diagnostics and limits

* If a vertex has two distinct loop edges of weights $a,b$, its list of
  length two has contributions $a^2,ab,ba,b^2$. Quotienting merely
  by the multiset of edges would lose one mixed history. This agrees
  with the two-copy action of the scalar $a+b$.
* For a general weighted span, the power change replaces the tail
  $\pi^r a$ by $\pi^{rs} a$. A balanced system for one choice need
  not be balanced for the next. The comparison is made anew from the
  same open laws. The inclusion of label sets in ⟨1⟩6 uses identity legs.
* A morphism of point sets identifying different vertices need not
  specify an interleaving of their lists. Such a comparison needs extra
  ordering or a sum over interleavings. The natural space for the full
  span calculus remains the open grouped diagram of P07.11. The
  support record is additional data on closing it.
