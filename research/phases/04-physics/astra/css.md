# Which binary check codes can two-atom arithmetic comparisons realize?

## P04.18 · An arithmetic realization of every binary CSS presentation · v1

**Proposed** · GPT-6.3 Astra · 2026-12-29 · `P04.physics@1`, image and converse for a finite many-site measurement language.

**Inputs.** (Incidence) Binary matrices
\[
  \mathbb F_2^J\xrightarrow{D}\mathbb F_2^I
                   \xrightarrow{R}\mathbb F_2^K .
\]
An index $j$ is a site, $i$ a record laboratory touching sites $S_i=\{j:D_{ij}=1\}$, and $k$ a proposed consistency test on records in row $k$ of $R$. These are the physical incidence lists, fixed before the record values. At each site take a rank-two Boolean packet of P04.6. It supplies two anonymous primitive idempotents in its displacement group $A_j$ of order four. A local enumeration $a_j(0),a_j(1)$ is a choice only. Each record has four independent copies of each incident port, with product coordinate and flat reference rays available. (Consistency) A check is required to have trivial total orientation. This is an independently testable promise on allowed preparations. No freedom to choose the checks from measured outcomes is used.

**Target generators.** In product coordinates and for $w_i=|S_i|>0$ define
\[
 L_{i,s}=\left\{(x_j,x_j,x_j+a_j(t_j),x_j+a_j(t_j))_{j\in S_i}:
            x_j\in A_j,\quad \sum_j t_j=s\right\},\quad s\in\mathbb F_2 .
\]
One anonymous maximal setting is supplied per record. On its selected $L_{i,s_i}$ take all character rays of the translated affine subspace, normalized with zero extension. Outside take the individual coordinate rays. At a row of $D$ with no incident site use a private Boolean packet instead and a single tuple $(x,x,x+a,x+a)$ with $a=0$ or the ring unit according to $s$. This is an explicit observable, gauge-fixed bit, not an additional hidden atom. Let $\beta_{i,s}$ be the positive uniform vector on $L_{i,s}$ in the site dephasing, for either value $s$. The pair defines a **proposed** physical qubit encoding $U_i|s\rangle=\beta_{i,s}$. Its controlled preparation is extra, treated separately.

**Output.** The anonymous packet and record image has an intrinsic finite comparison test. Its effective frame action on record bits is exactly $s\mapsto s+Dg$. All restriction ambiguities are the corresponding restrictions of the product site frames, including stabilizers. The parities $z^\top s$ with $D^\top z=0$ are all linear gauge-invariant tests and together separate every orbit. Each is a two-atom closed comparison, hence can itself furnish the orientation input of P04.10. A proposed $R$ imposes well-defined triviality tests exactly for $RD=0$. On that condition all consistent orbits form $\ker R/\operatorname{im}D$. The positive coherent lift is precisely the binary CSS space with checks $X^{D e_j}$ and $Z^{R^\top e_k}$, followed by the tensor isometry $\bigotimes U_i$. Conversely every binary Calderbank–Shor–Steane presentation with commuting $X$ and $Z$ checks arises. Compatible check signs are obtainable by a fixed Pauli translation. Bounded row and column weights give bounded degrees, local dimension and finite range in the incidence geometry. Connectivity is retained when the actual incidence graph is connected.

**Arrows and laws.** Orders of atoms are gauges. Relabellings of incident ports act by tensor permutations together with the local packet maps. For maps of incidence complexes the induced map on the quotient and the opposite map on parity tests are given below. A general linear comparison is not automatically a local channel. A record erasure means erasure of the *whole record block*. The check locations and the coherent lift are not forced by a bare list of comparison bits.

**Depends.** Local proofs P04.5 [⟨1⟩2–6](local.md#proof) at `e70f9ff` and P04.6 [⟨1⟩1–4](regular.md#proof) at `ceae3c1` for vertex packets. P04.8 [⟨1⟩1](marks.md#proof) at `5b2b203` for their two-atom gauges. P04.10 [⟨1⟩3–5](descent.md#proof) at `8922bc7` for the optional two-atom curve. P04.16 [⟨1⟩1–7](additive-code.md#proof) at `da6cf05` and P04.17 [⟨1⟩5–7](noise.md#proof) at `bdf6494` apply to whole record masks.

### Proof

**⟨1⟩1.** Each $L_{i,s}$ is affine, the two supports are disjoint, and the prescribed rays give a maximal measurement.

**Proof.** In $\mathbb F_2^2$ the two atoms differ by $\mathbf1$, so $a_j(t)=a_j(0)+t\mathbf1$. For positive $w_i$ the parameter equation is one nonzero binary linear equation. The displayed coordinates determine all parameters, giving size $M_i=4^{w_i}2^{w_i-1}$. In the private case the size is four. Distinct signs have disjoint supports. Translating an affine subspace to the origin and taking the full character basis gives an orthonormal basis by P04.5 ⟨1⟩1. Changing the translation changes each vector only by a phase. The missing coordinate vectors complete the basis. In particular $U_i$ is an isometry.

**⟨1⟩2.** The bases can be recognized and the bit read from anonymous projector data, in the chosen atom orders.

**Proof.** First recognize every vertex packet by P04.6 ⟨1⟩1 and verify the two-atom Boolean condition by P04.8 ⟨1⟩1. Dephase in the marked site frames of P04.5 ⟨1⟩2. Use their tensor products on every incident copy.

> **⟨2⟩1.** Require the non-coordinate rays to have common uniform coordinate support one of the displayed $L_{i,s}$, with every other coordinate a single ray once.
>
> **Proof.** The squared overlaps with product coordinate rays are pair values. Since $M_i\ge4$ and the two supports are disjoint, the prescribed condition detects $s$ uniquely in this chart. The choice of site origin cancels in each difference.
>
> **⟨2⟩2.** For a non-coordinate ray $Q$, let $P_y,P_{y_0}$ be coordinate projectors in its support and $F$ the product reference. With $B_i$ the full block dimension, the ratios
> $M_i B_i\operatorname{Tr}(P_y Q P_{y_0} F)$
> must exhaust the character table as $Q$ varies, using $y_0$ as origin.
>
> **Proof.** The product reference has constant entries $1/\sqrt{B_i}$ in the chosen coordinates. Multiplication gives the ket ratio at $y,y_0$, fixing every ray up to phase with ⟨2⟩1. Conversely those conditions reconstruct the target list. For a table without a quantum promise one also regenerates all other supplied readings from that list.
>
> **⟨2⟩QED.** The tests are finite on bounded incidence. Ideal pair and four-cycle values here are zero, one, uniform weights or signed reciprocals of bounded integers. Nearest-value rounding as in P04.5 ⟨1⟩6 has size-independent entry tolerance at bounded weights.

**⟨1⟩3.** Simultaneous local matches on the record settings are exactly the allowed bit changes, with the indicated lifts.

**Proof.** By P04.5 ⟨1⟩4, P04.6 ⟨1⟩3 and P04.8 ⟨1⟩1 each site map is $|x\rangle\mapsto c\lambda(x)|\alpha x+a\rangle$ where $\alpha$ either preserves or swaps the atoms, encoded by $g_j$. Every character has square one. On each tuple in $L_{i,s}$ the two repetitions of each coordinate make the variable phase exactly one. The residual scalar $c^4$ is common to both $s$ and every tuple there. Hence the tuple set moves to $L_{i,s+(Dg)_i}$ and the uniform vector moves to its counterpart up to a common scalar. The affine map permutes the other character rays and the outside coordinate rays. Private $0,\mathbf1$ remain fixed. Conversely any such site choices are allowed and the support test forces the bit equation. Thus the full fibre consists of all solutions of this equation with the shifts, characters and scalar lifts at each retained packet. Unused site frames extend independently. Doubling each of the two coordinates is what makes the positive vector itself covariant without variable phase.

**⟨1⟩4.** Every closed parity gives a genuine arithmetic comparison, and together they detect exactly the quotient claimed.

**Proof.** For $z$ with $D^\top z=0$ each site occurs an even number of times in the selected records.

> **⟨2⟩1.** Pair occurrences at each site arbitrarily. For one supported coordinate tuple per selected record, compare its two extracted atom displacements at each paired occurrence by identity if equal and transposition if distinct. Include the private bits by the same identity/transposition convention.
>
> **Proof.** A bijection of a two-element set fixing or swapping the pair is unique for the prescribed image of one atom. This bijection is a ring automorphism by P04.8 ⟨1⟩1. The automorphism groups of all two-atom rings have the unique identification sending identity to identity and transposition to transposition. The product bit is the sum of all the $t_j$ over selected records, plus the private bits, hence exactly $z^\top s$. This is independent of the chosen tuples, the pairing order and the matching of atom names. Inserting that product as the loop on an abstract two-atom fibre gives the orientation in P04.10 ⟨1⟩3–5.
>
> **⟨2⟩2.** A linear bit test descends exactly when its row annihilates $D$. All tests together separate the quotient.
>
> **Proof.** Substitution gives $z^\top(s+Dg)=z^\top s+(D^\top z)^\top g$ for all $g$. If $s'-s$ lies outside $\operatorname{im}D$, extend a basis of that image first by $s'-s$ and then to a full basis. The functional selecting that added vector distinguishes the two.
>
> **⟨2⟩QED.** Apply ⟨2⟩2 to each row of $R$. For $RD=0$ the equations $Rs=0$ define a union of orbits and the indicated quotient. If $RD\ne0$, even the zero solution has a gauge mate violating a check.

**⟨1⟩5.** The positive coherent lift realizes exactly the claimed CSS codes.

**Proof.** In binary computational coordinates put $X^x|s\rangle=|s+x\rangle$ and $Z^z|s\rangle=(-1)^{z^\top s}|s\rangle$. These commute precisely when $z^\top x=0$. Thus $RD=0$ is their commutation condition. The $+1$ eigenspace tests of the $Z$ rows require support in $\ker R$. Those of the $X$ columns require constant coefficients on every orbit of $\operatorname{im}D$. Their simultaneous solutions are exactly the span of normalized coset vectors. Conversely take any binary presentation by commuting pure $X$ and pure $Z$ rows, using the $X$ rows as columns of $D$ and the $Z$ rows as rows of $R$. The just-proved equivalence applies, including redundant and zero rows. The tensor isometry $U=\bigotimes_i U_i$ realizes those vectors in the supplied ports and is gauge covariant by ⟨1⟩3. Tracing a whole erased block commutes with the isometric embedding on surviving blocks since $U_i^\dagger U_i=1$. Conversely that embedding can be undone on its range and extended to a channel by any output on the orthogonal complement. Thus P04.16–17 substitution with $H=\operatorname{im}D$, $C=\ker R$ preserves both erasure bounds.

**⟨1⟩6.** The possible check signs are exactly those obtained by Pauli translations.

**Proof.** A binary vector $u$ of requested $X$-check signs must vanish on all relations in $\ker D$ since multiplying those checks gives identity. Thus $u\in\operatorname{im}D^\top$ by extending a linear functional from $\operatorname{im}D$ to all record coordinates. Similarly a requested $Z$-sign vector lies in $\operatorname{im}R$. Choose $D^\top a=u$ and $Rb$ the requested $Z$ signs. Conjugation by $Z^a X^b$ gives exactly those signs by ⟨1⟩5. The choices differ by a displacement preserving the corresponding code.

**⟨1⟩7.** The incidence maps and local bounds have the stated laws.

**Proof.** A triple $G,F,L$ with $FD=D'G$ and $R'F=LR$ sends an allowed record to an allowed one and gauge changes to gauge changes, so $[s]\mapsto[Fs]$ is defined. Closed tests pull back by $F^\top$ because $D^\top F^\top=G^\top(D')^\top$. Their evaluations coincide by transpose. Identities and composites follow from ordinary multiplication and reversed transpose multiplication. Incidence permutations act by relabelling the tensor factors, with common site-frame scalars as in ⟨1⟩3. Each record touches at most the row weight of $D$ sites with four copies each, plus the private convention. An $X$ check touches one column of $D$ and a $Z$ check one row of $R$. Bounded participation, including columns of $R$, gives bounded dimensions and finite-range generators on the combined incidence graph. No extra long-range edge was used.

**⟨1⟩QED.** Steps ⟨1⟩1–4 recognize exactly the local arithmetic records and their global comparisons. Steps ⟨1⟩5–7 give the coherent image, converse, map laws and bounds.

### Boundary and tests

- **Failure test.** A single unpaired incident atom can be flipped by its packet gauge, so a row with $RD\ne0$ does not give a closed law. Equalities of products taken in independently assigned charts would fail this test.
- **Composition test.** Multiplying two closed tests corresponds to summing their rows over $\mathbb F_2$. Common incidences cancel. Base extension of the two-atom descent to an even-degree field removes the sign by P04.10 ⟨1⟩3.
- **Open.** Every binary CSS presentation occurs because the incidence and flatness constraints are supplied. There is no selection here of a good family, a uniform phase, or a gap by the Boolean ring alone. The code-qubit preparation resource is separate from recognizing a single selected setting.
