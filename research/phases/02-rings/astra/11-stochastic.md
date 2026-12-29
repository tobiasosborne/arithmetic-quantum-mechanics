# What changes if the doubled relation carries probabilities?

**Proposed · P02.rings@1 · v1.** The same set of allowed pairs can be
used with complex weights, positive transition probabilities, or only
a classical relation. There is also a different classical experiment
which transports the two ordinary record values. These conventions
cannot be identified by postselection.

## Results and proofs

### P02.18 · Stochastic support, completion, sharp scalar and composition

**Inputs.** In synchronized partial Fourier frames of P02.10 put
$V_R=R\oplus\widehat R$. A candidate finite nonnegative matrix is
indexed by target rows $V_S$ and source columns $V_R$. Test for the
support $L_f$ of (12) without a supplied $f$ by the explicit test
below. Write $K_f=1_{L_f}$. A substochastic matrix has each column sum
at most one. A missing mass is a recorded failure. A stochastic lift
with full support on $L_f$ is required to have positive entries on
every allowed pair and no entries elsewhere.

**Output.** The support test recovers exactly the ring-map relations.
All weights are arbitrary nonnegative numbers on the indicated fibres
with the column constraint and the stated positivity if full support is
required. Stochastic lifts exist exactly for injective $f$. A deterministic
function with **equal** support exists exactly for isomorphisms. A
selector with support **contained** in the relation exists for every
injection. All extension-uniform substochastic implementations with a
common nonzero edge weight are $a K_f$ with
$0<a\le1/l_f$, where $l_f=[(S,+):\operatorname{im} f]$.
For their largest choices $B_f=K_f/l_f$,
\[
                     B_g B_f=d(g,f)^{-1}B_{gf},                  \tag{21}
\]
with $d$ from (13). On injections this gives a strict stochastic functor.
On all maps the relation composes exactly with unique witnesses and
specified edge weights multiply along them. The canonical stochastic
family has no natural deterministic selector on all injections.
Dephasing a maximal coherent doubled branch in these same coordinates
gives probabilities $K_f/(k_f l_f)$, in general strictly smaller
than the largest stochastic weights. No such restriction applies to
classical transport of the ordinary $R^2$ records of P02.12.

**Depends.** Local P02.10 and P02.11 at
0cfa29ae2bc6b47b0d5292ef0cb8222f98599954 for the synchronized
relation, normalization and composition. Local P02.2 at
158b5199d13f2b9d76ef59a0fb526a656c99122b for characters of the
additive groups. Local P02.12 at 9229e753ffa6f74fa66706ad3f69a43635a75f10
for the distinct ordinary-record contract. This input is a classical
conditional table, not a phase-complete interface.

**⟨1⟩1.** The following finite test recovers exactly the possible
supports in specified frames.

**Proof.** Project the support to $(x,\eta)\in R\times\widehat S$,
where $x$ is the source ordinary label and $\eta$ the target
character. Require bijectivity of this projection, a target ordinary
value $y$ independent of $\eta$, and a source character $\lambda$
independent of $x$. This gives functions $h(x)=y$ and $l(\eta)=\lambda$.
Require $h$ additive and unital and $\eta(h(x))=l(\eta)(x)$ for all
pairs. Require that every operator $L_a$ on the source ordinary labels
has a target $L_b$ with $h L_a=L_b h$. Evaluating at one forces
$b=h(a)$ and then the test is precisely multiplicativity. Thus
$l=h^*$ and the support is (12). Conversely (12) passes every test.
In unmarked operation one may test all frame choices, reporting all
witnesses. If only a classical table in a single fixed measurement is
given, a change to an incompatible basis is not a relabelling of that
table. To change it requires additional readings or a physical
process such as P02.7. For a supplied coherent lift P02.9 identifies
the intrinsic graph.

**⟨1⟩2.** The column and selector claims hold.

**Proof.** A column $(x,\lambda)$ has any output exactly when
$\lambda$ annihilates $\ker f$ by P02.2 ⟨1⟩4, and then has exactly
$l_f$ outputs, all extensions of a single character on the image.
All columns are nonempty exactly for an injection by separation.
A stochastic column is any probability vector on this fibre, with
strict positivity if required. Deterministic equality of supports
also requires fibre size one, giving surjectivity. Choosing an extension
in each nonempty fibre gives the selector in the injective case.
For a common weight the upper bound is the reciprocal of the largest
column size and is attained.

**⟨1⟩3.** Formula (21) holds and completion by failures is compatible
with composition.

**Proof.** P02.10 ⟨1⟩2 gives one intermediate witness for every allowed
pair of the composite. Thus arbitrary positive weights multiply at this
witness. For the common weights the relative factor is
$l_{gf}/(l_g l_f)$. Since $l_f=(s/r) k_f$, the sizes telescope and
this equals $k_{gf}/(k_gk_f)=d(g,f)^{-1}$. Failure absorbs missing
mass. On a column with first success probabilities $p_z$ and second
success sums $q_z$, total failure is
$(1-\sum_z p_z)+\sum_z p_z(1-q_z)=1-\sum_zp_zq_z$.
This also gives associativity, identity and the product rule with
independent flags. A transposed matrix is the reversed weighted
relation and is stochastic only if its new column sums are one.

**⟨1⟩4.** A deterministic selector natural on all injections is
impossible.

**Proof.** Let $i:\mathbb F_2\to S=\mathbb F_2[t]/(t^2+t+1)$.
The substitution $t\mapsto t+1$ is an automorphism over $\mathbb F_2$,
since the polynomial is unchanged and the substitution squares to
the identity. A selected extension of the nontrivial source character
would have to be fixed by its pullback by naturality with respect
to this automorphism, whose relation is already a bijection.
But invariance gives $\eta(t+1)=\eta(t)$, hence $\eta(1)=1$.
This contradicts extension. The obstruction uses just the arrow
and its automorphism over the source, not a choice of field orientation.

**⟨1⟩5.** The coherent dephasing claim holds.

**Proof.** The optimal coherent branch is $K_f/\sqrt{k_f l_f}$ by
P02.10. On input and output basis states the probabilities are its
entrywise squared moduli, giving the asserted weights. Conversely
a substochastic matrix is implemented classically by measuring that
basis, sampling a target or failure, then preparing the indicated
state. Such a process on a coherent input discards its off-diagonal
entries. The ordinary record pushforward acts on a different pair of
bases and is covered by P02.12 ⟨1⟩5.

**⟨1⟩QED.** The support and weights follow from ⟨1⟩1–2. Step ⟨1⟩3
establishes the exact defect and failure law. Steps ⟨1⟩4–5 distinguish
the deterministic, stochastic and coherent readings.

### P02.19 · The prescribed split test, including failure

**Inputs.** A unital section $i:R\to S$ and retraction $p:S\to R$,
$p i=1$. Put $k=|\ker p|$. Implement the successive maps with their
individually largest common scalings on the full wires. Include the
specific case $R=\mathbb F_2$, $S=\mathbb F_2[\epsilon]/(\epsilon^2)$
with constants and residue.

**Output.** The following are the exact success probabilities for
the composite identity on an arbitrary input of the respective type.

| Realization | Probability | Resource |
| --- | ---: | --- |
| Coherent single-Kraus branches, or their dephased basis trials | $1/k^2$ | Two independently normalized steps |
| Uniform substochastic doubled transitions | $1/k$ | Recorded missing mass |
| Ordinary records | $1$ | Classical pushforward |
| A recovery adapted to this particular section | $1$ | Requirement only on its code |

At $k=2$ these are $1/4,1/2,1,1$. There is no contradiction because the
last operation is unconstrained on off-code coherences.

**Depends.** P02.18 above, P02.10 at its pin, and P02.14 at
1a894b0d880e1c539296e1537fc57b1e122f54f7 for the code-only contract.

**⟨1⟩1.** The index in (13) is $k$.

**Proof.** The intersection of $\operatorname{im}i$ with $\ker p$
is zero by $pi=1$. The kernel size for the residue map in the example
is two by the two possible coefficients of $\epsilon$.

**⟨1⟩2.** The four entries have the asserted values.

**Proof.** P02.10 gives the square of the reciprocal index.
The dephased paths have the same probabilities on basis inputs
by uniqueness of the intermediate (12) witness and the entrywise
squaring in P02.18 ⟨1⟩5. Equation (21) gives the reciprocal index
for uniform probabilities. Ordinary-record pushforward composes
strictly. P02.14 ⟨1⟩3 gives success one for a single prescribed code.

**⟨1⟩QED.** Substitute ⟨1⟩1 into ⟨1⟩2. Each failure probability
is the complement of the indicated value.

## Sources

[Programme p. 18](../../../../proposal/programme/18.tex) at
5af2b6838e3e881f43197efa3c01919f4f002a71 requests the split test.
All calculations are above or in the pinned local studies.

## Open scope

A classical kernel in one measurement does not determine the coherent
instrument outside that basis. P02.7 is the additional test for that
distinction.

## Diagnostics

For an arbitrary quotient the columns with nontrivial restriction to its
kernel have no outputs in (12). Renormalizing just the successful columns
cannot fill these zeros. The split calculation checks the resulting
difference of powers in the measured probabilities.
