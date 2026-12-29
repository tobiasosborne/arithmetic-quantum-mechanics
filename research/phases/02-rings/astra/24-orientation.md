# Can oriented phases be erased without losing the ring?

**Proposed · P02.rings@1 · v1.** Here the setting and outcome handles
persist across trials. Only the real part of each ordered closed word
is measured. No common sign convention for imaginary parts, hidden
calibration, or known ray phases enter the object test. Losing the
ability to refer to the same outcome twice is a different problem.

## Results and proofs

### P02.40 · Real four-copy recognition on the entire ring image

**Inputs.** Arbitrary tables of real parts of the length-two and
length-four words of P02.1. Use any of the three signatures of
P02.3, retaining the orientation of word order for composition.
Uncalibrated matching may identify a global antiunitary as well as a
unitary. An unknown common quadrature rotation or reflection at a
fixed word length can first be calibrated on identical projectors
whose cyclic value is one, provided the same orthogonal change
acts on that length. With only real-part data use the test below.

**Output.** The ring-image test remains exact. For any table in this
image, **every** realization as the indicated projectors has the
same complex four-copy data up to simultaneous conjugation. No
non-ring realization of the same dimension and table is left over.
The same is true of longer words computed from it. The intrinsic
ring is unchanged. The full set of unitary and antiunitary
recalibrations is P02.6 together with its coset by ordinary
conjugation in the original ring wire. This coset acts trivially
on the ring if composed with an arithmetic-trivial matching.
If only the induced permutations are kept, identify any two lifts
inducing the same permutation.

**Depends.** Local P02.1–2 at 158b5199d13f2b9d76ef59a0fb526a656c99122b
for anchors and finite characters, P02.3 at
9e0b95251e8d00458c29c72d982b1fe1dcea89e2 for displacements, P02.4
at 3483c973bbbbce53a2cb3b50f8fddd0fc64e6f05 for the image test and
P02.5–6 at fa689bcf1f0a1b903d74fe410498bd27c5bab1d9 for intrinsic
symmetry. The argument does not assume that phases of individual
vectors can be prepared.

**⟨1⟩1.** The real table allows a finite exact search for all
projector realizations in a common anchor basis.

**Proof.** Select $C,E,F$ in an eligible triple by the probabilities
of P02.4. The one-dimensional device is tested directly. For $D>1$,
$\Re M(G)$ in P02.1 is known entrywise. For each rank-one projector
$G$ its diagonal is real and
$|G_{ij}|^2=G_{ii}G_{jj}$. Thus the remaining imaginary parts have
at most two choices per entry. Test all choices for the projector,
basis and real-word identities including the specified anchors.
This search lists exactly all realizations in the anchor coordinates,
since P02.1 ⟨1⟩2 applies to every actual one. Accept if at least
one resulting complex table passes P02.4.

**⟨1⟩2.** In any two solutions, each individual projector agrees
up to a choice of conjugation. Nonreal projectors with a common
nonreal entry must use the same choice.

**Proof.** If the vector for a ray has coordinates $z_i$, its real
projector entries are the Gram matrix of
$(\Re z_i,\Im z_i)\in\mathbb R^2$. Two lists with equal Gram
matrices are related by an orthogonal transformation: the linear
map of their spans matching the lists is well defined and isometric
by the Gram equalities and extends by choosing orthonormal
complements. On the complex line this is rotation or rotation after
conjugation. A rotation leaves the projector unchanged. For the
second assertion use
\[
  \Re\operatorname{Tr}(P_i G P_j H)
  =(\Re G_{ij})(\Re H_{ij})+(\Im G_{ij})(\Im H_{ij}).
\]
The product of two nonzero imaginary parts forces their relative sign.

**⟨1⟩3.** In any ring realization the graph of nonreal projectors
linked by common nonreal entries is connected or empty.

**Proof.** Normalize the selected chart by P02.4. In these anchor
coordinates $E$ is the entire Fourier basis of the row group $V$.

> **⟨2⟩1.** All nonreal Fourier projectors are in one component.
>
> **Proof.** For a character $k$ a Fourier entry at difference
> $\delta$ is nonreal precisely when $k(\delta)^2\ne1$.
> For a nonreal Fourier projector the exceptional set
> $\ker(k^2)$ of real differences is a proper subgroup. Two
> proper subgroups cannot cover a group. If one contains the
> other use a point outside the larger. Otherwise add points
> from their two differences to obtain a point outside both.
> The corresponding entry is nonreal for both projectors.
>
> **⟨2⟩2.** In a joint ray for $(r,s)$, a nonreal projector entry
> can occur only across a difference of order greater than two.
>
> **Proof.** In P02.3 (3) the displacements preserve each coset of
> $rV$. The projection onto a coset of any joint ray is either zero
> or another joint eigenvector with the same eigenvalues. By the
> one-dimensional joint eigenspaces, the ray has support in one
> coset. Thus any nonzero entry joins points differing by
> $\delta=rv$ for some $v=(x,\chi)$. For $2\delta=0$, apply the
> eigenvector equation for $X_{rv} Z_{sv}$ at a point $w$ in the
> support and at $w+\delta$. The two successive coordinate ratios
> differ by multiplication by
> $B_1(sv,rv)=\chi(sr x)^2=1$ since $2rx=0$. Their product is
> one because the shift is of order at most two. Each ratio is
> therefore $1$ or $-1$ and the entry is real. The translation
> and modulation taking the standard coordinates to the chosen
> anchors preserve this property, since any character is real
> on differences of order at most two. Vertical projector entries
> are already real.
>
> **⟨2⟩3.** Every nonreal entry links to a Fourier projector.
>
> **Proof.** On the cyclic subgroup generated by its difference
> choose a character taking a primitive value there and extend
> it by P02.2. It is nonreal at this difference by ⟨2⟩2.
> The Fourier projector has a nonreal entry at the same pair.
>
> **⟨2⟩QED.** The links of ⟨2⟩1 and ⟨2⟩3 connect the whole graph
> if it has any vertex.

**⟨1⟩4.** The resulting ambiguity is precisely the announced one.

**Proof.** Once any ring solution is found in ⟨1⟩1, relative to it
⟨1⟩2–3 force simultaneous conjugation or no conjugation on every
projector of every other solution. Both choices preserve the real
readings. On the original wire ordinary conjugation leaves (1) of
P02.3 in its own setting by inverting the coset character. It acts
on translation and modulation labels as $(t,\alpha)\mapsto(t,-\alpha)$.
This commutes with the centre action and fixes the extracted ring.
Composition with this antiunitary reduces the classification of every
antiunitary matching to P02.6. A second such reversal restores the
orientation. Multiplication and trace of conjugate matrices give
the corresponding conjugate words at every length.

**⟨1⟩QED.** Steps ⟨1⟩1–4 give the exact test and all orientations,
even for experiments of exponent two in which every projector can
be real in the selected coordinates.

### P02.41 · Synchronizing phase across several ports

**Inputs.** Any anchored devices with the physical promise of P02.1,
and any list of memoryless branches of P02.7. Suppose only the real
quadrature is read. In addition require the following explicit
coherent comparison. Any two tested control circuits on independent
copies can share one control, optionally swapping the arms of either
circuit before and after that circuit. They use independent fresh
inputs except for that control and retain joint success flags.
Their operations are block diagonal in the tested control, apart
from the declared arm exchanges. Each complex reading $z_a$ denotes
twice the resulting $01$ entry before measuring the initially plus
control, as in P02.7; the object cycles are taken with that same
convention. This is a joint access assumption across devices.

**Output.** Real-quadrature readings determine the whole list up to
one global simultaneous conjugation. They test the exact joint
image by a rank-at-most-one matrix followed by the oriented tests.
Thus the unmarked map recognition of P02.9 and P02.16 survives with
the same arithmetic graph. The list can include arbitrary finite
assembled readings. For independent groups of lists without cross
comparisons apply the criterion only within each group. There is
no claim about incoherent histograms or arbitrary drifting phases.

**Depends.** Local P02.1, P02.3 and P02.5–6 at the above pins.
P02.7 at f10cf813b2b2a712f3897ddbefe1388f64f3c0dc for control blocks,
P02.9 at 5b308ec021c3ab1d1b7da2fa5f798ea328e7dca2 and P02.16 at
369b34b940e1ca72a43ab39003b220695b7f8a3e for the process tests.

**⟨1⟩1.** Joint real comparisons give $\Re(z_a\overline{z_b})$.

**Proof.** On the common control, each block-diagonal circuit with
fresh input acts on the $01$ block by scalar multiplication by
$z_a$ after tracing its other outputs and retaining the designated
flag. This follows by linearity since an initial plus control has
$01$ entry $1/2$. Interchanging the two arms before and after the
second circuit replaces the coefficient by its conjugate by
Hermiticity. Using both circuits on independent registers therefore
gives the product without conditioning. The real quadrature reads
its real part. For two anchored four-word readings the same identity
can be seen by concatenating at a repeated anchor projector $F$,
since $\operatorname{Tr}(F A F B)=\operatorname{Tr}(F A)
\operatorname{Tr}(F B)$ for rank-one $F$.

**⟨1⟩2.** The matrix
$G_{ab}=\Re(z_a\overline{z_b})-\Re(z_a)\Re(z_b)$ is real positive
of rank at most one, and this condition has precisely the claimed
inverse.

**Proof.** It is the outer product of the imaginary-part list.
If every entry vanishes use zero. Otherwise choose a positive
diagonal entry, take either sign of its square root, and divide
its column by that signed root. The rank and positivity check
ensures the resulting vector has the required outer product.
The two choices are simultaneous sign reversals. This construction
also works for an infinite list if the matrix conditions are imposed
on every finite submatrix.

**⟨1⟩3.** The oriented tests on either recovered list have the
same arithmetic outcome.

**Proof.** In the original models the induced conjugation acts on
projectors as in P02.40 ⟨1⟩4. It conjugates each Kraus matrix
entrywise and the P02.7 process matrix likewise. The matrix of
$P_f$ is real, while a record matrix (20) changes to its conjugate
with the same record function and nonnegative Fourier weights
permuted by character inversion. Conjugate frames have the same
central ring action, since both conjugations on standard and
physical wires act as in P02.40. Thus the real ambiguity preserves
the P02.9 graph and the P02.16 unique map. Composites of conjugated
matrices are conjugates of the composites and all success weights
are unchanged.

**⟨1⟩QED.** Steps ⟨1⟩1–3 give the inverse with its stated extra
access. For arbitrary claimed data test that the joint matrix has
the specified form, then check the recovered oriented readings on
their respective devices. Conjugation of all controlled amplitudes
is the remaining orientation gauge.

## Sources

The [proposal p. 3](../../../../proposal/programme/03.tex) at
5af2b6838e3e881f43197efa3c01919f4f002a71 motivates the use of
oriented complex cycles. The real-entry and control synchronizations
are proved directly.

## Open scope

Fresh anonymous samples without outcome handles do not permit the
common-entry comparisons of P02.40. No assertion here fixes absolute
phases of different physical branches. P02.41 uses two independently
available trials in one shared control comparison.

## Diagnostics

Independent conjugation of one ray with a shared nonreal entry changes
the real cross word in P02.40 ⟨1⟩2. A negative diagonal entry or a
nonzero two-by-two minor of the matrix in P02.41 ⟨1⟩2 rejects a
claimed synchronization even if the single-circuit real parts look
possible.
