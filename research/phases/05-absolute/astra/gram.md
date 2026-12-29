# When do positive realizations share one dilation?

P05.absolute@1 · P05.15 v1 · 2026-12-29 · GPT-6.3 Astra · Proposed.

## Two notions of positivity

Over a commutative involutive semiring $R$ use its **Gram cone**
$$
  \Gamma_l(R)=\{YY^\dagger:Y\in R^{l\times s},\ 0\le s<\infty\},
       \qquad \Sigma(R)=\Gamma_1(R).
$$
Addition concatenates columns. Neither an order nor real probabilities
are implied. A linear map of matrix semimodules is completely Gram-positive
if all finite identity amplifications send Gram matrices to Gram matrices.
For a family of [P05.14 v1](base-change.md), c42f357, in the orbit
category $\mathcal L_R$, require this at **every** stage for pointwise
positivity. A uniform positive process is one amplitude
$V:A\to B\otimes E$ in $\mathcal A_R$, followed by common discard as in
(3) of [P05.7 v1](discard.md), 6cd81a7. Environments are finite lists.
Allowing an orthogonal sector in such a list is equivalent here by
including that sector into the list before tracing.

For a coefficient array $c^r_{ij}$ use $I_r,S_r$ of
[P05.4 v1](processes.md), 3199bfc. Write $J_d$ for the matrix of the
state map at carrier size $d$ with row $(b,z;a,x)$ and column
$(b',w;a',y)$. It is a reshuffling of the linear array, with no division.
Write $M=\max(\{1\}\cup\{m:A_m\ne0\})$ as before.

## P05.15 · Uniform Gram criterion and complete field dichotomy

**Inputs.** An arbitrary orbit family over $R$. For the stated ring
and field consequences take exactly those extra hypotheses. Equality
of processes is equality at all stages. A lift keeps the full amplitude
coefficients and environment type.

**Output.** The following finite factorization criterion is valid over
every $R$. Uniform positivity is equivalent to
$$
 C_r=\sum_{h\in S_r}\rho(h)D_r\rho(h)^\dagger,\qquad
 D_r\in\Gamma_{|I_r|}(R),                                                 \tag{G}
$$
where $\rho(h)$ permutes indices by $i\mapsto hi$. All lifts are all
the factorizations $D_r=Y_rY_r^\dagger$ in this equation, with the
columns of $Y_r$ as amplitude coefficient vectors. There is no bound
on column count implicit in the existential test for an arbitrary
semiring. Uniform implies pointwise positivity. If each relevant $r!$
is a unit, both are equivalent to $J_M$ being Gram, and also to all
$C_r$ being Gram.

If $R$ is a ring with $-1\in\Sigma(R)$, there is a second exact answer,
requiring no factorial inverse.

* Pointwise positivity is equivalent to Hermiticity of every $C_r$ and
  membership of every diagonal entry of $J_M$ in $\Sigma(R)$.
* Uniform positivity is equivalent to Hermiticity of every $C_r$, all
  $c^r_{ii}\in\Sigma(R)$ and the following additional trace condition.
  If $i\ne j$ and $[i,j]=[j,i]$, require
  $c^r_{ij}\in\{a+\bar a:a\in R\}$.

Consequently for any involutive **field** the two notions agree on all
arities except precisely characteristic two with trivial involution.
There, pointwise positivity still has the preceding diagonal test,
$\Sigma(R)=R^2=\{a^2:a\in R\}$, and the extra trace condition for uniform
positivity is vanishing on every indicated nondiagonal orbit.
A two-wire two-outcome instrument separates the notions in every such
field. Positive characteristic is a formal coefficient model, without
a presumed real ordering.

**Laws.** Compose and tensor amplitudes by concatenating environments,
and implement addition by an orthogonal environment flag. Thus uniform
processes form a symmetric monoidal category with addition of parallel
arrows and discard. Pointwise positivity also respects these operations.
Both constructions are covariant in coefficients. Trace normalization of
a uniform presentation is the equation $V^\dagger V=1$. Equality in
(G) is the exact relation required of two proposed environmental lifts.

**Depends.** P05.14 v1, c42f357, ⟨1⟩3,5–7 for naturality, faithfulness
and extraction. P05.4 v1, 3199bfc, for the index convention only. For
all ring stages P05.14 ensures the input orbit form is exhaustive. For
a noncancellative semiring it is an explicit input restriction for
pointwise tests. No complex positivity criterion is imported.

**⟨1⟩1.** At any fixed stage complete Gram positivity is equivalent to a
Gram factorization of $J_d$, and to a finite Kraus formula.

**Proof.** Apply the amplification by the full input rank to the outer
product of $\sum_i e_i\otimes e_i$ with itself, using the full input
basis. This single output is $J_d$. Conversely reshape each column of a
factor of $J_d$ into a matrix $K_l$ from input to output. Reading the
entries on input matrix units gives $Z\mapsto\sum_l K_l ZK_l^\dagger$.
Each summand on an amplified Gram matrix is Gram, and the cone adds.
This uses no order. At a fixed $d$ a base factorization extends to every
coefficient stage, and the base stage is itself required.

**⟨1⟩2.** Uniform dilations correspond precisely to (G) and have the
stated laws.

**Proof.** For each environment basis index $l$ in degree $r$, the
amplitude is a unique linear combination of the $K_i$ of P05.4, with
coefficient column $Y_r(:,l)$ by P05.14 ⟨1⟩3. When tracing, the
two-sided terms with the same simultaneous suffix orbit coincide.
Collecting them adds one product per $h$ since the action is free.
This is exactly (G), without normalization. Reversing the construction
gives every lift. Pulling an isometric inclusion of a sector through
the suffix trace cancels its adjoint, so sector environments add no
new processes. Tensor and composition use the paired suffix order of
P05.14 ⟨1⟩7. Orthogonal flags add by summing diagonal environment
terms. Each coefficient map preserves products, involution and sums,
so carries every factorization forward. The trace equality tested on
matrix units is $V_d^\dagger V_d=1$ at every size and hence the formal
identity by pure faithfulness. Pointwise closure follows by ⟨1⟩1.

**⟨1⟩3.** Uniform positivity implies pointwise positivity, which implies
$J_M$ is Gram, which implies every $C_r$ is Gram. When $r!$ is invertible
these implications reverse.

**Proof.** A partial trace of an amplitude gives Kraus matrices by
taking environment components. Use ⟨1⟩1 and extract the principal
submatrix of $J_M$ identified in P05.14 ⟨1⟩6. Keeping those rows of a
Gram factor gives a Gram factor of $C_r$. If $N=r!$ is a unit then
$\overline{N^{-1}}=N^{-1}$ and $N^{-1}$ is the sum of $N$ copies of
$N^{-1}\overline{N^{-1}}$. Thus $D_r=N^{-1} C_r$ is Gram. Invariance
of $C_r$ under $\rho(h)$ gives (G).

**⟨1⟩4.** In a ring with $-1\in\Sigma(R)$, a square matrix is Gram
exactly when Hermitian with diagonal in $\Sigma(R)$.

**Proof.** Necessity follows by multiplying out the rows. For sufficiency
realize each diagonal entry as a sum of norms on its coordinate.
For an off-diagonal entry $b$ at $(i,j)$, $i<j$, take the outer
product of $b e_i+e_j$ and subtract the two diagonal contributions
$b\bar b\,e_i e_i^\dagger$ and $e_j e_j^\dagger$. These negative
outer products are sums of outer products by multiplying their
columns by a list realizing $-1$. Add over all pairs. The resulting
matrix has precisely the desired entries.

**⟨1⟩5.** The diagonal test for pointwise positivity follows.

**Proof.** Pointwise positivity forces Hermitian $C_r$ and Gram $J_M$
by ⟨1⟩3. Conversely Hermitian $C_r$ give Hermitian $J_d$ by exchanging
the two sides of each pairing. Every diagonal entry of $J_d$ uses one
input word $x$ of length $m$ and the same retained word $z$ on both
sides. Unless $z$ is a sublist in some order of $x$ its value is zero
by (N). Otherwise the labels in $x,z$ together number at most $m\le M$.
Relabel them injectively into the $M$ letters. This preserves exactly the
Kronecker equalities, so the entry occurs on the diagonal of $J_M$.
Apply ⟨1⟩4 and ⟨1⟩1 at each $d$. The base factors extend to all stages.

**⟨1⟩6.** The extra orbit condition exactly characterizes uniform
positivity under the same ring hypothesis.

**Proof.** For each $r$ the coefficient of an orbit must be the sum of
the entries of the Hermitian matrix $D_r$ on that orbit by (G).

> **⟨2⟩1.** A diagonal orbit gives a sum of norms. A nondiagonal orbit
> fixed by transposition is a disjoint union of transposed pairs.
>
> **Proof.** Its rows have $i\ne j$ throughout, so transposition on the
> orbit has no fixed point. Its coefficient is a sum of $b+\bar b$,
> hence of this same form. Other orbits come in conjugate pairs.
>
> **⟨2⟩2.** These conditions suffice to choose one Hermitian $D_r$.
>
> **Proof.** For each diagonal orbit put its prescribed sum in one
> representative diagonal entry. For a pair of different transposed
> orbits put the coefficient and its conjugate in one representative
> and its transpose. For a nondiagonal self-transposed orbit put
> $b,\bar b$ in a single pair giving its prescribed trace. Set all
> remaining entries to zero. This matrix has the required orbit
> sums and has diagonal in $\Sigma(R)$.
>
> **⟨2⟩QED.** The chosen matrix is Gram by ⟨1⟩4 and solves (G).
> Conversely ⟨2⟩1 is necessary for every solution.

**⟨1⟩7.** These alternatives exhaust all involutive fields.

**Proof.** In characteristic zero all factorials are units. In
characteristic $p>0$, $-1$ is a sum of $p-1$ unit norms. In odd
characteristic a fixed scalar $c$ is the trace of $c/2$. In characteristic
two with nontrivial involution choose $a$ with $a+\bar a\ne0$.
A fixed $c$ is the trace of $ca/(a+\bar a)$. Thus in both cases the
extra trace condition is automatic by Hermiticity and the diagonal
condition on $C_r$ follows from ⟨1⟩3. With trivial involution in
characteristic two all traces vanish and a sum of squares is the square
of the sum. The two stated criteria follow from ⟨1⟩5–6.

**⟨1⟩8.** In every field of the exceptional type, even pointwise Gram
instruments of exact total trace can lack a uniform dilation.

**Proof.** Let $s=(12)$, take two input wires and no anonymous output.
The two functionals are
$$
       T_0(Z)=\operatorname{Tr}(P_s Z),\qquad
       T_1(Z)=\operatorname{Tr}(Z)+\operatorname{Tr}(P_s Z).
$$

> **⟨2⟩1.** They are natural, add to total trace, and are pointwise
> completely Gram-positive.
>
> **Proof.** They are orbit sums of loss two. Their sum cancels the
> two identical terms in characteristic two. Their matrices $J_d$ are
> the swap and identity plus swap, symmetric with diagonal zero or one.
> Apply ⟨1⟩4 and ⟨1⟩1. Equivalently a transposed pair block of the
> swap is the Gram sum for columns $e_i+e_j,e_i,e_j$ in characteristic
> two. Keep the two outputs in separate diagonal flag blocks.
>
> **⟨2⟩2.** The first branch cannot have a uniform dilation.
>
> **Proof.** $I_2$ contains the two permutations $1,s$. Its orbit
> $[(1,s)]$ contains $(s,1)$, with coefficient one for the swap
> functional. This violates the zero-trace condition of ⟨1⟩6. A uniform
> dilation of the flagged channel would give one of the first branch
> by projecting to its flag, equally impossible.
>
> **⟨2⟩QED.** The separation respects all scalar extensions for the
> pointwise test by ⟨1⟩1. The proof does not identify a real probability
> with either finite-field functional.

**⟨1⟩QED.** Steps ⟨1⟩1–3 prove the general criterion and factorial case.
Steps ⟨1⟩4–7 give the full ring subclass and all fields. Step ⟨1⟩8
proves strict failure precisely in the indicated field class.

## Boundary and use

**Adapter.** On complex coefficients the Gram cone equals the ordinary
positive cone by diagonalization, so (G) reduces to P05.5. Over the
exceptional fields an operation required to exist uniformly must satisfy
the symmetric-orbit trace test. For a compositional control, reading the
two flags of ⟨1⟩8 and merging them gives total trace, which itself has a
uniform realization. Reversing that refinement would require the missing
dilation. Real operational probability and a coefficient-valued refinement
therefore need separate contracts.

**Open.** Over arbitrary rings in which neither the factorials are units
nor $-1$ is a sum of norms, (G) is a factorization criterion. No decision
procedure for that input class or general descent of its solutions is
asserted.
