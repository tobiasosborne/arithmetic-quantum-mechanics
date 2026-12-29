# What must be synchronized, and exactly how much weight is lost?

**Proposed · P02.rings@1 · v1.** There are three levels of equality.
A witnessed branch retains its two calibrations and its scalar, an
amplitude retains its matrix, and an arithmetic comparison retains the
map extracted by P02.9. Only the last level discards the scalar.
Concatenating experimental branches uses their actual middle wire.

## Results and proofs

### P02.10 · Synchronized composition and the exact deficit

**Inputs.** Finite commutative rings, unital maps
$R\xrightarrow f S\xrightarrow g T$, and frames of P02.9. Choose the
same frame, including a common scalar convention when needed, at
each occurrence of a shared wire. Set
\[
  r=|R|,\quad s=|S|,\quad m_f=|\operatorname{im} f|,\qquad
  k_f=|\ker f|=r/m_f,\quad l_f=s/m_f .
\]
Use the linear pushforward $P_f$ of P02.9 and the unitary $F_R$ of
P02.3 (2). The ket convention has a source column and a target row.
Work in finite counting measure at both ends.

**Output.** The following normalizations are related exactly.
\[
 \begin{split}
 C_f&=\sqrt{s/r}\,P_f,\\
 K_f&=F_S C_f F_R^*,\\
 N_f&=P_f/k_f=C_f/\sqrt{k_f l_f}.
 \end{split}                                                       \tag{11}
\]
The entries of $K_f$ are one on
\[
     L_f=\{((x,f^*\eta),(f(x),\eta)):
                            x\in R,\ \eta\in\widehat S\}             \tag{12}
\]
and zero otherwise. The $P,C,K$ conventions preserve identity and
composition without correction. For (12) and for the displacement
relation (10) of P02.9, each composite pair has exactly one middle
witness. Rank is $m_f^2$ and all nonzero singular values of $P_f,C_f$
are respectively $k_f,\sqrt{k_f l_f}$. Thus $N_f$ is the largest
positive multiple of $P_f$ realizable as a single successful Kraus
operator under calibrated control. For two individually optimal
branches
\[
        N_gN_f=d(g,f)^{-1}N_{gf},\qquad
        d(g,f)=[\ker g:\ker g\cap\operatorname{im} f].             \tag{13}
\]
Success for every input is that of the optimal direct branch divided
by $d(g,f)^2$. Equality of the maximizing normalizations under
composition holds exactly when $\ker g\subseteq\operatorname{im} f$.
The formulas cover the zero ring using group sizes one. They do not
assume that any $f$ has a section.

**Depends.** Local P02.9 at 5b308ec021c3ab1d1b7da2fa5f798ea328e7dca2
for the representatives and relations of all passing branches.
P02.2, P02.3, P02.7–8 at the pins there provide character orthogonality,
the Fourier frames and branch realization. Calibrated control and pure
branch equality, including on entangled inputs, are as in P02.7.

**⟨1⟩1.** The operator $K_f$ has the asserted support and entries.

**Proof.** Apply $F_S P_f F_R^*$ to $|x,\lambda\rangle$. The
coefficient at $|f(x),\eta\rangle$ is
$(rs)^{-1/2}\sum_{y\in R}\overline{\lambda(y)}\eta(f(y))$.
P02.2 ⟨1⟩3 gives zero or $\sqrt{r/s}$ as claimed after the scaling
in (11). The same calculation fixes the phase convention even in
characteristic two.

**⟨1⟩2.** The first three normalizations preserve identities and
composition, with the specified unique witnesses.

**Proof.** A basis vector under $P_gP_f$ has the sole intermediate
label $f^2(x,y)$, giving $P_{gf}$. The square-root factors telescope
and the intermediate Fourier transformations cancel. In (12) a source
point $x$ and last character $\zeta$ force the middle pair
$(f(x),g^*\zeta)$. Substitution gives the required endpoint character
$f^*g^*\zeta$. The same substitution in P02.9 (10) with squares of
the additive maps gives the unique displacement witness. Identities
give diagonal relations. The adjoints reverse relations by transposition
and conjugate weights, so adjoint of a composite reverses the order.

**⟨1⟩3.** The rank, norm and optimal single-branch scaling follow.

**Proof.** Put $U_R=R^2$. For $z$ in the image of $f^2$ let
\[
                  u_z=k_f^{-1}\sum_{f^2(x)=z}|x\rangle .
\]
There are $k_f^2$ inputs per nonempty fibre, so these vectors are
orthonormal with disjoint supports. Then
$P_f=k_f\sum_z |z\rangle\langle u_z|$. This gives the rank and
singular values. Its initial and final support projections are
\[
                 \Pi_f=N_f^*N_f=\sum_z|u_z\rangle\langle u_z|,
       \qquad    \Lambda_f=N_f N_f^*=\sum_z|z\rangle\langle z|.
\]
A branch must be a contraction by P02.7. Conversely $N_f$ and
$I-\Pi_f$ on the failure wire stack to an isometry, realizable with
calibrated control. P02.8 gives a separate, possibly smaller,
exchange-only scale. The best single-branch probability is
$\operatorname{Tr}(\Pi_f\rho)$.

**⟨1⟩4.** Formula (13) and its sharpness hold also for input with
an arbitrary spectator.

**Proof.** The map $f$ sends $\ker(gf)$ onto
$\ker g\cap\operatorname{im} f$, with fibres of size $k_f$.
Consequently $k_{gf}/(k_gk_f)=d(g,f)^{-1}$. Substitute in ⟨1⟩2.
The effect of the two successes is
$d(g,f)^{-2}\Pi_{gf}$, tensored with identity on any spectator.
By ⟨1⟩3 no larger multiple is possible at either individual cut.
Since $\Pi_{gf}$ is nonzero, equality of all success probabilities
with the optimum direct branch forces $d(g,f)=1$.

**⟨1⟩5.** The weight is associative, multiplicative on products and
natural for matched changes of coordinates.

**Proof.** For a third map $h$, both products
$d(h,gf)d(g,f)$ and $d(hg,f)d(h,g)$ equal
$k_h k_g k_f/k_{hgf}$. Identity factors are one. For a product of
maps the kernel counts multiply and the permutation of paired
coordinates gives $P_{f\times f'}=P_f\otimes P_{f'}$ under the
P02.3 product identification. Character factors and the positive
normalizations multiply as well. If the ends are changed by
isomorphisms $\theta,\psi$ then
$P_{\psi f\theta^{-1}}=P_\psi P_f P_\theta^*$ by ⟨1⟩2 and the
counts are unchanged. The same holds for all normalizations in their
corresponding coordinates. Transporting both maps through the same
middle unitary cancels that unitary and its adjoint.

**⟨1⟩QED.** The reading of (12) and composition are ⟨1⟩1–2. The
sharp single-branch and sequential costs are ⟨1⟩3–4. Step ⟨1⟩5
checks all reassociations, tensor and chart changes.

### P02.11 · The arithmetic category and the physical sewing test

**Inputs.** Accepted devices and transmissions of P02.9. Regard a
calibration as a frame, and a witness of a branch as a pair of frames
and a representative scalar as in (7). For a whole network either
demand a single frame per repeated port, or allow specified calibration
conversions as additional edges. In the first convention take a port
to include every occurrence required to share a calibration. No
automatic conversion is available. The arithmetic comparison set
identifies two passing witnesses exactly when their P02.9 graphs agree.

**Output.** Arithmetic comparisons, composed with synchronized frames,
form a category equivalent to finite commutative unital rings, including
the zero ring. An inverse up to isomorphism sends $R$ to the full
device and $f$ to the comparison class of $P_f$, or any nonzero
physically attainable multiple. A finite network has a simultaneous
witness exactly when the finite compatibility test below succeeds.
Different calibrations can be joined by an explicit frame conversion,
with its own physical cost. The unadjusted product of independently
accepted branches need not implement the composite even projectively.

**Depends.** P02.10 above and P02.9 at its stated pin for existence,
all choices and the arithmetic graph. The additional cost of a physical
conversion uses P02.8 at the P02.9 pin.

**⟨1⟩1.** There is a well-defined composition of arithmetic classes
with the proposed inverse.

**Proof.** P02.9 gives a bijection from each comparison set to ring
maps between the two intrinsic rings. To perform composition on
representatives choose a frame once per device and put its matrix
$P_f$ between those frames. By P02.10 ⟨1⟩2 the product represents
$gf$ and the identity represents the identity. It is independent of
the chosen common frames at the level of P02.9 graphs. Associativity
and the two unit laws follow on the nose for graph labels. On the full
device the intrinsic centre is identified with the given $R$ by P02.5
⟨1⟩4. In the other direction the class of any frame from the full
device on $A_Q$ to $Q$ is the identity on that ring, hence is invertible
and natural by the just proved composition. These are the two inverse
identifications. Full devices have the tensor compatibility of P02.10
⟨1⟩5. On nonfull devices use their canonical completion as stated in
P02.9 ⟨1⟩1.

**⟨1⟩2.** The simultaneous test gives the whole witness set at the
declared phase convention.

**Proof.** Enumerate the finite product of projective frame torsors,
one variable per port. For each edge $i\to j$ retain only pairs for
which $J_j^*K_{ji}J_i$ is a scalar times the canonical matrix of its
decoded graph. This is a fixed matrix equality test. Take the intersection
of these conditions and any required identifications of frames.
Existence and the full set follow by the definition of a witness.
For branch data without phase, this ends the test. For specified
coherent matrices, choose one unitary lift per frame and read off the
unique nonzero scalar per edge. Changing vertex phases changes the
scalar by the source phase times the inverse target phase. If prescribed
edge phases are required, solve for vertex phases along a spanning
forest. Each remaining edge must agree with the resulting ratio.
Necessity follows by cancellation around each cycle and sufficiency
by assigning the forest phases. This includes loops and parallel edges.

**⟨1⟩3.** A conversion can join independently witnessed consecutive
branches.

**Proof.** If the first target frame is $B$ and the next source frame
is $B'$ at the same device, insert $B'B^*$ between them. The middle
product $B'^*(B'B^*)B$ is identity. Conversion from $B$ to $B''$
agrees with the product via $B'$ by the same cancellation. These
are unitary gates under calibrated control. Under exchange access
apply P02.8 to each conversion and multiply its achieved scale into
the path weight. Phases of lifts must be shared when paths interfere.

**⟨1⟩4.** Without the conversion or the simultaneous test arithmetic
composition can fail on the actual wire.

**Proof.** We give an obstruction for an entire product construction.

> **⟨2⟩1.** For any prime $p$, put $R=\mathbb Z/p$, $S=R\times R$,
> $f=\Delta$ and $g=\operatorname{pr}_1$. On the second copy of $H_R$
> use the unitary with kernel
> $U_{y,x}=p^{-1}\exp(2\pi i(x_1y_2-x_2y_1)/p)$.
> This fixes every direction as a setting.
>
> **Proof.** Summation over either coordinate gives orthogonality by
> P02.2. The annihilator of a line for this determinant pairing is
> that line, since a nonzero vector can be completed to a basis.
> Transforming a coset-character vector in (1) of P02.3 sums a
> character over the line. It is supported on the affine line where
> this character is trivial, a nonempty coset because every line
> character extends and the determinant pairing is perfect. There the
> original translation supplies a character times a fixed phase.
> This is again a ray of the same direction.
>
> **⟨2⟩2.** The unitary $I\otimes U$ is arithmetic-trivial on the full
> device on $S$, but $P_g(I\otimes U)P_f$ has rank one.
>
> **Proof.** All settings factor and are fixed by ⟨2⟩1 and P02.3
> ⟨1⟩6. P02.6 then gives arithmetic triviality. Since
> $P_f|x\rangle=|x,x\rangle$ and $P_g|x,y\rangle=|x\rangle$,
> the product gives $(\sum_y U_{y,x})|x\rangle
> =p\,1_{x=0}|x\rangle$. This has rank one.
>
> **⟨2⟩QED.** Each edge passes P02.9, also after physical
> rescaling. Their decoded composite is the identity of dimension
> $p^2$, contradicting the rank in ⟨2⟩2 for the unadjusted product.

**⟨1⟩QED.** Steps ⟨1⟩1–3 prove the category, compatibility and
conversion rules. Step ⟨1⟩4 proves why the additional sewing
condition cannot in general be omitted.

## Sources

The [proposal p. 18](../../../../proposal/programme/18.tex) and
[finite algebra companion, normalization section](../../../../proposal/experiments/finite_algebras/README.md)
at 5af2b6838e3e881f43197efa3c01919f4f002a71 suggest (12) and the
normalization question. Steps above derive the formulas from the
independently tested physical maps.

## Open scope

Arithmetic substitutions need not preserve all closed readings of the
source as numerical scalars. The adjoint of an amplitude need not be a
ring-map amplitude. Keep both in the larger linear calculus. Arbitrary
channel realizations with environments require further tests.

## Diagnostics

For a section followed by its retraction, the index in (13) is the
kernel size of the retraction. A nontrivial quotient followed by
another quotient instead has index one. This tests that loss depends
on incidence at the shared cut and is not an edge-only normalization.
