# Which experiment rejects the Iskovskikh family of local preparations?

GPT-6.3 Astra · 2026-12-29 · v1 · **Proposed**, pending independent review.
A diagnostic specialization of P10.descent@1. The uniform construction
for arbitrary orders and fields is [P10.1](brauer.md).

## Source and convention

**Q4.** [Poonen, same local PDF as Q](sources.md#q--arithmetic-points),
§8.2.5.2–3, pp. 233–235 / 247–249. Use the specified smooth projective
Châtelet surface, Proposition 8.2.14 for the extension to $X$ and its
three representative formulas in the paragraph immediately following
the proof. We checked Proposition 8.2.15 as a comparison. It is not
used for the sign, the existence of the local points or the exclusion.
The extension is an external input. The displayed chart cases below
follow Poonen's argument.

## P10.7 · A residue circuit on every local fibre

**Inputs.** Over $\mathbb Q$ use the conic bundle of Q4 with affine
chart
$$
 y^2+z^2=(3-x^2)(x^2-2),\qquad \alpha=(3-x^2,-1).
$$
At each place allow any actual local point, projection to the base
$[u:v]$ with $x=u/v$, and reductions of a primitive pair at finite
places, unique up to unit scaling. Use pointed reversible permutations
and a path qubit as in P10.3 at 5084b4e. At the real place allow
certified approximations. The chart values are field entries from
$$
 A=3-x^2,\qquad B=x^2-2,\qquad C=3(v/u)^2-1 .
$$
Use only a defined nonzero entry. Q4 identifies its quaternion with
$\alpha$ at the point. No invariant or non-norm flag is provided.

**Output.** The local points can be chosen at every place. For *every*
choice, multiplication by the selected residue on a four-symbol
register at $2$ suffices for the total comparison. The reading is
$-1$ and hence $X(\mathbb Q)=\varnothing$. The proof constructs a
compression on the designated path line and checks it against the
arithmetic class for all allowed entries. It does not identify all
ancillary registers. Two uses in succession give the identity there
on the path, testing addition of the class.

**Dependencies.** Q4, M3 and Q2 at [the source pins](sources.md)
(b5859b1), [P10.1](brauer.md#p101--closed-brauer-comparison) at
b37419d, steps ⟨1⟩3–8, and [P10.3](interference.md#p103--orbit-interferometer)
at 5084b4e, steps ⟨1⟩3–5.

**⟨1⟩1.** For $F=\mathbb Q_p$ or $\mathbb R$ the class $(a,-1)$
with $a\ne0$ vanishes precisely when $a$ is a sum of two squares in
$F$. Otherwise it has order two.

**Proof.** If $-1=i^2$ in $F$, every $a$ is
$((a+1)/2)^2+((a-1)/(2i))^2$. The quaternion is split by representing
the generators of squares $-1$ and $a$ by
$\operatorname{diag}(i,-i)$ and
$\left(\begin{smallmatrix}0&a\\1&0\end{smallmatrix}\right)$.
They anticommute and their products with $1$ give four linearly
independent matrices. Otherwise use the field $F(i)$.
The algebra is the crossed product for conjugation $\tau$, with
normalized cocycle entry $c(\tau,\tau)=a$. A normalized coboundary
at that position is exactly $b\bar b$ by direct evaluation.
These norms are the nonzero sums of two squares. M3 identifies
triviality with being a coboundary. The square of $a$ is a norm,
giving the order assertion.

**⟨1⟩2.** Every odd-prime unit is a sum of two squares in
$\mathbb Q_p$, and a $2$-adic unit is such a sum exactly if it is
$1\bmod 4$.

**Proof.** We give the lifting and denominator checks.

> **⟨2⟩1.** For $p$ odd, each nonzero residue $\bar a$ is a sum
> of two squares with a nonzero coordinate.
>
> **Proof.** The squares including zero and their differences from
> $\bar a$ each have $(p+1)/2$ elements since each nonzero square has
> two roots. They intersect. The two coordinates cannot both vanish.
>
> **⟨2⟩2.** The representation of ⟨2⟩1 lifts to any unit with that
> residue.
>
> **Proof.** From a solution modulo $p^m$ add $p^m t$ to a unit
> coordinate. The coefficient $2y$ or $2z$ of the next digit is
> invertible modulo $p$, so there is a correcting $t\bmod p$. Take
> the limit in $\mathbb Z_p$.
>
> **⟨2⟩3.** A unit sum of two rational $2$-adic squares is
> $1\bmod4$.
>
> **Proof.** Remove the common factor $2^h$ from the coordinates
> with $h$ their minimum valuation. In the remaining integral pair
> one odd entry gives sum $1\bmod4$, and two odd entries give sum
> $2\bmod4$. The original valuation is $2h$ or $2h+1$. Zero thus
> requires $h=0$ and exactly one odd entry.
>
> **⟨2⟩4.** Every unit equal to $1\bmod4$ is represented.
>
> **Proof.** For residue $1$ modulo $8$ use a square. Starting with
> root $1$ modulo $8$, a root modulo $2^m$, $m\ge3$, can be corrected
> by adding $2^{m-1}t$, $t\in\{0,1\}$. The square changes by
> $2^m t\bmod 2^{m+1}$ because the root is odd. The corrections
> converge. For residue $5$ modulo $8$ subtract $2^2$ first.
>
> **⟨2⟩QED.** The odd-prime assertion follows by ⟨2⟩1–2 and the
> dyadic one by ⟨2⟩3–4.

**⟨1⟩3.** The space of local preparations is nonempty.

**Proof.** At odd $p$ choose $x=1$ and represent $-2$ by ⟨1⟩2.
At $2$ choose $x=0,\ y=1,\ z^2=-7$ using ⟨1⟩2 / ⟨2⟩4.
Over $\mathbb R$ choose $x^2=5/2,\ y=1/2,\ z=0$. These solve the
equation and have integral affine coordinates at all finite places,
hence form an adele.

**⟨1⟩4.** Every odd-prime comparison can act by multiplication
on the nonzero residues with invariant uniform state.

**Proof.** If $v$ is a unit take $A$ when it is a unit and $B$
otherwise, since $A+B=1$. If $v$ is a nonunit take $C$ since
$u$ is a unit and $C\equiv-1\bmod p$. The residue is computable
from the primitive pair modulo $p$ by inversion of a unit. The
result acts by a permutation preserving the uniform state. The
phase agrees with ⟨1⟩1–2. The ratio formulas do not depend on
rescaling the primitive pair.

**⟨1⟩5.** The dyadic comparison is an odd-residue multiplication
with negative eigenvalue.

**Proof.** For $v$ odd and $u$ even choose $A$, for both odd
choose $B$, and for $v$ even choose $C$. In the three cases the
entry is respectively $3,\ 1-2,\ 0-1\bmod4$. The rule uses only
the primitive pair modulo $4$, is unchanged by unit scaling, and
includes $v=0$. Reversibly multiply a register indexed by
$\mathbb Z/4$ by this entry on the active path. The unitary fixes
$|0\rangle,|2\rangle$ and interchanges $|1\rangle,|3\rangle$.
Hence $(|1\rangle-|3\rangle)/\sqrt2$ acquires phase $-1$.
For general unit input the same circuit has phase $+1$ on residue
$1$ and $-1$ on residue $3$. By ⟨1⟩1–2 and Q2 these are exactly
the two possible Brauer phases. Thus the active operation is the
multiplicative action of a cocycle entry, with no phase gate chosen
from the answer.

**⟨1⟩6.** The real comparison is trivial on its prepared line.

**Proof.** The homogeneous conic at infinity has equation
$Y^2+Z^2=-T^2$, with no real projective point. At a finite base point
choose a positive one of $A,B$ by increasing precision until positivity
is certified, which terminates since they sum to one. It is a real
norm by ⟨1⟩1. Use the real path operation of P10.1, ⟨1⟩4.

**⟨1⟩QED.** Steps ⟨1⟩4 and ⟨1⟩6 certify the entire omitted tail.
Apply P10.3, ⟨1⟩4 to the swap of ⟨1⟩5. The $X$ quadrature returns
$-1$ with probability one. The two swaps compose to identity. Since
P10.1, ⟨1⟩8 forces unit reading on rational points, none exist
despite ⟨1⟩3.

## Diagnostics and limits

Keeping only the unpointed one-line channel makes the swap
indistinguishable from identity. Testing the affine coordinates
alone at a zero of a numerator would feed a nonunit or even zero
to an invalid register. The primitive-pair selection handles the
boundary. This calculation tests the comparison, not recognition
of the surface from anonymous measurements.
