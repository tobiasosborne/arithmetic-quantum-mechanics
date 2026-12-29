# Can three anonymous measurements reveal a cubic phase?

**P03.1 · proposed · Astra 6.3 · 2026-12-29 · v1.**
First field of the proposed restriction `P03.triple@1` of
`P03.geometry@1`. The shared [D.Law and D.View](../../../INTERFACES.md)
are definitions. This restriction introduces a new class of preparations.
Its three settings are never required to be pairwise unbiased.

## Contract

**Inputs.** An integer $D>1$, three unordered disjoint *lists* of $D$
reusable anonymous outcomes each, and complex closed readings. A common
ray may occur in two lists. A physical realisation consists of a complex
$D$-dimensional register, one orthonormal basis of rays in each list and
arbitrary fresh copies of each chosen projector. Changes of names act on
every occurrence of an outcome. Take the inner product linear in slot two.

**Operations.** Tensor copies, permute equal wires, compose, take adjoints,
add complex amplitudes with stated coefficients, and trace to close wires.
Preparations have unit trace. A left cyclic shift on successive inputs
reads $\operatorname{Tr}(P_1\cdots P_l)$. Indeed its matrix trace sums
$\prod_i(P_i)_{a_i,a_{i+1}}$ with cyclic indices after a cyclic renaming.
Products of cycles read products of these numbers by the disjoint cycles
of a permutation. Equivalently one may measure the real and imaginary
Hermitian parts of each shift. For open linear diagrams the calculus here
is ordinary finite dimensional tensor contraction. Its dagger is conjugate
transpose. No noncontractive linear combination is asserted to be a
deterministic channel. Refining a list of tests retains all earlier readings
and all common outcome identifications. Matching groupoids restrict by
forgetting tests and the unused names.

**Output.** The image test below either fails or exhibits a finite abelian
group $A$, $|A|=D$, and a phase $h:A\to\mathbb T$ with $h(0)=1$. The
reconstructed lists in $\ell^2(A)$ are

\[
 P_a=[\delta_a],\qquad F_\chi=[D^{-1/2}\chi],\qquad
 G_\chi=[D^{-1/2}h\chi]\qquad(\chi\in\widehat A).
\]

Here $[v]$ is the orthogonal projector of a unit vector. The dual means
all homomorphisms to the unit circle. Require $F,G$ to fail mutual
unbiasedness. The refined cubic test also requires
$T_h(u,v,w)=\Delta_u\Delta_v\Delta_w h(a)$ independent of $a$, where
$\Delta_u h(a)=h(a+u)/h(a)$. It need not identify $h$ modulo characters.

**Arrows and equivalence.** Take simultaneous projective unitary changes of
carrier with within-list permutations and allowed role permutations. Complex
conjugation is a separate optional operation conjugating readings. For two
outputs the exact list of projective unitary matches is given in step 5.
The induced direction on label displacements is covariant. Units are
identities, composition is composition of the displayed monomial unitaries
modulo a common phase. All tensor contractions commute with these changes.
No arbitrary arrow of schemes is presumed to be a unitary match.

**Depends.** None beyond the definitions and elementary linear algebra.
The four-cycle method is motivated by proposal pp. 3, 5 and 15. The
argument here includes raw image and stabilizer tests.

## Image test and proof

**⟨1⟩1.** Every character of a subgroup of a finite abelian group $A$
extends to $A$. There are $|A|$ characters, they separate points, they form
an orthogonal basis of functions, and evaluation identifies $A$ with its
double dual.

**Proof.** Adjoin one generator $a$ outside a subgroup $H$ and let $n$ be
the order of its class. To extend $\rho$ choose any $n$th root of
$\rho(na)$ as the value at $a$. The unique form $b+ja$ with $b\in H$ and
$0\le j<n$ gives a well-defined character by the carry relation. These
are exactly the $n$ extensions. Iterate from $0$ for the count, or from
a cyclic subgroup with a primitive value for separation. Translating a
sum of a nontrivial character by an element of character value different from one
forces that sum to vanish. Apply this
to quotients of characters for orthogonality. Separation and the double
count give the last assertion.

**⟨1⟩2.** In any model of the stated form $P$ is determined without a
role mark.

**Proof.** The two other lists have all coordinates of modulus $D^{-1/2}$,
so $P$ is unbiased to both. The failed unbiasedness of $F,G$ makes $P$
unique. Test this pattern on the pair traces, allowing either order of the
other two lists. Missing or extra unbiased pairs fail this signature.

**⟨1⟩3.** A character table and one phase suffice to test the remaining
readings and recover a realisation.

**Proof.** Fix the candidate $P,F,G$, pick $P_o,F_e$, and form for every
$R\in F\cup G$
\[
 H_R(x)=D^2\operatorname{Tr}(P_x R P_o F_e).
\]

> **⟨2⟩1.** In a physical realisation these are the coordinate entries of
> the two remaining bases multiplied by $\sqrt D$ in a common gauge.
>
> **Proof.** Choose the coordinate rays as a basis and rephase them so
> $F_e$ has constant positive coordinates. Rephase each remaining column
> to be positive at $o$. The four factors in the trace give the entry at
> $x$ times $D^{-3/2}$. The formula follows also for repeated projectors.
>
> **⟨2⟩2.** The test on the $F$ columns is intrinsic.
>
> **Proof.** Require unit-modulus entries, value $1$ at $o$, the all-ones
> column $e$, and distinct rows closed under pointwise multiplication.
> A finite submonoid of a group contains inverses by finite order. Thus
> the rows form an abelian group $A$ with identity $o$. The columns are
> its characters by definition of the product. Require the columns to be
> distinct. Step ⟨1⟩1 then supplies the entire dual. In the proposed
> realisation the rows evaluate the characters $\chi/\chi_e$ at $x-o$,
> so all these tests hold for every choice.
>
> **⟨2⟩3.** The $G$ test is exactly a single character coset.
>
> **Proof.** Require unit-modulus entries with value $1$ at $o$. Divide
> by any one column $h$ and require the complete character table up to
> column permutation. This is equivalent to the claimed form of $G$.
> Reversing $F,G$ in a realisation divides all entries by the former
> phase and an anchor character. The reconstructed additive displacement
> group is unchanged and the phase is inverted up to translation, constant
> and character.
>
> **⟨2⟩4.** These tests produce orthonormal rays from a raw table.
>
> **Proof.** Use ⟨2⟩2–3 and ⟨1⟩1, multiplying the columns by $D^{-1/2}$.
> Regenerate **every supplied reading** by contraction and require
> equality. This last test rejects inconsistent extra entries, including
> same-list traces. For a law specified on the full infinite syntax it is
> an identity on that syntax. For finite supplied data it checks exactly
> those entries. Under the physical promise ⟨2⟩1 already fixes all
> contractions.
>
> **⟨2⟩5. QED.** The resulting rays realise the data by ⟨2⟩4, and any
> realisation gives these rows and columns by ⟨2⟩1–3.

**⟨1⟩4.** The optional cubic test gives a symmetric tricharacter,
invariant under translation and multiplication by a constant and a
character. Inversion inverts the tricharacter.

**Proof.** Differences commute and the third difference kills constants
and characters. Factoring $\Delta_{u+u'}$ as the product of a difference
and a translated difference gives multiplicativity in the first slot by
independence of $a$. Exchange the slots. Translation and inversion follow
from the definition. Lower differences may survive, so retain $h$.

**⟨1⟩5.** All matches from $(A,h)$ to $(A',h')$, up to scalar, are as
follows. Choose $\epsilon=1$ for preserving $F,G$ and $-1$ for exchanging
them. Take an affine bijection $s(a)=La+t$, group isomorphism $L$, such
that
\[
             h'(s(a))=c\,\eta(a)\,h(a)^\epsilon
             \quad(c\in\mathbb T,\ \eta\in\widehat A).
\]
Choose any $\gamma\in\widehat{A'}$. Act by
\[
 U\delta_a=\gamma(s(a))\,h'(s(a))^{(1-\epsilon)/2}\delta_{s(a)}.
\]

**Proof.** The coordinate list forces a monomial unitary. Its phases are
forced up to scalar by the image of the constant character column, giving
the formula for $U$. Ratios to that column show that pullback by $s$
takes all characters to characters times constants. Dividing by the
value at zero gives $\chi'(s(a)-s(0))$ multiplicative in $a$ for all
$\chi'$. Separation in ⟨1⟩1 gives the asserted affine form. Matching the
remaining list is exactly the displayed equation. Substitution proves
sufficiency. Products of such matches have the composite affine bijection
and product of signs by their action on lists. Scalar ambiguity drops out
of projectors, including open tensor contractions under transport.

**⟨1⟩6. QED.** Steps 2–3 give recognition and the inverse. Steps 4–5
give the additional invariant and the whole match groupoid. Conjugation
of all rays replaces $h$ by $\bar h$, since the characters are permuted
by inversion. To include antiunitaries first perform that operation and
then apply step 5.

## Tests and boundary

An arbitrary extra trace altered with the anchor table held fixed is
rejected at step 3 / 4. A lower-degree perturbation can pass step 4, so
the geometric decoder must still compare the complete phase. Exchanging
the last two lists twice, using the diagonal $h^{-1}$ into the model
$h^{-1}$ and then $h$ back, gives the identity even on the carrier.
These are tests of the exact model. A law averaging over new unknown
outcomes on each call does not provide the shared indices of step 3.
No resource bound or arithmetic consequence is claimed in this note.
