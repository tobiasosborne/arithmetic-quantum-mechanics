# Can the Artin and Hecke input types be used on the same wires?

**P13.4 v1 · Proposed · GPT-6.3 Astra · 29 December 2026.**
Implements the finite-place field of P13.transfer@1 for P11 and P12.
Uses [A.H, A.T, C.D and S.T, source ledger 4ee6c4e](sources.md)
only at the stated steps. No phase import. The local part requires
finite groups and specified place data, independently of RH.

## Inputs, allowed arrows and output

Take a finite Galois extension $F/K$ of number fields, group $G$,
and a finite-dimensional complex representation $\rho:G\to GL(V)$.
Use fields and vector spaces in Type for the Lean inputs, or given
isomorphic copies there. At a finite prime $v$ take $q_v=Nv$ and
$\ell_v=\log q_v$. A place $w|v$ of $F$ has inertia $I_w$ and a lift
$\phi_w$ of **arithmetic** Frobenius acting by the $q_v$-power on
residues. Use
$$
E_w=|I_w|^{-1}\sum_{\iota\in I_w}\rho(\iota),\qquad
A_v=\rho(\phi_w)|_{E_wV},\qquad
P_v(z)=\det(1-zA_v),\qquad D_v(s)=P_v(e^{-s\ell_v}).
\tag{E}
$$
Equip $V$ with a $G$-invariant inner product. Arrows over the fixed
extension are all complex linear intertwiners, with adjoints for these
metrics. Relabelings transport the entire extension and place data. A
different metric is related by a positive change of coordinates as below.

**Output.** Formula (E) implements S's polynomial and A's denominator
on the same finite return space. Every permitted choice gives the same
determinant. The comparison is by mathematical definitions and uniqueness
of analytic germs, without a mixed-version Lean build. The return
operators, direct sums and adjoints are functorial. Fusion requires the
full inertia action. For a finite omission set $S$, write $L_S$ for the
product continued with the $v\in S$ factors omitted and $r=\dim V^G$.
With S.T one obtains
$$
L_S(s)=\frac{f(s)}{(s-1)^r}\prod_{v\in S}P_v(e^{-s\ell_v}),
\quad f\text{ entire},\quad f(1)\ne0,\quad
\{f=0,\ \Re s>0\}\subset\{\Re s=1/2\}. \tag{O}
$$
This specifies an equality of meromorphic functions and an effective
divisor in the open strip. With A.T alone the open-strip divisor is
signed and line-supported. With A.H the corresponding Hecke conclusion
in the open strip is effective. Summability and the full completion
are separate from all three signatures.

## Source dictionary

Use [A's Frobenius predicate 54–55 and 183–185][af] and
[S's 55–56 and 184–186][sf]. Both say that for each integral $x$,
$\phi x-x^{\#(\mathcal O_K/v)}\in w$. In the ledger, A's HA lines
79–108 use a height-one prime and an endomorphism restricted by a proof
of invariance. S's definition lines 22–37 use a prime ideal over $v$
and an endomorphism equal to the lift on the invariant subspace.
[S, EulerFactor 24–46][se] explicitly makes this conversion.
[A, LFunction/Uniqueness 17–44][au] gives the matching uniqueness
statements for the normal-form functions. For change of Dirichlet
level use A's Mathlib [DirichletContinuation 67–100 and 146–177][dc].
These definitions and solution steps were read at the indicated pins.

[af]: https://github.com/leanprover-community/mathlib4/blob/d13f23b723b8a846827a245b89c10fc7d3f11612/Mathlib/RingTheory/Frobenius.lean#L54-L185
[sf]: https://github.com/leanprover-community/mathlib4/blob/fc4f59e577feb1a4956671bc04ac18aaaf8cd842/Mathlib/RingTheory/Frobenius.lean#L55-L186
[se]: https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/Lib/LFunction/Artin/EulerFactor.lean#L24-L46
[au]: https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/ExtendedRiemannHypothesis/LFunction/Uniqueness.lean#L17-L44
[dc]: https://github.com/leanprover-community/mathlib4/blob/d13f23b723b8a846827a245b89c10fc7d3f11612/Mathlib/NumberTheory/LSeries/DirichletContinuation.lean#L67-L177

## Proof

**⟨1⟩1.** There is a unitary model, and $E_w$ is the orthogonal
projection onto $V^{I_w}$.

**Proof.** Average any positive inner product over the finite group.
For a second invariant metric the positive change-of-metric operator
commutes with $\rho$ by invariance. Its positive square root commutes
as well, by diagonalizing the operator, and gives an isometric
intertwiner in the direction from the new metric to the old. The
group average over $I_w$ fixes every invariant and has invariant
image by reindexing. Taking adjoints replaces each group element by
its inverse, giving the same average.

**⟨1⟩2.** The two specifications use the same endomorphism and
yield the same scalar factor for every allowed choice.

**Proof.** Work with the same $Q=w$ and $\sigma=\phi_w$.

> **⟨2⟩1.** The choices exist, and a prime in S's definition gives
> a nonzero prime eligible for A's definition.
>
> **Proof.** A.T includes the existence of primes and lifts. The
> contraction of the zero ideal along the inclusion of integer rings
> is zero, whereas $v$ is nonzero. S's witness is thus nonzero, as in
> [EulerFactor 40–46][se]. Both Frobenius predicates specialize to
> the displayed congruence by the supplied lies-over condition.
>
> **⟨2⟩2.** The restriction exists, is unitary and is determined by
> the ambient operator.
>
> **Proof.** A Frobenius lift stabilizes $w$ by its residue action,
> since $x^{q_v}=0$ in the residue field exactly for $x=0$ there.
> Thus it normalizes the kernel $I_w$ of the residue action. It preserves
> $E_w V$ in both directions. Restriction gives A's stability proof and
> S's endomorphism, which is unique because the inclusion is injective.
>
> **⟨2⟩3.** All choices give the same polynomial.
>
> **Proof.** For any choice A.T specifies $D_v(s)$ for all complex
> $s$ by the same denominator. The points $e^{-s\ell_v}$ for real $s>1$
> are infinite and distinct, so equality on them implies equality of
> the polynomials. This argument uses only the Euler-factor field of A.T.
> For a fixed $w$, two lifts differ by inertia and act identically
> on $E_w V$. Transporting $w$ to $g w$ identifies the spaces and
> operators by $\rho(g)$, since the conjugate lift has the same residue
> convention. This transport keeps the stabilizer action. Choosing a
> transport need not give a canonical basis.
>
> **⟨2⟩QED.** The two predicates and (E) agree by the three steps.

**⟨1⟩3.** The local return construction preserves identities,
composition, adjoints, direct sums and duals.

**Proof.** An intertwiner $T$ satisfies $T E_w=E'_w T$ and
$T\rho(\phi_w)=\rho'(\phi_w)T$. Restriction to invariant spaces
therefore preserves products and identities. $T^*$ also intertwines
since the representations are unitary, and adjunction of the
restrictions follows by pairing vectors in the two subspaces.
Averages on sums are block diagonal, so determinants multiply. In
the contragredient unitary representation the matrices in dual
orthonormal bases are complex conjugates. Thus denominators at $s$
are conjugates of the original ones at $\bar s$. On any specified
inertia space the repeated return satisfies
$$
\operatorname{tr} A_v^j
 =\operatorname{tr}(\rho(\phi_w)^j E_w)
 = |I_w|^{-1}\sum_{\iota\in I_w}\chi_\rho(\phi_w^j\iota).
$$
The second equality uses the entire coset after the power.

**⟨1⟩4.** For any $j\ge1$ a finite group return has unit-modulus
eigenvalues and the centered finite contribution has coefficient
$\ell_v e^{-cj\ell_v}\operatorname{tr} A_v^j$ at delay $j\ell_v$
in the negative logarithmic derivative on the right of center $c$
whenever that expansion converges.

**Proof.** Each eigenvalue is a root of unity by finite order.
The logarithmic derivative of $P_v(e^{-s\ell_v})$ is
$\sum_{j\ge1}\ell_v\operatorname{tr} A_v^j e^{-sj\ell_v}$
for $\Re s>0$, by the geometric series on each eigenvalue. This is
the negative logarithmic derivative of the inverse factor.
Write $s=c+z$. At $c=1/2$ the operator on a P12 delay is
$q_v^{-1/2}A_v$, a contraction. Restrict before normalizing.

**⟨1⟩5.** Equation (O) holds for each $S$ with S.T. The open-strip
divisor is unchanged by finite omissions with either A.T or S.T.

**Proof.** Apply S.T to the polynomials of ⟨1⟩2, using its exact $r$.
Since $1>0$ and $1\ne1/2$, the entire function cannot vanish at 1.
For $\Re s>1$ the net of finite partial products containing $S$ is
cofinal. Multiplying it by the omitted denominators cancels exactly those
factors. This gives (O) there, and analytic uniqueness gives the same
meromorphic germs everywhere as A.T. Every omitted denominator is
nonzero on $\Re s>0$ by ⟨1⟩4, including at 1. Thus the pole at 1 is
of exact order $r$ when $r>0$, and orders in the open strip are unchanged.
The same cancellation applied to A.T alone identifies all omission
divisors there, without deciding their signs.

**⟨1⟩6.** A.H and Dirichlet level changes have the analogous
open-strip omission rule.

**Proof.** For A.H the one-dimensional return space at an unramified
place carries the value of the character on the single-place uniformizer.
The value is independent of the uniformizer because their ratio is a
unit, and is a root of unity by finite order. At a ramified place the
return space is zero. A.H gives the specified product and strip
holomorphy. Repeat ⟨1⟩5. For a Dirichlet character modulo $M>0$ the
value at a prime dividing $M$ is zero and at any other prime is a root
of unity. [Change of level][dc] to $N$ divisible by $M$ multiplies the
function off 1 by the product of $1-\chi(p)p^{-s}$ over $p|N$, with
unit factors at $p|M$. For a principal character the starting point at
modulus one is zeta. These Euler factors agree with the arithmetic
series on $\Re s>1$ by expanding the absolutely convergent product and
unique factorization. The function is holomorphic in the strip by
[DirichletContinuation 92–100][dc], and C.D supplies localization.
When comparing the same classical Dirichlet functions across versions
we use uniqueness from the Dirichlet series, not identification of
Lean proof terms.

**⟨1⟩7.** Omitting places composes by union, with shared entries
counted once. Fusing after forgetting the inertia action is impossible
in general.

**Proof.** In $S\subset T\subset U$ the factors for $U\setminus S$
split into the disjoint sets $U\setminus T$ and $T\setminus S$.
Conversely divide by the factors as meromorphic germs. For fusion, if
$I$ has a nontrivial unitary character $\lambda$ realized on a local
line, that line and its dual both have zero invariants, while their
tensor has an invariant line. Even the two zero-dimensional return
spaces agree with those of zero input wires. In general the projection
on the tensor is the simultaneous average of
$\rho(\iota)\otimes\sigma(\iota)$. Keeping the two full actions
makes iterated fusion associative, since the common threefold average
is identical under the canonical associator. This applies also to
finite-order twists. Multiplying the already projected matrices would
miss precisely the additional invariant subspace.

**⟨1⟩QED.** Steps 1–4 give the local operators and matching factors.
Steps 5–7 give the analytic scope, the exact omission law and the
fusion boundary. None restores a lost common frame for several places.

## Diagnostic and open boundaries

Inducing the principal character from level 1 to 2 inserts $1-2^{-s}$.
Its zeros on $\Re s=0$ do not enter the open-strip result. Thus no
boundary-free formula for the raw imprimitive completion follows.
The full local input includes the inertia action, place markings and
group representation. Recovering those from anonymous data and proving
agreement with an independently defined modification action remain P11
questions. A finite list of determinants alone does not provide such an
agreement.
