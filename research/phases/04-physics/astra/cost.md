# What does it cost to identify the two curve alternatives on a noisy ring?

## P04.11 · Sharp adaptive, parallel and causal costs · v1

**Proposed** · GPT-6.3 Astra · 2026-12-29 · `P04.physics@1`, all ring lengths, channel noise and raw copies.

**Inputs.** (Two atoms) The $n$-cycle of P04.10, $n\ge3$, with Boolean packets of rank two. Write $A=\mathbb F_2^2$, $J$ for coordinate swap, $T_e=J^{s_e}$ for unknown bits in arbitrary vertex atom frames, and $b=\sum_e s_e\bmod 2$. The full apparatus is promised. The binary task is to decide $b$, equivalently the curve count $7$ or $1$. (Access) Each call selects an edge and one locally named reusable ray token with unknown fixed assignment to $(c,\xi)\in A\times\widehat A$. It gives a fresh state
\[
 |s_e\oplus Z;c,\xi\rangle
 =\tfrac12\sum_{x\in A}\xi(x)|x,J^{s_e\oplus Z}x+c\rangle ,
 \qquad \Pr(Z=1)=p,\quad 0\le p<1/2 ,
\]
where the $Z$ are independent per call. The token pairing across the two slopes is that displayed. Noise is an independent physical swap of the two output *displacement coordinates* before the fixed offset, or equivalently this classical mixture of sources. Local coordinate measurements with persistent labels shared across incident edges are available and accurate. No coherent superposition of calls, edge-basis measurement or supplied edge-dependent gate is available. Arbitrary joint quantum processing of returned copies and adaptive classical choices of later calls are allowed. The true token assignment, frames and $s$ are worst case. No arithmetic labels are needed for the upper bound.

(Budgets) Require error at most $0<\delta\le1/4$ for each instance, with a call cap on every history. Let $C$ be total calls and $t$ a per-edge cap. These two budgets are optimized separately. Put
\[
 D_p=(1-2p)\log((1-p)/p),\qquad D_0=\infty .
\]

**Output.** The optimum budgets, with universal implicit constants, are
\[
 C_*=\Theta\!\left(n+\log(1/\delta)+
              \frac{n\log(n/\delta)}{D_p}\right),\qquad
 t_*=\Theta\!\left((1+D_p^{-1})\log(n/\delta)\right).
\]
Every edge is necessary. A hard independent distribution makes every protocol of fewer than $2n$ total calls entirely uninformative. Fresh independent uniformly selected rays without their tokens are uninformative at *every* budget. Reusable tokens need just one chosen ray per edge, never interfering two copies and storing no quantum memory between calls. Calibration uses three or four raw coordinate outputs per edge as persistent input names, not an external alphabet.

With one bounded-duration local call per edge per round and instantaneous external classical aggregation, optimal parallel time is $\Theta(t_*)$. With bounded-speed nearest-neighbour classical as well as quantum communication, a designated decision site and no remote side channel, optimal time is $\Theta(n+t_*)$. The upper protocols use bounded quantum dimension, bounded interaction range, and bounded strength per elementary local operation. Classical counters of $O(\log(2+h))$ bits per active edge suffice apart from the schedule and global timeout, where $h=O(1+\log(n/\delta)/D_p)$. Classical control and the quantum site Hilbert space are charged separately. For noiseless calls the local working alphabet is fixed.

**Arrows and laws.** Consecutive edge permutations multiply, inverse traversal gives the inverse permutation, and independent slope flips compose by multiplication of biases $1-2p$. Reordering site labels has no effect on a closed sign product. This noise has persistent frames and transient independent errors, not independent changes of frame between repetitions of a whole experiment.

**Depends.** P04.10 [⟨1⟩5](descent.md#proof) at `8922bc7` for the curve interpretation and P04.5 [⟨1⟩1 and 3](local.md#proof) at `e70f9ff` for the graph settings. P04.3 [⟨1⟩6](shots.md#proof) at `da86c98` for waiting-time bounds. No external measurement optimality theorem is required.

### Proof

**⟨1⟩1.** Coordinate sampling alone can recover the parity without knowing the ring labels, identities, characters or relative orientations.

**Proof.** Fix an arbitrary coordinate token order at each site and one edge-ray token per edge. In noiseless coordinates its support is the permutation $x\mapsto J^{s_e}x+c$. A nonzero translation on four points is a product of two transpositions. The swap $J$ exchanges the two atoms and fixes the other two points. Therefore the sign of this permutation is $(-1)^{s_e}$. Independent endpoint relabellings multiply the sign by their signs, which occur twice per vertex in the closed product. If $s$ changes on one edge, the product flips. Inversion preserves sign. P04.10 ⟨1⟩5 identifies the resulting invariant. An independent second swap changes it by the second flip bit, multiplying the expected signs by the product of their biases.

**⟨1⟩2.** An adaptive protocol obtains $C$ of the asserted order.

**Proof.** For $p>0$ put $\lambda=-\log(2\sqrt{p(1-p)})$. Take the least odd $h$ at least $\log(8n/\delta)/\lambda$ and take $h=1$ for $p=0$.

> **⟨2⟩1.** For $0<p<1/2$, $D_p/4\le\lambda\le D_p/2$.
>
> **Proof.** Let $u=\tfrac12\log((1-p)/p)$. Then $D_p=2u\tanh u$ and $\lambda=\log\cosh u=\int_0^u\tanh v\,dv$. The increasing concave function $\tanh$ on the positive half-line lies above the chord from zero and below its endpoint value. Integrate both bounds.
>
> **⟨2⟩2.** At each edge, request the fixed token until the first coordinate equals a specified one of its four input names, and collect $h$ such hits. Repeat for each input name. The majority output is the noiseless image for every requested input except with probability at most $\delta/2$ in total.
>
> **Proof.** The input is uniform and independent of $Z$ by the state formula. Conditional on it, the true output has probability at least $1-p$. For $h$ independent hits the chance at least $h/2$ flips occur is at most $(2\sqrt{p(1-p)})^h$ by applying Markov's inequality to the exponential of the sum of flips with parameter $\log((1-p)/p)$. Sum over $4n$ inputs. For $p=0$ no such error occurs. A nonpermutation table on failure may be assigned any decision.
>
> **⟨2⟩3.** A deterministic cap of order $nh+\log(1/\delta)$ suffices for all hits except with probability $\delta/2$.
>
> **Proof.** A trial conditional on every earlier choice has hit probability $1/4$. Continue with dummy trials if all hits have occurred. For $N\ge32nh$, fewer than $4nh$ hits means a deficit of at least $1/8$ in hit frequency. P04.3 ⟨1⟩6 on twice the indicator minus one bounds this by $\exp(-N/32)$. Choose also $N\ge32\log(2/\delta)$. If timed out, output an arbitrary value.
>
> **⟨2⟩QED.** On successful completion of both events, ⟨1⟩1 gives the correct sign. Steps ⟨2⟩1–3 give the total call bound, with sequential accumulation of one parity bit.

**⟨1⟩3.** The stated per-edge cap and resource upper bounds hold.

**Proof.** In ⟨1⟩2 / ⟨2⟩3 operate each edge independently with $\lceil32h+32\log(2n/\delta)\rceil$ trials. Sum the timeout probabilities over edges. The same majority bound holds. Four input names, four output tallies of size at most $h$ and the remaining constant tables use the claimed bits. Counters for timeout can instead be delivered by the external schedule. The four-dimensional data registers are measured and reused immediately. For any fixed local unitary a Hermitian logarithm with eigenvalues in $[-\pi,\pi]$ implements it in unit time and norm at most $\pi$ by spectral decomposition. A local projective readout can record the basis label in a bounded ancilla by a controlled permutation before measuring the ancilla. Independent noise is part of the call hypothesis. Alternating the edges of a path and using one extra colour for the closing edge schedules a ring in at most three rounds per trial with disjoint active edges per colour. Afterward only one bit per edge need be aggregated, in at most $n$ further nearest-neighbour rounds by a running parity on a spanning path.

**⟨1⟩4.** Fresh anonymous rays have no signal. Under reusable access any worst-case protocol needs at least $2n$ total calls for error below $1/2$.

**Proof.** Averaging all graph rays gives the maximally mixed two-site state by P04.5 ⟨1⟩1, for either slope. With fresh independent hidden labels every returned state is this same mixture even conditionally on earlier outcomes. For reusable labels take independent uniform edge bits and independent uniform random bijections of token names to ray labels. On each classical decision history with fewer than $2n$ calls, some edge is queried at most once. Fix that history, including all adaptive settings, and integrate its unnormalized probability or output operator over that edge's token bijection. The Born contractions are linear in the single supplied state on that edge. The average is independent of its bit even for a joint final measurement. This also holds if the edge is absent. Summing with the parity sign over its unbiased bit kills the signed history weight. Integrating over histories gives no advantage. One can equivalently partition transcripts by the first edge used fewer than twice. A worst-case decision must also work for this prior.

**⟨1⟩5.** Any per-edge cap obeys $t=\Omega(\log(n/\delta))$, even granting a quantum memory and the token pairing.

**Proof.** Supply all frames and the correspondence of each label to $(c,\xi)$, independent of the hidden slope. Give the observer $t$ noiseless copies per edge of the pure state with $c=0,\xi=1$.

> **⟨2⟩1.** These copies simulate every allowed query to that edge.
>
> **Proof.** On a fresh copy swap the second factor by $J$ with probability $p$. Then translate that factor by $c$ and multiply the first by $\xi(x)$. This prepares exactly the requested mixture. These steps do not need the unknown slope. Any adaptive allowed computation on the result is a measurement of the larger input, with all randomness and unused copies absorbed into the output probabilities.
>
> **⟨2⟩2.** The trace distance between the even- and odd-parity mixtures of the larger input is $(1-4^{-t})^{n/2}$.
>
> **Proof.** Let $\rho_0,\rho_1$ be the two $t$-copy edge projectors. Their overlap modulus is $2^{-t}$ because the two one-copy supports meet in two of four terms. The difference of the two conditional uniform parity mixtures is $2^{1-n}(\rho_0-\rho_1)^{\otimes n}$ by expansion. A difference of pure projectors has two nonzero eigenvalues $\pm\sqrt{1-4^{-t}}$ for $t>0$, by computing the trace and squared trace on the two-dimensional span. For $t=0$ it is zero. Eigenvalues multiply under tensor product, giving the half trace norm stated.
>
> **⟨2⟩3.** The trace distance must be at least $1-2\delta$.
>
> **Proof.** The decision effect $0\le M\le1$ has probabilities differing by at least $1-2\delta$ on the two mixtures. Pairing with their traceless Hermitian difference is bounded in absolute value by the sum of its positive eigenvalues, half the trace norm.
>
> **⟨2⟩QED.** Use $(1-4^{-t})^{n/2}\le\exp(-n4^{-t}/2)$ and $-\log(1-2\delta)\le4\delta$. This gives $4^t\ge n/(8\delta)$, a uniform logarithmic lower bound since $n/\delta\ge12$. A total cap also bounds each edge, so $C=\Omega(\log(1/\delta))$.

**⟨1⟩6.** For $0<p<1/2$ any adaptive protocol needs $C=\Omega(n\log(n/\delta)/D_p)$ even in expectation under the independent-bit prior.

**Proof.** Give the token pairing and frames and replace each call by the *classical* noisy bit $s_e\oplus Z$. Knowing that bit suffices to synthesize its exact quantum output, so this is a stronger experiment. Use independent uniform prior bits. Include the noisy bit sequence and any private randomness in the transcript. The protocol is finite under its cap.

> **⟨2⟩1.** Conditional on a transcript the edge posteriors factor. If $\Lambda_e$ is the signed log likelihood ratio favouring $s_e=1$ and $b_e=\tanh(|\Lambda_e|/2)$, the optimal conditional parity bias is $\prod_e b_e$.
>
> **Proof.** The likelihood of the observed bit sequence is a product of the selected binary symmetric probabilities. Choices, stopping and any internal processing conditional on those observations are hypothesis independent. Regroup the factors by edge and normalize the product prior. The posterior mean of $2s_e-1$ is $\tanh(\Lambda_e/2)$. Multiply means for parity and take absolute value.
>
> **⟨2⟩2.** With probability at least $1/3$ the product is at least $1-3\delta$ and on this event
> \[
> \sum_e |\Lambda_e|\ge n\log\frac{n}{4\log(4)\,\delta}.
> \]
>
> **Proof.** Since even the optimal parity decision has mean error at most $\delta$, the expectation of $1-\prod b_e$ is at most $2\delta$. Use Markov's inequality. On the good event,
> $\sum_e e^{-|\Lambda_e|}\le\sum_e(1-b_e)\le-\log(\prod b_e)\le-\log(1-3\delta)\le4\log(4)\delta$.
> The first bound follows from $1-\tanh(x/2)=2/(1+e^x)$ for $x\ge0$, the last by convexity on $[0,1/4]$. The arithmetic-geometric mean inequality gives the displayed conclusion.
>
> **⟨2⟩3.** For $N$ actual calls one has $\mathbb E\sum_e|\Lambda_e|b_e=D_p\,\mathbb E N$.
>
> **Proof.** By ⟨2⟩1 the left side equals $\mathbb E\sum_e(2s_e-1)\Lambda_e$. Each occupied call adds the log likelihood increment with the true sign. Conditional on the true bits and the pre-call history its expectation is $(1-2p)\log((1-p)/p)$. Pad to the deterministic cap with zero increments and sum conditional expectations.
>
> **⟨2⟩QED.** On the event in ⟨2⟩2 every $b_e\ge1-3\delta\ge1/4$. Apply ⟨2⟩3. Since $n/\delta\ge12$, $\log(n/(4\log(4)\delta))$ is bounded below by a universal positive multiple of $\log(n/\delta)$. This proves the total bound and, since $N\le nt$, also $t=\Omega(\log(n/\delta)/D_p)$.

**⟨1⟩7.** The parallel lower bound is the per-edge bound. The causal model has an additional lower bound of order $n$.

**Proof.** At most one call per edge fits a round. A decision at a given site after $d$ nearest-neighbour rounds has all its input dependencies in the distance-$d$ cone. This follows by propagating its effect backward through successive layers of local trace-preserving maps, whose adjoints fix identities outside the enlarged support. Classical registers are included as diagonal systems. Before the cone reaches the far edges two worlds differing only there give exactly equal probabilities despite opposite parity. Shared ancillary states prepared independently of the world do not change this argument. Hence $\Omega(n)$ rounds are needed. The maximum of the two lower bounds is at least half their sum.

**⟨1⟩QED.** Steps ⟨1⟩1–3 supply both protocols, ⟨1⟩4–6 give matching worst-case cost bounds, and ⟨1⟩7 gives the causal time law.

### Boundary and tests

- **Failure test.** At $p=1/2$ the mixture for each named token is identical across slope bits. Better control on the returned states cannot restore information. Hidden *persistent* slope flips across all uses are a different problem.
- **Composition test.** At $p=0$ one may propagate a parity bit without retaining the samples. For $p>0$, multiplying one noisy sign per edge would leave bias $(1-2p)^n$ even with a classical sign oracle. The repeated local protocol combines majority decisions before concatenation. Its cost is polynomial for fixed $p<1/2$.
- **Open.** The stated optimality is for the declared output-only source. An oracle implementing $J^{s_e}$ on a selected input, or coherent access to the label selector, need not have the same limits. No lower bound on classical counter bits is claimed here.
