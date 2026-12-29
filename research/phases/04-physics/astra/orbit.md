# What must be added to a calibration diagram to make it a quantum code?

## P04.14 · Physical orbit encoding and the missing overlap condition · v1

**Proposed** · GPT-6.3 Astra · 2026-12-29 · `P04.physics@1`, adapter from D.View to a common tensor product.

**Inputs.** (Records) Finite sets $X_i$ of possible records at $N$ laboratories and a finite group $G$ acting coordinatewise by permutations on $X=\prod_i X_i$. All permitted restricted frames are projections of the common action. This holds for product site groups acting on incident records when unused sites extend freely. (Labels) Choose any set of distinct orbits $\mathcal O$. (Register resource) At each laboratory **supply** a common orthonormal record register $\ell^2(X_i)$, and for coherent operations supply a phase convention for its permutation unitaries. This is a new apparatus realization, not a renaming of a device with unknown frame. The assignment $x\mapsto|x\rangle$ stores the actual calibrated *record*, not the ray token of P04.5. A graph restriction to records $A$ corresponds to a physical algebra on these record registers only. For a partition $A,B$ use the same registers for every alternative.

**Output.** For $O=Gx$, define the two preparations
\[
  \omega_O=|O|^{-1}\sum_{x\in O}|x\rangle\langle x|,\qquad
  v_O=|O|^{-1/2}\sum_{x\in O}|x\rangle .
\]
On each region the $\omega_O$ are either exactly equal or perfectly distinguishable according to whether the corresponding records have a restricted match. For the coherent isometry $|O\rangle\mapsto v_O$, erasure of $A$ is correctable exactly when both hold.

1. The $B$-projections of any two different orbits in $\mathcal O$ are disjoint.
2. The following matrices on $A$ agree across $\mathcal O$:
\[
 K_O(y,z)=\frac{|\{b:(y,b),(z,b)\in O\}|}{|O|}.
\]
Their diagonals alone test only equality of the $A$-projection orbits. The extra entries can matter even when condition 1 holds. Every quantity is obtained by finite orbit and stabilizer operations. The exact recovery cost in reference fidelity for any failed test is the optimization of P04.12 using the cross matrices given in the proof.

**Resource obstruction.** A classical selector, even followed by arbitrary processing, cannot compile an unknown superposition of labels. A uniform coherent success amplitude $\lambda$ required to send *every* representative $|x\rangle$ to its orbit vector, with no residual which-representative record, has sharp bound $|\lambda|^2\le1/\max_{O\in\mathcal O}|O|$. For fixed representatives a deterministic isometry exists. The graph-local implementation has a separate cost.

**Arrows and laws.** A coordinatewise bijection intertwining the actions carries both preparations by the corresponding tensor permutation. Restriction acts by partial trace on physical inputs and projection on classical records. These commute for $\omega$, and the matrix $K$ is their precise defect for $v$. Restriction is contravariant on the observable sets available to an observer via inclusion into larger regions. Independent products of actions multiply the preparations and the success amplitudes.

**Depends.** Local proofs P04.12 [⟨1⟩1–2 and 5–7](recovery.md#proof) at `de35bd0` for exact and quantitative recovery. Optional local instance P04.7 [⟨1⟩1 and 6](obstruction.md#proof) at `8db8f05` for frames on the measured finite network. No coherence is imported from that instance.

### Proof

**⟨1⟩1.** Restricted orbit matching is precisely equality of the diagonal-state marginals. Failure gives trace distance one.

**Proof.** The projection of a uniform orbit is uniform on the projected orbit. Indeed it is the distribution of $g x_A$ for uniform $g$, since every full point has equally many preimages by a stabilizer coset. The same coset argument applies on $A$. Distinct projected orbits are disjoint, hence their uniform diagonal states have orthogonal supports. Equality of the projected orbits is exactly the existence of a match by the extension hypothesis. Measuring the record basis and deciding which projected orbit occurred is sufficient.

**⟨1⟩2.** The full cross matrix on the lost sites is
\[
 K_{O,O'}(y,z)=
 \frac{|\{b:(y,b)\in O,\ (z,b)\in O'\}|}{\sqrt{|O||O'|}} .
\]

**Proof.** Distinct $v_O$ are orthonormal by disjoint supports. Expand $|v_O\rangle\langle v_{O'}|$ and trace over the orthonormal basis of $B$. Equality of the two $B$ labels is the only surviving contraction. With the chosen nonnegative amplitudes there is no cancellation. Thus the cross matrix is zero exactly when the $B$ projections are disjoint. Substituting these matrices in P04.12 ⟨1⟩1–2 gives both conditions. P04.12 ⟨1⟩5–6 applies to this same isometry with the displayed cross matrices as complementary channel on matrix units.

**⟨1⟩3.** For $x=(a,b)\in O$ let $H_a,H_b$ be its two regional stabilizers. At $y=g a$,
\[
 K_O(y,z)=\frac1{|G a|}\Pr_{h\ {\rm uniform\ in}\ H_a}\{z\in g h H_b a\}.
\]

**Proof.** Given $y$, the $B$ completions are $gH_a b$, uniformly generated by $g h b$. A given completion $g h b$ occurs at $z$ if and only if $z$ is among the first coordinates of $g h H_b(a,b)$. The diagonal mass is $1/|Ga|$ by ⟨1⟩1. Multiplication gives the formula including its normalization. For $y$ outside the projected orbit the entire row is zero.

**⟨1⟩4.** Both failures in the output really occur.

**Proof.** We separate three tests.

> **⟨2⟩1.** A restricted frame match need not give physical equality of the raw pure record preparations.
>
> **Proof.** A two-element group flipping a single bit matches 0 to 1, but their orthogonal record kets are distinguished with probability one.
>
> **⟨2⟩2.** Equal diagonal privacy and disjoint survivor projections need not give equality of $K_O$.
>
> **Proof.** Let the same group flip the $A$ bit and permute $B=\{u,v,w\}$ by interchanging $v,w$. Compare $\{(0,u),(1,u)\}$ and $\{(0,v),(1,w)\}$. The first $K$ is $|+\rangle\langle+|$ and the second is $I/2$. Condition 1 holds, but the erased site can distinguish with a nonzero bias. No choice of phases on the first orbit changes its rank-one marginal.
>
> **⟨2⟩3.** Even equality of $K_O$ leaves the cross test.
>
> **Proof.** For the group flipping both bits, the equal and unequal bit-pair orbits both have $K_O=I/2$ on the first site. Their second projections coincide. The cross matrix is the flip divided by two by ⟨1⟩2.
>
> **⟨2⟩QED.** The three implications fail for different reasons. None uses an arithmetic assumption.

**⟨1⟩5.** The resource obstruction and its attaining protocols hold.

**Proof.** A classical selector dephases the logical input in the label basis.

> **⟨2⟩1.** No postprocessing of a dephased selector can encode arbitrary superpositions when $|\mathcal O|\ge2$.
>
> **Proof.** The equal-amplitude plus and minus inputs on two labels give the identical classical mixture. Their required coherent outputs are orthogonal. Even an approximate implementation in worst-case trace distance therefore costs error at least $1/2$ by the triangle inequality.
>
> **⟨2⟩2.** Any success contraction with the stipulated common amplitude has $|\lambda|\sqrt{|O|}\le1$ on every orbit.
>
> **Proof.** Apply it to the unit input $v_O$. Linearity gives $\lambda\sqrt{|O|}v_O$. If a channel has unmeasured success flags but preserves arbitrary cross-orbit superpositions with no residual representative dependence, its successful dilation must likewise be a common environment vector times this map. Pair two different orbits on a plus input as in P04.12 ⟨1⟩2 to force equality of environment vectors. Requiring all representatives and at least two orbits compares representatives within an orbit through a third one.
>
> **⟨2⟩3.** The bound is attained by a contraction. Restricting to one representative per orbit permits deterministic encoding.
>
> **Proof.** The uniform group average $P=|G|^{-1}\sum_g U_g$ sends $|x\rangle$ to $v_O/\sqrt{|O|}$ by the coset count in ⟨1⟩1. It is an orthogonal projector by inversion and multiplication in $G$. On selected orbits multiply its output by $\sqrt{|O|/\max_{O'}|O'|}$ and set it to zero elsewhere. The resulting success operator $K$ is a contraction of the required form with failure operator $\sqrt{1-K^\dagger K}$ on the original input. For a chosen section, the representatives and the target orbit vectors are two orthonormal lists. Complete them to bases to obtain a unitary extension.
>
> **⟨2⟩QED.** The bound concerns a common success amplitude on all representatives. It does not bound an isometry defined on a coherent section only.

**⟨1⟩6.** The adapter respects the specified maps.

**Proof.** A coordinatewise equivariant bijection permutes each orbit onto the corresponding target orbit without multiplicities. Apply that permutation in both formulas for the preparations. Partial traces compose by summing over the removed coordinates, giving ⟨1⟩1 or ⟨1⟩2 respectively. Independent groups have product orbits with product cardinalities, so both preparations and the independent success contractions tensor. In P04.7 ⟨1⟩1,6 the effective frames are products over sites, their restrictions extend by arbitrary frames elsewhere, and the records are the finite measured slopes or their tuples. Supplying new record registers and phase-preserving control is exactly the added assumption for this instance.

**⟨1⟩QED.** Steps ⟨1⟩1–4 classify physical hiding and coherent erasure. Steps ⟨1⟩5–6 identify the resource cost, maps and nonimplications.

### Boundary and tests

- **Failure test.** A coherent sum with unrelated phases can cancel entries in the cross matrix. The set-count form in ⟨1⟩2 is exact for the specified uniform positive lift. For other amplitudes use the actual partial trace in P04.12.
- **Composition test.** Two local gauge averages on the same registers give $P^2=P$. Two discarded environments instead twirl the *density*, leaving diagonal mixtures on representative inputs. Replacing an unobserved gauge label by a projected amplitude would change both probability and coherence.
- **Open.** This converts finite record actions with a specified common representation. Inferring a quantum phase reference from scalar data alone is excluded by ⟨1⟩5 / ⟨2⟩1 in the purely classical selection model.
