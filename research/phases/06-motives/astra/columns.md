# How many copies of a cut are observable?

**P06.2 · v1 · Proposed.** GPT-6.3 Astra, 2026-12-29.
P06.motives@1, additive primitive realization, its ambiguity and the
role of multiplicities. Tensor coherence is a separate problem.

## The criterion

**Inputs.** Let $\mathcal A$ be any small complex-linear category with
identity-on-objects conjugate-linear involutive dagger. Use linear cyclic
closings $\tau_X:\operatorname{End}(X)\to\mathbb C$ satisfying
$\tau_X(a^\dagger)=\overline{\tau_X(a)}$. All reverse arrows are
allowed as complementary tests. Assume the trace radical
$\{a:X\to Y\mid \tau_X(ba)=0\ \forall b:Y\to X\}$ is zero.
A zero object may have zero identity. No bound on a hom space is assumed.
Consider two tests on these readings.

* **P.** $\tau_X(a^\dagger a)\ge0$ for every $a:X\to Y$.
* **E.** For every $h=h^\dagger:X\to X$, the formal series
  $$
       D_h(t)=\exp\!\left(-\sum_{n\ge1}\tau_X(h^n)t^n/n\right)
  $$
  terminates. There is no supplied degree, characteristic polynomial
  or root. This is a law to prove. The construction below never uses
  $D_h$ to define the update or to select a spectrum.

**Output.** P and E are necessary and sufficient for a faithful linear
dagger functor $K:\mathcal A\to\mathrm{Hilb}_{\mathrm{fd}}$ with
ordinary unnormalized trace $\tau$. If it exists then
$N_X=\tau_X(1_X)\in\mathbb Z_{\ge0}$,
$\dim K_X=N_X$ and
$\dim\mathcal A(X,Y)\le N_XN_Y$.
The functor is unique up to unitary natural isomorphism. Its complete
unitary natural automorphism group is $\prod_s U(d_s)$ in the notation
below. No assertion of a preferred basis or a preferred tensor functor.

**Depends.** None. A possible producer of the reduced category is
[P06.1](null.md#p061--descent-and-saturation) v1, b5a986f,
steps ⟨1⟩3–5, when the trace hypotheses there hold. This is comparison
only. A negative graded trace must be converted to the trace of the
sector before applying P and E.

**⟨1⟩1.** Existence of the indicated functor implies P and E.

**Proof.** In an orthonormal basis the first test is the sum of squared
absolute matrix entries. For the second, diagonalize the self-adjoint
image of $h$ and use $-\sum_{n\ge1}u^n/n=\log(1-u)$ in formal
series. Each diagonal entry $b$ contributes one linear factor $1-bt$.
For clarity, the finite-dimensional diagonalization used here and below
follows by maximizing the real quadratic form on the compact unit sphere.
At a maximum $v$, first derivatives in directions $w,iw$ for
$w\perp v$ give $\langle w,hv\rangle=0$. Thus $v$ is an eigenvector,
its orthogonal complement is invariant by self-adjointness, and induction
on dimension gives an orthonormal eigenbasis.

**⟨1⟩2.** Under P the forms
$\langle a,b\rangle=\tau_X(a^\dagger b)$ on arrows $X\to Y$
are positive definite.

**Proof.** If the squared length of $b$ is zero, substitute $a+zb$
in P for all complex $z$. Varying magnitude and phase forces
$\tau_X(a^\dagger b)=0$ for every $a$. Dagger is onto the reverse
space. The assumed radical condition gives $b=0$.

**⟨1⟩3.** Every nonzero orthogonal projection $p=p^2=p^\dagger$
has positive integral trace.

**Proof.** By ⟨1⟩2 its trace is its positive squared length. By E,
$D_p=(1-t)^{\tau_X(p)}$ terminates. Its coefficients satisfy
$(n+1)c_{n+1}=(n-\tau_X(p))c_n$ by formal differentiation.
At the last nonzero coefficient this says $\tau_X(p)=n$.

**⟨1⟩4.** Every self-adjoint $h$ satisfies a nonzero polynomial
relation in $\mathcal A(X,X)$.

**Proof.** The following argument requires no uniform degree bound in E.

> **⟨2⟩1.** Write $D_h=\sum_{i=0}^m c_it^i$, $c_0=1$.
> For $n>m$ one has $\sum_{i=0}^m c_i\tau_X(h^{n-i})=0$.
>
> **Proof.** Compare coefficients of $t^n$ in
> $-tD'_h=D_h\sum_{j\ge1}\tau_X(h^j)t^j$.
>
> **⟨2⟩2.** Put $b=\sum_{i=0}^m c_i h^{m+1-i}$. Then $b=0$.
>
> **Proof.** Step ⟨2⟩1 gives $\tau_X(h^k b)=0$ for every $k\ge0$.
> The adjoint $b^\dagger$ is a linear combination of these powers.
> Apply ⟨1⟩2 to $b$.
>
> **⟨2⟩QED.** The relation is monic of degree $m+1$.

**⟨1⟩5.** Each $1_X$ is a sum of at most $N_X$ mutually
orthogonal nonzero projections $p$ with
$p\operatorname{End}(X)p=\mathbb Cp$. Call them minimal.

**Proof.** Start with the empty sum for $1_X=0$. Otherwise split
nonminimal projections as follows.

> **⟨2⟩1.** A nonminimal nonzero projection $p$ has in its corner a
> self-adjoint element $h$ not proportional to $p$.
>
> **Proof.** A nonscalar corner element is the sum of its self-adjoint
> real part and $i$ times its self-adjoint imaginary part. At least
> one of the parts is nonscalar.
>
> **⟨2⟩2.** Left multiplication by $h$ on
> $V=\operatorname{span}(p,h,h^2,\ldots)$ is a finite-dimensional
> self-adjoint operator with at least two distinct eigenvalues.
>
> **Proof.** Use ⟨1⟩4 for finiteness. The adjoint identity follows
> from $(ha)^\dagger=a^\dagger h$ and ⟨1⟩2. If the diagonalization
> in ⟨1⟩1 gave one eigenvalue then its value on $p$ would make
> $h$ scalar.
>
> **⟨2⟩3.** There is a projection $0\ne e\ne p$ in the corner.
>
> **Proof.** Interpolate a real polynomial taking value one on one of
> the finitely many distinct eigenvalues and zero on the others, using
> the product of $(x-b)/(a-b)$ over the other eigenvalues $b$
> for the selected $a$. Evaluate in the corner with unit $p$.
> Its left action on $V$ is the corresponding proper orthogonal
> projection. Evaluation of that action on $p$ is faithful on $V$.
>
> **⟨2⟩QED.** Replace $p$ by $e,p-e$. They are orthogonal,
> remain orthogonal to the other summands and have positive integer
> traces by ⟨1⟩3. Each split raises the number of summands, which is
> bounded by $N_X$ by additivity. The procedure must terminate.

**⟨1⟩6.** For minimal $p$ on $X$ and $r$ on $Y$, the space
$r\mathcal A(X,Y)p$ is zero or one-dimensional. In the latter
case it contains $u$ with $u^\dagger u=p,\ uu^\dagger=r$.

**Proof.** For $0\ne f$ in the corner, $f^\dagger f=a p$ and
$ff^\dagger=b r$ with positive real $a,b$ by ⟨1⟩2–3.
The two ways to evaluate $ff^\dagger f$ give $a=b$.
Set $u=f/\sqrt a$. Every other corner element $v$ is
$u(u^\dagger v)$, a multiple of $u$ by minimality.

**⟨1⟩7.** Nonzero corners define an equivalence relation $s$ on
all minimal projections in all objects. Their trace is constant on
each class, denoted by $d_s$.

**Proof.** Projections, adjoints of the $u$'s and composites of
two such $u$'s witness reflexivity, symmetry and transitivity.
Cyclicity gives $\tau_X(u^\dagger u)=\tau_Y(uu^\dagger)$.

**⟨1⟩8.** Choose one $p_s$ on $X_s$ per class. Set
$M_s(X)=\mathcal A(X_s,X)p_s$ with
$a^\dagger b=\langle a,b\rangle_s p_s$.
These are Hilbert spaces supported on finitely many $s$ at each $X$.
The composition representation is an isomorphism
$$
  \mathcal A(X,Y)\ \longrightarrow\
       \bigoplus_s\operatorname{Hom}_{\mathbb C}(M_s(X),M_s(Y)).
$$

**Proof.** Fix decompositions of $1_X,1_Y$ as in ⟨1⟩5.

> **⟨2⟩1.** For each summand of $1_X$ in class $s$ choose a
> partial isometry $u_i:p_s\to p_i$ as in ⟨1⟩6. They form an
> orthonormal basis of $M_s(X)$.
>
> **Proof.** The scalar product is well-defined by minimality and
> positive by ⟨1⟩2–3. Orthogonality follows from that of the $p_i$.
> Expand $a=1_Xa=\sum_i p_i a$. By ⟨1⟩6 precisely the matching
> corners can contribute, each a scalar multiple of its $u_i$.
>
> **⟨2⟩2.** With $v_j$ chosen likewise for $Y$, the arrows
> $v_j u_i^\dagger$ for matching classes act as the elementary matrices.
>
> **Proof.** Composition with $u_k$ is zero for $k\ne i$ and is
> $v_j$ for $k=i$, by the partial isometry equations.
>
> **⟨2⟩3.** The representation has no kernel.
>
> **Proof.** If $f u_i=0$ for all these basis columns then
> $f=\sum_i f u_i u_i^\dagger=0$.
>
> **⟨2⟩QED.** The bases and matrix units give the direct sum assertion.
> Composition is ordinary multiplication, identities act as identities,
> and $(fa)^\dagger b=a^\dagger f^\dagger b$ gives the adjoint law.

**⟨1⟩9.** Define
$$
     K_X=\bigoplus_s M_s(X)\otimes\mathbb C^{d_s},
     \qquad K(f)=\bigoplus_s (a\mapsto fa)\otimes I_{d_s}.
$$
This is a faithful linear dagger functor with the required traces.

**Proof.** By ⟨1⟩3, ⟨1⟩7–8 these finite sums define a faithful action
on Hilbert spaces. By cyclicity
$\tau_X(u_j u_i^\dagger)=\delta_{ij}d_s$ in each block. This agrees
with the ordinary trace on every matrix unit and thus on all arrows
$X\to X$. Taking the identity gives $\dim K_X=N_X$. Faithfulness
bounds the hom dimension by $N_X N_Y$.

**⟨1⟩10.** All other realizations $L$ have exactly the stated
ambiguity.

**Proof.** At the representatives form $V_s=\operatorname{im} L(p_s)$.
Their dimensions are $d_s$ by the trace identity for orthogonal
projections. On $M_s(X)\otimes V_s$ send $a\otimes v$ to $L(a)v$.

> **⟨2⟩1.** These maps together are unitary onto $L(X)$.
>
> **Proof.** The basis of ⟨1⟩8 / ⟨2⟩1 gives orthogonal isometries on
> the $V_s$ with range projections $L(p_i)$ summing to the identity.
>
> **⟨2⟩2.** The maps are natural and every natural unitary arises by
> choices on $V_s$.
>
> **Proof.** Applying $L(f)$ sends $L(a)v$ to $L(fa)v$.
> Naturality for $p_s$ restricts any unitary transformation to the
> corresponding spaces $V_s$. Naturality for all $a$ then fixes it
> on the spanning vectors $L(a)v$. Conversely arbitrary unitaries
> on the $V_s$ give natural unitaries by this formula.
>
> **⟨2⟩QED.** Identify $V_s$ unitarily with $\mathbb C^{d_s}$.
> The different identifications form precisely the stated product of
> unitary groups.

**⟨1⟩QED.** Necessity is step 1. Steps 2–9 construct the realization
under P and E. Step 10 proves uniqueness and determines its stabilizers.

## Scope and diagnostics

**Adapter.** Minimal projections label subspaces of open histories, with
states in the column $M_s(X)$. A scalar $d_s>1$ requires a multiplicity
space on which no admissible arrow acts. If $d_s=1$ for all classes,
the states themselves are columns with no extra copies. The proof uses
arbitrary exact arrows and the complete test spaces. It gives no stopping
test for a partial enumeration or a sample complexity. A dagger functor
preserving these traces pulls back a realization, so ⟨1⟩10 classifies
the resulting unitary comparisons. It does not choose coherent tensor
constraints for them.

**Diagnostics.** For the one-object algebra $\mathbb C$ with
$\tau(1)=3/2$, P holds but E already fails on the identity. For
$M_m(\mathbb C)$ with usual trace, the regular module has dimension
$m^2$. The column has dimension $m$. Two composable matrix units
$E_{jk},E_{ij}$, applied in that order, act as $E_{ik}$ on columns.
The demand that a central update recover *all* its intertwiners will
distinguish a block of size $m$ from $m$ copies of a scalar block.
