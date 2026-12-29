# How do additive and ring correspondences compose on the doubled wires?

**Proposed · P02.rings@1 · v1.** Here the middle variable is a common
**ring value**. A span of rings and a span of schemes have opposite
variance at their apices. This note uses spans of rings. The geometric
construction is separate.

## Definitions

For finite additive abelian groups $A,B$ let $L\le A\oplus B$. Define
$P_L:\ell^2(A)\to\ell^2(B)$ by its incidence matrix. The doubled
incidence matrix $K_L:\ell^2(A\oplus\widehat A)\to
\ell^2(B\oplus\widehat B)$ has entry one exactly for
\[
  (x,y)\in L,\qquad
  (\lambda,\eta)\in L^\vee
   :=\{(\lambda,\eta):\lambda(u)=\eta(v)\ \text{for all }(u,v)\in L\},
                                                                    \tag{23}
\]
and zero otherwise. The dual sign is part of the convention. Use
$F_A$ of P02.3 (2), defined for any finite abelian group. Let
$A_L,B_L$ be the two projections and $L_0^A,L_0^B$ the two kernels
viewed in the respective factors, for example
$L_0^A=\{a:(a,0)\in L\}$.

## Results and proofs

### P02.22 · Image, excess factors and adjoints

**Inputs.** Synchronize the above coordinates. Take arbitrary additive
relations $L\le A\oplus B$, $M\le B\oplus C$ or an unknown nonzero
amplitude on such doubled wires. Use $P_M P_L$ in that order. Write
$N=ML$ for ordinary existential relation composition and
\[
       D=L_0^B\cap M_0^B,\quad
       b=|B|,\quad
       \mu(M,L)=|D|[B:B_L+B_M],\qquad h_L=|A_L|/|L_0^A| .
\]

**Output.** Equality to a common nonzero multiple of some $K_L$ is
recognized by the following finite test. Project the support to
$(x,y)$, test that it is an additive subgroup, compute (23) by
ordinary character evaluations, require the entire product support
there and one common value. The subgroup and scalar are unique in
the given frames. Over ring endpoints a pair of scalars preserves
(23) under multiplication and dual pullback exactly when it preserves
$L$. If $(1,1)\in L$, the scalar stabilizer equals $L$ exactly when
$L$ is a unital subring of the product. A first projection bijective
then picks out the graphs of unital ring maps.

The following hold with full witness counts.
\[
 \begin{split}
 K_L &= \frac{\sqrt{|A||B|}}{|L|}\,F_B(P_L\otimes P_L)F_A^*,\\
 P_M P_L &= |D|P_N,\qquad K_M K_L=\mu(M,L)K_N,\\
 \operatorname{rank} K_L&=h_L^2,\qquad
                  \|K_L\|=\sqrt{|A||B|}/h_L .
 \end{split}                                                       \tag{24}
\]
The nonzero singular values all equal this norm. Adjoint reverses
the relation and conjugates the scalar. Products are tensor products,
identities are diagonals. The maximal common success scale for one
pure branch is $1/\|K_L\|$ under calibrated control. For two
individually optimal branches the ratio of their joint **amplitude**
to the direct optimum is
$\mu(M,L)h_L h_M/(b h_N)$. The probability ratio on any input of
nonzero direct success is its square.

**Depends.** Local P02.2 at 158b5199d13f2b9d76ef59a0fb526a656c99122b
for duality on subgroups. P02.7–8 at
f10cf813b2b2a712f3897ddbefe1388f64f3c0dc for recognizing a branch
and converting a known matrix to a physical implementation. P02.10–11
at 0cfa29ae2bc6b47b0d5292ef0cb8222f98599954 supply the synchronized
frames and normalization on the ring-map subclass.

**⟨1⟩1.** The image and scalar tests are exact.

**Proof.** Trivial characters give the entire ordinary projection of
(23). Hence all further equalities test the recovered subgroup, with
no unknowns left. Preservation of (23) implies preservation of the
ordinary projection, using trivial characters again. Conversely
$\lambda(au)=\eta(b'v)$ whenever $(a,b')$ preserves $L$ and
$(\lambda,\eta)\in L^\vee$, giving the dual assertion. Testing
$(1,1)$ forces every stabilizer pair into $L$ in the unital case.
The converse inclusion is precisely closure under multiplication.
A bijective first projection identifies the unique function whose
graph is that subring. Addition, product and unit follow by closure.

**⟨1⟩2.** The ordinary and doubled witness counts in (24) hold.

**Proof.** We count the two middle coordinates separately.

> **⟨2⟩1.** The relation $N$ is additive, and a related ordinary
> pair has $|D|$ possible middle values.
>
> **Proof.** Add or negate compatible triples. Subtracting two
> witnesses over the same pair gives an element of $D$ and adding
> any such element to one witness produces another.
>
> **⟨2⟩2.** A compatible pair of end characters has exactly
> $[B:B_L+B_M]$ middle characters. An incompatible pair has none.
>
> **Proof.** A middle character forces equality on all composable
> pairs, hence membership in $N^\vee$. Conversely for
> $(\lambda,\xi)\in N^\vee$ prescribe $\eta(v)=\lambda(u)$ on
> $B_L$ whenever $(u,v)\in L$. This is well defined since changing
> $u$ adds an element $a$ with $(a,0)\in N$. On $B_M$ use
> $\eta(v)=\xi(w)$ whenever $(v,w)\in M$, well defined in the same
> way. The two characters agree on the intersection by $N^\vee$.
> Their product on sums is therefore a well-defined character on
> $B_L+B_M$. Count its extensions by P02.2 ⟨1⟩2.
>
> **⟨2⟩QED.** The choices are independent in (23), so the counts
> multiply. Matrix multiplication counts all witnesses with the
> designated endpoints.

**⟨1⟩3.** Fourier transformation yields the first identity in (24).

**Proof.** Apart from $1_{(x,y)\in L}$ the matrix entry of the
transformed tensor square is
$\sum_{(u,v)\in L}\overline{\lambda(u)}\eta(v)/\sqrt{|A||B|}$.
Apply P02.2 ⟨1⟩3 to $L$. This also shows that on a map graph the
normalization is precisely (11).

**⟨1⟩4.** The rank and norm statements hold.

**Proof.** The relation induces a bijection
$A_L/L_0^A\to B_L/L_0^B$ by using any partner. The two kernel
definitions give independence, injectivity and surjectivity.
The nonzero blocks of $P_L$ are therefore $h_L$ all-ones blocks
with disjoint row and column sets of sizes $|L_0^B|,|L_0^A|$.
Each has one singular value $\sqrt{|L_0^B||L_0^A|}$, and
$|L|=h_L |L_0^A||L_0^B|$. Apply ⟨1⟩3 to their tensor squares.
In particular the norm is attained by every unit vector in the
initial support.

**⟨1⟩5.** The scalar, identity, tensor, adjoint and physical laws
follow.

**Proof.** Composing three relations in either order counts the
same quadruples of ordinary and dual endpoints and interior
witnesses. Thus the two products of the factors $\mu$ coincide,
also by associativity of the nonzero matrices of ⟨1⟩2. Diagonals
give identity. Products separate labels and characters by P02.2
⟨1⟩5. Transpose swaps both equalities in (23), and the adjoint
also conjugates any scalar. A successful single matrix is a
contraction by P02.7. Its largest scaling is attained by stacking
the normalized matrix with the complementary initial projection
on the failure wire as in P02.10 ⟨1⟩3. Divide the product in
⟨1⟩2 by the two norms and compare with the direct normalization in
⟨1⟩4. P02.8 gives a separate exchange-only implementation.
For arbitrary complex sums first sum the matrices and test the
norm of the resulting operator, since distinct paths can interfere.

**⟨1⟩QED.** Steps ⟨1⟩1–5 prove the image, full witness multiplicity
and all normalization rules. For unmarked ring devices enumerate
the finite frame pairs of P02.9 and retain their actual transports.
No uniqueness of a general relation across different frames is
presumed. A simultaneous realization uses P02.11 ⟨1⟩2.

### P02.23 · Bare ring spans and the correction at the cut

**Inputs.** A finite ring span
$R\xleftarrow{p}E\xrightarrow{q}S$ with both legs recognized, its
image $L\subset R\oplus S$, and $t=|\ker(p,q)|$. Compose with
$S\xleftarrow{u}F\xrightarrow{v}T$ by the ring pullback
$E\times_S F=\{(e,w):q(e)=u(w)\}$, with the analogous image $M$.
Use the doubled wires in P02.22. The apex is retained in the raw
span. A span isomorphism is an isomorphism of apices fixing both legs.

**Output.** There are two exact realizations with different laws.

* Using the unscaled ordinary $P$ of P02.9 on each leg gives the
  matrix $P_q P_p^*=t^2(P_L\otimes P_L)$. This respects pullback
  composition and dagger strictly.
* Using the doubled incidence $K$ on the legs gives
  $K_q K_p^*=t K_L$. The product of two such matrices is the
  incidence realization of the pullback span multiplied by
  $[S:q(E)+u(F)]$ in additive groups. This index is necessary and
  sufficient for equality when it is one. Keeping the additional
  character witnesses of P02.22, or using the ordinary realization
  with the indicated change of weights, resolves the discrepancy.

The raw span has a finite recognition test if its apex and legs are
given as devices. A numerical matrix alone in either calculus may
forget nonisomorphic apices. In the full matrix context equality is
literal for amplitudes, up to loss of global phase for single Kraus
branches. These are distinct from witness isomorphism.

**Depends.** P02.22 above, P02.9 at 5b308ec021c3ab1d1b7da2fa5f798ea328e7dca2
for the maps on a supplied apex, and P02.10–11 at the pin above.

**⟨1⟩1.** The two leg formulas hold.

**Proof.** One coordinate of the ordinary span has $t$ witnesses per
pair in its image by the kernel description. The two independent
ordinary coordinates give $t^2$. Scaling $P_q P_p^*$ by
$\sqrt{|R||S|}/|E|$ and applying the Fourier transformations at the
ends gives $K_q K_p^*$ by P02.10, since the two middle transforms
cancel. Use $|E|=t|L|$ and P02.22 ⟨1⟩3.

**⟨1⟩2.** Pullback and actual composition differ by precisely the
announced factor in the second convention.

**Proof.** A witness of the composite ordinary span is exactly a
pair of leg witnesses satisfying the middle equality. The displayed
pullback is a subring with the two coordinate projections and has
the pullback universal property by pairing any compatible maps.
Ordinary matrix multiplication therefore respects composition,
also on two coordinates. If $t'$ is the second span's kernel size,
the composite has $tt'|D|$ witnesses per ordinary image pair by
P02.22 ⟨1⟩2 / ⟨2⟩1. Thus its doubled realization is
$tt'|D|K_N$ by ⟨1⟩1. The doubled matrix product instead gives
$tt'|D|[S:B_L+B_M]K_N$ by P02.22 ⟨1⟩2. Here $B_L=q(E)$
and $B_M=u(F)$. Since $K_N$ is nonzero this discrepancy cannot
be removed without accounting for it.

**⟨1⟩3.** The identity, dagger, gauge and equality statements hold.

**Proof.** A diagonal identity has one witness. Swapping the legs
gives the adjoint by the displayed formulas. An isomorphism of
apices reindexes witnesses and cancels at the intermediate wire,
and Cartesian products pair witnesses independently. Test a
supplied apex by P02.4 and each leg by P02.9 with the P02.11
synchronization. To see the loss on forgetting it, take both ends
the zero ring. Two nonisomorphic rings of equal order have the
same ordinary and doubled scalars for these spans. For example
$\mathbb Z/4$ and $\mathbb F_2[t]/t^2$ have different characteristic.
Matrix units as complementary amplitude tests distinguish all
unequal matrices by individual entries and can be synthesized with
recorded nonzero scales by P02.8 if coherent comparison is supplied.
P02.7 gives the precise phase loss in the branch convention.

**⟨1⟩QED.** Steps ⟨1⟩1–3 prove each realization and the obstruction
to confusing them. Products of three spans preserve all raw pullback
witnesses by rebracketing their tuples. The character excess is
already associative by P02.22 ⟨1⟩5.

## Sources

The [proposal p. 18](../../../../proposal/programme/18.tex) at
5af2b6838e3e881f43197efa3c01919f4f002a71 motivates retaining witnesses
and weights. The excess calculations were derived here.

## Open scope

A span of schemes has a tensor product at its ring apex. Using the
ring pullback of P02.23 in its place would reverse the variance.
A different realization is required.

## Diagnostics

For two graph relations (23) recovers (12). There is then no middle
kernel intersection from the first graph, and the second graph has
full middle domain. Both excess factors are one. General correspondences
can have both contributions.
