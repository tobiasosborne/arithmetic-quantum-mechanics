# Which universal property adds discard?

P05.absolute@1 · P05.7 v1 · 2026-12-29 · GPT-6.3 Astra · Proposed.

## P05.7 · Free environment extension and causal reflection

**Inputs.** Let $\mathcal A$ be [P05.3 v1](amplitudes.md), fa9e531.
Use three pairs of symmetric monoidal categories on its objects.

| Pure arrows $\mathcal P$ | Mixed arrows $\mathcal M$ |
| --- | --- |
| All amplitudes | All natural CP maps |
| Contractions at every rank | Natural CP trace-nonincreasing maps |
| Isometries at every rank | Natural CP trace-preserving maps |

Here natural means the two equations (S) of [P05.2 v1](support.md),
523e0ea. Zero spaces are allowed. The unit $I$ has one scalar control in
degree zero. Supply **Hread**, the trace convention on matrix states.
Write $\mathsf p(V)=\operatorname{Ad}_V$ and $\perp_A=\operatorname{Tr}_{A(H)}$.
These are natural families.

For any symmetric monoidal target $\mathcal D$, an interpretation of the
pure operations with discard comprises a strong symmetric monoidal functor
$F:\mathcal P\to\mathcal D$ and arrows $d_A:F(A)\to I_{\mathcal D}$.
Require, using the structural isomorphisms,
$$
 d_I=1,\qquad d_{A\otimes B}=d_A\otimes d_B,\qquad
 d_B F(u)=d_A\quad\text{for every amplitude isometry }u:A\to B.
$$
Maps of interpretations are monoidal natural transformations $\alpha$
with $d'_A\alpha_A=d_A$. No additivity is required of $F$ or of
$\mathsf p$. The point of this convention is that coherent addition of
amplitudes and incoherent addition of CP maps have different observable
cross terms.

**Output.** For each row and each $\mathcal D$ there is an equivalence
of categories, natural under postcomposition in $\mathcal D$,
$$
 \operatorname{Fun}^{\otimes}_{\rm sym}(\mathcal M,\mathcal D)
 \ \simeq\
 \{(F,d)\text{ as above}\},\qquad G\longmapsto(G\mathsf p,G\perp).
                                                                    \tag{U}
$$
In the last row the unit in $\mathcal M$ is terminal. For any target
whose unit is terminal the right side there is just the functor category
out of the pure isometries. Thus the channel category is their free
symmetric monoidal completion with terminal unit. Under a supported
comparison site satisfying P05.2 the same statement applies by restriction.

**Laws.** State action is forward. Equivalence is up to the canonical
monoidal identifications, or strict equality in fixed tensor coordinates.
Adjoints are present on the full pure category. Trace adjoints on mixed
arrows act contravariantly on effects, with the compression law of (S).
No dagger on the state-direction mixed category is imposed.

**Depends.** Local proofs P05.3 v1, fa9e531, ⟨1⟩2–3 for pure operations,
P05.4 v1, [processes](processes.md), 3199bfc, ⟨1⟩1,7 for naturality,
P05.5 v1, [positivity](positivity.md), e471c4f, ⟨1⟩1–2 for a common
dilation, P05.6 v1, [environment](environment.md), c4c06cd, ⟨1⟩4 for
the equality witness. For a linked site use P05.2 ⟨1⟩1–4 with the full
test and connectivity assumptions. This is a local proof of (U).

**⟨1⟩1.** Each mixed arrow admits a factorization
$$
     A \xrightarrow{\mathsf p(V)} B\otimes E
       \xrightarrow{1_B\otimes\perp_E} B                              \tag{3}
$$
with $V$ in the indicated pure row.

**Proof.** By P05.5 the factorization exists as an amplitude. Its output
trace on $Z$ is $\operatorname{Tr}(ZV_H^\dagger V_H)$. Testing every
rank-one input makes trace equality equivalent to $V_H^\dagger V_H=1$
and the trace bound equivalent to $V_H^\dagger V_H\le1$. This holds at
every rank, for every dilation. Isometric conjugation preserves trace,
so discard is natural and $\perp_B\mathsf p(u)=\perp_A$ for isometries.

**⟨1⟩2.** Any interpretation $(F,d)$ forces a well-defined extension on
arrows by
$$
 \widehat F(T)=
 F(A)\xrightarrow{F(V)} F(B\otimes E)
 \xrightarrow{\phi^{-1}_{B,E}} F(B)\otimes F(E)
 \xrightarrow{1\otimes d_E} F(B)\otimes I_{\mathcal D}
 \longrightarrow F(B),
$$
where $\phi$ is the tensorator of $F$.

**Proof.** Postcomposing the amplitude by $1_B\otimes u$ for an
environment isometry inserts $F(u)$ before the discard by naturality of
$\phi$. This leaves the arrow unchanged by the interpretation axiom.
For two representatives P05.6 ⟨1⟩4 supplies two such isometries into a
common environment with equal resulting amplitudes. Both substitutions
stay in the given pure row.

**⟨1⟩3.** The extension is strong symmetric monoidal.

**Proof.** Use the same objects and structural isomorphisms as $F$.
The following tensor expressions suppress $\phi$ and the canonical
associativity and unit maps.

> **⟨2⟩1.** The empty environment yields $\widehat F(\mathsf p(V))=F(V)$.
> The pure identity $A\to I\otimes A$ followed by tracing $A$ yields
> $\widehat F(\perp_A)=d_A$.
>
> **Proof.** Apply ⟨1⟩2 with $d_I=1$ and with the inverse left unitor,
> using the unitor law for $F$. This also proves identity preservation.
>
> **⟨2⟩2.** A second dilation $W:B\to C\otimes D$ after $V$ gives the
> representative $(W\otimes1_E)V$ with environment $D\otimes E$.
>
> **Proof.** Expand the traces in bases of $D,E$ on each carrier. The
> sums over both labels give exactly the composite. Under $F$, apply
> $1\otimes d_D\otimes d_E$ and use interchange to move $d_E$ past
> $F(W)$. This is $\widehat F(S)\widehat F(T)$ for the second process $S$.
>
> **⟨2⟩3.** Parallel dilations are represented by their tensor with the
> two visible outputs shuffled first.
>
> **Proof.** Independent traces sum independently. The shuffle is taken
> to the corresponding symmetry by $F$. Discard of both environments is
> the product by assumption. Sliding the two discards through this shuffle
> by symmetry naturality gives the tensor of the two assigned arrows.
>
> **⟨2⟩QED.** The claimed monoidal equations hold by ⟨2⟩1–3. The two
> orders of composing three representatives leave suffixes in reverse
> chronological order with the same associator. The tensorator pentagon,
> unit and symmetry equations are exactly those of $F$.

**⟨1⟩4.** Restriction and extension are inverse also on transformations.

**Proof.** Every arrow is (3), so any extending functor has precisely the
action of ⟨1⟩2 under its structural maps. An interpretation transformation
commutes with $F(V)$ by naturality, with the tensorators by monoidality
and with the last arrow by the discard equation. Thus its same components
are natural on all of (3). Conversely naturality on (3)'s generators
implies those equations. Components preserve vertical identities and
composites. Postcomposing both constructions with a strong symmetric
monoidal functor applies it to the same factorization and its tensorators,
which is the canonical comparison in (U).

**⟨1⟩5.** The channel conclusion and linked-site statement follow.

**Proof.** A trace-preserving functional to the unit must equal the trace
on every matrix, so the unit is terminal. If the target unit is terminal,
all $d$ are uniquely forced, with all equations automatic. For the site
variant P05.2 forces and uniquely extends the squares. On the amplitude
and CP images the extension is given by (A) and (N), respectively.
The composition, tensor and discard squares persist by uniqueness.
Support also preserves the trace constraints by P05.2 ⟨1⟩4.

**⟨1⟩QED.** Steps ⟨1⟩1–4 prove (U) with no extra equations on choices
of dilation. Step ⟨1⟩5 proves the affine special case and the site adapter.

## Boundary and use

**Failure test.** A rule which retains absolute scalar phase cannot extend
as in (U) on mixed arrows. For $e^{i\theta}:I\to I$, the isometry law
already gives $d_I F(e^{i\theta})=d_I=1$. Coherent relative phase must
enter a pure controlled amplitude before applying $\mathsf p$. For example
$\operatorname{diag}(1,-1)$ maps the plus control to the minus control.
Two successive such controls return it to plus. Both conclusions follow
by matrix multiplication, whereas the two isolated scalar processes
coincide.

**Open.** Terminal discard alone at the pure level does not choose which
preparations are field independent. Here the available pure arrows were
independently determined by the support and frame tests. An analogue over
arbitrary coefficients must justify its own dilation equality.
