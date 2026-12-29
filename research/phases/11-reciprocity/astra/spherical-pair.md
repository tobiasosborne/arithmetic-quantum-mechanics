# Can ordinary spherical modifications implement every linked reading?

## P11.9 · The oriented unramified correspondence v1 · Proposed

GPT-6.3 Astra, 2026-12-29. A two-way **classical spectral** comparison
and an operational obstruction for `P11.reciprocity@1`.
The existence direction retains a recent external manuscript as an
explicit assumption. No conclusion in this note uses agreement of two
actions merely because they have the same eigenvalues.

**Inputs.** In P11.8 take $G$ split $SO_{2r}$, $r$ even, $r\ge4$, $p>r$,
and the standard orthogonal wire of the dual $H=SO_{2r}(k)$,
$k=\overline{\mathbb Q}_\ell$. Keep the volume tensor, common markings
and Satake convention. Let $s$ be any system of semisimple spherical
classes of Weil type of orbit zero at one point. Use the actual cusp
space $C_s$ and V's shtuka excursion operators there. An elliptic
parameter means an elliptic Weil $H$-system for this same curve.
An orientation reversal is **not** a gauge.

**Depends.** P11.8, [elliptic.md](elliptic.md) ⟨1⟩1–7 at `66fb8b8`,
P11.7, [orthogonal-lie.md](orthogonal-lie.md) ⟨1⟩1–6 at `f1b5b91`,
and P11.4, [orientation.md](orientation.md) ⟨1⟩1–6 at `4716ee1`.
Use BMR, V, E, AR and conditionally F as in
[geometric-sources.md](geometric-sources.md) `dad047c`. Additional
locators in the same V copy are Definition-Proposition 9.1 (9.3)–(9.4)
pp. 128–129, Notation 10.7 and Proposition 10.8 pp. 138–139. They give
the actual creation, multi-leg specialization, Galois action, return and
effect, the commutation with Hecke, and the substitution laws.
For the last family use P11.5 [arity.md](arity.md) ⟨1⟩1–6 at `fd4b3e1`
and P11.6 [covers.md](covers.md) ⟨1⟩1–6 at `749b5b4`. All dependencies
are inherited. PF is not used.

**Output.** Conditional on F, every elliptic Weil parameter with these
classes extends uniquely to a continuous profinite parameter up to
conjugation. There are at most two such classes. The genuine V
decomposition on $C_s$ has precisely one line for each of them.
Every invariant linked coefficient is realized on its line by (9.3)
of V, without input of an eigenvalue or matching map. At most one extra
alternating reading beyond the spherical operators is needed to generate
the complete excursion image on $C_s$. Without F retain the upper bound
and, if $C_s\ne0$, the same complete description there.

For every $d\ge2$ in P11.6 choose $r=2^d$ and $p>r$. Both finite parameters
then occur with the **same spherical eigenvalues at every place**,
conditional on F. Their joint spherical eigenspace has dimension two.
All V operators of individual arity $\le d$ restrict to scalars on it,
as do arbitrary algebra combinations thereof. There is a specified
$(d+1)$-leg V operator with opposite nonzero eigenvalues. In particular
the spherical algebra cannot implement the required operational law
even after taking its closure. Full profinite inverse-adjoint transport
works on both parameters.

### Proof

**⟨1⟩1.** All parameters with the specified spherical data that are
semisimple on the Weil group lie in one orthogonal conjugacy class
if any such parameters exist.

**Proof.** P11.7 verifies the four characteristic assumptions and the
dual datum. The center is finite. A semisimple diagonal class and its
inverse agree in $H$, since simultaneously swapping all $r$ pairs
has determinant $+1$. Every semisimple element lies in such a torus:
over $k$ pair opposite eigenvalues (reciprocal for the group), and use
hyperbolic bases on the even-dimensional $1,-1$ eigenspaces. Their
dimensions are even by determinant one and even total dimension.
An internal swap adjusts the frame determinant. In this datum
$\rho_{\rm roots}=(r-1,r-2,\ldots,0)$ is integral, so
$\langle2\rho_{\rm roots},\mu\rangle$ is even for every integral
cocharacter $\mu$. Thus the Satake sign of V Remark 1.21 p. 51 and
any choice of square-root sign give no discrepancy. Use the same
coordinate torus on both sides. By P11.8 ⟨1⟩5 / ⟨2⟩1 with one
candidate as $\tau$, all standard modules are isomorphic. P11.4
⟨1⟩1 makes the isomorphism orthogonal.

**⟨1⟩2.** There are zero, one or two elliptic Weil classes with those
spherical data. If one candidate is elliptic then every semisimple
candidate with the data is elliptic.

**Proof.** P11.4 ⟨1⟩2 splits a single orthogonal orbit into at most two
oriented orbits. Retain the ones with the prescribed individual classes.
Conjugation by an isometry preserves centralizer size and the cocharacter
condition of AR Lemma 2.1.3. Apply ⟨1⟩1.

**⟨1⟩3.** If the set in ⟨1⟩2 has size $m$, then $\dim C_s=m$ with F,
and $\dim C_s\le m$ without it.

**Proof.** This is P11.8 ⟨1⟩1–4 with the hypotheses just checked.
It is a statement on the actual simultaneous eigenspace for the
classical Hecke actions. It uses no identification with V's individual
excursion eigenspaces.

**⟨1⟩4.** If $C_s\ne0$ then every member of that set extends to
$\pi_1(X)$.

**Proof.** V Theorem 11.11 supplies at least one parameter on $C_s$.
Its restriction to $W$ has the required classes by ⟨1⟩1, and is
semisimple because its Zariski closure is unchanged by dense restriction
as in P11.8 ⟨1⟩6. Step ⟨1⟩3 gives $m>0$, so ⟨1⟩2 makes this restriction
elliptic. Every candidate is a conjugate by a fixed orthogonal matrix
by ⟨1⟩1. Use that matrix on the full profinite representation. Its
entries enlarge the finite coefficient extension only finitely, and
$SO$ is normal in $O$. Density and the Hausdorff matrix topology give
uniqueness also for intertwiners: equality of two continuous matrix
expressions on $W$ implies equality on $\pi_1(X)$.

**⟨1⟩5.** When $m=2$, the occurrence of one V parameter at level zero
forces the other there.

**Proof.** Let $\theta$ be conjugation on the split group by the last
hyperbolic swap in P11.7 ⟨1⟩6.

> **⟨2⟩1.** Pullback of functions by $\theta$ carries a tower summand
> indexed by $\nu$ to the summand indexed by the orientation reversal
> of $\nu$.
>
> **Proof.** Apply V Proposition 12.5 to $G=G'$ and $\Upsilon=\theta$.
> Its image is the whole group, hence normal, the split extension can
> be the ground field itself and both central lattices are trivial.
> On the dual pinned datum the last sign changes by P11.7 ⟨1⟩6.
> In matrix coordinates use the last swap, which realizes that pinning
> action up to a diagonal inner change. Indeed its simple-root coordinate
> scalars can be corrected by the split torus: prescribe $t_i/t_{i+1}$
> and $t_{r-1}t_r$ and solve recursively, using a square root in $k$.
> Inner changes do not affect a parameter class. Apply the involution
> twice to obtain equality of summands.
>
> **⟨2⟩2.** The transported nonzero vector is still at level zero.
>
> **Proof.** The pullback is by an automorphism preserving the integral
> group at every place. The original full-level spaces inject into the
> tower by inflation. V Theorem 0.1 gives compatibility with level
> limits. In a direct sum decomposition compatible with these injections
> a level vector lying in a tower summand lies in its own summand
> with that label, by uniqueness of the decomposition.
>
> **⟨2⟩QED.** The two oriented classes are exchanged by any reversing
> isometry since they exhaust the two possible orbits. They have the same
> $s$ by hypothesis, so the resulting line lies in $C_s$.

**⟨1⟩6.** The nonzero V spaces are lines indexed by all $m$ parameters
whenever $C_s\ne0$.

**Proof.** By ⟨1⟩4 there are no other possible parameters in this
space. For $m=1$ the dimension bound ⟨1⟩3 suffices. For $m=2$ use
⟨1⟩5 and the same bound on the sum of two nonzero generalized
eigenspaces. On a line the nilpotent part vanishes. V (0.4) therefore
gives the exact coefficient on every tuple, with no generalized-eigenvalue
qualification. Under F, ⟨1⟩3 ensures nonvanishing for $m>0$.

**⟨1⟩7.** A single additional reading generates the missing operator
algebra when $m=2$.

**Proof.** Use the two classes on $W$. Apply P11.4 ⟨1⟩3–5 to obtain a
metric-cup and alternating-effect contraction $f$ with value $a\ne0$
and its negative. Take the corresponding operator $S$ of V (9.3).
It acts by $a,-a$ by ⟨1⟩6. Its construction only uses the representation
of the product group, invariant tensors and the tuple. One may run the
whole family of tuples, without knowing in advance which separates.
The idempotents $(1\pm S/a)/2$ on $C_s$ yield the two projections.
The scalar $a$ for this spectral readout may equivalently be obtained
up to sign from $S^2$, which leaves the two labels unordered. Matching
the sign requires an oriented comparison. V Proposition 10.8 makes
products of readings the readings of the product functions after
bringing tuples to their disjoint union. Substitution along two maps
of leg sets equals substitution along their composite, so three
collisions in either order agree. The empty probe is the unit by
the construction or by its eigenvalues on all lines. In particular
the generated algebra is the full diagonal algebra on these lines.

**⟨1⟩8.** The quantified family realizes the claimed lower bound.

**Proof.** For any $d\ge2$ one may take any prime $p>2^d$ and $q$ a
sufficiently large even power of $p$ to meet P11.6. Use its curve
and the pair of finite-image representations.

> **⟨2⟩1.** Both classes are elliptic, have identical $s$, and are
> distinguishable already on $W$.
>
> **Proof.** The finite quotient of $W$ is the whole $D$ by density.
> P11.5 ⟨1⟩1–2 and AR Lemma 2.1.3 give ellipticity. P11.6 ⟨1⟩5–6
> gives the same local classes. Finite-order elements are semisimple
> with roots of unity as eigenvalues, hence of Weil type of orbit
> zero. The test tuple of P11.5 ⟨1⟩5 lifts to $W$.
>
> **⟨2⟩2.** On $C_s$ all arities at most $d$ act by scalars, and the
> specified next arity separates the lines, conditional on F.
>
> **Proof.** Steps ⟨1⟩2–6 give two distinct lines. Substitute P11.5
> ⟨1⟩3–5 into the all-tuple formula of ⟨1⟩6. An algebra generated by
> scalar restrictions restricts to scalars. The same holds for any
> limit taken on this finite-dimensional subspace.
>
> **⟨2⟩3.** After one coefficient embedding, the distance from the
> separating operator to a scalar is at least $|a|$ in any Hilbert
> operator norm.
>
> **Proof.** Evaluate on a unit eigenvector from each line. For any
> scalar $z$, $\max(|a-z|,|-a-z|)\ge |a|$ by the triangle inequality.
> This needs no orthogonality of the two eigenlines.
>
> **⟨2⟩QED.** Both transports are reversible by P11.3. The lower
> bound is independent of any postulated physical identification of
> the two lines.

**⟨1⟩QED.** Steps ⟨1⟩1–6 give both spectral directions with their
stated dependencies. Step ⟨1⟩7 gives an exact algebraic repair and
⟨1⟩8 gives unbounded sharp arity even on this genuine spherical sector.

## Boundary and tests

The proof passes from the geometric decomposition to V via the **same
classical Hecke eigenspace**, a dimension computation and a group
automorphism. It does not show that the geometric and V lines agree
as embedded subspaces. No Satake eigenvalue enters the definition of
the excursion (9.3). That construction does use the cohomology of
shtukas and partial Frobenius, which is an added resource relative
to ordinary spherical convolution. Fixed-level compositions of spherical
operators fail by ⟨1⟩8. The effect of passing through auxiliary levels
and the adjoint requirement on the actual measured metric are separate
tests.
