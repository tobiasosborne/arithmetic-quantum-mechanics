# Can an anonymous family of witnesses be recognized as finite affine?

**Proposed · P02.rings@1 · v1 · RingModel.charts.** The ring devices
already give a category of finite test systems by P02.11. This note
uses that output to test an extra sort of records with finite fibres
over the test systems. There is no operation indexed by a desired
arithmetic map in the original measurement vocabulary.

## Definitions

Let $\mathcal B$ be the category of finite commutative unital
$B$-algebras for a finite ring $B$, including the zero algebra, or
the category of all finite commutative unital rings with no imposed
base. One may take a small collection of representatives and transport
products and subobjects by isomorphisms. A **record family** consists
of a finite set $F(A)$ at each test device $A$, together with
single-valued reindexings $F(h):F(A)\to F(A')$ for each decoded
comparison $h:A\to A'$. Check identities and composition as actual
functions. Equality and transport of records are inputs. Individual
names can be permuted coherently at every test object. A natural
map between families is a system of functions commuting with all
reindexings. The standard family of a finite ring $R$ in this
category is $X_R(A)=\operatorname{Hom}_{\mathcal B}(R,A)$.
It is computed from P02.9–11, not postulated as a port of the
anonymous laboratory.

## Results and proofs

### P02.24 · A finite support criterion for a represented record family

**Inputs.** An arbitrary record family as above, with or without
specified natural maps $F\to X_R$, $F\to X_S$. All indexing rings
and comparisons are accepted devices and arithmetic comparison classes.
For a record $z\in F(A)$ define its size of support as the minimum
cardinality of a subalgebra $C\subseteq A$ with
$z\in\operatorname{im}(F(C)\to F(A))$. It exists since $A$ works.

**Output.** The family is naturally isomorphic to $X_T$ for a finite
$T\in\mathcal B$ exactly when the following conditions hold.

1. The value on the terminal zero algebra is a singleton. Products
   and equalizers are carried to products and equalizers by the actual
   structural arrows.
2. The support sizes of all records have one finite upper bound.

The least such bound equals $|T|$. Any record with maximal support size,
reduced to its minimal support, gives an explicit universal element and
hence an inverse. The supplied natural maps to $X_R,X_S$ give exactly
the two legs $R\to T\leftarrow S$. All natural maps $X_T\to X_U$
are induced by unique $U\to T$ and compose accordingly. Two inverse
descriptions agree by a unique isomorphism carrying their universal
elements. The natural automorphisms preserving the legs are the
opposite of the algebra automorphisms of $T$ fixing both legs.
This tests all objects and arrows using finite relations at each
stage plus a **uniform** bound. It is not a finite interrogation
of an infinite oracle.

**Depends.** Local P02.9 at 5b308ec021c3ab1d1b7da2fa5f798ea328e7dca2,
P02.11 at 0cfa29ae2bc6b47b0d5292ef0cb8222f98599954 for the finite
test category. Local P02.20 at c08d73ea2e942625f2ebfb550dfa932355661df2
for the affine interpretation and finite bases. The family of
records with its reindexing is an extra input when recognizing an
unknown family. It can be derived for a supplied apex.

**⟨1⟩1.** A represented family passes the tests with least bound $|T|$.

**Proof.** Maps from $T$ to zero are unique. A map to $A\times A'$
is determined by two arbitrary component maps over the base, and
factorization through the equalizer subalgebra of two maps is exactly
equality of their composites. The smallest supporting subalgebra of
$u:T\to A$ is its image, since every factorization must contain the
image. This has size at most $|T|$ and equality occurs at the identity.

**⟨1⟩2.** On passing data there is a record $z\in F(T)$ supported
on all of $T$, with $|T|$ equal to the largest support size.

**Proof.** The terminal record ensures nonemptiness. A bounded nonempty
set of positive integers has an attained maximum. Choose a record
attaining it, a minimizing subalgebra and a preimage record $z$ on
that subalgebra $T$. A smaller support of $z$ would support the
original record by composition, a contradiction.

**⟨1⟩3.** For each $y\in F(A)$ there is a unique arrow $u:T\to A$
with $F(u)z=y$.

**Proof.** We prove an existence statement and then uniqueness.

> **⟨2⟩1.** The record $(z,y)$ on $T\times A$ has a support
> $C\subseteq T\times A$ whose projection to $T$ is an isomorphism.
>
> **Proof.** Take a minimizing support, possible by the product
> condition. Its order is at most $|T|$ by ⟨1⟩2. The image of the
> projection supports $z$ by composition with the chosen preimage
> in $F(C)$. It must therefore be all of $T$. The projection
> is bijective by size and its inverse respects operations and
> base by surjectivity.
>
> **⟨2⟩2.** An arrow with the stated property exists.
>
> **Proof.** Compose the inverse projection of ⟨2⟩1 with the other
> projection to $A$. Applying $F$ to these arrows sends $z$ to
> the chosen preimage and then to $y$.
>
> **⟨2⟩3.** Any two such arrows coincide.
>
> **Proof.** Their equalizer is a subalgebra of $T$. It supports $z$
> by equalizer preservation and the assumed equality on $z$, so must
> be all of $T$ by ⟨1⟩2.
>
> **⟨2⟩QED.** The product construction provides existence and the
> equalizer test provides uniqueness for every record, also when a
> particular $F(A)$ is empty since no map to it can send $z$ there.

**⟨1⟩4.** The inverse is natural and gives the full ambiguity and
the legs.

**Proof.** The bijections $u\mapsto F(u)z$ commute with postcomposition
by functoriality. A natural map from $X_T$ to any $G$ is forced by its
value $w$ at $\operatorname{id}_T$, since on $u$ it must give $G(u)w$.
Conversely this formula is natural. Taking $G=X_R,X_S$ gives the legs,
and $G=X_U$ gives a map $U\to T$ with reversed composition by
substitution. Applying ⟨1⟩3 in both directions to two universal
records gives inverse arrows, as each composite must fix that record
and the identity is the unique such arrow. The automorphism statement
follows by imposing commutation with the legs on these bijections.

**⟨1⟩QED.** Steps ⟨1⟩1–4 give the test, equivalence and exact fibre.
In the test with no imposed base, products and equalizers are the same
ring constructions. No finite universal algebra over all characteristics
was needed.

### P02.25 · Why one bound is essential

**Inputs.** Any finite field $k$. On finite commutative $k$-algebras
take the universal record family $F(A)$ equal to the underlying set,
and reindex by the underlying functions.

**Output.** The family is finite at each object and passes all the
preservation tests in P02.24(1), but no finite algebra represents it.
For every finite panel of test algebras and arrows it is naturally
matched on that panel by some finite algebra.

**Depends.** P02.24 above. This countertest is about families with
no support bound. It does not weaken the universal finite-ring result.

**⟨1⟩1.** The support sizes are unbounded.

**Proof.** Products, terminal object and equalizers in the category
have their stated underlying set constructions. In $k[t]/(t^m)$ the
class of $t$ generates the entire algebra as a $k$-algebra, of
cardinality $|k|^m$ for every $m\ge1$. P02.24 therefore rules out a
finite representing object.

**⟨1⟩2.** Each finite panel has the asserted match.

**Proof.** For each element of each test algebra on the panel take
a monic polynomial vanishing there. Such a polynomial exists since
two positive powers coincide by finiteness. Take the product $P$ of
these finitely many polynomials, with an extra monic linear factor if
needed. The finite algebra $k[t]/P$ maps to a panel algebra by any
chosen image of $t$, and this choice determines the map. Evaluation
commutes with every arrow in the panel.

**⟨1⟩QED.** Steps ⟨1⟩1–2 show both the loss of finite representability
and the impossibility of detecting it on one finite panel without
a size promise.

## Sources

No representability theorem is imported. The
[proposal pp. 2 and 5](../../../../proposal/programme/05.tex) at
5af2b6838e3e881f43197efa3c01919f4f002a71 motivates uniform image
tests and families of probes.

## Open scope

Finite limits without a uniform bound describe a larger problem.
All finite devices are quantified over. The tests do not certify
that an inaccessible global experiment provides such a family.

## Diagnostics

Combining two records by the product then forcing a unique graph by
equalizers is the composition test in P02.24 ⟨1⟩3. P02.25 gives a
positive instance on every finite panel that is not globally finite.
