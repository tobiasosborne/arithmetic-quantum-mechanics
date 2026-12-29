# Can relation ranks force a positive primitive norm?

**P06.10 · v1 · Proposed.** GPT-6.3 Astra, 2026-12-29.
P06.motives@1, the sign and exact radical for all pairs of curves.
This is a proof by section growth, independent of any physical
realization in P08. It does not import an index inequality.

## Growth theorem

**Inputs.** Let $S=C\times D$ with both curves as in
[P06.9](curve-split.md#splitting-theorem), 28928fb.
Let $L$ be a line bundle defined over $k$ of degree zero on fibres
of each projection. Denote the class $c_1(L)\cap[S]$ by $x$ and
its self-intersection degree by $x^2$. Choose very ample lines on each
factor and let $H$ be their exterior product. Choose
$A=H^m$ with positive fibre degrees
$a>2g_C-2,\ b>2g_D-2$ on copies of $C,D$, respectively,
and $\chi(A)>0$. Such a choice uses only the chart data.
Let $E_n=A\otimes L^n$ for integral $n$. Write $h^j$ for the
nonnegative rank of the corresponding Čech subquotient over the field.

**Output.** For all $n\ge1$
$$
 \left|\frac{h^1(E_n)+h^1(E_{-n})}{n^2}+x^2\right|
       \le \frac{2((a+1)(b+1)+|\chi(A)|)}{n^2}.
$$
Thus $x^2\le0$, with equality exactly for $L$ torsion in
$\operatorname{Pic}(S)$. For arbitrary middle arrows over complex
scalars the form of P06.9 is positive definite. In particular P of
P06.2 holds. The natural map from the bidegree-zero rational Picard
space onto the numerical middle Hom is an isomorphism. The space before
the numerical quotient need not have chosen generators.

**Depends.** Proposed P06.9 ⟨1⟩1–4, 6, P06.6
[leading support](leading.md#leading-support-theorem), 8653fff,
⟨1⟩2–4, P06.5 [closing](closing.md#closing-theorem), 500a657,
⟨1⟩3 and 5 for computing ranks and Euler characteristics.
External [D](sources.md#d--degrees-and-divisors-on-curves-and-their-products)
at 28928fb, [C](sources.md#c--local-resolutions-and-ranks) at 500a657,
[K](sources.md#k--support-and-product) at 8653fff and
[F](sources.md#f--regular-local-rings-and-frobenius) at 84bdb19.
The finite-field condition enters the equality proof. No asymptotic
uniformity over varying curves is asserted.

**⟨1⟩1.** The auxiliary $A$ exists and can be found from projective
presentations.

**Proof.** The pair-coordinate embedding in P06.5 ⟨1⟩5 gives the
very ample line $H$. Its two fibre degrees are positive by D.
For large $m$, D, Lemma 16.2 of Cohomology of Schemes, kills higher
cohomology, while any nonzero section of $H$ has nonzero $m$-th
power since $S$ is integral. Thus $\chi(A)>0$. Check the two
degree inequalities and Euler positivity by the polynomial computation
of P06.5 ⟨1⟩5 and the curve degree and genus formulas in D.
The same module calculation applies to a single coherent module on
a projective scheme independently of its occurrence as a Tor sheaf.

**⟨1⟩2.** One has
$$
  \chi(E_n)+\chi(E_{-n})=2\chi(A)+n^2 x^2 .
$$

**Proof.** In the rational group of P06.6 ⟨1⟩2, the character of
$[E_n]+[E_{-n}]-2[A]$ is
$\operatorname{ch}(A)(\exp(nx)+\exp(-nx)-2)$, using D, Chow §45.
On the surface the only surviving term has codimension two and is
$n^2 x\cdot x$. By the filtered isomorphism there, the class lies
in support filtration zero. Euler equals the degree on that filtration
by P06.6 ⟨1⟩4, giving the identity.

**⟨1⟩3.** For all $n\in\mathbb Z$, $h^j(E_n)=0$ when $j\ge2$.

**Proof.** Base change to $\bar k$ preserves the ranks by D. Fix $n$.

> **⟨2⟩1.** Adding one geometric fibre $P$ of either projection to
> $E=E_n(B)$, where $B$ is an effective sum of fibres, induces an
> injection $H^j(E)\to H^j(E(P))$ for $j\ge2$.
>
> **Proof.** A fibre has trivial normal line since it is pulled back
> from a point on the base curve. Other fibres of the same projection
> are equal or disjoint, and each fibre of the other projection meets
> it in degree one. The restriction $E(P)|_P$ therefore has degree
> at least $a$ or $b$, greater than twice the corresponding genus
> minus two. Its $H^1$ vanishes by curve duality in D, since the
> dual line tensored with differentials has negative degree and no
> nonzero section. Higher groups on the curve vanish by the same
> duality. Use the long exact sequence of
> $0\to E\to E(P)\to E(P)|_P\to0$, with the last term pushed from
> the closed fibre, using C.
>
> **⟨2⟩2.** For every $t\ge0$, $H^j(E_n)$ injects into
> $H^j(E_n\otimes H^t)$ for $j\ge2$.
>
> **Proof.** Choose nonzero hyperplane sections on the two factors.
> Their exterior product has divisor a finite sum of geometric fibres
> with multiplicities. Apply ⟨2⟩1 successively, including repeated
> fibres and $t$ repetitions of that sum.
>
> **⟨2⟩QED.** For this fixed $n$, D, Serre vanishing on the proper
> surface with ample line $H$, kills the last groups for sufficiently
> large $t$. No common threshold in $n$ is needed.

**⟨1⟩4.** For every $n$, $0\le h^0(E_n)\le (a+1)(b+1)$.

**Proof.** Over $\bar k$ choose $a+1$ distinct points of $C$
and $b+1$ of $D$. There are arbitrarily many by density of closed
points on the positive-dimensional reduced affine charts, by F.
Evaluate into the direct sum of the one-dimensional fibres on the grid.
If a section vanishes there, its restriction to each selected copy of
$C$ has more than $a$ zeros and is zero by D. Restrict next to
every geometric copy of $D$. It now has more than $b$ zeros and
vanishes. Since $S_{\bar k}$ is reduced and the closed points are
dense, the original section is zero. This proves injectivity and the
bound. Use flat base change in D to return to $k$.

**⟨1⟩5.** The displayed estimate and $x^2\le0$ follow.

**Proof.** Substitute $h^0-h^1$ for Euler by step 3 in step 2.
The difference after division by $n^2$ is
$(h^0(E_n)+h^0(E_{-n})-2\chi(A))/n^2$. Apply step 4 and let
$n\to\infty$. The left sum of first ranks before subtraction is
nonnegative. The ranks are intrinsic subquotient dimensions as in
P06.5 ⟨1⟩3 with the inner and outer limits taken for each fixed
module first.

**⟨1⟩6.** For fixed integer $e\ge0$, the effective divisors on
$S$ over $k$ of $H$-degree at most $e$ form a finite set.

**Proof.** It suffices to bound the possible prime divisors and their
coefficients.

> **⟨2⟩1.** An integral curve $R\subset S$ of $H$-degree
> $d\le e$ satisfies $1\le d$ and
> $h^0(R,H^j|_R)\le (j+1)d$ for $j\ge0$.
>
> **Proof.** Restriction is very ample and has positive degree by D.
> Pick a coordinate section nonzero on $R$, cutting a finite
> subscheme $B$ of length $d$ over $k$. The field
> $H^0(R,\mathcal O_R)$ injects into $H^0(B,\mathcal O_B)$
> since $B\ne\varnothing$. This gives the initial bound. Each
> multiplication by the section has cokernel sheaf a line on $B$
> with $d$ global dimensions by C. Left exactness of sections gives
> the claimed bound by induction.
>
> **⟨2⟩2.** The vector space $H^0(S,H^j)$ has dimension at least
> $(j+1)^2$.
>
> **Proof.** On each factor take two independent coordinate sections,
> possible since the embedding is nonconstant. Their ratio is a
> nonconstant rational function, thus transcendental over the finite
> field. Indeed an algebraic ratio would satisfy $t^{q^u}=t$ for
> some $u$ and hence be constant after geometric extension, violating
> independence by flat base change. Their degree-$j$ monomials
> are independent. The pairwise exterior products are independent on
> the product. On trivializing affine opens they are tensor products
> of two independent families of functions, since restriction of
> sections to dense opens on an integral scheme is injective.
>
> **⟨2⟩3.** All such $R$ are components of finitely many divisors.
>
> **Proof.** Choose $j$ with $j+1>e$. By ⟨2⟩1–2 restriction to
> any such $R$ has a nonzero kernel. The source space is a finite
> set by C and finiteness of $k$. Each nonzero section has a
> proper zero locus and hence finitely many irreducible components.
> Each integral curve contained in it is a component by dimension.
>
> **⟨2⟩QED.** The multiplicities of these finitely many components
> are bounded by $e$, since each has positive degree. On the regular
> surface effective divisors are determined by these prime
> multiplicities by D and local factoriality.

**⟨1⟩7.** If $x^2=0$ then $L$ is torsion.

**Proof.** For any $n\ge1$, step 2 gives a positive sum $2\chi(A)$.
For at least one of the two signs $\epsilon_n$, $E_{\epsilon_n n}$
has positive Euler characteristic, hence a nonzero section over $k$
by step 3. Its effective divisor has $H$-degree
$\deg(c_1(A)c_1(H))$ independent of $n$, because $H$ is a sum
of fibre classes and $x$ has both degrees zero. Step 6 gives equal
effective divisors for two distinct signed integers in this sequence.
Their line bundles are isomorphic, so the nonzero difference of those
integers annihilates $L$. The reverse implication follows immediately
since a torsion line has zero rational first Chern class.

**⟨1⟩8.** The rational and complex arrow conclusions hold.

**Proof.** Let $B_{\mathbb Q}$ be the kernel of the two degree
tests on $\operatorname{Pic}(S)\otimes\mathbb Q$.

> **⟨2⟩1.** The map $B_{\mathbb Q}\to\mathcal N_k(C_1,D_1)$
> with rational coefficients is bijective.
>
> **Proof.** By D every divisor class on this regular integral surface
> is a line class. P06.9 ⟨1⟩4 supplies surjectivity. Clear denominators
> in a kernel element to obtain $L$ of bidegree zero. A numerically
> null class pairs to zero with itself. Step 7 gives torsion and hence
> zero in the rational space.
>
> **⟨2⟩2.** The negative intersection matrix is positive definite on
> every rationally independent finite list in $B_{\mathbb Q}$.
>
> **Proof.** Steps 5 and 7 give strict positivity for every nonzero
> rational combination. By continuity the real quadratic form is
> semidefinite. If it were singular, rational row reduction of its
> rational matrix would produce a nonzero rational kernel vector.
> Thus the real form is positive definite. For complex coefficients
> its Hermitian extension adds the real and imaginary squared lengths.
>
> **⟨2⟩QED.** Extension of Hom commutes with the numerical quotient
> by P06.7 ⟨1⟩7 at 7182838. The form is exactly the one in P06.9
> ⟨1⟩6. Positive definiteness on a finite sum follows by summing
> its entry forms on the diagonal of $a^\dagger a$.

**⟨1⟩QED.** Steps 1–5 give the explicit rank limit and sign. Steps
6–7 identify the integral zero set. Step 8 proves positivity and the
precise rational and complex quotient.

## Costs and boundary

An arbitrary rank $h^1$ in the limit is defined using the same ordered
restriction tests as in P06.5. The proof does not identify a uniform
finite cutoff for that particular rank. The limiting **value** is
computable by the finite Euler procedure on $E_1,E_{-1},A$ using
step 2, or by the closing formula. The argument does not ask a
controller to identify a Frobenius root or a Jacobian.

Only the degree-zero condition makes the grids independent of $n$.
The ample divisor itself has positive self-intersection on a product
and is excluded. On an infinite base the finiteness of the set of
sections used in step 6 would fail. No analogous assertion of torsion
there is intended. The next issue is whether the positive trace gives
integral column multiplicities.
