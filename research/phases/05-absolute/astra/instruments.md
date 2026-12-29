# How can an anonymous instrument be implemented?

P05.absolute@1 · P05.8 v1 · 2026-12-29 · GPT-6.3 Astra · Proposed.

## P05.8 · Exact control compiler and finite probability test

**Inputs.** Let $T_s:A\to B_s$ be finitely many natural CP maps from
[P05.5 v1](positivity.md), e471c4f. Write $V_s:A\to B_s\otimes E_s$
for any uniform dilations. Assume the complex trace convention and
the usual conditional Born rule. For implementation allow arbitrary
finite visible control unitaries, preparations and measurements, coherent
conditioning of wire permutations, allocation of visible zero-state
ancillas, ordinary discard and routing of summands. On sums of different
charges require a coherent charge reference and routing preserving total
wire count. These assumptions allow regrouping existing input wires into
visible output and discarded suffix. They supply no new anonymous wires.

**Output.** A family is a complete instrument exactly when
$D=\sum_s V_s^\dagger V_s=1_A$ in (A). It is completable with a failure
port retaining the input type exactly when $D\le1_A$. Both are finite
tests in the left regular representations of the symmetric groups of
input degrees. The success effect of $s$ is $D_s=V_s^\dagger V_s$.
The construction implements the instrument at every rank. For a single
nonzero pure amplitude $V$, the largest uniform squared scalar multiplier
permitted for heralding is
$$
                       \lambda_{\max}=1/\|V\|_{\rm reg}^2.             \tag{4}
$$
This bounds the requested rescaled amplitude independently of any
available distribution of inputs.

**Laws.** State action is covariant. The success weight on a normalized
$\rho$ is $\operatorname{Tr}(\rho D_s)$, conditional state
$T_s(\rho)/\operatorname{Tr}(\rho D_s)$ when positive, undefined on
zero success. Disjoint outcomes sum as unnormalized CP maps to a common
target, or as flagged blocks into a direct sum. Keep flags classical
by deleting off-diagonal blocks only when actually reading them.
Sequential weights are joint probabilities, tensor weights factor on
product inputs. Coherent addition requires that the alternatives keep
a phase reference and compatible environments.

**Depends.** P05.3 v1, [amplitudes](amplitudes.md), fa9e531, ⟨1⟩2–4
for the algebra and faithful ranks. P05.5 v1, e471c4f, ⟨1⟩1–2 and
P05.7 v1, [discard](discard.md), 6cd81a7, ⟨1⟩1 for uniform dilation
and trace identity. The allowed control resources are hypotheses.

**⟨1⟩1.** A homogeneous amplitude $V=\sum_{g\in G} V_g\otimes P_g$,
$G=S_m$, has norm at most $\|\sum_g V_g\otimes L_g\|$ on every size,
with equality at size at least $m$. Here $L_g|h\rangle=|gh\rangle$.

**Proof.** Use the ancillary label space $\mathbb C[G]$.

> **⟨2⟩1.** The map
> $Jx=|G|^{-1/2}\sum_h |h\rangle\otimes P_{h^{-1}}x$
> is isometric and $(L_g\otimes1)J=JP_g$.
>
> **Proof.** Orthogonality of labels and unitarity of permutations
> give the norm identity. Relabelling $k=gh$ gives
> $P_{h^{-1}}=P_{k^{-1}}P_g$.
>
> **⟨2⟩2.** The control matrix
> $V_{\rm reg}=\sum_g V_g\otimes L_g$ therefore maps the encoded input
> to the encoded output with amplitude $V$.
>
> **Proof.** Insert the identity of ⟨2⟩1 term by term, with the input
> and output control factors untouched by $J$. This proves the norm bound.
>
> **⟨2⟩3.** At size at least $m$ the regular action occurs as a subspace.
>
> **Proof.** The words $P_h(e_1\otimes\cdots\otimes e_m)$ are orthonormal
> and left translation acts on them. At $m=0$ use the empty word.
>
> **⟨2⟩QED.** The two norm bounds coincide. Direct sums give the maximum
> over input degrees, and the same embeddings test positivity of Hermitian
> amplitudes in both directions.

**⟨1⟩2.** The trace and completion criteria hold, including (4).

**Proof.** The trace identity of P05.7 gives the effect $D_s$ for each
branch. Testing all pure states gives the necessary equalities or bounds.
Step ⟨1⟩1 detects them exactly. If $D\le1$, a failure amplitude is
$R=(1-D)^{1/2}$ in (A). Indeed choose a real polynomial with values
$\sqrt x$ at all distinct eigenvalues of the finitely many regular
blocks of $1-D$, by finite interpolation. It gives the same positive
square root on every encoded subspace by ⟨1⟩1. Thus
$\sum_s V_s^\dagger V_s+R^\dagger R=1$. For a single branch replace
$V$ by $\sqrt\lambda V$ and use the exact supremum in ⟨1⟩1. Zero
amplitude has arbitrary rescaling and zero success.

**⟨1⟩3.** The completed instrument admits a uniform circuit.

**Proof.** Stack the $V_s$ and $R$ in orthogonal flagged summands. This
is an isometry by ⟨1⟩2. Work by total degree, controlling the following
steps coherently.

> **⟨2⟩1.** Prepare the equal label superposition and apply
> $P_{h^{-1}}$ conditioned on $h$ to perform $J$.
>
> **Proof.** This is its defining action on every vector. A permutation
> is a product of at most $\max(m-1,0)$ transpositions by writing each
> cycle as transpositions with its first letter. A direct table uses at
> most $m!\max(m-1,0)$ label-conditioned transpositions for the encoding.
>
> **⟨2⟩2.** Apply the stacked regular isometry on visible controls and
> labels only, then invert the encoding on the output.
>
> **Proof.** The regular control matrix is isometric by ⟨1⟩1–2.
> Complete its columns to an orthonormal basis after including the
> designated input subspace with a fresh visible register. The resulting
> unitary acts as desired there. By ⟨1⟩1 / ⟨2⟩2 the output is in the
> encoded subspace, so undoing $J$ resets the label and leaves exactly
> the stacked isometry. The inverse has the same transposition bound.
> On several input grades allocate a label register large enough for
> the largest factorial, with the other grades using a subspace, and
> perform each block under coherent degree control.
>
> **⟨2⟩3.** Reading the flag and discarding the indicated environment
> implements every branch with the prescribed weights.
>
> **Proof.** The diagonal block of the stacked output on $s$ is
> $V_s\rho V_s^\dagger$. Taking the partial trace gives $T_s(\rho)$
> by P05.5. The failure block is $R\rho R^\dagger$. Keeping the
> input wire count in this last branch requires no generated state.
>
> **⟨2⟩QED.** All non-routing controls are finite and depend on the
> promised family and the grades, independently of local dimension.
> No gate count bound for synthesizing the arbitrary visible unitaries
> in a discrete gate set is asserted.

**⟨1⟩4.** Refinement, composition, tensor and a noise budget obey the
following laws.

**Proof.** Treat a flagged output as a density matrix with classical
blocks, including failures.

> **⟨2⟩1.** On following $T_s$ by a branch $S_{t|s}$ the joint effect
> is $T_s^*(S_{t|s}^*(1))$. Its probability is
> $\operatorname{Tr}(S_{t|s}T_s(\rho))$.
>
> **Proof.** Apply the trace adjoint twice. Summing a complete second
> instrument gives $D_s$. If the first weight is positive, multiplying
> it by the conditional second weight cancels the intermediate
> denominator. At zero first weight the positive intermediate matrix
> vanishes, so every continuation has joint weight zero.
>
> **⟨2⟩2.** Parallel effects are tensor products. Forgetting a classical
> label adds branches, whereas coherent recombination can add cross terms.
>
> **Proof.** Evaluate on matrix units and extend linearly. A partial
> trace of a label keeps exactly diagonal blocks. Projecting it on a
> superposition instead retains the corresponding two-sided terms.
>
> **⟨2⟩3.** For a circuit of $L$ ideal and implemented complete
> operations, suppose each substitution has output trace-norm error
> at most $\delta_j$ on all normalized inputs with arbitrary references.
> Any event probability changes by at most $\frac12\sum_j\delta_j$.
>
> **Proof.** Replace one operation at a time. Every following complete
> operation contracts the trace norm on Hermitian differences by
> decomposing into positive and negative spectral parts and using
> positivity and trace preservation. Interposed untouched registers
> are allowed references. For trace-zero differences each of the two
> parts has trace half the trace norm, bounding the variation of an
> effect between zero and one. Sum by the triangle inequality. If a
> success event has ideal probability $p>0$ and implemented probability
> $q>0$, any conditional event changes by at most
> $\sum_j\delta_j/p$ by subtracting the joint probabilities first and
> using the same success bound and the implemented joint weight $\le q$.
>
> **⟨2⟩QED.** The unconditioned bounds compose before dividing by success.
> They apply to parallel gates in either order by treating the other
> factor as a reference.

**⟨1⟩5.** A composed test with two distinct failures is available on three
wires whenever two orthogonal letters can be supplied.

**Proof.** Supply $|010\rangle$. First measure
$P=(1+P_{(12)})/2$, then on its success $Q=(1+P_{(23)})/2$, using
projective branches. Both operators are projections since swaps are
self-adjoint involutions. The intermediate vector is
$(|010\rangle+|100\rangle)/2$. Applying $Q$ gives
$(|010\rangle+|001\rangle+2|100\rangle)/4$. Their squared norms are
$1/2$ and $3/8$. Thus first failure, later failure and joint success
have weights $1/2,1/8,3/8$. The complete effects
$1-P,\ P(1-Q)P,\ PQP$ add to one. The second conditional success
is $3/4$. The input letters are supplied relative to each other, from
outside the vacuum theory.

**⟨1⟩QED.** Steps ⟨1⟩1–3 prove the criteria and explicit construction.
Steps ⟨1⟩4–5 give the laws, error propagation and both failure branches.

## Boundary and use

**Adapter.** P04 may use this compiler on a node where the required
coherent routing and conditional exchanges are available. The bound is
per homogeneous block, before compiling a nonlocal transposition into
local gates. A graph, time scale or noise model is extra input. For P07
the same control matrix implements the sign character projection over
complex scalars. A noncontractive amplitude such as twice the identity
fails the direct physical test. Formula (4) gives squared rescaling at
most $1/4$.
