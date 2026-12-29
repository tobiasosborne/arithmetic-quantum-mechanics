# Can the comparisons fix Haar weights and a unitary Fourier operator?

**P09.18 v1 · Proposed · GPT-6.3 Astra · 29 December 2026.**
Implements the additive measure, test domain and physical regular
representation in GlobalField.measures of P09.adelic@1. Proposed local
inputs are [P09.11](places.md#place-theorem) at 2c57a1b,
[P09.12](absolute.md#composition-and-tests) at e941c55 and
[P09.17](characters.md#local-duality) at 0af29ce. Use ordinary real
Lebesgue integration in metric coordinates. Fourier inversion,
normalisations and the Hilbert-space extension are proved below.

## Statement and domain

**Inputs.** Let $A=\mathbb A_K$ and let $\psi$ be an arbitrary
continuous additive character with perfect pairing $\psi(xy)$ as in
P09.17. Write $A=V\times G$ with $V=\mathbb R^r$ the archimedean
part, counting each complex place twice, and $G$ the restricted
product of finite-residue factors. For a function field $r=0$ and
the place used as rational infinity is included in $G$. Set
$U=\prod_{v\text{ finite}}O_v$. Use the metric coordinates of P09.12
and the following positive measures.

- At a finite place with residue order $q$ and conductor
  $\mathfrak m^d$ in P09.17's convention, take $\mu_v(O_v)=q^{d/2}$.
- For a real character $\mathrm e(bx)$ take $|b|^{1/2}\,dx$.
  For a complex character $\mathrm e(\operatorname{Re}(bz))$ take
  $|b|_{\rm usual}\,d\operatorname{Re}z\,d\operatorname{Im}z$.
- Take their restricted product $\mu$. All but finitely many finite
  factors give $O_v$ measure one by P09.17, Passage to every global
  field ⟨1⟩4.

Let $\mathcal S(A)$ be the complex span of $g\otimes1_{a+H}$, with
$g$ Schwartz on $V$ and $H=\prod_v\mathfrak m_v^{n_v}$ in $G$
for integers $n_v$ zero almost everywhere. At $r=0$ use constants
on the point. The test topology is the locally convex inductive
limit over a compact open bound on the finite support and a compact
open period subgroup in $G$. Here “finite support” refers to the
$G$ variable. At a fixed stage use the finitely many coordinate
Schwartz spaces for cosets of the period subgroup, with seminorms
$\sup_x(1+|x|)^N|\partial^\alpha g(x)|$ for all $N,\alpha$.
Tests occur at some fixed stage. Statements about their dual refer
to continuous complex-linear functionals, meaning continuity on
every stage.

**Output.** $\mu$ is the unique positive self-dual Haar measure.
For tests,
$$
 \mathcal F f(y)=\widehat f(y)=\int_A f(x)\overline{\psi(xy)}\,d\mu(x)
$$
is a continuous automorphism of $\mathcal S(A)$, with
$\mathcal F^2 f(x)=f(-x)$. It extends to a unitary on
$\mathcal H=L^2(A,\mu)$, with inner product linear in the second
slot. For $x,y\in A$ and $a\in A^\times$ put
$$
 T_x f(z)=f(z-x),\qquad M_y f(z)=\psi(zy) f(z),\qquad
 D_a f(z)=|a|_A^{-1/2}f(a^{-1}z),\qquad
 |a|_A=\prod_v |a_v|_v .
$$
The values in the modulus are the normalised ones in P09.12. All
three actions are strongly continuous unitary representations on
their indicated groups, with the idèle topology for $a$. They
preserve the test space and give the P09.1 commutator comparisons.
The unbounded archimedean generators are specified below.

## Haar measure and the dense domain

**⟨1⟩1.** There is an invariant probability on $U$ giving every
coset of an open subgroup its reciprocal index.

**Proof.** Choose a decreasing countable cofinal sequence of compact
open subgroups of the indicated product form inside $U$, starting
at $U$. It exists by P09.11, Converse and calibrations ⟨1⟩1.

> **⟨2⟩1.** Successive finite partitions define the probability.
>
> **Proof.** Split $[0,1)$ at each stage into half-open intervals
> of equal length over the child cosets of each parent. Each real
> parameter selects nested compact cosets with a unique point, by
> trivial intersection of the subgroups. The resulting map is
> measurable since the countable coset basis has measurable preimages.
> Push forward interval length. Each stage has the prescribed masses.
>
> **⟨2⟩2.** These masses determine the measure on Borel sets.
>
> **Proof.** For two candidate measures use their sum as a finite
> reference measure. The sets approximable in symmetric-difference
> measure by the finite partition algebra form a sigma algebra:
> complements preserve errors, finite unions add at most the errors,
> and a countable union is approximated by a finite initial union
> by continuity from below. This contains the countable basis,
> hence every Borel set. Agreement follows by approximation.
>
> **⟨2⟩QED.** Translations permute equal-mass cosets, giving
> invariance by ⟨2⟩2. Every other open subgroup contains a stage
> subgroup and splits into finitely many of its cosets.

**⟨1⟩2.** The product prescriptions define a Haar measure unique
up to a common positive scalar before normalisation.

**Proof.** Multiply the probability in ⟨1⟩1 by
$\prod_{v\text{ finite}} q_v^{d_v/2}$, and translate to each coset
of $U$ in $G$. There are at most countably many such open cosets.
Multiply by the stated Euclidean measure. Each compact set meets
finitely many cosets and has bounded real projection. Positivity on
open sets and invariance follow from the chart formulas.

> **⟨2⟩1.** Measures on bounded chart regions are regular.
>
> **Proof.** Use bounded boxes with rational endpoints times
> partition cosets. Their boundaries have zero measure by Euclidean
> integration, and each can be approximated inside by compact sets
> and outside by open sets. In a bounded compact chart the sets
> admitting such two-sided approximation are closed under relative
> complements and countable unions. For unions use a finite initial
> union for inner approximation by continuity from below, and sum
> outer errors bounded by $\epsilon 2^{-j}$. Hence they contain
> the Borel sets. Exhaust by increasing compact charts with interiors
> covering, splitting into successive bounded pieces for outer
> approximation.
>
> **⟨2⟩2.** Every nonzero locally finite invariant regular measure
> has the same box masses up to a common scalar.
>
> **Proof.** Translate a unit cube times $U$ and partition into
> equal rational subcubes and cosets. Bounded coordinate faces
> have measure zero since they admit arbitrarily many disjoint
> translates inside a fixed compact set. For $r=0$ use $U$ alone.
> Additivity, translation and finite subdivisions fix every rational
> box and coset mass from this one. This mass is finite by compact
> closure and positive by a countable cover by translates.
>
> **⟨2⟩QED.** The approximation argument of ⟨1⟩1 / ⟨2⟩2 on
> bounded pieces extends this agreement to every Borel set.

**⟨1⟩3.** Multiplication by $a\in A^\times$ scales measure of sets by
$|a|_A$.

**Proof.** Only finitely many finite valuations are nonzero since
both $a$ and $a^{-1}$ are integral almost everywhere. A unit sends
the integer ring onto itself, and multiplying by a uniformiser
replaces it by an index-$q$ subgroup. This gives
$\mu_v(\mathfrak m_v^n)=q_v^{d_v/2-n}$. Real scaling and the real
determinant of complex multiplication give the remaining factors
by P09.12, Archimedean factors ⟨1⟩3. Apply ⟨1⟩2 to the translated
measure and evaluate on a product chart.

**⟨1⟩4.** $\mathcal S(A)$ is dense in $\mathcal H$.

**Proof.** Truncate to bounded values on an increasing sequence of
bounded charts, with squared integral of the omitted part tending
to zero. Partition the remaining range into small squares to
approximate by simple functions. On each bounded chart approximate
measurable sets by rational boxes times partition cosets in measure,
using ⟨1⟩1 / ⟨2⟩2 and null changes for completed measures. For
indicators the squared norm error is the measure of the symmetric
difference. Smooth compactly supported real cutoffs approximate each
real box indicator by taking values one away from boundary strips,
zero off the slightly larger box and between zero and one throughout.
For instance use products of one-dimensional transitions made from
$h(t)=\exp(-1/t)$ for $t>0$, zero otherwise, via
$h(t)/(h(t)+h(1-t))$. The strip measures tend to zero.

**⟨1⟩QED.** Steps ⟨1⟩1–4 give the measure, modulus and domain.
Self-duality fixes the remaining common scalar in the next proof.

## Fourier comparison

**Inputs.** The measures, pairing and test domain of the statement.

**Output.** Fourier inversion, continuity, unitarity and uniqueness
of the self-dual measure as asserted.

**⟨1⟩1.** For the finite part and a coset of $H$ one has
$$
 \widehat{1_{a+H}}(y)=
 \mu_G(H)\overline{\psi_G(ay)}\,1_{H^\perp}(y),\qquad
 \mu_G(H)\mu_G(H^\perp)=1 .
$$

**Proof.** Translation by any $h\in H$ preserves the integral over
$H$, forcing it to vanish when $\psi_G(hy)\ne1$. Otherwise the
integrand is constant there. P09.17, Local duality ⟨1⟩1, gives
the exponents $d_v-n_v$ of $H^\perp$, including all exceptional
conductors. Use the measure formula in Haar measure ⟨1⟩3.

**⟨1⟩2.** On $G$ the square is reflection and the map takes each
fixed finite stage to a finite stage.

**Proof.** Integrate ⟨1⟩1 again, using
$(H^\perp)^\perp=H$ and the measure identity. If the original
stage has support in $B_0$ and period $H\subseteq B_0$ of product
form, the transformed support lies in $H^\perp$ with period
$B_0^\perp$. Any compact support and open period fit such a stage.
Both are finite spaces of coset functions.

**⟨1⟩3.** The ordinary Euclidean transform with negative exponential
and Lebesgue measure is continuous on Schwartz space and squares to
reflection.

**Proof.** Denote this transform by $\mathcal F_0$.

> **⟨2⟩1.** Each output Schwartz seminorm is bounded by finitely
> many input seminorms.
>
> **Proof.** Differentiation under the integral multiplies the input
> by a polynomial, with integrable bounds from Schwartz decay.
> Repeated integration by parts expresses products with output
> monomials as integrals of derivatives of those polynomial multiples.
> Boundary terms vanish by the same decay. Bound each integral by
> the corresponding weighted supremum times
> $\int_{\mathbb R^r}(1+|x|)^{-r-1}dx<\infty$.
>
> **⟨2⟩2.** $\mathcal F_0(\exp(-\pi |x|^2))=\exp(-\pi |y|^2)$.
>
> **Proof.** In one dimension the integral at zero is one since its
> square is $\int_0^\infty 2\pi r\exp(-\pi r^2)\,dr=1$ by polar
> integration. Differentiate and integrate by parts to get
> $g'(y)=-2\pi y g(y)$ for the transform $g$. Take products.
>
> **⟨2⟩3.** Inserting $\exp(-\pi\epsilon |y|^2)$ in the second
> transform gives
> $$
>  \int_{\mathbb R^r} f(z)\epsilon^{-r/2}
>    \exp(-\pi|x+z|^2/\epsilon)\,dz .
> $$
>
> **Proof.** For $\epsilon>0$ the double integral is absolutely
> bounded by $\|f\|_1\epsilon^{-r/2}$. Interchange it and use
> ⟨2⟩2 with a real rescaling.
>
> **⟨2⟩QED.** The last expression differs from $f(-x)$ by at
> most $\|\nabla f\|_\infty\sqrt\epsilon
> \int |z|\exp(-\pi|z|^2)dz$. The inserted multiplier tends to
> one and the change in the second transform is bounded by
> $\pi\epsilon\int |y|^2|\mathcal F_0 f(y)|dy$ by ⟨2⟩1.
> This proves inversion, also trivially when $r=0$.

**⟨1⟩4.** The archimedean transform with the stated weights also
squares to reflection.

**Proof.** In real coordinates write the phase as
$\mathrm e(x^{\rm t} B y)$. The real blocks are $[b]$, the complex
blocks for $b=c+id$ are
$\left(\begin{smallmatrix}c&-d\\-d&-c\end{smallmatrix}\right)$.
The matrix is symmetric invertible. The measure is
$|\det B|^{1/2}$ times ordinary volume. The transform is therefore
$|\det B|^{1/2}\mathcal F_0 f(B y)$. In the second integral change
variables by $B$. The determinant cancels, symmetry cancels the
matrix in the phase, and ⟨1⟩3 gives reflection. Invertible linear
changes preserve the seminorm bounds up to constants by the chain rule.

**⟨1⟩5.** The transform preserves the global test space continuously
in both directions and extends unitarily.

**Proof.** On product tests combine ⟨1⟩1–4. At each fixed stage
this is a finite matrix and the archimedean Schwartz transform, with
its explicit seminorm estimates. The square is reflection, hence
the inverse is continuous by the same formulas. For tests $f,g$,
absolute integration gives
$\langle \mathcal F f,g\rangle=\langle f,(\mathcal F g)(-\,\cdot)\rangle$
by symmetry of the kernel. Thus its inverse is its adjoint on that
domain. Complete by the density proved in Haar measure ⟨1⟩4 to
get an isometry with dense and closed range.

**⟨1⟩QED.** The inversion and Hilbert-space assertions follow by
⟨1⟩5. Any other positive Haar measure is a positive multiple by
Haar measure ⟨1⟩2, scaling the square of the transform by the square
of that multiple. Only one gives reflection.

## Operators, domains and composition

**Inputs.** The same pairing and measure. In the archimedean part
write $B$ for the matrix of Fourier comparison ⟨1⟩4 and
$h\in\mathbb R^r$ for a fixed direction, extended by zeros at all
finite places.

**Output.** The representations have the stated continuity, with
$$
 \mathcal F T_x=M_{-x}\mathcal F,\qquad
 \mathcal F M_y=T_y\mathcal F,\qquad
 \mathcal F D_a=D_{a^{-1}}\mathcal F.
$$
For $Q_h$ multiplication by $h^{\rm t} Bz_\infty$ and
$P_h=\mathcal F^{-1}Q_h\mathcal F$ one has
$M_{th}=\exp(2\pi i t Q_h)$ and
$T_{th}=\exp(-2\pi i t P_h)$. Here exponentials of multiplication
operators act pointwise, and those of their unitary conjugates
are defined by the same conjugation. Domains are
$$
 \mathop{\rm Dom} Q_h=\{f\in L^2:(h^{\rm t} Bz_\infty) f\in L^2\},
 \qquad
 \mathop{\rm Dom} P_h=\mathcal F^{-1}\mathop{\rm Dom}Q_h .
$$

**⟨1⟩1.** Each group acts by unitaries preserving $\mathcal S(A)$,
with the adjoints given by the inverse elements.

**Proof.** Translation preserves Haar measure, modulation has
modulus one, and the factor $|a|_A^{-1/2}$ cancels the Jacobian in
the squared norm by Haar measure ⟨1⟩3. Composition on each group
is the ordinary group operation by direct substitution, using
multiplicativity of the modulus. Translations, character multipliers
and invertible linear changes preserve the archimedean Schwartz
space. In the finite part they preserve the class of compactly
supported locally constant functions. For modulation use triviality
on a compact open neighbourhood by P09.17, Local duality and the
integral tail.

**⟨1⟩2.** All three actions are strongly continuous.

**Proof.** Verify on a product test. At the finite places a sufficiently
small neighbourhood of the identity fixes the test for each action.
For translation take a period subgroup. For modulation take the
annihilator of a compact open support bound. For dilation use
units preserving the integral tail and sufficiently deep congruence
subgroups at finitely many places to fix the finitely many cosets.
At infinity, on each bounded ball the transformed functions converge
uniformly by continuity of the test and parameters. In a compact
neighbourhood of the identity their tails are bounded by a fixed
multiple of $(1+|z|)^{-r-1}$, square integrable. First truncate the
tails, then take the parameter limit. Use finite sums and density,
with error at most $2\|f-f_0\|_2$ for the two terms changed on
approximating $f$ by $f_0$.

**⟨1⟩3.** The three Fourier identities and the two normaliser
comparisons hold on the entire space.

**Proof.** In the defining integral for tests shift the variable
by $x$, combine the two characters for $M_y$, or substitute $z=aw$
for $D_a$ and use the Jacobian. These give the displayed formulas.
Direct substitution gives
$$
 M_yT_xM_y^{-1}T_x^{-1}=\psi(xy)1,\quad
 D_a T_x D_a^{-1}=T_{ax},\quad D_a M_y D_a^{-1}=M_{a^{-1}y}.
$$
Extend by continuity from tests. Thus the closed comparisons are
exactly those of P09.1 at f08e495, with character labels identified
by P09.17. In particular with the choices of P09.14 at b0c67e5
the actual unitaries realise its full commutant test. The controlled
unitary comparison with identity on any unit vector gives that
scalar by interference, with the two quadratures obtained by the
two relative phases $1,i$ and the corresponding sign convention.

**⟨1⟩4.** $P_h$ and $Q_h$ are self-adjoint on exactly the displayed
domains and the test domain is a core for both.

**Proof.** Write $q(z)=h^{\rm t} B z_\infty$.

> **⟨2⟩1.** Multiplication by $q$ is self-adjoint on its stated
> domain.
>
> **Proof.** It is symmetric since $q$ is real. For an adjoint
> vector $g$ with image $k$, test against arbitrary $L^2$ vectors
> supported where $|q|\le n$. There $k=qg$ almost everywhere.
> Let $n$ increase to obtain $qg\in L^2$ and equality on the whole
> space. This proves equality of domains.
>
> **⟨2⟩2.** The tests are dense in the graph norm of $Q_h$.
>
> **Proof.** Truncate in the integral of $(1+q^2)|f|^2$ to compact
> chart regions. Approximate there as in Haar measure ⟨1⟩4 with
> supports in a fixed slightly larger compact chart, where the weight
> is bounded. This proves graph-norm density.
>
> **⟨2⟩QED.** The assertions for $P_h$ follow by unitary conjugation
> from ⟨2⟩1–2 and invariance of the test domain.

**⟨1⟩5.** The exponential formulas hold and give the infinitesimal
actions on the stated domains.

**Proof.** Modulation is multiplication by $\mathrm e(tq)$ by
definition. Use ⟨1⟩3 for translation. Difference quotients converge
in $L^2$ on the domain by the bound
$|\mathrm e(tq)-1|/|t|\le2\pi|q|$ and uniform convergence for
bounded $q$. Conversely convergence of the quotients forces bounded
norms, which bound $\int_{|q|\le n}4\pi^2 q^2 |f|^2$ for every $n$
by restriction and the bounded-$q$ limit. Thus the indicated domain
is necessary, and unitary conjugation gives the other. On tests
$P_h=(2\pi i)^{-1}\partial_h$ by integration by parts.

**⟨1⟩QED.** Steps ⟨1⟩1–5 prove the operator and domain assertions.
In particular successive inverse dilations in the third Fourier
identity give the inverse of the direct product dilation, since
$A^\times$ is abelian.

## Character changes and diagnostics

**Inputs.** Replace $\psi$ by $\psi_a(x)=\psi(ax)$ with
$a\in A^\times$. Write $\mu_a,\mathcal F_a$ for the new choices.

**Output.** $\mu_a=|a|_A^{1/2}\mu$ and on tests
$\mathcal F_a f=D_{a^{-1}}\mathcal F f$. Reversal of orientation
reflects the Fourier coordinate.

**⟨1⟩1.** The new weights have the given ratio.

**Proof.** At a finite place the conductor exponent changes from
$d$ to $d-v(a)$. At real and complex places substitute the new
coefficient in the measures of the statement. Multiply these ratios
using the normalised absolute values.

**⟨1⟩2.** The transform and its composition law follow by substitution.

**Proof.** The integral gives
$\mathcal F_a f(y)=|a|_A^{1/2}\mathcal F f(ay)$. A second coefficient
$b$ thus contributes the product $ab$, including the two measure
weights. Identify $L^2(\mu_a)$ with $L^2(\mu)$ by the unitary
$f\mapsto |a|_A^{1/4}f$ when comparing operators. The two scalar
identifications cancel in the transform.

**⟨1⟩QED.** Taking $a=-1$ gives reflection by ⟨1⟩1–2.
For an oriented translation this changes $M_{-x}$ to $M_x$ in
the original modulation coordinates. Magnitudes alone need not
detect that change. Omitting the finite conductor half-power would
make Fourier comparison ⟨1⟩1 fail as soon as the conductor is
nontrivial.
