# Which amplitudes survive every frame?

P05.absolute@1 · P05.3 v1 · 2026-12-29 · GPT-6.3 Astra · Proposed.

## P05.3 · Stable pairing lemma and amplitude presentation

**Inputs.** Use the objects, lift convention and amplitude square (S) of
[P05.2 v1](support.md#conventions), revision 523e0ea, as definitions.
Assume (S) on all finite positive ranks and all isometries. Use all finite
complex controls. Put $X(H)=H$. Write $P_\pi$ for the representation
with $\pi^{-1}$ on the list of arguments, so $P_\pi P_\tau=P_{\pi\tau}$.
The alphabet, any Fourier basis and carrier dimension are unavailable
to a uniform circuit.

**Output.** The amplitude category $\mathcal A$ has exactly
\[
 \mathcal A(A,B)=
 \bigoplus_{m\ge0}\operatorname{Hom}_{\mathbb C}(A_m,B_m)
                         \otimes\mathbb C[S_m].                         \tag{A}
\]
A term $a\otimes\pi$ evaluates to $a\otimes P_\pi$. In particular the
only vacuum preparations land in degree zero. Equality is coefficientwise.
Evaluation at any $d\ge\max(1,\max\{m:A_m,B_m\ne0\})$ is faithful on that
hom space, with empty maximum zero. For smaller $d$ the kernel is the
simultaneous system
\[
 \sum_{\pi:\,\pi x=y} a_\pi=0
 \quad(x,y\text{ words of length }m\text{ on }d\text{ letters}).          \tag{K}
\]
This is a finite membership test for the image and the complete ambiguity
of a lift at any fixed rank, by solving the corresponding inhomogeneous
system. A pointwise family still has to satisfy the cross-size squares.

**Laws.** Composition multiplies controls and permutations on each degree.
Dagger conjugate-transposes controls and inverts permutations. Tensor adds
degrees by block permutation and convolves controls via
$(A\otimes B)_r=\bigoplus_{m+n=r} A_m\otimes B_n$.
The unit is $\mathbb C$ in degree zero. Finite sums are degreewise
orthogonal direct sums. Matrices on multiplicities implement ordinary
coherent control.

**Depends.** No proof imports. If the domain is the supported site, first
apply P05.2 v1, 523e0ea, ⟨1⟩1–4 with unitary covariance, both linked tests,
unbounded dimensions and connected tails.

**⟨1⟩1.** A matrix $D:(\mathbb C^d)^{\otimes p}\to
(\mathbb C^d)^{\otimes q}$ intertwining all unitaries is zero if $p\ne q$.
If $p=q\le d$ it is uniquely $\sum_\pi c_\pi P_\pi$.

**Proof.** This fixed-rank step will also be used after rearranging
process indices.

> **⟨2⟩1.** Different degrees vanish. Equal-degree intertwiners preserve
> letter multiplicities.
>
> **Proof.** Use the scalar phase $e^{it}I$, then arbitrary independent
> diagonal phases. A nonzero entry requires identical characters for
> all angles, hence identical exponents.
>
> **⟨2⟩2.** An equal-degree intertwiner commutes with $M^{\otimes p}$
> for every complex matrix $M$.
>
> **Proof.** Multiplicity preservation gives commutation with all diagonal
> powers, including zeros. Diagonalize $M^\dagger M$ in an orthonormal
> basis. The nonzero images of those basis vectors divided by their
> lengths are orthonormal. Completing them gives a factorization of $M$
> into a unitary, a nonnegative diagonal and a unitary. Commute past the
> three factors.
>
> **⟨2⟩3.** For $x=e_1\otimes\cdots\otimes e_p$, the coefficients of
> $Dx$ on the $P_\pi x$ are the only possible $c_\pi$.
>
> **Proof.** By ⟨2⟩1 these words exhaust the allowed support, each once.
> To evaluate on any basis word, send $e_1,\ldots,e_p$ to its successive
> letters by one matrix. Use ⟨2⟩2 and commutation of permutations with
> identical maps in every slot. For $p=0$ the empty word gives the scalar.
>
> **⟨2⟩QED.** The coefficients work on a basis and are unique. Conversely
> the displayed permutations commute slotwise.

**⟨1⟩2.** The same coefficient matrices work at all dimensions.

**Proof.** Take control matrix elements between individual grades in
⟨1⟩1. In two sufficiently large sizes compare the ordered distinct word
by the standard isometry into the larger one. Square (S) forces the same
coefficients. In a smaller size use the isometry into a sufficiently
large one and cancel its output lift. The empty controls cause no terms.

**⟨1⟩3.** Formula (A) supplies every family and its laws.

**Proof.** Identical linear maps on the slots commute with every wire
permutation, including rectangular maps. Thus the terms satisfy (S).
Composition, tensor, sums and adjoints have the displayed forms by
matrix multiplication. This also proves that the adjoint family satisfies
(S), which would not follow just by taking the adjoint of (S). The two
parenthesizations of a triple tensor index the same ordered triples and
act by the same block permutation. Unit and symmetry follow by the empty
block and exchange of consecutive blocks.

**⟨1⟩4.** Formula (K) is necessary and sufficient for pointwise vanishing.

**Proof.** The $y,x$ control block of the evaluated matrix is exactly
the indicated sum. All such blocks determine a matrix.

**⟨1⟩QED.** Steps ⟨1⟩1–3 prove the two directions and laws. Step ⟨1⟩4
keeps evaluation collisions separate from universal equality.

## Boundary and use

**Adapter.** P07 may use these permutations, sums and adjoints on any
number of copies. Coherent sums of circuits use a phase reference.
Tensoring two swaps on four wires gives $(12)(34)$, which composed with
itself gives the identity at every rank. As a failed lift-uniqueness
test, $1-(12)$ vanishes in rank one and sends the distinct two-letter
word to a nonzero difference in rank two.

**Open.** Formula (A) supplies amplitudes without arbitrary sources, cups
or evaluation maps on the anonymous object. Adding a dual object changes
the question. Occurrence of an amplitude does not by itself give a
deterministic physical gate.
