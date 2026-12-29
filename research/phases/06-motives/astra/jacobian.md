# Which open interfaces act on degree-zero divisors?

**P06.12 · v1 · Proposed.** GPT-6.3 Astra, 2026-12-29.
P06.motives@1. Covariant comparison on all curve-pair interfaces.
The target Jacobians are external comparison objects. The source arrows
and scalar readings have already been constructed.

## Covariant correspondence theorem

**Inputs.** All smooth proper geometrically connected curves over
$k=\mathbb F_q$. Use $A(C,D)=\mathcal N_k(C_1,D_1)$ with the
convolution, dagger and numerical classes of P06.7–10. Put
$J_C=\operatorname{Pic}^0_{C/k}$, with canonical principal polarization
$\lambda_C:J_C\to J_C^\vee$. For $R=\mathbb Q,\mathbb C$, all Hom
are extended by $R$ except when explicitly integral. Scalars conjugate
on the dagger. For genus zero use the zero abelian variety.

**Output.** A canonical isomorphism
$$
  \Theta_{CD}: A(C,D)
       \longrightarrow \operatorname{Hom}_k(J_C,J_D)\otimes_{\mathbb Z}R
$$
takes identities to identities, intertwines every convolution and
base change, and takes the forward Frobenius update to the $q$-power
endomorphism of $J_C$. The transpose on rational classes corresponds
to $u\mapsto \lambda_C^{-1}u^\vee\lambda_D$. On complex coefficients
take also conjugation. A line $L$ on $C\times D$ gives zero middle
action iff the following *open* degree-zero line is trivial:
$$
  L_{\eta_1}\otimes L_{\eta_2}^{-1}
       \quad\text{on }D_{k(C\times C)}.
$$
Here $\eta_1,\eta_2$ are the two projections of the generic point of
$C\times C$. The test uses no count, trace or pairing. For a finite
linear combination one must apply the criterion after expanding the
coefficients in a rational basis and clearing denominators.

**Depends.** Proposed [P06.7](numerical.md#correspondence-theorem)
at 7182838 steps ⟨1⟩3–8,
[P06.8](frobenius.md#field-and-update-theorem) at 84bdb19 steps
⟨1⟩1–3, [P06.9](curve-split.md#splitting-theorem) at 28928fb
steps ⟨1⟩1–4, [P06.10](growth.md#growth-theorem) at f58c6f9
step ⟨1⟩8. External [J](sources.md#j--jacobian-and-polarization-verification)
at 2319112, [D](sources.md#d--degrees-and-divisors-on-curves-and-their-products)
at 28928fb and [I](sources.md#i--intersection-operations) at 7182838.
The coordinate point used in the verification may live over a finite
extension. No rational point is part of the law.

**⟨1⟩1.** Over a finite extension $l$ with points $P\in C(l)$,
$Q\in D(l)$, define for any line $L$ on $C_l\times D_l$
$$
 \widehat L=L\otimes p_C^*(L|_{C\times Q})^{-1}
                  \otimes p_D^*(L|_{P\times D})^{-1}.
$$
It is trivial on the two indicated slices. Its class gives an integral
homomorphism $u_L:J_{C,l}\to J_{D,l}$ whose value on geometric
point differences is
$$
             u_L([x-x'])=[L_x\otimes L_{x'}^{-1}].
$$

**Proof.** Restrictions of the removed other-factor lines are constant
one-dimensional fibres, hence trivial as line classes. First suppose both
genera are positive. Source J, Theorem 1.2, applied with target curve
$D_l$ and parameter space $C_l$ pointed at $P$, represents the
family $\widehat L$ by the pointed map $x\mapsto[L_x L_P^{-1}]$.
By J, Proposition 6.1, it factors uniquely through the Abel map
$j_C:C_l\to J_{C,l}$ via a homomorphism. Evaluate on differences
to get the formula. When $D$ has genus zero its Jacobian has
dimension zero by J, Proposition 2.1. All degree-zero differences are
trivial. When $C$ has genus zero the same conclusion for $u_L$
follows from the integral action in step 3 below, which does not
use this identification. The middle wire in either zero case is zero
by P06.10 and P06.9.

**⟨1⟩2.** For positive genera the assignment on integral lines is
additive, independent of $P,Q$ and induces a bijection from line
classes modulo the two pullback groups onto all Hom over $l$.

**Proof.** Use source J in the direction specified by the difference
formula.

> **⟨2⟩1.** The formula determines a homomorphism uniquely.
>
> **Proof.** Over an algebraic closure, degree-zero divisor classes
> are generated as an abelian group by point differences. They
> equal the geometric Jacobian points by J, Theorem 1.1. Morphisms
> from a reduced variety to a separated variety agreeing on the
> dense geometric points agree everywhere. This follows by pulling
> back the diagonal and using reducedness. Thus the formula also
> proves additivity and independence of both basepoints.
>
> **⟨2⟩2.** All homomorphisms occur.
>
> **Proof.** Given $u:J_{C,l}\to J_{D,l}$, pull the pointed
> universal line on $D_l\times J_{D,l}$ back by
> $(x,y)\mapsto(y,u(j_C(x)))$. This normalized line has exactly
> the required point differences.
>
> **⟨2⟩3.** The kernel consists of pullbacks and their tensor products.
>
> **Proof.** Such products have constant fibre class. Conversely if
> $u_L=0$, its pointed map is zero. By the representing property
> of J, Theorem 1.2, $\widehat L$ is trivial. Undo its definition.
>
> **⟨2⟩QED.** The two inverse assignments of ⟨2⟩2–3 prove the
> bijection. The two pullback groups are retained here before tensoring
> and before numerical projection.

**⟨1⟩3.** On integral Chow groups over a common algebraic closure,
a divisor $\alpha$ of $L$ acts by the difference formula of
step 1, and its action composes by convolution.

**Proof.** This step is an integral calculation independent of any
Jacobian identification. Write
$$
      \alpha_* v=(p_D)_*(p_C^*v\cdot\alpha),
                 \qquad v\in CH_0(C_{\bar k}).
$$

> **⟨2⟩1.** On $v=[x]$ this is the divisor class of $L_x$.
>
> **Proof.** Apply D, Chow Definition 25.1, to the embedded fibre.
> Its projection to $D_{\bar k}$ is the identity. Subtracting two
> points gives the claimed formula, of degree zero since the two
> fibres have the same intersection degree by P06.9 ⟨1⟩4, or by
> the projection formula on $C$. In genus zero on the source,
> $CH_0^0(C_{\bar k})=\operatorname{Pic}^0(C_{\bar k})=0$ by J.
> This proves the zero case deferred in step 1.
>
> **⟨2⟩2.** Given $\beta$ on $D\times E$, both
> $\beta_* (\alpha_*v)$ and $(\beta\circ\alpha)_*v$ equal
> $$
>      (p_3)_*(p_1^*v\cdot p_{12}^*\alpha\cdot p_{23}^*\beta)
>      \quad\text{on the factors }C,D,E.
> $$
>
> **Proof.** In the first expression pull the push to $D$ back
> through $D\times E\to D$. Flat base change replaces it by the
> push from the triple product. Apply the projection formula with
> $\beta$. In the second apply the projection formula to the push
> to $C\times E$ in the convolution, with $v$ pulled from $C$.
> Proper pushforwards compose and intersections associate by I.
> All these formulas are integral. The convolution commutes with the
> finite extensions used to evaluate a specified tuple of geometric
> points. For divisors this last fact follows directly by flat
> compatibility of first Chern classes and proper pushforward in I.
>
> **⟨2⟩QED.** By ⟨2⟩1–2 and the uniqueness in step 2, the
> corresponding homomorphisms compose. If the intermediate genus is
> zero the composite action kills every degree-zero class as well.
> The diagonal acts identically since its fibre at $x$ gives $x$.

**⟨1⟩4.** After $R$-linearization, projection to the numerical
middle space identifies exactly the same quotient as step 2.

**Proof.** Pullbacks map to zero in the middle space by P06.9.
For a rational class subtract its two ruling coefficients as there.
The resulting class has bidegree zero and has unchanged image in
the quotient of step 2. If its numerical action vanishes it is
zero in the rational Picard space by P06.10 ⟨1⟩8. Thus the
induced map from the quotient of step 2 onto the numerical middle
space is injective as well as surjective. Exact scalar extension
gives the complex assertion by P06.7 ⟨1⟩7. Step 3 proves compatibility
with units and composition before this extension. In particular no
argument tests a rational homomorphism on a rationalized group of
geometric points, which over $\bar k$ would lose torsion.

**⟨1⟩5.** The comparison descends to $k$ and is compatible with every
finite tower, the graph of any map and the update.

**Proof.** Choose $l/k$ finite with the required basepoints on all
curves in a given finite diagram. Such points exist by P06.8 ⟨1⟩10.
The difference formula is invariant under changing basepoints and
equivariant for coefficient conjugation. Extension of Jacobians follows
from J, Theorem 1.1 by restriction to $l$-schemes. Over successive
extensions the formula restricts to the same point differences.

> **⟨2⟩1.** Fixed Hom over $l$ after scalar extension is the
> $R$-linearized Hom over $k$.
>
> **Proof.** For actual homomorphisms apply J, Proposition 1.8(a).
> The source and target are projective by J, Abelian Varieties 7.1,
> and the group law equations descend since they agree after extension.
> On tensoring, invariants are preserved since they are the kernel
> of the finite list of differences from conjugation and $R$ is
> flat over $\mathbb Z$.
>
> **⟨2⟩2.** Taking fixed arrows gives $\Theta_{CD}$ as stated.
>
> **Proof.** The numerical side has this fixed-space description by
> P06.8 ⟨1⟩3. Apply ⟨2⟩1 and step 4. A common overfield compares any
> two choices of $l$ and either route in a tower by the difference
> formula and injectivity under extension.
>
> **⟨2⟩3.** A forward graph sends differences $[x-x']$ to
> $[f(x)-f(x')]$, and the $q$-power graph gives Frobenius on
> the Jacobian.
>
> **Proof.** The graph is a section over $C$, so its restriction to
> a source fibre is the target point of length one, including for
> inseparable $f$. The $q$-power sends these geometric differences
> to their $q$-conjugates, the action of the $k$-Frobenius
> endomorphism on the representing variety by the natural Picard
> description in J. Use step 2 / ⟨2⟩1.
>
> **⟨2⟩QED.** Faithful extension and the integral formula compare
> the original arrows, both extension orders and all composites.

**⟨1⟩6.** The adjoint rule is the one induced by the two polarizations.

**Proof.** Work over $l$ as in step 5 and take positive genera.
Use $B_C=(1\times\lambda_C)^*\mathcal P_C$ on $J_C^2$, and similarly
on $J_D^2$. By J, Summary 6.11, the line for $u$ in step 2 is
$(u j_C\times j_D)^*B_D^{-1}$, using symmetry of $B_D$.
Put $v=\lambda_C^{-1}u^\vee\lambda_D$. The defining identity for the
dual homomorphism in J, Abelian Varieties §11, pulled back by
$1\times\lambda_D$, gives
$$
        (u\times1)^*B_D\simeq(1\times v)^*B_C .
$$
Invert both sides and pull back by $j_C\times j_D$. Exchange the two
ports and use symmetry of $B_C$. The result is the normalized line
for $v$. Thus transpose gives precisely $v$, with no residual minus
sign. The canonical polarization is invariant under changing the Abel
point by J. Descend by step 5 and conjugate scalar coefficients on the
dagger. For zero genus on either side both arrow spaces vanish.

**⟨1⟩7.** The generic-pair criterion detects zero on the middle wire.

**Proof.** Let $K=k(C\times C)$. A finite extension introducing
basepoints extends the integral source and its function field, since
$C\times C$ is geometrically integral. Triviality of a line after
this extension implies triviality before it: the dimensions of sections
of the line and its inverse commute with that extension by D.
A line and its inverse with nonzero sections are trivial by D,
Varieties Lemma 44.14.

> **⟨2⟩1.** If the generic ratio is trivial then $u_L=0$.
>
> **Proof.** With either genus zero the conclusion already holds by
> steps 1 and 3. For positive genera over the pointed extension the morphism
> $(x,x')\mapsto u_L(j_C(x)-j_C(x'))$ is represented by that
> family of ratios modulo parameter lines, by step 1 and J. It agrees
> with zero at the generic point. Its equalizer with zero is closed
> and the source is integral, so it is zero everywhere. Use the
> generating differences of step 2.
>
> **⟨2⟩2.** If the middle image vanishes then the generic ratio is
> trivial.
>
> **Proof.** Steps 4–5 make $u_L$ zero after tensoring. Actual
> abelian Hom is torsion-free by J, Theorem 12.5 of Abelian Varieties,
> so $u_L=0$ integrally. Step 2 / ⟨2⟩3 makes the ratio trivial
> over the pointed extension. If one genus vanishes, use step 3 on
> the geometric points and the representing pointed family in J,
> Theorem 1.2, to see that this map to $J_D$ is identically zero.
> Its normalized line is trivial by the same theorem. Descend
> triviality by the section argument.
>
> **⟨2⟩QED.** These implications prove the criterion. For a finite
> sum with coefficients in $R$, choose a basis for their rational
> span and expand. Linear independence of that basis says each
> rational vector coefficient must vanish. Clear denominators in
> each and combine line classes by tensor product and inverse.

**⟨1⟩QED.** Steps 1–5 construct the covariant comparison on all
arrows with its inverse, base change and composition. Step 6 proves
the dagger identity. Step 7 gives the open test for the zero class.

## Adapter and diagnostics

The inverse to $\Theta$ in the proof may depend on the comparison
Jacobian. It certifies the image. It is not the generating algorithm
for the source. When an unpointed comparison needs a representative,
average the finite-field transfer of a pointed lift by the factor
$1/[l:k]$ as in P06.8 ⟨1⟩3.

A constant graph sends every difference to zero. A separable or
inseparable nonconstant graph must be tested with its scheme
multiplicities in the reversed action. Checking only its effect on
rational base-field points could miss the entire homomorphism.
The exact generic test remains useful even over a field with no
rational point on either curve. A finite implementation on composite
interfaces is a separate step.
