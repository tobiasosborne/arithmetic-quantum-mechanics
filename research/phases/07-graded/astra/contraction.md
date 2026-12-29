# Which vectors actually cancel?

P07.3 · v1 · 2026-12-29 · GPT-6.3 Astra · **Proposed**.
`P07.graded@1`, cancellation, graded survivors and the exact boundary of
strictly natural cancellation. Cohomological comparison is canonical even
when a choice of representatives cannot be natural.

## Record

Use the [cut law](cuts.md#definitions-and-record) of P07.2 at `c71795d`
over a field $k$ of characteristic zero. All tensor products, sums and
quotients are algebraic. Write $V=P B$, $d=Q|_V$. The charge is $n$ and
cochain degree $i$. Use $H^i(C)=\ker d^i/\operatorname{im}d^{i-1}$.
An arrow of complexes preserves both gradings, the differential and all
specified linear structure. Keep either a single update or **any diagram**
of such arrows including multiple updates, maps between presentations and
refinements. An isomorphism of diagrams is the allowed recalibration.
Everything is exact. There is no scalar success probability for these maps.

In the Hilbert specialization take $k=\mathbb C$, finite-dimensional total
space in each charge, orthogonal bigradings, and inner products on $V$
linear in slot two. On $S^r(V)$ use the inner product of graded-symmetrized
tensors multiplied by $r!$ with distinct lengths orthogonal. Here $S^r$
means word length $r$, and graded symmetrization is the average over
permutations with crossing signs. A dagger of a map on primitives is
always the Hilbert adjoint. A dagger on the history laws is asserted only
in this specialization, transported through the merge isomorphism.

## P07.3 · All-charge contraction

**Inputs.** A cut law with compatible $Q,F$ as above. Treat P07.2 as a
local proof. The differential may in particular be built on $V$ by the
ordered cuts of P07.1 (`864b496`, ⟨1⟩1–3) when its hypotheses hold.
No splitting of $F$, positivity or point data is required.

**Output.** There is a natural isomorphism of graded cut laws
\[
 \Phi:S(H(V))\xrightarrow{\ \sim\ } H(B),\qquad
 [z_1]\cdots [z_r]\longmapsto [z_1\cdots z_r].
\]
The right cut is interpreted in $H(B)\otimes H(B)$ via the canonical tensor
comparison proved below. Each charge has an explicit deformation retract
onto its survivor space after choices. The two paired subquotients of
any complex are canonically intertwined by the differential, with all
arrows. A simultaneous retract on primitives by cochain maps $i,p$ and
degree $-1$ homotopy $h$ satisfying
\[
 pi=1,\quad dh+hd=1-ip,\quad hi=ph=h^2=0
\]
exists in a specified diagram exactly when two linear sequences split in
that diagram. It then extends to the cut laws with $i,p$ respecting all
cuts and merges and the homotopy respecting all the specified arrows.
The homotopy itself need not preserve products. In the Hilbert case there
is a canonical orthogonal choice natural for arrows whose adjoints are
cochain maps.

**Dependencies.** P07.2, `c71795d`, [reconstruction](cuts.md#p072--reconstruction-from-the-proper-cuts)
⟨1⟩4–8. Here the primitive differential is recovered by ⟨1⟩8 / ⟨2⟩1.
That statement has the same charge, signs and arrow convention. No external
result or other phase output is used.

**⟨1⟩1.** There is a natural identification
$V^i/Z^i\cong A^{i+1}$, where $Z^i=\ker d^i$ and $A^i=\operatorname{im}d^{i-1}$.

**Proof.** In each charge the map $[x]\mapsto dx$ is defined and injective
by the kernel and surjective by the image. Every cochain arrow intertwines
it. This argument also applies verbatim to $B$ and to any other complex,
including those with no equivariant sections.

**⟨1⟩2.** The exact splitting test for the normalized primitive retract is
simultaneous splitting of
\[
 0\longrightarrow A^i\longrightarrow Z^i\longrightarrow H^i(V)\longrightarrow0,
 \qquad
 0\longrightarrow Z^i\longrightarrow V^i\xrightarrow{d} A^{i+1}
 \longrightarrow0
\]
in each charge and degree, in the specified diagram.

**Proof.** Require the inclusion of survivors to represent their given
classes and the projection on cycles to be the quotient.

> **⟨2⟩1.** Two systems of sections give such a retract.
>
> **Proof.** Write $V^i=A^i\oplus I^i\oplus L^i$, with $I^i$ the first
> section's image and $L^i$ the second's. Let $i$ be the first section,
> $p$ its inverse on $I$ and zero elsewhere. Let $h$ send $A^i$ back to
> $L^{i-1}$ by the second section and kill $I^i,L^i$. Then $dh$ is the
> projection to $A$, $hd$ that to $L$, and all the displayed equations
> follow on the three summands. Sections in the diagram make every formula
> commute with its arrows.
>
> **⟨2⟩2.** Such a retract gives both sections.
>
> **Proof.** Use $i$ on classes. For $a\in A^{i+1}$, $da=pa=0$ gives
> $d h a=a$. Thus $h|_{A^{i+1}}$ provides the second section. These
> restrictions are natural for every arrow commuting with the retract.
>
> **⟨2⟩3.** These constructions are inverse.
>
> **Proof.** For a normalized retract $x=i p x+d h x+h d x$ is a sum
> in $I,A,L$. Applying $d$ detects the $L$ component by ⟨2⟩2, and $p$
> detects $I$ since $ph=0$. Hence the sum is direct. The equations
> $hi=h^2=0$ and $ph=0$ recover the zero restrictions in ⟨2⟩1.
>
> **⟨2⟩QED.**
>
> **Proof.** Steps ⟨2⟩1–3 give existence and the full set of choices.
> With arrows omitted, extending bases in vector spaces supplies sections.

**⟨1⟩3.** Each such choice, even just objectwise, gives an explicit
retract in every charge of $B$.

**Proof.** By P07.2 ⟨1⟩4–8 we may compute on $S(V)$ with the differential
replacing one letter at a time.

> **⟨2⟩1.** The signed derivation $\widetilde h$ extending $h$ obeys
> $Q\widetilde h+\widetilde hQ=N$ and $\widetilde h^2=0$, where $N$
> counts letters in $A\oplus L$.
>
> **Proof.** The extension respects the signed relations by the same
> parity computation as P07.2 ⟨1⟩8 / ⟨2⟩2. Terms acting on different
> letters cancel in both formulas. On one letter $dh+hd$ is the
> projection to $A\oplus L$ and $h^2=0$ by ⟨1⟩2. The count is well
> defined because permutations preserve the number of such letters.
>
> **⟨2⟩2.** There is a contraction on all positive counts.
>
> **Proof.** The direct-sum decomposition by count on tensors descends
> because all defining relations are homogeneous in the count. Both $Q$
> and $\widetilde h$ preserve it. Put $K=\widetilde h/b$ on count $b>0$
> and zero on count zero. The denominator is invertible. By ⟨2⟩1
> \[
> QK+KQ=1-S(i)S(p),\qquad K^2=0.
> \]
> The missing projection is precisely the count-zero part $S(I)$.
> Also $K S(i)=S(p) K=0$ and $S(p)S(i)=1$.
>
> **⟨2⟩3.** Every vector of positive count splits into actual partners.
>
> **Proof.** On this summand $QK$ and $KQ$ sum to one and have both
> cross-products zero by $K^2=Q^2=0$, so are complementary projections.
> Their ranges are the images of $Q$ and $K$ there by the same identity.
> The restrictions of $Q$ and $K$ are mutually inverse between these
> images in adjacent degrees. This gives linear pairs without selecting
> a basis or taking a trace.
>
> **⟨2⟩QED.**
>
> **Proof.** Steps ⟨2⟩1–3 give the retract. All maps preserve charge.
> Count $b$ is at most the charge, so there is no infinite sum.

**⟨1⟩4.** $\Phi$ is a choice-free natural vector-space isomorphism
respecting multiplication.

**Proof.** A product of cycles is a cycle. Replacing a cycle in position
$j$ by a boundary changes the product by a boundary, using the Leibniz
rule with sign $(-1)^{\sum_{a<j}|z_a|}$. This gives the stated canonical
map through the signed relations. It is induced by $S(i)$ for any
objectwise choice, with inverse induced by $S(p)$ by ⟨1⟩3. Multiplication
and the unit agree on representatives. An arrow sends the product to
the product of the images, giving the same class in either order. The
identity and two successive arrows agree already on those representatives.

**⟨1⟩5.** The cut on cohomology used by $\Phi$ is canonical.

**Proof.** For any two complexes $C,D$ of $k$-spaces, define the map
$H(C)\otimes H(D)\to H(C\otimes D)$ by tensoring cycles. The Leibniz
rule proves it well-defined as in ⟨1⟩4. Choose objectwise normalized
retracts as in ⟨1⟩2. With the tensor sign, the homotopy
$h_C\otimes1+i_Cp_C\otimes h_D$ has anticommutator with the total
differential equal to
\[
 (1-i_Cp_C)\otimes1+i_Cp_C\otimes(1-i_Dp_D)
   =1-i_Cp_C\otimes i_Dp_D .
\]
Indeed the different-factor odd terms cancel and $i_Cp_C$ is a cochain
map. Thus the canonical map is an isomorphism. It is natural, associative,
unital and compatible with the crossing by tensoring cycle representatives.
Use its inverse after $H(\Delta)$ to define the cut. For a product of
primitive cycles the resulting cut is exactly the signed unshuffle of
their classes by multiplicativity of $\Delta$. Such products span by
⟨1⟩4, proving cut compatibility.

**⟨1⟩6.** The comparisons have the stated equivariance and base change.

**Proof.** The homotopy in ⟨1⟩3 commutes with every arrow preserving the
chosen two sections, since such arrows carry $A,I,L$ into the corresponding
summands. Without such sections ⟨1⟩1 and ⟨1⟩4–5 still commute with all the
arrows. Thus $\Phi$ intertwines $S(H(F))$ with $H(F)$ on $B$ and doing two
extensions $s,t$ gives $H(F)^{st}$ by functoriality. Transport through an
isomorphism takes representative vectors and the two exact sequences to
the new ones. Field extension preserves the splittings by tensoring their
inverse identities, hence also the cohomology comparison and all its
maps. These operations commute on products of representatives.

**⟨1⟩7.** In the Hilbert specialization merge and cut are adjoint, and
orthogonal cancellation is natural for arrows with cochain adjoints.

**Proof.** Use the specified tensor normalization.

> **⟨2⟩1.** The inner product on each word length is well defined and
> positive definite on $S^r(V)$.
>
> **Proof.** Graded exchanges are unitary involutions on adjacent factors.
> A permutation has the sign of moving odd factors past each other, hence
> defines a unitary representation. Its average $e$ is self-adjoint by
> inversion and idempotent by multiplication of permutations. The
> differences with translates are killed by $e$ and span its kernel since
> $x-ex$ is their average. The quotient therefore identifies with its
> image and $r!$ times the restricted product is positive definite.
>
> **⟨2⟩2.** $m^\dagger=\Delta$ with all pairs of input charges retained.
>
> **Proof.** Against words of lengths $a,b$ and an output of length $a+b$,
> the inner product with the merged word sums over every permutation once
> by ⟨2⟩1. Each permutation has exactly one decomposition into the choice
> of $a$ output letters in order, and two internal permutations of the
> chosen and remaining letters. The two internal sums are precisely the
> two inner products on the input side. The selection sign is the
> unshuffle sign and composes with the two internal signs. Other output
> lengths are orthogonal. Orthogonal charges select the corresponding
> component of $\Delta$.
>
> **⟨2⟩3.** An arrow $f$ for which $f^\dagger$ is also a cochain map
> preserves the orthogonal choices on primitives.
>
> **Proof.** On primitives take $I=Z\cap A^\perp$ and $L=Z^\perp$.
> Both $f$ and $f^\dagger$ preserve cycles and boundaries in their own
> directions. Pairing against their images shows $f$ preserves the two
> orthogonal complements. It therefore intertwines the inverse of $d$
> on $L$, since $d:L^j\to A^{j+1}$ is bijective by ⟨1⟩1.
>
> **⟨2⟩4.** The induced survivor projection is orthogonal and the
> adjoint diagram has the same cancellation.
>
> **Proof.** In the tensor inner product the count-zero subspace is
> orthogonal to the positive counts by orthogonality of $I$ and
> $A\oplus L$. This remains true under ⟨2⟩1. Further,
> $S(f)^\dagger=S(f^\dagger)$ since tensor adjoints are componentwise
> and intertwine the averages. Apply ⟨2⟩3 and ⟨1⟩6 to both directions.
> Taking the adjoint of the homotopy equation gives the dual equation
> for $Q^\dagger,K^\dagger$.
>
> **⟨2⟩QED.**
>
> **Proof.** The assertions follow from ⟨2⟩1–4. Here the condition on
> $f^\dagger$ concerns the primitive cochain map. Arbitrary linear
> adjoints need not be cochain maps.

**⟨1⟩QED.**

**Proof.** The canonical pairing and exact obstruction to normalized
primitive sections are ⟨1⟩1–2. Steps ⟨1⟩3–6 prove the contraction and
natural comparison in every charge. Step ⟨1⟩7 proves the Hilbert clauses.

## Failure test and scope

Take $V^0=k e\oplus k u$, $V^1=k v$, $du=v$, $de=0$ with one charge.
Let $F u=u+e$, $F e=e$, $Fv=v$. For any lift $u+c e$ of $v$, applying
$F$ changes it by $e$. Thus the second section in ⟨1⟩2 cannot be equivariant
even though the induced maps on cycles and cohomology are identities.
The canonical quotient pairing of ⟨1⟩1 survives. Taking $S(V)$ makes this
a cut law in every charge. Taking two successive extensions to $(F^s)^t$
changes the lift by $st\,e$.

The proof concerns the indicated normalized deformation retract, including
the primitive data. More general chain equivalences in a localization can
exist without equivariant representatives. A realization of the primitive
complex by arithmetic comparisons and the independent geometric comparison
are still required. There is no infinite-dimensional Hilbert trace here.
