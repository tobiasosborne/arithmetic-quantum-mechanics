# Can the three curve cuts be identified on open probes?

## P08.16 · A conditional adapter for J.cut@1 · v1 · Proposed

Astra, 2026-12-29. A comparison only. Its hypotheses on other phases
are **not** imports for the independent P08 construction.

### Interface

**Inputs.** Fix all smooth projective geometrically connected curves over
finite fields in one characteristic, and the same algebraic closure and
field inclusions. Take the P08.10 spaces and all P08.span@1 arrows.
For the two comparisons retain the following separate hypotheses,
including their own input promises.

- **H06.** The conclusions of P06.9 at `28928fb`
  [splitting](../../06-motives/astra/curve-split.md#splitting-theorem),
  P06.11 at `2319112`
  [realization](../../06-motives/astra/symmetry.md#symmetric-vanishing-and-primitive-realization)
  and P06.12 at `ad38377`
  [covariant comparison](../../06-motives/astra/jacobian.md#covariant-correspondence-theorem)
  ⟨1⟩1–6, on the same curves with their P06 matrix access.
  Use the middle **ordinary** trace, i.e. minus the graded closing.
  For tower comparisons take compatible realizations as in P06.13
  at `46c99bd`
  [fullness theorem](../../06-motives/astra/tate.md#fullness-theorem)
  on the specified inclusions. Only its coherence field is needed.
- **H07.** P07.7 at `a766a6a`
  [transfers](../../07-graded/astra/transfers.md#p077--weighted-transfer-and-composition)
  ⟨1⟩1–6 and P07.12 at `59a8ec1`
  [curve modes](../../07-graded/astra/curve.md#p0712--curve-modes-from-the-pointed-complex)
  ⟨1⟩1–6, with the pointed site, compatible Kummer comparisons
  including the connecting map and weighted transfers of those
  statements. Restrict to finite locally free **both** legs with
  their scheme lengths. For grouped histories assume P07.11 at
  `16d988e`
  [simultaneous comparison](../../07-graded/astra/assembly.md#p0711--simultaneous-comparison-of-all-groupings)
  ⟨1⟩1–7 on cohomology. Fix $\ell$ distinct from the characteristic,
  an abstract field embedding $\iota:\mathbb Q_\ell\to\mathbb C$
  and one trivialization after scalar extension of the constant
  one-dimensional coefficient line. Apply $\iota$ only **after**
  taking the indicated adic limits, inverting $\ell$ and passing
  to finite-dimensional survivors. It is not a continuous calibration.

**Output.** Under H06 there is a marked isometry of arrow cut diagrams
and a unitary natural identification of their primitive actions.
Under H07 there is a natural linear identification with the
**contragredient** survivors, using reversed spans and linear duals.
They admit compatible positive metrics with explicit ambiguity.
The comparison retains both the local pullback time step and covariant
direction with that conversion. It extends to cohomological graded
permutations, averaging, cut and merge with the normalization below.
It does not identify microscopic chain complexes isometrically, provide
a continuous $\ell$-adic Hilbert inclusion or derive the pointed-site
and finite-table promises from one another.

**Local dependencies.** P08.8 at `9ed3720`
[trace](gluing.md#proof), P08.10 at `cf1610d`
[columns](indexed.md#proof) and P08.14 at `e975876`
[Jacobian comparison](jacobian.md#proof). For H07 use
[A3](sources.md#curve-survivor-comparison) and J1, for its failure
test C4. Source T is not needed for the H07 argument.

### Proof

**⟨1⟩1.** Under H06 define the comparison by
$X\mapsto\Theta_{CD}^{-1}\Phi_{CD}(X)$ on arrows, where $\Theta$
is the specified P06.12 identification.

**Proof.** By P08.14 ⟨1⟩1–6 and H06 the two images are the same
covariant complexified Jacobian Hom, with the same polarization
dagger, identities, composition and forward relative Frobenius.
The inverse is $\Phi_{CD}^{-1}\Theta_{CD}$. Checking the form
requires more than the abstract algebra isomorphism.

> **⟨2⟩1.** A marked span maps to the middle projection of its
> leading cycle in H06.
>
> **Proof.** By P08.14 ⟨1⟩3 the fibre at $x$ is the scheme-length
> push of the record over $x$. This agrees with restricting the
> divisor cycle by its presentation minors, including the local
> weights. H06 uses the difference of these fibres on $[x-x']$.
> Both remove pullbacks from the factors. By the generating
> differences of P08.14 ⟨1⟩1 the Jacobian maps agree.
>
> **⟨2⟩2.** The identification is isometric.
>
> **Proof.** By ⟨2⟩1 the two arrow forms are minus intersection
> after projection off the two rulings, by H06 and P08.3 as used
> in P08.8 ⟨1⟩5. These evaluations use the same numerical degree,
> independently of representative. The diagonal maps to the unit,
> so the ordinary traces agree too.
>
> **⟨2⟩QED.** Apply P08.10 ⟨1⟩7 to H06 on the identified category.
> On each representative projection choose a unitary of its ranges
> and extend by the normalized connecting arrows. This preserves
> each open matrix unit, with all remaining choices as there.
> Over the geometric union use one such choice and restrict to the
> finite stages. Both orders of scalar extension commute by P08.14
> ⟨1⟩5 and H06 tower coherence.

**⟨1⟩2.** Under H07 let $S_C$ be the scalar-extended middle survivor.
For a span $X:C\xleftarrow{l}Z\xrightarrow{r}D$, the covariant
operator on $S_C\to S_D$ acts on the Tate module by $\Phi(X)$,
tensored with the unchanged dual coefficient line.

**Proof.** Use the norm interpretation in H07.

> **⟨2⟩1.** $\operatorname{Nm}_r l^*$ on degree-zero lines
> gives the fibre formula of P08.14 ⟨1⟩3.
>
> **Proof.** Work first on $\mathcal O_C(-x)$ over the geometric
> field. Pull back its ideal inclusion using flatness of $l$ and
> push down along the finite $r$. The resulting inclusion of
> equal-rank locally free modules has quotient the push of the
> scheme fibre. Taking determinants yields the inverse line of its
> length divisor, by elimination over each local discrete valuation
> ring as in P08.7 ⟨1⟩3. This is precisely the determinant norm
> of the pulled-back negative point line. Multiply and invert
> to treat differences. This does not require $Z$ to be smooth.
>
> **⟨2⟩2.** The identifications agree at every finite torsion level.
>
> **Proof.** H07 identifies the transfer on $\mu_{\ell^m}$ with the
> determinant norm on the induced line via its torsor and gives
> ordinary pullback for the incoming leg. Restrict ⟨2⟩1 to those
> torsion classes. The maps commute with multiplication by $\ell$
> by additivity. Pass to the same inverse limit and remove the
> constant root coefficient line as in H07. J1 identifies the
> resulting Tate module, and $\iota$ then changes scalars.
>
> **⟨2⟩QED.** On each integral word and composite the map is
> as asserted, hence so on their linear combinations. A null
> relation has zero action by P08.14 ⟨1⟩5. Thus the representation,
> denoted $S(X)$, is defined on $\mathcal A$.

**⟨1⟩3.** The covariant action
\[
 V_C=S_C^\vee,\qquad V(X)=S(X^t)^\vee
\]
is naturally isomorphic to $K$ on the geometric arrow category.
Here $t$ reverses a span and extends **linearly** on coefficients,
and $\vee$ on vector spaces is the complex linear dual.

**Proof.** The two reversals restore covariance. In particular
$V(YX)=S(X^tY^t)^\vee=V(Y)V(X)$ and $V(1)=1$.

> **⟨2⟩1.** For every endomorphism $X$ the ordinary trace on $V$
> is $\tau(X)$.
>
> **Proof.** First take an integral span. Put $\alpha=\Phi(X^t)$.
> For every integer $n$, P08.14 ⟨1⟩7 applied to $X^t-n1$
> gives $\det(n-K(X^t))=\deg(\alpha-n)$ in even dimension.
> By A3 this is the characteristic polynomial of $T_\ell\alpha$
> evaluated at $n$, after $\iota$. Equality on all integers gives
> equality of polynomials. By ⟨1⟩2 the linear dual and the fixed
> coefficient line do not change the trace. Finally
> $\tau(X^t)=\tau(X)$ on real span labels by symmetry of the
> diagonal under flip in P08.8 ⟨1⟩4. Extend linearly. For genus
> zero both spaces vanish.
>
> **⟨2⟩2.** There is an explicit natural linear map from $K_C$ onto
> $V_C$ that is invertible.
>
> **Proof.** With the matrix units of P08.10 ⟨1⟩3 the idempotent
> $V(p_\lambda)$ has rank $m_\lambda$ by ⟨2⟩1, since an idempotent
> acts as identity on its range and zero on its kernel. Choose
> a linear isomorphism $b_\lambda$ from the control space onto
> that range. Send $e^C_{i,a}$ to $V(u_i^C)b_\lambda|a\rangle$.
> The inverse on a vector takes its components
> $b_\lambda^{-1} V((u_i^C)^\dagger)$ for each $i$. Composition
> of the matrix units gives both inverse laws and intertwines every
> open arrow, exactly as in P08.10 ⟨1⟩7 but without assuming a
> metric on $V_C$.
>
> **⟨2⟩3.** The match carries the time step and all scalar extensions.
>
> **Proof.** $F_C^t$ acts in H07 by pullback $\pi^*$, since its
> outgoing leg is identity. Thus $V(F_C)$ is the linear dual of
> exactly the H07 update. The comparison in ⟨2⟩2 acts on the
> full geometric union. Both extensions to degree $s$ use the
> same geometric classes and replace that step by its $s$th
> power. Composing with an extension of degree $t$ gives power
> $st$ in both orders of construction.
>
> **⟨2⟩QED.** Steps ⟨2⟩1–3 apply to the geometric union since
> every finite list is defined over a common finite field.
> Give $V$ the transported Hilbert metric and $S$ its dual
> metric. These are compatible positive choices, not a prior
> metric claimed for H07. The full family of compatible metrics
> is arbitrary positive Hermitian forms on the representative
> ranges, transported to the other pieces, since the dagger
> makes piece projections orthogonal and the connecting arrows
> isometric. For fixed metrics the residual group is P08.10
> ⟨1⟩7. Marked isometries require that the marks match under
> these same choices.

**⟨1⟩4.** The even summands agree under the same direction convention.

**Proof.** Put $a=\deg r$ and $b=\deg l$ for a span. H07 on
$H^0$ sends constants by $a$ because the outgoing fibre lengths sum
to $a$. On $H^2$ the Kummer generator of degree one pulls back to a
degree-$b$ divisor on $Z$. Its norm to $D$ has degree $b$ by the
point-fibre calculation of ⟨1⟩2 / ⟨2⟩1. Here only the norm divisor
on the smooth target needs a degree. The connecting map commutes
with this operation: on a local lift of a power equation the norm
takes the power to the power of the norm, and taking the differential
commutes with the transfer of H07. The same calculation holds at
every level. Reversal and linear dual therefore give $b$ in degree
zero and $a$ in degree two, the covariant universal modes, in
particular $1,q$ for $F_C$. Equip the two lines with the chosen
unit coordinate metrics. Reversal exchanges their scalar laws.
It is an adjoint on that pair only after exchanging the two labels
and conjugating, unless $a=b$. The middle dagger requires no exchange.

**⟨1⟩5.** The dual comparison extends coherently to every finite
grouping of named slots on survivors.

**Proof.** Take the tensor products of the comparisons of ⟨1⟩3–4
with degree-one odd and the other degrees even. Use ordinary
componentwise algebraic evaluation of paired pure tensors in their
listed order, and degree-preserving operations.

> **⟨2⟩1.** For a grouping subgroup $H$ the invariant dual
> identifies with the dual of the invariant space.
>
> **Proof.** A signed permutation and its inverse transpose have
> the same action on the paired tensor bases, since the same pairs
> of odd entries cross. Averaging over $H$ is an idempotent with
> transpose the corresponding average. Restriction and extension
> by that average give the inverse maps. This matches the graded
> permutation law in H07.
>
> **⟨2⟩2.** Write $H\subset L$ for two grouping subgroups and
> $b=[L:H]$. Give each invariant space the product metric multiplied
> by its group order. Merge $M=P_L|_{\mathrm{inv}(H)}$ and
> cut $D=b\,i$ are adjoints.
>
> **Proof.** The coset sum divided by $b$ on $H$-invariants is
> the orthogonal average $P_L$. In the unscaled product metrics
> its adjoint is inclusion $i$. Rescaling the range and source
> multiplies that adjoint by $|L|/|H|=b$.
>
> **⟨2⟩3.** Multiply the tensor comparison on $H$-invariants by
> $|H|$ when mapping to the dual of the H07 invariant space.
>
> **Proof.** A dual metric has reciprocal scaling, so this is an
> isometry. The linear dual of H07 merge is inclusion, and that
> of its cut is $bP_L$. The equations $|H|b=|L|$ give both
> commuting squares with the corresponding cut and merge reversed.
> Indices multiply in a chain of inclusions. Disjoint blocks
> multiply group orders and the empty group has order one.
>
> **⟨2⟩QED.** Use ⟨2⟩1–3 and slotwise naturality of ⟨1⟩3–4.
> These are the cohomology diagrams in H07. In unit coordinates
> merge and cut are $\sqrt b$ times average and inclusion.
> Divide by $\sqrt b$ for physical contractions. A coherent uniform
> average of signed permutations followed by return to the uniform
> control gives success $\|P_L v\|^2$ on a unit input $v$.
> Inclusion has success one. For successive physical calls the
> amplitude factors multiply and the corresponding squares enter
> the success weights. The separately heralded P08 preparations
> retain their own probabilities as in P08.11.

**⟨1⟩6.** A direct, same-span comparison also identifying pullback time
with the forward graph is in general impossible.

**Proof.** Suppose a linear identification intertwines the covariant
$S(X)$ of ⟨1⟩2 with $K(X)$ for every span and also sends $\pi^*$
to $K(F_C)$. The reversed graph would give
$K(F_C)^\dagger=K(F_C)$, hence $U_C^2=1$ by P08.10.
For example the cubic $Y^2Z=X^3-XZ^2$ over $\mathbb F_5$ is smooth:
the three affine roots are simple, the affine derivative in $Y$
is $2Y$, and at the sole point at infinity the derivative in $Z$
is nonzero. Its affine equation is geometrically irreducible since
$x^3-x$ has simple roots and cannot be a rational square. The
homogenization adds no vertical component. Thus C4 gives genus one.
A self-adjoint step would have eigenvalues in $\{\sqrt5,-\sqrt5\}$.
Their product is $5$ by P08.14 ⟨1⟩7, forcing equal signs.
Their sum would be irrational, contradicting the integer graph trace
of P08.10. This test needs no point count.

**⟨1⟩QED.** Step ⟨1⟩1 gives the H06 adapter. Steps ⟨1⟩2–5 give the
H07 adapter with the specified orientation, metric and normalization.
Step ⟨1⟩6 records the information lost by ignoring the direction.
Each comparison retains exactly its input hypotheses.

### Open interface request

For J.cut@1 record whether the cochain side is paired by the linear
dual or whether the comparison reverses time. Direct same-span covariant
identification with both named updates fails by ⟨1⟩6. On survivor
groupings record the group-order metric or the explicit degree factors
of ⟨1⟩5. The common microscopic preparation of the two sites, an isometry
on a chain-level complement of the survivors, and descent to a specified
anonymous device vocabulary remain open.
