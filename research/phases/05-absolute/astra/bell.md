# Can exchange alone support a dimension-independent Bell test?

P05.absolute@1 · P05.9 v1 · 2026-12-29 · GPT-6.3 Astra · Proposed.

## P05.9 · Logical controls and sharp three-copy heralding

**Inputs.** Each anonymous complex carrier can be supplied in independent
maximally mixed states. For the two-party test there are three copies
each of $H,K$, with $d=\dim H,e=\dim K$. Treat the carrier types as
independent even when their dimensions agree. Before separation allow
arbitrary joint coherent visible control of local wire permutations,
with controls prepared and finally discarded or read. More generally
allow any CP branch from the six wires to the same six wires natural
under *independent* isometries on both types in all finite sizes. Branches
together are trace-nonincreasing, with a possible classical transcript.
After separation keep only the six wires, transcript and fresh local
controls. No retained shared quantum control, labelled input reference,
communication during settings or further postselection. Local binary
readout effects are natural exchange effects on the respective three
wires. Use the trace and conditional Born convention. Herald **before**
choosing the two independent binary settings at either laboratory.

**Output.** For $a\ge1$ a logical $M_a(\mathbb C)$ occurs on $a+1$
copies at every carrier dimension at least two. For $d,e\ge2$:

* The specific diagonal-sign projection in programme §6 gives CHSH
  $5/2$ with success
  $p_{\rm sign}=(1-d^{-2})(1-e^{-2})/9\ge1/16$.
* A joint instrument using the full two logical sectors gives CHSH
  $2\sqrt2$ with success
  $w=4(1-d^{-2})(1-e^{-2})/9\ge1/4$.
  No protocol in the input class attains that value with larger
  probability on the supplied input.
* In fact for a desired conditional CHSH $\beta\in(2,2\sqrt2]$,
  $$p\le\min\{1,\,w(2\sqrt2-2)/(\beta-2)\}.$$
  This is attained pointwise for a target at least $\beta$ if a classical
  acceptance bias may depend on $w$. The optimal maximal-violation
  protocol is uniform without knowing $d,e$.

If either size is one the tested local exchange theory has no violation.
State preparation is a joint physical resource. These are finite circuit
claims, with no spacelike or loophole-free implementation asserted.

**Laws.** Use
$\mathrm{CHSH}=E_{00}+E_{01}+E_{10}-E_{11}$, each $E$ the conditional
expectation of the product of two $\pm1$ outputs. Effects compress under
isometries. Joint preparation acts covariantly. Maximally mixed inputs
are supplied anew in each size and are not an isometry-natural source.

**Depends.** Local proofs P05.3 v1, [amplitudes](amplitudes.md), fa9e531,
⟨1⟩1–3, P05.4 v1, [processes](processes.md), 3199bfc, ⟨1⟩1–6, P05.5
v1, [positivity](positivity.md), e471c4f, ⟨1⟩1–2, and P05.8 v1,
[instruments](instruments.md), 73177ed, ⟨1⟩1–4 for the local algebras,
joint extension below and physical compiler. No representation tables or
Bell theorems are imported.

**⟨1⟩1.** On $N=a+1$ wires the standard permutation action on the
sum-zero subspace $L\subset\mathbb C^N$ gives matrix units in the
exchange algebra.

**Proof.** Choose a real orthonormal basis of $L$, and let $D(g)$
be the real orthogonal representation in this basis, $G=S_N$.

> **⟨2⟩1.** The average of $D(g) Y D(g)^\dagger$ over $G$ is
> $\operatorname{Tr}(Y)1_L/a$.
>
> **Proof.** The average commutes with the action. Extended by zero
> on the constants it has constant diagonal and constant off-diagonal
> entries by transitivity on ordered distinct pairs. On $L$ it is
> therefore scalar, and trace fixes the scalar.
>
> **⟨2⟩2.** The elements
> $F_{ij}=(a/|G|)\sum_g\overline{D(g)_{ij}}P_g$ satisfy
> $F_{ij}^\dagger=F_{ji}$, $F_{ij}F_{kl}=\delta_{jk}F_{il}$.
>
> **Proof.** Inversion gives the dagger law. Apply ⟨2⟩1 to elementary
> matrices to obtain
> $\sum_g\bar D(g)_{ij}D(g)_{pq}=(|G|/a)\delta_{ip}\delta_{jq}$.
> In the product sum collect the coefficient of $P_s$ and expand
> $\bar D(g^{-1}s)_{kl}=\sum_p D(g)_{pk}\bar D(s)_{pl}$.
> The displayed equality gives the product law.
>
> **⟨2⟩3.** Every evaluation in size at least two contains this block.
>
> **Proof.** Choose orthogonal unit letters $0,1$ for the proof.
> The $N$ words with exactly one $1$ are permuted as the defining
> permutation representation. On their sum-zero subspace the orthogonality
> calculation of ⟨2⟩2 sends $F_{ij}$ to the ordinary matrix unit. The
> construction of $F_{ij}$ itself needs no choice of letters.
>
> **⟨2⟩QED.** The identities and the nonzero image give a faithful matrix
> block. On its support a unitary identification
> $L\otimes\operatorname{ran}F_{11}\to\operatorname{ran}(\sum_i F_{ii})$
> sends $e_i\otimes v$ to $F_{i1}v$, by the matrix unit laws.
> Substitution in the sum gives $P_g F_{ij}=\sum_k D(g)_{ki}F_{kj}$.

**⟨1⟩2.** For three wires, $c=(123)$, the block projection is
$z=(2-P_c-P_{c^{-1}})/3$ and its multiplicity is $m_d=(d^3-d)/3$.

**Proof.** The character of $L$ is the number of fixed letters of $g$
minus one by splitting off the constants. Summing the diagonal units
of ⟨1⟩1 gives the formula for $z$ and shows centrality. A three-cycle
fixes precisely the $d$ constant basis words, giving
$\operatorname{Tr}z=2(d^3-d)/3$. The two diagonal units have equal rank
by ⟨1⟩1. The complementary central projections are the averages of $P_g$
with weights $1/6$ and $\operatorname{sgn}(g)/6$. Their sum is $1-z$
by direct expansion. Multiplication by $P_h$ acts there by $1$ and
$\operatorname{sgn}(h)$ respectively, by reindexing. These projections
are orthogonal since the signs sum to zero. Consequently their local
exchange algebras are scalar on each support.

**⟨1⟩3.** The proposed sign herald is a projection onto a logical
singlet tensored with both multiplicity spaces.

**Proof.** Put $Z=z_H\otimes z_K$ and
$$
     P=Z\,\frac1{6}\sum_{g\in S_3}\operatorname{sgn}(g)
                                      P_g^H\otimes P_g^K .
$$
The average is an orthogonal projector by inversion and multiplication.
It commutes with $Z$ by ⟨1⟩2. On $L\otimes L$ its trace is
$(2^2+2(-1)^2-3\cdot0^2)/6=1$ by the character calculation. The vector
$\psi_-=(e_1\otimes e_2-e_2\otimes e_1)/\sqrt2$ transforms by
$\det D(g)=\operatorname{sgn}(g)$ since the constants contribute
determinant one. It spans that image. The multiplicities are untouched.
Thus the joint branch $P$ has probability $m_dm_e/(d^3e^3)$ on the
specified input, with complementary branch $1-P$. This is $p_{\rm sign}$,
whose minimum on $d,e\ge2$ is at $2,2$.

**⟨1⟩4.** The prescribed swaps give the claimed correlations and violate
the classical bound.

**Proof.** For two $2$-by-$2$ matrices $A,B$ the singlet expectation
of $A\otimes B$ equals
$(\operatorname{Tr}A\operatorname{Tr}B-\operatorname{Tr}(AB))/2$,
since the singlet projector is half identity minus half swap.
A transposition has trace zero on $L$, two equal transpositions multiply
to identity, and two different ones to a three-cycle. By ⟨1⟩2 equal
swaps therefore give $-1$ and different swaps $1/2$. Choose
$(12),(23)$ against $(13),(23)$ in this order. The sum is $5/2$.
For any predetermined signs,
$a_0(b_0+b_1)+a_1(b_0-b_1)$ equals $2$ or $-2$, as only one parenthesis
is nonzero. Convex mixing with a transcript independent of settings
preserves the bound two.

**⟨1⟩5.** A replacement instrument reaches $2\sqrt2$ on the entire
$Z$ branch.

**Proof.** On the two logical factors use the four Kraus operators
$|\psi_-\rangle\langle i,j|$, $1\le i,j\le2$, tensored with identity
on multiplicities and extended by zero off $Z$.

> **⟨2⟩1.** Their squared effects sum to $Z$.
>
> **Proof.** The singlet is normalized. Summing the four basis
> projections gives the logical identity on $Z$. Use $1-Z$ for failure.
> On the specified input the success is
> $4m_dm_e/(d^3e^3)=w$. Its minimum is $1/4$.
>
> **⟨2⟩2.** Joint control implements the instrument at unknown sizes.
>
> **Proof.** The four operators are linear combinations of the products
> of matrix units of ⟨1⟩1. To implement the stacked isometry, apply
> P05.8 ⟨1⟩1–3 with two independent label spaces. Their tensor encodings
> intertwine $P_g^H\otimes P_h^K$ with $L_g\otimes L_h$. The same
> isometry equation holds on the label controls, since both regular
> representations occur in sizes at least three. Decode, discard the
> Kraus index and herald before the setting choice.
>
> **⟨2⟩3.** Take Pauli matrices $Z_2,X_2$ on the first logical factor
> and $-(Z_2+X_2)/\sqrt2,-(Z_2-X_2)/\sqrt2$ on the second.
>
> **Proof.** These are Hermitian involutions by anticommutation, and
> extend by identity on inactive sectors. The singlet identity of
> ⟨1⟩4 gives three correlations $1/\sqrt2$ and the fourth
> $-1/\sqrt2$. All local operators belong to the matrix blocks of ⟨1⟩1.
>
> **⟨2⟩QED.** This uses pre-separation joint preparation. No joint
> resource remains except the prepared wires and classical information.

**⟨1⟩6.** A permitted successful branch can place at most total input
weight $w$ in $Z$.

**Proof.** We justify the restriction even for the larger CP input class.

> **⟨2⟩1.** Each natural joint endoprocess has Kraus amplitudes in the
> span of $P_g^H\otimes P_h^K$.
>
> **Proof.** Fix the second size as a finite control. With equal input
> and output wire counts, P05.4 (N) for the first type has only $r=0$.
> Its coefficients, viewed as linear maps of the second matrix space,
> are obtained by the entry extraction of P05.4 ⟨1⟩6 on the first type.
> This extraction commutes with all second-type isometries. Apply the
> same equal-count formula to those coefficients. The resulting array,
> indexed by pairs $(g,h)$ on each side, is a principal block of the
> joint process matrix at sizes $(3,3)$ by using distinct words on both
> sides. It is positive by complete positivity as in P05.5 ⟨1⟩1. A
> square-root factorization as in P05.5 ⟨1⟩2 gives the asserted Kraus
> form. The same argument for a local scalar readout uses P05.4 with
> $n=n'=0$, giving effects in the local exchange algebra.
>
> **⟨2⟩2.** Every such Kraus amplitude commutes with $Z$.
>
> **Proof.** Apply the centrality in ⟨1⟩2 on the two factors. Summing
> the successful effects gives $\sum K_i^\dagger K_i\le1$. Thus
> $\sum K_i^\dagger ZK_i=Z(\sum K_i^\dagger K_i)Z\le Z$.
>
> **⟨2⟩QED.** Taking the trace against the supplied input bounds the
> total successful weight on $Z$ by $w$, even with a classical transcript.

**⟨1⟩7.** The success versus violation bound is sharp.

**Proof.** Assume positive total success $p$ and include the transcript
in conditioning.

> **⟨2⟩1.** Outside $Z$ the measured CHSH is at most two.
>
> **Proof.** Local effects commute with the three central projections
> of ⟨1⟩2. Off-diagonal sector blocks have zero trace against them.
> In every complementary sector some party's two expectation operators
> are scalars in $[-1,1]$. The other side then supplies two numbers in
> the same interval. The multilinear expression is bounded by its
> maximum on the vertices of the cube, two by ⟨1⟩4. Mix over sectors
> and transcript.
>
> **⟨2⟩2.** Within $Z$ the measured CHSH is at most $2\sqrt2$.
>
> **Proof.** For a pure bipartite vector $\psi$ the two Alice vectors
> $(A_i\otimes1)\psi$ and two Bob vectors $(1\otimes B_j)\psi$ each
> have norm at most one since binary expectation operators are
> contractions. Cauchy–Schwarz bounds the sum by the sum of the norms
> of the sum and difference of Bob's vectors. The parallelogram
> identity and Cauchy–Schwarz give at most $2\sqrt2$. Mix over a
> spectral decomposition for a density and over transcripts.
>
> **⟨2⟩3.** If the conditional value is at least $\beta$ then
> $p(\beta-2)\le w(2\sqrt2-2)$.
>
> **Proof.** Weight ⟨2⟩1–2 by their joint success masses and use ⟨1⟩6.
> In particular $w=0$ excludes a violation even at arbitrarily small
> nonzero success.
>
> **⟨2⟩4.** For $w>0$ the upper bound is attained with a suitable
> acceptance bias.
>
> **Proof.** Use ⟨1⟩5 on $Z$ and otherwise permit an additional success
> with probability $(p-w)/(1-w)$, taking $p$ equal to the displayed
> upper bound. Here $w\le p\le1$ and $w<1$. Record that branch on the
> shared transcript, and there output two constant plus signs for any
> settings. Its CHSH is two. The mixture gives at least the target
> and no post-setting rejection. At $2\sqrt2$ no extra branch is used.
>
> **⟨2⟩QED.** The attainable lower construction and upper estimate agree.

**⟨1⟩QED.** Steps ⟨1⟩1–4 verify the logical block and proposed experiment.
Steps ⟨1⟩5–7 prove the improved sharp attainable bound under the stated
resource restrictions. Dimension one annihilates $z$ by ⟨1⟩2.

## Boundary and use

**Adapter.** P04 receives a heralded instrument and constant gap. If each
of the four conditional correlations is perturbed by less than $1/8$,
the $5/2$ test still exceeds two by the triangle inequality. The success
budget must be charged before conditioning as in P05.8. No nonlocality
can be inferred from exchanging copies without the joint preparation and
independent settings assumptions.

**Failure test.** Retaining a pre-shared visible Bell pair permits a
unit-success violation even when both anonymous carriers are lines.
This changes the allowed resource. The success bound also need not
survive extra fresh anonymous inputs on a failed attempt.
