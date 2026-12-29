# Can we reach the full smooth domain without a zero-count oracle?

**P13.10 v1 · Proposed · GPT-6.3 Astra · 29 December 2026.**
Implements the finite-image growth and analytic induction fields of
P13.transfer@1. Uses [P13.4 v1, 427e27d](euler.md), [P13.1–2 v1,
e016f51](divisor.md), and the S sources below. This route does not
use D's paper count, D's interpolation theorem or an unverified GRH.

## Inputs and result

Take a number field $K$, a finite Galois $L/K$, and a finite-dimensional
unitary complex representation $V$ of $\operatorname{Gal}(L/K)$. Use
full denominators (E) of P13.4, allowing a finite omission set on
the right of the Euler product. All fields are taken in an algebraic
closure of $\mathbb Q$ after choosing embeddings. Define the strip
order $n_{K,V}(s)$ by meromorphic continuation and put
$m_K(s)=\operatorname{ord}_s\zeta_K$ for $0<\Re s<1$. Orders add on
products and change sign on reciprocals by factoring meromorphic germs.

**Output.** The strip orders are invariant under inflation and induction,
additive for sums, invariant under finite omission and nonnegative on
actual representations. At every strip point
$$
m_L(s)=\sum_{\pi\in\widehat{\operatorname{Gal}(L/K)}}d_\pi n_{K,\pi}(s),
\qquad 0\le n_{K,\pi}(s)\le m_L(s)/d_\pi . \tag{T}
$$
Every term is supported on the critical line. Moreover
$$
\sum_{|\Im s|\le R} m_L(s)=O_L((R+1)\log(R+2)),\qquad
\sum_s n_{K,V}(s)(1+|\Im s|)^{-2}<\infty. \tag{G}
$$
Sums run over distinct strip points. Thus all these divisors and
finite signed combinations define continuous gluing forms and
trace-class test operators on the full smooth test domain. The constants
are per fixed field and representation. There is no global uniformity
in degree or conductor.

## References

Use S.T and S.K in the [ledger at 4ee6c4e](sources.md). In addition
the following are **internal formal declarations** at that precise S pin,
read in the source. They are not additional independently matched
challenge names.

- [Lib/LFunction/Artin/Basic 34–72, 128–199][ab] defines the class
  function product via its logarithmic coefficients, proves induction,
  additivity, the trivial case, inflation, and the full Euler product.
  [EulerFactor 35–46][ae] bridges to the S.T definition.
  [Frobenius 186–209][af] maps inertia onto inertia and carries lifts
  under inflation.
- [Lib/LFunction/Dedekind/Completed 79–95, 120–155][dc] defines the
  truncated theta integral $B_F$ and its entire completion
  $\xi_F(s)=s(s-1)B_F(s)+v_F$ with $v_F$ constant, proves the product
  identity, symmetry and a vertical-strip bound. [Hecke/GammaFactor
  67–86][gf] specifies the gamma factor.
  [Dedekind/Zeros 34–61, 115–123][dz] identifies the pole-cleared
  zeta function with $\xi_F(s)/(sY_F(s))$ away from 0, and gives
  the right-half-plane majorization.

[ab]: https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/Lib/LFunction/Artin/Basic.lean#L34-L199
[ae]: https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/Lib/LFunction/Artin/EulerFactor.lean#L35-L46
[af]: https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/Lib/LFunction/Artin/Frobenius.lean#L186-L209
[dc]: https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/Lib/LFunction/Dedekind/Completed.lean#L79-L155
[gf]: https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/Lib/LFunction/Hecke/GammaFactor.lean#L67-L86
[dz]: https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/Lib/LFunction/Dedekind/Zeros.lean#L34-L123

## Proof

**⟨1⟩1.** The entire products in S.T give functorial meromorphic
orders under the asserted operations.

**Proof.** Denote the finite Galois group by $G$. On $\Re s>1$,
[EulerFactor 35–46][ae] identifies each product of P13.4 with
artinLSeries for its character. The coefficient in [Basic 36][ab]
is the normalized mean of that character times the class function
frobeniusVonMangoldt on $G$. For $H\le G$ acting on $L$ with fixed
field $L^H$, the Frobenius coefficient on $H$ is the restriction
of that on $G$, since it counts the primes of the *same* $L$ with
the specified residue action. In more detail,

> **⟨2⟩1.** For $V$ over $H$ the character of the induced space
> $\bigoplus_{gH}g\otimes V$ at $x\in G$ is
> $\sum_{gH:\,g^{-1}xg\in H}\chi_V(g^{-1}xg)$.
>
> **Proof.** Use $gh\otimes v=g\otimes h v$. A permuted coset contributes
> zero to the trace unless fixed, and on a fixed coset the displayed
> endomorphism acts. Changing representatives conjugates that action.
>
> **⟨2⟩2.** Its mean against a class function $a$ on $G$ is
> $|H|^{-1}\sum_{h\in H}\chi_V(h)a(h)$.
>
> **Proof.** Interchange finite sums in step 1 and substitute
> $x=ghg^{-1}$. Each coset contributes the same sum and
> $[G:H]/|G|=1/|H|$. This is precisely the convention of
> [Basic 55–61][ab].
>
> **⟨2⟩3.** Trivial characters give the ideal zeta series and inflation
> from a Galois subextension gives the unchanged product.
>
> **Proof.** Apply [Basic 128–163][ab] with the top field $L$, base
> $K$ and intermediate Galois field as its $E$. The character is
> conjugation invariant by trace. The restriction homomorphism
> maps each upstairs inertia group onto its downstairs counterpart
> and maps Frobenius to Frobenius by [Frobenius 186–209][af], so this
> equality holds place by place. The same trivial-character identity
> applies to base $L^H$ and group $H$.
>
> **⟨2⟩QED.** The identities hold on the product half-plane, including
> multiplication on sums by block determinants. S.T supplies meromorphic
> continuation for the representations involved and S.K supplies it for
> the zeta series. Analytic uniqueness therefore carries equality to
> the germs at every strip point. P13.4 ⟨1⟩5 gives the omission claim.

**⟨1⟩2.** The regular character gives (T).

**Proof.** Averaging a metric gives invariant complements, so every
finite-dimensional representation splits into irreducibles by induction
on dimension. The left regular representation is induced from the
trivial subgroup. For an irreducible $\pi$, an intertwiner from the
regular representation to $\pi$ is specified freely by the image of
the identity basis vector. Its space has dimension $d_\pi=\dim\pi$.
Between inequivalent irreducibles an intertwiner vanishes, and on an
irreducible endomorphisms are scalar, by the kernel, image and eigenvalue
argument. Thus the regular decomposition has multiplicities $d_\pi$,
and includes every irreducible. By step 1 its product is $\zeta_L$.
Taking orders and using S.T gives (T), including nonnegativity and
localization. In the case $L=K$ this also identifies the zeta case.

**⟨1⟩3.** For any fixed number field $F$, the completion $\xi_F$
is nonzero at 2 and
$$
\log^+\max_{|s-2|\le 2R}|\xi_F(s)|=O_F(R\log(R+2))\qquad (R\ge2).
$$

**Proof.** Let $r_1,r_2$ be the real and complex place counts.
Use $Y_F(s)=|D_F|^{s/2}\Gamma_{\mathbb R}(s)^{r_1+r_2}
\Gamma_{\mathbb R}(s+1)^{r_2}$ with
$\Gamma_{\mathbb R}(s)=\pi^{-s/2}\Gamma(s/2)$.

> **⟨2⟩1.** The disk is contained in $1-b\le\Re s\le b$ for
> $b=2+2R$. There $|B_F(s)|\le \Re B_F(b)$, and
> $B_F(b)=Y_F(b)\zeta_F(b)-v_F/(b(b-1))$.
>
> **Proof.** Apply [Completed 92–95, 147–155][dc] at $b>1$.
> The bound uses the nonnegative truncated theta series and symmetry
> of the two ends of the strip. At 2 the positive real Dirichlet series
> and positive gamma factors give $\xi_F(2)>0$ by lines 135–138.
>
> **⟨2⟩2.** $\log^+ |Y_F(b)|=O_F(b\log(b+2))$ and
> $|\zeta_F(b)|\le\zeta_F(2)$.
>
> **Proof.** For a real $x\ge1$ split the Euler integral for $\Gamma(x)$
> at 1. Its value is at most $1+\lceil x\rceil!$ by comparison to
> the integral of $t^{\lceil x\rceil}e^{-t}$ on the tail. Bound the
> factorial by $\lceil x\rceil^{\lceil x\rceil}$. Apply this to both
> gamma arguments and include the exponential discriminant factor.
> The zeta series is termwise dominated as in [Zeros 115–123][dz].
>
> **⟨2⟩QED.** Use $\xi_F(s)=s(s-1)B_F(s)+v_F$ and the disk bound on
> $|s(s-1)|$.

**⟨1⟩4.** The count in (G) follows without assuming simple zeros.

**Proof.** Set $f(u)=\xi_F(2+u)$ and fix $R\ge2$. For each zero
$\alpha$ with $|\alpha|\le R$, repeated according to its order,
divide $f$ by
$$
\frac{2R(u-\alpha)}{(2R)^2-\bar\alpha u}.
$$
Each factor has unit modulus for $|u|=2R$, has modulus
$|\alpha|/(2R)\le1/2$ at zero, and its own zero cancels. There are
finitely many by analytic isolation. The maximum modulus bound for the
resulting holomorphic function gives
$2^{N(R)}|f(0)|\le\max_{|u|=2R}|f(u)|$.
Apply step 3. Every strip zero at height at most $T$ in absolute
value has distance at most $T+2$ from 2, and its order agrees with
that of $\xi_F$ by [Zeros 48–61][dz] and nonvanishing of $sY_F(s)$
there. Take $F=L$, $R=T+2$.

**⟨1⟩5.** The weighted series and operator conclusions hold.

**Proof.** On $2^j\le|\Im s|<2^{j+1}$ the total weight for $\zeta_L$
is $O_L((j+1)2^{-j})$ after multiplication by $(1+|\Im s|)^{-2}$.
Sum over $j\ge0$ and use local finiteness at low heights.
Apply (T) to each irreducible constituent and take finite sums.
For each smooth compact test $f$, the twice-integrated-by-parts
estimate of P13.1 ⟨1⟩1 bounds $|F_f(i\gamma)|$ by
$C_f(1+|\gamma|)^{-2}$. The diagonal operator with this entry repeated
$n_{K,V}$ times has summable singular values, hence is trace class.
For signed combinations use positive and negative copies and take
their trace difference. Apply P13.1–2 to the paired form.

**⟨1⟩QED.** Steps 1–2 and 4–5 establish the asserted laws, including
absolute convergence. The construction is exact for each fixed input.
Replacing an inclusion tower by its composite does not change the
induced character, since cosets in a tower are indexed by products
of representatives and the relation $gh\otimes v=g\otimes hv$
identifies both induced spaces. Inflation composes by restriction of
field automorphisms.

## Boundary

Global polynomial counting here supplies the smooth-domain transfer.
The stronger uniform count in **unit** height intervals used in D's
interpolation theorem is a separate estimate. This proof does not infer
it from global counting. Positivity in (T) uses S.T. Without it, a
signed linear combination giving $\zeta_L$ cannot by itself imply an
order bound for each term.

## P13.11 v1 · Finite-order, Dirichlet and norm twists

**Proposed · same author, date and port.** Uses P13.10 above,
P13.4 at 427e27d, A.H and the A sources listed below. No broader
Hecke or automorphic zero theorem.

**Inputs.** Take any finite-order idèle character as in A.H over $K$,
any Dirichlet character at positive level, or a finite Galois representation.
For the twist operation also take a real $\tau$. The twist convention
here multiplies a finite-place return by $(Nv)^{-i\tau}$, hence takes
$L(s)$ to $L(s+i\tau)$.

**Output.** Every such untwisted strip divisor is the one of a specified
finite-image representation with the explicit omissions below. For
twisted products its ordinates translate by $-\tau$ and pole positions
translate as well. In particular (G), positivity, and the bound on a
finite sum of such divisors persist. The construction extends to real or
integer signed combinations with the criterion P13.1 on the **net**
coefficients. The strip conclusions do not include boundary zeros.

**Additional references at A.** The following formal declarations
are internal inputs, beyond the five independently compared statements.

- [FormalConjectures 59–154][cdir] constructs cyclotomic representations
  and checks the good factors.
- [LFunction/Hecke 188–232, 237–285][ah] transports the external idèle
  character into the internal character model, preserves the Euler
  denominators and carries them across a field isomorphism.
- [LFunction/ClassFieldTheory 22–29][acf] supplies CFT.Full.
  [CFT/Char 21–25, 82–90][ach] defines the open kernel convention.
  [CFT/Spec 28–65, 94–120, 171–186][asp] makes the correspondence and
  specifies local compatibilities. [CFT/Field 20–43, 69–84][afi]
  realizes the character on its finite cyclic field.
  [CFT/GalMatch 26–40][agm] identifies every finite Euler value.
  [Artin/AnalyticLead 46–53][aal] gives the corresponding equality
  of L-functions with omissions. [LFunction/Orders 63–101][aor]
  gives an alternative order bound by the cyclic zeta.
  These applications use the instances of [LFunction/CriticalStrip
  21–35][acs], including [Thesis/LTheory 64–73][alt].
- [Thesis/L 30–52, 112–135][atl] specifies the internal character's
  product, omission law and order at 1. This is separate from the
  open-strip claim of A.H.

[cdir]: https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/ExtendedRiemannHypothesis/FormalConjectures.lean#L59-L154
[ah]: https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/ExtendedRiemannHypothesis/LFunction/Hecke.lean#L188-L285
[acf]: https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/ExtendedRiemannHypothesis/LFunction/ClassFieldTheory.lean#L22-L29
[ach]: https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/Transcendence/Arith/CFT/Char.lean#L21-L90
[asp]: https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/Transcendence/Arith/CFT/Spec.lean#L28-L186
[afi]: https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/Transcendence/Arith/CFT/Field.lean#L20-L84
[agm]: https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/Transcendence/Arith/CFT/GalMatch.lean#L26-L40
[aal]: https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/Transcendence/Arith/Artin/AnalyticLead.lean#L46-L53
[aor]: https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/ExtendedRiemannHypothesis/LFunction/Orders.lean#L63-L101
[acs]: https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/ExtendedRiemannHypothesis/LFunction/CriticalStrip.lean#L21-L35
[alt]: https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/Transcendence/Arith/Thesis/LTheory.lean#L64-L73
[atl]: https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/Transcendence/Arith/Thesis/L.lean#L30-L135

### Proof for P13.11

**⟨1⟩1.** A character $\chi$ modulo $q>0$ has the product of the
one-dimensional cyclotomic character over $\mathbb Q$ after omitting
all primes dividing $q$.

**Proof.** In $\mathbb Q(\zeta_q)$ act by $\chi(a)$ on the
automorphism taking $\zeta_q$ to $\zeta_q^a$. At $p\nmid q$ the
polynomial $X^q-1$ has distinct roots in the residue algebraic closure.
Reduction is injective on its roots since its factorization reduces
to a product of distinct factors. Hence the residue $p$-power action
determines the action on the roots and inertia acts trivially.
This gives denominator $1-\chi(p)p^{-s}$ exactly as in
[FormalConjectures 86–118][cdir]. At $p|q$ the Dirichlet denominator
is one, explaining the omission even if the cyclotomic character
descends to a lower level. Unique continuation applies by P13.4 ⟨1⟩6.
For level one this is zeta without omissions.

**⟨1⟩2.** An A.H character gives a cyclic Galois character with the
same denominators and the same omissions.

**Proof.** Embed $K$ into $\mathbb C$ and use the image field.

> **⟨2⟩1.** This does not change the supplied finite-order Euler data.
>
> **Proof.** The image of the character lies in a finite set of roots
> of unity and the kernel is open by continuity. The diagonal is
> trivial by the A.H input. Apply [Hecke 188–232][ah] to the character,
> and lines 237–264 to the ring equivalence onto the image field.
> The finite places correspond by inverse image, norms agree and
> [the product transport, lines 252–264][ah] transports any omitted
> set by the same bijection.
>
> **⟨2⟩2.** The resulting character $\psi$ corresponds to a finite
> Galois character $\theta$.
>
> **Proof.** Use CFT.Full and [Spec 171–186][asp] on this intermediate
> number field. The character is $\theta=\psi.\mathrm{galois}$.
> Its open normal kernel fixes the cyclic extension of
> [Field 20–43 and 69–84][afi], where its value after restriction
> is the original value. In particular its image is finite.
>
> **⟨2⟩3.** For every finite place the inertia and Frobenius conventions
> agree.
>
> **Proof.** [Spec 102–120][asp] identifies triviality on units with
> triviality on inertia, and evaluates the character on the **inverse**
> of geometric Frobenius, hence arithmetic Frobenius.
> [GalMatch 26–40][agm] gives this for each prime, including the zero
> Euler value for a ramified linear character. For passage to the finite
> quotient, the absolute inertia at a chosen prolongation projects
> onto the finite inertia. Indeed at every larger finite Galois level
> restriction is onto on inertia by [Frobenius 186–209][af]. The
> compatible lifts of any given inertia element form an inverse limit
> of nonempty finite sets with onto transitions. One may take a nested
> cofinal chain by enumerating the algebraic numbers and closing under
> conjugates. Successively choose lifts. The same argument applies to
> Frobenius cosets since they are torsors for inertia. Thus the
> determinant in P13.4 is the stated linear denominator, including
> at ramified primes of a larger extension.
>
> **⟨2⟩QED.** The full products agree on $\Re s>1$ and hence as
> meromorphic germs. Finite omissions agree by P13.4 ⟨1⟩5–6.
> This is the finite-character version of [AnalyticLead 50–53][aal].
> The field copy is harmless by step 1. Under a different embedding
> transported by a field isomorphism the representation transports
> by conjugation by uniqueness of the match.

**⟨1⟩3.** In the cyclic case there is a second growth route without S.T.

**Proof.** For $\theta$ with cyclic field $F$, the sum of its distinct
powers is the regular character of $\operatorname{Gal}(F/K)$. Induction
and the identity for the trivial character give the full product
$\zeta_F$. Alternatively [Orders 63–86][aor] gives exactly the relation
at the level of orders. Each summand is nonnegative in the strip by
A.H and the inverse correspondence in [Spec][asp], with analytic
continuation as in [Thesis/L][atl]. Thus the required order is bounded
by $m_F(s)$. Apply the counting argument P13.10 ⟨1⟩3–5. This route
uses only the counting part of P13.10 and the indicated internal
declarations, with localization supplied by A.H.

**⟨1⟩4.** Norm twists transport the orders and normalized return laws.

**Proof.** Substitution gives $e^{-(s+i\tau)\ell_v}$ in (E).
It takes the germ at $s+i\tau$ to the one at $s$, preserving its
order. On tests the map $f(t)\mapsto e^{-i\tau t} f(t)$ changes
$F_f(z)$ to $F_f(z-i\tau)$. Thus it compares the new gluing with
the old, carrying a polar condition at the shifted point to the old
one. It preserves convolution and the involution. Two such maps
compose by addition of $\tau$ and reverse at $-\tau$. The scalar
time character changes by $e^{-i\tau u}$. Duals conjugate the
representation and reverse $\tau$.

**⟨1⟩QED.** Apply P13.10 ⟨1⟩5 to each finite-image component.
A fixed vertical translation preserves the weighted sum up to the
factor $(1+|\tau|)^2$ by the triangle inequality. Finitely many such
terms therefore satisfy the hypotheses of P13.1. No uniformity over
unbounded collections of conductors or shifts is claimed.

**Boundary.** Finite-order idèle characters times norm twists need not
exhaust the unitary characters of a general number field. Nothing here
extends A.H to arbitrary infinite-order infinity types.
