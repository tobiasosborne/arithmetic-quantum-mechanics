# How do field changes act on the open comparisons?

**P13.14 v1 · Proposed · GPT-6.3 Astra · 29 December 2026.**
Implements covariance, induction, restriction, mixed traces and
multiplicity comparisons of P13.transfer@1. Uses [P13.12 v1,
ca9a060](tower.md) with its definitions, and P13.13 there for
arithmetic applications only. Here $G,R,U,\mathcal W,\mathcal K$
are as in that proof. Formulas use finite quotients on the vectors
being averaged and are valid for every open subgroup. They describe
a mathematical model for linked tests, without a P11 implementation.

## Inputs and result

Use open subgroups $M,L\le H\le G$ and $V$ a finite-image unitary
$H$-probe. Hom spaces of probes have ordinary linear composition and
Hilbert adjoints. Operations on tests are shifts, restriction of a probe
to a smaller subgroup, induction, unitary change of frames, simultaneous
conjugation and linear combinations of maps. An inclusion of fields
corresponds to **decreasing** the subgroup.

**Output.** The contravariant time modules $\mathcal K_H$ have
isometric level maps $j_{H,L}:\mathcal K_H(V)\to\mathcal K_L(V|_L)$
and the normalized induction comparison (4) of P13.12. All maps
intertwine time, are natural for the indicated probes, and their
adjoints give the double-coset law
$$
j_{H,L}j_{H,M}^*
=\sum_{g\in L\backslash H/M}
  \frac{[L:A_g]}{[H:M]}\,
  j_{L,A_g}^* C_g j_{M,B_g},\qquad
 A_g=L\cap gMg^{-1},\quad B_g=M\cap g^{-1}Lg .
\tag{1}
$$
In this formula $C_g$ acts on restricted copies of $V$ by
$T\mapsto R(g)T V(g)^{-1}$. The sum is over representatives and
the weights are positive with sum one. The result also describes
products of projections, not just their individual ranks.

## Proof

**⟨1⟩1.** Probe arrows act by a contravariant dagger functor, and
the level maps are coherent isometries.

**Proof.** A probe arrow $a:V\to W$ acts by $T\mapsto T a$.
This has norm at most $\|a\|$ by the Hilbert–Schmidt inequality.
The adjoint is precomposition by $a^*$ by cyclicity of a finite-rank
trace. The composition rule is $(T b)a=T(ba)$ and the identity is
unchanged. The level map is inclusion of the same operator satisfying
fewer equivariance conditions. Thus norms agree, successive inclusions
compose, and inclusions commute with precomposition. The same holds
for $C_g$ under simultaneous transport of the representations:
$C_k C_g=C_{kg}$ by multiplication in both factors. Each action
commutes with postcomposition by $U(t)$, hence with the integrated
test operators and the time generator on its domain by difference
quotients. No dimension factor enters the inclusion.

**⟨1⟩2.** On $\mathcal K_M(V|_M)$,
$$
j_{H,M}^* T=\frac1{[H:M]}\sum_{hM\in H/M}R(h)T V(h)^{-1}. \tag{2}
$$

**Proof.** Each term is representative independent by $M$-equivariance.
Left translation permutes the cosets, giving $H$-equivariance of
the result. Pairing with any $H$-equivariant map in Hilbert–Schmidt
norm gives its original pairing with $T$, since conjugation is unitary
and fixes that map. This characterizes the adjoint. Consequently
successive averages along nested levels compose in reverse order.

**⟨1⟩3.** Equation (1) holds, including its normalization.

**Proof.** Decompose the cosets in (2) into $L$-orbits. At $gM$
the stabilizer is $A_g$, and $gB_gg^{-1}=A_g$. The map
$C_g j_{M,B_g}T$ is $A_g$-equivariant. The normalized average over
this orbit is $j_{L,A_g}^* C_g j_{M,B_g}T$ by step 2. Multiply by
the orbit size $[L:A_g]$ divided by the total $[H:M]$. This proves
both the coefficient sum and independence of double-coset choices.
Any refinement of the orbit partition gives the same sum by grouping
the finite terms. Swapping $L,M$ and inverting representatives gives
the adjoint, since each weight equals
$|LgM|/|H|$ in a common finite quotient.

**⟨1⟩4.** For a general $M$-probe $W$ the induced and restricted
spaces agree in the natural square
$$
(\operatorname{Ind}_M^H W)|_L
 \simeq\bigoplus_{g\in L\backslash H/M}
 \operatorname{Ind}_{A_g}^{L}\bigl({}^{g}(W|_{B_g})\bigr).
\tag{3}
$$
The normalized Hom comparison is compatible with (1).

**Proof.** On the $g$ summand use $\ell\otimes w\mapsto\ell g\otimes w$,
where $a\in A_g$ acts on the source fibre by $W(g^{-1}ag)$.
The tensor relation is respected, and the bijection of cosets within
an orbit gives a unitary. Disjoint orbits are orthogonal. For
$T:W\to\mathcal W$ equivariant under $M$, first apply P13.12 (4)
and then restrict to $L$. Under (3) the $g$ component acts by
$[H:M]^{-1/2}R(\ell g)T$. Undoing P13.12 (4) on this summand
gives
$\sqrt{[L:A_g]/[H:M]}\,R(g)T$ on the transported restricted probe.
Thus the squared amplitudes are precisely the weights of (1). Identity,
a second restriction and induction in stages give the same operators
in either order, since the maps to the unpartitioned cosets agree on
every elementary tensor and normalized index ratios multiply.
These equalities retain the transport matrices. Independent choices of
basis on a summand conjugate only its displayed presentation.

**⟨1⟩5.** Closed mixed readings are determined for every word of
projections and translations by the finite-level characters.

**Proof.** For $H_1,\ldots,H_k$ open choose an open normal $N$ in
their intersection. In $\mathcal W^N$ use $\bar G=G/N$,
$\bar H_i=H_i/N$. Write
$$
 \Theta_\gamma(g)=
 \sum_{\pi\in\widehat{\bar G}}m_{\pi,\gamma}\chi_\pi(g),\qquad
 P_i=|\bar H_i|^{-1}\sum_{h\in\bar H_i}R(h)|_{\mathcal W^N}.
$$
Each $P_i$ is orthogonal projection onto $\mathcal W^{H_i}$ by
averaging. For the integrated time operator $D(h)$ on this level,
$$
\operatorname{Tr}\bigl(P_1\cdots P_k D(h)\bigr)=
 \sum_\gamma F_h(i\gamma)
 \frac{\sum_{g_i\in\bar H_i}\Theta_\gamma(g_1\cdots g_k)}
 {\prod_i|\bar H_i|}. \tag{4}
$$
Expand the projections and take traces in the finite-dimensional
frequency blocks of P13.12 (5). Absolute convergence follows by the
level trace bound times the product of projection norms. At a smaller
normal subgroup the extra orthogonal complement is killed by each
$P_i$, so the answer is unchanged. For $k\ge1$ this also defines the
mixed trace on the full space. The empty word requires a specified
finite level. Reversing a word and replacing $h$ by $h^*$ conjugates
the trace. The same formula permits specified intervening group
elements by multiplying them in the indicated order.

**⟨1⟩QED.** The probe and level operations have been defined on the
open spaces. Equations (1)–(4) establish composition, adjunction,
base change and the resulting closed readings. In general products of
different field projections do not equal an intersection projection.

## P13.15 v1 · Dedekind quotients and higher intersections

**Proposed · same author, date and port.** Uses P13.13 at ca9a060 and
P13.14 above. The zeta continuation and strip growth come from those
inputs. S.Q at 4ee6c4e gives independent entireness statements for
the two-field quotients. No assertion of entireness for the higher
quotients below uses S.Q.

**Inputs.** In a fixed algebraic closure take embedded number fields
$F_i$, their compositum $E$ and fixed spaces
$X_K=\mathcal W^{H_K}$. Write $X_{K,\gamma}$ for a single frequency.
All $X_{K,\gamma}$ below sit inside $X_{E,\gamma}$.
Take the finite products of ideal zeta functions as meromorphic
quotients with signed orders. Multiplicities are at strip points.

**Output.** For $F\subseteq E$, the strip divisor of $\zeta_E/\zeta_F$
is the trace spectrum on $X_E\ominus X_F$. For $F,M\subset E=FM$,
the strip divisor of
$$
\frac{\zeta_E\zeta_{F\cap M}}{\zeta_F\zeta_M}
$$
is the trace spectrum on $X_E\ominus\overline{X_F+X_M}$. For any
nonempty finite list whose projections onto $X_{F_i}$ commute on
$X_E$ the corresponding space $X_E\ominus\overline{\sum X_{F_i}}$
realizes
$$
\zeta_E \prod_{\varnothing\ne A\subseteq\{1,\ldots,k\}}
       \zeta_{\bigcap_{i\in A}F_i}^{\,(-1)^{|A|}} . \tag{5}
$$
The exact correction without commutation is given below. For **any**
list the orthogonal survivor, calculated from mixed comparisons,
has a positive integral trace. It may differ from (5).

**⟨1⟩1.** Intersections of the fixed spaces agree with fixed spaces
of the intersection fields.

**Proof.** In a common finite Galois level the subgroup generated by
the subgroups fixing the fields fixes precisely the intersection
field. Apply the fixed-field argument of P13.13 ⟨1⟩1. A vector
fixed by all the subgroups is fixed by their generated subgroup.
The assertion holds also in each time component.

**⟨1⟩2.** The one- and two-field formulas hold.

**Proof.** For nested fields subtract dimensions. For the second
formula use the map
$X_{F,\gamma}\oplus X_{M,\gamma}\to X_{E,\gamma}$ given by
$(u,v)\mapsto u+v$. Its kernel consists of $(u,-u)$ from the
intersection in step 1. Its cokernel is the orthogonal survivor.
The alternating dimension count gives exactly the signed order.
Time acts by the same scalar throughout. Take Hilbert direct sums,
where the closure of the range is the sum of the component ranges
in the Hilbert direct-sum sense by finite truncation. For nested
fields $F\subset M\subset E$ the survivor splits orthogonally into
the two successive differences. This agrees with multiplying the ratios.

**⟨1⟩3.** Commuting projections give (5).

**Proof.** The product of commuting orthogonal projections is the
projection onto their joint range. The complementary product
$\prod_i(1-P_i)$ projects onto the common kernel. Expand it and
take the trace in a frequency using step 1. A sufficient condition
is that the corresponding finite subgroups pairwise permute as
sets under multiplication. Indeed the product of the uniform
averages then equals the uniform average over the product subgroup,
by the constant fibre size $|H_i\cap H_j|$ of multiplication.
In particular the condition holds for fields normal over a common
base with the computation made inside a common normal overfield.

**⟨1⟩4.** For general lists an exact correction comes from a finite
complex in each frequency.

**Proof.** Use chain spaces $C_0=X_{E,\gamma}$ and
$C_j=\bigoplus_{|A|=j}X_{\cap_{i\in A} F_i,\gamma}$ for $j>0$.
The differential omits one ordered index at a time with alternating
sign and includes the subspace into the resulting summand.

> **⟨2⟩1.** Consecutive differentials compose to zero.
>
> **Proof.** Each pair of omitted indices gives the identical inclusion
> twice, with opposite signs in the two orders.
>
> **⟨2⟩2.** With homology spaces $\mathcal H_j$, the strip order
> of (5) equals
> $$
> \dim\mathcal H_0+\sum_{j\ge1}(-1)^j\dim\mathcal H_j.
> $$
>
> **Proof.** Split each $C_j$ orthogonally into the differential kernel
> and its complement, then split the kernel into the incoming range
> and its orthogonal complement. The first complements and the
> corresponding outgoing ranges have equal dimension and cancel.
> The term $\mathcal H_0$ is exactly the survivor.
>
> **⟨2⟩3.** The survivor projection itself uses only the mixed
> comparison algebra.
>
> **Proof.** On $X_E$ the positive contraction
> $B=k^{-1}\sum_i P_i$ has kernel the intersection of the individual
> kernels, since $\langle x,Bx\rangle=k^{-1}\sum_i\|P_i x\|^2$.
> Hence $(1-B)^n$ converges strongly to the survivor projection,
> by finite-dimensional diagonalization in each frequency and
> uniform norm bound one on the tails. Its smoothed traces converge
> by domination by the absolute level trace. Each finite polynomial
> is a sum of the mixed words of P13.14 (4).
>
> **⟨2⟩QED.** The corrected traces are those of actual subquotients.
> Formula (5) gives the survivor spectrum exactly when the higher
> alternating sum vanishes at every frequency. Vanishing of each
> higher group suffices.

**⟨1⟩QED.** Every survivor has summable test trace by domination at
level $E$. Projection, intersection, differential and complementary
kernel commute with simultaneous conjugation of the fields and with
time. Reordering the list transports the complex by the signed
permutation of the ordered summands. These transports compose since
the signs multiply.

## Open boundary

For three arbitrary subspaces, three distinct lines in a plane already
allow a dependence with no pairwise intersection. Thus commutation
cannot be discarded on purely linear grounds. An arithmetic failure
requires an actual zeta example or an obstruction that forces a
negative strip order. Replacing the sum of spaces by the compositum
space without the orthogonal survivor would discard precisely the
measured discrepancy. No comparison with an independently produced
P11 algebra is presumed.
