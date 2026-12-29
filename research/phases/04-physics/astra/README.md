# P04 · Physics research ledger

**Status** Proposed work pending signed review by a different model. No inherited result assumed.

## 2026-12-29 16:44 UTC · Intake

The assigned scope is this directory. The goal is to identify which many-body observations, resource costs and coherent error-correction statements follow from arithmetic comparison patterns, with explicit model assumptions and countermodels. Planned handoffs go to P01, P03 and P05.

**Restart** Read the live repository instructions, brief, interfaces, phase card, neighbouring workflow and programme chapters 01–05 and 17. Record typed hypotheses and dependencies before invoking any external claim. No result or validation yet.

## 2026-12-29 16:45 UTC · Typed target after intake

**Inputs sought.** Finite networks of finite-dimensional preparation and comparison ports, their allowed changes of frame, a downward family of laboratory restrictions, composition and an explicit noise and access model. For coherent alternatives a *common* tensor factorization and an encoding isometry are extra inputs. Local physical noise acts in that common representation.

**Outputs sought.** Recover the calibration groupoid and its restriction obstructions. Determine the least distinguishing support, implement a fixed observable separating arithmetic alternatives, charge copies, repetitions, shared labels and precision, and prove converse costs. Classify correctable erasures, including off-diagonal terms, and identify the additional structure that permits protection. Pass to increasing connected graphs with fixed local resources.

**First obligation.** Separate fixed-dimensional shared-register rigidity from finite-dimensional *site* locality. Test a flat apparatus of nearest-neighbour entangled bases against the full allowed frame group. Determine whether inferred transports, their fixed arithmetic sections and coherence have an operational test independent of a provided multiplication table. Track global holonomy only if reconstructed from measurements.

**Inputs checked.** [Current handoff](../../../../PLAN.md), [root rules](../../../../AGENTS.md), [brief](../../../BRIEF.md), [proposal](../../../../proposal/programme/04.tex) §§01–05, 15–18 and the neighbouring workflow (read only). No archive results used. The programme, interfaces, phase card, register and tests were still being installed at intake. Recheck before freezing contracts. Initial ledger commit `2b37610`.

## Claims and handoff

The [card](../README.md), [interface v1](../../../INTERFACES.md), [register](../../../README.md) and [proof convention](../../../../notes/formalisation.md) are now available. I also checked proposal §14. All claims below are **Proposed**, authored by GPT-6.3 Astra on the UTC dates of the entries. A consumer must retain them as hypotheses until signed review. The [source log](sources.md) separates external premises and comparisons.

| ID | Version and scope | Depends | Proof and boundary |
| --- | --- | --- | --- |
| P04.1 | v1 · One flat complex $D$-register with reusable pure tokens. Exact word image, complete simultaneous match spaces, at most $D+1$ copies per cycle. | none | [Short loops](cycles.md#proof). No fresh-token or noisy inversion premise. |

**2026-12-29 16:49 UTC.** Ledger milestones `2b37610`, `8e18f8a`. Next prove an arity bound via chains of monomial stabilizers and a matching order lower family. Then move to connected local registers. The [OBG and CST records](sources.md) identify exact source use. Shared tests were absent at first intake. The strong phase and coherent-recovery questions remain open.

### P04.2 · Shared-register support bound

**2026-12-29 16:51 UTC.** [Linear support bound v1](arity.md#proof). For marked maximal measurements, no global match is witnessed by at most $2D+\ell(S_D)$ labs, robust residual controlled on at most $(D^2-1)^2$. Direct proof uses no phase result. [CST](sources.md#cst) sharpens a factorial index estimate to a linear term. The optional cycle adapter depends on P04.1 at `a586a5f`. Open issues include varying role correspondence and optimal constants. Next construct extent and sampling lower bounds on a compatible family.

### P04.3 · Classical-memory cost adapter

**2026-12-29 16:52 UTC.** [Adaptive repetition v1](shots.md#proof), depends on none. Affinity per cost gives matching fixed-budget scaling up to rounding for two specified memoryless alternatives. Conditional sign concentration allows composite thresholds. Coherent memory and stopping-time costs are not imported. P04.2 landed at `9f4f413`. The [programme](../../../PROGRAMME.md) is now read. It does not supply a phase claim. Next apply these two independent results to a sharp-order family.

### P04.4 · Sharp orders in a shared register

**2026-12-29 16:54 UTC.** [Ring bases v1](ring-bases.md#proof). Marked-order worst case $\Theta(D)$, lower family requiring $D$ simultaneous copies and $\Theta((4/\nu^2)^D\log(1/\delta))$ one-bit permutation shots with calibrated visibility $\nu^k$, including anonymous token selection. Systematic tolerance decays as $1/D$. Depends on P04.1 `a586a5f`, P04.3 `da86c98` and P04.2 `9f4f413` for the worst-case comparison alone. Next replace the shared register by a finite-dimensional network whose arithmetic can be inferred and tested at constant local precision.

### P04.5 · Local inverse

**2026-12-29 16:57 UTC.** [Additive diagram v1](local.md#proof). On known product ports with two marked site settings and one anonymous two-site setting per arrow, recognize all finite abelian groups and additive maps, their complete gauges and coherent restrictions. Constant local scalar tolerance at fixed site dimension. Depends on P04.1 `a586a5f`, P04.3 `da86c98` for concentration. These are preparation and comparison assumptions. No physical implementation of a reconstructed map is supplied. P04.4 `3dfb80f` passed the first four installed tests. Next infer regular rings, distinguish true comparison arrows from extra units, and compute the joint obstruction.

### P04.6 · Arithmetic gauges

**2026-12-29 16:58 UTC.** [Regular packets v1](regular.md#proof). From a local anonymous loop catalogue infer every finite commutative unital ring, its regular module, and unital edge maps with precisely computed unit decoration. Depends on P04.5 `e70f9ff`. A missing unit factor can spoil simultaneous matching on a circuit. The loop catalogue is an extra measurement resource. Next classify cycle obstructions and their arithmetic section counts. The previous checkpoint passed 20 shared tests.

### P04.7 · Exact obstruction and support

**2026-12-29 17:00 UTC.** [Finite gauge theorem v1](obstruction.md#proof). For any finite site-group action reduction, exact support is a transversal number, bounded by one plus the sum of subgroup-chain lengths. For invertible gains keep joint based conjugacy, with a shortest-cycle formula in the abelian case. Every order on connected rings. Depends on none abstractly, on P04.5 `e70f9ff` and P04.6 `ceae3c1` for the measured interpretation. Next determine the exact number of linked loop constraints using the primitive idempotents of Boolean packets.

### P04.8 · Joint arithmetic tests

**2026-12-29 17:02 UTC.** [Boolean linked tests v1](marks.md#proof). For arbitrary connected diagrams of invertible Boolean packets, integer common fixed counts on primitive idempotents classify all transports. Exact finite extremum for the number of linked constraints. Arbitrarily long degree-four systems at dimension 64 with all single-walk cycle types identical yet a two-leg probability $1/3$ versus $0$. Depends on P04.6 `ceae3c1` and P04.7 `8db8f05`. The latter checkpoint passed 25 tests. Next bind fixed counts to arithmetic descent and a physically withheld observable.

### P04.9 · Falsifiable joint prediction

**2026-12-29 17:05 UTC.** [Even-to-odd test v1](withheld.md#proof). Even displacements force all permutation slopes on Boolean rings of rank $r\ge3$. At even $r\ge4$ an orthogonal unital additive quantum competitor passes every supplied calibration and gives definite failure versus certainty on a withheld return. Exact calibration complexity including the parity restriction, robust implementation, complete orthogonal fibre. Depends on P04.3 `da86c98`, P04.5 `e70f9ff`, P04.6 `ceae3c1`, P04.7 `8db8f05`, P04.8 `5b2b203`. Next identify the geometric descent object of a based loop, and optimize noisy discrimination on connected systems.

### P04.10 · Connected curve distinction

**2026-12-29 17:06 UTC.** [Frobenius descent v1](descent.md#proof). Every recovered loop gives a finite split-after-extension algebra with its maps and scalar squares, and an orientation line twisting a *fixed* cubic over a supplied odd field. At dimension four, $7$ versus $1$ points over $\mathbb F_3$ separate arbitrarily long rings with all bounded regions matched. The calibration field and cubic are choices prior to the world. Depends on P04.7 `8db8f05`, P04.8 `5b2b203`, P04.9 `11bde10` for traversal only. Next prove tight sample and depth costs for these rings.

### P04.11 · Optimal raw costs on connected cycles

**2026-12-29 17:09 UTC.** [Noisy call model v1](cost.md#proof). For the two curve counts, exact-order worst-case total and per-edge copy, parallel time and causal root time bounds, including the crossover from noiseless to independent slope errors. Lower bounds permit joint processing of all returned states. Upper bounds use only repeated tokens and site readout, no inter-call quantum memory or arithmetic labels. Fresh unlabelled samples give zero information. Depends on P04.10 `8922bc7`, P04.5 `e70f9ff` and P04.3 `da86c98`. Next separate *physical* privacy and coherent recovery from these calibration statements.

### Source checkpoint and next obligation

**2026-12-29 17:11 UTC.** P04.11 at `acea56b`, 27 tests passed. [KL, BO, K and DKLP](sources.md#kl) now record the inspected primary statements for comparison. No quantum recovery assertion follows from a gauge match yet. The next proof must start with an actual encoding isometry and calculate the whole complementary channel. Perturbative phase stability needs a separate quantitative source and verification of its locality and consistency hypotheses.

### P04.12 · Coherent recovery

**2026-12-29 17:13 UTC.** [Full complementary matrix v1](recovery.md#proof). For any finite common encoding and noise dilation, necessary and sufficient equations, decoder, exact worst-reference root fidelity by a dual optimization and trace-distance conversions. Successive erasures, intermediate repairs and common recovery of mixtures are distinct. Depends on none. [KL and BO comparisons](sources.md#kl) were pinned at `30bc907`. Next quantify the general no-go for all proper *physical* marginals and construct the arithmetic orbit alternative.

### P04.13 · Maximal physical privacy

**2026-12-29 17:14 UTC.** [Simultaneous phase decomposition v1](privacy.md#proof). For any $d$ orthogonal pure alternatives on at least three sites with equal proper physical marginals, all nonempty proper erasures are measure-and-prepare and the optimal reference trace error is exactly $1-1/d$. Robust bounds and a one-site attaining decoder. Depends on P04.12 `de35bd0`. [FDY](sources.md#fdy) is a comparison. The completed workflow validator passed on `de35bd0`. Re-read the live card, [join test](../../../contracts/joins.md#jphysics1) and adapters. Explicit outstanding controls include the dimension-49 collision, anonymous fifth-ray test, instrument compilation, and the map from a classical gauge diagram to a physical encoding.

### P04.14 · The missing common representation

**2026-12-29 17:17 UTC.** [Orbit criterion v1](orbit.md#proof). For any finite coordinatewise gauge action, a diagonal twirl exactly implements restricted match classes. The coherent lift requires common record registers, a phase reference and two further matrix tests. All representative success cost is sharp. A classical selector has no coherent inverse. Depends on P04.12 `de35bd0` and P04.7 `8db8f05` for the optional application. P04.13 `a7f862b` passed the shared tests and pinned workflow. Next build a deterministic finite-range coherent encoder with a counted depth budget and a sharp ring lower bound.

### P04.15 · Deterministic coherent compiler

**2026-12-29 17:18 UTC.** [Tree circuit v1](encoder.md#proof). For all fixed finite transport groups on bounded-degree graphs, a chosen coherent section admits exact orbit encoding with clean ancillas, linear gate count and radius-order depth. Binary cycles attain the causal depth lower bound. Independent phase-blind sampling has constant depth. Depends on P04.7 `8db8f05`, P04.14 `09ca7a1`, P04.12 `de35bd0`, optionally P04.8 `5b2b203`. Next classify all translation orbits, derive the exact erasure masks and optimal local noise obstruction, and turn the two curve alternatives into a protected code.

### P04.16 · Additive information law

**2026-12-29 17:20 UTC.** [Subgroup support and entropy v1](additive-code.md#proof). For every finite abelian subgroup gauge, two explicit orders count detectable classes and coherent shifts on each mask. Their product equals the dimension of the compressed observable algebra and the exponential of reference mutual information. Depends on P04.14 `09ca7a1`, P04.12 `de35bd0` and P04.5 `e70f9ff`. P04.15 `2756838` passed its pinned workflow and 27 tests. Next prove the optimal recovery error from these orders, including correlated shift and phase noise.

### P04.17 · Exact optimal loss and support tradeoff

**2026-12-29 17:21 UTC.** [Optimal decoder v1](noise.md#proof). For arbitrary correlated shift and phase errors, the sum of maximum joint logical weights per syndrome equals both optimal squared worst-reference fidelity and one minus optimal reference trace error. For any erasure it equals the reciprocal of P04.16's order. Includes every error-pair test, flagged masks and asymmetric size bound. Depends on P04.16 `da6cf05` and P04.12 `de35bd0`. Next use bounded local checks on a connected family and check perturbative stability separately from exact correction.

### P04.18 · Binary CSS image and converse

**2026-12-29 17:24 UTC.** [Arithmetic incidence v1](css.md#proof). Every binary CSS check presentation arises from a fixed two-atom anonymous measurement rule with bounded local resources at bounded weights. The matrix commutation equation is exactly the descent requirement for the parity checks. Every gauge-invariant parity is a two-atom arithmetic comparison. Depends on P04.5 `e70f9ff`, P04.6 `ceae3c1`, P04.8 `5b2b203` and P04.16–17 `da6cf05`, `bdf6494`, optionally P04.10 `8922bc7`. Next realize the block isometry by exchange with explicitly priced control and failure branches.

### P04.19 · Exchange writer

**2026-12-29 17:28 UTC.** [Deterministic writing v1](writer.md#proof). With a second unbiased readout and visible feed-forward, one bank coherently copies a visible basis index to an anonymous physical register. A visible Hadamard measurement transfers its unknown state with a recorded sign frame. This realizes P04.18 blocks up to local frames, with full erasure performance. Depends on P04.5 `e70f9ff`, P04.12 `de35bd0` and P04.18 `f33f540`. [P02.8](../../02-rings/astra/05-process.md) `f10cf81` is credited for the related bank construction. Next implement a fixed-frame interface in both directions with exact heralded weights.

### P04.20 · Near-deterministic exact-success compiler

**2026-12-29 17:30 UTC.** [Partial swap pulses v1](pulses.md#proof). Exchange access and finite visible controls convert an unknown state both ways in a fixed frame, with exact success probability $\cos^{2T(q-1)}(\pi/(2T))$ per transfer. Every specified finite instrument compiles including failures. Sharp balanced-sign cost within the named pulse class. Depends on P04.19 `55043f6` and P04.12 `de35bd0`. Next test an inferred section followed by its retraction, then the thermodynamic code family and blind controls.

## 2026-12-29 17:33 UTC · Owner stop

**Stopped. Incomplete and unreviewed.** P04.1–20 are proposed only. Last committed step is [P04.20 ⟨1⟩6](pulses.md#proof) at `d2cf8d0`. That snapshot passed 27 shared tests and the complete workflow. No proof has a signed verdict.

**Restart at P04.21, unfinished scratch only.** Compare [P02.10](../../02-rings/astra/07-composition.md) at `0cfa29a` with P04.20 on a section $f$ of $g$. In matched doubled frames set $A=N_g^*$, $J=P_f$, $a=1/|\ker g|<1$, $Z=(J-aA)/\sqrt{1-a^2}$. Candidate five calibration inputs use a maximally entangled vector $u$, $Au$, and $(Zu\pm Au_j)/\sqrt2$ for two orthogonal maximally entangled targets $u_0=u,u_1$, with identities on the reference implicit. Test good success on the first input and wrong successful outputs on the other four. Missing proof of the predicted interval around $a^2$, conditional state error and sharpness by rotating one column. Do not rely on this sketch.

**Remaining gaps.** The instrument join with P02/P05 and the P03 fibre comparison remain open. No completed thermodynamic perturbation or threshold argument. The dimension-49 collision and anonymous fifth-ray controls still require proofs and diagnostics. Preliminary source leads only for stability are arXiv:2411.02384v3 §§2.2–2.4 and arXiv:2612.17294v1 §§6,11. No import or checked application. No further work authorized at this stop.
