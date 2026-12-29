# Which ramification data actually occur in the tower?

**Proposed · P02.rings@1 · v1 · RingModel.quotients.** An arithmetic
automorphism can be compared on the whole tower. A group acting on
it, or a particular embedding into an extension, is additional
structure. The ring alone gives its automorphism group by taking
all compatible automorphisms.

## Results and proofs

### P02.36 · Degrees, digits and the ramification filtration

**Inputs.** Complete discrete valuation rings $O,O'$ satisfying the
image test P02.35 with fraction fields $K,K'$, maximal ideals
$\mathfrak m,\mathfrak m'$ and finite residues $k,k'$. For relative
data take an injective continuous local map $h:O\to O'$. For an
action take any group $G$ of compatible automorphisms of the
$O/\mathfrak m^n$, with the same group at all levels. It may be
specified as all compatible families, or as the subgroup fixing a
specified embedded base. Set $q=|k|$, $p=\operatorname{char} k$,
$f=[k:\mathbb F_p]$.

**Output.** The integer $a=v'(h(\pi))$ for any uniformizer $\pi$
and $b=[k':k]$ give
\[
                       [K':K]=a b,\qquad
                   |h(x)|_{K'}=|x|_K^{a b}.                        \tag{32a}
\]
In equal characteristic $O\simeq k[[\pi]]$ with a canonical coefficient
field and a freely chosen uniformizer. In mixed characteristic there
is a canonical continuous $\mathbb Z_p\to O$ and $O$ is finite free
of rank $ef$ over it with $e=v(p)$. The complete lower filtration
of the given action is read by
\[
      G_{-1}=G,\qquad
      G_i=\ker\big(G\to\operatorname{Aut}(O/\mathfrak m^{i+1})\big),
                                      \quad i\ge0.                \tag{33}
\]
The quotient of $G_{-1}$ by $G_0$ embeds into the residue automorphisms.
$G_0/G_1$ embeds into $k^\times$ and $G_i/G_{i+1}$ into $(k,+)$
for $i\ge1$. With the action faithful the intersection of the filtration
is trivial. For a finite group the usual change to upper numbering,
defined below, is thereby determined. No Galois extension is asserted
solely from a list of quotient rings.

**Depends.** Local P02.35 at d675b41d1192162305cdce177004b1980d602819
for orders, compatible uniformizers, completeness and local maps.
All local field assertions used in this proof are derived below or
in that note.

**⟨1⟩1.** There is a unique representative $[c]$ of each residue
$c\in k$ satisfying $[c]^q=[c]$.

**Proof.** Each residue satisfies $c^q=c$ because multiplication by
a nonzero $c$ permutes the $q-1$ nonzero elements, whose product
can be cancelled. If $x\equiv y\bmod\mathfrak m^n$ with $n\ge1$,
expanding $x^q$ about $y$ shows $x^q\equiv y^q\bmod\mathfrak m^{n+1}$.
The linear term contains $q\in\mathfrak m$ and every higher term has
at least two factors from $\mathfrak m^n$. Thus iterating $x\mapsto x^q$
on any lift gives a Cauchy sequence, with limit independent of the lift
and fixed by continuity. Iterating the same congruence proves uniqueness.
Every automorphism respecting the residue commutes with these choices.

**⟨1⟩2.** For a chosen $\pi$ the elements of $O$ have unique convergent
expansions $\sum_{n\ge0}[c_n]\pi^n$. In equal characteristic the
representatives form a coefficient field.

**Proof.** Extract the residue, subtract its representative and divide
the remainder by $\pi$. Repeat. Completeness and the valuation bound
on the tail give existence. Equality of two expansions gives equality
of the constant terms by reduction and then of the remaining terms
by division. Products of representatives are representatives by
the fixed-power identity. In characteristic $p$, the binomial theorem
gives $(x+y)^q=x^q+y^q$, so sums agree as well. This gives the power
series isomorphism by passage from finite sums and products to limits.

**⟨1⟩3.** Formula (32a) and the mixed-characteristic assertion hold.

**Proof.** We first prove the relative degree in arbitrary
characteristic.

> **⟨2⟩1.** The quotient $O'/h(\pi)O'$ has dimension $ab$ over $k$.
>
> **Proof.** The base action factors through $k$, and $h(\pi)$
> generates the $a$th power of the target maximal ideal by P02.35.
> Its successive layers are one-dimensional over $k'$ by P02.35
> ⟨1⟩1, and the residue action restricts along $k\to k'$.
> Adding their dimensions gives $ab$.
>
> **⟨2⟩2.** Any lifted basis from ⟨2⟩1 is an $O$-basis of $O'$.
>
> **Proof.** Express the residue modulo $h(\pi)$ in that basis,
> subtract a lifted combination and divide the difference by
> $h(\pi)$. Iterating yields coefficients convergent in $O$ and
> remainders tending to zero in $O'$ since $a>0$. This gives
> generation. In a nonzero relation divide out the least power of
> $\pi$ common to its coefficients, using cancellation in $O'$.
> Reduction would contradict basis independence in ⟨2⟩1.
>
> **⟨2⟩3.** The degree and modulus formulas follow.
>
> **Proof.** Inverting $\pi$ on the two sides in ⟨2⟩2 gives the
> two fraction fields, since a power of $h(\pi)$ clears any target
> denominator. The rank is unchanged. Also $|k'|=q^b$ and
> $v'(h(x))=a v(x)$ by P02.35 ⟨1⟩5. Substitution gives (32a).
>
> **⟨2⟩4.** In mixed characteristic the integer inclusion extends
> uniquely to an injective local continuous map $\mathbb Z_p\to O$.
>
> **Proof.** Use $\mathbb Z_p=\varprojlim_n\mathbb Z/p^n$, which
> satisfies P02.35 as the quotients have uniformizer $p$ and
> successive lengths $n$. An integer prime to $p$ maps to a unit
> by the residue test. Thus the valuation of its product with $p^m$
> is $em$. Compatible lifts of a $p$-adic integer are therefore
> Cauchy, with independent limit and the same scaling on every
> nonzero element by its first nonzero digit. Integer residues
> are dense, proving uniqueness.
>
> **⟨2⟩QED.** Apply ⟨2⟩2 to ⟨2⟩4 to obtain the asserted rank
> $ef$. The relative formula works without a separability hypothesis.

**⟨1⟩4.** The ramification groups and their graded embeddings are
recovered from the indicated finite actions.

**Proof.** A compatible family acts on the limit, and its inverse
is the compatible family of inverses. Conversely any continuous
automorphism preserves the maximal ideal and its powers. The lower
condition $v(\sigma(x)-x)\ge i+1$ for every $x\in O$ is precisely
(33) by surjectivity of projections. $G_0$ fixes all representatives
in ⟨1⟩1. By the expansion of ⟨1⟩2, an element of $G_0$ fixes the
whole quotient at depth $n$ exactly when it fixes $\pi$ modulo
$\mathfrak m^n$.

> **⟨2⟩1.** The map $\sigma\mapsto\overline{\sigma(\pi)/\pi}$ on
> $G_0$ is multiplicative with kernel $G_1$.
>
> **Proof.** Use $\sigma(\tau(\pi))/\pi=
> \sigma(\tau(\pi)/\pi)\,\sigma(\pi)/\pi$ and reduce. Residue
> action is trivial and kernel means equality modulo
> $\mathfrak m^2$ on the uniformizer.
>
> **⟨2⟩2.** For $i\ge1$, the map
> $\sigma\mapsto\overline{(\sigma(\pi)-\pi)/\pi^{i+1}}$
> on $G_i$ is additive on products with kernel $G_{i+1}$.
>
> **Proof.** Expand
> $\sigma\tau(\pi)-\pi=\sigma(\tau(\pi)-\pi)+\sigma(\pi)-\pi$.
> After division the first term reduces to the coefficient for
> $\tau$, because $\sigma$ acts trivially on residues and
> $\sigma(\pi)/\pi$ reduces to one by ⟨2⟩1. The kernel condition
> is equality on the uniformizer modulo $\mathfrak m^{i+2}$.
>
> **⟨2⟩QED.** These are the desired injections after quotienting.
> The action on residues already gives the first quotient. Fixing
> every quotient fixes every element of the limit.

**⟨1⟩5.** The filtration is independent of the parameter and gives
the stated upper numbering for finite $G$.

**Proof.** The kernels in (33) use intrinsic ideals. For $t>0$
put $G_t=G_{\lceil t\rceil}$ and define
$\varphi(t)=\int_0^t[G_0:G_s]^{-1}\,ds$, extending by identity
on $[-1,0]$. For finite $G$ this piecewise linear function has
positive slopes at least $1/|G_0|$ and hence has an inverse on
$[-1,\infty)$. The upper numbering in this convention is
$G^{u}=G_{\varphi^{-1}(u)}$, taking $G_t=G_0$ for $-1<t\le0$
and $G_{-1}=G$. All its parameters thus follow from (33).
No assertion of compatibility with abstract quotients of $G$ is
needed for this computation.

**⟨1⟩QED.** Steps ⟨1⟩1–5 give the digits, relative degree,
normalization and the entire action filtration.

### P02.37 · No finite prefix decides mixed characteristic

**Inputs.** Any prime $p$, any positive depth $N$ and any $e\ge N$.
Use tower comparisons of their finite quotient devices including all
transitions up to $N$, with no labelled elements.

**Output.** The same prefix occurs in equal characteristic and in
mixed characteristic of absolute ramification index $e$. Thus neither
the vanishing of $p$ nor a finite upper bound on a possibly larger
absolute ramification index follows from that prefix.

**Depends.** P02.35 at the above pin, P02.11 at
0cfa29ae2bc6b47b0d5292ef0cb8222f98599954 for functorial wire
comparison, with its weight conventions.

**⟨1⟩1.** The rings
$R_n=\mathbb Z[t]/(t^e-p,t^n)$ have principal maximal ideal $(t)$,
residue field $\mathbb F_p$ and length $n$.

**Proof.** In $\mathbb Z[t]/(t^e-p)$ the monic relation gives a
free additive basis $1,t,\ldots,t^{e-1}$ by polynomial division.
The ideal $(t^n)$ is additively spanned by $t^{n+j}$ for $0\le j<e$.
These are one per basis direction times
$p^{\lfloor(n+j)/e\rfloor}$. The sum of the exponents is $n$ by
division with remainder, giving order $p^n$. The ideal generated by
$t$ is nilpotent with field quotient $\mathbb F_p$, hence is the
unique maximal ideal. The first step of P02.35 gives length $n$.

**⟨1⟩2.** The two asserted limits share the entire finite prefix.

**Proof.** The maps are the evident truncations, meeting P02.35.
The coherent class of $t$ is a uniformizer there and $p=t^e$ has
exact order $e$ in the valuation, giving mixed characteristic.
At every $n\le N$ the ring is literally
$\mathbb F_p[t]/t^n$ by the two defining relations. The truncations
are the same as for the equal-characteristic power series ring, so
the realized diagrams and weights can use the same frames, by
P02.11 and P02.10.

**⟨1⟩QED.** Steps ⟨1⟩1–2 hold for arbitrary $N,e$ as stated.
The universal vanishing test of P02.35 cannot be replaced by any one
bounded prefix.

## Sources

The [proposal p. 10](../../../../proposal/programme/10.tex) at
5af2b6838e3e881f43197efa3c01919f4f002a71 requests ramification data.
The arithmetic normalizations here follow directly from the quotient
layers. This local proof does not import a global-field theorem.

## Open scope

One can compute (33) only for the action under consideration.
No physical generation of a global Galois group from the local rings
alone follows. The field embedding scale in (32a) is distinct from
the Hilbert space norm of a pullback on additive functions.

## Diagnostics

The mixed-characteristic family in P02.37 has identical finite wires
for arbitrarily long prefixes. Recovering a compatible infinite tower
and recovering finitely many truncations impose different hypotheses.
