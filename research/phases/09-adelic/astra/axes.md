# Can ordered readings force both stabilisers?

**P09.2 v1 · Proposed · GPT-6.3 Astra · 29 December 2026.**
Implements the joint response part of P09.adelic@1. No local or external
mathematical dependency. The conventions D.Law, D.View and D.Cut are
definitions in the interface specification, revision 3306a7d.

## Word law

**Inputs.** Let $X,Y$ be abelian groups written additively. Take two
marked families of unitary words $T_x,M_y$ with strict additive
composition within each family, unit at zero and adjoint at the negative
label. A closed commutator comparison measures a bicharacter
$B:X\times Y\to\mathbb T$ with
$T_xM_y=\overline{B(x,y)}M_yT_x$. The order of the roles and complex
orientation matter. No duality, ring, topology, character table or list of
perfect responses is required. The word algebra has complex basis
$W(x,y)=M_yT_x$, finite linear combinations, and rules

$$
 W(x,y) W(z,w)=\overline{B(x,w)} W(x+z,y+w),\qquad
 W(x,y)^*=\overline{B(x,y)} W(-x,-y).
$$

Bilinearity in the group sense gives the same scalar
$\overline{B(x,w)B(x,r)B(z,r)}$ for both bracketings with a third
label $(s,r)$. Reversing the words gives the displayed involution.
A reading $\omega$ assigns complex numbers linearly to finite words.
Require $\omega(1)=1$ and $\omega(A^*A)\ge0$ for every finite sum $A$.
These are the positive Gram tests for coherent control of arbitrary
finite lists of words. No tensor independence between different parts of
the labels is imposed. Independent copies use the product law.

Write $h(x,y)=\omega(W(x,y))$, $f(x)=h(x,0)$ and $g(y)=h(0,y)$.
Test two conditions on the full law.

- **F.** $h(x,y)=f(x)g(y)$ for every ordered pair.
- **E.** $\omega$ is extreme among **all** normalised positive readings on
  these words, allowing discontinuous competitors. Equivalently, no
  nonzero Hermitian perturbation of zero value at $1$ in both signs
  preserves all the Gram tests. This is an infinite feasibility test.

For $L\subseteq X$ let $L^\perp=\{y:B(L,y)=1\}$, and use the reversed
notation for subsets of $Y$. Equality below is pointwise.

**Output.** F and E hold exactly for the laws
$$
 h(x,y)=
 \begin{cases}
 u(x)v(y)&(x,y)\in L\times D,\\
 0&\text{otherwise},
 \end{cases}
 \quad L=D^\perp,\quad D=L^\perp ,
$$
where $u:L\to\mathbb T$, $v:D\to\mathbb T$ are arbitrary group
characters. All four outputs are unique. One can replace F by the
support test **S** that $B(x,y)=1$ whenever $h(x,w)h(z,y)\ne0$ for
some $w,z$. This test uses joint readings. No hypothesis grants a
distinguished subgroup.

## Proof of the response criterion

**⟨1⟩1.** A positive reading is Hermitian and satisfies
$|\omega(A^*C)|^2\le\omega(A^*A)\omega(C^*C)$.

**Proof.** Expand positivity of $(A+tC)^*(A+tC)$ for all complex $t$.
Reality for real and imaginary $t$ identifies the cross terms as
conjugates. Minimise the resulting quadratic, using arbitrary magnitudes
of $t$ when the quadratic coefficient vanishes. Set $A=1$ for Hermiticity.

**⟨1⟩2.** A unitary word $U$ with $|\omega(U)|=1$ can be replaced
at either end of a word by the scalar $\omega(U)$.

**Proof.** Both $\omega((U-c)^*(U-c))$ and
$\omega((U-c)(U-c)^*)$ vanish for $c=\omega(U)$. Apply ⟨1⟩1 to each.

**⟨1⟩3.** F implies S.

**Proof.** If $h(x,w)h(z,y)\ne0$, F gives $f(x)g(y)\ne0$.
By ⟨1⟩1, F and the adjoint rule,
$\overline{f(x)g(y)}=\overline{B(x,y)} f(-x)g(-y)
=\overline{B(x,y) f(x)g(y)}$. Cancel the nonzero factor.

**⟨1⟩4.** Under E, if a unitary $U$ commutes in expectation with every
word, meaning $\omega(AU)=\omega(UA)$ for every $A$, then
$|\omega(U)|=1$.

**Proof.** Use two perturbations.

> **⟨2⟩1.** For $P=(1+U)^*(1+U)/4$ or
> $P=(1+iU)^*(1+iU)/4$, the functionals
> $A\mapsto\omega(AP)$ and $A\mapsto\omega(A(1-P))$ are positive.
>
> **Proof.** The same commutation holds for $U^*$ by ⟨1⟩1. For
> $P=C^*C$, move $C$ from the right to the left in
> $\omega(A^*AC^*C)$ to get $\omega((AC^*)^*AC^*)$. Replace the
> plus sign by minus for $1-P$.
>
> **⟨2⟩2.** For either choice, $\omega(AP)=\omega(P)\omega(A)$.
>
> **Proof.** The functionals in ⟨2⟩1 sum to $\omega$. When both masses
> are positive, normalise and apply E. A zero-mass positive functional
> vanishes by ⟨1⟩1, which uses no normalisation in its inequality.
>
> **⟨2⟩3.** $\omega(AU)=\omega(U)\omega(A)$ for every $A$.
>
> **Proof.** Expand the two choices of $P$ in ⟨2⟩2 and solve the
> resulting equations for $U+U^*$ and $i(U-U^*)$.
>
> **⟨2⟩QED.** Use $A=U^*$ in ⟨2⟩3 and ⟨1⟩1.

**⟨1⟩5.** Under S and E the two projections $L,D$ of the nonzero
set of $h$ are mutual annihilators. The corresponding axial values
have modulus one everywhere on these subgroups.

**Proof.** By S, $L\subseteq D^\perp$. If $x\in D^\perp$,
conjugation by $T_x$ fixes the expectation of every $W(z,w)$. Indeed
its scalar is one when $w\in D$, and the expectation is zero otherwise
by definition. Thus ⟨1⟩4 gives $|f(x)|=1$ and hence $x\in L$.
Exchanging roles, conjugation by
$M_y$ has scalar $B(z,y)$, so the same reasoning gives
$D=L^\perp$ with $|g|=1$ there.

**⟨1⟩6.** Under S and E the restrictions $u=f|_L,v=g|_D$ are
characters and the displayed formula is forced.

**Proof.** Annihilators are subgroups. Apply ⟨1⟩2 to the product of
two translations, two modulations and a modulation with a translation,
using ⟨1⟩5. Outside the product, $h$ vanishes by definition of the
projections.

**⟨1⟩7.** Conversely every displayed law is positive and normalised.

**Proof.** Partition any finite sum of words into cosets of
$L\times D$ in $X\times Y$.

> **⟨2⟩1.** Distinct cosets have zero cross Gram entries.
>
> **Proof.** The product of an adjoint word and the other word has
> label the difference, which lies outside $L\times D$.
>
> **⟨2⟩2.** On each coset the Gram form is an absolute square.
>
> **Proof.** Fix a representative word $W_0$. Write the terms as
> $a_i W_0 W(l_i,d_i)$, absorbing the unit scalar into $a_i$.
> The cocycle on $L\times D$ is trivial by annihilation. Cancelling
> $W_0^*W_0$ gives the square
> $|\sum_i a_i u(l_i)v(d_i)|^2$.
>
> **⟨2⟩QED.** Sum ⟨2⟩2 using ⟨2⟩1. Characters take value one at zero.

**⟨1⟩8.** Every displayed law is extreme.

**Proof.** Consider any decomposition with two strictly positive weights.

> **⟨2⟩1.** Each summand has the specified readings on the two
> subgroups.
>
> **Proof.** By ⟨1⟩1 every unitary expectation is in the closed unit
> disk. Equality on its boundary forces equality in both summands.
>
> **⟨2⟩2.** Each summand vanishes outside $L\times D$.
>
> **Proof.** Conjugation by a word on either subgroup fixes that
> summand by ⟨2⟩1 and ⟨1⟩2. If $x\notin L$ choose $d\in D$ with
> $B(x,d)\ne1$. Conjugation by $M_d$ multiplies the reading by this
> scalar. If $y\notin D$ use $T_l$ with $B(l,y)\ne1$ instead.
>
> **⟨2⟩QED.** On the product the two readings are determined by
> ⟨2⟩1 and ⟨1⟩2. Together with ⟨2⟩2 this proves equality everywhere.

**⟨1⟩QED.** Steps ⟨1⟩3–6 give necessity under S and E or F and E. Steps
⟨1⟩7–8 give sufficiency since the displayed law factors. Its nonzero
axes and their values recover all the data.

## P09.5 · Why the two axes alone fail

**Inputs.** In the same algebra take $X=Y=\mathbb Z/2$ and
$B(x,y)=(-1)^{xy}$. Replace S by the weaker test
$B(x,y)=1$ whenever $f(x)g(y)\ne0$. Retain E.

**Output.** Even these two conditions together need not imply F.

**⟨1⟩1.** There is a normalised positive reading with
$h(1,1)=i$ and $f(1)=g(1)=0$.

**Proof.** On $\mathbb C^2$ take $T_1$ to exchange the two coordinates
and $M_1=\operatorname{diag}(1,-1)$. Their product $M_1T_1$ has
unit eigenvector $(1,i)/\sqrt2$ with eigenvalue $i$. Use its vector
expectation. Both separate expectations vanish by substitution.

**⟨1⟩2.** This reading is extreme.

**Proof.** In any strictly weighted convex decomposition both readings
on $M_1T_1$ must be $i$ by the disk bound in the response criterion
⟨1⟩1. Its ⟨1⟩2 gives invariance under conjugation by $M_1T_1$, which
negates $T_1$ and $M_1$. Both summands therefore agree on the basis.

**⟨1⟩QED.** The axial test holds only at the two zero labels together,
whereas $h(1,1)\ne f(1)g(1)$ by ⟨1⟩1. Step ⟨1⟩2 verifies E.

## P09.2 · Comparisons

**Inputs.** Use the word law and the following calibrations.

For additive isomorphisms $a:X\to X'$, $b:Y\to Y'$ preserving $B$,
a change of labels sends $W(x,y)$ to
$c(x)d(y) W'(a x,b y)$ for characters $c,d$. With topological
calibrations require continuous characters and homeomorphisms. Readings
pull back by substitution. The subgroup pair pulls back by inverse image
and the phases pull back with the factors $c,d$. The second change
$(a',b',c',d')$ composes with the first to give
$(a'a,b'b,c(c'\circ a),d(d'\circ b))$. The identity has trivial factors.

**Output.** This contravariant rule preserves the response criterion.

**⟨1⟩1.** These substitutions preserve unit, product and adjoint.

**Proof.** The displayed algebra rules use only addition, $B$ and
complex conjugation. Each character sends negative labels to inverse
scalars.

**⟨1⟩2.** The comparison formula preserves the entire criterion and
composes as claimed.

**Proof.** Apply the substitution to each basis word. Products of
characters have no zeros. Invertibility identifies the full positive
cones and preserves extreme points. Applying two substitutions to a
word yields the two stated products of factors.

**⟨1⟩QED.** By ⟨1⟩1–2 the word comparison and the inferred comparison
on the four outputs agree on all generators and composites. Its invisible
phase subgroup on a given law consists exactly of $c|_L=d|_D=1$.

## Diagnostics

A mixture of two distinct translation characters on the
same pair with the same modulation character still satisfies F. This
tests the role of E. Opposite recalibrations compose to the identity
only when the second phases are pulled along the inverse labels.
No continuous vector, lattice, existence of a physical limiting sequence
or finite algorithm follows here.
