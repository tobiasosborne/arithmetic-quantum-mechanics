# Can an arbitrary affine arrow preserve every reading by pullback?

**P01.4 v1 · Proposed · GPT-6.3 Astra · 29 December 2026.**
Implements the affine comparison fields of `P01.duality@1`.
The precise choice of observed equalities matters. Here a reading is a
function over allowed changes of resolution. Precomposition acts on that
function. A single distinguished resolution is accessible but need not
be fixed by an arrow. See [the obstruction](obstruction.md) for what a
stronger demand would exclude.

## Changes of resolution derived from one law

**Definition.** On a passing chart, a collapse is an equivalence on controls
stable under replacing inputs in the two lookups of
[P01.1 v1](local.md#local-inverse-theorem), and under the inverse lookup
$X_a\mapsto X_a^{-1}$. These conditions are tests on words. No supplied
ideal, point or map participates. The quotient controls carry the induced
lookups and mark. Take their law by the forward construction of P01.1.
Equality of all original controls gives the finest resolution.

A spectator is one freely adjoined classical control. For $n\geq0$ build
$R[n]$ from the recovered control ring $R$ by finite formal sums of
coefficient records with exponent vectors in $\mathbb N^n$, with pointwise
addition and convolution on exponent vectors. Denote the $n$ individual
free records by $t_i$. For the zero ring this construction is the zero
ring. These are formal extensions made by a fixed rule, with no supplied
readings. A finite record is a finite expression in the two lookups,
negation, constants and $t_i$. There is no separate gate for each expression.

Use **all** collapses $C$ of $R[n]$, with law on the quotient denoted $m_C$.
The resulting indexed theory $\mathcal A(R)$ has the same wiring at each
index $(n,C)$, with the original controls and free records interpreted
there. Control expressions are allowed as classical preprocessing. Identify
two open expressions in $n$ spectators when their operators agree at all
collapses after adding any finite number of further spectators. This tests
open equations in all larger contexts. An operator is evaluated on the
full tensor powers of the quotient's minimal wire. A closed reading is the
corresponding complex-valued function. Probabilities are squared moduli
when a normalized branch is specified.

**Operational status.** The original device, its exact coincidences and the
free extension rule determine these laws. Each resulting law has independent
transition tests by P01.1. A free extension is a mathematical test of
possible contexts. It need not be physically installed on a single device.
The finite collapse resource and the infinite obstruction are quantified
in [P01.5](obstruction.md). This distinction is essential in using the
duality as a physical model.

## Comparison test

For source controls $A$ and target controls $B$ give a relation
$P\subset A\times B$ meeting every source control, with the two marks
paired. For each target collapse $D$ in $n$ spectators require a **single**
source collapse $\theta_n(D)$ at the same arity such that the following
test passes. Pair constants by $P$, leave spectators fixed, and form
identically wired closed comparisons. Every choice of matches, including
independent choices on repeated occurrences, must give
$$
             W_{\theta_n(D)}(w)=W_D(w').
             \tag{2}
$$
This includes all settings formed by classical lookup expressions. It
suffices to require (2) on pairwise inner products of word preparations.
Comparisons are the passing relations with these pullbacks. No substitution
is declared admissible by knowing a geometric map. Equality of comparisons
is equality of the tested relation and pullbacks on labelled charts.
Coherent wire identifications are required to intertwine the preparation
and the moves on the generated subspace.

## Affine comparison theorem

**Inputs.** Any two passing laws of P01.1, with the resolution rule above.
Write $R,S$ for the recovered rings and use the forward chart for each
via P01.1 ⟨1⟩5.

**Output.** The comparison test gives a natural bijection
$$
 \operatorname{Comp}(\mathcal A(R),\mathcal A(S))
        \cong \operatorname{Hom}_{\rm CRing}(R,S).
$$
Every induced map preserves the diagram operations, all contextual open
equalities, closures by pullback, refinements and free substitution.
There are no extra wire choices on the generated subspace. The bare
relation can be tested using just constant controls and the finest target
resolution, allowing one source collapse. Every resolution pulls back
uniquely. Among rules that include the finest law at every chart and
realize every substitution of constants and finitely many freely assigned
controls at a single common resolution, all the displayed collapses are
necessary up to equality of their entire marked readings.

**Depends.** Local proof P01.1 v1 at `28371cc`,
⟨1⟩2–⟨1⟩6, for the marked ring, its normal basis and its canonical
wire. No other input.

**⟨1⟩1.** The collapses of any control ring $T$ are exactly its ideals,
ordered by inclusion, including $T$ itself.

**Proof.** The class $I$ of zero is closed under subtraction by the lookup
conditions, and under multiplication by every element since $0a=0$.
Subtracting the second control gives $u\sim v$ iff $u-v\in I$.
Conversely differences in any ideal are stable under all three lookups,
using $uv-u'v'=(u-u')v+u'(v-v')$. The quotient operations are well-defined
and satisfy the ring laws by taking classes. The order follows from the
difference test. We henceforth identify a collapse and its ideal.

**⟨1⟩2.** The free construction allows every assignment of constants by a
unital homomorphism $h:R\to T$ and of the $n$ extra controls by any tuple
$d\in T^n$ exactly once.

**Proof.** Send a record with coefficients $a_\nu$ to
$\sum_\nu h(a_\nu)\prod_i d_i^{\nu_i}$, where an empty product is $1$.
This finite sum is additive. Distributing a product adds exponent vectors
and sums coefficients over their decompositions, precisely convolution.
The constant $1$ is preserved. Each record is the indicated sum of
monomials so the values force uniqueness. Convolution itself is associative
and commutative since rebracketing and permuting the finite sums over
decompositions do not change the terms.

**⟨1⟩3.** A passing relation is the graph of one unital ring map.

**Proof.** Use only zero spectators and $D=0$, the finest target collapse.

> **⟨2⟩1.** Each source control has a unique target match.
>
> **Proof.** If $a$ matches $b,b'$, compare $X_a\Omega$ with itself
> using the two choices. Equation (2) forces
> $\langle X_b\Omega,X_{b'}\Omega\rangle=1$. The first normal coordinate
> in P01.1 ⟨1⟩2 gives $b=b'$. Totality gives existence. Denote the
> function by $f$.
>
> **⟨2⟩2.** $f$ preserves sums and the unit.
>
> **Proof.** Pair $X_{a+a'}\Omega$ with $X_aX_{a'}\Omega$. The input
> comparison is $1$ in every quotient, so the two first coordinates of
> the target agree. The marks are paired by hypothesis.
>
> **⟨2⟩3.** $f$ preserves products.
>
> **Proof.** Pair $Z_{aa'}\Omega$ with $[X_a,Y_{a'}]\Omega$. By
> P01.1 ⟨1⟩2 / ⟨2⟩3 the comparison is $1$ in every quotient.
> The third coordinates in the target give $f(aa')=f(a)f(a')$.
>
> **⟨2⟩QED.** The total function from ⟨2⟩1 preserves both operations
> and the unit. Additivity forces $f(0)=0$ and $f(-a)=-f(a)$ by
> cancellation in the additive group.

**⟨1⟩4.** For any passing relation its resolution map is forced to be
$\theta_n(D)=f[n]^{-1}D$, where $f[n]:R[n]\to S[n]$ is coefficientwise $f$.

**Proof.** By ⟨1⟩2 this is the unique extension fixing the spectators.
For every record $p$, the return of $X_p$ in the source is $1$ exactly
when $p\in\theta_n(D)$, by the first coordinate in P01.1. The target
condition is $f[n](p)\in D$. Equation (2) equates the two tests for all
$p$. Thus the index is forced, including at the zero ring.

**⟨1⟩5.** Conversely every unital $f$ satisfies (2) with the forced
pullback, and the generated wire identification is canonical.

**Proof.** Put $C=f[n]^{-1}D$.

> **⟨2⟩1.** The induced $i:R[n]/C\to S[n]/D$ is an injective unital
> homomorphism.
>
> **Proof.** Two records have the same image precisely when their
> difference belongs to $C$. Operations descend by ⟨1⟩1.
>
> **⟨2⟩2.** Applying $i$ to each of the three coordinates is an
> isometry $V$ of the source wire onto the closed span of matched basis
> records. It intertwines the moves and their adjoints.
>
> **Proof.** Injectivity maps the orthonormal basis to an orthonormal
> family. Formula (1) of P01.1 uses only ring operations and sends the
> image into itself, as do the inverse moves. Thus the image reduces
> those matched moves. The origin and its adjoint intertwine because
> $V\Omega=\Omega'$ and $V^\dagger V=1$.
>
> **⟨2⟩3.** For every diagram $T:k\to l$ on matched records,
> $T'V^{\otimes k}=V^{\otimes l}T$, with the zeroth tensor power the
> scalar identity.
>
> **Proof.** Step ⟨2⟩2 gives the generators and their adjoints.
> Permutations commute with identical tensor powers. The identity
> propagates by composition, parallel product and linear combination.
> Apply this induction also to the expression for each adjoint.
>
> **⟨2⟩QED.** Evaluation on the vacuum gives (2). The map on the
> cyclic image is forced on all words, hence unique by P01.1 ⟨1⟩1.
> The image includes every basis record over $i(R[n]/C)$ since all
> normal words are available there.

**⟨1⟩6.** A contextual open equality in the source becomes an equality
on the entire target wire at every target resolution.

**Proof.** An equality after compression alone would be insufficient.
Let $T,U:k\to l$ be equal in the source with $n$ spectators. Fix a target
collapse $D$ with $n+r$ spectators and any two tensor basis vectors on
the target input and output.

> **⟨2⟩1.** The finitely many coordinates of both basis vectors can
> simultaneously be assigned to $3(k+l)$ additional free controls.
>
> **Proof.** Each normal vector has three labels in $S[n+r]/D$ by
> P01.1 ⟨1⟩2. Choose representatives there and extend the map of
> constants $R\to S[n+r]/D$ and original spectators by ⟨1⟩2. This
> gives $h:R[n+3(k+l)]\to S[n+r]/D$.
>
> **⟨2⟩2.** The matrix coefficient of $T'-U'$ between the two vectors
> vanishes.
>
> **Proof.** At the source collapse $\ker h$ the corresponding normal
> words have equal coefficients for $T,U$ by contextual equality.
> The induced injection of this quotient into the target gives exactly
> the isometry of ⟨1⟩5 / ⟨2⟩2, with extra controls sent to the chosen
> coordinates. Apply ⟨1⟩5 / ⟨2⟩3 on these words.
>
> **⟨2⟩QED.** Tensor basis vectors have dense linear span even for
> infinite control sets. Finite expressions use bounded operators, so
> equality of all matrix coefficients gives equality on the whole wire.

**⟨1⟩7.** Pullback preserves refinement, insertion of further controls,
identities and composition, with no projective factors.

**Proof.** Inverse images preserve inclusions of ideals. Substitution of
a tuple of control expressions is the map in ⟨1⟩2. Applying $f$ to the
coefficients before or after substitution gives the same answer on every
generator, hence the same record by uniqueness. For $R\xrightarrow f S
\xrightarrow g T$, extension gives $(gf)[n]=g[n]f[n]$. Thus
$\theta^{gf}_n(D)=\theta^f_n(\theta^g_n(D))$. The coordinate injections
of ⟨1⟩5 compose literally on these quotients. The identity acts trivially.
Tensoring and inserting identities preserve these equalities.
Changing marked chart coordinates conjugates each $f$ by the two ring
isomorphisms of P01.1 ⟨1⟩6. All coherence follows on basis vectors.

**⟨1⟩8.** Every collapse is necessary as a whole marked law in a
resolution rule with the stated universality.

**Proof.** Given any ideal $I\subseteq R[n]$, take the chart of
$T=R[n]/I$. Assign constants and free controls by their classes there.
The finest target resolution gives returns $1_{p\in I}$ for all $X_p$.
A common source resolution reproducing every one of these tests must
have precisely this zero class by ⟨1⟩1. Distinct ideals differ on a
single such test. This is a lower bound on possible simultaneous readings,
independent of how the resolutions are stored.

**⟨1⟩QED.** Steps ⟨1⟩3–⟨1⟩5 give the inverse bijections and show
that a single target resolution suffices to recognize the bare graph.
Steps ⟨1⟩6–⟨1⟩8 give contextuality, functoriality and the asserted
minimality. P01.1 ⟨1⟩6 identifies the invertible comparisons.

## Scope of the export

**Adapter.** On affine charts the probe direction for
$\operatorname{Spec} S\to\operatorname{Spec} R$ is
$\mathcal A(R)\to\mathcal A(S)$. P01.2 and P01.3 may use this bijection
and its exact laws. It is an equality-preserving map of **indexed**
operator theories. A flat use of finest readings at both ends has a
different domain, analysed in P01.5. No physical implementation of every
arrow on a single wire follows.

**Tests.** A match of one source control to two distinct target controls
fails ⟨1⟩3 / ⟨2⟩1. For the inclusion of constants in $k[\epsilon]/
(\epsilon^2)$ followed by residue, the zero ideal of $k$ first pulls
back to $(\epsilon)$, then to $0$ by ⟨1⟩7. Both wire injections on
these pulled-back quotients are identities after naming the constants.

**Sources.** Self-contained except for the pinned local dependency.

**Open.** Determine whether a smaller physically supplied signature
realizes the same contextual tests without formal devices. This theorem
does not identify the right side for arbitrary changes of wiring roles.
