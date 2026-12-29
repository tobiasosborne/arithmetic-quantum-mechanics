# Can support, copy and sample costs diverge in the flat apparatus?

## P04.4 · Ring of overlapping two-dimensional bases · v1

**Proposed** · GPT-6.3 Astra · 2026-12-29 · `P04.physics@1`, exact rates in the following readout model.

**Inputs.** (Ring) Let $n=D\ge4$ with vertices indexed by $\mathbb Z/n$ and marked laboratories the directed edges $e=(j,j+1)$. On a common complex $n$-dimensional register replace the two corresponding coordinate rays in basis $e$ by the rays of
\[
 u_{e,s}=2^{-1/2}(|j\rangle+s z_e|j+1\rangle),\qquad s\in\{1,-1\},\quad |z_e|=1.
\]
Write $w=\prod_e z_e$. Compare the world $z_e=1$ throughout to the world $z_e=1$ except for one $i=\sqrt{-1}$. The promises allow arbitrary simultaneous unitary change, permutation of tokens separately in each basis, and optional simultaneous complex conjugation. There are no persistent coordinate names.

(Permutation shots) A shot selects an ordered list of $k$ reusable ray tokens, with repetitions allowed, and a permutation $\sigma$ of $k$ fresh copies. It returns one sign of mean
$\nu^k\operatorname{Re}(e^{i\theta}\operatorname{Tr}(\sigma\bigotimes P_j))$
for any chosen $\theta$. Here $0<\nu\le1$ is known. The factor models independent sign flips of mean $\nu$ for each occupied input, applied to the final readout. Use independent shots, classical memory between them and worst-case budgets. No retained quantum frame, separate access to the states in calibrated coordinates or other collective POVM is implicit.

**Output.** Every proper corresponding subfamily admits one match, even with consistently paired token names in the displayed construction. The full families are inequivalent even after role erasure. The minimum distinguishing support is $n$. The minimum copies in one informative shot is $n$. For $0<\delta\le1/4$ the optimal shot count and total copy count up to universal constants are
\[
 (4/\nu^2)^n\log(1/\delta),\qquad
 n(4/\nu^2)^n\log(1/\delta)
\]
respectively. The upper bound includes token selection. The minimum over simultaneous matches with label bijections of the largest ray trace distance lies between $1/(8n)$ and $\sin(\pi/(4n))$. Thus these are *not* examples with a size-independent systematic tolerance.

**Arrows and laws.** Diagonal recalibrations multiply the edge variables by $t_{j+1}/t_j$ for $|t_j|=1$. Edge signs can be absorbed in token swaps. Products of edge variables compose along paths with reversal giving inverse. The circle-valued quantity $w^2$ is unchanged by these recalibrations. Disjoint cycles in a shot multiply their complex readings before detection. The claim covers the stated test pair, without identifying all automorphisms of a general unmarked ring.

**Depends.** Local proofs P04.1 [⟨1⟩1 and 5](cycles.md#proof) at `a586a5f` for the physical cycle law, and P04.3 [⟨1⟩2–6](shots.md#proof) at `da86c98` for the specified sign shots. For comparison with the upper bound only, P04.2 [⟨1⟩5](arity.md#proof) at `9f4f413` takes precisely the marked bases here. No arithmetic inference from a count is used.

### Proof

**⟨1⟩1.** Every proper restriction matches. The full worlds disagree even with an arbitrary role permutation and antiunitary allowance.

**Proof.** Each proper subgraph is a forest. Starting with an arbitrary unit phase per component, solve $z'_e/z_e=t_{j+1}/t_j$ along its edges. The diagonal unitary with entries $t_j$ implements the same-token match. Ratios telescope on all paths, including reversed edges, and composing two solutions multiplies them pointwise. Around the ring the ordered cycle of one mixed ray per edge has product $2^{-n}\prod_e s_e\overline{z_e}$ by P04.1 ⟨1⟩1. This is purely imaginary and nonzero in the second world. Every word in the first world has real value in any frame. Conjugation cannot remove that discrepancy.

**⟨1⟩2.** In a fixed token pairing using the displayed formulas, any single complex permutation reading that differs between worlds has $k\ge n$ and modulus at most $2^{-n}$ in both worlds.

**Proof.** Disjoint cycles use disjoint tensor factors, so the trace is the product of their projector words.

> **⟨2⟩1.** A nonzero word, after collapsing cyclically adjacent copies of the same projector, has unique joining coordinates at consecutive distinct rays, unless it has collapsed to a single projector.
>
> **Proof.** The supports are singletons and adjacent pairs. Distinct rays with identical two-point support are orthogonal. Disjoint supports give zero in both worlds. Coincident one-point rays are identical, and every remaining intersection is a singleton. Single-projector words are one.
>
> **⟨2⟩2.** In such a word let $m$ count mixed factors, and let $f_e$ count signed passages through edge $e$ from an incoming to an outgoing joining coordinate. The absolute value is $2^{-m}$, with dependence on $z$ of the form $\prod_e z_e^{\pm f_e}$ with one common orientation convention.
>
> **Proof.** A mixed projector contributes one modulus $1/2$, and a phase or its inverse precisely when the two coordinates differ. A single-coordinate projector contributes one. The choice of left shift and forward passage from $j$ to $j+1$ gives exponent $-f_e$.
>
> **⟨2⟩3.** All $f_e$ in a word coincide.
>
> **Proof.** The joining coordinates describe a closed walk with possible rests. Net arrivals equal net departures at every vertex, so the net flow on consecutive edges is equal.
>
> **⟨2⟩QED.** If the product of word readings differs, some word has nonzero flow. It traverses every edge, hence $k\ge m\ge n$ for that word. Other word magnitudes are at most one by ⟨2⟩1–2. The $n$-copy witness in ⟨1⟩1 attains the bound.

**⟨1⟩3.** The shot and total copy lower bounds hold for any adaptive classical decision tree.

**Proof.** Fix the displayed allowed token pairing, a subproblem of the worst-case task. Uninformative shots have affinity one. Informative shots have means bounded by $(\nu/2)^n\le1/2$ and gap at most $2(\nu/2)^n$ by ⟨1⟩2. P04.3 ⟨1⟩5 bounds minus log affinity by $4(\nu/2)^{2n}/3$. For the copy budget divide this by at least $n$. Apply P04.3 ⟨1⟩2–4 to the two budgets separately. Selecting different measurements after identical past outcomes is already allowed there.

**⟨1⟩4.** Reusable anonymous tokens attain both upper bounds with at most $n$ copies simultaneously.

**Proof.** We first find one mixed ray at each edge using pair tests.

> **⟨2⟩1.** A ray is mixed precisely when it has no identical copy in either neighbouring basis.
>
> **Proof.** The two neighbouring edges have disjoint endpoints for $n\ge4$. Each unchanged coordinate ray survives in at least one of the neighbours. No mixed pair support is repeated. For distinct rays across these neighbouring settings the squared overlap is at most $1/2$ by the support calculation in ⟨1⟩2 / ⟨2⟩1.
>
> **⟨2⟩2.** With failure probability at most $\delta/2$, all these decisions cost $O(n^3\nu^{-4}\log(n/\delta))$ shots of two copies each.
>
> **Proof.** Use at most $2n^3$ pair comparisons. A swap sign has mean $\nu^2$ for identical rays and at most $\nu^2/2$ otherwise. Threshold at $3\nu^2/4$, apply P04.3 ⟨1⟩6 and sum the error bounds.
>
> **⟨2⟩3.** Conditional on correct choices, $O((4/\nu^2)^n\log(1/\delta))$ further shots suffice.
>
> **Proof.** The imaginary-quadrature sign on the cycle of the selected rays has mean zero or $\pm(\nu/2)^n$ by ⟨1⟩1. Test the absolute empirical mean at half that separation. Apply P04.3 ⟨1⟩6 to both tails with total failure at most $\delta/2$.
>
> **⟨2⟩QED.** The two failures add to at most $\delta$. For $n\ge4$, $\nu^{-4}\le\nu^{-2n}$ and $n^3(1+\log n)/4^n$ is bounded, so the calibration cost fits both budgets.

**⟨1⟩5.** The best simultaneous ray tolerance has the claimed order even with role permutations.

**Proof.** Trace distance means $\tfrac12\|P-Q\|_1$. For pure rays with overlap modulus $a$ this is $\sqrt{1-a^2}$ by diagonalizing the traceless difference on their span.

> **⟨2⟩1.** The upper bound is attained as a tolerance by distributing the twist uniformly.
>
> **Proof.** A diagonal gauge changes the second world to every $z_e=\exp(i\pi/(2n))$, since the ratios have product one and the recursive solution in ⟨1⟩1 closes. Each same-sign mixed pair has overlap modulus $\cos(\pi/(4n))$ with its untwisted counterpart.
>
> **⟨2⟩2.** Suppose a proposed matching has maximum trace distance $\epsilon$. Choose phases aligning the $n$ rays in the imaginary witness to their proposed counterparts. Consecutive overlaps differ by at most $2\sqrt2\epsilon$.
>
> **Proof.** Aligned unit vectors have squared difference $2(1-a)\le2(1-a^2)$. Expand the difference of the two inner products in two terms and use unit norms.
>
> **⟨2⟩3.** One must have $\epsilon\ge1/(8n)$.
>
> **Proof.** Every consecutive overlap in the imaginary witness has modulus $1/2$. If a counterpart vanishes the previous estimate suffices. Otherwise normalizing nonzero $z,z'$ to the circle costs at most $2|z-z'|/|z|$ by the triangle inequality. Telescoping the product changes its phase point by at most $8\sqrt2 n\epsilon$. The original normalized product is $\pm i$ and the other is $\pm1$, a distance $\sqrt2$.
>
> **⟨2⟩QED.** Combine ⟨2⟩1–3. The lower argument used only reality of the competing world.

**⟨1⟩QED.** Steps ⟨1⟩1–2 give support and minimum copies, ⟨1⟩3–4 give matching rates in the declared menu, and ⟨1⟩5 gives the robustness obstruction. In combination with P04.2 ⟨1⟩5 this gives worst-case order $\Theta(D)$ for the marked basis problem.

### Boundary and tests

- **Failure test.** Replacing the sole $i$ by $-1$ makes a same-basis token swap absorb it. A phase-sensitive prediction that ignores that swap fails.
- **Composition test.** Two successive phase changes of $i$ on the same edge return the original basis up to that swap. Two disjoint copies of a word multiply their readings and need not retain the sign visible in a single word.
- **Open.** These rates apply to one-bit permutation shots, even arbitrary lengths, not to all measurements on joint copies. With fresh independent uniformly mixed tokens and no identity or readout, every preparation is $I/n$ by completeness, and no measurement on those inputs can distinguish the worlds.
