# How much environment does a process need?

P05.absolute@1 · P05.6 v1 · 2026-12-29 · GPT-6.3 Astra · Proposed.

## P05.6 · Dilation fibre and minimal projection sector

**Inputs.** Use the absolute complex amplitude category (A) of
[P05.3 v1](amplitudes.md), fa9e531. Let $T:A\to B$ be a CP family
in (N) of [P05.4 v1](processes.md), 3199bfc. Supply no environment.
Set $G_r=S_r$ and $W_r=\mathbb C[I_r]$ with unitary action
$\rho_r(h)|i\rangle=|hi\rangle$. Put $Q_r=\operatorname{ran}C_r\subset W_r$.
For any environment $E$ in (A) let
$R_r(E)=\mathbb C^{e_r}\otimes\mathbb C[G_r]$, $e_r=\dim E_r$, with
**left** regular action on the last factor. Fix coordinate bases to
identify coefficient matrices with arrays. A projection sector $(E,p)$
means $p=p^2=p^\dagger$ in (A), realized on its range, with identity $p$.
Morphisms between two sectors are the corners $qfp$. The dagger, sums
and tensor use the inherited maps and projections.

**Output.** The exact fibre of amplitudes $V:A\to B\otimes E$ dilating
$T$ is the product over $r$ of spaces of equivariant linear isometries
\[
                        j_r:Q_r\longrightarrow R_r(E).                 \tag{F}
\]
Zero spaces count as unique maps. With projection environments replace
$R_r(E)$ by the corresponding projected module below. In (A), each
least $e_r$ is the smallest number of regular copies admitting this
embedding. It is determined by finite matrix tests. After allowing
projection sectors there is a minimal environment, unique with its
dilation up to a unique unitary. From it there is a unique environment
isometry into any other dilation of the same process. Already in (A)
two such dilations agree after isometric embeddings of both environments
into one. All assertions concern uniform environments, not pointwise
minimality after evaluation.

**Laws.** Compare dilations by postcomposing $V$ with $1_B\otimes U$ for
an amplitude isometry $U:E\to F$. This acts on (F) by composition with
the equivariant isometry $\Theta(U)^\dagger$ defined below. The operator
$\Theta$ itself reverses arrows. No scalar is rescaled under this action.

**Depends.** P05.3 v1, fa9e531, ⟨1⟩2–3 for arbitrary matrices of wire
permutations. P05.4 v1, 3199bfc, ⟨1⟩4–7 for the simultaneous suffix
orbits. P05.5 v1, [positivity](positivity.md), e471c4f, ⟨1⟩1–2 for
positive $C_r$ and existence of a finite dilation.

**⟨1⟩1.** At each $r$, amplitudes $U:E\to F$ of that degree identify
contravariantly with all equivariant maps $R_r(F)\to R_r(E)$ by
\[
 \Theta(U)|\mu,h\rangle
   =\sum_{\ell,g}(U_g)_{\mu\ell}|\ell,hg\rangle,
 \qquad U=\sum_g U_g\otimes P_g.                                      \tag{2}
\]

**Proof.** Left translation commutes with the right multiplications in
(2). Images of $|\mu,1\rangle$ specify all coefficients without relations.
If $U'$ follows $U$, successive right multiplications by $g',g$ insert
$g'g$ and the coefficient product for $U'U$, hence
$\Theta(U'U)=\Theta(U)\Theta(U')$. Inversion of $g$ and conjugate
transpose of $U_g$ give
$\Theta(U^\dagger)=\Theta(U)^\dagger$. Identities are fixed.
Thus amplitude isometries correspond to coisometries of these modules
and a sector $p$ corresponds to $\operatorname{ran}\Theta(p)$.

**⟨1⟩2.** An amplitude $V$ into $B\otimes E$ is specified without
ambiguity by equivariant maps $L_r:R_r(E)\to W_r$. Its process has
$C_r=L_r L_r^\dagger$.

**Proof.** In degree $r$ write the $\ell$th environment component as
$\sum_i (v_\ell)_i K_i$ in the notation of P05.4.

> **⟨2⟩1.** $L_r|\ell,h\rangle=\rho_r(h)v_\ell$ is exactly the required
> bijection of data.
>
> **Proof.** P05.3 gives unique coefficients $v_\ell$ since each term
> has specified input and output controls, total degree and permutation.
> Equivariance freely extends the identity columns. A projected target
> $(E,p)$ imposes $L_r=L_r\Theta(p)$ by (2), since each postcomposed
> $P_g$ reorders the suffix by $g$.
>
> **⟨2⟩2.** The $(i,j)$ entry of $L_r L_r^\dagger$ is the coefficient
> of the orbit $[i,j]$ in the traced process.
>
> **Proof.** That entry is
> $\sum_{\ell,h}(v_\ell)_{h^{-1}i}\overline{(v_\ell)_{h^{-1}j}}$.
> Expanding the partial trace gives exactly this sum because the
> simultaneous action is free and the first expression of (N) counts
> each orbit once.
>
> **⟨2⟩QED.** The process is specified by its orbit coefficients by
> P05.4. More generally postcomposition by $1_B\otimes U$ sends $L_r$
> to $L_r\Theta(U)$ by the same coefficient multiplication as in ⟨2⟩1.

**⟨1⟩3.** Factorizations of the matrix in ⟨1⟩2 are exactly (F).

**Proof.** Drop the subscript $r$. The simultaneous invariance of $C$
implies that it commutes with $\rho$. Its positive square root and the
inverse square root on $Q$ preserve equivariance, by acting as scalars
on invariant eigenspaces. From $LL^\dagger=C$ obtain
$j=L^\dagger C^{-1/2}|_Q$ with $j^\dagger j=1_Q$. Conversely
$L=C^{1/2}j^\dagger$, regarding $Q$ as a subspace, has $LL^\dagger=C$.
These constructions are inverse since $\ker C=\ker L^\dagger$ by
squared norms. They also work on the zero space. By ⟨1⟩2 an environment
isometry sends $j$ to $\Theta(U)^\dagger j$.

**⟨1⟩4.** Two dilations in (A) become equal after two environment
isometries in (A).

**Proof.** For $j:Q\to R(E)$ and $k:Q\to R(F)$ take the common module
$R(E)\oplus R(F)$. Embed $R(E)$ in its first summand. Send $kq+z$,
$z\perp kQ$, in $R(F)$ to $(jq,z)$. Both embeddings are equivariant
isometries and agree on the specified copies of $Q$. By ⟨1⟩1 they are
$\Theta(U)^\dagger,\Theta(U')^\dagger$ for environment isometries into
$E\oplus F$. Step ⟨1⟩3 yields equality of the resulting amplitudes in
every degree. Conversely these embeddings leave $LL^\dagger$ unchanged.

**⟨1⟩5.** The least numbers of regular copies are determined by finite
tests.

**Proof.** P05.5 ⟨1⟩2 supplies the bound $e_r\le\operatorname{rank}C_r$
for some dilation. For each integer from zero to the bound solve the
linear intertwining equations $J\rho_Q(g)=\rho_R(g)J$ in a basis of
$Q$. Check whether a full-column minor is a nonzero polynomial on the
solution space. Over $\mathbb C$ such a polynomial has a nonzero value,
as follows successively from the finite root bound in each variable.
Then $J(J^\dagger J)^{-1/2}$ is an equivariant isometry. The converse
holds by using the minor of an isometry. Empty minors are one. This is
an exact algebraic test, conditional on exact scalar equality.

**⟨1⟩6.** Splitting projections gives the stated minimal dilation.

**Proof.** Take any finite dilation from P05.5 ⟨1⟩2 with embedding $j$.
By ⟨1⟩1 let $\Theta(p)=jj^\dagger$ degreewise. It defines a self-adjoint
idempotent. The amplitude factors into $(E,p)$ by ⟨1⟩2–3. Its embedding
$j_{\min}$ is now onto the projected module. For any other dilation $k$
the only module isometry carrying $j_{\min}$ to $k$ is
$k j_{\min}^\dagger$ on that module. Step ⟨1⟩1 lifts it uniquely in
the corner, and ⟨1⟩3 verifies the amplitude equation. If both dilations
are minimal, the map is unitary. An unused orthogonal summand in a larger
environment can still be rotated without changing its amplitude.

**⟨1⟩QED.** Steps ⟨1⟩1–3 give the full fibre and actions. Steps ⟨1⟩4–6
give, respectively, the common enlargement, the test in the free category
and the minimal sector. Postcomposition twice and direct postcomposition
agree by (2).

## Boundary and use

**Adapter.** Any account of discard that identifies postcomposition by
an environment isometry identifies precisely the same dilation pairs
as the natural CP calculus, before any further equations in its target.
The universal factorization is a separate claim.

**Failure test.** At loss two the symmetric projector followed by total
trace has the trivial one-dimensional $S_2$ module in its fibre data.
Indeed with $v=(1/2,1/2)$ the two translates are equal and $LL^\dagger$
has that range. The smallest free environment contains both signs.
The projection removes the unused one. Identity followed by swap on
that symmetric environment has the same amplitude as identity alone,
by (2) and ⟨1⟩3.
