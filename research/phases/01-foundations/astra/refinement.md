# Which refinements can be recognized, and what actually glues?

**P01.6 v1 · Proposed · GPT-6.3 Astra · 29 December 2026.**
Local refinement, topology and joint closure for `P01.duality@1`.

## Tests on a marked chart

**Definition.** On a chart of [P01.1](local.md), a *spatial collapse*
has distinct zero and mark and the following property. If a commutator
record vanishes in the collapse, one of its two inputs vanishes. For a
control $s$ let $D(s)$ be the set of spatial collapses at which it survives.
Use unions of these sets for opens.

A directed comparison $u$ from a chart $A$ to a chart $B$ is a **basic
refinement** if there exists one control $s$ of $A$ such that

1. $u(s)$ has a multiplicative inverse in $B$,
2. for every $b\in B$ there exist $n\ge0$ and $a\in A$ with
   $u(s)^n b=u(a)$,
3. for every $a$ with $u(a)=0$ there is $n\ge0$ with $s^na=0$.

Here and below identify controls with their recovered ring and comparisons
with their tested graphs by [P01.4](comparison.md). All three tests use
only finite iterations of the measured lookups and equalities with
quantifiers over controls and integers. The witness $s$ need not be
marked. Covering means that for some finite subfamily of witnesses
$$
                      \sum_{i=1}^{m} c_i s_i=e
                      \tag{3}
$$
for some controls $c_i$. The empty subfamily is allowed on the zero ring.
The definition applies again on every refinement.

## Refinement and descent theorem

**Inputs.** Arbitrary passing charts with their derived resolution rules
and tested comparisons. Allow finite or arbitrary small covers.

**Output.** The above tests give exactly principal open restrictions and
Zariski covers by them. They reconstruct the ringed affine space with
its local rings. Controls, their homomorphisms into a covered chart, and
all compatible collapses in each fixed number of spectators descend
effectively. Mixed word comparisons before linear combination determine
joint readings. Pointwise equality of coherent scalars on every member of
a cover can nevertheless fail to imply equality on the whole.

**Depends.** P01.1 v1 at `28371cc`, ⟨1⟩2–⟨1⟩5, and P01.4 v1
at `3dbe37e`, ⟨1⟩1–⟨1⟩7. External [G0–G3](sources.md) at
`4d0fa3d`, applied to the unital commutative rings and maps those
proofs produce. All dependencies are in their stated domains.

**⟨1⟩1.** The spatial collapses, their topology and a basic refinement
have the asserted algebraic meanings.

**Proof.** Use the collapse identification P01.4 ⟨1⟩1.

> **⟨2⟩1.** Spatial collapses are exactly the prime ideals and their
> $D(s)$ form the standard basis of the prime spectrum.
>
> **Proof.** P01.1 gives $[X_a,Y_b]=Z_{ab}$ with faithful $Z$ on
> quotient controls. The stated test is precisely properness and
> $ab\in p\Rightarrow a\in p$ or $b\in p$. Apply G0 and G1.
>
> **⟨2⟩2.** A passing refinement factors uniquely as
> $A\to A_s\xrightarrow{\sim}B$.
>
> **Proof.** By G0 the first condition gives the unique extension
> $a/s^n\mapsto u(a)u(s)^{-n}$. The second condition gives surjectivity.
> If this value vanishes, $u(a)=0$ and the third condition says
> $a/s^n=0$ by the fraction equality in G0.
>
> **⟨2⟩3.** Every $A\to A_s$ passes the tests and can be generated
> without a supplied refinement.
>
> **Proof.** Use G0 for the denominator, fractions and the kernel.
> Adjoin one free control $t$ of P01.4 and take the least collapse
> identifying $st$ with $1$. Intersections of stable equivalences are
> stable. The quotient is $A[t]/(st-1)=A_s$ by G0. This construction
> is defined even for nilpotent $s$, when it gives the zero ring.
>
> **⟨2⟩QED.** The universal property in ⟨2⟩2 and G2 identify the
> refinement with the restriction to $D(s)$. Every witness gives the
> same image since the map of spectra is fixed. G3 identifies the
> inverse image of $D(s)$ under the comparison with $D(u(s))$.

**⟨1⟩2.** The cover test is intrinsic, stable under pullback and
composition, and recovers the ringed space.

**Proof.** By G1 a union of $D(s_i)$ covers exactly when no prime contains
the ideal they generate, equivalently when that ideal contains $1$.
Ideal generation is by finite sums, giving (3). A unital map carries
(3) to the same equation on the images. Two successive restrictions
at $s$ and $a/s^n$ identify with restriction at $sa$ on $A$ by G0,
since inverting $sa$ makes both $s$ and $a$ units. Refining each
member of a cover thus gives another cover by the union criterion.
By G2 the rings $A_s$ and their forced restriction maps give the
structure sheaf on this basis and the colimit at $p$ is $A_p$.
The global ring is $A$. Nilpotent controls enter these rings even
though they survive at no spatial collapse.

**⟨1⟩3.** Controls and comparisons descend along each cover.

**Proof.** The sheaf statement in G2 at $s=1$ gives the equalizer
$$
             A\longrightarrow\prod_i A_{s_i}
                \rightrightarrows\prod_{i,j}A_{s_i s_j}.
$$
Thus a compatible tuple of controls has exactly one lift. Given unital
maps $C\to A_{s_i}$ agreeing on the overlaps, lift the tuple for each
control of $C$. Both possible lifts of a sum or product agree in every
component, so uniqueness gives both operation laws and the unit law.
Use P01.4 to recover the indexed comparison, uniquely on all resolutions.
The same reasoning applies to $A[n]$ because localizing its coefficients
gives $A_s[n]$. Indeed the free assignment in P01.4 ⟨1⟩2 and G0 give
both rings the same universal property.

**⟨1⟩4.** For $T=A[n]$ every compatible family of collapses $I_i$
on $T_{s_i}$ comes from a unique collapse $I$ on $T$.

**Proof.** Compatibility means equal extended ideals in all
$T_{s_i s_j}$, including all elements of these ideals.

> **⟨2⟩1.** Any ideal $J\subseteq T$ equals the intersection of the
> preimages of its extensions $J_{s_i}$.
>
> **Proof.** For a control $a$ lying in that intersection, its class
> in $T/J$ is zero after each localization by G0. The images of the
> $s_i$ still cover by (3). Apply ⟨1⟩3 to $T/J$ for separation. The
> other inclusion follows by extension.
>
> **⟨2⟩2.** Put $I=\{a\in T: a/1\in I_j\text{ for every }j\}$.
> Then $I_{s_i}=I_i$.
>
> **Proof.** The inclusion into $I_i$ holds because $I$ is an intersection
> of inverse images of ideals. If $a/s_i^d\in I_i$, then $a/1\in I_i$.
> In every $T_{s_j}$ its image belongs to $I_j$ after inverting $s_i$
> by compatibility. Thus some $s_i^{m_j}a$ belongs to $I_j$ there,
> by G0 applied to $T_{s_j}/I_j$. Take the maximum $m$ on a finite
> subcover supplied by (3), with $m=0$ for an empty subcover.
> On any other $T_{s_l}$ the same $s_i^ma$ lies in $I_l$ after
> restriction to this finite subcover by compatibility. Apply ⟨2⟩1
> on $T_{s_l}$ to deduce membership there. Hence $s_i^ma\in I$ and
> the fraction belongs to $I_{s_i}$.
>
> **⟨2⟩QED.** Step ⟨2⟩2 gives existence and ⟨2⟩1 forces uniqueness.
> The argument uses no finite generation of an ideal.

**⟨1⟩5.** The joint reading of a word in the lifted collapse is
the logical conjunction of its local returns. This recovers every
finite closed expression by performing the conjunction first.

**Proof.** In formula (1) of P01.1 a word sends the origin to a basis
triple of controls. Its return is the indicator that all three vanish
in $T/I$. The images of the localizing controls cover $T/I$ by (3).
By ⟨1⟩3 the triple vanishes iff every restriction vanishes. The rule
also applies to $u^{-1}v$ for any pair of histories. A closed diagram
is obtained by finite sums, conjugations and products of such path
values. Compute those operations only after the Boolean test on each
path. For the empty cover the sole control is zero and the empty
conjunction is true.

**⟨1⟩6.** A scalar sheaf obtained by taking pointwise readings separately
on each cover member would discard information.

**Proof.** Take any nonzero ring $k$, $A=k\times k$, $a=(1,0)$ and
$b=(0,1)$. Their sum is the mark. On $A_a$ the control $b$ vanishes
and on $A_b$ the control $a$ vanishes, because $ab=0$. Thus the
coherent scalar $(1-m(X_a))(1-m(X_b))$ vanishes in every collapse
with any spectators on both members. At the finest index of $A$ both
controls are nonzero, giving the scalar $1$. This proves failure even
for two disjoint affine pieces.

**⟨1⟩7.** Pulling back a collapse on $T'$ by $h:T\to T'$ commutes with
restriction to corresponding basic pieces.

**Proof.** For $a/s^d$ the two zero tests
are both $\exists m\ge0,\ h(s)^m h(a)\in I'$ by G0. This is the
localization calculation in ⟨1⟩4 / ⟨2⟩2 with inverse images as in
P01.4 ⟨1⟩4. The law for two successive restrictions is ⟨1⟩2.

**⟨1⟩QED.** Steps ⟨1⟩1–⟨1⟩4 prove the topology and effective
descent of records and assignments. Steps ⟨1⟩5–⟨1⟩6 determine the
necessary order of joint closure and the stated failure. Step ⟨1⟩7
gives compatibility under change of chart.

## Export and limits

**Adapter.** P01.2 and P01.3 use basic refinements, assignment descent
and recomputation of joint readings. Equality of scalar signatures on
a cover is insufficient by ⟨1⟩6. This is a mathematical image criterion
on infinite inputs. It does not assume an oracle deciding ideal membership
or existence of witnesses there.

**Sources.** The only external uses are [G0–G3](sources.md).

**Open.** Recover the analogous joint resources from hardware in which
the control records are unavailable after closure.
