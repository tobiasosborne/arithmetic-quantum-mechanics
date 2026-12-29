# Can a deterministic channel hide two arithmetic maps?

**Proposed · P02.rings@1 · v1.** A condition on the diagonal record
states alone loses information in an unmarked laboratory. A test of
covariance on the off-diagonal matrix units removes this ambiguity
without losing any ring map or increasing the best environment dimension.

## Definitions

Use completed endpoints and all arithmetic-trivial frames of P02.9.
Read a channel by P02.7. In each trial pair of frames use its action on
the ordinary coordinate projectors $|x\rangle\langle x|$,
$x\in U_R=R^2$, to test for pure output coordinates and thereby read a
function $h:U_R\to U_S$. Check that $h$ is additive, sends the unit
columns to the unit columns and takes every direction into a direction.
As in P02.9 one may instead test for a basis of images and normalize
by a target coordinate change. Then impose the extra covariance
\[
  \Phi(X_t A X_t^*)=X_{h t}\Phi(A)X_{h t}^*
              \quad\text{for all }t\in U_R,\quad A\in M_{U_R}.    \tag{19}
\]
Matrix units suffice. This is a finite test on the original channel
matrix. The frames are inferred, never hardware inputs. Requiring a
single frame per port in a network is a stronger simultaneous test.

## Results and proofs

### P02.16 · Unmarked channel recognition with no loss of maps

**Inputs.** An arbitrary finite process table between accepted devices.
Use the preceding tests, with no supplied function. Require complete
positivity and trace preservation. For a solution write $h=f^2$,
$X=U_R$, $Y=U_S$, $N=\ker h$ and write $C$ for the matrix of (14).

**Output.** Passing channels have a unique intrinsic unital ring map
$f:A_Q\to A_{Q'}$ even if their witnessing frames differ. They are
exactly the frame transports of (14) with
\[
        C_{xy}=c(x-y),\qquad
        c(t)=\sum_{\chi\in\widehat X} w_\chi\chi(t),\qquad
        w_\chi\ge0,\quad
        \sum_{\chi|_N=\lambda}w_\chi=1/|N|
                   \quad(\lambda\in\widehat N).                    \tag{20}
\]
Every map occurs. The minimum pure environment remains $|N|=k_f^2$.
All witnessing frames and weights for a given observation are obtained
by the finite tests and Fourier inversion. Composition with a common
middle frame is closed, with
$c_{gf}(t)=c_f(t)c_g(h_f t)$ and identity $c=1$.
This gives a category with many channels per arrow. There is no strict
channel section on all ring maps by P02.13. The full admissibility test
for strict diagrams adds translation invariance to P02.13.

**Depends.** Local P02.9 at 5b308ec021c3ab1d1b7da2fa5f798ea328e7dca2
for the frames and its ⟨1⟩3 direction argument. Local P02.12–13 at
9229e753ffa6f74fa66706ad3f69a43635a75f10 for record channels and
composition. P02.2, P02.5 and P02.7 use their pins in P02.9.
All uses are finite and conditional on the declared channel access.

**⟨1⟩1.** The test in fixed frames is equivalent to (20) for some
unital ring map.

**Proof.** By P02.9 ⟨1⟩3, additivity and the normalized direction
test give exactly $h=f^2$. P02.12 then forces (14). Substitution into
(19) gives $C_{x+t,y+t}=C_{xy}$, hence the difference form. The
character vectors diagonalize $[c(x-y)]_{x,y}$, with eigenvalues
$\sum_t c(t)\overline{\chi(t)}$ by translation in the sum.
By P02.2 orthogonality their values divided by $|X|$ are the Fourier
coefficients $w_\chi$. Positivity is their nonnegativity. The
remaining conditions in (14) say precisely that $c|_N$ is one at
zero and zero elsewhere. Fourier inversion on $N$ gives the last
constraint of (20) and conversely.

**⟨1⟩2.** All maps occur at the minimum rank.

**Proof.** Each character of $N$ extends by P02.2 ⟨1⟩2. Choose one
extension per character with weight $1/|N|$. This attains $|N|$
nonzero eigenvalues in ⟨1⟩1. Fewer are impossible by (20), agreeing
with P02.12. All choices of weights are read back by the same
Fourier formulas for each passing frame.

**⟨1⟩3.** A nonzero transfer coefficient can only belong to the
full displacement relation of $P_f$, and every pure phase pair of
that relation occurs.

**Proof.** In any frames define the support by
\[
 \operatorname{Tr}\!\left(D_S(u,\beta)^*
                          \Phi(D_R(t,\alpha))\right)\ne0
\]
using the convention of P02.9. Expanding (14) gives
$1_{u=h t}\, c(t)\sum_{x\in X}\alpha(x)\overline{\beta(hx)}$.
This is nonzero precisely when $u=h t$, $\alpha=h^*\beta$ and
$c(t)\ne0$. At $t=0$ the last value is one. Nonvanishing is independent
of lift phases and transports by conjugating the displacement labels.

**⟨1⟩4.** Any second passing pair of frames produces the very same
ring map.

**Proof.** Use the first frames as coordinates and denote a second
answer by $g:R\to S$. This comparison uses the full set of transmitted
phases from the second witness, without assuming the two phase
subgroups agree.

> **⟨2⟩1.** The target modulation subgroup of the second frames
> becomes a faithful $S$-submodule $M$ of $Y\oplus\widehat Y$ in the
> first frames. The corresponding pairs of ⟨1⟩3 with source labels
> in the second modulation subgroup are stable under $(a,g(a))$
> for every $a\in R$.
>
> **Proof.** A frame change acts trivially on the centre by P02.5–6,
> hence commutes with the scalar actions on the displacement groups.
> The original entire modulation subgroup is faithful, since a
> scalar killing every character pullback kills the two unit columns
> by separation. The phase-pair formula $\alpha=(g^2)^*\beta$
> commutes with $(a,g(a))$ by multiplicativity.
>
> **⟨2⟩2.** For $d=g(a)-f(a)$ and every $(u,\beta)\in M$,
> $du=0$ and $h^*(d\beta)=0$ in additive character notation.
>
> **Proof.** Choose its source partner $(t,\alpha)$ in ⟨2⟩1.
> Both the pair and its transform by $(a,g(a))$ have nonzero
> transfer. Applying ⟨1⟩3 in the first frames gives $u=h t$,
> $\alpha=h^*\beta$, $g(a)u=h(at)$ and
> $a\alpha=h^*(g(a)\beta)$. Use $h=f^2$ and subtract the two
> scalar identities for $f(a)$.
>
> **⟨2⟩3.** The scalar $d$ kills $M$.
>
> **Proof.** Apply ⟨2⟩2 also to $(bu,b\beta)\in M$ for every
> $b\in S$. Evaluating $h^*(db\beta)=0$ on the two unit columns
> gives $\beta(db,0)=\beta(0,db)=1$, since $h$ takes those columns
> to themselves in the target. Thus $d\beta=0$ on all of $Y$.
> The first component vanished in ⟨2⟩2.
>
> **⟨2⟩QED.** Faithfulness in ⟨2⟩1 gives $d=0$ for every $a$.
> The same conclusion is automatic for the zero target.

**⟨1⟩5.** The stated laws are exact.

**Proof.** Substitute the difference matrices in P02.13 ⟨1⟩1.
This gives the composition law, its identity and the product law by
multiplication on paired inputs. For existence of a strict choice add
$(x\sim_f y)\Rightarrow(x+t\sim_f y+t)$ to the closure rules.
Necessity follows from (19). Sufficiency follows because the resulting
indicator matrices satisfy (19). Calibration compatibility of several
observed channels is determined by intersecting the finite frame tests
as in P02.11 ⟨1⟩2, using (20) in place of its edge equality.
The fibre is this finite list with its determined weights and all
allowed environment changes from P02.7.

**⟨1⟩QED.** Steps ⟨1⟩1–2 give the exact image and cost, ⟨1⟩3–4
prove uniqueness on unmarked devices and ⟨1⟩5 gives the laws.

### P02.17 · An ambiguity if phase covariance is dropped

**Inputs.** Remove (19) but keep the other tests and the full projective
device, fixed complex orientation, and arithmetic-trivial frame changes.
Work over $R=\mathbb F_2[t]/(t^3)$. For a label $x$ write
$x=x_0+x_1t+x_2t^2$. Let $g$ fix the coefficient field and take
$t$ to $t+t^2$.

**Output.** A single physical unitary channel passes the reduced test
both with the identity map and with $g$, even using the same frame
at both ends of each presentation. Thus the original diagonal-record
condition cannot define an intrinsic arrow for the unmarked device.
Some further test or marking is essential. This statement does not
claim that (19) is the weakest sufficient test.

**Depends.** Local P02.6 at fa689bcf1f0a1b903d74fe410498bd27c5bab1d9
for the explicit symmetry kernel, P02.3 at its pin there for the
Fourier transformation and P02.12 at the pin above for the record law.

**⟨1⟩1.** The map $g$ is a nonidentity ring automorphism, and
$g(x)=x+t^2 x_1$.

**Proof.** The image of $t$ cubes to zero and squares to $t^2$.
The resulting substitution is its own inverse and changes $t$.

**⟨1⟩2.** There is an arithmetic-trivial frame change with
\[
   U|x,z\rangle=\tfrac12\sum_{b,c\in\mathbb F_2}(-1)^{bc}
                          |x+b t^2,z+c t^2\rangle,\qquad U^*=U .
\]

**Proof.** Identify the dual by
$\chi_y(z)=(-1)^{[t^2]yz}$. This is perfect since multiplying a
nonzero element of lowest degree $j$ by $t^{2-j}$ detects it.
In the P02.3 Fourier coordinates the permutation
$(x,y)\mapsto(x+t^2 y,y)$ is $R$-linear and preserves $B_1$.
The extra two terms in its exponent cancel in characteristic two.
P02.6 places it in the kernel. It is an involution. Conjugate back
by (2) of P02.3. Summing over $y_1,y_2$ forces the second coordinate
to change by $c t^2$ only, and the remaining exponent is $y_0 c$.
The coefficient is $4/8$ with $b=y_0$, as displayed.

**⟨1⟩3.** The diagonal unitary
$D|x,z\rangle=(-1)^{x_2z_1+z_2x_1}|x,z\rangle$ has in the second
frame the monomial form
\[
       U^*DU|x,z\rangle=(-1)^{x_2z_1+z_2x_1+x_1z_1}
                                           |g(x),g(z)\rangle .
\]

**Proof.** For net shifts $B t^2,C t^2$ the two applications of
⟨1⟩2 give the sum over $b,c$ with coefficient $1/4$ and exponent
$x_2 z_1+z_2 x_1+BC+b(C+z_1)+c(B+x_1)$. The sum vanishes unless
$B=x_1,C=z_1$, when the remaining sign gives the formula.

**⟨1⟩QED.** The unitaries $D$ and $U^*DU$ are descriptions of the
same channel in arithmetic-trivial frames by ⟨1⟩2. Their record
functions differ by ⟨1⟩1,3 but both come from ring maps. The first
phase function already violates (19), since its difference under
the shift $(t^2,0)$ depends on $z_1$.

## Sources

No external mathematical input. The deterministic branch and displacement
laws used here are the stated local proposed claims.

## Open scope

One can test for uniqueness on a particular noncovariant channel by
enumerating all passing record frames without (19) and collecting the
induced graphs. This pointwise test does not assert closure of that
larger class under composition.

## Diagnostics

At $c(t)=1_{t=0}$ the support in ⟨1⟩3 of P02.16 contains only the pure
phase graph. Thus the proof of uniqueness does not need coherent
translation transfer. The countertest P02.17 uses a nilpotent direction,
so restricting diagnostics to fields would miss it.
