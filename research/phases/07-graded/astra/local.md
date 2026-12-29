# Which local rules fix the signs?

P07.1 · v1 · 2026-12-29 · GPT-6.3 Astra · **Proposed**.
Implements the differential, exchange and chain update fields of
`P07.graded@1` on a specified domain. This is the first part of the opening
goal. The degreewise comparison is a separate obligation.

## Definitions and record

Use a field $k$ of characteristic zero. All spaces and maps here are
algebraic. Degrees are nonnegative, differentials raise degree, and gluing
maps have degree zero. No inner product is used.

* A one-slot history is a covariant functor $L$ from nonempty finite
  ordinals $[p]=\{0,\ldots,p\}$ and increasing injections to $k$-spaces.
  A coface $\partial_i:L^p\to L^{p+1}$ opens one comparison by skipping
  position $i$ in the indexing injection. Arrows are natural linear maps.
  Updates $F$ are endomorphisms of such diagrams, without invertibility or
  positivity assumed. A recalibration is an invertible arrow, transporting
  $F$ by conjugation. Additional base changes are scalar extensions and
  replacement of $F$ by $F^s$, $s\ge1$.
* A local natural rule is linear and natural for **all** these diagrams
  and arrows before an update is chosen. A point test in degree zero is the
  constant function $1$. A simplex test $S_m^p$ consists of functions on the
  strictly increasing maps $[p]\to[m]$, with cofaces given by restricting the
  argument to the indicated face. These are comparison histories with one
  linearly ordered list of $m+1$ possible marks.
* For parallel gluing require extension to **all** nonnegative cochain
  complexes, with ordinary graded tensor spaces, ordinary tensor of
  degree-zero cochain maps and the standard associator and unitors on vector
  spaces. A disk $D_p$ is $k\xrightarrow{1}k$ in degrees $p,p+1$. A spectator
  $k[q]_{\rm here}$ is one line in degree $q$ with zero differential. The
  tensor unit is $k[0]_{\rm here}$. An exchange is a natural degree-zero
  cochain map to the reversed product fixing the tensor of the units.
* The allowed gluing gauge rescales each degree of a single history and
  uses normalized coherent scalar tensor comparisons, specified below.
  Conjugating all arrows transports an update. We keep the grading and
  all markings. No eigenvalue, point count or cohomology space is supplied.

## P07.1 · Local rigidity

**Inputs.** The above domain. Require a natural rule $d$ of degree one
squaring to zero, killing constant degree-zero functions on $S_1$ and
having no positive cohomology on any $S_m$. Require a natural square-zero
differential $D$ on parallel products making the displayed associator and
unitors cochain maps. Tensoring a disk on either side by any spectator must
leave it acyclic. Require an exchange as above.

**Output.** Up to the gluing gauge the unique rules on homogeneous $x,y$
of degrees $p,q$ are
\[
 d^p=\sum_{i=0}^{p+1}(-1)^i\partial_i,\qquad
 D(x\otimes y)=dx\otimes y+(-1)^p x\otimes dy,\qquad
 \tau(x\otimes y)=(-1)^{pq}y\otimes x .
\]
Before gauge, $d^p$ has one arbitrary nonzero common multiplier per row.
The parallel differential is conjugate to the displayed one by a unique
normalized scalar tensor comparison, a symmetric two-cocycle on
$\mathbb N$. Exchange already has exactly the displayed form. Every such
choice works. Updates extend by tensor, commute with the differential, and
compose and change base coherently. This determines the statistics forced
by these tests. It does not force the choice of indistinguishable histories
over labelled ones.

**Dependencies.** None. The extension to all complexes and the tests are
hypotheses on the apparatus. No P05 classification enters the proof.

**⟨1⟩1.** There are universal scalars $a_{p,i}$ with
$d^p=\sum_i a_{p,i}\partial_i$.

**Proof.** In the functor $R_p^j=k[\operatorname{Inj}_{<}([p],[j])]$
with action by postcomposition, expand $d^p(1_{[p]})$ in the basis of
injections to $[p+1]$. For any $x\in L^p$, the arrow $R_p\to L$ sending
$f$ to $L(f)x$ transports this expansion to $d^p x$. Evaluation on the
same identity proves uniqueness.

**⟨1⟩2.** All rows are nonzero multiples of alternating rows.

**Proof.** Use the simplex tests and the independent injections of ⟨1⟩1.

> **⟨2⟩1.** No row vanishes identically.
>
> **Proof.** A zero row $p$ would leave the one-dimensional top of
> $S_{p+1}$ without incoming image or outgoing map, against acyclicity
> there.
>
> **⟨2⟩2.** Row zero is a multiple of $(1,-1)$.
>
> **Proof.** Both cofaces evaluate $1$ to $1$ on the unique edge of $S_1$.
> The point test gives $a_{0,0}+a_{0,1}=0$.
>
> **⟨2⟩3.** A row $p$ with every entry nonzero forces row $p+1$ to alternate.
>
> **Proof.** In $R_p$ the coefficient of the injection omitting $i,i+1$
> in $d^{p+1}d^p(1_{[p]})$ is
> $a_{p,i}(a_{p+1,i+1}+a_{p+1,i})$. There are exactly the two orders of
> omission. Set this coefficient to zero for $0\le i\le p+1$.
>
> **⟨2⟩QED.**
>
> **Proof.** Induct from ⟨2⟩2 using ⟨2⟩3. At each step ⟨2⟩1 rules out a
> zero multiplier.

**⟨1⟩3.** All these rows work and are gauge equivalent.

**Proof.** If the multiplier is $u_p$, conjugate the displayed $d$ by
$g_0=1$, $g_{p+1}=u_p g_p$ on each degree. An arbitrary common nonzero
$g_0$ gives the same conjugation. For the displayed $d$, the coefficient
for omissions $i<j$ is $(-1)^{i+j}+(-1)^{j-1+i}=0$. Constants pass the
edge test. For a cochain $v$ of positive degree on $S_m$, define $hv$ on
a face by inserting $0$ first if absent, and by zero otherwise. On a face
starting with $0$, only the first term of $dh$ survives and returns $v$.
On a face without $0$, the first term of $hd$ returns $v$ and each other
term cancels the corresponding term of $dh$. Thus $dh+hd=1$ in positive
degrees.

**⟨1⟩4.** Every parallel differential has the form
$D(x\otimes y)=A_{pq}\,dx\otimes y+B_{pq}\,x\otimes dy$ with both
coefficients nonzero and $A_{p0}=B_{0q}=1$.

**Proof.** Map $D_p,D_q$ to the two factors by sending the bottom vectors
to $x,y$ and their tops to $dx,dy$. In the product of disks only the
two stated positions occur one degree above the bottom. Naturality
transports their coefficients. Specializing each factor in turn to a
spectator proves nonvanishing, since an acyclic two-term complex of lines
has nonzero differential. The unitors give the two normalizations.

**⟨1⟩5.** There is a unique array $t_{pq}$ with $t_{00}=1$ conjugating
the displayed parallel differential to $D$ by a scalar on each bidegree.

**Proof.** Starting at $(0,0)$ impose
\[
 t_{p+1,q}=A_{pq}t_{pq},\qquad
 t_{p,q+1}=(-1)^p B_{pq}t_{pq}.
\]
The two routes around a square agree since on the disk product the
coefficient of $dx\otimes dy$ in $D^2$ is
$A_{pq}B_{p+1,q}+B_{pq}A_{p,q+1}=0$. Every monotone path can be sorted
by adjacent interchanges of unlike steps, so the definition is independent
of the path. By ⟨1⟩4 all scalars are nonzero and $t_{p0}=t_{0q}=1$.
The recursions are exactly the cochain map equations.

**⟨1⟩6.** The array obeys
$t_{p+q,r}t_{pq}=t_{p,q+r}t_{qr}$ and is symmetric.

**Proof.** Compare both bracketings of three disk products.

> **⟨2⟩1.** The quotient of the two indicated products is identically one.
>
> **Proof.** Each product conjugates the standard three-term differential
> (signs $1,(-1)^p,(-1)^{p+q}$) to the same differential by ⟨1⟩5 and the
> associator hypothesis. Their ratio therefore commutes with the standard
> differential. On bottom vectors of triples of disks the three outgoing
> terms are independent, so the ratio agrees at every pair of adjacent
> triples. It equals one at the origin.
>
> **⟨2⟩2.** There are scalars $s_p$ such that $t_{pq}=s_{p+q}/(s_p s_q)$.
>
> **Proof.** Choose $s_0=1$ and any $s_1\ne0$, then
> $s_{p+1}=s_p s_1 t_{p,1}$. The formula holds at $q=0$ by normalization
> and advances from $q$ to $q+1$ by ⟨2⟩1 with $r=1$.
>
> **⟨2⟩QED.**
>
> **Proof.** The equation is ⟨2⟩1 and the expression in ⟨2⟩2 is symmetric.

**⟨1⟩7.** Exchange is forced, including its sign on two odd factors.

**Proof.** By symmetry in ⟨1⟩6 the scalar comparisons cancel on a
bidegree flip. On two disks the bottom of the reversed product is a single
line, so naturality as in ⟨1⟩4 forces a scalar $c_{pq}$ times that flip on
every product. In standard gauge, matching the two independent outgoing
terms in the cochain map equation gives
$c_{p+1,q}=(-1)^q c_{pq}$ and $c_{p,q+1}=(-1)^p c_{pq}$.
From $c_{00}=1$ this gives $(-1)^{pq}$.

**⟨1⟩8.** Conversely the displayed rules, with the specified scalar
changes, define coherent symmetric products.

**Proof.** In standard gauge the two mixed terms in $D^2$ have opposite
signs and the other terms use $d^2=0$. A spectator leaves a disk with
differential $\pm1$. The three-term signs in ⟨1⟩6 give associativity.
The unitors use sign $+1$ on the unit. The exchange satisfies the two
recursions in ⟨1⟩7, squares to the identity and obeys the two block
exchange laws by distributivity of $pq$ over addition in both variables.
The cocycle of ⟨1⟩6 transports these equalities through the tensor
comparisons. Conjugation of the one-slot complex in ⟨1⟩3 transports its
tensor powers by tensoring that conjugation.

**⟨1⟩9.** The rules are compatible with all the stated arrows and changes
of base.

**Proof.** A one-slot arrow commutes with every coface and hence with $d$.
Tensoring these maps preserves degrees, so commutes with $D$ and intertwines
exchanges by their formulas. Tensor of identities is the identity and
tensor of composites is componentwise composition on pure tensors.
Thus $(F^s)^{\otimes n}=(F^{\otimes n})^s$, with the empty tensor carrying
the identity. Applying a field extension to the finitely many coefficients
in each formula gives the same formulas over the extension. The comparison
identities commute on pure tensors, which span.

**⟨1⟩QED.**

**Proof.** Steps ⟨1⟩1–3 give the one-slot classification. Steps ⟨1⟩4–8
give the parallel classification and coherence, and ⟨1⟩9 gives functoriality.

## Boundary and diagnostics

* The unsigned flip on $D_1\otimes D_1$ fails on the bottom vector by
  ⟨1⟩7. Moving a degree-one wire across degrees one and two in succession
  has sign $(-1)^1(-1)^2=(-1)^3$, the block law of ⟨1⟩8.
* The extra test on the point is essential to this argument. Naturality on
  a single supplied diagram need not give the representable probes of
  ⟨1⟩1. Irregular weights on a restricted set of histories have not been
  classified here.
* The adapter to absolute exchange needs a coherent degree tag. Ordinary
  exchange followed by the conditional phase $(-1)^{pq}$ has the required
  matrix. The existence of such a controlled operation on the given
  histories, and a physical realization of the cuts themselves, remain
  separate hypotheses.
* This proof uses no external result. The ordered cuts are an extra
  structure. The problem of constructing them from the laboratory
  comparisons remains open.
