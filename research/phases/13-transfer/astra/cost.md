# Exactly which errors can hide a negative direction?

**P13.6 v1 · Proposed · GPT-6.3 Astra · 29 December 2026.**
An independent cost criterion for the positivity field of P13.transfer@1.
Uses no RH or phase result. It can replace the sufficient recurrence
conditions of [P13.5 v1, a95b4ea](estimates.md) once localized.
It applies to lists of unequal costs, unavailable times, finite or
infinite rank and adversarially chosen errors.

## Inputs and result

Take a real or complex Hilbert space $\mathcal H$, a real linear space
$\mathcal B$ of bounded self-adjoint operators containing the identity,
and nonzero orthogonal projections $\mathcal P\subset\mathcal B$.
Assume they detect negative operators in the following precise sense.
For each $A\in\mathcal B$ failing $A\succeq0$, there are $P\in\mathcal P$
and $\eta>0$ with $PAP\le-\eta P$.

A design $e$ specifies a **nonempty** set $X_e$ of possible pairs
$(x,d)\in\mathcal H\times[0,\infty)$, with $d$ an error budget.
The sets and projections are fixed before proposing $A$.
The observation law for $A$ is
$$
\exists C\in[0,\infty)\quad\forall e\quad
 \exists(x,d)\in X_e,\qquad \langle x,Ax\rangle\ge-Cd. \tag{B}
$$
This allows the least informative realization of every design.
For measured, exact pairs take singleton sets. An error that must
work for every realization is encoded by a separate singleton design
per realization. Define
$$
\kappa(P)=\sup_e\inf_{(x,d)\in X_e}
 \frac{\|Px\|^2}{\|x\|^2+d},\qquad 0/0:=0, \qquad \sup\varnothing:=0 .
\tag{K}
$$

**Output.** (B) characterizes positive operators within $\mathcal B$
if and only if $\kappa(P)=1$ for every $P\in\mathcal P$.
The criterion is unchanged by isometric changes of variables identifying
the operator spaces, projections and designs. Enlarging the design
list or shrinking each uncertainty set can only increase the left
side of (K). No separation oracle for the signs of $A$ occurs in (K).

## Proof

**⟨1⟩1.** If $\kappa(P)=1$ and (B) holds then $PAP$ cannot be bounded
above by $-\eta P$ for any $\eta>0$.

**Proof.** Fix $0<\delta<1$. Choose a design for which every
realization gives a ratio above $1-\delta$, and then take its witness
in (B). Write $p=Px$, $h=x-p$ and $N=\|x\|^2+d>0$.
Then $\|h\|^2+d<\delta N$, $\|p\|^2>(1-\delta)N$. The putative
negative upper bound yields
$$
-C\delta\le\frac{\langle x,Ax\rangle}{N}
\le -\eta(1-\delta)+\|A\|(2\sqrt\delta+\delta).
$$
Let $\delta\downarrow0$, with $C$ fixed across designs.

**⟨1⟩2.** If $\kappa(P)<1$ there is an explicit candidate with a negative direction
that passes (B) with $C=1$.

**Proof.** Take $\alpha>1$ with $\alpha\kappa(P)<1$.
Then $A=1-\alpha P$ lies in $\mathcal B$ and is strictly negative on
$\operatorname{ran}P$. For every design choose a realization with
ratio below $1/\alpha$. It has
$\alpha\|Px\|^2\le\|x\|^2+d$, including the zero-denominator case.
This is exactly (B).

**⟨1⟩3.** Every positive candidate passes, and the monotonicity and
coordinate claims hold.

**Proof.** Take $C=0$ and use nonemptiness. Supremum, infimum and
norms have the indicated behavior under the stated changes. The
identity and a composite of two such isometries give the identical
ratios, since the isometries intertwine the projections.

**⟨1⟩QED.** The detection assumption and step 1 give sufficiency.
Step 2 gives necessity even for a fixed cost constant one. Step 3
proves the other implication and the comparison laws.

## P13.7 v1 · Application to invariant and multiple channels

**Proposed · same author, date and port.** Uses P13.6 v1 above.
No arithmetic input.

**Inputs.** Take a Hilbert direct sum
$\bigoplus_\lambda H_\lambda\otimes M_\lambda$, with nonzero
carrier spaces $H_\lambda$ and multiplicity spaces $M_\lambda$.
The admissible operators are all bounded families
$1_{H_\lambda}\otimes B_\lambda$, $B_\lambda$ self-adjoint. This is
a specified operator space. If an application identifies it with a
commutant, that identification has to be proved there.

**Output.** To test (K) it suffices and is necessary to project onto
$H_\lambda\otimes\mathbb C v$ for every unit vector $v\in M_\lambda$.
For scalar weights it suffices to isolate the whole summand. A failure
of isolation obstructs a uniform sign inference with the supplied
test law, even if the scalar support is known.

**⟨1⟩1.** The listed projections are in the operator space and satisfy
the detection assumption.

**Proof.** Each projection is zero elsewhere and identity tensor the
line projection in the indicated block. A family failing positivity
has a negative block direction $v$, since the nonnegative block forms
would otherwise sum to a nonnegative form. Compression to the indicated
subspace is the negative scalar $\langle v,B_\lambda v\rangle$.
For an operator space of scalar weights, the entire offending block
works instead.

**⟨1⟩2.** The test is compatible with simultaneous amplification.

**Proof.** For $r$ additional coherent channels replace each $M_\lambda$
by $M_\lambda\otimes\mathbb C^r$. The same calculation gives exactly
the required joint directions, including vectors that are not simple
tensors. Two amplifications by $r,s$ give the same criterion as a single
one by $rs$ under the unitary identification of the ordered tensor
bases. The test families must be transported under this identification.

**⟨1⟩QED.** Apply P13.6 to these projections. Information on separate
diagonal entries does not in general meet the hypothesis at a higher
matrix level.

## P13.8 v1 · Sharp separated-list cost

**Proposed · same author, date and port.** Uses P13.6 and the repetition
argument of P13.5 ⟨1⟩5–6 at a95b4ea.

**Inputs.** Work in the real Hilbert space generated by a uniformly
bounded set of recurrent launches as in P13.5 after localization.
For this assertion use a fixed finite set of launches, arbitrary group
labels, globally uniform $\Delta,t_0,\epsilon,W,c_0,c_1$, and a fixed
$x_*$. Take the designs of (L), with all the errors allowed there and
fixed prescribed amplitudes. Take
$d=1+\sum W(t_i)\beta_i^2$. Suppose the closed real convex cone of
the orbit vectors is the whole real space. Suppose the space is nonzero.

**Output.** (B) detects positivity of every bounded symmetric form if
and only if $\int_1^\infty dt/W(t)=\infty$.

**⟨1⟩1.** Divergence implies $\kappa(P)=1$ for every real line projection.

**Proof.** Approximate a unit vector on that line by finite positive
sums of orbit vectors, using the cone hypothesis. For each fixed sum
apply the return construction of P13.5 ⟨1⟩6 / ⟨2⟩1–2. The normalized
errors tend to zero uniformly over all permitted realizations. Thus
$x/D$ tends to that sum and $d/D^2\to0$. First choose the approximation
of the unit vector and then the scale $D$. This makes the infimum
arbitrarily close to one.

**⟨1⟩2.** Convergence gives a uniform bound $\|x\|^2\le Kd$ with
$K<\infty$ for at least one realization of each list.

**Proof.** Choose zero error. With $M$ the uniform bound on the launches,
the squared norm of the moving part is at most
$M^2(\sum 1/W(t_i))(\sum W(t_i)\beta_i^2)$ by Cauchy–Schwarz.
Each term after the first in the first sum is bounded by the average
of $1/W$ on the preceding interval of length $\Delta$. These intervals
are disjoint up to endpoints and lie above 1. Thus the sum is at most
$1+\Delta^{-1}\int_1^\infty dt/W(t)$. Add the fixed vector by
$\|y+z\|^2\le2\|y\|^2+2\|z\|^2$.

**⟨1⟩QED.** Step 1 and P13.6 apply to all line projections. In step 2
every $\kappa(P)\le K/(K+1)<1$. In fact even $A=-1$ passes (B) with
$C=K$. This is the obstruction of [D, p. 21, Remark 5.3][dp] in the
present model.

## Diagnostics and limits

A constant real coordinate can hide a negative oscillating block.
In $\mathbb R\oplus\mathbb R^2$ use $b(t)=(1,\cos t,\sin t)$ and
$q(x)=x_0^2-x_1^2-x_2^2$. The triangle inequality bounds the last
two coordinates' joint norm by the first on every nonnegative sum.
This verifies loss of sign information for these probes even at zero
cost. Adding the opposite constant launch $(-1,0,0)$ gives a full cone
by direct cancellation and by the opposite phases at $t$ and $t+\pi$.
With costs, (K) decides whether this repair survives.

At repeated frequencies a basis-only test can miss a matrix direction.
For two orthogonal unit channels the Hermitian matrix with diagonal
entries 1 and off-diagonal entries 2 has value $-2$ on $(1,-1)$.
A coherent comparison of the two channels detects it. Neither diagnostic
requires a statement about occurrence of poles for any arithmetic family.

[dp]: https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Artin-holomorphy-and-positive-interpolation-December-25-2026/paper.pdf
