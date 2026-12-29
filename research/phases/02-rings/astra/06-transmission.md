# Can an unmarked physical interface determine exactly one ring map?

**Proposed · P02.rings@1 · v1.** The observer first tests each endpoint.
The next input is an unknown branch of a physical device. No homomorphism
graph, unit vector, polarization or trial list of ring maps is supplied.
The test uses translations going forward and phases going backward.
The ring homomorphism will be an **output** of a stabilizer calculation.

## Definitions and algorithm

Let $Q,Q'$ be accepted devices, $R=A_Q$, $S=A_{Q'}$ the intrinsic rings
of P02.5. Work first with full devices. Write $H_R=\ell^2(R^2)$
in the original, untransformed picture of P02.3, and write
\[
  U_R=R^2,\quad W_R=U_R\oplus\widehat {U_R},\qquad
  D_R(t,\alpha)|x\rangle=\alpha(x)|x+t\rangle .
\]
This notation for displacement representatives is local to this note.
A **frame** at $Q$ is a matching $J:H_R\to H_Q$ of projective readouts
inducing the identity on $A_Q=R$, with the canonical identification of
P02.5 on the source. It is a calibration, with no free arithmetic
automorphism. It can be found by finite search using P02.1–6. Allow
all frames in the test. For a generating or affine device, first
complete it to the full one as justified below. Completion here is a
calculation on projectors. If the added readouts are used physically
there is a synthesis cost.

Use P02.7 to check the branch and require a nonzero single matrix $K$,
known up to scalar phase. An explicitly supplied linear amplitude can be
tested by the same procedure after specifying its norm separately.
Compute the relation on the two *intrinsic* projective displacement groups
\[
   E(K)=\{(w,z):D_{Q'}(z)K\sim K D_Q(w)\}.                          \tag{6}
\]
The representatives $D_Q,D_{Q'}$ are arbitrary and $\sim$ means equality
up to a unit scalar. Since $K\ne0$, its two sides have the same nonzero
matrix norm. Compute using the tomographic matrices. This step does not
require probing the putative interface on an infinite list of words.

Search pairs of frames $J,J'$ for these tests on (6) in frame coordinates.

1. For every $t\in U_R$ there is exactly one $u\in U_S$ for which
   $((t,0),(u,0))$ belongs. Write $u=h(t)$.
2. For every $\beta\in\widehat {U_S}$ some
   $\alpha\in\widehat {U_R}$ has $((0,\alpha),(0,\beta))$ in (6).
3. The images by $h$ of $(1,0),(0,1)$ form a basis of $S^2$.
   For each source direction $L$ its translations go under $h$
   into a single target direction. These directions can be found
   by intersecting the intrinsic diagonal groups with the translation
   subgroup in the frame. Only containment is required.

All three tests are on finite groups, their incidence, and one unknown
physical branch. The basis test is a normalization of two primitive
translation generators found in the frame. It is invariant as an
existential test over frames. Without it zero transmission of additive
labels could pass the incidence tests. It can be checked by the
bijectivity of the linear combination map over the **reconstructed**
target ring. No extra unit preparation is supplied.

## Results and proofs

### P02.9 · Two-sided displacement transmission

**Inputs.** Arbitrary devices and branch under the preceding algorithm.
A ring arrow $f:R\to S$ is unital, in the direction of probe pullback
for $\operatorname{Spec}S\to\operatorname{Spec}R$. Denote the
linearization of the ordinary function $f^2$ on the two coordinates by
\[
            P_f|x,y\rangle=|f(x),f(y)\rangle .
\]

**Output.** The test passes exactly for branches of the form
\[
                         K=c J' P_f J^*,\qquad c\ne0,              \tag{7}
\]
with some frames, some unital ring map, and $K^*K\le I$ in the physical
case. The intrinsic answer is the graph
\[
        \Gamma(K)=\{(a,b)\in A_Q\times A_{Q'}:
                         (a,b)E(K)\subseteq E(K)\}.                \tag{8}
\]
Here $(a,b)$ acts on the two displacement groups by their respective
centre endomorphisms. For a passing device $\Gamma(K)$ is exactly the
graph of one $f$ in the intrinsic rings. Every unital map occurs, with
no assumption on kernel, image or characteristic. At fixed $f$ and
$|c|$ there is one double orbit under the two arithmetic-trivial
calibration groups. Thus dividing also by nonzero scalar gives exactly
$\operatorname{Hom}_{\rm Ring}(R,S)$ for fixed endpoint devices.
This last quotient forgets measurable weights.

**Depends.** Local P02.5–6 at fa689bcf1f0a1b903d74fe410498bd27c5bab1d9
for the intrinsic finite rings, displacements and matchings of accepted
devices, with their P02.1–4 pins. Local P02.7–8 at
f10cf813b2b2a712f3897ddbefe1388f64f3c0dc for memoryless exchange
tomography and a heralded realization. The appearances of P02.2 below
use its finite character separation and duality on $U_R,U_S$.

**⟨1⟩1.** Full completions and frames exist. Full completions are
independent of all choices.

**Proof.** P02.4 gives a standard realization. Complete its presentation
to all primitive directions and carry the readouts back. Two initial
realizations are related by a matching of their presented sets. By
P02.6 ⟨1⟩1–5 it carries the entire set of primitive directions to the
entire set in the other realization. Thus the completion is unique and
the original symmetry acts on it. P02.5 ⟨1⟩1–4 gives the very same
displacements and centre after completion. Any matching from the
standard model on $A_Q$ can be corrected by precomposing with the inverse
of its induced ring automorphism, lifted as in P02.6. This gives a
frame. The frame set is a torsor for all arithmetic-trivial matchings of
the **completion**. If the original subset must also be carried, retain
it as a distinguished subset, reducing the group as in P02.6.
The transmission test uses the completion and forgets this extra marking.

**⟨1⟩2.** In passing frames $h$ is additive and $J'^*KJ$ has the form
\[
                    |x\rangle\longmapsto
                     c\,\kappa(x)|h(x)+b_0\rangle                  \tag{9}
\]
for a character $\kappa\in\widehat U_R$ and $b_0\in U_S$.

**Proof.** Write $B=J'^*KJ$, and write dual characters additively when
combined as labels.

> **⟨2⟩1.** The relation (6) is a subgroup. The translation restriction
> therefore gives an additive $h$.
>
> **Proof.** Multiply two witness equations, using scalar commutators
> and projective multiplication of the displacements. Inverses follow
> by multiplying the equation on the left and right by inverses.
> The graph in test 1 is the intersection with the two translation
> subgroups, so uniqueness implies additivity.
>
> **⟨2⟩2.** Each phase witness in test 2 has $\alpha=h^*\beta$.
>
> **Proof.** Write $X_{h(t)}B=\lambda_t B X_t$ and
> $Z_\beta B=\mu_\beta B Z_\alpha$. Move $Z_\beta X_{h(t)}$
> across $B$ in the two orders and compare the nonzero matrices.
> The phases $\lambda_t,\mu_\beta$ cancel and give
> $\beta(h(t))=\alpha(t)$ for every $t$.
>
> **⟨2⟩3.** All nonzero entries $B_{y,x}$ have $y-h(x)=b_0$ for one
> fixed $b_0$.
>
> **Proof.** At such an entry ⟨2⟩2 gives
> $\beta(y-h(x))=\mu_\beta$ for every $\beta$. Compare with any one
> nonzero entry and apply separation.
>
> **⟨2⟩4.** There is one nonzero entry in every column and its value is
> $c\,\kappa(x)$.
>
> **Proof.** Write these possible values $c_x$. The translation
> equations give $c_x=\lambda_t c_{x+t}$. A single nonzero value
> propagates to all columns. Substitution of $x=0$ gives
> $c_{x+t}/c_0=(c_x/c_0)(c_t/c_0)$, with values of modulus one
> after division.
>
> **⟨2⟩QED.** The support and values in ⟨2⟩3–4 give (9). The shift
> and character can be absorbed into the frames since displacements
> act trivially on the centre by P02.5–6.

**⟨1⟩3.** After a target linear basis change $h=f^2$ for a unital
ring map $f$.

**Proof.** Test 3 makes the matrix with columns $h(1,0),h(0,1)$
invertible. Use its inverse, a frame adjustment by P02.6 ⟨1⟩4.
A primitive direction containing a given primitive column is its span.
Indeed expressing the column as a multiple of the generator and applying
a left inverse of the column makes the multiple a unit. Thus the images
of the axes and of the diagonal must lie in the same named subgroups
after normalization, since they contain the two unit columns and
their sum respectively. By additivity this says
$h(x,y)=(f(x),f(y))$ with one additive $f$ and $f(1)=1$.
For every slope $a$ the image contains $(1,f(a))$ and therefore lies
in its span. Applying this to $(x,ax)$ gives $f(ax)=f(a)f(x)$ for
all $x$. This proves (7) by ⟨1⟩2. When $S=0$ the unique zero map to
it works. When $R=0$ and $S\ne0$ the basis test fails.

**⟨1⟩4.** Every map gives a passing transmission, whose entire
relation in (7) frames is
\[
       E(P_f)=\{((t,(f^2)^*\beta),(f^2(t),\beta)):
                                      t\in U_R,\ \beta\in\widehat U_S\}.
                                                                    \tag{10}
\]

**Proof.** A primitive column maps to a primitive column by application
of $f$ to its left inverse. Hence all three tests hold if (10) holds.
Apply (6) to $|x\rangle$. Equality of output basis vectors requires
$u=f^2(t)$, and equality of phases for all $x$ requires
$\alpha=(f^2)^*\beta$, since evaluation at zero gives scalar one.
The converse follows by the same substitution. P02.8 compiles a
nonzero physical multiple for each such $P_f$, even in unrelated
physical anchor bases, by expressing the composed matrix in those bases.

**⟨1⟩5.** Equation (8) yields precisely the graph and is covariant
under both endpoint symmetries.

**Proof.** By P02.5 and the Fourier coordinate conversion P02.3
⟨1⟩5 / ⟨2⟩4, a centre scalar acts as multiplication on translations
and pullback of that multiplication on modulations. Applying $(a,b)$
to (10) preserves its translation pairs exactly when
$f^2(at)=b f^2(t)$ for every $t$. Testing $t=(1,0)$ forces $b=f(a)$.
That equality suffices for translations by multiplicativity and for
modulations by pulling back the same equation. Frame changes are
trivial on the centres. For endpoint matchings inducing $\theta,\psi$,
(6) transforms by conjugating its two factors, so the resulting arrow
is $\psi f\theta^{-1}$.

**⟨1⟩6.** The indicated fibres and their stabilizers are exact.

**Proof.** Every matrix of (7) has squared Hilbert–Schmidt norm
$|c|^2|U_R|$ because each column of $P_f$ is a unit vector.
Thus $|c|$ is determined without a chosen pair of frames.
By ⟨1⟩1 and (7), at given $f,|c|$ all representatives lie in one
orbit, and ⟨1⟩5 separates the orbits. In standard frames the
stabilizer of the projective matrix is precisely
\[
       \{(u,v)\in N_R^0\times N_S^0: vP_f\sim P_f u\},
\]
where $N^0$ denotes the explicit arithmetic kernel of P02.6.
This is a finite enumeration test of the entire stabilizer, with a
unique compensating scalar for any fixed unitary lifts since $P_f\ne0$.
Transport it by the chosen frames. Thus the frame fibre, including
possible repeated witnesses, is determined. A single Kraus branch
forgets the scalar phase by P02.7.

**⟨1⟩QED.** Necessity is ⟨1⟩1–3, sufficiency is ⟨1⟩4 and the
intrinsic inverse and full ambiguity follow from ⟨1⟩5–6.

## Sources

[Programme p. 18](../../../../proposal/programme/18.tex) and
[the companion, “Interfaces and the cost of normalization”](../../../../proposal/experiments/finite_algebras/README.md)
at 5af2b6838e3e881f43197efa3c01919f4f002a71 suggest testing a
preserved relation. Here the relation itself is derived from the
unmarked branch. No graph sufficiency statement is assumed.

## Open scope

One must synchronize the middle frame when composing representatives.
A quotient by independent changes at a shared wire is not automatically
a physical composition rule.

## Diagnostics

An additive map killing the two unit translations to a nonzero target
fails the basis test. A nonmultiplicative unital additive map on both
coordinates fails the slope test at the offending $a,x$ by ⟨1⟩3.
Two arbitrary endpoint isomorphisms act on the graph as in ⟨1⟩5.
A rank-one test for the Choi matrix must not be confused with rank one
of the resulting linear amplitude.
