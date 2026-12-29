# Can anonymous finite-range measurements recover a network of maps?

## P04.5 · Additive arrows from local comparison data · v1

**Proposed** · GPT-6.3 Astra · 2026-12-29 · `P04.physics@1`, a local D.Law and D.View with its own image test.

**Inputs.** (Ports) A finite directed multigraph with a complex register $H_v$ of known dimension $q_v\ge1$ at each vertex. The tensor factors and their incidence, including order, are physical data. At a vertex there are two marked anonymous maximal settings $P,F$. Each edge $e:u\to v$ supplies an anonymous maximal setting on $H_u\otimes H_v$. A loop uses two copies of the vertex port. Vertices can supply their settings independently in parallel. There is no shared alphabet, origin, ray phase, group or edge map. A setting has persistent, locally reusable outcome tokens without a cross-setting dictionary. Selectors return independent copies. (Cycles) Pair overlaps and oriented four-projector products on a vertex or one edge, including products of vertex rays on that edge. The direct image test assumes ordinary complex rank-one settings with the specified tensor factors. For raw tables without that promise, accept only by regenerating every supplied reading from the reconstructed model, including normalizations.

**Target family.** Let $A_v$ be a finite abelian group of order $q_v$. In $\ell^2(A_v)$ the two marked settings are the coordinate and character bases. An edge $T:A\to B$ is an additive map. Its basis consists of the rays of
\[
 |T;b,\chi\rangle=|A|^{-1/2}\sum_{x\in A}\chi(x)|x,Tx+b\rangle,
 \qquad b\in B,\quad\chi\in\widehat A.
\]
Only these local generators, copying, product, exchanges, quadratures and discarding enter recognition. An edge setting is a state source, with no free coherent oracle for $T$.

**Output.** The exact image is decidable given exact equality of the finitely many tested scalars. Recover the entire additive diagram and exactly the following matching groupoid. Its effective maps are vertex isomorphisms $g_v:A_v\to A'_v$ satisfying $T'_eg_u=g_vT_e$. Its lifts are arbitrary affine translations $d_v$, characters $\lambda_v$ and phases $c_v$ at the vertices, acting by
$|x\rangle\mapsto c_v\lambda_v(x)|g_v x+d_v\rangle$.
All induced permutations of outcome tokens are understood. An allowed graph bijection is tried first. A global conjugate-linear option conjugates the characters, leaving the effective classification unchanged.

**Arrows and laws.** Composition along oriented edges is composition of additive maps. A sum of parallel additive maps is a formal recovered operation. A reversal denotes the inverse only for isomorphisms. Character pullback goes in the opposite direction. Restriction retains all vertex controls on the chosen subgraph and forgets the other generators, keeping the same frame on shared ports. Tensoring disjoint experiments and composing controls are physical operations. Inference of a composite alone does not implement its channel.

**Uniformity.** When every $q_v\le M$, there is an explicit separation $g_M>0$ in the finite scalar alphabet, independent of graph size. A locally rounded table recovers the ideal diagram under a strict per-entry tolerance $g_M/2$ and the promise of such an ideal input. For $K=O((|V|+|E|)M^6)$ complex entries, conditional systematic bias at most $g_M/8$ in each quadrature and independent or conditionally mean-bounded sign readings, $O(Kg_M^{-2}\log(4K/\delta))$ shots suffice for probability at least $1-\delta$, at most four two-site preparations per shot. Constants in these bounds do not depend on the unknown maps.

**Depends.** Local proofs P04.1 [⟨1⟩1 and 5](cycles.md#proof) at `a586a5f` for exchange measurements, applied on a port or on the product of two ports. P04.3 [⟨1⟩6](shots.md#proof) at `da86c98` for concentration only. No RingModel, Geometry or absolute-apparatus theorem is used. D.Law fixes the controls as hypotheses.

### Proof

**⟨1⟩1.** The proposed settings are maximal orthonormal bases for all such maps, including maps with kernels.

**Proof.** Translations on $\ell^2(A)$ commute and are unitary. Diagonalize one, then restrict each of the others to its invariant eigenspaces and continue, obtaining a common orthonormal eigenbasis. The eigenvalues of each common vector multiply under addition. Its entries are determined by its entry at zero and the translation eigenvalues, hence each eigenline is a character line. Distinct characters are orthogonal because translating a sum of their ratio by an element with nontrivial ratio multiplies the sum by a scalar other than one. This gives $|A|$ characters, separating points since the character matrix is invertible. Distinct $b$ give disjoint graphs, and on each graph the character vectors form a basis, proving the edge claim.

**⟨1⟩2.** An intrinsic vertex test recovers $A$ up to a change of origin and additive isomorphism.

**Proof.** Write $q$ for its dimension. Check every $P,F$ pair has squared overlap $1/q$. Choose a coordinate token $o$ and an $F$ token $F_*$ and read
\[
 h_G(x)=q^2\operatorname{Tr}(P_x G P_o F_*),\qquad G\in F .
\]

> **⟨2⟩1.** The values are the entries of the dephased character candidate matrix, of modulus one, with row $o$ and column $F_*$ equal to one.
>
> **Proof.** Set the arbitrary coordinate ket phases so $F_*$ has constant positive entries. For each $G$ set its value at $o$ positive. Multiplying the four overlaps gives $h_G(x)=\sqrt q\,\langle x|G\rangle$. Distinct rows are orthogonal by unitarity.
>
> **⟨2⟩2.** Check closure of the rows under pointwise multiplication. If it holds, the distinct rows form a finite abelian group with identity $o$ and the columns exhaust its characters.
>
> **Proof.** A finite multiplicatively closed set of invertible elements with identity contains all inverses by positive powers. Each column is multiplicative by construction, and the columns are distinct by orthogonality. Apply ⟨1⟩1.
>
> **⟨2⟩3.** In an actual group basis the test always passes.
>
> **Proof.** For original characters $\chi,\chi_*$ the entry is $(\chi/\chi_*)(x-o)$. Translation and the change of reference column therefore give the same additive structure in displacement coordinates.
>
> **⟨2⟩QED.** The test is necessary and sufficient by ⟨2⟩1–3. It reconstructs the group without an external multiplication table.

**⟨1⟩3.** The edge image can be checked in the vertex coordinates of ⟨1⟩2.

**Proof.** Use the product coordinate setting and the product reference $F_{*,u}\otimes F_{*,v}$. These are independently preparable rays on the edge.

> **⟨2⟩1.** Require that every edge ray $Q$ have squared coordinate weights $1/|A|$ on a graph $y=y_Q(x)$ defined for all $x$, zero elsewhere. Require $y_Q(x)-y_Q(0)$ to be a single additive function $T(x)$ independent of $Q$.
>
> **Proof.** These are two-copy tests followed by finite comparisons of the recovered addition laws. A change of vertex origins only changes the intercept on an affine additive graph. Every target ray passes.
>
> **⟨2⟩2.** For $s=(x,y_Q(x))$, $s_0=(0,y_Q(0))$ recover the ratio of the two ket entries by multiplying
> $\operatorname{Tr}(P_s Q P_{s_0}(F_{*,u}\otimes F_{*,v}))$
> by $|A|^2|B|$. Require this ratio as a function of $x$ to be a character. Require the intercept and character pairs exactly once each.
>
> **Proof.** In the dephasing of ⟨1⟩2 the product reference has constant entry $1/\sqrt{|A||B|}$. The indicated trace is the ratio divided by $|A|^2|B|$ using ⟨2⟩1. Changing the reference at a vertex divides by a character. On the graph the output character pulls back along $T$ up to a constant, so the ratio test is necessary. Conversely the intercept, support and ratios determine the whole projector in the product coordinates.
>
> **⟨2⟩QED.** The resulting basis is precisely the target edge basis. Apply this to all edges with the *same* vertex choices. Conversely, constructing the diagram from these checks gives all the prescribed generators. For tables without a physical promise substitute these generators in every supplied open or closed test before accepting.

**⟨1⟩4.** The full matching groupoid is as stated.

**Proof.** Consider any allowed family of implementing vertex unitaries.

> **⟨2⟩1.** Preserving the coordinate and character settings forces the displayed affine character form.
>
> **Proof.** Preserving coordinate rays gives $|x\rangle\mapsto d(x)|\pi x\rangle$ with $|d(x)|=1$. Divide the image amplitudes of each character by those of the constant character. Every character composed with $\pi^{-1}$ is then a character times a constant. Removing the value at zero and using separation of points from ⟨1⟩1 makes $\pi^{-1}(y)-\pi^{-1}(0)$ additive. Thus $\pi x=g x+d_v$. The image of the constant character forces $d(x)$ to be a character times an overall phase. Every such map preserves both settings.
>
> **⟨2⟩2.** Matching one edge imposes exactly $T'_e g_u=g_vT_e$.
>
> **Proof.** Transport its graphs by ⟨2⟩1. Their common slope becomes $g_vT_e g_u^{-1}$ and their intercepts become $g_v b+d_v-T'_e d_u$. Equality of graph families forces equality of slopes by subtracting the zero input. The variable phases on each transported graph range through all characters again since $\chi$ varies and the extra factors are characters times constants. Thus there are no additional constraints.
>
> **⟨2⟩QED.** The vertex choices apply simultaneously to all incident edges. Conversely all these choices lift. Complex conjugation preserves the graph and permutes the characters, giving the optional orientation rule.

**⟨1⟩5.** The reconstruction and orbit description have the declared composition laws.

**Proof.** For composable $T,S$, the matched product is $(g_wSg_v^{-1})(g_vTg_u^{-1})=g_wSTg_u^{-1}$ and $g_u1g_u^{-1}=1$. Addition is preserved by additivity of the vertex maps. A character $\eta$ pulls back as $\eta\circ S\circ T$. Two lifted vertex changes $(g,d,\lambda,c)$ followed by $(h,e,\mu,a)$ have product
$(hg,hd+e,\lambda(\mu\circ g),ac\,\mu(d))$
by their ket formulas. This includes the scalar required on a controlled wire if lifts are supplied. Without lifts only their projective action is measured. Restriction forgets some of these same data, hence commutes with composition and successive restriction. Disjoint products and open contractions respect the frame by P04.1 ⟨1⟩5.

**⟨1⟩6.** Under the ideal-diagram promise the scalar rounding tolerance and cost hold.

**Proof.** Use the raw traces before rescaling. For $1\le a,b\le M$ all needed ideal values lie in the finite set
\[
 \mathcal S_M=\{0,1\}\cup
 \left\{a^{-1},\ a^{-2}\zeta,\ (a^2 b)^{-1}\zeta:
                   \zeta^a=1\right\}_{a,b}.
\]
Indeed each relevant character is evaluated in a group of order $a$, so its values are $a$th roots of unity by the coset decomposition of a finite cyclic subgroup. In a raw off-support graph test the value is zero. Let $g_M$ be the least distance of distinct values. Nearest-value rounding is unambiguous in open radius $g_M/2$. Per edge of dimension at most $M^2$, even testing every ray and every pair of coordinates costs at most $M^6$ four-cycle entries plus $M^4$ overlaps. At a vertex one needs at most a constant times $M^2$ entries. Apply P04.3 ⟨1⟩6 for each quadrature with statistical deviation $g_M/8$ around the ideal mean enlarged by the bias allowance. The complex error is at most $\sqrt2\,g_M/4<g_M/2$ except with probability at most $4K\exp(-Ng_M^2/128)$ for $N$ readings per quadrature. Rounding then recovers exactly the table used in ⟨1⟩2–3.

**⟨1⟩QED.** Steps ⟨1⟩1–4 give the image, inverse and full fibre. Step ⟨1⟩5 verifies the operations and ⟨1⟩6 gives the uniform local precision.

### Boundary and tests

- **Failure test.** On $A=B=\mathbb F_2^2$, multiplying the first ket factor by $(-1)^{x_1x_2}$ leaves every support and pair weight unchanged and violates ⟨1⟩3 / ⟨2⟩2. The ratio is negative on $(1,1)$ and positive on both generators.
- **Composition test.** Two successive quotient and inclusion maps of additive groups obey ⟨1⟩5 in their stated order. A section followed by its quotient gives the identity, the reverse is a projection. Physical costs of replacing one by the other have yet to be specified.
- **Open.** Unknown tensor factorization, noisy testing outside the ideal promise, making control from bare comparisons and coherent implementation of reconstructions are separate issues. The measurement of a graph may consume two copies of a site at a loop. The per-site dimension of a fixed number of such registers remains bounded when $M$ does.
