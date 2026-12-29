# Can the dual register be found without a tensor decomposition?

**P03.2 · proposed · Astra 6.3 · 2026-12-29 · v1.**
Object recovery for `P03.triple@1`, using [P03.1](cycles.md)
at `dee9d84`, steps 1–6, including character separation and all its
hypotheses. No programme import. The choices below specify a forward
model and a test. They are never additional data supplied to the inverse.

## Contract

**Inputs.** In the forward direction let $V,U$ be nonzero finite abelian
groups, $m:V\times V\to U$ symmetric and biadditive. Its image generates
$U$. For $W\le V^r$, write $m(W,V)$ for the subgroup of $U^r$ generated
by the vectors $(m(w_i,v))_i$ with $w\in W$ and $v\in V$. Assume
\[
  \tag{E} |m(W,V)|\ge |W|\quad\text{for every }W\le V^r.
\]
Use the **fixed** redundancy $r=3$ throughout the inverse. The argument
also works at any specified $r\ge3$. Define
\[
 B=V^r,\quad C=V^r,\quad E=B\oplus C,\quad H=U^{r\times r},
 \quad Z=\widehat H,\quad A=E\oplus Z.
\]
Let $q(x,y)=(m(x_i,y_j))_{ij}$ and $b(e,e')=q(e+e')-q(e)-q(e')$.
Use P03.1's three bases with phase $h(e,z)=z(q(e))$. In the inverse
direction start with the readings of P03.1. No input specifies $A$, $B$,
$C$, $Z$, $V$, $U$, $m$, or a decomposition of any register.

**Output.** Recover $Z$ as a characteristic subgroup of the measured
third difference. Recover $E$ as a quotient, $H$ as the dual of $Z$ and
$b:E\times E\to H$ intrinsically. In particular any passing realisation
with (E) yields these same groups and pairing. A test failure excludes
every such realisation. This part alone is necessary, with an exact
integration test in P03.3. All steps are finite with exact readings.

**Arrows and laws.** Under an affine match of P03.1 step 5, use the
linear part on $A$ and the induced restriction on $Z$ and quotient on $E$.
The map on $H$ is inverse pullback on duals times the sign of the role
swap. Conjugation contributes a further minus sign. These maps preserve
$b$ and respect products and identities. They are isomorphisms of
abelian groups. There is no chosen additive character and no division by
two or three.

## Why section multiplication passes

**⟨1⟩1.** Suppose $V$ is a finite additive subgroup of sections of an
invertible sheaf $L$ on a nonempty scheme, $V$ generates $L$ at every
stalk, $U$ is the additive span in sections of $L^2$ of the products,
and $m$ is multiplication of sections. Then (E) holds, even if the
scheme has embedded associated points or has mixed characteristic.

**Proof.** List the sections as $s_0,\ldots,s_l$ and set
$s(T)=\sum s_i T^i$.

> **⟨2⟩1.** In a commutative ring a polynomial with a unit coefficient
> kills no nonzero polynomial.
>
> **Proof.** Suppose $f g=0$ with $g\ne0$ of smallest possible degree.
> The top coefficient $a$ of $f$ kills the top coefficient of $g$,
> hence $ag$ has smaller degree and is killed by $f$. Minimality gives
> $ag=0$. Remove the top term of $f$. At each subsequent coefficient
> $a'$ the shortened polynomial kills $g$, and $a'g$ is still killed
> by the **original** $f$. Repeat down to the unit coefficient, a
> contradiction.
>
> **⟨2⟩2.** Multiplication by $s(T)$ injects $W[T]_{\le N}$ into
> $m(W,V)[T]_{\le N+l}$ for every integer $N\ge0$.
>
> **Proof.** Each convolution coefficient lies in the indicated subgroup
> by definition. In a trivialisation at any stalk at least one $s_i$
> is a unit by generation and locality. Apply ⟨2⟩1 separately in each
> component. A section whose germs are all zero is zero.
>
> **⟨2⟩3. QED.** Thus $|W|^{N+1}\le |m(W,V)|^{N+l+1}$. Take
> $(N+1)$st roots and then let $N$ grow. This proves (E).

## Isolation and proof of equivariance

**⟨1⟩2.** The model passes the P03.1 tests with $P$ intrinsically
distinguished.

**Proof.** It suffices to find one $F,G$ overlap of modulus larger than
$|A|^{-1/2}$. The unnormalised sum of $h$ equals
$|Z|\,|\{(x,y):q(x,y)=0\}|$ by P03.1 step 1. Both coordinate axes are
in this zero set, giving at least $|Z|(2|V|^r-1)>\sqrt{|A|}$.
Normalise by $|A|$. The third-difference assertion follows in step 3.

**⟨1⟩3.** In the displayed coordinates the third difference on
$a_i=(e_i,z_i)$ is
\[
 T_h(a_1,a_2,a_3)=
 z_1(b(e_2,e_3))\, z_2(b(e_1,e_3))\, z_3(b(e_1,e_2)).
\]

**Proof.** In expanding the alternating product on the difference cube,
terms that omit any one increment cancel in opposite faces. The terms
left assign the three increments bijectively to the three slots of the
additive evaluation $z((m(x_i,y_j))_{ij})$. Group the six terms by the
increment in the $z$ slot. This reasoning also applies in exponent two.

**⟨1⟩4.** Among subgroups $J\le A$ with $T_h(J,J,A)=1$ there is a
**unique largest by cardinality**, namely $Z$.

**Proof.** Step 3 gives the property for $Z$. Fix another such subgroup,
let $M$ be its projection to $E$ and $W_1,W_2$ the two projections of
$M$ to $V^r$. Write $D_M=\langle b(M,E)\rangle\le H$.

> **⟨2⟩1.** $|J\cap Z|\le |Z|/|D_M|$.
>
> **Proof.** Test an element of $J\cap Z$ against one of $J$ and a free
> third argument in step 3. It annihilates $D_M$. Such characters are
> those of $H/D_M$, counted by P03.1 step 1.
>
> **⟨2⟩2.** $|D_M|\ge\max(|W_1|,|W_2|)^r$.
>
> **Proof.** Test $b(M,E)$ first with a pure second argument on the
> column side, supported in column $j$. Every vector of $m(W_1,V)$
> occurs in the generated subgroup in column $j$ alone. The columns vary
> independently. This gives $|m(W_1,V)|^r$ as a lower bound. Testing
> pure row arguments gives $|m(W_2,V)|^r$. Apply (E).
>
> **⟨2⟩3.** If $M\ne0$ then $|J|<|Z|$.
>
> **Proof.** Put $w=\max(|W_1|,|W_2|)>1$. Then
> $|M|\le |W_1||W_2|\le w^2<w^r$. Multiply by the bound on
> $|J\cap Z|$ from ⟨2⟩1–2 and use the exact projection sequence.
>
> **⟨2⟩4. QED.** If $M=0$, $J$ is contained in $Z$. Together with
> ⟨2⟩3 this proves uniqueness.

**⟨1⟩5.** The pairing $b$ is recovered on $A/Z$ without a splitting.
Its radical is zero and its values generate $H$.

**Proof.** Use $(\bar a,\bar a')\mapsto(z\mapsto T_h(a,a',z))$.
Step 4 makes it well-defined. Step 3 and double duality identify it with
$b$. If some $v\ne0$ killed all of $V$ under $m$, its cyclic subgroup in
one coordinate would violate (E). Thus testing a nonzero row or column
against the opposite side detects it. Unit coordinate supports in opposite
sides give each matrix entry independently, and $m(V,V)$ generates $U$.

**⟨1⟩6.** This inverse commutes with the stated matches and conjugation.

**Proof.** P03.1 steps 4–5 identify the third differences via the linear
part up to inversion. The property in step 4 and its maximiser are
unchanged by inversion, so the restriction and quotient exist. Step 5's
formula transforms by inverse pullback along the restriction, times
the indicated sign. Signs multiply and the two group constructions are
functorial. This also handles two successive exchanges of $F,G$.

**⟨1⟩7. QED.** Steps 2–6 give the necessary finite tests, uniqueness and
the specified arrow laws. Step 1 supplies (E) directly for sections.

## Sharp boundary of this argument

**P03.2, auxiliary assertion.** At $r=2$ the strict maximisation can
fail for multiplication even on a finite local scheme.

**Inputs.** Take $V=U=R=k[t]/(t^2)$ with $k$ a finite field, $m$ its
product, $I=(t)$, and the same model with $r=2$.

**Output.** There is another subgroup of the same size as $Z$ satisfying
the same vanishing test.

**⟨1⟩1.** For $M=I^2_{\rm cart}\oplus I^2_{\rm cart}$, where the
superscript denotes two Cartesian copies, $b(M,M)=0$ and $D_M$ is the
group of matrices with entries in $I$.

**Proof.** Products of two elements of $I$ vanish. Testing individual
entries against the ring unit supplies each possible entry of $D_M$.

**⟨1⟩2.** $J=M\oplus D_M^\perp$ has the required vanishing.

**Proof.** In the formula of step 3 of the main proof two terms pair
a character in $D_M^\perp$ with a member of $D_M$. The remaining term
pairs against zero.

**⟨1⟩3. QED.** $|M|=|I|^4=|D_M|$, so the character count gives
$|J|=|Z|$ with $J\ne Z$. The lower bound argument at $r=2$ still gives
$|J'|\le|Z|$ for every competitor. This disproves uniqueness for this
test. It leaves other possible two-copy tests open.
