# Can directed comparisons recover exactly the field embeddings?

**P09.15 v1 · Proposed · GPT-6.3 Astra · 29 December 2026.**
Implements the arrow part of P09.adelic@1 and GlobalField.localization.
Uses [P09.1](controls.md#ring-reconstruction) at f08e495,
[P09.10](visibility.md#proof) at 7802db2 for a continuous contrast
when present, [P09.11](places.md#place-theorem) at 2c57a1b,
[P09.12](absolute.md#composition-and-tests) at e941c55,
[P09.13](extension.md#all-arrows-and-the-adèle-topology) at 7754df1 and
[P09.14](normalisers.md#boundary-and-comparison) at b0c67e5. The
word “comparison” below means substitution on control records. A
normalised map of Hilbert-space states has different requirements.

## Directed comparison test

**Inputs.** Two accepted systems with translation groups $X,X'$,
recovered rings $A,A'$ acting on them, full continuous modulation
groups $Y,Y'$ and perfect translation responses $L\subset X$,
$L'\subset X'$. Take the hypotheses of P09.11 in any evaluation
frame, with $L$ obtained from a joint test. In the frame coordinate,
if the frame changes by a unit $u$, the set $L$ changes to $u^{-1}L$,
so the hypotheses do not depend on that frame by P09.1 and P09.4 at
c021705, Isomorphism law. Use P09.14 to treat the two local boxes as
auxiliary witnesses for the ring. First preserve perfect responses,
without requiring equality of the remaining joint contrast.

Test a candidate substitution on anonymous translations, a function
$j:X\to X'$, by the following independent conditions.

1. It is additive and admits a transpose $j^\vee:Y'\to Y$,
   $B'(jx,y')=B(x,j^\vee y')$.
2. It carries some evaluation frame to an evaluation frame. For every
   $r\in A$ there exists $r'\in A'$ with $jr=r'j$.
3. A perfect translation response remains perfect, $j(L)\subseteq L'$.

No list of field maps is given. Treat two passing maps as the same
arithmetic comparison when one differs by postmultiplication by a
target unit preserving all perfect-response labels **as a set**.
Retain the actual map when that scale is physically distinguished.

**Output.** The reconstructed fields $F\subset A,E\subset A'$ have
exactly their ordinary field embeddings $f:F\to E$ as the arithmetic
comparisons. In evaluation frames put $L=bF,L'=b'E$. Every actual
map has the unique form for fixed $b,b'$
$$
 j(x)=b'c\, i_f(b^{-1}x),\qquad c\in E^\times ,
 \qquad
 (i_f a)_u=f_{u/v}(a_v),\quad v=u|_F ,
$$
where $f_{u/v}:F_v\to E_u$ is the completion map.
Every such $j$ reflects perfect responses as well. Its transpose is
pullback of characters. This is covariant on fields, hence the probe
direction for $\operatorname{Spec} E\to\operatorname{Spec} F$.
Further tests on the full readings restrict the arrow set as indicated
below.

## Proof of the arrow theorem

**⟨1⟩1.** Test 1 is equivalent to continuity and additivity, and
the transpose is unique.

**Proof.** Full duality gives a transpose to a continuous substitution
by composition of characters. Conversely the transpose equations
make the graph closed by separation as in P09.1, Ring reconstruction
⟨1⟩3. Its Topology lemma ⟨1⟩2 applies to the two translation
groups. Separation in the other variable gives uniqueness.

**⟨1⟩2.** Tests 1–2 give a unique continuous unital ring map
$\phi:A\to A'$ with $jr=\phi(r)j$, and $j=s\phi$ in frame
coordinates with $s\in (A')^\times$.

**Proof.** Let $u,ju$ be the paired frames of test 2. Equality on
$ju$ determines $r'$ uniquely. Intertwining sums, products and units
then gives the ring laws. Its evaluation map on these frames is
$j$ by construction, hence continuous by ⟨1⟩1. Every other frame
differs by a unit by P09.1, Ring reconstruction ⟨1⟩4, and $\phi$
takes units to units. Evaluating at the coordinate $1$ in the chosen
source frame gives a target frame $s$. Thus the displayed formula
holds in any pair of frames.

**⟨1⟩3.** Test 3 is equivalent to $\phi(F)\subseteq E$ and
$c=(b')^{-1}s\phi(b)\in E^\times$.

**Proof.** Test the response at $b$ itself. This gives membership
of $c$ in $E$ and it is an ambient unit. For $bx$ with $x\in F$,
divide the membership condition by $b'c$ to get $\phi(x)\in E$.
Conversely these two conditions imply the entire inclusion.
The restriction $f=\phi|_F$ is an embedding by unitality.

**⟨1⟩4.** A continuous unital map $\phi$ extending $f$ is forced
on every target completion.

**Proof.** Fix a target place $u$ and consider the projection
$\phi_u:A\to E_u$ under the canonical P09.11 identifications.

> **⟨2⟩1.** There is exactly one source minimal idempotent $e_v$
> with $\phi_u(e_v)=1$.
>
> **Proof.** Orthogonality in a field gives at most one. Finite
> partial sums of these idempotents converge to $1$ in the restricted
> product topology, since omitted finite coordinates of the difference
> are integral and every fixed coordinate is eventually included.
> Thus continuity and unitality give at least one.
>
> **⟨2⟩2.** The induced map $F_v\to E_u$ has $v=u|_F$.
>
> **Proof.** By ⟨2⟩1, $\phi_u(x)=\phi_u(e_vx)$ and the restricted
> field map is continuous and unital. On $F$, $|x|_v<1$ implies
> $|f(x)|_u<1$ by taking powers. Here use the metric representatives.
> Take $a\in F$ with $|a|_v>1$. Applying the implication to
> $x^m a^{-n}$ and its inverse for $x\ne0$, $m>0$ and integers $n$,
> the two ratios of log values with denominators $\log|a|_v$ and
> $\log|f(a)|_u$ lie on the same side of each rational $n/m$ whenever
> the source ratio differs from it. Hence they agree. This gives
> equivalence of the restricted place.
>
> **⟨2⟩QED.** On dense $F$ the map is prescribed. Continuity
> therefore gives exactly $f_{u/v}$, using P09.13, Recognising factors
> as completions ⟨1⟩1–4.

**⟨1⟩5.** Every embedding gives the continuous unital map $i_f$,
a closed topological embedding, with $i_f^{-1}(E)=F$.

**Proof.** P09.13, All arrows ⟨1⟩1–5 applies to this finite
extension, including inseparable embeddings. It identifies $i_f$
with $a\mapsto a\otimes1$. Complete $1$ to an $F$-basis of $E$.
In these coordinates the map is $a\mapsto(a,0,\ldots,0)$ and the
diagonal of $E$ is the set of tuples of diagonal entries from $F$.
This proves all assertions.

**⟨1⟩6.** The claimed formula is necessary and sufficient, and
$j^{-1}(L')=L$.

**Proof.** Use ⟨1⟩2–5 to obtain the formula and to verify tests
1–3 for every displayed choice. For the inverse image divide
$j(x)\in b'E$ by $b'c$ and apply the last assertion of ⟨1⟩5
to $b^{-1}x$.

**⟨1⟩7.** For $F\xrightarrow f E\xrightarrow g N$ the actual
composition in fixed line generators is
$(g,d)(f,c)=(gf,d\,g(c))$.

**Proof.** Evaluate on $x$ and cancel the two middle line scales.
P09.13, All arrows ⟨1⟩6, gives $i_g i_f=i_{gf}$. With a third
arrow $(h,a)$ both bracketings give $a\,h(d)\,hg(c)$. Identity uses
scale one. Transposing reverses the order by function composition.

**⟨1⟩8.** The equivalence on maps removes exactly $c$.

**Proof.** P09.4, Proof ⟨1⟩7, identifies the target units preserving
$L'$ with $E^\times$. They act freely transitively on the scales for
a fixed $f$, and do not change $\phi$ in ⟨1⟩2. Equation ⟨1⟩7 shows
that the quotient respects composition. Replacing $b,b'$ by $ba,b'a'$
changes $c$ to $(a')^{-1}c f(a)$, the same equivalence.

**⟨1⟩QED.** Steps ⟨1⟩1–8 prove the two-way identification, variance,
closed image, invisible scale and composition. Every global field has
the ring and line model by P09.11, Converse and calibrations.

## Full contrast and extra markings

**Inputs.** Use the P09.10 continuous contrasts $p_F,p_E$ in addition
to the arrow test. A strict comparison is required to preserve all
these translation readings.

**Output.** Strict comparisons are exactly the displayed maps with
$p_E j=p_F$. Every source contrast extends along any one such
field embedding to some target contrast. For fixed choices this need
not hold. Keeping the two box marks additionally requires
$\phi(S_i)=S'_i$.

**⟨1⟩1.** The equality of contrasts is precisely equality of the
induced functions on the embedded compact quotient.

**Proof.** By ⟨1⟩6 of the arrow theorem the map on cosets is
injective. It is a topological embedding by compactness of the
source quotient and the Hausdorff property of the target. Each
function descends by P09.10, Proof ⟨1⟩6.

**⟨1⟩2.** An extension exists for any chosen $j$.

**Proof.** Scale the two translation groups by $b^{-1}$ and
$(b'c)^{-1}$ so $j$ becomes the first-coordinate inclusion in
⟨1⟩5 above. Identify $A'/E$ in these coordinates with
$(A/F)^n$, $n=[E:F]$. Let $p$ be the descended source contrast
with the same change of scale. Use on this product
$$
 p(z_1)\prod_{i=2}^{n}\frac{1+p(z_i)}2 .
$$
Each factor is positive definite by taking the average with the
constant one where indicated. Products on separate variables are
positive definite by tensoring finite Gram realisations (obtain
them by quotienting the finite Gram seminorm). The function is real,
continuous and equals one exactly at zero since the later factors
lie in $[0,1]$ and $p$ has this unique maximum. It restricts to
$p$ on the first coordinate. Use P09.10, Proof ⟨1⟩6, and undo the
scales.

**⟨1⟩3.** Intertwining a marked box is equivalent to preserving the
corresponding scalar.

**Proof.** The intertwiner determines its target scalar uniquely by
the frame test in the arrow theorem ⟨1⟩2. Conversely the scalar
condition gives the intertwining by substitution. For the dual roles
use the inverse conjugation on characters by P09.1, test 2.

**⟨1⟩QED.** The extra requirements are exactly the specified
equalities. Their preservation under composition follows by substitution.
Existence in ⟨1⟩2 uses a basis for a given arrow and does not assert
a functorial choice of contrasts for simultaneously given arrows.

## Tests and exclusions

Identity on a fixed ring with the same response line preserves all
perfect labels under a change from $p$ to $(1+p)/2$, but the identity
of the translation labels need not preserve their full readings. Thus
the arithmetic equivalence and strict comparison have different types.
With a proper extension, the image of $i_f$ is a proper closed
subspace by the first-coordinate description. A demand for an
invertible translation comparison would lose this arrow. No
normalised inter-register channel is supplied by the transpose test.
