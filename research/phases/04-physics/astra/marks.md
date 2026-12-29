# Can every single closed walk agree although no common calibration exists?

## P04.8 · Complete linked tests and their exact worst case · v1

**Proposed** · GPT-6.3 Astra · 2026-12-29 · `P04.physics@1`, arithmetic comparisons on connected graphs.

**Inputs.** (Boolean) The invertible regular-packet case of P04.6, all local rings Boolean of a fixed size $2^r$, $r\ge1$. The physical graph is finite and connected. Let $S$ denote the $r$ primitive nonzero idempotents of the root ring. A based loop $L$ transports them by a permutation $\rho(L)$. Put
\[
 m_\rho(L_1,\ldots,L_j)
 =|\{s\in S:\rho(L_i)s=s\text{ for all }1\le i\le j\}|.
\]
The same $s$ must work in every leg. A record is the integer computed on recovered maps, or the expectation multiplied by $r$ of the uniform primitive-idempotent test. Length and number of legs are charged separately. Closed walks can repeat edges and use inverse transports. No independent re-pairing of loops or root frames is allowed within a record.

**Output.** These records are complete for the effective calibration problem. For $r\ge2$ the largest minimum number of legs needed over all inequivalent pairs and connected graphs is the following finite integer $J(r)$. For a nontrivial finite group $H$ let $d(H)$ be its minimum number of generators. Define integers $\mu(K,H)$ on its subgroups by $\mu(H,H)=1$ and $\sum_{K\le L\le H}\mu(L,H)=0$ for $K<H$. Let $c_H$ be the least positive integer such that
\[
 [N_H(K):K]\ \mid\ c_H\mu(K,H)\qquad(K\le H).
\]
Here $N_H(K)$ is the normalizer of $K$. Write
\[
 N(H)=\tfrac12 c_H\sum_{K\le H}|\mu(K,H)|,\qquad
 J(r)=\max\{d(H):1<|H|\le(r!)^2,\ N(H)\le r\}.
\]
Thus $J$ is effective by finite enumeration. For $r=1$ all such transports agree and we set $J(1)=0$. Necessary bounds for $k=J(r)\ge1$ include
\[
 2^{k-1}\le r,\qquad (k-1)!+1\le 2r .
\]
For every $k\ge1$, $r=\prod_{i=0}^{k-1}(1+2^i)$ suffices for a pair first distinguished at $k$ legs. At $r=6$, for every $n\ge6$ there are degree-four graphs on $n$ edges on which every proper edge subfamily matches and every single walk has identical cycle type, while a two-leg record is $2$ versus $0$. The local dimension is $64$ and fixed as $n$ grows.

**Arrows and laws.** Transport, inversion, root changes and restriction are as in P04.7. Repeating an already imposed leg does not change $m$. Replacing a tuple by any generators of the same subgroup in the common action does not change its fixed set. Disjoint union of permutation fibres adds counts, Cartesian product multiplies counts. This distinction affects the interpretation of independent readouts.

**Depends.** Local proofs P04.6 [⟨1⟩1–4](regular.md#proof) at `ceae3c1` and P04.7 [⟨1⟩3–6](obstruction.md#proof) at `8db8f05` for the model identification and transport. All counting arguments below are internal.

### Proof

**⟨1⟩1.** The effective gauge is exactly the symmetric group on the primitive idempotents, and all its transport diagrams occur.

**Proof.** In a Boolean ring $(x+x)^2=x+x$ implies $2x=0$. Order elements by $a\le b$ if $ab=a$. Any two distinct minimal nonzero elements have product zero, since their product is below both. Every element $b$ equals the sum of the minimal elements below it. Indeed the remainder obtained by subtracting that sum is below $b$ and annihilates each of them. A nonzero remainder would have another minimal element below it by finiteness. The decomposition is unique by multiplication by each minimal element. Thus the ring is a product of copies of $\mathbb F_2$ with these elements as coordinate idempotents. Every permutation acts, and the only unit is one. Apply P04.6 ⟨1⟩1–4. A spanning tree can be given identity slopes and the remaining oriented edges arbitrary permutations. P04.7 ⟨1⟩3 identifies matches with simultaneous conjugacy.

**⟨1⟩2.** All linked tests agree precisely when the two root actions are isomorphic.

**Proof.** Generate $F\le S_r\times S_r$ by the pairs of fundamental-loop permutations of the two systems. Every element is realized by a word of based loops and their inverses by P04.7 ⟨1⟩5. The root sets $X,Y$ become $F$-sets via the projections.

> **⟨2⟩1.** For every subgroup $K\le F$, the difference of the counts fixed by $K$ equals the sum over $L\ge K$ of the differences $n(L)$ in the number of points with stabilizer exactly $L$.
>
> **Proof.** Each point contributes precisely when its stabilizer contains $K$. A finite generating list for $K$ gives this fixed count as a linked test.
>
> **⟨2⟩2.** For a subgroup $K$, the orbit $F/K$ has $[N_F(K):K]$ points with stabilizer exactly $K$. Orbits with stabilizers not conjugate to $K$ have none.
>
> **Proof.** The stabilizer of $hK$ is $hKh^{-1}$ and every transitive orbit is identified with a coset set by sending $hK$ to $h$ times a chosen point of stabilizer $K$.
>
> **⟨2⟩3.** Equal linked tests force identical multiplicities of each orbit isomorphism type.
>
> **Proof.** Descending induction on subgroup order in ⟨2⟩1 makes every $n(L)$ zero. Divide by the nonzero factors of ⟨2⟩2 for a representative in each conjugacy class.
>
> **⟨2⟩QED.** The resulting orbit bijections give an equivariant bijection of $X,Y$, which is precisely the root conjugator of ⟨1⟩1. Conversely such a bijection identifies every fixed set.

**⟨1⟩3.** The group formula gives the exact maximum minimum number of legs.

**Proof.** We first quantify the smallest two equal-size $H$-sets which differ on $H$ and agree on every proper subgroup.

> **⟨2⟩1.** Any such pair needs at least $N(H)$ points on each side.
>
> **Proof.** Write $c$ for its nonzero fixed-point discrepancy on $H$. By ⟨1⟩2 / ⟨2⟩1 and descending induction the exact-stabilizer discrepancies are $n(K)=c\mu(K,H)$. By ⟨1⟩2 / ⟨2⟩2 each is divisible by $[N_H(K):K]$, so $|c|\ge c_H$. Since the sum of the discrepancies is zero, their positive and negative sums have magnitude $\tfrac12|c|\sum_K|\mu(K,H)|$. Each side must supply at least that many points.
>
> **⟨2⟩2.** There is such a pair with exactly $N(H)$ points per side.
>
> **Proof.** For each conjugacy class of $K$ take signed multiplicity $c_H\mu(K,H)/[N_H(K):K]$ of $H/K$, placing the positive terms on $X$ and the negatives with sign reversed on $Y$. The recursion makes $\mu$ conjugation invariant. By ⟨1⟩2 / ⟨2⟩2 the discrepancy for each individual stabilizer $K$ is the required $c_H\mu(K,H)$. Equation ⟨1⟩2 / ⟨2⟩1 now gives zero at every proper subgroup, including the trivial subgroup, since $H$ is nontrivial. Only one side contains points with any given stabilizer, so the counting lower bound is attained.
>
> **⟨2⟩3.** For any inequivalent pair on $r$ points there is a distinguishing list of at most $J(r)$ legs.
>
> **Proof.** In $F$ from ⟨1⟩2 choose a subgroup $H$ minimal by inclusion with unequal fixed counts. It exists by ⟨1⟩2. It is nontrivial since the sizes agree. Restrict both actions to $H$. Step ⟨2⟩1 yields $N(H)\le r$ and $|H|\le(r!)^2$. A minimum generating set of $H$ gives $d(H)$ based words distinguishing the systems.
>
> **⟨2⟩4.** For any group in the maximum, a pair on $r$ points needs at least $d(H)$ legs.
>
> **Proof.** Pad the pair of ⟨2⟩2 with identical fixed points. Use a graph with one independent cycle for each generator, and give these cycles the generator actions of the two $H$-sets. One can connect disjoint triangles by a path of bridges. Every word acts via the same element of $H$ on the two sets. Fewer than $d(H)$ words generate a proper subgroup of $H$ and hence give equal counts. The full generating list distinguishes. This argument does not require either action separately to be faithful.
>
> **⟨2⟩QED.** The maximum is over a finite set of group tables. It contains the two-element group for $r\ge2$ by the construction with a two-point orbit versus two fixed points. Steps ⟨2⟩3–4 give both inequalities.

**⟨1⟩4.** The two necessary numerical bounds hold.

**Proof.** Take a pair as in ⟨1⟩3 / ⟨2⟩4 requiring $k$ legs and a generating list of length $k$.

> **⟨2⟩1.** On each point record the binary pattern of which generators fix it. The two histograms differ by at least one in absolute value on every pattern.
>
> **Proof.** All proper subcollections have identical joint histograms by inclusion and exclusion applied to fixed counts of the smaller subgroups. The difference array therefore sums to zero over each bit. Its all-one entry is nonzero and propagates by sign reversal along each bit. Each side needs at least one point for each of $2^{k-1}$ patterns of the appropriate parity.
>
> **⟨2⟩2.** For a point $x$ put $t_x=1/[H:H_x]$. The two sides have equal sums of $t_x^j$ for $0\le j<k$.
>
> **Proof.** Average the common fixed-point counts of $j$ independent uniform group elements. A point is fixed with probability $(|H_x|/|H|)^j$.
>
> **⟨2⟩3.** The discrepancy on fixed points forces $2r\ge(k-1)!+1$.
>
> **Proof.** Apply ⟨2⟩2 to $p(t)=\prod_{j=2}^k(jt-1)/(j-1)$. This polynomial has value one at $1$, zero at $1/2,\dots,1/k$, and absolute value at most $1/(k-1)!$ at all remaining reciprocal positive integers. A nonzero integer difference at $1$ must therefore be cancelled by at least $(k-1)!$ nonfixed points. The empty product convention covers $k=1$.
>
> **⟨2⟩QED.** The two estimates follow from ⟨2⟩1 and ⟨2⟩3.

**⟨1⟩5.** The stated degrees suffice for all $k$.

**Proof.** Use $H=\mathbb F_2^k$ additively. Subgroups are subspaces and $d(H)=k$.

> **⟨2⟩1.** For $a(j,d)$ the number of dimension-$d$ subspaces in $\mathbb F_2^j$,
> \[
> \sum_{d=0}^j a(j,d)2^{d(d-1)/2}t^d=\prod_{i=0}^{j-1}(1+2^it).
> \]
>
> **Proof.** Fix a hyperplane. Subspaces inside it contribute $a(j-1,d)$. Each remaining one meets it in dimension $d-1$. Given this intersection there are $2^{j-d}$ choices for the coset of an outside vector modulo the intersection. This gives the recurrence $a(j,d)=a(j-1,d)+2^{j-d}a(j-1,d-1)$ with invalid terms zero. Multiplying by the displayed weights yields the product inductively from $j=0$.
>
> **⟨2⟩2.** At codimension $d$ one has $\mu(K,H)=(-1)^d2^{d(d-1)/2}$ and $c_H=2$.
>
> **Proof.** The interval above $K$ is the subspace lattice of $H/K$. Subspaces of given codimension and dimension have equal counts when these two are interchanged, by orthogonal complement for the standard nonsingular dot product. Thus ⟨2⟩1 evaluated at $-1$ gives the defining recursion. The index in the divisibility test is $2^d$ since $H$ is abelian. The maximum deficit $d-d(d-1)/2$ is one for $d\ge1$.
>
> **⟨2⟩QED.** Evaluating ⟨2⟩1 at $1$ gives $N(H)=\prod_{i=0}^{k-1}(1+2^i)$. Apply the construction in ⟨1⟩3 / ⟨2⟩2,4. The construction itself does not require the order cutoff used for the finite search.

**⟨1⟩6.** The two-leg obstruction at $r=6$ persists for all $n\ge6$ and passes every one-walk cycle-type test.

**Proof.** For $H=\mathbb F_2^2$ take the regular four-point action and two fixed points versus the three two-point quotient actions by the three order-two subgroups. Each nonidentity element acts on either side by two transpositions and two fixed points. The common fixed counts for two generators are two versus zero. Give two cycles of lengths $3$ and $n-3$ sharing just their root these two generator gains, with identities off one edge of each cycle. Every walk gives an element of $H$. Deleting an edge leaves at most one independent cycle, whose actions are conjugate by the cycle types. P04.7 ⟨1⟩3 therefore gives one match on every proper edge subfamily. The full diagram fails by the two-leg discrepancy, even if an isomorphism of the underlying graph reorders the generators, because the fixed set of the entire image is unchanged.

**⟨1⟩7.** The tests respect the stated changes of comparisons.

**Proof.** P04.7 ⟨1⟩5 transports the entire fixed set by the same root conjugator. Inverses and words in generators fix every common fixed point, proving invariance under replacement by another generating set. A disjoint union has fixed set the disjoint union of fixed sets. A Cartesian product has fixed set their product. Restricting to a connected subgraph tests the subgroup represented by its loops, conjugated along any connecting path.

**⟨1⟩QED.** Steps ⟨1⟩1–3 classify the comparison and give the exact extremum. Steps ⟨1⟩4–6 bound it and supply connected sharp-order witnesses. Step ⟨1⟩7 verifies how linked readings compose.

### Boundary and tests

- **Failure test.** Multiplying the *separate* fixed probabilities of two generators in ⟨1⟩6 gives $1/9$ in both worlds. Using a common primitive idempotent gives $1/3$ versus zero.
- **Composition test.** Two occurrences of the same nontrivial involution as a single concatenated walk give fixed count six. Two separate legs imposing it twice give fixed count two.
- **Open.** $J(r)$ concerns the number of linked constraints in this restricted menu. It is not a bound for unrestricted coherent discrimination. The formula is a finite classification, without a polynomial-time claim or an asymptotically simplified evaluation of the maximum.
