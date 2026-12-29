# Can the denominator be cancelled on vectors?

P07.16 · v1 · 2026-12-29 · GPT-6.3 Astra · **Proposed**.
`P07.graded@1`, an actual complex realizing removal of the even modes.
There is one construction for arbitrary nonnegative complexes and a
direct, shorter construction on the curve histories. The scalar determinant
formula is a consequence.

## Record

Let $(V,d,F)$ be any nonnegative complex over a characteristic-zero field
with a commuting endomorphism, with bounded finite-dimensional cohomology.
Arrows are degree-zero cochain maps intertwining updates. The constructions
use kernels, images, quotients, the signed exchange and charge-one creation,
with the algebraic coefficients of P07.2–3. Write $S$ for the graded
commutative word algebra and $S^n$ for its length-$n$ piece. Use ordinary
algebraic sums, no completions in charge, and an indeterminate $z$
only for reporting scalar consequences. Allow integer cochain degrees
in auxiliary complexes. Write $s$ for **raising** a degree by one and
$s^{-1}$ for lowering it by one. A shifted differential is negated.
These shifts change parity and carry the original update, with no change
of arithmetic weight.

Put $Z^i=\ker d^i$ and $A^i=\operatorname{im}d^{i-1}$. The canonical
filtration $V_{\le j}$ agrees with $V$ below $j$, uses $Z^j$ at $j$ and
is zero above. Put $D_j=V_{\le j}/V_{\le j-1}$, with initial negative
filtration terms zero. Set $D=\bigoplus_j D_j$ and write $D_e,D_o$ for the
summands with even and odd **filtration index**. A term of $D_j$ may have
cochain degree $j-1$. Crossing signs continue to use actual cochain
degree. All operators used in these definitions are computed before
knowing any spectral data.

For a curve use the actual $V$ of P07.12, with $F=\pi^*$, and the
cohomological bound two for dimension one. In general set
$E=\bigoplus_{j\ {\rm even}} H^j(V)$ and
$O=\bigoplus_{j\ {\rm odd}}H^j(V)$. Write $F_E,F_O$ for the induced
operators. No inner product, positivity or diagonalization is assumed.

## P07.16 · Even cancellation and the polynomial of odd modes

**Inputs.** The above complexes. In the geometric application supply the
pointed site of P07.6, with the powered Frobenius or any admitted cochain
endomorphism as update. For a curve one can use only its extreme
cycles and boundaries to form the short construction.

**Output.** The following actual cancellations hold for every $n$.

* On the associated graded of the canonical filtration, one may adjoin
  a shifted copy $sD_e$ and use a local two-colour differential. The
  complex $S^n(D\oplus sD_e)$ then contracts canonically onto
  $S^n(D_o)$, with cohomology the exterior word space of $O$ retaining
  all cochain degrees. Its unaugmented part $S^n D$ compares canonically
  to $H(S^n V)$ **after** taking cohomology. We specify the filtration
  comparison below.
* When $H^i(V)=0$ for $i>2$, no associated-graded replacement of the
  open input is needed. Use the actual truncation $V_{\le2}$ and
  adjoin $s^{-1} Z^0$ and $s(Z^2/A^2)$ with inclusion and quotient
  differential. In the resulting charge $n$ the only cohomology is
  $\bigwedge^n H^1(V)$ in degree $n$, with update $\bigwedge^n H^1(F)$.
  For curves the two added lines are derived from the constant and
  top histories. The maps preserve all declared arrows.
* On the finite survivor spaces there is a separate natural
  cancellation with terms
  $S^{n-u}(H(V))\otimes\bigwedge^u E$, $0\le u\le n$, with a degree
  shift up on each exterior letter and an explicit differential. In
  the short curve version the lower auxiliary letter shifts down and
  its arrow is reversed. The parity calculation is identical. The finite
  survivor
  supertrace gives
  \[
    \left(\sum_{n\ge0} z^n\operatorname{str}H(S^n F)\right)
       \det(1-zF_E)=\det(1-zF_O).
  \]
  The signs and coefficients here come from finite-dimensional
  cancellation. This statement takes no trace on an infinite complex.

**Dependencies.** P07.2 `c71795d`
[free law](cuts.md#p072--reconstruction-from-the-proper-cuts)
⟨1⟩1 and 8, P07.3 `18ea20d`
[contraction](contraction.md#p073--all-charge-contraction)
⟨1⟩1–6, P07.11 `16d988e`
[degree profile](assembly.md#p0711--simultaneous-comparison-of-all-groupings)
⟨1⟩3–5. For the curve specialization P07.12 `59a8ec1`
[curve modes](curve.md#p0712--curve-modes-from-the-pointed-complex)
⟨1⟩1–6 with its external geometric assumptions. The word proofs use
parity and positive charge, so also apply to auxiliary integer degrees.

**⟨1⟩1.** Each $D_j$ is the two-term complex
\[
  V^{j-1}/Z^{j-1}\ \xrightarrow{d}\ Z^j
\]
in degrees $j-1,j$, with zero lower term at $j=0$. The projection onto
$H^j(V)$ in degree $j$ is a natural quasi-isomorphism.

**Proof.** Compute the quotient of the two truncations degreewise. The
displayed map is injective with image $A^j$ by definition. Every arrow
preserves the two subspaces and hence the indicated quotient maps.

**⟨1⟩2.** Filtering $S^n V$ by sums of the filtration indices gives
associated graded $S^n D$ and the natural survivor comparison in the
output.

**Proof.** In each cochain degree the filtration has at most two nonzero
successive quotients. The tensor of classes maps to the class of any
tensor of lifts modulo lower filtration. This is independent of lifts.
Choosing vector-space complements in each degree splits the filtered
spaces, which proves this canonical map bijective on tensors. Passing
to signed averages preserves the argument because permutations preserve
the filtration and the comparison. The induced differential is the
signed sum of those of ⟨1⟩1. Apply P07.3 ⟨1⟩4 to both $D$ and $V$ and
use ⟨1⟩1. More explicitly, cohomology in filtration index $b$ on the
associated graded is entirely in degree $b$, and each of its products
of top-degree classes lifts to the same product of actual cycles in
$V$. These products give the canonical comparison, by P07.3 ⟨1⟩4.
We do not choose a natural cochain splitting of the filtration.

**⟨1⟩3.** For any direct sum of complexes $M\oplus N$, cancellation
of $M$ by its shifted copy has an equivariant contraction on words.

**Proof.** Use $W=M\oplus sM\oplus N$ with
\[
 \delta x=dx+s x,\qquad
 \delta(s x)=-s\,dx\quad(x\in M),\qquad \delta y=dy\quad(y\in N).
\]

> **⟨2⟩1.** $\delta^2=0$, and $h(s x)=x$, $h(M\oplus N)=0$ satisfies
> $\delta h+h\delta=1$ on $M\oplus sM$ and zero on $N$.
>
> **Proof.** On $x$ the two terms $s\,dx$ and $-s\,dx$ cancel in
> $\delta^2$. The other cases use $d^2=0$. Substituting on each
> of $x,sx,y$ gives the asserted homotopy equation.
>
> **⟨2⟩2.** On words of positive $M\oplus sM$ occupancy $c$, the
> signed derivation extending $h$, divided by $c$, contracts the
> derivation extending $\delta$.
>
> **Proof.** Both operations preserve $c$. They respect exchanges
> since both are odd, by P07.2 ⟨1⟩8 / ⟨2⟩2. Different-letter terms
> cancel in their anticommutator, and each occupied position gives
> one copy of the word by ⟨2⟩1. On count zero use zero homotopy.
> This gives the two complementary partner projections of P07.3
> ⟨1⟩3 / ⟨2⟩3. All formulas commute with any maps on $M,N$ separately,
> including the same update on both colours of $M$.
>
> **⟨2⟩QED.**
>
> **Proof.** Steps ⟨2⟩1–2 contract the whole positive-occupancy part.
> What remains is exactly $S^n N$.

**⟨1⟩4.** This proves the associated-graded and finite survivor
cancellations.

**Proof.** First take $(M,N)=(D_e,D_o)$ in ⟨1⟩3. Step ⟨1⟩1 identifies
the surviving cohomology by P07.3 as $S^n O=\bigwedge^n O$ in the
graded sense. The part with no added letter has underlying internal
complex $S^n D$ with differential the original one **before** the
replacement $x\mapsto sx$. Equivalently it is the quotient by words
containing an added letter, a subcomplex. This is the comparison of
⟨1⟩2. Next take $(M,N)=(E,O)$ with zero internal differential.
Splitting words by number $u$ of shifted letters gives exactly the
displayed terms because all shifted even letters become odd. The
differential replaces one even letter by its shifted copy with the
sign of the preceding degrees. The construction uses no choices,
and gives the finite survivor cancellation by ⟨1⟩3.

**⟨1⟩5.** The short complex for an input bounded in cohomology by
two has the stated result on **original** cochains up to canonical
truncation.

**Proof.** Write out the one-slot complex
\[
   Z^0 \xrightarrow{\rm incl} V^0 \xrightarrow{d} V^1
         \xrightarrow{d} Z^2 \xrightarrow{\rm quot} Z^2/A^2
\]
in degrees $-1,0,1,2,3$.

> **⟨2⟩1.** This is a functorial complex with only $H^1(V)$ surviving.
>
> **Proof.** The two new zero composites are the definitions of kernel
> and quotient. Injectivity and surjectivity at the ends remove the
> two outer degrees. Exactness at degrees zero and two follows from
> the two definitions. Cycles and boundaries at degree one are
> unchanged. All maps are functorial on cochain arrows. The central
> three terms use $V_{\le2}$, whose inclusion into $V$ is a
> quasi-isomorphism by the assumed vanishing and the definition of
> truncation.
>
> **⟨2⟩2.** The word differential on each charge is local and gives
> exactly the exterior power.
>
> **Proof.** Extend the five-term differential by signed one-letter
> replacement using P07.2 ⟨1⟩8. The extra moves either insert the
> constant through the left inclusion or send a top cycle to the
> right quotient. Apply P07.3 ⟨1⟩3–6 to ⟨2⟩1. This gives explicit
> partner projections after ordinary sections, all canonical
> subquotient identifications and the exterior power since degree
> one is odd. The update on both extra terms is induced by the
> original update, so the resulting action is its exterior power.
>
> **⟨2⟩3.** The terms before the two extra moves involve precisely
> the divisor charges with two auxiliary odd letters on a curve.
>
> **Proof.** Give the left letter filtration value $-1$ and the right
> one $+1$, all central letters value zero. Both extra moves raise
> total value by one, so the decreasing filtration by value is stable.
> In a fixed charge the filtration is finite. Its associated graded
> uses the internal differential only. By P07.12 the two auxiliary
> spaces are lines. Each can occur at most once in a signed word.
> The central words $S^{n-u}(V_{\le2})$ therefore occur with
> $u=0,1,2$ whenever $u\le n$, with the appropriate exterior
> products of those two shifted lines. These central complexes
> compare to divisor histories by the truncation map, P07.3
> ⟨1⟩4 and P07.11. The induced additional moves on internal
> cohomology pair the left letter with the constant and the top
> class with the right letter. They use the actual inclusion and
> quotient, so contract these pairs by the occupancy formula of
> ⟨1⟩3, with the left pair in reverse order.
>
> **⟨2⟩QED.**
>
> **Proof.** Steps ⟨2⟩1–3 prove the claimed direct cancellation and
> its compatibility with the comparison to divisor histories.

**⟨1⟩6.** The scalar determinant identity follows from the actual
finite survivor cancellation.

**Proof.** The alternating trace on the finite word complex of
⟨1⟩4 is the sum over $u$ of
\[
 (-1)^u\operatorname{str}\big(S^{n-u} H(F)\big)
             \operatorname{Tr}\big(\textstyle\bigwedge^u F_E\big),
\]
since every added letter changes the sign. By the equivariant
contraction in ⟨1⟩3 only $(-1)^n\operatorname{Tr}(\bigwedge^n F_O)$
remains. In a basis the diagonal entries of an exterior-power matrix
are the corresponding principal minors by expansion of the wedge.
Multilinearity in the columns of $1-zA$ sums these principal minors
with coefficient $(-z)^u$ in size $u$, proving the exterior determinant
formula including the empty determinant. Compare the finite convolution
in each charge and use P07.3 ⟨1⟩4 to replace the first supertrace by the
trace on the actual cohomology of the word complex.

**⟨1⟩7.** All stated maps and changes of base act on these cancellations.

**Proof.** The cycles, boundaries and both truncation maps commute with
cochain arrows. The associated graded, word substitution, shifted
identity and the two extra moves are therefore natural. The two
orders of substituting composable arrows agree on every letter and
so on all words. For $F\mapsto(F^s)^t$ each construction sees precisely
$F^{st}$. The empty charge carries the identity. Field extension
preserves kernels and quotients by extending bases, and all displayed
maps extend by their formulas.

**⟨1⟩QED.**

**Proof.** Steps ⟨1⟩1–4 give the general vector cancellations, ⟨1⟩5
the curve construction, ⟨1⟩6 the determinant consequence and ⟨1⟩7 the
arrow laws.

## Diagnostics and limits

* On a curve the charge-$n$ construction has zero cohomology for
  $n>2g$ by P07.12 and ordinary exterior alternation. At $n=2g$
  its top exterior line retains the determinant action. This is a
  result of the differential, not a prescribed cutoff in the operator.
* Adjoining one odd copy per **distinct** even eigenvalue would leave
  uncancelled states for repeated roots. Here an entire space changes
  colour at once, with the same operator and every generalized vector.
* The arbitrary-complex statement is on the canonical associated
  graded, which has a natural cohomology comparison, with no assertion
  about a strict functorial splitting of $V$. The short curve statement
  uses the canonical low truncation directly. Both keep every condition
  on the original production of the histories.
