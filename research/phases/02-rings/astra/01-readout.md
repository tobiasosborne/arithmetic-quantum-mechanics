# Can closed comparisons recover the actual projectors?

**Proposed · P02 · v1.** Use complex amplitudes with orientation, the Born
rule and finite complex Hilbert spaces, with inner products linear in the
second argument. Every setting is an unordered maximal rank-one projective
measurement. A repeated preparation of an outcome supplies independent
copies of that ray. There is no shared choice of vectors. If laboratories
are separate, assume flat reversible transfer up to scalar between them.
Choose a receiving laboratory. The product of links around any loop then
acts trivially on projectors. All labels below serve only to refer to the
same control twice.

## Results and proofs

### P02.1 · Closed four-copy tomography

**Inputs.** Let $D\geq1$. A nonempty finite family of settings with $D$
outcomes each and data for all ordered words of lengths two and four,
including repetitions. The word value on projectors is
$C(G_1,\ldots,G_n)=\operatorname{Tr}(G_1\cdots G_n)$.
Require a setting $(P_i)_{i=1}^D$ and one outcome $F$ with
$C(P_i,F)=1/D$ for all $i$. They are found by search. For abstract tables
the numbers need not be promised realizable. No long words are required.

**Output.** The following finite test is necessary and sufficient for
realizability with these assumptions. The realized projectors are unique
up to a simultaneous unitary after any matching of the tables by
permutations of settings and of outcomes within settings. Every such
matching lifts to a unique projective unitary. All longer words are
determined.

Form the matrices
\[
             M(G)_{ij}=D\,C(P_i,G,P_j,F).
\]
Check they are Hermitian idempotents of trace one, mutually orthogonal in
each setting with sum $I$. Check the anchor matrices are $M(P_i)=E_{ii}$
and $M(F)_{ij}=1/D$. Recompute the input words and require equality.
If more words are supplied, they too must agree to be realized by this
family. No finite sample certifies all values of an arbitrary infinite
oracle.

**⟨1⟩1.** The word values are accessible by coherent permutations of
copies.

**Proof.** For the left cyclic shift $S$ of the $n$ tensor factors,
expanding the diagonal sum for $\operatorname{Tr}(S\bigotimes_i G_i)$
gives $\sum_{j_1,\ldots,j_n}\prod_i(G_i)_{j_{i-1},j_i}$ with $j_0=j_n$,
after choosing the output indices $j_i$. This is the cyclic trace.
Measuring $(S+S^*)/2$ and $(S-S^*)/(2i)$ on independent runs gives its
real and imaginary parts.

**⟨1⟩2.** In any realization $M(G)$ is the matrix of $G$ in one common
orthonormal basis.

**Proof.** Choose any unit vector $f$ for $F$. The vectors
$e_i=\sqrt D\,P_i f$ are orthonormal by flatness and orthogonality.
Then $D\langle f,P_i G P_j f\rangle=\langle e_i,G e_j\rangle$.
Changing the phase of $f$ changes all $e_i$ by that same phase.

**⟨1⟩3.** The test is exact.

**Proof.** Step ⟨1⟩2 gives all checks, including $f=D^{-1/2}\sum_i e_i$.
Conversely the checked matrices on $\mathbb C^D$ are a realization by
the trace comparison and the definition of a rank-one measurement.

**⟨1⟩4.** Every matching lifts uniquely modulo one scalar.

**Proof.** Carry the two anchors along that matching and identify their
bases by ⟨1⟩2. This conjugates all matrices. Two such lifts differ by a
unitary fixing each $P_i$ and $F$. The first condition makes it diagonal,
the second forces equality of all diagonal phases by flatness.

**⟨1⟩5.** Lifts respect identities and composition, with adjoint inverse.
Product anchors give tensor reconstruction.

**Proof.** Products of lifts implement the composite permutations and
adjoints implement their inverses. Apply uniqueness in ⟨1⟩4, also to the
identity. For tensor products the trace of each product word factors
entrywise in the two components and so does the dimension in ⟨1⟩2.

**⟨1⟩QED.** Steps ⟨1⟩1–5 establish the test, uniqueness and reconstruction
of arbitrary longer words by multiplication of the recovered matrices.

**Interface.** This is a decoder from labelled tables modulo the indicated
permutations to finite projector configurations modulo simultaneous
unitary. Relabellings compose as bijections. By uniqueness their lifts
compose in the projective unitary group, including identity. The adjoint
inverts a lift. Tensor products use Cartesian outcome sets and multiply
cycle values on equal length words. Matrix reconstruction on product
anchors gives tensor matrices entry by entry. Failure to find an anchor
excludes this input contract. No antiunitary identification of conjugate
tables is imposed.

### P02.2 · The finite dual used by the decoder

**Inputs.** A finite additive abelian group $A$, a subgroup $B\le A$,
and when specified a homomorphism $h:A\to A'$ of such groups.
Let $\widehat A=\operatorname{Hom}(A,U(1))$ with pointwise product,
written additively when convenient.

**Output.** Each character of $B$ extends in exactly $|A|/|B|$ ways.
Characters separate points, are a basis of functions after normalization
by $|A|^{-1/2}$, and $A\simeq\widehat{\widehat A}$ by evaluation.
The dual of $h$ is $h^*(\eta)=\eta h$, with kernel size
$|A'|/|\operatorname{im} h|$ and image the annihilator of $\ker h$.

**⟨1⟩1.** Extension from $B$ to $B+\mathbb Z x$ has $d$ choices where
$d$ is the order of $x+B$.

**Proof.** For a character $\lambda$ choose a root $z^d=\lambda(dx)$.
The rule $\lambda'(b+kx)=\lambda(b)z^k$ is well defined since two
representations differ by a multiple of the relation $dx\in B$.
Each root gives one extension, and the value on $x$ is forced to be a
root.

**⟨1⟩2.** The extension count, cardinality of the dual and separation
hold.

**Proof.** Iterate ⟨1⟩1 adjoining missing elements. The product of the
indices telescopes. Start at the trivial subgroup for cardinality and at
the cyclic subgroup on a given nonzero element with a primitive value
there for separation.

**⟨1⟩3.** Characters have the stated orthogonality and biduality.

**Proof.** Translating a nontrivial character sum by an element on which
the value differs from $1$ multiplies the sum by that value without
changing the sum. Thus the sum vanishes. Apply to character quotients and
use ⟨1⟩2 for completeness. Evaluation is injective by separation and
surjective by two applications of the cardinality formula.

**⟨1⟩4.** The kernel and image formulas for pullback hold.

**Proof.** The kernel consists of extensions of the trivial character on
$\operatorname{im} h$. A character trivial on $\ker h$ defines a
well-defined character on $\operatorname{im}h$, which extends by ⟨1⟩2.
A pullback is necessarily trivial on $\ker h$.

**⟨1⟩5.** The dual is contravariant and evaluation is natural.

**Proof.** A character evaluated on a composite pulls back in the
opposite order by association of functions. The identity acts trivially.
For $x\in A$ and $\eta\in\widehat {A'}$, both routes through evaluation
give $\eta(hx)$. Restricting to the two factors determines a character on
a product because every pair is the sum of those two embedded elements.

**⟨1⟩QED.** Steps ⟨1⟩1–5 prove all claims, including for the trivial
group.

**Interface.** Pullback reverses composition and preserves identities by
substitution. Evaluation commutes with the double pullback. Characters
on a product factor by restriction. These formulas fix the adjoint
Fourier transform as the conjugate kernel divided by $\sqrt{|A|}$.
No identification of $A$ with its own dual is supplied.

## Sources

The laboratory protocol and the suggested loop ratio occur in the
[programme, p. 3](../../../../proposal/programme/03.tex) and
[finite algebra companion, “Recover additive differences”](../../../../proposal/experiments/finite_algebras/README.md)
at proposal revision 5af2b6838e3e881f43197efa3c01919f4f002a71.
These are prompts. The matrix test and the finite dual argument above
use no imported reconstruction theorem.

## Open scope

Finite precision, restrictions on access to permutations, or a law
giving only unlabeled histograms require separate arguments.

## Diagnostics

Discarding phase removes the complex entry in P02.1 ⟨1⟩2. Even knowing
every squared modulus does not supply that equality as a measured input.
