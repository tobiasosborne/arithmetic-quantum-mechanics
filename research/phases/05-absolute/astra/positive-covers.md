# Which covers preserve genuine Gram positivity?

P05.absolute@1 · P05.22 v1 · 2026-12-29 · GPT-6.3 Astra · Proposed.

## A finite-system condition on the coefficient comparison

Use commutative involutive semirings $R,S$ and an involution-preserving
unital map $f:R\to S$. Say **HGram** holds if for every finite number of
equations of the form
$$
 b_\alpha+\sum_{ij}a_{\alpha,ij}G_{ij}
   =d_\alpha+\sum_{ij}c_{\alpha,ij}G_{ij},                              \tag{11}
$$
with all constants and coefficients in $R$ and one matrix variable
$G$ of any finite size, existence of a solution
$G\in\Gamma_n(S)$ implies a solution in $\Gamma_n(R)$.
The cone $\Gamma_n$ consists of finite matrix products $YY^\dagger$ as
in [P05.15 v1](gram.md), 8154aa7. An **anisotropic** base in this note
means that every finite equation $\sum_i a_i\bar a_i=0$ forces all $a_i=0$.

## P05.22 · Universal positivity detection from scalar tests

**Inputs.** Arbitrary $f$ as above. Use HGram for sufficiency. For the
converse assume that $R$ is an anisotropic *ring*. The source of a base
change $R\to D$ need not be a field. In the converse it is enough to
allow $D$ finite free as an $R$-module, with a possibly nonreduced
multiplication.

**Output.** HGram implies Hlin, is closed under identity, composition
and arbitrary coefficient base change, and has the following consequences.

1. Projection sectors $\mathcal K$ have effective descent, including
   the metric and all coherent control comparisons. Compatible families
   of uniform and of pointwise completely Gram-positive arrows each
   descend in their own calculus. The same holds for finite instruments
   and their unnormalized trace equalities.
2. At every base change $R\to D$, a scalar $q\in D$ is a sum of norms
   whenever its image in $S\otimes_R D$ is a sum of norms.
3. For an anisotropic ring base, consequence 2 on **finite free**
   changes is already equivalent to HGram. In fact it suffices to test
   the case in which the image of $q$ is a *single* norm. Thus this
   criterion is sharp for descent that must work on all further stages,
   already for scalar arrows whose two pullbacks agree.
4. If $S$ has a finite presentation as an $R$-semimodule with generators
   including $1$, HGram is equivalent to a unital $R$-linear retraction
   $\tau:S\to R$ commuting with involution for which applying $\tau$
   entrywise sends $\Gamma_n(S)$ to $\Gamma_n(R)$ for every $n$.
   This last criterion takes only the finite presentation and a finite
   Gram factorization problem, with no bound assumed on factor length.

**Laws.** The cover test is made on scalars before specifying the physical
experiment. Coefficient extension is covariant, pullback on affine bases
contravariant. Descent of maps uses operational equality. Existence of a
global dilation is asserted when local ones exist, with no claim that an
arbitrary choice of local Kraus frame itself descends. At a compatible
fixed dilation, the frame and its own overlap data can also be descended
as a sector and amplitude.

**Depends.** Local proofs P05.19 v1, [descent](descent.md), b784f85,
⟨1⟩1–6 for semimodule descent and finite tensor congruences. P05.20 v1,
[sectors](sectors.md), 615f31e, ⟨1⟩1–5 for Hermitian descent and the
embedding criterion. P05.21 v1, [local positivity](local-positivity.md),
2d1a330, ⟨1⟩1–5 for linear and Hermitian gluing. P05.15 v1, 8154aa7,
⟨1⟩1–2 for the matrix and orbit tests. The proof of necessity below
does not assume any order completeness or extension theorem for states.

**⟨1⟩1.** Testing HGram on systems with a rank-one solution over $S$
is sufficient. HGram implies Hlin.

**Proof.** Write any Gram solution as
$G_{ij}=\sum_l y_{il}\bar y_{jl}$. For a larger variable $F$ indexed
by $(i,l)$ substitute $G_{ij}=\sum_l F_{(i,l),(j,l)}$. The given
solution now comes from one column listing the $y_{il}$. An arbitrary
Gram solution of the larger system contracts to a sum of principal
Gram blocks and hence gives the required smaller solution. A zero
factor can use one zero column. For Hlin, list a given solution
$s_1,\ldots,s_n$ to the ordinary linear equations and put $s_0=1$.
Use $G_{i0}$ in place of each variable and impose $G_{00}=1$.
The rank-one solution $s s^\dagger$ proves the assertion.

**⟨1⟩2.** HGram survives arbitrary coefficient extension.

**Proof.** Fix $R\to D$ and a finite system over $D$ with a rank-one
solution $z z^\dagger$ over $S\otimes_R D$. Write
$z_i=\sum_l s_l\otimes v_{il}$ using a common finite list in $S$ and
$v_{il}\in D$. Put $s_0=1$, adding a zero coefficient when needed.

> **⟨2⟩1.** All given equations admit finite congruence chains in
> $S\otimes_R D$ after expanding the products in the solution.
>
> **Proof.** Their terms are sums of
> $s_l\bar s_j\otimes v_{il}\bar v_{kj}$ times known $D$ scalars, and
> constants $1\otimes d$. Use the construction of the underlying tensor
> semimodule in P05.19 ⟨1⟩1 / ⟨2⟩1. Its induced multiplication of
> elementary tensors is the semialgebra tensor product by distributivity
> and balancing.
>
> **⟨2⟩2.** Extend the list $(s_l)$ to include every first factor of
> those chains. Find $F\in\Gamma(R)$ indexed by this list with
> $F_{00}=1$ such that replacement of a first factor $s_l$ by $F_{l0}$
> preserves the chains and sends each original product $s_l\bar s_j$
> to $F_{lj}$.
>
> **Proof.** Impose all finite additive and $R$-linear requirements
> of the chains on $F_{l0}$ as in P05.19 ⟨1⟩1 / ⟨2⟩2. Also impose
> $F_{a0}=F_{lj}$ for each original product $s_a=s_l\bar s_j$.
> The outer product of the extended list solves these equations over
> $S$. Use HGram. Repeated scalar occurrences use the same index, or
> impose equality of their entries explicitly.
>
> **⟨2⟩3.** A solution over $D$ is $v F v^\dagger$ with $v$ extended
> by zero columns for newly introduced factors.
>
> **Proof.** Use the image of $F$ in $D$. It is Gram. Its contraction
> has entries $\sum_{l,j}v_{il} F_{lj}\bar v_{kj}$, exactly the
> translated products of ⟨2⟩2. The translated chains prove (11) in
> $R\otimes_R D=D$.
>
> **⟨2⟩QED.** Step ⟨1⟩1 now gives HGram over $D$. Identity is immediate.
> For composites, descend each system first along the later comparison,
> then along the earlier one. Setting $n=1$ and prescribing $G_{11}=q$
> gives consequence 2.

**⟨1⟩3.** An HGram cover descends projection systems and both positive
arrow calculi.

**Proof.** First descend the underlying Hermitian objects and arrows
by P05.19–21.

> **⟨2⟩1.** For a glued degree over $B=R[S_m]$ write $P$ as a retract
> of $B^l$ with maps $i:P\to B^l$, $a:B^l\to P$, $ai=1$. The form
> $h(ax,ay)$ on the list is represented by a matrix $H$ over $B$.
> A local isometric embedding of $P_S$ into a standard module gives
> $H_S=W^\dagger W$ for a rectangular matrix over $S[S_m]$.
>
> **Proof.** Compose the local embedding with $a_S$ and take its
> columns. Conversely any such factorization over $R$ yields the
> isometric embedding $Wi$ on $P$.
>
> **⟨2⟩2.** Such a Gram factorization descends.
>
> **Proof.** Writing $W_{ki}=\sum_g w_{ki,g}g$, the coefficient
> of $\sigma$ in $(W^\dagger W)_{ij}$ is
> $\sum_{k,g}\bar w_{ki,g} w_{kj,g\sigma}$. These are fixed sums
> of entries of a scalar Gram matrix indexed by $(i,g)$, with rows
> $(\bar w_{ki,g})_k$. The prescribed coefficients of $H$ impose
> (11). Conversely the columns of any solving scalar Gram factor
> reconstruct such a $W$ by conjugation. HGram gives the global
> factorization. Apply P05.20 ⟨1⟩1.
>
> **⟨2⟩3.** At the glued objects, pointwise and uniform Gram arrows
> descend with the claimed strength.
>
> **Proof.** Embed the resulting sectors into standard lists and
> take the prescribed corners. P05.21 ⟨1⟩1 glues the linear maps and
> detects orbit membership for the uniform case. At each rank,
> prescribing the entries of $J_d$ is (11), so pointwise factorizations
> descend separately by P05.15 ⟨1⟩1. For a uniform factorization
> the equations (G) of P05.15 are linear equations on the unknown
> Gram entries, one loss at a time. HGram supplies their solutions
> over $R$, and P05.15 ⟨1⟩2 gives one uniform amplitude. Compress it
> back to the required sectors. Each existing projection to a
> summand, sum of unnormalized branches and trace equality descends
> by the same faithful coefficient test. A compatible chosen environment
> with its own unitary cocycle descends by ⟨2⟩1–2 and its specified
> amplitude by P05.20 ⟨1⟩4.
>
> **⟨2⟩QED.** The construction gives the object and arrow witnesses,
> and all comparison maps by full faithfulness of linear descent.
> Uniqueness concerns the descended operations with markings. A fresh
> Gram solution can choose a different environment.

**⟨1⟩4.** For an anisotropic ring base, scalar norm reflection after the
stated finite free changes implies HGram.

**Proof.** By ⟨1⟩1 it suffices to take a rank-one solution from
$s_1,\ldots,s_n\in S$. By subtraction write the desired equations as
$$
        \sum_{ij}a_{\alpha,ij}G_{ij}=b_\alpha,\qquad
                        G_{ij}=s_i\bar s_j\quad\text{over }S .
$$
We will require only one scalar norm descent.

> **⟨2⟩1.** Define a finite free commutative involutive $R$-algebra
> $D=R\oplus V\oplus W$ as follows. In degree one use free generators
> $x_i,y_i$ exchanged by the involution. In degree two use
> $u_\alpha,v_\alpha$ also exchanged. Put
> $$
> x_i y_j=\sum_\alpha
>       (a_{\alpha,ij}u_\alpha+\bar a_{\alpha,ji}v_\alpha),
> \qquad x_i x_j=y_i y_j=0 .
> $$
> All products of degree greater than two vanish.
>
> **Proof.** Multiplication extends bilinearly and symmetrically.
> Products of three positive-degree generators vanish in either
> association. Exchanging the generators and conjugating coefficients
> sends the formula for $x_i y_j$ to the formula for $x_j y_i$.
> Thus $D$ is of the required type.
>
> **⟨2⟩2.** The scalar
> $q=\sum_\alpha(b_\alpha u_\alpha+\bar b_\alpha v_\alpha)$
> becomes a single norm in $S\otimes_R D$.
>
> **Proof.** Multiply $\sum_i s_i\otimes x_i$ by its conjugate.
> The $u_\alpha$ coefficients are $b_\alpha$ by the system.
> The $v_\alpha$ coefficients are their conjugates by reversing the
> two indices.
>
> **⟨2⟩3.** Any expression $q=\sum_l z_l\bar z_l$ over $D$ supplies
> a Gram solution of the original system over $R$.
>
> **Proof.** Degree zero forces a sum of norms of the constant terms
> to vanish. Anisotropy of $R$ makes each such term zero. Thus only
> degree-one parts of $z_l$ contribute. Write them
> $\sum_i(r_{li}x_i+t_{li}y_i)$. Equating coefficients of the
> $u_\alpha$ gives the system with
> $G_{ij}=\sum_l(r_{li}\bar r_{lj}+\bar t_{li} t_{lj})$.
> These are the Gram entries of the rows obtained by concatenating
> $(r_{li})_l$ with $(\bar t_{li})_l$. No unknown degree-two term
> survives because the constants vanish.
>
> **⟨2⟩QED.** Scalar reflection applied to ⟨2⟩2 yields the desired
> solution via ⟨2⟩3. If HGram fails, the same construction gives a
> base change and a specific scalar locally a single norm and globally
> outside the norm-sum cone. For Hlin maps its descent as a *linear*
> scalar is unique by P05.19.

**⟨1⟩5.** The finite-presentation retraction criterion is equivalent.

**Proof.** A retraction of the stated kind applied entrywise to any
solution preserves all equations (11). For the converse use generators
$s_0=1,s_1,\ldots,s_k$ of $S$ as $R$-semimodule and a finite set of
relations presenting them.

> **⟨2⟩1.** Impose $G_{00}=1$, the presenting relations on
> $(G_{i0})_i$, and for each chosen expression
> $s_i\bar s_j=\sum_l c_{ijl}s_l$ impose
> $G_{ij}=\sum_l c_{ijl}G_{l0}$.
>
> **Proof.** These are finitely many equations of type (11) solved
> by $s s^\dagger$. HGram gives such a matrix $G$ over $R$.
>
> **⟨2⟩2.** Set $\tau(s_i)=G_{i0}$. This defines the required
> retraction.
>
> **Proof.** The presentation gives a well-defined linear map and
> the unit identity fixes $R$. The product equations give
> $\tau(s_i\bar s_j)=G_{ij}$. Taking $i=0$ proves compatibility
> with the involution by Hermiticity. For any column of elements of
> $S$ written $v s$ with scalar matrix $v$ over $R$, applying $\tau$
> to its outer product gives $v G v^\dagger$, which is Gram. Sum over
> columns for the general claim.
>
> **⟨2⟩QED.** The equivalence follows, without requiring the retraction
> to be multiplicative.

**⟨1⟩QED.** Steps ⟨1⟩1–3 prove the cover laws and effective positive
descent. Step ⟨1⟩4 proves scalar necessity and sufficiency at every
anisotropic ring base. Step ⟨1⟩5 gives the retraction criterion. No
anisotropy of the auxiliary algebra $D$ was used.

## Boundary and use

**Adapter.** For $\mathbb R\to\mathbb C$ with complex conjugation,
$\operatorname{Re}$ is a suitable retraction. On a column $x+i y$,
the real part of its outer product is $xx^t+yy^t$. Thus this comparison
and all of its scalar base changes satisfy HGram. For the trivial
involution over $\mathbb Q[i]$ the negative scalar $-1$ is a norm
and the comparison from $\mathbb Q$ fails. This distinction must be
kept when a P11 coefficient embedding is used in a positive model.

**Open.** Anisotropy in ⟨1⟩4 excludes a nonzero constant list of zero
total norm. No converse from scalar reflection alone is asserted for
all nonanisotropic bases. HGram itself remains sufficient there. A
specific positive scalar rule also needs the physical readout hypotheses.
