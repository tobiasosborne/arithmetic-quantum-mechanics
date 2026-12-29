# Can all finite lifts and their Brauer readings be made coherent?

GPT-6.3 Astra · 2026-12-29 · v1 · **Proposed**, pending independent review.
Finite étale–Brauer field of P10.descent@1. Right torsors, paths,
coefficients and actual adelic points are as in
[the input dictionary](sections.md#source-and-input-dictionary).

## P10.11 · The full system of admissible frames

**Inputs.** Let $K,X,x,\Pi,\Delta,\Gamma,p,i_v,\ell_v,F$ be as in
P10.10. In particular $X$ is connected, separated and of finite type
over any global field, $x$ is fixed, and $\ell_v$ are the compatible
local actions. For a solution $(s,a)$ of P10.10 condition 3, a finite
étale $Y\to X$ and $y\in F(Y)$ fixed by $s(\Gamma)$, write
$$
 x(Y,y;s,a)=(a_v y)_v.
$$
The symbols on the right designate points of the local fibres over
$x_v$ in the chosen coordinates. Call the solution **admissible** if
all these tuples, for every such $Y,y$, are in $Y(\mathbb A_K)^{\mathrm{Br}}$.

**Output.** The following conditions are equivalent.

1. The ordinary intersection over finite étale torsors of unions over
   twists of images of Brauer sets contains $x$.
2. An admissible solution exists.
3. There is a system as in P10.10 condition 4 such that every global
   fixed element of every finite probe gives a Brauer-admissible
   adelic lift under its local identifications.

The compact space in 2, modulo the action groupoid in P10.10, is the
**whole** groupoid in 3 up to equivalence. There is an inverse-limit
description by relative finite torsors. The same choice supplies
coherent witnesses for arbitrary nested finite étale torsors, preserving
all maps of pointed covers. A rational point supplies such a system.
No section conjecture is assumed.

**Dependencies.** [P10.10](sections.md#p1010--framed-interpolation) at
b88d53f, all steps and E1–2, [P10.8](density.md#p108--conjugacy-density-and-the-common-kernel)
at 2ea9ba4, ⟨1⟩5, and [P10.1](brauer.md#p101--closed-brauer-comparison)
at b37419d, ⟨1⟩5–8, including [Q3](sources.md#q--arithmetic-points)
at b5859b1. For the physical tests use the representative and control
hypotheses of P10.1 and [P10.9](linked.md#p109--transporter-experiment)
at c59997d. The geometric equivalence itself concerns the complete
families of finite étale covers and cohomological Brauer classes.

**⟨1⟩1.** Each tuple in the input is adelic and compatible with maps of
pointed covers.

**Proof.** $\ell_v(g)a_v y=a_v s(i_v(g))y=a_v y$ for all $g$,
so the local symbols are actual points by E1. P10.10, ⟨1⟩2 / ⟨2⟩3
makes them adelic. A cover map acts on fibres by a $\Pi$-equivariant
function, hence sends $a_v y$ to $a_v$ acting on the image of $y$.
This commutes with identity, two composable maps, finite products over
$X$ and restriction to equalizers.

**⟨1⟩2.** Conditions 2 and 3 are equivalent with the stated groupoid,
and they imply 1.

**Proof.** P10.10, ⟨1⟩6 identifies sections and functors. A frame
change $b\in\Delta$ sends $y$ to $by$ and $a_v$ to $a_v b^{-1}$,
so the actual tuple is unchanged. For any right torsor $Y$ with
cocycle $f$, take $z=f s$. The label $1$ in the twist $Y^z$ is
fixed by $s(\Gamma)$, since $h$ acts on its labels by
$t\mapsto f(h){}^{ph}t\,z(ph)^{-1}$ as in P10.10, ⟨1⟩2.
The tuple of ⟨1⟩1 on this twist has all Brauer readings one by
condition 2. This yields the required lift for 1.

**⟨1⟩3.** Under condition 1 a continuous reference section $s_0$
exists, and there is a directed family of right torsors over $X$
with geometric groups exhausting $\Delta$ in the inverse limit.

**Proof.** Forget the Brauer tests in 1. Apply P10.10 to get $s_0$.
Its particular local frames will not be used.

> **⟨2⟩1.** For each $N=\Delta\cap U$, $U$ open normal in $\Pi$,
> the finite group $A_N=\Delta/N$ is a $\Gamma$-group by conjugation
> through $s_0$. There is an isomorphism
> $\Pi/N\simeq A_N\rtimes\Gamma$.
>
> **Proof.** $N$ is normal in $\Pi$ and open in $\Delta$.
> Write $h=(h\,s_0(ph)^{-1})s_0(ph)$ uniquely. Multiplication in
> these coordinates has exactly the asserted semidirect law.
> All maps are continuous and the finite action is continuous.
>
> **⟨2⟩2.** The cocycle
> $f_N(h)=h\,s_0(ph)^{-1}\bmod N$ defines a right torsor $Y_N$
> under the finite étale group with fibre $A_N$.
>
> **Proof.** The semidirect law of ⟨2⟩1 is precisely the cocycle
> rule. Apply P10.10, ⟨1⟩2 / ⟨2⟩1. For $N'\subseteq N$, applying
> $A_{N'}\to A_N$ sends $f_{N'}$ to $f_N$ and defines the equivariant
> map of underlying covers.
>
> **⟨2⟩QED.** The family refines by intersections. $\Delta$ is
> closed in the profinite $\Pi$, so the $N$ form a neighborhood
> basis in $\Delta$ and $\Delta=\varprojlim A_N$.

**⟨1⟩4.** For each $N$ the space $V_N$ of pairs consisting of
a continuous cocycle $z_N:\Gamma\to A_N$ and all local labels
$t_{v,N}\in A_N$ defining a Brauer-admissible lift of $x$ to
$Y_N^{z_N}$ is nonempty and compact.

**Proof.** By ⟨1⟩3 and 1 there is at least one such pair.
Representatives of a twist may be chosen at will, with its labels
transported by the corresponding equivariant isomorphism.

> **⟨2⟩1.** Only finitely many actual cocycles can occur.
>
> **Proof.** A possible $z_N$ matches all the fixed local classes
> of $f_N\ell_v$ by the transporter equation in P10.10, ⟨1⟩2 /
> ⟨2⟩2. Apply P10.8, ⟨1⟩5 to the given finite coefficient action.
>
> **⟨2⟩2.** For each such cocycle the permissible local labels
> form a closed subset of a compact product of finite sets.
>
> **Proof.** Use P10.10, ⟨1⟩2 / ⟨2⟩3 for the lift fibre with its
> exact product topology. Each identity phase is closed by Q3
> on the finite-type separated twist and P10.1, ⟨1⟩8. Intersect
> all these closed conditions.
>
> **⟨2⟩QED.** Use the finite disjoint union topology over ⟨2⟩1
> and the closed products of ⟨2⟩2. No finiteness of the entire
> $H^1(K,A_N)$ or compactness of the ambient adelic space is needed.

**⟨1⟩5.** The spaces $V_N$ form an inverse system with nonempty
compact limit.

**Proof.** Project the cocycle and each label by $A_{N'}\to A_N$
for $N'\subseteq N$. The formula in ⟨1⟩2 commutes with this
projection, giving a morphism between the corresponding twists by
E1. Every Brauer class below pulls back above and gives the same
phase by P10.1, ⟨1⟩7. These maps are continuous by ⟨1⟩4 and compose
strictly in the chosen finite actions. The limit equations are closed
conditions in products of finite sets with the closed restrictions
of ⟨1⟩4. Any finite list of equations can be met by projecting from
one common refinement, choosing arbitrary members elsewhere.
Apply the finite-intersection argument of P10.10, ⟨1⟩3 / ⟨2⟩2.

**⟨1⟩6.** A limit point determines a solution $(s,a)$ of
P10.10 condition 3.

**Proof.** Set $z=\varprojlim z_N$, $s(\gamma)=z(\gamma)s_0(\gamma)$
and $a_v=\varprojlim t_{v,N}$. The topology and the cocycle law
are tested on the finite $A_N$, so $z$ is continuous, $s$ is a
homomorphism and $ps=1_\Gamma$. The local twist equations of
P10.10, ⟨1⟩2 / ⟨2⟩2 say
$\ell_v(g)t_{v,N}=t_{v,N}s(i_v(g))$ in $\Pi/N$ by ⟨1⟩3 /
⟨2⟩1. Their equality in $\Pi$ follows since $\bigcap N=1$.

**⟨1⟩7.** The solution in ⟨1⟩6 is admissible on *every* finite
étale probe with a fixed element.

**Proof.** Fix $Y$ and $y$ as in the inputs. Choose $U$ open normal
in $\Pi$ acting trivially on $F(Y)$ and put $N=\Delta\cap U$.

> **⟨2⟩1.** There is a cover map $Y_N^{z_N}\to Y$ sending the
> identity label to $y$.
>
> **Proof.** Its fibre formula is $t\mapsto t y$ using any lift
> to $\Delta$. The choice is immaterial by $N\subseteq U$. On
> $Y_N^{z_N}$ the action of $h\in\Pi$ on $t$ is
> $h t\,s(ph)^{-1}\bmod N$ by ⟨1⟩2–3 and ⟨1⟩6. Since $s(ph)$
> fixes $y$, this formula is equivariant. Apply E1.
>
> **⟨2⟩2.** The chosen adelic point above maps to $x(Y,y;s,a)$.
>
> **Proof.** The image of $t_{v,N}$ is $a_v y$ by ⟨1⟩6. The
> source lies in the Brauer set by the definition of $V_N$.
> Pullback of arbitrary Brauer classes by the map of ⟨2⟩1 and
> P10.1, ⟨1⟩7 show that its image also lies in the Brauer set.
>
> **⟨2⟩QED.** All choices of $Y,y$ were allowed, so ⟨2⟩2 gives 2.

**⟨1⟩8.** The limit in ⟨1⟩5 is exactly the compact space of
admissible solutions in these coordinates.

**Proof.** From an admissible pair take
$z_N(\gamma)=s(\gamma)s_0(\gamma)^{-1}\bmod N$ and
$t_{v,N}=a_v\bmod N$. The identity in $Y_N^{z_N}$ is fixed by
$s$ and its assigned local labels are exactly $t_{v,N}$, so this
gives a member of $V_N$ for every $N$. The constructions are
mutual inverses by ⟨1⟩6. The map from the limit to the space
of P10.10, ⟨1⟩7 is continuous since every finite projection of
$s,a_v$ depends on the corresponding $z_N,t_{v,N}$ and fixed $s_0$.
A continuous injection of a compact space into a Hausdorff space is
a homeomorphism onto its image. The intrinsic description in 2 is
independent of $s_0$, including at an empty solution set, when a
reference section need not exist.

**⟨1⟩9.** The system is coherent through finite towers, and rational
points supply it.

**Proof.** For $Y,y$ in ⟨1⟩1, on each finite étale $Z\to Y$
take the fibre of $F(Z)\to F(Y)$ at $y$, with the action of $s$.
The composite is finite étale over $X$ by E2. The fibre is stable
under $s$, and $a_v$ identifies it with the local fibre over $a_vy$
equivariantly. Every fixed element is already tested by 2 on
$Z\to X$. For a torsor over $Y$ the fibre is a right torsor for its
coefficient group. Use this $\Gamma$-torsor itself for the twist.
The identity isomorphism on its fibre gives a fixed element of that
twist, whose local images are therefore Brauer-admissible. Two
successive fibre selections just take the fibre over the last
chosen label, so both associations of three levels agree and
preserve every map by ⟨1⟩1. For $x$ from a rational point take its
actual fibre functor. Fixed elements are rational points of covers
by E1, so their local images pass by P10.1, ⟨1⟩8.

**⟨1⟩QED.** Step ⟨1⟩2 gives one direction and the groupoid.
Steps ⟨1⟩3–7 prove the converse without relying on the preliminary
section to preserve Brauer data. Steps ⟨1⟩8–9 give the entire fibre,
its topology and its compatible choices.

## P10.15 · Maximality for iterated finite étale tests

**Inputs.** Over a fixed global field take all separated finite-type
schemes, with the finite étale twists above. For an assignment
$U(Y)\subseteq Y(\mathbb A_K)$ let
$$
 (\mathcal D U)(X)=\bigcap_{Y,G}\ \bigcup_z
             f_z\big(U(Y^z)\big).
$$
Here $f_z:Y^z\to X$ is the twisted torsor. Put
$B(X)=X(\mathbb A_K)^{\mathrm{Br}}$. Call an assignment $C$
coherent if it is defined by condition 3 of P10.11, using the
functor definition in P10.10 condition 4 without requiring a
connected scheme. Equivalences are by natural isomorphism over the
base preserving all local comparisons. Denote the resulting assignment
by $C$. This definition also applies on disconnected twists.

**Output.** $C\subseteq B$ and $\mathcal D C=C$. Every fixed point
of $\mathcal D$ contained in $B$ lies in $\mathcal D B$. On connected
schemes that upper bound equals $C$. In particular no iteration of
finite étale tests starting from $B$, taking intersections at limit
stages, can shrink the first stage on a connected scheme.

**Dependencies.** P10.11, same revision, ⟨1⟩1–9, P10.10 at b88d53f,
E1–2 and the same arithmetic definitions. There is no claim here
about smooth positive-dimensional structure groups.

**⟨1⟩1.** $C\subseteq B$ and every assignment satisfies
$\mathcal D U\subseteq U$.

**Proof.** The unit cover has one global element by the base
identification, testing $B$ on $X$. The trivial group and its unit
torsor are among the intersections for $\mathcal D$.

**⟨1⟩2.** $C\subseteq\mathcal D C$.

**Proof.** Given a functor as in condition 3, its forgotten-set
functor is isomorphic to a local fibre via any one comparison.
Consequently it preserves finite limits and torsor diagrams, since
these are computed on the fibres. For each torsor, use its image as
the twisting global torsor $T$. To see that the twist
has a global element in the functor, apply the functor to the
evaluation map from the product of the twist with the base cover
$T_X$ to the original torsor. This gives a $\Gamma$-equivariant
map from the image of the twist to the set of equivariant bijections
from $T$ to itself with the conjugation action. It is a bijection
after forgetting actions by naturality of the local comparison for
evaluation and the actual local fibre description of the twist.
The identity is fixed for conjugation. On the twist take
fibres over that element as in P10.11, ⟨1⟩9. Each resulting global
element gives a lift tested already over $X$, yielding $C$ on the
twist. This argument uses no connectedness of $X$.

**⟨1⟩3.** The iteration claim follows from monotonicity.

**Proof.** If $U\subseteq V$ pointwise then every witness for
$\mathcal D U$ works for $\mathcal D V$. A fixed point within $B$
therefore lies in $\mathcal D B$. Steps ⟨1⟩1–2 make $C$ such a fixed
point. Each iterate from $B$ contains $C$ by induction, including
intersections at limit stages, and after the first step is contained
in $\mathcal D B$. On connected schemes the two bounds agree
by P10.11.

**⟨1⟩QED.** Combine ⟨1⟩1–3. This is maximality relative to
the stated tower and gives no completeness claim for rational points.

## Diagnostics and limits

Independent choices may fail the equations of ⟨1⟩5 even if every level
has a lift. Nonemptiness of the entire inverse limit follows from
compactness of the **spaces** of choices, not from a claim that the
particular choices first made agree. Reading a transporter only as
zero or nonzero can decide a single finite test. It discards the labels
needed for a given subsequent lift. Disconnected components, arithmetic
counterexamples, effectivity and a stronger diagonal test require
additional arguments.
