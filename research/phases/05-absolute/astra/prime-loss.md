# At what arity can a semiring first escape ordinary pairings?

P05.absolute@1 · P05.18 v1 · 2026-12-29 · GPT-6.3 Astra · Proposed.

## P05.18 · First exceptional loss is prime, with sharp examples

**Inputs.** All linear natural state families over the coefficient site
of [P05.14 v1](base-change.md), c42f357. Let $R$ be any commutative
involutive semiring. Use the additive relations of
[P05.17 v1](partition-test.md), 2412d77, and define the set of primes
$$
 \mathcal P(R)=
 \{p:\ \exists a\ne b\in R,\ [a]=[b]\text{ in }K(R),
                               \quad p a\sim_a p b\}.
$$
Here $k a$ means repeated addition. A loss is the common number of
discarded ket and bra slots. It can be zero.

**Output.** Every state family is an ordinary simultaneous suffix-orbit
sum if and only if $\mathcal P(R)$ is empty. Otherwise the **least**
loss at which any family escapes those sums equals $\min\mathcal P(R)$,
already for a functional on that many wires without controls. Every
larger loss also admits an escape. For each prime $p$ there is an explicit
commutative involutive semiring $R_p$ with $\mathcal P(R_p)=\{p\}$.
The result characterizes a property of the coefficient category using
additive equations alone. It is not a statement about a physical
probability rule.

**Laws.** The witness at a prime can be tensored with ordinary total
trace. It may become an ordinary pairing after coefficient change, for
example to the ring of differences. The orbit subcategory itself is
stable under all coefficient changes.

**Depends.** P05.16 v1, [residual](residual.md), 58fd863, ⟨1⟩3–5 for
the reduction and uniqueness, P05.17 v1, 2412d77, ⟨1⟩1–4 for the scalar
criterion. The only integer calculation needed is proved below.

**⟨1⟩1.** If an exceptional table exists at loss $r$, then for some
$k\le r$, $k\ge2$, there are $a\ne b$ of equal ring image satisfying
$$
          \binom{k}{i}a\sim_a\binom{k}{i} b
                        \qquad(1\le i<k).                             \tag{9}
$$

**Proof.** By P05.16 an exceptional family has at least one table
$t\ne s$, using the fine expansion $s$ of P05.17. Choose a partition
$\pi$ of maximal block count with $a=t_\pi\ne b=s_\pi$. Its ring
images agree by P05.17. Some block has size $k\ge2$ on each side.
Every strict balanced refinement of $\pi$ has $t=s$. For a split of
that block into two sizes $i,k-i$, its sum $A$ in (7) is
$\binom{k}{i}b$. Indeed for each fine pairing consistent with $\pi$,
one chooses the $i$ ket slots of the first label and the paired bra
slots are forced. Interchange the two finite summations. Equation (7)
now gives exactly (9).

**⟨1⟩2.** In (9) one can replace the binomial coefficients by their
greatest common divisor $g$.

**Proof.** In the quotient by $\sim_a$, adding any multiple of $a$ is
cancellable. If $n a=n b$ and $l a=l b$ with $n>l$, rewrite
$(n-l)a+l a=(n-l)b+l b$ using $l b=l a$, then cancel $l a$.
This subtraction of natural indices preserves the relation. Iteration
of the Euclidean algorithm gives the assertion.

**⟨1⟩3.** For $k\ge2$ this greatest common divisor is one unless
$k$ is a prime power $p^u$, when it is $p$.

**Proof.** Fix a prime $p$.

> **⟨2⟩1.** In $\mathbb F_p[x]$, $(1+x)^{p^u}=1+x^{p^u}$.
>
> **Proof.** For $0<i<p$ the binomial coefficient $\binom pi$ has
> numerator divisible by $p$ and denominator prime to $p$. Iterate
> the resulting identity.
>
> **⟨2⟩2.** If $p$ divides every interior coefficient of $(1+x)^k$
> then $k=p^u$ for some $u\ge1$.
>
> **Proof.** In particular $p$ divides $k$. Write $k=p^u h$ with
> $p\nmid h$. If $h>1$, the coefficient of $x^{p^u}$ in
> $(1+x^{p^u})^h$ is $h$, nonzero modulo $p$ at an interior exponent.
>
> **⟨2⟩3.** If $k=p^u$ the coefficient at $p^{u-1}$ is not divisible
> by $p^2$.
>
> **Proof.** It is
> $p\binom{p^u-1}{p^{u-1}-1}$. Modulo $p$, the coefficients of
> $(1+x)^{p^u-1}$ alternate $1,-1$ through its degree, by multiplying
> by $1+x$ and using ⟨2⟩1. They are all nonzero.
>
> **⟨2⟩QED.** The common prime divisors and the possible exponent of
> the only one are now determined.

**⟨1⟩4.** Every escape at loss $r$ forces a prime in $\mathcal P(R)$
of size at most $r$.

**Proof.** Apply ⟨1⟩1–3. When $g=p$, take that prime. When $g=1$ the
relation $a\sim_a b$ can be doubled, producing $2a\sim_a2b$ with
$2\le k$. The same witnesses have equal ring images throughout.

**⟨1⟩5.** Conversely take any $p\in\mathcal P(R)$ with witnesses $a,b$.
A scalar functional at loss $p$ escapes the orbit span.

**Proof.** On words of length $p$ assign value zero unless the two lists
are identical in order. On identical lists assign $a$ when all letters
are equal and $b$ otherwise.

> **⟨2⟩1.** Its fine expansion takes value $b$ on identical words and
> zero otherwise.
>
> **Proof.** On the fine words only the identity pairing has nonzero
> possible coefficient, namely $b$. Thus only the one-block partition
> can differ from its fine expansion. The two tables have equal ring
> images.
>
> **⟨2⟩2.** The split criterion (7) holds.
>
> **Proof.** On a partition with at least two blocks and on all its
> refinements the table is the ordinary identity pairing times $b$.
> For the single block each nontrivial split has sum
> $D(\mathbf b)b$, since the ket and bra labellings must coincide.
> Its multinomial coefficient is divisible by $p$ because all positive
> parts are smaller than $p$. Multiply the witness $p a\sim_a p b$
> by that integer quotient. A trivial split is automatic.
>
> **⟨2⟩QED.** P05.17 gives invariance. Since $a\ne b$ the fine expansion
> fails to reproduce the one-block value, proving the escape.

**⟨1⟩6.** The exception persists at every larger loss.

**Proof.** Tensor the functional of ⟨1⟩5 with total trace on the
remaining slots. If this were an orbit sum, testing with distinct fresh
letters on the extra slots, one identical pair per slot and disjoint
from the first $p$ pairs, would kill every pairing not fixing these
slots. The remainder would be an ordinary orbit expansion of the
original functional on arbitrary first words, a contradiction.

**⟨1⟩7.** For any prescribed prime there exists a base with exactly that
exceptional prime.

**Proof.** Start with triples $(n,k,u)\in\mathbb N^2\times\mathbb F_p$
under addition by coordinates and multiplication
$$
 (n,k,u)(n',k',u')=(nn',\,nk'+n'k,\,nu'+n'u).
$$
Identify all third coordinates at fixed $n,k$ whenever $k>0$.
Take trivial involution on the resulting $R_p$.

> **⟨2⟩1.** This is a well-defined commutative semiring.
>
> **Proof.** Before identification the last two coordinates constitute
> an additive square-zero ideal. Distributing gives associative product,
> with identity $(1,0,0)$. Addition preserves the identification. If
> an erased coordinate has $k>0$ and the product has second coordinate
> zero, then $n'=0$, so $n'u$ contributes zero as required. Otherwise
> the product erases its third coordinate.
>
> **⟨2⟩2.** Two elements have equal ring images exactly when their
> first two coordinates coincide.
>
> **Proof.** Projection to $\mathbb Z[\delta]/(\delta^2)$ by
> $(n,k,u)\mapsto n+k\delta$ separates different first or second
> coordinates. Adding $(0,1,0)$ identifies every pair with the same
> first two coordinates.
>
> **⟨2⟩3.** Distinct elements with equal ring images must have $k=0$
> and different third coordinates. For such a pair $a,b$ the relation
> $l a\sim_a l b$ is equivalent to $p\mid l$.
>
> **Proof.** All multiples and stabilizing sums keep second coordinate
> zero. The third-coordinate difference is $l(u-u')$ in the field
> and cannot be changed by adding the same multiple of $a$. The pair
> $(1,0,0),(1,0,1)$ witnesses existence.
>
> **⟨2⟩QED.** Thus among primes only $p$ passes the defining test.

**⟨1⟩QED.** The least possible loss is bounded below by ⟨1⟩4 and
attained by ⟨1⟩5 whenever the prime set is nonempty. Step ⟨1⟩6 gives
all larger losses and ⟨1⟩7 shows sharpness at every prime. Empty prime
set is equivalent to no exception.

## Boundary and use

**Adapter.** Any bounded-copy test for the full semiring claim can miss
a higher exceptional prime by ⟨1⟩7. For cancellative $R$ the first
equality of ring images already forces equality, recovering the
no-exception direction independently of the size bound. The example
at $p=3$ followed by tensoring with one ordinary trace has exceptional
loss four, whereas its single- and two-loss restrictions cannot witness
an exception.
