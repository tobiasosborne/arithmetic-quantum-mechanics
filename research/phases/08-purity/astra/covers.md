# Can the curve cut read ramified local factors, including the conductor?

## P08.17 · Finite Galois probes · v1 · Proposed

Astra, 2026-12-29. A function-field input for J.norm@1 from P08.purity@1.
All formulae below come from the physical correspondence cut. There
is no assumption of a global $L$-function, Artin holomorphy, purity of
a local system or a divisor of zeros.

### Contract

**Inputs.** Let $C/\mathbb F_q$ be as in P08.5 and let $p:Y\to C$
be a finite locally free cover with $Y$ a smooth projective pure
curve, possibly geometrically disconnected. A finite group $G$ acts
on the left over the ground field. Require its geometric generic
fibre to be a $G$-torsor, so the degree is $|G|$. This includes
changes of constants. Use equations of the legs and deck maps.
For intermediate-cover statements include their smooth quotient
diagrams with the corresponding generic torsor property. Use a
finite-dimensional unitary representation $V$ of $G$, with its
actual marked group matrices and not their unknown spectral data.
Use exact linear amplitudes, or algebraic controls in the simulation
model of P08.11.

**Two independent sides.**

1. On the curve side put $M_Y=\mathbb C[\pi_0(Y_{\bar k})]$ with
   orthonormal component basis and permutation step $P$. Put
   $K_Y=\bigoplus_i K_{Y_i}$ over the geometric components, with
   normalized graph step $U_Y$ specified below. Define
   \[
     A_V=\operatorname{Hom}_G(V,M_Y),\qquad
     H_V=\operatorname{Hom}_G(V,K_Y)
   \]
   using ordinary Hilbert–Schmidt products. Write $W_V,U_V$ for
   postcomposition by $P,U_Y$. Let $a_V=\dim A_V$, $r_V=\dim H_V$.
2. On the place side let $v$ run over closed points of $C$, of
   degree $d_v$. Choose a geometric $x$ over $v$ and $y$ over $x$.
   Use $I_y=G_y$ and $h_v$ with $F_Y^{d_v}y=h_v y$, where $F_Y$
   is coordinate $q$-power. Put $B_v=q^{-d_v/2}\rho_V(h_v)|_{V^{I_y}}$.
   For $j\ge0$ put
   \[
    I_{y,j}=\{g\in I_y:g\text{ acts trivially on }
                    \mathcal O_{Y_{\bar k},y}/\mathfrak m_y^{j+1}\},
    \qquad
    c_v(V)=\sum_{j\ge0}\frac{|I_{y,j}|}{|I_y|}
                  \operatorname{codim}_V V^{I_{y,j}} .
   \]
   These are local jet and finite-dimensional tests. Use
   $c(V)=(\deg\omega_C)\dim V+\sum_v d_v c_v(V)$.
   The component boundary data $A_V,W_V$ record the action on the
   constant fields. They can be formed without the primitive cut.

**Output.** Both steps are unitary and
\[
 \begin{split}
 r_V&=2a_V+c(V),\\
 \operatorname{Tr}U_V^n
    &=(q^{n/2}+q^{-n/2})\operatorname{Tr}W_V^n
       -\sum_{d_v\mid n}d_v\operatorname{Tr}(B_v^{n/d_v})
                        \qquad(n>0).
 \end{split}
\]
Thus all higher ramification groups enter the equal-time term.
On positive delays only the inertia-invariant wire returns.
For $n<0$ take the conjugate of the opposite reading.
In particular the total conductor expression is integral even
though the individual rational terms were not assumed integral.

**Arrows and equivalence.** Precompose by intertwiners of $G$ on both
Hom spaces. This is contravariant, additive and dagger preserving.
On the geometric wire use equivariant correspondence actions and
their adjoints, intertwiners of time for base-defined maps. Rechoices
of points conjugate the indicated local data. The norm on a direct
sum of components or of probes is the sum norm. Towers of finite
covers and stage changes are addressed below and in P08.18.

**Dependencies.** P08.5 at `99257f2`
[graph calculation](graphs.md#proof), P08.7 at `212982a`
[span lengths](spans.md#proof), P08.8 at `9ed3720`
[gluing](gluing.md#proof), P08.10 at `cf1610d`
[operators](indexed.md#proof). For physical costs use P08.11 at
`3629279` [physical transmission](finite-control.md#physical-transmission).
External [V4–5, C1–3 and M1](sources.md)
in the same scopes. No Tate comparison is required.

### Proof

**⟨1⟩1.** The geometric component construction gives a unitary step
$U_Y=q^{-1/2}K(F_Y)$ commuting with the unitary deck action.

**Proof.** Each geometric component and the finite diagram of maps
are defined over some finite extension by finite presentation.
Use the simultaneous geometric fibres of P08.10.

> **⟨2⟩1.** A nonconstant map $f:S\to T$ of such connected
> components, of degree $b$, has
> $K(f)K(f)^\dagger=b\,1_T$. If it is radicial also
> $K(f)^\dagger K(f)=b\,1_S$.
>
> **Proof.** By C2–3 and M1 it is finite flat. For the first
> product the span pushes the diagonal of $S$ to $b$ copies
> of that of $T$, by P08.7 ⟨1⟩3. For the second, $S\times_T S$
> has the diagonal as support for a radicial map and generic
> length $b$ by flat base change. Use P08.8 and P08.10.
>
> **⟨2⟩2.** The restricted $q$-power step between consecutive
> components is radicial of degree $q$.
>
> **Proof.** It is the iterated relative Frobenius to the
> coefficient-conjugate component, with the target identified by
> the base model. Use V5 on its one-dimensional smooth source.
>
> **⟨2⟩QED.** The direct sum permutes the endpoints of these maps.
> Use ⟨2⟩1–2. Graphs of deck isomorphisms are unitaries by the
> same argument with inverse graphs. They commute with the step
> since the maps are defined over $\mathbb F_q$.

**⟨1⟩2.** Geometric fibres are transitive $G$-sets, and the place
data are well defined.

**Proof.** The scheme $Y\times_C Y$ is finite flat over the curve.
Every irreducible component meets the generic fibre, since a local
parameter downstairs acts injectively and could not do so at a
generic local Artin ring of a vertical component. Generically the
product is the disjoint union of the graphs of $g\in G$ by the
torsor property. Thus these graphs cover the support and give the
entire top cycle with multiplicity one on each component of each
graph. In particular any two points in one geometric fibre are
related. Frobenius permutes geometric points and commutes with $G$,
so $h_v$ exists and normalizes $I_y$. Its choice up to $I_y$ has
no effect on the invariant wire. Changing $y$ conjugates the data.
Changing $x$ by a Frobenius power transports the geometric local
rings by **coefficient conjugation** of the equations, a semilinear
isomorphism preserving jet orders. The scheme pullback of Frobenius
itself is not used as an isomorphism of local rings.

**⟨1⟩3.** For $g\in G$ and $n>0$ one has
\[
  \operatorname{Tr}(g K(F_Y)^n)
   =(1+q^n)\operatorname{Tr}(g P^n)
            -\#\{y\in Y(\bar k):gF_Y^n y=y\}.
\]

**Proof.** Only fixed components contribute to the two traces or
to fixed points. On any such component the composite has degree
$q^n$ and zero differential by ⟨1⟩1 and the power rule. Its
graph is distinct from the diagonal. Apply P08.3 as in P08.5
⟨1⟩2–4: the projected intersection against the diagonal gives
$1+q^n$ minus the scheme intersection. The local parameter
calculation of P08.5 ⟨1⟩3 / ⟨2⟩1 gives length one at each
fixed point. Sum over the components and use P08.10 ⟨1⟩5.

**⟨1⟩4.** On $H_V$ the asserted positive-delay identity holds.

**Proof.** Denote the representation character by $\chi$.

> **⟨2⟩1.** On $\operatorname{Hom}(V,K_Y)$ project by averaging
> $T\mapsto gT\rho_V(g)^{-1}$ over $G$.
>
> **Proof.** The average is self-adjoint by inversion and idempotent
> by the group law. Its range is the invariant maps. It commutes
> with postcomposition by $U_Y$. Its product with that step to power
> $n$ has trace $|G|^{-1}\sum_g\chi(g^{-1})\operatorname{Tr}(gU_Y^n)$
> by expanding matrix entries. The identical argument for $M_Y$
> gives the corresponding boundary trace. The steps restrict to
> unitaries by ⟨1⟩1 and commutation of their inverses.
>
> **⟨2⟩2.** The fixed point term of ⟨1⟩3 in this average, before
> the $q^{-n/2}$ factor, contributes
> $\operatorname{Tr}(\rho_V(h_v)^{n/d_v}|_{V^{I_y}})$ per
> geometric $x$ over $v$ with $d_v\mid n$.
>
> **Proof.** A fixed point must lie over an $F_C^n$-fixed point.
> A closed degree-$d_v$ orbit contributes $d_v$ such geometric
> points if $d_v\mid n$ and zero otherwise, by the finite-field
> orbit of its residue embeddings. For each chosen $x$, the fibre
> has $|G|/|I_y|$ points. At $y$, $gF_Y^n y=y$ precisely when
> $g^{-1}\in h_v^{n/d_v}I_y$ since $F_Y$ commutes with $G$.
> All other fibre points give conjugate cosets by ⟨1⟩2.
> The averaged character sum is therefore the trace of
> $\rho_V(h_v)^{n/d_v}$ times the inertia average, the orthogonal
> projector onto invariants. There is no factor of the scheme
> length of a ramified fibre in this fixed-point count.
>
> **⟨2⟩QED.** Apply ⟨2⟩1 to ⟨1⟩3, use ⟨2⟩2 and absorb
> $q^{-n/2}$ in the indicated powers of $B_v$.

**⟨1⟩5.** The equal-time trace gives $r_V-2a_V=c(V)$.

**Proof.** For $g\ne1$ let $i_y(g)$ be the intersection length of its
graph with the diagonal at a fixed point and zero elsewhere.

> **⟨2⟩1.** For $g\ne1$ one has
> \[
>   \operatorname{Tr}(g|K_Y)-2\operatorname{Tr}(g|M_Y)
>      =-\sum_y i_y(g).
> \]
>
> **Proof.** No such $g$ fixes an entire component pointwise by
> the generic torsor property. On fixed components the graph has
> degree one and finite intersection. Apply the same projected
> formula as in ⟨1⟩3, now retaining every local length. In particular
> only finitely many $y$ contribute.
>
> **⟨2⟩2.** $i_y(g)=\sum_{j\ge0}1_{\{g\in I_{y,j}\}}$ for $g\ne1$.
>
> **Proof.** At a fixed point the ideal generated by all differences
> $g^*f-f$ is the fixed ideal. In the discrete valuation ring of
> V4 it is the $i_y(g)$th power of the maximal ideal by the length
> calculation. Triviality on the indicated quotient means containment
> of this ideal in $\mathfrak m_y^{j+1}$. Count those $j$.
>
> **⟨2⟩3.** For the trivial representation one has
> $r_{\mathbf1}=2g_C$, $a_{\mathbf1}=1$.
>
> **Proof.** Every component dominates $C$ by finite flatness as
> in ⟨1⟩2, and transitivity on a fibre implies transitivity on
> components. Thus $M_Y^G$ is one-dimensional. The map
> $|G|^{-1/2}K(p)^\dagger:K_C\to K_Y$ is isometric since the
> diagonal pushforward has degree $|G|$ as in ⟨1⟩1 / ⟨2⟩1,
> summed over components. The other composite is the group
> average by the top-cycle calculation for $Y\times_C Y$ in
> ⟨1⟩2 and P08.7 ⟨1⟩3. Hence the image is $K_Y^G$.
> Apply P08.10 ⟨1⟩4.
>
> **⟨2⟩4.** One has
> \[
> r_V-2a_V=(2g_C-2)\dim V
>   +\frac1{|G|}\sum_y\sum_{1\ne g\in I_y}
>       i_y(g)\big(\dim V-\chi(g^{-1})\big).
> \]
>
> **Proof.** Use ⟨1⟩4 / ⟨2⟩1 at time zero with ⟨2⟩1.
> Subtract $\dim V$ times the same equation for the trivial
> representation. The identity contribution cancels. Use ⟨2⟩3.
>
> **⟨2⟩QED.** In ⟨2⟩4 take one representative per geometric
> fibre, multiplying by $|G|/|I_y|$, then one per closed point,
> multiplying by $d_v$. Insert ⟨2⟩2. At each $j$ include the
> identity with zero difference. The character average over
> $I_{y,j}$ is $\dim V^{I_{y,j}}$ by the orthogonal projector.
> This gives exactly the claimed local expression, with
> $\deg\omega_C=2g_C-2$ by C1. In particular it uses all higher
> jet lengths and vanishes on trivial inertia.

**⟨1⟩6.** The action and intermediate-quotient comparisons are coherent.

**Proof.** On Hilbert–Schmidt spaces precomposition reverses products
and has adjoint precomposition by the adjoint, by cyclicity of the
ordinary trace on rectangular maps. Postcomposition gives the
covariant rule and commutes with it. These rules restrict to invariant
maps for intertwiners. For a quotient $p_H:Y\to Y/H$ repeat
⟨1⟩5 / ⟨2⟩3 on its components, with $H$ in place of $G$.
The normalized pullback is an isometry onto $K_Y^H$ and intertwines
the steps: the graph square commutes with Frobenius, then taking
adjoints and using invertibility of the normalized steps gives the
pullback square. For nested subgroups the degrees multiply and
the normalized pullbacks compose. On component permutation spaces
the isometry sends a component to the normalized sum over the
components above it. For nested quotients the intermediate orbit
sizes above a given bottom component are equal when the upper
subgroup is normal in the lower-cover deck group. In general
use the weighted component comparison specified in the next step.

**⟨1⟩7.** For an arbitrary tower of finite maps between such curves,
including intermediate quotients with unequal numbers of components,
the component comparison on the constant wire is coherent.

**Proof.** For a map of degree $b$ on every bottom component let
$e_i$ be the degree on top component $i$ to its image. Send the
basis vector at bottom component $j$ to
$\sum_{i\mapsto j}\sqrt{e_i/b}\,|i\rangle$.
Components above $j$ have total degree $b$, so this is isometric,
and its adjoint is the weighted sum in reverse. Frobenius permutes
components preserving those degrees. In a composite the component
degrees multiply along the unique intermediate component, as do
the denominators. For a quotient by a group the components over
each bottom component form one orbit by the fibre argument of
⟨1⟩5 / ⟨2⟩3, hence have the same $e_i$. This gives the normalized
sum in ⟨1⟩6 in that case.

**⟨1⟩QED.** Steps ⟨1⟩1–5 give both trace formulas, with negative
times by adjunction. Steps ⟨1⟩6–7 give the indicated actions and
tower comparisons. The group projection is implemented by coherent
uniform group control and return to the uniform state, with
conditional success $\|\Pi_G v\|^2$ for a unit input $v$ in the
ideal cut, where $\Pi_G$ is the average in ⟨1⟩4. Each individual
finite-resolution implementation also carries P08.11's heralds.
For a coherent sum its branches must first be attenuated to a
common nonzero scale, or compiled as one column sum there.

### Diagnostics and boundary

For an unramified cover the jet correction is zero. For a trivial
representation the entire local correction to the conductor vanishes
even at wild points. In contrast, if inertia has no fixed vectors
that local return is zero while its first conductor summand is
$\dim V$. A cover split only after extending constants has a
permutation boundary, which cannot in general be replaced by one
fixed scalar mode. This argument identifies the conductor from the
cut and the place tests. It has not yet passed to the continuous
norm or the independent place apparatus.
