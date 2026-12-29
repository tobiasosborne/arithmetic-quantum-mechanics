# Which anonymous readings come from the ring construction?

**Proposed · P02.rings@1 · v1.** There is a recognition test without a
catalogue of rings. The part that checks the representation matters in
even characteristic. A regular subgroup with no specified pairing is
insufficient for the argument.

## The test

Input the exact finite tables of P02.1 for one of the
[three signatures](02-directions.md). Require $D=q^2$ and no duplicates
of a setting. For $D=1$ test for just one setting and all entries one,
then return the zero ring. For $D>1$ perform the following steps.

1. Find any ordered triple of pairwise mutually unbiased settings
   $(C,E,J)$. For the affine and generating signatures require in addition
   that $C$ be unbiased to every other setting. Unbiasedness means all
   cross probabilities are $1/D$. Use P02.1 with the coordinate basis
   $C=(P_v)$, origin $P_o\in C$ and reference ray $F\in E$. Call the
   settings unbiased to $C$ the chart.
2. Compute the phases of each chart ray $G$ relative to the reference
   \[
                    r_G(v)=D^2 C(P_v,G,P_o,F).
   \]
   Here $C(\ldots)$ denotes the word value as in P02.1. Test that the
   rows $(r_G(v))_{G\in E}$ are distinct and closed under pointwise
   product. Use this multiplication as addition on the row set $V$.
3. For each chart setting $N$ require a common symmetric bicharacter
   \[
             B_N(v,w)=r_G(v+w)/(r_G(v)r_G(w))\quad(G\in N).
   \]
   Require $B=B_J$ perfect. With $B(v,-)$ as the duality map form
   $t_N=B^{-1}B_N\in\operatorname{End}(V)$.
   Generate the unital subring $R'$ of additive endomorphisms from these
   operators. Test commutativity and $|R'|=q$. For full and affine inputs
   require that the $t_N$ themselves run over $R'$ exactly once.
4. Look for an element $e\in V$ with injective evaluation
   $a\mapsto ae$ on $R'$ and an $R'$-stable additive subgroup $M$
   such that $V=R'e\oplus M$ and $B$ is trivial on each summand
   separately. This is a finite subgroup test. It supplies neither an
   identification with a prior ring nor a choice of its dual generator.
5. For a full input check the residual settings. For each distinct
   primitive direction $(r,s)$ over $R'$ use
   \[
          \{X_{rv} Z_{sv}:v\in V\},\qquad
          Z_w|t\rangle=B(w,t)|t\rangle .
   \]
   Test that the unordered collection of their joint ray bases is
   precisely the given collection. Equivalently test diagonality against
   all recovered projectors of the proposed matching bases. For other
   signatures there must be only $C$ and the chart.

Failure at any required test rejects. The freedom in the triple and the
summands is treated below and in the symmetry analysis. All searches use
finite sets, matrix arithmetic and exact scalar equality. This is a
mathematical membership test and an effective algorithm when the scalar
presentation supports the indicated operations. No decision procedure on
arbitrary black-box real numbers is assumed.

## Results and proofs

### P02.4 · Recognition, extraction and realization

**Inputs.** An arbitrary table as above. The signature is declared in
advance, with no markings of a setting or outcome. A generating
presentation may use any generating set as in P02.3.

**Output.** The test is necessary and sufficient for that signature.
On a positive input every eligible triple and every choice of origins
returns a ring isomorphic to the original and a unitary realization on its
standard wire. Thus two full devices, or two affine devices, have matched
readings exactly for isomorphic rings. For generating devices the selected
subset must also be compared. The procedure does not choose a preferred
identification between copies.

**Depends.** Local P02.1 ⟨1⟩2–5 and P02.2 ⟨1⟩2–5 at
158b5199d13f2b9d76ef59a0fb526a656c99122b for the flat anchor and finite
groups below. Local P02.3 ⟨1⟩1–6 at
9e0b95251e8d00458c29c72d982b1fe1dcea89e2 for each standard realization.
The proposed proofs are used under their stated hypotheses only.

**⟨1⟩1.** Any eligible triple on a standard wire can be put in the
positions $(\infty,0,1)$ by an invertible linear change of coordinates.
The normalized chart slopes still generate the ring. They exhaust it for
full and affine signatures.

**Proof.** Fix the triple. Work first with a nonzero ring.

> **⟨2⟩1.** Normalization is possible by a unique projective matrix.
>
> **Proof.** Representatives of the first two columns are a basis by
> P02.3 ⟨1⟩2. In this basis both coefficients of the third column are
> units by the same criterion. Rescale to make the third their sum.
> A matrix fixing the standard triple is diagonal with equal diagonal
> units. Every such change permutes (1) of P02.3 by a unitary since it
> sends cosets to cosets and transports characters along an isomorphism.
>
> **⟨2⟩2.** In the full model the normalized chart is all slopes.
> The same holds in the affine model.
>
> **Proof.** A primitive column complementary to $(0,1)$ has first
> entry a unit and is uniquely normalized to $(1,a)$. The full model
> contains every such line. In the affine model all $q$ remaining
> directions are complementary by the choice of $C$, so all occur.
>
> **⟨2⟩3.** In the generating model with original vertical retained the
> normalized slopes generate.
>
> **Proof.** The affine change is $b\mapsto (b-x)/u$ where $x$ is
> the chosen zero slope and $u$ the unit difference from it to the
> chosen one. The difference between the images of the old $1,0$ is
> $u^{-1}$. In any finite unital subring a unit of the ambient finite
> ring lying in the subring has its inverse there by taking a power.
> Thus $u$ belongs. Subtract the image of the old zero from each
> normalized slope and multiply by $u$.
>
> **⟨2⟩4.** In the generating model with a finite old slope $a$ moved to
> vertical, the normalized slopes also generate.
>
> **Proof.** First change the slope to $-1/(b-a)$, sending the old
> vertical to $0$. This is an invertible linear fractional change,
> and all the displayed denominators for $b\ne a$ are units by
> eligibility. Normalize as in ⟨2⟩3 with unit $u$. Subtract the
> normalized image of the old vertical. Inverting the resulting
> $-1/[u(b-a)]$ and negating recovers $u(b-a)$ for all old finite
> slopes other than $a$. Add the missing value $0$ at $a$.
> Subtraction at the old $1$ and $0$ gives $u$. Its inverse then
> recovers all old slopes by differencing at the old $0$.
>
> **⟨2⟩QED.** The original triple is eligible, and ⟨2⟩1–4 cover all
> possible changes in the three signatures.

**⟨1⟩2.** Standard wires pass the first four tests and return an
isomorphic ring for every allowed choice.

**Proof.** Use ⟨1⟩1 and (2) of P02.3.

> **⟨2⟩1.** In the translated variable $v$ based at the selected
> origin, the catalogued phases are exactly $q_a(v)k(v)$ for the
> normalized slope $a$, with $k$ running through all characters.
>
> **Proof.** In the basis of P02.1 ⟨1⟩2, the expression $r_G(v)$
> equals the ratio of the coordinates of a unit representative of $G$
> at $v$ and $o$. Returning to the original Fourier chart divides the
> ray by the phase of $F$, a character of the coordinate group.
> Translation multiplies the normalized $q_a$ by a character by
> P02.3 ⟨1⟩4. The list therefore stays complete.
>
> **⟨2⟩2.** The row group is the translated coordinate group and
> $t_N=T_a$.
>
> **Proof.** In ⟨2⟩1 the zero slope gives all characters. P02.2
> ⟨1⟩2–3 identifies their evaluation rows faithfully. Polarization
> kills the remaining character factor and gives exactly $B_a$ of
> P02.3 ⟨1⟩4, with $B=B_1$.
>
> **⟨2⟩3.** The subgroup test passes and the generated ring is correct.
>
> **Proof.** The faithful action in P02.3 ⟨1⟩4 and the generation
> assertion of ⟨1⟩1 give the isomorphism. Use $e=(1,1_{\widehat A})$
> and $M=0\oplus\widehat A$ in the translated group. The formula for
> $B_1$ verifies isotropy on both summands.
>
> **⟨2⟩QED.** P02.1 applies since the triple is unbiased. The tests
> and extraction now follow from ⟨2⟩1–3.

**⟨1⟩3.** The residual test is necessary.

**Proof.** The two remaining changes to coordinate rays in ⟨1⟩2 are a
translation and a modulation. Conjugation by either changes a
displacement only by a phase by P02.3 ⟨1⟩5 / ⟨2⟩1. The original
joint ray bases are exactly (3) there. Thus they pass even with
nonstandard origins.

**⟨1⟩4.** Conversely, on passing data $V$ with its recovered pairing
is isometric as an $R'$-module to the required doubled group.

**Proof.** Fix any successful $e,M$.

> **⟨2⟩1.** Every $a\in R'$ is self-adjoint for $B$.
>
> **Proof.** Each generator is self-adjoint by symmetry of $B_N$.
> Adjoints reverse products, and the operators commute by the test.
> Additive inverses and sums also preserve the identity by
> bicharacter multiplication.
>
> **⟨2⟩2.** The map $m\mapsto\lambda_m$, where
> $\lambda_m(b)=B(m,be)$, is a module isomorphism from $M$ to
> $\widehat{(R',+)}$ with the pullback action.
>
> **Proof.** It is an additive character assignment and
> $\lambda_{am}(b)=\lambda_m(ab)$ by ⟨2⟩1. Its kernel is orthogonal
> to both summands by isotropy and therefore zero by perfection.
> Both groups have order $q$ by the splitting, $|V|=q^2$ and P02.2.
>
> **⟨2⟩3.** The map $be+m\mapsto(b,\lambda_m)$ is the required
> isometry.
>
> **Proof.** It is a module isomorphism by ⟨2⟩2 and injective
> evaluation. Expanding $B$ on the two summands leaves exactly the two
> cross terms of $B_1$ by isotropy and symmetry.
>
> **⟨2⟩QED.** The test therefore supplies the isometry in every
> characteristic without a choice of half of the diagonal.

**⟨1⟩5.** Passing data are precisely realized by the constructed
standard wire.

**Proof.** The finite row set is an abelian group because it is a
finite nonempty multiplicatively closed set of invertible tuples, hence
contains all inverses by positive powers. Its identity is the row at $o$.
Use ⟨1⟩4 as a permutation of the orthonormal coordinates in P02.1.
For a chart ray at $N$, the quotient of $r_G$ by the standard
$q_{t_N}$ has polarization one and value one at zero. Thus it is a
character. Orthogonality gives $D$ distinct characters, all of them
by P02.2. Distinct chart settings have distinct $t_N$, since each
already contains the whole corresponding basis. In particular $E$ has
$t_E=0$ by the row law and $J$ has $t_J=1$. The inverse of (2) of
P02.3 realizes these rays and the vertical basis. In the full case
the residual test and P02.3 ⟨1⟩5 identify the rest, since the joint
eigenspaces are rays. Other signatures have no residual setting.

**⟨1⟩6.** A matched table determines the isomorphism class in the
output.

**Proof.** A matching carries an eligible triple, origin and reference to
such choices on the other side. The row bijection identifies the group
laws, polarizations and endomorphism rings by conjugation. Steps ⟨1⟩1–3
show that the extracted ring agrees up to isomorphism with any standard
realization. Conversely ring isomorphisms match the full and affine
readouts by P02.3 ⟨1⟩6 and its explicit action on directions.

**⟨1⟩QED.** Necessity for all choices is ⟨1⟩1–3, sufficiency is
⟨1⟩4–5 and uniqueness is ⟨1⟩6. The declared one-dimensional test is
exact by P02.3 and $D=|R|^2$.

## Sources

[Programme pp. 5 and 18](../../../../proposal/programme/05.tex) and
[the companion chart calculation](../../../../proposal/experiments/finite_algebras/README.md)
at revision 5af2b6838e3e881f43197efa3c01919f4f002a71 suggested the
polarizations and the generation argument. No prior image theorem is
assumed. The relevant [slope formula](../../../../proposal/programme/18.tex)
was recalculated in P02.3.

## Open scope

One still needs an identification independent of a chosen realization
to compare physical arrows. No efficiency claim is made for the
subgroup search.

## Diagnostics

Failure of the order test already excludes a device in which the row
group has the wrong size for the generated ring. The double chart change
in ⟨1⟩1 / ⟨2⟩4 followed by the inverse re-indexing in ⟨1⟩6 checks
vertical exchange and affine scaling together.
