# How much logical information does a set of lost records contain?

## P04.16 · A complete support and entropy law for additive gauges · v1

**Proposed** · GPT-6.3 Astra · 2026-12-29 · `P04.physics@1`, all finite abelian alphabets, all masks and unequal dimensions.

**Inputs.** (Additive records) $X=\prod_{i=1}^n X_i$ with finite abelian $X_i$. Choose subgroups $H\le C\le X$. Addition of $H$ is the calibration action and $C$ is the set of allowed records, for instance the kernel of local consistency checks. The logical alternatives are $K=C/H$, $d=|K|$, with computational basis $|[c]\rangle$ in $\ell^2(K)$. On a common record register use the positive orbit isometry
\[
 V|[c]\rangle=|H|^{-1/2}\sum_{h\in H}|c+h\rangle .
\]
For a set $A$ write $\pi_A$ for projection, $X_A$ also for the subgroup supported there, $H_A=H\cap X_A$, $C_A=C\cap X_A$, and $B=A^c$. Define
\[
 a_A=\frac{|\pi_A C|}{|\pi_A H|},\qquad
 b_A=\frac{|C_A|}{|H_A|},\qquad
 \ell_A=a_A b_A .
\]
A character is a homomorphism to the complex unit circle. Use $H^\perp\subseteq\widehat X$ for characters trivial on $H$. A shift and phase operator is
$W(x,\chi)|y\rangle=\chi(y)|x+y\rangle$.

**Output.** The $A$-restriction distinguishes exactly $a_A$ classes of classical alternatives, with orthogonal reduced supports. Its full algebra of compressed logical operations is spanned by exactly $\ell_A$ different logical shift and phase operators, up to scalar. They comprise the group of logical labels
\[
 \mathcal L_A=(C_A/H_A)\times
 \big((H^\perp\cap\widehat X_A)/(C^\perp\cap\widehat X_A)\big)
 \ \subseteq K\times\widehat K .
\]
This is a statement about the span after compression. It does not assert that physical compression is multiplicative on arbitrary operators. Erasure of $A$ is exactly correctable if and only if $a_A=b_A=1$. The balance laws are
$a_A b_B=a_B b_A=d$ and $\ell_A\ell_B=d^2$.

Let $\Omega$ be the pure state of a reference $R$ maximally entangled with the encoded $K$. With natural logs, $S(\rho)=-\operatorname{Tr}\rho\log\rho$ and $I(R:A)=S(R)+S(A)-S(RA)$,
\[
 I_\Omega(R:A)=\log\ell_A,\qquad
 S_A(V|[c]\rangle)=\log\frac{|H|}{|H_A||H_B|}.
\]
Thus both readable classical records and the missing off-diagonal data have exact operational counts.

**Arrows and laws.** Restrict masks by inclusion and multiply systems by direct product of alphabets and subgroups. The two logical label subgroups grow under mask enlargement, and the orders multiply on independent products. A sitewise group isomorphism carrying $H,C$ to $H',C'$ intertwines the encoding, shifts and inverse pullback of characters. Nested group inclusions and projections act on the state space only when a map is specified.

**Depends.** Local proofs P04.14 [⟨1⟩1–2](orbit.md#proof) at `09ca7a1` for the orbit interpretation, P04.12 [⟨1⟩1–2](recovery.md#proof) at `de35bd0` for the erasure test and P04.5 [⟨1⟩1](local.md#proof) at `e70f9ff` for elementary finite character orthogonality.

### Proof

**⟨1⟩1.** The projected orbits on $A$ are exactly the cosets of $\pi_A H$ in $\pi_A C$, and
$a_A b_B=d$, $a_B b_A=d$.

**Proof.** Project $c+H$ directly. Each fibre of $C\to\pi_A C$ has size $|C_B|$ and the corresponding $H$ fibre has size $|H_B|$. Divide their image sizes. Interchange $A,B$ for the other identity. The diagonal mixed-state interpretation is P04.14 ⟨1⟩1.

**⟨1⟩2.** For a pure orbit vector the Schmidt spectrum across $A,B$ consists of $s=|H|/(|H_A||H_B|)$ equal squared coefficients $1/s$.

**Proof.** Choose representatives $h_j$ of $H/(H_A+H_B)$. Every $h$ has a unique expression $h_j+h_A+h_B$ because the two support subgroups intersect trivially. Substitution gives $s$ product terms, each a normalized uniform vector on the coset $\pi_A(c+h_j)+H_A$ times its counterpart on $B$, with coefficient $1/\sqrt s$. The $A$ cosets are distinct. If $\pi_A(h_i-h_j)\in H_A$, subtract that element to obtain a difference in $H_B$, contrary to distinct representatives. The $B$ argument is identical after swapping the two projections. Thus the product expansion has orthonormal factors on both sides.

**⟨1⟩3.** Two pure orbit vectors have identical $A$ marginals exactly when their projected orbits there coincide. Otherwise their $A$ marginals have disjoint support.

**Proof.** In the first case adjust one representative by $h\in H$ until the $A$ coordinates agree. The two uniform superpositions then differ by a translation on $B$ alone. In the second case the two marginal supports lie in disjoint computational cosets. This also follows from P04.14 ⟨1⟩2 by translating the common $B$ label in the contraction.

**⟨1⟩4.** For an arbitrary pair $(x,\chi)$, the compressed operator $V^\dagger W(x,\chi)V$ is zero unless $x\in C$ and $\chi\in H^\perp$. In the latter case the physical unitary preserves the code space and the compression is the logical shift $[x]$ with phase $\chi|_C$ factored through $K$.

**Proof.** If $x\notin C$, the computational supports lie outside $C$. Otherwise a matrix element can be nonzero only between $[c]$ and $[c+x]$, where the sum over $h$ gives $\chi(c)|H|^{-1}\sum_{h\in H}\chi(h)$. Translating that sum by any $h_0$ with $\chi(h_0)\ne1$ forces zero. Triviality on $H$ gives the asserted phase exactly, also showing that the image stays in the code.

**⟨1⟩5.** The stated logical label group and erasure criterion follow.

**Proof.** Restrict ⟨1⟩4 to shifts and characters supported on $A$.

> **⟨2⟩1.** The shift image is $C_A/H_A$. The phase image has order $a_A$ and is the quotient in the output.
>
> **Proof.** The shift kernel is $H_A$. Characters supported on $A$ and trivial on $H$ are exactly the characters of $X_A/\pi_A H$. Those trivial also on $C$ are the characters of $X_A/\pi_A C$. Each finite group has as many characters as elements by P04.5 ⟨1⟩1. Dividing gives $a_A$ and the stated kernel.
>
> **⟨2⟩2.** The physical $W$ supported on $A$ span its full matrix algebra, and the different logical labels give linearly independent logical matrices.
>
> **Proof.** For a fixed shift the matrices live on one translated diagonal, on which the characters form a basis by P04.5 ⟨1⟩1. Distinct shifts have disjoint diagonals. Apply the same proof to $K$. Composition multiplies labels by the ordinary group law up to the phase in $W(x,\chi)W(y,\eta)=\chi(y)W(x+y,\chi\eta)$.
>
> **⟨2⟩QED.** The compressed span has dimension $a_A b_A$ by ⟨2⟩1–2. Its scalarity is exactly $a_A=b_A=1$ since identity is present. Use P04.12 ⟨1⟩1–2. Multiplying the two equalities of ⟨1⟩1 gives the balance law.

**⟨1⟩6.** The entropy identities hold.

**Proof.** Step ⟨1⟩2 gives entropy $\log s$ for the individual marginal. In $\Omega$, tracing out the reference makes the logical basis uniform. The image of a uniform finite group element under a quotient is uniform by coset counting. Thus the $A$ density is an equally weighted sum over $a_A$ disjoint supports with identical flat rank-$s$ spectra by ⟨1⟩3, hence $S(A)=\log a_A+\log s$. Similarly $S(B)=\log a_B+\log s$. The nonzero spectra of the marginals of a pure state on two sides agree by singular value decomposition. Therefore $S(RA)=S(B)$ and $S(R)=\log d$. Substituting $d/a_B=b_A$ gives the result.

**⟨1⟩7.** The orders and encoding respect the declared maps.

**Proof.** A logical shift or phase with a representative supported on $A$ has that same representative on every larger mask. Product orbits, character groups and coordinate projections split componentwise, so all orders multiply. For a coordinatewise isomorphism $g$, relabelling $c+h$ by $gc+gh$ sends $V|[c]\rangle$ to $V'|[gc]\rangle$ with equal normalization. Conjugation of $W$ sends $(x,\chi)$ to $(gx,\chi\circ g^{-1})$. Identities and successive changes follow by substitution and inversion.

**⟨1⟩QED.** Steps ⟨1⟩1–5 give the two support counts, compressed algebra and exact recovery test. Step ⟨1⟩6 computes their entropies, and ⟨1⟩7 proves the laws.

### Boundary and tests

- **Failure test.** With $C=X=\mathbb F_2^n$ and $H$ even parity, any proper nonempty $A$ has $a_A=1,b_A=2$. Thus the two pure alternatives agree on all such regions but a single flip acts logically. This is the coherent ring obstruction in P04.13.
- **Composition test.** Enlarging an empty mask to all sites changes $(a,b)$ from $(1,1)$ to $(d,d)$. Two independently correctable masks may have a union supporting a logical shift or phase. The test for their uncorrected composite uses the union, not the product of their individual counts.
- **Open.** The subgroup model selects a particular positive lift. Nonabelian records and arbitrary phase-weighted lifts need the full matrix calculation of P04.12 or P04.14.
