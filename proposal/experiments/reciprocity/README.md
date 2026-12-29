# Quadratic reciprocity from two marked Fourier measurements

Let \(p,q\) be distinct odd primes, \(N=pq\), \(a\in(\mathbb Z/N)^\times\), and
\[
  \zeta_n=e^{2\pi i/n},\qquad
  \gamma_n(b)=\frac{1}{\sqrt n}\sum_{x\bmod n}\zeta_n^{b x^2}.
\]
Use positive real square roots. The comparison below gives a qubit whose
ideal \(X\) outcome is
\[
 \boxed{
 W=\frac{\gamma_N(a)}{\gamma_p(a\bmod p)\gamma_q(a\bmod q)}
   =\det M
   =\left(\frac qp\right)\left(\frac pq\right)
   =(-1)^{((p-1)/2)((q-1)/2)} .
 }
\]
Here \(M\) is the matrix of transition probabilities between **labelled**
Fourier measurements. Its determinant is an orientation sign. The last
equality needs an argument beyond CRT. The proof below supplies one.

The experiment needs no value of \(a\), no Gauss phase as a supplied gate,
and no controlled application of either unknown measurement. It does use
coherent operations on known position registers. The sign is also accessible
from classical data about the labelled rays. There is no speedup claim.

## 1. Markings and the promise

Write \(A=\mathbb Z/N\) and use the CRT map \(x\mapsto(x_p,x_q)\) on
both positions and outcome labels. The computational projectors are
\(E_x=|x\rangle\langle x|\). For a perfect symmetric bicharacter \(B\)
we receive the projective measurement with effects
\[
 P^B_t=|b_t\rangle\langle b_t|,\qquad
 |b_t\rangle=N^{-1/2}\sum_{x\in A}B(x,t)|x\rangle .
\]
Perfect means that the labels run through the characters exactly once.
The ket formula fixes representatives for the calculation. The laboratory
only has to implement the projectors, with the specified classical labels.

* The global device \(G\) has \(G(x,t)=\zeta_N^{axt}\).
* The local device \(L\) is a product of two independent measurements,
  \(L(x,t)=\zeta_p^{a x_p t_p}\zeta_q^{a x_q t_q}\).
  The local characters are induced from the global one along the additive
  embeddings \(j_p(z)=qz\) and \(j_q(w)=pw\). This choice matters.

Thus \(L(x,t)=G(x,st)\) with \(s=p+q\bmod N\), a unit. In particular
\[
 M_{u,t}=\operatorname{tr}(P^G_uP^L_t)=\mathbf 1_{u=st}.
\]
The two unordered measurements coincide. The label correspondence has
content. Within the promise of linear primitive character labels, preparing
the local ray \(P^L_1\) and measuring it globally certifies compatibility
in one readout if the answer is \(s\). This check can be omitted from the
interferometer.

## 2. A phase-free invariant and what it obstructs

In fact let \(A\) be **any finite abelian group of odd order** \(N\).
For a perfect symmetric bicharacter \(B\), define
\[
 g(B)=N^{3/2}\sum_{x\in A}\operatorname{tr}(E_0P^B_0E_xP^B_x)
     =N^{-1/2}\sum_x B(x,x).
\]
Each loop contributes \(B(x,x)/N^2\). The left side uses only projectors.
It survives independent phase changes of every position or measurement
ket, including outcome-dependent phases. A matrix with the measurement
kets as columns can be rephased to make **every diagonal
entry** \(1/\sqrt N\). Its raw trace then becomes \(\sqrt N\).

**Orientation lemma.** For any two such pairings \(B,C\) on the same group,
\[
 g(B)\overline{g(C)}
 =\det\big[\operatorname{tr}(P^B_uP^C_t)\big]_{u,t}.
\]

**Proof.** Set \(F_B(x,t)=B(x,t)/\sqrt N\) in the displayed mathematical
convention. It is unitary, \(F_B^2=J\) where \(J|x\rangle=|-x\rangle\),
and \(\operatorname{tr}F_B=g(B)\). Symmetry and invertibility of 2 give
\[
 |g(B)|^2=N^{-1}\sum_{x,y}B(x-y,x+y)
          =N^{-1}\sum_{v,w}B(v,w)=1 .
\]
On the two eigenspaces of \(J\), of dimensions \((N+1)/2,(N-1)/2\),
the eigenvalues of \(F_B\) lie respectively in \(\{1,-1\}\) and
\(\{i,-i\}\). The trace is a Gaussian integer of norm one. The block of odd
dimension contributes one unmatched eigenvalue. The other block contributes
zero trace. The block dimensions fix which axis the trace lies
on. For a fixed trace the four multiplicities are fixed. Reversing the
trace exchanges one eigenvalue with its negative and reverses the determinant.
Thus the trace ratio equals the determinant ratio for \(F_B,F_C\).

The two character lists differ by a permutation \(M\), so \(F_C=F_BM\)
and \(M_{u,t}=\operatorname{tr}(P^B_uP^C_t)\). Its determinant equals its
inverse, proving the lemma. This argument uses no reciprocity law.
For a third pairing \(D\), the signs compose as
\(W(B,C)W(C,D)=W(B,D)\), where \(W(B,C)=g(B)\overline{g(C)}\).

**Scope of the obstruction.** The maps \(e_t\mapsto P^B_t\) and
\(e_t\mapsto P^C_t\) identify the same real space of diagonal observables
with the real pointer space. Their relative map is \(M\). It fixes the
constant vector, so its sign is also the orientation on the traceless part.
A negative sign prevents an orientation-preserving identification that
matches the same rays with the prescribed relative label orientation.
Every permutation still has a unitary implementation. An extra calibrated
phase on one interferometer arm can change the readout. There is no absolute
obstruction to coherent comparison or invariant of bare Hilbert dimensions
asserted here.

Symmetry is substantive. On \(A=\mathbb F_3^2\) the perfect alternating
pairing \(\zeta_3^{x_1t_2-x_2t_1}\) has \(g=3\), since every diagonal
value is 1. Its unordered Fourier rays are the same as for the dot product.

## 3. Blind interferometer with destructive measurements

For the cyclic and product rings in §1 write \(B(x,t)=\psi_B(xt)\).
The extra resources are a phase-calibrated control qubit, known position
preparations \(|0\rangle\) and \(|h\rangle=N^{-1/2}\sum_x|x\rangle\),
a controlled swap, and known reversible arithmetic acting as permutation
matrices, including controlled translations. On the local side all ring
arithmetic is componentwise. A known computational Bell pair suffices for
loading a reference from a destructive device. No comparison of unknown
ket phases, unitary dilation of the device, or inverse measurement is needed.

1. **Load one reference for each device.** Measure the first half of
   \(N^{-1/2}\sum_x |x,x\rangle\) in \(B\). For outcome \(t\), the second
   half is in the transposed effect \( (P^B_t)^T=P^B_{-t}\). If \(t\) is a
   unit, apply \(|x\rangle\mapsto|-tx\rangle\) to obtain the ray of
   \(|b_1\rangle\). Otherwise retry offline. Success has probability
   \(\varphi(N)/N\) per attempt. Each reference stays present in **both**
   branches, so its preparation phase is common.
2. **Route the superposition.** Start with a control in \(|+\rangle\)
   and work registers \(X,Y\) in \(|h\rangle|0\rangle\). Swap the work
   registers on control 1 using the position identification. On each
   work register and its own reference apply
   \(|x,z\rangle\mapsto|x,z-x^2\rangle\). Since translation \(T_d\)
   has eigenvalue \(\psi_B(-d)\) on \(|b_1\rangle\), this leaves both
   references intact and gives
   \[
     \frac{|0\rangle|c_G\rangle|0\rangle+
           |1\rangle|0\rangle|c_L\rangle}{\sqrt2},\qquad
     |c_B\rangle=N^{-1/2}\sum_x\psi_B(x^2)|x\rangle .
   \]
3. **Measure both work registers unconditionally**, \(X\) in \(G\) and
   \(Y\) in \(L\), obtaining \(t,u\). Completing the square gives
   \[
    \frac{\langle b_t|c_B\rangle}{\langle b_t|0\rangle}
     =g(B)\,\psi_B(-t^2/4).
   \]
   Division by 4 uses the inverse in the appropriate ring. Both alternatives
   encounter the same recorded bras. Their arbitrary phases cancel in these
   ratios. Even a destructive instrument gives this reduced control state
   after discarding the measured systems, since only its effects enter.
   Each pair has probability \(1/N^2\). The normalized control is
   \[
   \frac{g(G)\psi_G(-t^2/4)|0\rangle+
         g(L)\psi_L(-u^2/4)|1\rangle}{\sqrt2}.
   \]
4. **Correct and read.** On control 0 translate the global reference by
   \(-t^2/4\). On control 1 translate the local reference by \(-u^2/4\).
   The control now holds
   \((g(G)|0\rangle+g(L)|1\rangle)/\sqrt2\) for **every** \(t,u\).
   Measuring \(X\) on this qubit gives \(W\) deterministically in the ideal
   model. The two references return to their input rays. If the readouts
   are discarded without correction, the control has \(\langle X\rangle=1/N\)
   for both signs, as follows from the overlap of the two work states.

The circuit contains no Legendre symbols, mod-four decision, or relative
character multiplier \(s\). Known coherent arithmetic and the device
labelling are genuine inputs. The claim does not cover uncontrolled phases
of the arithmetic permutations or a dephased control.

### Alternative with equality tests and reversible readout

If each measurement can be run coherently and inverted, the arithmetic gates
and references can be dispensed with. Copy its label into a clean register,
then invert the device. For a projective measurement the resulting map is
\(|v\rangle\mapsto\sum_t P^B_t|v\rangle|t\rangle\). Indeed, projection
onto pointer \(t\) after the device equals applying \(P^B_t\) before it on
the clean input subspace. Apply each device and its inverse unconditionally,
controlling only the copy into the shared label register by the branch.
Keep equality of position and label, erase the equal label by the position,
then project the work register onto \(|h\rangle\). Starting at \(|0\rangle\)
the branch amplitude is
\[
 \langle h|\sum_x E_x P^B_x|0\rangle=g(B)/N.
\]
The success probability is \(1/N^2\), with the same conditional sign.
This version works for the general lemma and needs only the matching of
position and outcome labels, with their origins, plus the stated coherent
access. No quadratic phase is programmed.

### Destructive readout with no ring arithmetic

There is also a low-visibility test using only labelled destructive devices,
computational preparations, two Bell pairs and one controlled cyclic
permutation. Steer independent uniform outcomes \(x\) on \(G\) and \(y\)
on \(L\) as in step 1, keeping every outcome without relabelling.
Conditioned on \(x,y\), take the product state with factors
\[
  E_0,\quad (P^L_y)^T,\quad E_y,\quad |h\rangle\langle h|,\quad
  E_x,\quad (P^G_x)^T
\]
the expectation of a left cyclic shift is the trace of their ordered
product. This follows by contracting the six ket-bra overlaps. The trace
is \(\overline{G(x,x)}L(y,y)/N^3\) because steering transposes the rays.
A controlled shift with the control prepared in \(|+\rangle\) and measured
in \(X\) reads the real part. Averaging over \(x,y\) gives \(W/N^4\).
This particular test trades signal strength for weaker access to the devices.

## 4. Where reciprocity enters

**What CRT gives.** The product device has
\(g(L)=\gamma_p(a_p)\gamma_q(a_q)\).
Writing \(q^{-1}\) modulo \(p\) and \(p^{-1}\) modulo \(q\), the inverse
CRT map yields
\[
  g(G)=\gamma_p(a_p q^{-1})\,\gamma_q(a_q p^{-1}).
\]
For an odd prime \(r\), each \(y\) has \(1+(\frac yr)\) square roots,
including the convention \((\frac0r)=0\). Summing over \(y\) and changing
variables gives \(\gamma_r(b)=(\frac br)\gamma_r(1)\) for units \(b\).
Consequently \(W=(\frac qp)(\frac pq)\). This identifies a product of
symbols. It has not yet evaluated it. Independence of the **joint** choice
of \(a\) also follows directly from \(M_{u,t}=\mathbf1_{u=st}\).

**The extra sign calculation.** We can now set \(a=1\). Let \(F_n\) have
entries \(\zeta_n^{xt}/\sqrt n\) in the order \(0,\ldots,n-1\).
For odd \(n\), the Vandermonde formula and unitarity give
\[
 \det F_n=n^{-n/2}\prod_{0\le j<k<n}(\zeta_n^k-\zeta_n^j)
         =i^{n(n-1)/2}.
\]
Indeed each difference is \(2i e^{\pi i(j+k)/n}\sin(\pi(k-j)/n)\).
All sines are positive. The product of exponentials is
\(e^{\pi i(n-1)^2/2}=1\). This fixes the orientation
without assuming a Gauss sum sign or quadratic reciprocity.
The CRT change of order acts on both rows and columns, so its two
determinant signs cancel. Since \(F_L=F_G M\),
\[
 \det M=\frac{(\det F_p)^q(\det F_q)^p}{\det F_{pq}}
       =i^{-pq(p-1)(q-1)/2}
       =(-1)^{((p-1)/2)((q-1)/2)} .
\]
This completes the proof. The canonical matrix phases enter the proof
only. The observable uses projectors. For classical background on the
Fourier identities and the Vandermonde calculation see
[Gurevich, Hadani and Howe, Propositions 2.2–2.3 and Appendix A.2](https://arxiv.org/pdf/0808.2447).
No novelty claim is intended.

## 5. What can be forgotten

* **All individual eigenket phases** may be forgotten. The projector loops,
  the transition determinant and all three protocols survive. The ordinary trace
  of an arbitrary measurement unitary does not.
* **A common primitive character** need not be calibrated. Changing \(a\)
  on every register compatibly leaves \(W\) unchanged. Changing only the
  global character by a unit \(d\) multiplies \(W\) by
  \((\frac dp)(\frac dq)\).
* **Relative label orientation** is essential. For the determinant alone,
  simultaneous relabelling or independent even relabellings preserve the
  sign. The labelled Fourier formulas require the pairing promise.
  Multiplying the local \(p\)-outcome labels by a nonsquare reverses \(W\)
  while preserving the unlabelled measurement, zero outcome, additive
  structure and tensor factors. Thus the pair of unlabelled
  measurements cannot determine which sign the labelling produced. A formula from
  known dimensions can of course predict the answer for the standard lift.
* **Using CRT direct-factor inclusions changes the question.** Pulling
  back the global character along \(z\mapsto q(q^{-1}\bmod p)z\) and
  \(w\mapsto p(p^{-1}\bmod q)w\) gives the coefficients
  \(a_pq^{-1},a_qp^{-1}\). Then \(L=G\), \(M=I\) and \(W=+1\).
  At \(p=3,q=7,a=1\), the marked local coefficients \((1,1)\) give
  \(s=10,W=-1\), while the direct-factor coefficients \((1,5)\) give
  \(s=1,W=+1\). The sets of physical projectors agree exactly.
* **An unrestricted choice of comparison phase** can absorb this sign.
  With \(\epsilon(n)=1\) for \(n=1\bmod4\) and \(i\) for \(n=3\bmod4\),
  \(W=\epsilon(pq)/[\epsilon(p)\epsilon(q)]\). Rephasing each dimension's
  comparison amplitude by \(\epsilon(n)^{-1}\) removes the defect. This
  would change the controlled experiment. It is distinct from changing
  the mathematical representatives of measurement rays.

## 6. Reproduction

Run `python3 -B check.py` in this directory (Python 3.9+, standard library).
The captured output is in [results.txt](results.txt). [check.py](check.py)
uses only integer arithmetic. It reduces root sums modulo the cyclotomic
polynomial computed recursively from \(z^n-1\). No numerical threshold,
sampling or Gauss sum evaluation formula enters the computed sign.

The fixed cases are \((3,5),(3,7),(5,7)\). The checks cover every common
primitive character and every joint readout, reference preparation, the
two translation signs, the equality and six-state tests, exact Vandermonde
determinants, and the orientation of the ray matching. They also vary
the global character alone, exhaust the independent local generators
with the global one fixed, and test the direct-factor convention.
There are 44 matched characters and 36,492 joint outcomes across the
three pairs. Both signs occur equally often after either independent
change of generators. The checks are symbolic calculations of the ideal
protocol, with no hardware or noise assumptions tested.
