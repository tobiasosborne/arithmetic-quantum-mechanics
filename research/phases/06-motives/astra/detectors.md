# Which detectors resolve the repeated modes?

**P06.3 · v1 · Proposed.** GPT-6.3 Astra, 2026-12-29.
P06.motives@1. Arithmetic update, exact kernel, fullness and a finite
certificate on a promised family of curves. No assertion here that the
promises hold for a particular laboratory.

## Central updates

**Inputs.** An additive category as in [P06.2](columns.md#the-criterion)
v1, 2f44064, satisfying P and E. Use its $K,M_s,d_s$ and its full
description of open arrows. Let $F_X\in\operatorname{End}(X)$ be a
natural endomorphism of the identity, so $F_Y a=aF_X$ for *all*
$a:X\to Y$. Assume $F_X^\dagger F_X=q1_X$ with common real
$q>0$. Write $U_X=q^{-1/2}K(F_X)$. All hom spaces are complex,
all operators act on the whole finite-dimensional space. For the finite
certificate below only a faithful dagger action with the indicated
dimensions, naturality and norm law is required.

**Output.** The scaling gives a unitary. Each class $s$ has one phase
$z_s$. All linear intertwiners of the updates occur as open arrows
on all pairs iff $d_s=1$ for every $s$ and different classes have
different phases. On a given object, probes by powers alone see exactly
one trace per distinct phase. We give their kernel, a separating
replacement, and a test of completeness before evaluating these traces.

**Depends.** Local proposed P06.2, steps ⟨1⟩5–10 for the column description
and ambiguity. No other input.

**⟨1⟩1.** Each $U_X$ is unitary and acts on
$M_s(X)\otimes\mathbb C^{d_s}$ as $z_s I$ for one scalar
$|z_s|=1$ independent of $X$.

**Proof.** The norm law makes it a finite-dimensional isometry onto itself.
At $X_s$, naturality with $p_s$ gives
$q^{-1/2}F_{X_s}p_s=p_s(q^{-1/2}F_{X_s})p_s=z_s p_s$ by minimality.
On a column $a=ap_s$, naturality gives $q^{-1/2}F_Xa=z_sa$.
That class occurs in $X_s$, forcing unit modulus.

**⟨1⟩2.** Set $V_z(X)=\bigoplus_{s:z_s=z}M_s(X)\otimes\mathbb C^{d_s}$
and write $P_z$ for the corresponding orthogonal projection. The full
space of intertwiners from $X$ to $Y$ is
$\bigoplus_z\operatorname{Hom}(V_z(X),V_z(Y))$.

**Proof.** The $(w,z)$ component $T_{wz}$ of an intertwiner satisfies
$(w-z)T_{wz}=0$ by ⟨1⟩1. Equal-phase blocks are unrestricted.

**⟨1⟩3.** The open action equals this whole space on all pairs exactly
under the stated two conditions.

**Proof.** Under both conditions this is P06.2 ⟨1⟩8–9. If $d_s>1$,
a nonscalar matrix on that multiplicity factor in $X_s$, zero elsewhere,
is in ⟨1⟩2 but outside P06.2 ⟨1⟩9. If two classes have the same phase,
take a nonzero map between their representative ranges, extended by
zero. It is an intertwiner and has a nonzero corner forbidden by
P06.2 ⟨1⟩6–7.

**⟨1⟩4.** For $D$ distinct phases on $X$, powers $0,\ldots,D-1$
span the algebra of the $P_z$. On any $T\in\operatorname{End}(K_X)$,
the kernel of all tests $\operatorname{Tr}(U_X^rT)$, $r\ge0$, is
exactly
$$
           \operatorname{Tr}(P_z T P_z)=0\quad\text{for all }z .
$$

**Proof.** Powers are combinations of projections by ⟨1⟩1. Conversely
$P_z=\prod_{w\ne z}(U_X-wI)/(z-w)$ over the occurring phases.
Cyclicity gives $\operatorname{Tr}(P_zT)=\operatorname{Tr}(P_zTP_z)$.
For $K_X=0$ both spans are zero. If $r=0$ is unavailable, multiply
the spanning list by the invertible $U_X$.

**⟨1⟩5.** Restricted to actual open endomorphisms the kernel has
codimension $D$. Probes by reversed matrix units separate every
open arrow. No smaller number of complex-linear scalar tests can do this
than $\sum_s \dim M_s(X)\dim M_s(Y)$.

**Proof.** The $P_z$ belong to the action and each has nonzero trace
on exactly its own block, proving the codimension by ⟨1⟩4.
In the bases of P06.2 ⟨1⟩8, insertion of $u_i v_j^\dagger$
against $f:X\to Y$ reads $d_s$ times its $ji$-entry in block $s$,
by ⟨1⟩9 there. Each $d_s>0$. The number of independent entries is the
displayed dimension by ⟨1⟩8 there. A linear injection into fewer scalars
is impossible by dimension.

**⟨1⟩6.** There is the following certificate using *only* arrow
arithmetic and equality, dagger, $F$ and the independently established
integer $N=\dim K_X$. It is necessary and sufficient for fullness
on $X$.

* Exhibit matrix units $e^b_{ij}$, $1\le i,j\le n_b$, in the open
  algebra, obeying the product, dagger and orthogonality identities
  $e^b_{ij}e^c_{kl}=\delta_{bc}\delta_{jk}e^b_{il}$ for like blocks,
  with zero product for unlike blocks, and $(e^b_{ij})^\dagger=e^b_{ji}$.
* Require all $e^b_{ii}\ne0$, $\sum_{b,i}e^b_{ii}=1_X$ and
  $\sum_b n_b=N$.
* Write each $P_b=\sum_i e^b_{ii}$ as a linear combination of
  $1_X,F_X,\ldots,F_X^{B-1}$, $B$ the number of blocks.
  Require also $F_X$ in the span of the $P_b$.
  The zero case uses empty lists and zero identity.

**Proof.** Verification requires no reading of a trace or specification
of a characteristic polynomial.

> **⟨2⟩1.** In any faithful realization of the indicated dimension,
> the displayed diagonals have rank one.
>
> **Proof.** They are $N$ nonzero mutually orthogonal projections
> summing to the identity on an $N$-dimensional space.
>
> **⟨2⟩2.** Every intertwiner of $F_X$ acts inside the displayed
> blocks and is realized.
>
> **Proof.** It commutes with the polynomials $P_b$. Within each
> block the matrix units between rank-one ranges span all maps by
> ⟨2⟩1. Conversely the open arrows commute with $F_X$ by naturality.
>
> **⟨2⟩3.** Fullness supplies a certificate.
>
> **Proof.** For the unitary $U_X$ take ordinary matrix units on
> each eigenspace. These are intertwiners, hence lift with all identities
> by fullness and faithfulness. The polynomial condition follows from
> ⟨1⟩4 and $F_X=\sqrt q\,U_X$ in the representation.
>
> **⟨2⟩QED.** The two directions are ⟨2⟩2–3. One may omit the last
> span test on $F_X$ for sufficiency.

**⟨1⟩7.** From a certificate the realizing space, action and all
operator entries can be reconstructed without evaluating a closed trace.

**Proof.** For each $b$ take the column $\mathcal A(X,X)e^b_{11}$
with basis $e^b_{i1}$ and product scalar
$a^\dagger c=\langle a,c\rangle e^b_{11}$.
Step 6 / ⟨2⟩1–2 and naturality show these columns are exhausted by
the stated bases. Left multiplication has $ji$-entry given by the
coefficient of $e^b_{11}$ in $e^b_{1j}f e^b_{i1}$. The product
and dagger laws give ordinary matrix composition and conjugate transpose.
On a finite sum of objects use their inclusions and projections to
recover every rectangular corner. Changing the certificate amounts to
unitary coordinate changes by mapping each basis column to its action on
one unit vector in the corresponding rank-one initial range. These maps
are isometries with orthogonal ranges summing to the whole space and
intertwine by associativity.

**⟨1⟩QED.** Steps 1–3 prove the fullness criterion. Steps 4–5 give
the sharp defect and replacement. Steps 6–7 prove the certificate and
the reconstruction, also on any finite family by taking its direct sum.

## Scope and diagnostics

**Gauge and cost.** With a fixed law the ambiguity of realizations is the
unitary natural group in P06.2. A change of basis inside each recovered
block conjugates the entire labelled algebra. It is rarely a stabilizer
of all the labelled arrows. A certificate is a mathematical witness.
An effective search further requires enumerable coefficient and arrow
presentations and verifiable zero *and nonzero* claims. Neither follows
from the ability to measure one scalar repeatedly.

**Diagnostic.** A size-two block with $F=\sqrt q\,zI$ has a
one-dimensional power algebra and a three-dimensional invisible traceless
subspace. Inserting a reversed off-diagonal matrix unit reads the missing
coefficient. The composite $e_{12}e_{21}=e_{11}$ would vanish in a
model keeping only the scalar part of each factor. The same issue arises
after an extension when two distinct phases acquire equal powers.
