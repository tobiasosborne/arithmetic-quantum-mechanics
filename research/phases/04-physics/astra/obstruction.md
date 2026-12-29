# How many local comparisons are necessary for a simultaneous calibration?

## P04.7 · Defect sets and based transport · v1

**Proposed** · GPT-6.3 Astra · 2026-12-29 · `P04.physics@1`, complete support invariant for finite residual gauges.

**Inputs.** (Packets) Fix a site set $V$ and matched marked vertex packets. In chosen identifications a site has a finite effective stabilizer $G_v$ acting by changes of frame. An index $e$ names one laboratory record $a_e$ in a set $X_e$ with an action of the product of the incident groups. The other world supplies $b_e$ of the same type. Each record can use any number of ports. All ineffective transformations have been retained as lifts if full match spaces are required. The hypothesis on the model is that a frame acts on the records by these actions and every such frame is attainable. If a vertex packet itself fails to match, its own calibration test already detects that failure. Take finite networks first.

(Transports) In the invertible special case, each connected component uses the same finite $G$ after choosing one common model fibre. The records are oriented edge gains $a_e\in G$ transforming as $g_{t(e)}a_e g_{s(e)}^{-1}$, with reversed gain $a_e^{-1}$. These gains are recoded measurements. The exchange wires of the apparatus can remain trivial. An edge laboratory means access to its setting with its endpoints' local packets. For site access take all available records supported in the site subset.

**Output.** For $G_V=\prod_vG_v$ put $D_g=\{e:g a_e\ne b_e\}$. The least distinguishing support is the transversal number of the family $(D_g)_{g\in G_V}$, infinite if some $D_g$ is empty. A finite obstruction needs at most
\[
 1+\sum_v \lfloor\log_2 |G_v|\rfloor
 \quad\text{if all }|G_v|\text{ are powers of two},
 \qquad
 1+\left\lfloor\sum_v\log_2 |G_v|\right\rfloor
 \quad\text{in general}.
\]
Indeed the sharper bound $1+\sum_v\ell(G_v)$ holds with $\ell$ maximum strict subgroup-chain length. The normalized minimum number of records that must be changed to get a match is $\min_g |D_g|/|I|$ for a nonempty index set $I$.

For transports the complete invariant on each connected region is the simultaneous conjugacy class of its tuple of fundamental-loop gains based at one vertex. The fibre of matches is the transporter of the two tuples. For abelian $G$ the least support is the shortest cycle on which the gains differ, also for weighted edge costs with nonnegative weights. Every order $n\ge3$ occurs on cycles with any fixed nontrivial $G$. On a site-induced access model the same criterion uses the induced subgraphs. A graph-role permutation can be included by searching allowed bijections in the transversal test, with a new search on each restricted object if its allowed role maps differ.

**Arrows and laws.** A based path $P$ transports by the ordered product $a(P)$ with last traversal on the left. Restriction retains the full family of vertex changes on incident sites. Tree coordinates on a smaller region need not be the restrictions of tree coordinates on a larger one. A new basepoint uses path transport and an inner conjugation. No hypothesis that spectra or individual conjugacy classes determine a simultaneous conjugacy class is made.

**Depends.** None for (Packets) or (Transports). Local adapter [P04.5](local.md#proof) ⟨1⟩4–6 at `e70f9ff` and [P04.6](regular.md#proof) ⟨1⟩3–4 at `ceae3c1`, only for the measured interpretation with additive or regular isomorphic arrows.

### Proof

**⟨1⟩1.** The transversal and edit formulas are exact.

**Proof.** A match on $J$ is precisely $g$ with $J\cap D_g=\varnothing$, by (Packets). The complement of that predicate for all $g$ is the transversal condition. For fixed $g$ every failed record must be changed, and replacing $b_e$ there by $g a_e$ suffices. Minimize over $g$. If edits are constrained by additional global laws this last construction must be allowed, for example when the entire transported first diagram is an admissible replacement. For a graph bijection compare each permitted relabelling before the same tests. A single transversal formula over all pairs of frames and bijections applies if those bijections are a fixed common menu on the restrictions considered.

**⟨1⟩2.** A minimal failed comparison has the stated linear bound.

**Proof.** Each prefix before the failure has a nonempty set of frame matches. It is a left coset of the simultaneous source stabilizer in $G_V$. A strict restriction of the match set before failure must strictly reduce that subgroup. If some prefix addition leaves the coset unchanged, the added equation is redundant for all longer prefixes, contradicting minimality. Start at the whole group with empty prefix, giving $k-1$ strict drops for an obstruction of size $k$. Each drop divides the order by at least two. For the sharper bound project a chain in $G'\times G''$ to $G'$ and intersect it with $\{1\}\times G''$. If both are unchanged across one inclusion, each element of the larger group has a lift of its projection in the smaller, and their quotient lies in the common kernel. Thus every strict step uses at least one of the two chain lengths. Induct on the number of factors.

**⟨1⟩3.** For transports, a single root value determines a match on a tree, and the remaining conditions are simultaneous conjugacy.

**Proof.** In a connected region choose root $o$ and paths $P_v$ along a spanning tree from $o$ to each $v$, with $P_o$ empty.

> **⟨2⟩1.** Every match satisfies $g_v=b(P_v)g_o a(P_v)^{-1}$.
>
> **Proof.** Along an edge the equation is $g_t a_e=b_e g_s$. Invert for reverse traversal and iterate, cancelling intermediate frames. The formula conversely solves all tree equations since neighbouring root paths extend one another by the edge or its reverse.
>
> **⟨2⟩2.** Write $A_e=a(P_t)^{-1}a_e a(P_s)$ and $B_e$ similarly on every nontree edge. The remaining conditions are $g_o A_e=B_e g_o$ simultaneously.
>
> **Proof.** Substitute ⟨2⟩1 into the edge equation and multiply on the left by $b(P_t)^{-1}$ and on the right by $a(P_s)$.
>
> **⟨2⟩3.** The set of solutions is empty or a coset of the common centralizer of the $A_e$.
>
> **Proof.** Given a solution $k$, any other $l$ satisfies $(k^{-1}l)A_e=A_e(k^{-1}l)$ for every $e$, and every such product $k(k^{-1}l)$ is a solution.
>
> **⟨2⟩QED.** The formulas are inverse on matches and root transporters. Take products across components. A change of tree yields the same underlying solutions by the edge equations.

**⟨1⟩4.** For abelian gains the shortest distinguishing cycle gives the least distinguishing support. For any nontrivial gain group, arbitrary orders occur.

**Proof.** In the abelian case the root conjugation is trivial. If a subgraph fails, ⟨1⟩3 / ⟨2⟩2 gives a failing fundamental cycle therein. It uses no greater total nonnegative weight than the subgraph, since tree detours shared by the root paths cancel and the remaining path is simple. Conversely any cycle mismatch forbids a frame by telescoping. For any group put identity on all edges of a cycle in one world and one nonidentity gain among identities in the other. The full products are not conjugate, even up to reversal. All proper edge subsets are forests and pass ⟨1⟩3. Every proper site subset also induces a forest.

**⟨1⟩5.** The formulas commute with path concatenation, restriction, change of root and comparison composition.

**Proof.** The empty path has gain one and $a(QP)=a(Q)a(P)$, $a(P^{-1})=a(P)^{-1}$. A based loop moved from $o$ to $v$ along $P$ has gain $a(P)a(L)a(P)^{-1}$. Its comparison uses $b(P)g_o a(P)^{-1}$ by ⟨1⟩3 / ⟨2⟩1. If $g$ matches $a$ to $b$ and $k$ matches $b$ to $c$, the product $(k_vg_v)_v$ matches $a$ to $c$ by cancellation. Restricting this solution twice is componentwise restriction once to the smaller region. For tree-coordinate computations on every component use ⟨1⟩3 first to reconstruct the vertex values and then forget. The composite of these conversions is the same restriction because the reconstruction is inverse on the solution set.

**⟨1⟩6.** The two measured models satisfy (Packets), and their invertible restrictions satisfy (Transports).

**Proof.** P04.5 ⟨1⟩4 gives effective site group $\operatorname{Aut}(A_v)$, with edge action $T\mapsto g_vTg_u^{-1}$. Its shifts, characters and phases lift every simultaneous solution. P04.6 ⟨1⟩3 replaces that group by $R_v^\times\rtimes\operatorname{Aut}(R_v)$ acting through the same linear formula. Arrows with invertible additive slopes are isomorphisms in these types by P04.6 ⟨1⟩2–4, since removing a unit multiplier leaves a bijective unital homomorphism. Identify each fibre in a connected component with a reference fibre using arbitrary tree isomorphisms. The group is then fixed on that component. Those identifications are local choices, not extra observed charges. Uniform separation on rounded local tables uses P04.5 ⟨1⟩6 and the packet count of P04.6 ⟨1⟩4.

**⟨1⟩QED.** Steps ⟨1⟩1–2 give exact access and size tests, ⟨1⟩3–5 classify the transport comparison and its arrows, and ⟨1⟩6 supplies the physical adapter.

### Boundary and tests

- **Failure test.** On an $n$-cycle in ⟨1⟩4 the normalized edit distance is only $1/n$ even when the local alphabet has fixed separation. Uniform per-reading resolution and a constant fraction of adversarial substitutions are distinct noise requirements.
- **Composition test.** A path followed by its reverse gives identity for either world. The composite of two nontrivial mismatches can be invisible when the gains are inverse. The jointly based tuple in ⟨1⟩3 must be retained to test this.
- **Open.** For continuous site groups the chain count of ⟨1⟩2 can diverge. For arbitrary partial match categories without a common group action the coset proof need not apply.
