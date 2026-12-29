# An operational candidate for the absolute fibre

This is an experimental proposal with a direct argument. The hypotheses are
part of the proposal. No special status, uniqueness as a theory of
$\mathbb F_1$, or literature priority is claimed.

## What survives changing the field?

For each finite field cardinality $q$ take $H_q=\mathbb C[\mathbb F_q]$
with its orthonormal point basis. The zeroth tensor power is $\mathbb C$.
The comparisons remove dependence on names for points and allow padding
the register with unused symbols. The two requirements are

1. Any injection of underlying sets $f:\mathbb F_q\to\mathbb F_{q'}$
   induces a linear isometry $J_f|x\rangle=|f(x)\rangle$. Include all such
   injections, even across characteristics, with no arithmetic compatibility.
2. On prime carriers include the ordinary Fourier matrix
   $F_p|x\rangle=p^{-1/2}\sum_y\zeta_p^{xy}|y\rangle$,
   $\zeta_p=\exp(2\pi i/p)$.

The input carriers and complex amplitude calculus are given. These axioms
ask which processes are common to them. Scalar evaluation at a field size of
one is a different question.

An amplitude family $T_q:H_q^{\otimes k}\to H_q^{\otimes l}$ must intertwine
$J_f^{\otimes k}$ on inputs and $J_f^{\otimes l}$ on outputs, and likewise
for Fourier. For a complex-linear process
$E_q:\operatorname{End}(H_q^{\otimes k})\to\operatorname{End}(H_q^{\otimes l})$
the rule is
$$
 E_{q'}(J_f^{\otimes k} X J_f^{*\otimes k})
   =J_f^{\otimes l} E_q(X) J_f^{*\otimes l},
$$
and likewise for Fourier conjugation. This uses the Schrödinger picture.
The operations must act on arbitrary supplied registers. No choice of
free initial state is included.

## Classification of amplitudes

The amplitude space vanishes for $k\ne l$. At $k=l$ it is precisely the
common complex group algebra $\mathbb C[S_k]$ acting by exchange of wires.
Here $P_\sigma$ sends the symbol at position $i$ to position $\sigma(i)$.

**Argument.** On a prime carrier a cyclic symbol shift $X$ and its Fourier
conjugate $Z$ have scalar commutator a primitive $p$th root of unity.
Intertwining their tensor powers forces $p\mid k-l$ for a nonzero amplitude.
If $k\ne l$, it vanishes at all large primes and injectivity gives vanishing
at each smaller carrier.

For $k=l=n$, first consider one prime $p>2n$, using only symbol
permutations and Fourier at that prime. For $n=0$ the result is immediate.
The ratio of $Z$ and its conjugate by a transposition of symbols $i,j$
gives a diagonal matrix with opposite nonzero exponents at $i,j$ and zero
elsewhere. A matrix element $\langle y|T|x\rangle\ne0$ must therefore have
all differences of multiplicities
$m_i(y)-m_i(x)$ equal modulo $p$ across $i$. There is an unused symbol,
and the absolute differences are less than $p$, so every difference is
exactly zero. Hence $T$ commutes with $D^{\otimes n}$ for every diagonal
matrix $D$.

Conjugate $D=I+u|0\rangle\langle 0|$ by Fourier, take tensor powers and
extract the coefficient linear in $u$. This yields commutation with
$\sum_{a=1}^n\sum_{ij} E_{ij}^{(a)}$, up to a nonzero factor. Here
$E_{ij}^{(a)}$ acts in slot $a$ only. Conjugation by arbitrary diagonal
unitaries separates the characters $z_i/z_j$ for $i\ne j$. Thus $T$
commutes with $\sum_a E_{ij}^{(a)}$ separately for each $i\ne j$.

On a word with all letters distinct, multiplicity preservation leaves only
its wire permutations. Their coefficients are the same for every such
word by symbol relabeling. Subtract this permutation combination from $T$.
The difference vanishes on all distinct words. Each repeated word is
obtained by replacing a unique placeholder $j$ in a word with one more
distinct symbol by an existing $i$, using $\sum_a E_{ij}^{(a)}$.
Induction finishes the fixed-prime calculation. Padding into a larger
prime carrier equates all the coefficients since the permutation actions
are independent on a distinct word. Pullback from a prime fixes every
remaining $q$. The converse follows by commuting factor permutations
past identical operations in each slot.

## Classification of processes

For $l>k$ the only process is zero. For $l\le k$ put $r=k-l$. Every process
above has the unique form
$$
 E_q(X)=\sum_{\sigma,\tau\in S_k} G_{\sigma\tau}
   \operatorname{Tr}_{r}(P_\sigma X P_\tau^*),
 \qquad G_{h\sigma,h\tau}=G_{\sigma\tau}\quad(h\in S_r),
$$
where $h$ permutes the last $r$ slots and the trace discards them.
The linear dimension is $(k!)^2/r!$. **Positivity in every carrier is
equivalent to $G\ge0$, and forces complete positivity.** A positive
family is trace-nonincreasing exactly when
$\sum_{\sigma,\tau}G_{\sigma\tau}P_\tau^*P_\sigma\le I$ in
$\mathbb C[S_k]$, with equality for channels. This algebra inequality
can be tested in the regular representation, present on a distinct-word
orbit at any $q\ge k$.

**Argument.** At a sufficiently large prime re-index the kernel into the
matrix on $l+k$ wires
$$
 T_{(a,j),(b,i)}=\langle a|E_p(|i\rangle\langle j|)|b\rangle .
$$
Here $a,b$ have length $l$ and $i,j$ length $k$. For a unitary $U$ on
one register, covariance under conjugation says that $T$ commutes with
$U^{\otimes(l+k)}$, as follows by expanding the four indices of the
equivariance equation. Equivalently, on matrix units this rewiring
writes $T=\sum_{ij}E_p(|i\rangle\langle j|)\otimes|j\rangle\langle i|$.
The second formula is a swap of two blocks fed into $E_p$ on only one
block. The swap commutes with the common action. The fixed-prime
argument above yields a unique expansion in wire permutations.

Take $b,i$ with all $k+l$ symbols distinct. If a permutation transfers
any slot from $b$ to $a$, that symbol occurs in neither $i$ nor $j$.
Choose a smaller carrier of size at least $k+l$ and pad its alphabet
to include every symbol of $i,j$ while omitting that one. Choose $p$
sufficiently large to do this. Naturality makes the coefficient zero
because the output must also be supported in the padded alphabet.
Distinctness isolates exactly this permutation, ruling out creation
terms individually. For $l>k$ none survive.

A surviving permutation sends $l$ slots of $i$ to $a$ and the remaining
$r$ to $j$, together with all $l$ slots of $b$. Such a wiring says
$P_\sigma i=(a,w)$ and $P_\tau j=(b,w)$ for an unobserved word $w$
of length $r$. Its only redundancy is a common permutation of $w$.
These are exactly the partial trace diagrams in the displayed formula.
Each orbit has $r!$ members. Divide its coefficient by $r!$ to get the
invariant $G$. Each term intertwines arbitrary isometric pushforwards
since the discarded slots see $J^*J=I$. Comparing by padding with a
larger prime and using uniqueness on a sufficiently large carrier makes
$G$ common to all carriers.

Now fix a distinct word $x$ of length $k$ at a large prime, let $a$ be
its first $l$ symbols and $i_\sigma=P_\sigma^{-1}x$. Then
$$
 \langle a|E_p(|i_\sigma\rangle\langle i_\tau|)|a\rangle
   =r! G_{\sigma\tau}.
$$
Indeed, the output prefix fixes the first $l$ routings on each side,
and the other symbols match in exactly the common $r!$ possible orders.
This matrix is the transpose of the corresponding principal block
of $E_p^*(|a\rangle\langle a|)$. Positivity already makes it positive.
Conversely factor a positive $G$ into a sum of column outer products.
Each column specifies a coherent sum of permutations as a Kraus map,
followed by discarding $r$ wires. This proves complete positivity.
The trace condition follows by cyclicity. In particular, a nonzero
universal source from zero to one wire is impossible under this padding
rule.

## Arbitrary logical matrix systems from exchange

For every $n\ge1$ a copy of $M_n(\mathbb C)$ occurs on $k=n+1$ wires
simultaneously at all local dimensions $d\ge2$. This gives a sufficient
copy count. It makes no claim of minimality for general $n$.

Let $s$ average the permutations fixing slot 1 and $t$ average all of
$S_k$. Their difference $e=s-t$ is a projection because $st=ts=t$.
It is nonzero on any word having one exceptional symbol in slot 1 and a
single different symbol in all remaining positions. Indeed $s$ fixes
that word while $t$ averages over the $k$ locations of the exception.

Choose $g_i$ sending 1 to $i$ and put $v_i=P_{g_i}e$, independently of
the remaining choices. We have
$$
 v_i^* v_j =
 \begin{cases} e & i=j,\\ -e/(k-1)&i\ne j.\end{cases}
$$
The diagonal is immediate. The other entries are all equal since left
multiplication by a common permutation permutes the $v_i$ doubly
transitively. The row sums vanish since $\sum_i v_i=k(t-t)=0$.

Choose $n$ orthonormal rows $C_{ai}$ spanning the sum-zero hyperplane in
$\mathbb C^k$ and put $u_a=\sqrt{(k-1)/k}\sum_i C_{ai} v_i$.
Then $u_a^*u_b=\delta_{ab}e$ and $u_a e=u_a$. Consequently $u_a u_b^*$
are matrix units with support projection $Z=\sum_a u_a u_a^*$.
They identify the support with $\mathbb C^n\otimes\operatorname{ran}e$
by sending $|a\rangle\otimes w$ to $u_a w$. Every logical matrix acts
on the first factor, with identity on the second. Every logical Kraus
instrument can therefore be implemented on the support. One can add the
complementary failure outcome $I-Z$ on an unrestricted input. This
construction uses coherent complex linear combinations of exchanges.

The rank of $e$ is
$d\binom{d+k-2}{k-1}-\binom{d+k-1}{k}$, by counting multisets of
symbols in the two symmetrizations. The rank of $Z$ is $n$ times this.
At $d=2$ it is $n^2$. No free initialization is assumed.

## An experiment independent of the two carrier dimensions

Each lab has three supplied registers. Their local dimensions $d,e$
may differ. Local amplitudes are exchange operators in
$\mathbb C[S_3]$. Use the cycle $c=(123)$ and put
$$
 z=(2I-c-c^{-1})/3,\quad
 P=(z\otimes z)\frac{1}{6}\sum_{\sigma\in S_3}
       \operatorname{sgn}(\sigma)P_\sigma\otimes P_\sigma .
$$
Project jointly onto $P$ before separation and herald success before
choosing the local settings. This resource includes a coherent joint
test. Randomly applying permutations alone cannot implement the protocol.
The two register types may be treated as separate colours with separate
injections and Fourier comparisons.

The cycle average $(I+c+c^{-1})/3$ is a central projector, so $z$ is
its central complement. The sign average is a projector by the group
law. In its range, a simultaneous permutation acts by its sign.
Compression of a single swap at either site averages the swap over its
conjugacy class. The sum of the three swaps equals a swap times
$I+c+c^{-1}$ and vanishes on $z$, so all local means vanish. For
transpositions $s,t$ one has
$$
 P(P_s\otimes P_t)P=-P(P_sP_t\otimes I)P
  = \begin{cases}-P & s=t,\\ P/2 & s\ne t.\end{cases}
$$
In the unequal case average the 3-cycle over its conjugates, yielding
$(c+c^{-1})/2=-I/2$ on $z$. Therefore the CHSH expression
$E_{00}+E_{01}+E_{10}-E_{11}$ with settings $(12),(23)$ at the first
lab and $(13),(23)$ at the second is $5/2$, for every successful state.
The bound for deterministic local $\pm1$ responses is 2 since exactly
one of $B_0+B_1,B_0-B_1$ has magnitude 2. Convex mixing preserves it.

The trace of a permutation on $d$-ary words is $d$ to the number of cycles,
by counting fixed words. The trace of $zP_\sigma$ is $(d^3-d)/3$ times
$2,0,-1$ at the identity, a transposition, and a 3-cycle, respectively.
The two-lab rank is therefore $(d^3-d)(e^3-e)/9$. From independent
maximally mixed inputs the success probability is
$(1-d^{-2})(1-e^{-2})/9\ge1/16$ for $d,e\ge2$.

Three registers per lab is minimal for this one-colour exchange-only
Bell task. At one or two local copies the effects, including those
obtained by composing such instruments, lie in a commutative algebra.
If one party's measurements commute, their joint measurement supplies
a classical hidden variable with conditional response probabilities on
the other side. Thus no Bell inequality can be violated in that case.

## Why the hypotheses matter

- Evaluating on a one-dimensional carrier kills the herald projector.
  The common family contains a Bell experiment that this evaluation loses.
- A formal normalized trace $\tau_t(\sigma)=t^{\#\mathrm{cycles}-k}$
  gives the three-wire antisymmetrizer the negative weight
  $(t-1)(t-2)/(6t^2)$ for $1<t<2$. This particular scalar interpolation
  cannot supply positive states all the way to one.
- Linear coordinate changes of a vector space alone preserve the zero
  label and permit linear addition between registers. Arbitrary set
  relabelings erase these privileges. Relabeling and padding alone would
  still allow a projector onto equal input letters. Fourier covariance
  excludes it. The selected comparisons are consequential.
- A common family is determined by all carriers together. Individual
  evaluations can have kernels. For example, the alternating three-wire
  amplitude vanishes in local dimension 2, while $z$ remains nonzero.
  Which additional arithmetic correspondences should be retained, and
  whether the comparison axioms have an intrinsic geometric origin,
  remain open.

## Reproduction

Run *bash check.sh* in this folder with Python 3.10+ and its standard
library. *results.txt* records the outputs and ten negative controls.
The scripts are finite checks on the arguments above.

- *exchange_naturality.py* counts the one-carrier commutant exactly.
  Relabeling gives pair orbits. Diagonal phase differences remove
  incompatible orbits. Since scaling a nonzero Fourier frequency is a
  symbol permutation, Fourier covariance is equivalent to commutation
  with the integer masks $[x\cdot y=b]-[x\cdot y=0]$ for $b\ne0$.
  Indeed, both lists span the functions of the dot product whose
  coefficients sum to zero. Rational echelon reduction determines their
  common kernel dimension. For three wires and primes $2,3,5,7$ these
  dimensions are $10,21,6,6$ against exchange image ranks $5,6,6,6$.
- *natural_processes.py* exhausts permutations with $0\le k,l\le4$,
  counts surviving trace diagrams and tests the positive block formula
  with Gaussian-integer Kraus coefficients.
- *matrix_sectors.py* verifies the exchange-sector Gram identities by
  integer convolution through seven wires. It checks the local corner
  ranks at dimensions 1, 2, 3 and 7.
- *absolute_fibre.py* computes the Bell compression exactly in
  $\mathbb Q[S_3\times S_3]$ and again on coordinate vectors at
  $(d,e)=(1,3),(2,2),(2,3),(3,3)$. It checks the signed continuation.


## Independent check on the small carriers

For the group generated by relabelings and Fourier, the dimension of
the commutant on $k$ copies is the average of $|\operatorname{Tr}U|^{2k}$
when the projective image is finite. Indeed, averaging conjugation by
$U^{\otimes k}$ projects onto the commutant, and on matrix units each
conjugation has the stated trace. The scalar ambiguity cancels.

At $p=2$ the swap of the two symbols and Fourier are real reflections
whose product is a rotation through $\pi/4$ up to orientation. The eight
reflections have trace zero. The eight rotations have traces of absolute
value 2 twice, $\sqrt2$ four times and zero twice. This gives
$(4^k+2\cdot 2^k)/8$ for positive $k$.

At $p=3$ each symbol permutation is affine, so the projective action is
generated by cyclic shift $X$ and Fourier $F$ with inversion $F^2$.
Writing $Z=FXF^{-1}$ and using $F^2 X F^{-2}=X^{-1}$ gives projective
normal forms $X^a Z^b F^c$ for $0\le a,b<3$, $0\le c<4$.
At $c=0$ only the identity has nonzero trace. At $c=2$ exactly one symbol
is fixed by the underlying permutation, giving absolute trace one.
At $c=1,3$ the trace is a normalized quadratic sum
$3^{-1/2}\sum_{x\in\mathbb F_3}\zeta_3^{\pm x^2+u x+v}$
of modulus one. Squaring its modulus and grouping the two indices by
their difference leaves only difference zero, since 2 is invertible.
In particular, none of the nonidentity normal forms is scalar. Taking
differences of forms in the projective group shows that all 36 are
distinct. The resulting average is $(9^k+27)/36$ for positive $k$.

