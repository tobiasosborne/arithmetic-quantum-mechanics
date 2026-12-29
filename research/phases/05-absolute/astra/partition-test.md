# Which residual partition tables survive arbitrary scalar stages?

P05.absolute@1 · P05.17 v1 · 2026-12-29 · GPT-6.3 Astra · Proposed.

## Scalar tests

Use [P05.16 v1](residual.md), 58fd863. Fix a balanced table $t$ on $r$
positions of each kind. Call a balanced partition *fine* when each block
contains exactly one ket and one bra position. Write
$$
      s_\pi=\sum_{\substack{\nu\text{ fine}\\\nu\preceq\pi}}t_\nu ,
$$
where $\nu\preceq\pi$ means that every block of $\nu$ lies in one block
of $\pi$. The table $s$ is precisely the ordinary pairing formula agreeing
on fine words. For an element $a\in R$ write
$$
   x\sim_a y\quad\Longleftrightarrow\quad
       (\exists L\in\mathbb N)\ x+La=y+La.
$$
This is an additive congruence by adding witnesses. In its quotient
addition of $a$ cancels by increasing the witness by one.

For a block $B$ of $\pi$ containing $k$ slots of each kind, and an
ordered positive composition $\mathbf b=(b_1,\ldots,b_q)$ of $k$,
let $A_{\pi,B}(\mathbf b)$ be the sum of the $t$-values obtained as
follows. Label the ket positions of $B$ and independently its bra
positions by $1,\ldots,q$, using each label $j$ exactly $b_j$ times
on **each** list. Replace $B$ by these labelled blocks, forget the
labels when looking up $t$, and count each pair of assignments in the
sum. The other blocks remain unchanged. Set
$D(\mathbf b)=k!/\prod b_j!$ as an ordinary integer, used by repeated
addition. Zero parts in auxiliary formulas are simply omitted.

## P05.17 · Exact finite scalar reduction

**Inputs.** An arbitrary commutative involutive semiring $R$ and one
table $t$ as above. Write $K(R)$ for its universal ring of differences,
possibly the zero ring. Two elements $a,b$ have the same image there
exactly when $a+c=b+c$ for some $c\in R$. Indeed one forms formal pairs
$(a,b)$ modulo $a+d+u=b+c+u$ for a common $u$ when comparing to $(c,d)$.
The usual sum, product of differences and involution are well defined
by distributivity, and the inverse interchanges the pair. This
construction will only be used to cancel terms with additive inverses.

**Output.** The invariant equation (I) of P05.16 holds if and only if
the following two tests hold.

1. For every balanced $\pi$, $t_\pi=s_\pi$ in $K(R)$.
2. For every $\pi,B,\mathbf b$ as above,
   $$
       A_{\pi,B}(\mathbf b)\ \sim_{t_\pi}\ D(\mathbf b)t_\pi.             \tag{7}
   $$

Thus the entire linear coefficient-site problem at any prescribed
arities has finitely many parameters and finitely many scalar equations
with existential stabilizers. This is a mathematical criterion.
For a finite semiring it is an effective finite test since the multiples
of each element eventually repeat. No decision procedure for an arbitrary
semiring presentation is assumed.

**Laws.** Use the two-sided routing rules of P05.16. Extending coefficients
preserves the displayed equalities with the same witnesses. A composed
test can therefore be evaluated in either coefficient order.

**Depends.** Local proofs P05.16 v1, 58fd863, ⟨1⟩3–5 for (I) and its
adapter, and P05.14 v1, [base change](base-change.md), c42f357,
⟨1⟩4–6 applied only after extension to $K(R)$.

**⟨1⟩1.** Ring extension forces test 1.

**Proof.** By (I) the residual functional remains invariant after every
extension to the ring of differences and all its further algebras.
P05.14 supplies the orbit formula there, with each coefficient determined
by a fine word. Evaluation on a word of pattern $\pi$ sums precisely the
compatible fine pairings. If $K(R)$ is zero the equality is automatic.

**⟨1⟩2.** Invariance for disjoint splits of a single source letter is
equivalent to (7).

**Proof.** A disjoint split replaces that coordinate by $q$ private rows.
The ket entries on the rows may be one and the bra entries
$w_1,\ldots,w_q$ with $\sum w_j=1$. All other coordinates are embedded
unchanged. For the block $B$ of that source letter, (I) says
$$
   F(\mathbf w)=\sum_{|\mathbf b|=k} A_{\pi,B}(\mathbf b)\mathbf w^{\mathbf b}
                  =t_\pi .
$$
Here allow zero parts, retaining the actual list of nonempty labels.
Unbalanced source words cannot become balanced under disjoint refinements.

> **⟨2⟩1.** With $S=w_1+\cdots+w_q$, the identity at every such split
> over every semialgebra holds exactly if for some $L\ge0$
> $$
>             S^L F=S^L t_\pi S^k                                      \tag{8}
> $$
> as formal polynomials.
>
> **Proof.** The forward implication uses the universal relation $S=1$.
> To justify it without cancellation, take homogeneous polynomials at
> each degree and identify a polynomial $P$ with $SP$ one degree higher.
> Two representatives are equal if they agree after lifting to a common
> degree. Addition is by lifting to equal degree and multiplication
> uses the sum of degrees. Lifting a factor lifts the result, so the
> operations are well defined, with the original constants in degree
> zero. The classes of $w_j$ have sum one. Evaluating $F=t_\pi$ in
> this semialgebra gives exactly (8). Conversely evaluate (8) at any
> split and use $S=1$.
>
> **⟨2⟩2.** Identity (8) implies (7) for all $q$-tuples of total $k$.
>
> **Proof.** Set $a=t_\pi$ and work modulo $\sim_a$. Induct downwards
> on $b_1$ starting at $k$, where no split occurs. Take the coefficient
> of $\mathbf w^{\mathbf b+L e_1}$ in (8). Among terms indexed by
> $\mathbf c$ on the left with $\mathbf c\le\mathbf b+L e_1$ the only
> one with $c_1\le b_1$ is $\mathbf c=\mathbf b$, with multiplier one.
> The rest have $c_1>b_1$. Replace their coefficients by
> $D(\mathbf c)a$ using induction. The right side, expanded as
> $S^L(a S^k)$, has exactly the same other terms. These are multiples
> of $a$, cancellable in the quotient. This gives (7).
>
> **⟨2⟩3.** Conversely (7) implies (8) for every finite number $q$ of
> split rows, even when $q>k$.
>
> **Proof.** Let $N$ be the maximum of the finitely many witnesses of
> (7) for this block after dropping zero parts. Choose $L\ge N+1$ with
> $L+k>qk$. For a coefficient indexed by $\alpha$ of total $L+k$, the
> single-variable case is immediate. Otherwise some $\alpha_j\ge k+1$.
> In the product expansion the pure term $a w_j^k$ contributes
> $D_L(\alpha-ke_j)a$, where $D_L$ is the degree-$L$ multinomial
> coefficient. At least two exponents remain positive, so this
> multiplier is at least $L$ (choose the positions of one nonempty
> proper colour class, in at least $L$ ways). Reserve $N$ copies of
> $a$ from this pure contribution. Each other term
> $A_{\pi,B}(\mathbf b)$ can be replaced by $D(\mathbf b)a$ using
> those same reserved copies by (7), one occurrence at a time.
> The copies remain after each replacement. The resulting coefficient
> is exactly that of $S^L(a S^k)$. This proves (8) coefficientwise.
>
> **⟨2⟩QED.** The formal equivalence and the two coefficient arguments
> prove the split assertion. Only tuples with at most $k$ positive
> parts occur in (7).

**⟨1⟩3.** Test 2 implies (I) whenever each source coordinate is sent
to a private, disjoint list of rows.

**Proof.** On each row of such a split let the two entries be $M_{ha}$
and $N_{ha}$ for its source $a$. A balanced output assignment using
that row $l$ times in either list contributes their product to power
$l$. The weights $w_h=M_{ha}N_{ha}$ sum to one on the private list.
Thus ⟨1⟩2 applies. Split each source coordinate successively into its
own list, reordering rows if needed. The composite is the specified
comparison, since a block is changed only in its own split. Coordinates
absent from the input contribute the empty product. The same calculation
for unbalanced input gives zero.

**⟨1⟩4.** Under test 1, (I) for disjoint splits implies (I) for arbitrary
$N^t M=1$.

**Proof.** Fix the unextended input words $u,v$ and any comparison pair
over $D$. Make a second pair with rows $(h,a)$, where only source
coordinate $a$ can enter that row, with the original entries
$M_{ha},N_{ha}$. Its left inverse equation holds by the diagonal of
$N^t M$. Compare the two expansions of (I).

> **⟨2⟩1.** Assign a target row $h$ to every ket and bra slot. In the
> second expansion that row acquires the additional source tag $a$ of
> the slot. The two assignments have the same monomial. If every
> occupied row uses only one source, they have identical partitions.
>
> **Proof.** Expand the matrix products, omitting zero entries in the
> second pair. Adding the source tag can only split blocks containing
> more than one source letter.
>
> **⟨2⟩2.** On a balanced assignment with a row containing more than
> one source, its monomial has an additive inverse in $D$.
>
> **Proof.** Each occupied row has nonempty ket and bra sides. Among
> them choose a ket from $a$ and a bra from $b\ne a$, possible because
> at least two source letters occur there. Its factor $M_{ha}N_{hb}$
> occurs in a sum equal to zero by the off-diagonal equation
> $(N^t M)_{ba}=0$. The sum of the other terms is its additive inverse.
> Multiplication by the other factors preserves this property.
> Balance after tagging also implies balance before tagging.
>
> **⟨2⟩3.** On these mixed rows replace each contributing table value
> by its ordinary pairing value $s$ in both expansions.
>
> **Proof.** Test 1 gives $t_\pi+c=s_\pi+c$ for some $c$ over $R$.
> Map to $D$, multiply by the monomial of ⟨2⟩2, and cancel the
> multiple of $c$ using its additive inverse. Unbalanced assignments
> have both values zero. No cancellation is needed on assignments
> containing no mixed row, whose values are kept unchanged.
>
> **⟨2⟩4.** The sums of the mixed-row contributions now coincide.
>
> **Proof.** Expand $s$ as a sum over bijections between the two
> position sets. For a bijection matching the source letters, equality
> of the two target rows of each pair is unchanged by the source tag.
> Its mixed-row summands therefore agree one by one. For a bijection
> mismatching even one source pair, every compatible assignment before
> tagging contains a mixed row and none survives tagging. The sum of
> *all* its untagged assignments factors as its coefficient times
> $\prod_{i=1}^r (N^t M)_{v_{\sigma(i)},u_i}$ for the indicated
> pairing $\sigma$. One factor is zero, so that entire contribution
> is zero. This argument does not cancel a common unrelated summand.
>
> **⟨2⟩QED.** The unaltered contributions of ⟨2⟩1 and the equal
> mixed-row sums of ⟨2⟩4 give identical evaluations. By ⟨1⟩3 the
> tagged evaluation is the desired original value.

**⟨1⟩QED.** Steps ⟨1⟩1–2 prove necessity. Steps ⟨1⟩2–4 prove
sufficiency for every further scalar extension. The empty partition has
no nontrivial test. The tests and the laws of P05.16 use only the stated
finite data.

## Boundary and use

**Failure test.** Let $R=\{0,1,2\}$ with addition and multiplication of
natural numbers capped at two and trivial involution. This is the
semiring quotient identifying all naturals at least two. At $r=2$ take
$t=1$ on every balanced pattern. Its group completion is zero, since
$2+1=2$. For the only nontrivial split the two sides of (7) are four
and two copies of one, equal here. Yet the value on the single block is
one and the sum of the two fine coefficients is two. Thus the family
escapes the orbit presentation. The functional has matrix entry one
exactly when the two words have equal multisets. It is pointwise Gram
by the word-to-multiset incidence matrix, whose rows each have just one
entry one. It lacks a uniform amplitude by P05.14 ⟨1⟩3 and the orbit
expansion of [P05.15 v1](gram.md), 8154aa7, ⟨1⟩2.

**Adapter.** This example disproves commutation of arbitrary semiring
base change with taking *all* linear natural operations. The extension
from $\mathbb N$ only supplies the orbit presentation by P05.14. A
subsequent change to the zero ring forgets the distinction, as predicted
by test 1. Uniform amplitudes and their discarded images still change
coefficients as in P05.14–15.
