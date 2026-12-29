# Do local gluing and the open norm commute with passage through a subcover?

## P08.19 · Induction and inflation with wild ramification · v1 · Incomplete and unreviewed

**Stopped 2026-12-29 17:32 UTC.** Unchecked working draft. No step is cleared for use. The written QED lines are part of the unfinished draft.

Astra, 2026-12-29. A tower comparison for finite monodromy in J.norm@1.
It compares the individual local wires and lengths as well as the
global clocks.

**Inputs.** Use P08.17 at `d3a76e3`
[cover theorem](covers.md#proof) and P08.18 at `6307830`
[periodic norm](periodic.md#proof) steps ⟨1⟩1–7, including their
hypotheses and the valuation convention of V4. Let $H\le G$,
$X=Y/H$, with the indicated smooth finite quotient diagrams.
Use a common finite constant field of size $q$ and its geometric
points, and a unitary $H$-module $V$. Write
$\mathcal H_G(B)=\operatorname{Hom}_G(B,K_Y)$ and
$\mathcal M_G(B)=\operatorname{Hom}_G(B,M_Y)$, and analogously for
$H$. Superscripts on conductor symbols distinguish the group used.

**Output.** For $B=\operatorname{Ind}_H^G V$ there are natural
time-unitary isometries of $\mathcal H_G(B),\mathcal M_G(B)$ onto
$\mathcal H_H(V),\mathcal M_H(V)$. Place $v$ gives precisely the
cyclic returns of the places $w$ of $X$ above it. With
$f_{w/v}=d_w/d_v$, one has
\[
 c_v^G(B)=\sum_{w\mid v} f_{w/v}
       \big(c_w^H(V)+(\dim V)\delta_{w/v}\big),
\]
where $\delta_{w/v}$ is the order of the derivative of a base
uniformizer in a uniformizer upstairs, on the geometric $X$ at $w$.
For $N\triangleleft G$ and a representation of $G/N$, inflation
preserves the place returns **and each** conductor term under
$Y\to Y/N$. The same comparisons act on P08.18 tests. No imported
conductor induction or quotient-numbering rule is needed.

**Conventions.** Use induced functions $\varphi:G\to V$ satisfying
$\varphi(ag)=\rho(a)\varphi(g)$ for $a\in H$, with norm squared
summed over left cosets $H\backslash G$. The $G$ action is
$(b\varphi)(g)=\varphi(gb)$. This agrees with the left deck action
of P08.17. Diagrams with several subgroup levels use the canonical
identifications of induced functions. The choice of orbit representatives
and parameters is immaterial up to the stated isometries.

### Proof

**⟨1⟩1.** P08.17 and P08.18 apply when the base of a quotient diagram
is geometrically disconnected, with $\deg\omega$ the sum of geometric
component degrees.

**Proof.** The top-cycle and transitivity arguments of P08.17
⟨1⟩2 apply above each component. The traces in its ⟨1⟩3 count
only fixed components. In ⟨1⟩5 / ⟨2⟩3 replace $1$ by the number
of base components and $2g_C$ by twice the sum of their genera.
The normalized pullback still identifies the two invariant spaces
by the same fibre square. Their dimension difference is the sum
of $2g_i-2$ by C1 used there. All positive-delay comparisons
use the same finite-field orbit lengths. P08.18 ⟨1⟩1–7 use only
these formulas, unitarity and the length $L=\log q$.

**⟨1⟩2.** For either unitary $G$-wire $E=K_Y,M_Y$ the induction
identification is
\[
   S\longmapsto [G:H]^{1/2}S j,\qquad
   j(v)\text{ supported on }H,\quad j(v)(a)=\rho(a)v .
\]

**Proof.** The map $j$ is an isometric $H$-intertwiner.
Translates $b j(V)$ for representatives $bH$ give orthogonal
copies supported on $Hb^{-1}$ and exhaust the induced space.
An equivariant $S$ has equal Hilbert–Schmidt norms on these copies
since $b$ acts unitarily. This proves the factor. The inverse takes
$T\in\operatorname{Hom}_H(V,E)$ to
$b j(v)\mapsto [G:H]^{-1/2} b T(v)$, independent of the lift
by $H$-equivariance. Precomposition on probes and postcomposition
on $E$ commute with this formula, including time and all corresponding
adjoints. On restricting through two subgroup steps the identity-coset
injections compose and the square-root indices multiply.

**⟨1⟩3.** At a place $v$, fix $y$ as in P08.17 and write $I=I_y$,
$h=h_v$. The induced inertia wire is an orthogonal sum over
$H\backslash G/I$.

**Proof.** Inertia-invariant functions are constant on the right
$I$-cosets.

> **⟨2⟩1.** Evaluation on $HgI$ gives the normalized coordinate
> $\sqrt{[I:J_g]}\varphi(g)$ in $V^{H_g}$, where
> $J_g=I\cap g^{-1}Hg$ and $H_g=gJ_gg^{-1}$.
>
> **Proof.** The support contains $[I:J_g]$ left cosets.
> Equivariance forces $\varphi(g)$ to be fixed by $H_g$, and
> that condition is exactly what makes extending a value to the
> double coset well defined. Norms on its left cosets coincide.
>
> **⟨2⟩2.** The orbits of $HgI\mapsto HghI$ correspond to
> $w\mid v$ with length $f_{w/v}$.
>
> **Proof.** Identify the geometric fibre over the chosen base
> point with $G/I$ by $gI\mapsto gy$. By P08.17 ⟨1⟩2 applied
> to $H$, its quotient points are the indicated double cosets.
> $F^{d_v}$ sends $gy$ to $ghy$. Closing after $f$ such steps
> is closing a degree $f d_v$ orbit.
>
> **⟨2⟩3.** On an orbit of length $f$, the return on the selected
> block is $q^{-fd_v/2}\rho(a)|_{V^{H_g}}$ with
> $g h^f=a g i$ for $a\in H$, $i\in I$.
>
> **Proof.** $h$ normalizes $I$ so the weights in ⟨2⟩1 agree
> along the orbit, as do the subgroups $H_{gh^j}$. With these
> successive representatives, translation shifts the evaluation
> coordinates. On closing, $\varphi(gh^f)=\rho(a)\varphi(g)$.
> This $a$ is exactly the lift of $F^{d_w}$ at $gy$, and $H_g$
> its inertia. Include the factor $q^{-d_v/2}$ at every step.
>
> **⟨2⟩QED.** Thus the trace at repetition $n$ on this orbit
> is zero unless $f\mid n$, when it is $f$ times the downstairs
> block trace at $n/f$ for $w$. The length coefficient
> $d_v f=d_w$ gives precisely the local summands of P08.18.

**⟨1⟩4.** For each chosen geometric branch $y$ and a parameter $t$
there, if $u$ is a parameter on the geometric base at $p(y)$, then
\[
       \operatorname{ord}_t(du/dt)=\sum_{1\ne b\in I} i_y(b),
       \qquad
       i_y(b)=\operatorname{ord}_t(b^*t-t).
\]

**Proof.** Work in the completed local rings with the algebraic
closure as constant field. At a smooth point the discrete valuation
ring has a parameter and that residue field by V4. Successively
subtracting residues and dividing by the parameter identifies its
completion with the formal power series ring, preserving all finite
jets and orders. In the following argument use the group of pullback
automorphisms of the parameter ring. Reversing the multiplication
convention permutes the same set of transforms.

> **⟨2⟩1.** The base parameter has order $e=|I|$ and the completed
> ring upstairs is free of rank $e$ over the completed base.
>
> **Proof.** The geometric fibre is transitive with $|G|/e$
> points by P08.17 ⟨1⟩2. The local lengths are equal by the
> group action and sum to $|G|$ by flatness. This gives
> $\operatorname{ord}_t u=e$. The monomials $1,t,\ldots,t^{e-1}$
> are a basis over $\bar k[[u]]$: successive subtraction of a
> scalar multiple of $u^a t^b$ for each leading order $ea+b$,
> $0\le b<e$, gives a convergent expansion. Distinct leading
> orders give uniqueness.
>
> **⟨2⟩2.** The invariant subring for $I$ is $\bar k[[u]]$,
> and $u$ may be replaced by $\prod_{b\in I} b^*t$.
>
> **Proof.** No nonidentity element acts trivially on the parameter:
> otherwise it acts trivially on the completion, hence on the
> local domain and the component's function field, contrary to
> the generic torsor. Thus $t$ has $e$ distinct transforms.
> Over the fixed fraction field its minimal polynomial has degree
> at least $e$, while ⟨2⟩1 gives degree $e$ over the base
> fraction field. The fields coincide by the tower law. A base
> Laurent series of nonnegative $t$-order is in the base ring.
> The displayed invariant product has $t$-order $e$, so it is a
> parameter there. Changing either parameter multiplies the
> derivative by a unit by the formal chain rule.
>
> **⟨2⟩3.** For this new $u$ let
> $P(T)=\prod_{b\in I}(T-b^*t)\in\bar k[[u]][T]$.
> Then $P_T(t)=-P_u(t)u'(t)$ and $P_u(t)$ is a unit.
>
> **Proof.** Differentiate the identity $P(t)=0$ termwise.
> The constant coefficient of $P$ is $(-1)^e u$ and higher
> coefficients after differentiation are multiplied by positive
> powers of $t$. This works in all characteristics.
>
> **⟨2⟩QED.** $P_T(t)=\prod_{1\ne b\in I}(t-b^*t)$.
> The ideal of differences of all local functions has the order
> of $t-b^*t$, since a difference of powers is divisible by this
> difference and the power series approximation holds in every
> finite jet. Use P08.17 ⟨1⟩5 / ⟨2⟩2. This proves both formulas.

**⟨1⟩5.** The conductor obeys the stated induction law.

**Proof.** Work on the orbit $HgI$ of the inertia action on
$H\backslash G$, with $J=J_g$, and identify the parameter at
$gy$ by the map $g$.

> **⟨2⟩1.** The contribution of this orbit to $c_v^G(B)$ is
> \[
> \frac1{|J|}\left(
>    \dim V\sum_{1\ne b\in I}i_y(b)
>    -\sum_{1\ne b\in J}i_y(b)\chi_V(g b^{-1}g^{-1})\right).
> \]
>
> **Proof.** Use the character expression
> $|I|^{-1}\sum_{b\ne1}i_y(b)(\dim B-\chi_B(b^{-1}))$
> obtained by the subgroup averaging in P08.17 ⟨1⟩5.
> A left coset contributes to the trace only when fixed by $b$.
> At $Hg$ this means $b\in J$ and the diagonal action is by
> $g b^{-1}g^{-1}$. The other left cosets in $HgI$ give the
> same summed contribution by conjugation inside $I$ and invariance
> of the jet ideals. Multiply by $[I:J]$ and divide by $|I|$.
>
> **⟨2⟩2.** The difference between ⟨2⟩1 and $c_w^H(V)$ is
> $\dim V$ times $\delta_{w/v}$.
>
> **Proof.** The character terms cancel by $H_g=gJg^{-1}$.
> Apply ⟨1⟩4 both to the whole map and to $Y\to X$ at $gy$.
> For an intermediate parameter $s$ the derivative of $u$
> in $t$ is $(du/ds)(ds/dt)$ and $\operatorname{ord}_t s=|J|$.
> Hence the difference of the two derivative orders divided by
> $|J|$ is $\delta_{w/v}$, as claimed.
>
> **⟨2⟩QED.** Group these orbits along the Frobenius cycles of
> ⟨1⟩3 / ⟨2⟩2. Each contributes the same term at its $f_{w/v}$
> positions, by conjugation and coefficient transport.
> Summing proves the formula including its residue degree factor.

**⟨1⟩6.** Inflation through $N\triangleleft G$ preserves the
invariant return and the local conductor.

**Proof.** Write $J=I\cap N$, $e'=|J|$. A geometric point on
$Y/N$ has inertia $I/J$ and Frobenius the image of $h$,
by the orbit computation. Hence the invariant wire of the
inflated representation has the same return. To compare jet
sums take $b\in I\setminus J$.

> **⟨2⟩1.** With $\bar b$ its image on the quotient branch,
> \[
>    \sum_{c\in bJ} i_y(c)= e' i_{\bar y}(\bar b).
> \]
>
> **Proof.** Use ⟨1⟩4 for $Y\to Y/N$ to take
> $s=\prod_{j\in J}j^*t$ as intermediate parameter.
> Put $Q(T)=\prod_{j\in J}(T-j^*t)$ with coefficients in
> $\bar k[[s]]$. Since $b$ normalizes $J$, $b^*$ acts on this
> coefficient ring. Evaluate $Q-b^*Q$ at $b^*t$, a root of
> $b^*Q$. The constant term is $\pm(s-b^*s)$. Every higher
> coefficient is divisible by $s-b^*s$ by power series
> subtraction, and its positive power of $b^*t$ increases order.
> Thus the order is exactly $e' i_{\bar y}(\bar b)$.
> The product expression for $Q(b^*t)$ gives the left side,
> since acting by the inverse of each $j^*$ preserves order
> and yields exactly the coset of $b$.
>
> **⟨2⟩2.** The local character sums agree.
>
> **Proof.** In the expression of ⟨1⟩5 / ⟨2⟩1 before induction,
> $\dim V-\chi(b^{-1})$ for an inflated representation is constant
> on the coset and vanishes on $J$. Apply ⟨2⟩1 and
> $e'/|I|=1/|I/J|$.
>
> **⟨2⟩QED.** This proves both local assertions. The same proof
> works at every geometric branch.

**⟨1⟩7.** All these comparisons preserve the open and polarized laws.

**Proof.** For induction use ⟨1⟩2 on each of the primitive and
component wires. In particular $r-2a$ agrees, so the sum of
the local conductors plus the respective canonical degree terms
agrees by P08.17 and ⟨1⟩1. For inflation the image of an
equivariant map from an inflated representation lies in the
$N$-fixed subspace. Apply the normalized pullback identifications
of P08.17 ⟨1⟩6–7. These commute with the quotient actions,
with time and with their adjoints. In nested quotients the
normalizations multiply. Place returns match by ⟨1⟩3 and ⟨1⟩6.
Apply P08.18 ⟨1⟩2–3 to the intertwined finite histories,
with unchanged $L$ and the same tests. Under scalar extension
the same isometries commute with the powered steps and the
orbit comparisons are those of P08.18 ⟨1⟩7. A tower of subgroup
changes computes the same coset functions by evaluation at the
identity at each stage, as in ⟨1⟩2. The chain rule of ⟨1⟩5
also gives the same local derivative orders in two stages.

**⟨1⟩QED.** Steps ⟨1⟩1–3 give the open isometries and return
weights. Steps ⟨1⟩4–6 give the local wild terms without assuming
a numbering convention under quotient. Step ⟨1⟩7 identifies both
routes on the chosen tests.

### Diagnostics and limits

For $V$ trivial on $H$, the local conductor of the permutation
representation is $\sum f_{w/v}\delta_{w/v}$. A tame calculation
using only inertia orbit sizes would omit the additional positive
orders in ⟨1⟩4 when higher jet groups are nontrivial. Dropping
$\sqrt{[G:H]}$ in ⟨1⟩2 changes squared lengths by the index.
No existence assertion for a quotient model from unmarked local
spectra is made. The models and their geometric placement are inputs.
