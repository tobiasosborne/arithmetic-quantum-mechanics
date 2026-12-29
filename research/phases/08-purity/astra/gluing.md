# Does the physical null relation survive composition?

## P08.8 · Contraction and the positive trace · v1 · Proposed

Astra, 2026-12-29. P08.purity@1 on P08.span@1.

**Inputs.** Use P08.7 at `212982a`
[finite spans](spans.md#proof) with its hypotheses, P08.3 at
`9e7a182` [arrow cut](surface.md#construction-and-proof)
and P08.5 at `99257f2`
[time step](graphs.md#proof). Use [V3–4](sources.md#coherent-geometry)
and [CH1](sources.md#finite-span-gluing). All intersection products in
this proof are numerical top products of lines, with bilinear extension.
Work over an algebraic closure for their computation. The labels under
study may be over any specified finite stage.

**Output.** The algebraic arrow spaces $\mathcal A(C,D)$ of P08.3 with
P08.7 composition form a complex linear dagger category. The diagonal
span $1_C$ is the unit, possibly zero in the quotient. Define
$\tau_C(X)=\langle 1_C,X\rangle$. Then
\[
 \tau_C(1_C)=2g_C,\qquad
 \tau_C(YX)=\tau_D(XY),\qquad
 \langle X,Z\rangle=\tau_C(X^\dagger Z)
\]
for $X,Z:C\to D$, $Y:D\to C$. Each trace is faithful and positive on
$X^\dagger X$. Dagger is adjoint on both sides of gluing. The null
relation is exactly invisibility in all linear compositional contexts
including the indicated closings. Before completion all vectors are
finite sums. This assertion imposes no analytic product on an arbitrary
Hilbert completion.

**Laws and comparison.** Every cycle of projected lines closes by the
negative of its ordinary trace on this category as detailed below.
The Frobenius graph $F_C$ (same symbol as the morphism) satisfies
$F_C^\dagger F_C=F_C F_C^\dagger=q\,1_C$ and
$F_D X=(\sigma X)F_C$ for geometric arrows.
Over a fixed field this is ordinary intertwining. Scalar extension
preserves the full structure and takes normalized steps to the prescribed
powers when the time unit is changed. No assumption on Frobenius
semisimplicity, multiplicity or a primitive representation enters.

### Proof

**⟨1⟩1.** There is an unprojected contraction rule. For consecutive
spans $X:C\to D$, $Y:D\to E$ let $T$ be a product of curves of
dimension $t$ (the point is allowed). Take any $t+1$ lines $R_i$
on $C\times E\times T$. Suppress evident pullbacks. Then
\[
 (\lambda_X\,\lambda_Y\,\prod_i R_i\mid C\times D\times E\times T)
 =
 (\lambda_{YX}\,\prod_i R_i\mid C\times E\times T),
\]
where $(\,\cdot\mid S)$ denotes a top numerical intersection on $S$.

**Proof.** Omit empty spans by linearity. On
$M=C\times D\times D\times E\times T$ add the diagonal divisor $D_0$
between the two middle factors.

> **⟨2⟩1.** Intersecting $\lambda_X,\lambda_Y,\mathcal O(D_0)$
> and the $R_i$ on $M$ gives the left side.
>
> **Proof.** Use V3 restriction to the effective Cartier divisor
> $D_0$. The diagonal is Cartier by P08.5 ⟨1⟩1 applied to identity.
>
> **⟨2⟩2.** The same number equals the top product of the pulled-back
> diagonal line and $R_i$ on $X\times Y\times T$.
>
> **Proof.** First restrict to $Z_X$ and $Z_Y$ in the independent
> pairs of coordinates by V3, where $Z_X,Z_Y$ are the divisors of
> P08.7 ⟨1⟩2. Each remains Cartier on restriction to the other by
> flatness of products over a field. Under the product of the two
> span maps and identity, the top cycle of $X\times Y\times T$
> pushes to that of $Z_X\times Z_Y\times T$. Indeed apply P08.7
> ⟨1⟩3 first to $X$, after flat change by product with $Y\times T$,
> then to $Y$ after product with $Z_X\times T$, pushing the latter
> closed inclusion into $M$. CH1 gives these identities and
> associativity of pushforward. All product projections used here
> have fixed relative dimension since the spans are finite flat
> over curves. Evaluate this cycle equality by V3–4, using the
> generic-degree formula on each component.
>
> **⟨2⟩3.** Restriction to this pulled-back diagonal gives the right
> side.
>
> **Proof.** The map $X\times Y\to D\times D$ is flat by the two
> legs. The pulled-back divisor is therefore Cartier and equals
> $(X\times_D Y)\times T$ as a scheme on adding $T$. Use V3
> restriction, then push the top cycle forward by P08.7 ⟨1⟩3
> for the composite, times $T$ by CH1. Apply V3–4 once more.
>
> **⟨2⟩QED.** The two evaluations agree. This proof includes nonreduced
> middle records and uses no division by the number of geometric points.

**⟨1⟩2.** For a cyclic list of $n\ge1$ composable spans
$X_i:C_i\to C_{i+1}$, $C_{n+1}=C_1$, write $I(L_1,\ldots,L_n)$
for the degree of the product of the lines pulled along the ordered
adjacent pairs on $\prod_i C_i$. For $n=1$ it means the degree on
the diagonal. Then
\[
 I(\lambda_{X_1},\ldots,\lambda_{X_n})
   =\deg\Delta_{C_1}^*\lambda_{X_n\cdots X_1}.
\]

**Proof.** For $n\ge3$ apply ⟨1⟩1 to the first two edges with the
remaining curves as spectators and the other edges as the $R_i$.
This reduces $n$ by one. For $n=2$ take $E=C$ as another copy
and $R_1$ its diagonal with $C$. Restricting this divisor on the
two sides of ⟨1⟩1 by V3 gives the desired contraction. The case
$n=1$ is the definition.

**⟨1⟩3.** With $a_i=a(\lambda_{X_i})$ and $b_i=b(\lambda_{X_i})$,
\[
 I(P\lambda_{X_1},\ldots,P\lambda_{X_n})
   = I(\lambda_{X_1},\ldots,\lambda_{X_n})
        -\prod_i a_i-\prod_i b_i .
\]
Here one can use **any** representatives obtained by subtracting
the two restricted lines as in P08.3 ⟨1⟩2, or subtracting the
corresponding multiples of fixed fibres.

**Proof.** Expand multilinearly.

> **⟨2⟩1.** Replacing one edge by a line pulled from its source,
> of degree $d$, gives $d$ times the product of the other horizontal
> degrees $a_i$.
>
> **Proof.** A line on a curve is a difference of divisor lines by
> the twist argument of P08.3 ⟨1⟩1 / ⟨2⟩2. Over the algebraic
> closure separate their signed point multiplicities. For a source
> point restrict to the corresponding coordinate by V3. The preceding
> edge is now a line of degree its $a_i$ on its own source,
> independently of that point by P08.3 ⟨1⟩1. Continue backwards
> until the last coordinate. For $n=1$ pullback by the diagonal has
> degree $d$ directly. Summing the point coefficients gives the rule.
>
> **⟨2⟩2.** A line from the target gives the analogous product of
> the other $b_i$, and a product with subtractions of both kinds
> on distinct edges is zero.
>
> **Proof.** Reverse the cyclic order and transpose the edges in
> ⟨2⟩1. A target line has zero horizontal degree, so ⟨2⟩1 kills
> every mixed term.
>
> **⟨2⟩QED.** Every nonempty subset of source replacements contributes
> $\prod a_i$ times its inclusion-exclusion sign. Their signs sum
> to $-1$ by $(1-1)^n=0$. Apply ⟨2⟩2 to the target replacements.

**⟨1⟩4.** For all such cycles,
\[
 I(P\lambda_{X_1},\ldots,P\lambda_{X_n})
 =-\tau_{C_1}(X_n\cdots X_1).
\]

**Proof.** The two degrees are respectively the ranks of the span to
its target and source, by P08.7 ⟨1⟩3, CH1 and V3–4. They multiply
under composition by P08.7 ⟨1⟩1. Apply ⟨1⟩2–3 and use P08.3
⟨1⟩6 with the diagonal, whose two degrees are one. This proves
the identity first on raw spans, with $\tau$ applied to the filling
of their raw composite. Extend by linearity. It is valid before
we know that multiplication descends.

**⟨1⟩5.** The trace is cyclic and
$\tau_C(X^\dagger Z)=\langle X,Z\rangle$ for all raw linear arrows.

**Proof.** Rotating the factors of the product in ⟨1⟩4 preserves
the intersection polynomial, giving cyclicity. For the second
assertion use $n=2$, following $Z$ by the conjugate transpose of
$X$. On $C\times D$ the second line is then the coefficient conjugate
of the original projected $X$ line. P08.3 ⟨1⟩6 identifies minus
this intersection with exactly the physical product. P08.5 ⟨1⟩4
gives $\tau_C(1_C)=2g_C$.

**⟨1⟩6.** The nulls form a dagger ideal, exactly the arrows invisible
in the stated contexts.

**Proof.** Test an arbitrary null $N:C\to D$ by precomposition with
$L:B\to C$ and postcomposition with $R:D\to E$.

> **⟨2⟩1.** For any $T:B\to E$,
> $\langle T,RNL\rangle=\langle R^\dagger T L^\dagger,N\rangle$.
>
> **Proof.** By ⟨1⟩5 the left side is
> $\tau_B(T^\dagger RNL)=\tau_C(LT^\dagger RN)$, the right side.
>
> **⟨2⟩2.** Both $RNL$ and $N^\dagger$ are null.
>
> **Proof.** Apply ⟨2⟩1 with $T=RNL$ and null orthogonality in
> P08.3. Cyclicity makes the squared norms of $N^\dagger$ and $N$
> equal.
>
> **⟨2⟩QED.** Every linear compositional closing with one insertion
> factors through such a test, including finite sums by linearity.
> Conversely the context closing against $N$ itself detects any
> positive squared norm. Contexts with repeated equal insertions
> respect the quotient by replacing them one at a time.

**⟨1⟩7.** The Frobenius identities and base laws hold in the quotient.

**Proof.** Retain geometric arrows, so that coefficient twists are visible.

> **⟨2⟩1.** Right multiplication by $F_C$ on $\mathcal A(C,D)$ is $A$
> of P08.5. Left multiplication by $F_D^\dagger$ is $B$ of P08.5.
>
> **Proof.** Precompose with the graph of $F_C$. The resulting
> span is the scheme pullback of its record by $F_C$ at the source.
> Its push to $C\times D$ is the flat pullback of the old cycle
> by CH1 and the finite flat map of P08.5 ⟨1⟩5 / ⟨2⟩1. This agrees
> with pulling back the Cartier label, also directly by base change
> of the presentation minors in P08.7 ⟨1⟩2 / ⟨2⟩1. The target
> pullback uses the reversed graph in the same fibre square.
>
> **⟨2⟩2.** Right multiplication by $F_C^\dagger$ is $\sigma B$,
> and left multiplication by $F_D$ is $\sigma A$.
>
> **Proof.** Apply ⟨1⟩6 / ⟨2⟩1 for adjoints on each side and
> P08.5 ⟨1⟩5. Equality of operators on the dense algebraic span
> follows since the form is nondegenerate there.
>
> **⟨2⟩3.** $F_D X=(\sigma X)F_C$ and
> $F_C^\dagger F_C=F_C F_C^\dagger=q\,1_C$.
>
> **Proof.** Use ⟨2⟩1–2 and $A\sigma=\sigma A$ of P08.5. For the
> products of steps apply both orders of the right operations to
> $1_C$ and use P08.5 ⟨1⟩5.
>
> **⟨2⟩QED.** P08.7 ⟨1⟩1 and P08.3 ⟨1⟩7 show that scalar extension
> commutes with gluing and is isometric. P08.5 ⟨1⟩6 and the graph
> composition law give the same operators after any two extensions
> in either construction. In particular $F_D^s X=(\sigma^s X)F_C^s$
> by iteration of ⟨2⟩3.

**⟨1⟩QED.** Steps ⟨1⟩4–6 give the positive trace, the two adjoints and
the exact null ideal. Thus the raw laws of P08.7 descend. Step ⟨1⟩7
identifies the step in that very category.

### Diagnostics and boundary

An interface defined only over an extension cannot in general be
silently treated as an intertwiner over the base. The exact test is
$\sigma X=X$, since the step is invertible by ⟨1⟩7. Gluing the forward
and reversed steps in either order gives $q$ copies of identity in the
quotient even though the set map on geometric points is bijective.
The trace is positive but its values on projections have not yet been
proved integral. This is the next obstacle to the primitive module.
