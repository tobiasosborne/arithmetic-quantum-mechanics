# Which open histories can be identified?

**P06.1 · v1 · Proposed.** GPT-6.3 Astra, 2026-12-29. Implements
contextual equality, functorial descent and the distinction between trace
and Gram for P06.motives@1. No finiteness or positivity premise in parts A–B.

## Definitions and interface

**Domain.** H is a small complex-linear symmetric monoidal history category.
Composition and tensor are bilinear. Fix the associativity, symmetry and
unit constraints. A dagger, when used, is conjugate-linear, identity on
objects, reverses composition, preserves tensor, squares to the identity
and makes the constraints unitary. Let $V_{XY}=H(X,Y)$.
Closing tests $L_{XY}\subseteq V_{XY}^*$ are arbitrary complex-linear
scalar readings. For a test with a reflected hole use the conjugate of
its scalar to restore linearity. Probabilities alone need a separate
polarization argument. The arrows may already include refinements.

**Arrows and laws.** A wiring $T:V_{XY}\to V_{UV}$ acts on one hole,
using fixed arrows, pre- or postcomposition, parallel composition on
either side, constraints, any declared linear refinements and optionally
dagger. Each elementary wiring is linear or antilinear. Close these under
composition, including identities. Write $T^\#l=lT$ for linear $T$,
and $T^\#l=\overline{lT}$ for antilinear $T$. These are pullbacks of
tests. Diagrams with the same unknown in several holes are compared by
replacing *one occurrence at a time*.

**Equivalence and gauge.** Put $N_{XY}=\bigcap_{l\in L_{XY}}\ker l$.
Indistinguishability is exact equality modulo $N$. Arbitrary invertible
recalibrations preserving the typed operations and transporting the test
kernels in both directions act on the answer. Preserve the labelled
readings as well when they are part of the target. An object need not be
determined by the vector space of its states.

**Depends.** None. D.Law and D.Cut in [INTERFACES v1](../../../INTERFACES.md),
revision 3306a7d, supply notation only. All categorical identities used
below are explicit hypotheses or definitions.

## P06.1 · Descent and saturation

**Inputs.** H, L and the wirings above. For part B require all trace
tests $l_g(f)=t_X(gf)$ for $g:Y\to X$, and no other independent
closings. Here $t_X$ are linear cyclic traces
$t_X(gf)=t_Y(fg)$, with $t_X(a^\dagger)=\overline{t_X(a)}$
if dagger is present. Require the partial-trace identity
$$
 t_{X\otimes Z}(b(f\otimes1_Z))
   =t_X((\operatorname{ptr}_Z b)f)
$$
for a specified linear contraction on every $b:Y\otimes Z\to X\otimes Z$.
Other refinements must pass the criterion in part A. For part C take
$X=\mathbf 1$, dagger, $H(\mathbf 1,\mathbf 1)=\mathbb C$,
$t_{\mathbf 1}(z)=z$.

**Output.** A. The objectwise quotients by $N$ carry precisely the
induced wiring operations iff each elementary $T$ satisfies
$T^\#L_{UV}\subseteq N_{XY}^{\perp}$, where the annihilator is taken
in the algebraic dual. When this fails, all-context testing gives the
largest wiring-stable subspace family invisible to the original tests.
It gives a universal quotient by that family.
B. With the stated traces and no failing refinements, this is the usual
trace radical, stable under composition, tensor and any dagger present.
C. On states it is the radical of $B(a,c)=a^\dagger c$. It equals the
zero-norm set when $B$ is positive semidefinite. Only in that case does
the induced form give a pre-Hilbert space.

**⟨1⟩1.** A single induced operation $[f]\mapsto[Tf]$ is well defined
exactly under the stated annihilator test.

**Proof.** Two representatives differ by $n\in N_{XY}$. Their outputs
differ by $Tn$, whose membership in $N_{UV}$ means exactly
$(T^\#l)(n)=0$ for each $l\in L_{UV}$, also after conjugation.

**⟨1⟩2.** Testing elementary operations suffices for the whole structure.

**Proof.** Apply ⟨1⟩1 successively to each operation. In a diagram of
several inputs replace their representatives in sequence, fixing every
other input. This also handles repeated occurrences. Every equation of
wirings, including unit, associativity, tensor interchange and dagger
involution, is inherited by taking classes on both sides.

**⟨1⟩3.** For arbitrary $L$ define $N^c_{XY}$ by vanishing against
every $T^\#l$ with source $V_{XY}$. This is the largest stable family
inside $N$.

**Proof.** Use closure under composition.

> **⟨2⟩1.** $N^c\subseteq N$.
>
> **Proof.** Use the identity wiring.
>
> **⟨2⟩2.** Every $T$ carries $N^c$ into $N^c$.
>
> **Proof.** A test $S^\#l$ on $Tn$ vanishes exactly when
> $(ST)^\#l$ vanishes on $n$. The two readings agree up to
> conjugation. The latter vanishes by definition for $n\in N^c$.
>
> **⟨2⟩3.** Any stable family $M\subseteq N$ vanishes under all
> pulled-back tests.
>
> **Proof.** For $m\in M$, $Tm\in M\subseteq N$ by stability.
>
> **⟨2⟩QED.** The inclusions and stability give maximality.

**⟨1⟩4.** A linear functor out of H factors uniquely through the
quotient by $N^c$ iff it kills $N^c$. Each original test factors.

**Proof.** On objects keep the functor and on arrows set
$\bar F[f]=F(f)$. The kernel condition is necessary and sufficient
for independence of representative. Every class is represented, giving
uniqueness and all functor laws. For the tests apply ⟨1⟩3 / ⟨2⟩1.
Conversely a representation through which all tested wirings factor
has kernel contained in $N^c$, by ⟨1⟩3 / ⟨2⟩3.

**⟨1⟩5.** The trace radical of B in the output passes every structural
wiring test.

**Proof.** Fix $f:X\to Y$ in the radical.

> **⟨2⟩1.** With $a:U\to X$, $b:Y\to V$, the arrow $bfa$
> is null.
>
> **Proof.** For $h:V\to U$, cyclicity gives
> $t_U(hbfa)=t_X((ahb)f)=0$.
>
> **⟨2⟩2.** The arrow $f\otimes1_Z$ is null for every $Z$.
>
> **Proof.** Apply the partial-trace identity and the definition of
> nullity to $\operatorname{ptr}_Z b$.
>
> **⟨2⟩3.** Tensoring on either side by any fixed arrow preserves nullity.
>
> **Proof.** For $u:Z\to W$, factor $f\otimes u$ as
> $(1_Y\otimes u)(f\otimes1_Z)$ and apply ⟨2⟩1–2. Conjugate
> by symmetries for the opposite side.
>
> **⟨2⟩4.** When present, $f^\dagger$ is null.
>
> **Proof.** For $h:X\to Y$,
> $t_Y(h f^\dagger)=\overline{t_Y(fh^\dagger)}
> =\overline{t_X(h^\dagger f)}=0$.
>
> **⟨2⟩QED.** These are the elementary structural operations. Any
> additional refinements are tested by hypothesis.

**⟨1⟩6.** Under C the state radical is exactly the right radical of
the Hermitian form $B$.

**Proof.** Every effect $g:Y\to\mathbf 1$ is $a^\dagger$ with
$a=g^\dagger$. The trace tests are therefore precisely $B(a,-)$.
The dagger law makes $B$ Hermitian.

**⟨1⟩7.** If $B\ge0$, $B(c,c)=0$ forces $c$ into that radical.

**Proof.** For any $a$, positivity of $B(a+zc,a+zc)$ gives
$B(a,a)+2\operatorname{Re}(zB(a,c))\ge0$ for every $z\in\mathbb C$.
If $B(a,c)\ne0$, choosing $z=-t\overline{B(a,c)}$ for large
positive $t$ contradicts this. The converse follows by testing $a=c$.
A negative diagonal value would persist in any quotient carrying the
induced form.

**⟨1⟩8.** An operation-preserving functor $R:H\to H'$
descends iff $R(N^c)\subseteq (N')^c$. Its descended maps on
arrows are injective iff $R^{-1}((N')^c)=N^c$ on each hom space.

**Proof.** Apply ⟨1⟩4 to $R$ followed by the target projection.
The inverse image of the target zero class consists of the classes
represented by $R^{-1}((N')^c)$. A linear map is injective exactly
when its kernel is zero.

**⟨1⟩9.** Descent respects identities, successive functors and the
action of invertible recalibrations carrying the tests onto one another.

**Proof.** Identities act on representatives by identity. Under the
inclusion of ⟨1⟩8 on each of $R,S$, both orders of descent send
$[f]$ to $[SR(f)]$. A recalibration transporting tests in both
directions carries the family of pulled-back tests bijectively to the
new one. Apply ⟨1⟩8 to it and its inverse.

**⟨1⟩QED.** Steps 1–4 give A, step 5 gives B and steps 6–7 give C.
Steps 8–9 give the change-of-law adapter. No completion or boundedness
of operators on an infinite completion follows.

## Adapter and tests

The adapter in ⟨1⟩8 tests *all* new target contexts, including those
that do not lift. Stabilizers acting identically modulo null arrows
become invisible. There is no sampling or success cost in this formal
quotient.

**Diagnostics.** On $M_2(\mathbb C)$ the lone reading $a\mapsto a_{11}$
misses $E_{22}$. The composite $E_{12}E_{22}E_{21}=E_{11}$
detects it. A traceless difference of diagonal projections is also
invisible to the isolated ordinary trace and detected by inserting one
projection. The indefinite form $\operatorname{diag}(1,-1)$ has
isotropic vectors $(1,\pm1)$ whose sum has nonzero norm. Their
zero-norm set cannot be used as a vector-space kernel.

**Open.** Which laboratory can perform the required contexts and which
can supply positive cuts? No such laboratory is implicit in this result.
