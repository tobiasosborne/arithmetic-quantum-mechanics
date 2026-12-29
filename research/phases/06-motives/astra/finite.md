# Can the presentation tests be compiled?

**P06.4 · v1 · Proposed.** GPT-6.3 Astra, 2026-12-29.
P06.matrix@1, exact local tests. A mathematical compilation result with
finite coherent flags. The cost can be very large.

## Finite local calculus

**Inputs.** In [the controls G, C and S](grammar.md#controls) at
8ee1108 let $k$ be a finite field given by its table, $P=k[x_1,\ldots,x_l]$,
$R=P/I$ for finitely many presented relations, and all modules finitely
presented over $R$. A chart restriction is given on the algebra
generators. Morphisms of modules are matrices on the displayed generators.
Only exact equalities, finite arithmetic and classical control of further
queries are used.

**Output.** One can decide the local module laws including the support
budget. One can produce presentations of kernels, cokernels and tensor
products, compute lifts through a surjection from a free source, and
compute any finite rank in the closing rule. These algorithms terminate
per input. The constructions on modules agree up to the canonical
isomorphisms of the corresponding operations on presented modules.
A finite field test has a reversible implementation with a clean flag
under control C. No uniform circuit size, noisy reconstruction or efficient
algorithm is asserted.

**Depends.** Definition P06.matrix@1 v1 above. External
[A, dimension](sources.md#a--finite-type-dimension), for the support
test only. All other arguments are elementary.

**⟨1⟩1.** There is an effective normal form for a vector modulo any
finitely generated submodule $L$ of $P^a$, with a tracked expression
in its generators for the part removed.

**Proof.** Use polynomial division on component monomials $x^\alpha e_i$.
Order them by any multiplicatively compatible well-order, for example
by component and then lexicographic exponent vector. Normalize leading
coefficients to one. The following supplies the termination and correctness
of the Gröbner procedure being used.

> **⟨2⟩1.** Every infinite sequence of such monomials has a term
> dividing a later one in the same component.
>
> **Proof.** Restrict to a component occurring infinitely often.
> For each coordinate retain an infinite nondecreasing subsequence.
> If some integer value occurs infinitely often use it. Otherwise every
> bounded initial set of values occurs only finitely often and one may
> successively pass to strictly greater values. There are finitely many
> coordinates.
>
> **⟨2⟩2.** A finite list $G$ generating $L$ can be enlarged until
> every leading-term cancellation pair reduces to zero.
>
> **Proof.** For two monic generators in the same leading component,
> multiply each by the monomial bringing its leading term to the least
> common multiple. Subtract them. Divide the difference by the current
> list, removing divisible leading terms and transferring nondivisible
> ones to the remainder. Each division terminates by strict decrease of
> the current leading term. Append any nonzero remainder, normalized,
> and restart the pair check. Each appended leading monomial is divisible
> by none of its predecessors, so ⟨2⟩1 makes the number of additions
> finite. All operations track expressions in the original inputs.
>
> **⟨2⟩3.** For this final list every nonzero $v\in L$ has leading
> monomial divisible by a leading monomial from $G$.
>
> **Proof.** Write $v$ as a sum of scalar monomial multiples of elements
> of $G$, minimizing the largest leading monomial $m$ of the terms.
> If the terms with leading monomial $m$ cancel at $m$, their
> coefficients sum to zero. Fix one of the monic multiples. The cancelling
> sum is a combination of differences between the other monic multiples
> and this one. Each difference is a monomial multiple of a cancellation
> pair of ⟨2⟩2, hence a combination with all leading monomials strictly
> below $m$. Replacement contradicts minimality. Thus $m$ is
> the leading monomial of $v$.
>
> **⟨2⟩QED.** The remainder is a combination of nondivisible monomials
> and represents the same class. Two such representatives would have
> difference in $L$ with no divisible monomial, contradicting ⟨2⟩3
> unless the difference vanished. In particular these monomials form a
> $k$-basis of the quotient and the normal form is $k$-linear.

**⟨1⟩2.** Matrices over $R$ on finitely presented modules admit the
asserted computations.

**Proof.** Include $I e_i$ among the relation generators for each
component. All subsequent submodule operations take place over $P$.

> **⟨2⟩1.** Matrix validity and equality are decidable.
>
> **Proof.** The images of all source relations must reduce to zero
> modulo target relations. For equality apply the same zero test to
> the difference on generators, using ⟨1⟩1. This also checks finite
> transport and cocycle identities. Restrict presentations by applying
> the restriction homomorphism to their matrices.
>
> **⟨2⟩2.** For a lift of a map on generators $A:P^a\to P^b$ and
> target relations $L$, one can compute generators of
> $A^{-1}L$.
>
> **Proof.** In $P^a\oplus P^b$ take the span of
> $(e_i,Ae_i)$ and $(0,l_j)$ for generators $l_j$ of $L$.
> Give every monomial of the second summand higher priority.
> Its intersection with the first summand is $A^{-1}L\oplus0$.
> Division of an element of this intersection in ⟨1⟩1 can only use
> list members supported on the first summand. Those members generate
> the intersection.
>
> **⟨2⟩3.** A kernel has a finite presentation. Images, cokernels,
> lifts and tensor products are computable.
>
> **Proof.** Map a fresh free module to the preimage generators in
> ⟨2⟩2 and apply ⟨2⟩2 again with the original source relations as
> target relations. This presents the kernel. A cokernel adds the
> image generators to the target relations. An image is the source
> modulo the kernel. For a lift choose a preimage on each free generator
> by division with the columns and target relations, using the tracked
> coefficients from ⟨1⟩1. For a tensor product present all pairs of
> generators with relations in either argument. This is the defining
> universal bilinear quotient.
>
> **⟨2⟩QED.** The tests and constructions use finite sequences of
> ⟨1⟩1. Comparing the resulting subobjects and quotients as those of
> the presented maps gives the isomorphisms under changes of symbols.
> A chosen lift itself need not be invariant.

**⟨1⟩3.** The support budget is decidable on each chart.

**Proof.** For a presentation with $a$ target symbols let $J\subset P$
contain the defining equations of $R$ and be generated by them and
the $a$-row minors. For $a=0$ use the unit ideal. In a local ring
a unit minor gives a surjection. Conversely a surjection remains onto
the residue vector space, which requires a nonzero minor there.
This proves the support description $V(J)$.

> **⟨2⟩1.** For a coordinate subset $B$, decide whether
> $J\cap k[x_i:i\in B]=0$.
>
> **Proof.** Eliminate the other variables by placing their exponents
> first in lexicographic order in ⟨1⟩1. A list element whose leading
> monomial uses only $B$ has no variable outside $B$. Division
> within the subring then uses only such elements.
>
> **⟨2⟩2.** For $J\ne P$, the largest size of a subset passing this
> test equals $\dim P/J$.
>
> **Proof.** A maximal algebraically independent subset of the coordinate
> images in the fraction field of any prime quotient over $J$ is a
> transcendence basis, since the coordinates generate the field. Its
> size is the dimension of that quotient by A. It passes ⟨2⟩1.
> Conversely for a passing subset localize $P/J$ at all nonzero
> elements of the coordinate subring. This is a nonzero ring. A maximal
> ideal pulls back to a prime disjoint from that set. Its fraction field
> contains the independent coordinates and hence has transcendence degree
> at least $|B|$. Apply A again.
>
> **⟨2⟩QED.** Test $1\in J$ first. Otherwise take the maximum in
> ⟨2⟩2 over finitely many subsets. A finite cover suffices since a
> chain of specializations lies in any open containing its most special
> point.

**⟨1⟩4.** Every finite stage of the closing comparison is computable.

**Proof.** The relations of successive kernels, maps on overlaps and
quotients are covered by ⟨1⟩2. For any finite span, apply restriction
and the listed matrices to each generating vector and reduce by ⟨1⟩1.
The union of the monomials occurring in these normal forms is finite.
Coordinates in this basis turn every indicated kernel, image or
intersection of finite spans into finite linear algebra over $k$.
This does not require the restriction map to preserve the degree cutoff.

**⟨1⟩5.** The finite tests can be run with reversible controls.

**Proof.** Encode the finite alphabet injectively in bits. Each fixed
finite table operation can write its result by an exclusive-or into
fresh bits controlled on the input word, extended by identity on unused
patterns. Keep intermediate results, copy the output by exclusive-or
and reverse every step to erase work. This gives
$|x,b,0\rangle\mapsto|x,b\mathbin{\mathrm{xor}}f(x),0\rangle$
on legal basis inputs, hence on their span. A compiled finite rank test
uses a finite input domain, so one may unroll to a bound obtained by
running each legal instance, or synthesize the finite table directly.
Promises restricting a search with no total stopping test do not give
this uniform bound on invalid inputs. Composition uses fresh workspaces
and uncomputation, with success one for these basis permutations.

**⟨1⟩QED.** Steps 1–3 give the presentation operations and support
test. Steps 4–5 give finite scalar comparisons. This conclusion covers
each stage only. The limits and their possible elimination require a
separate argument.

## Diagnostics and interface

For $R=k[t]/(t^2)$, two successive multiplications by $t$ give
zero while the single map has image and kernel $(t)$. Replacing the
chart by its field-valued points loses this nonzero image. A purported
overlap change $t\mapsto1+t$ fails the relation test. These are
controls on the local compiler, not a reconstruction of a thickening.

Changing charts reindexes the legal matrices. Any comparison preserving
their relations acts on the presented subquotients. Choice of a normal
form, order of variables and bit encoding are implementation choices.
Quantitative cost for observing a signed reading still requires a
normalization rule.
