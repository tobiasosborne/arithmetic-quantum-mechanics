# Which one-slot modes survive on a curve?

P07.12 · v1 · 2026-12-29 · GPT-6.3 Astra · **Proposed**.
The smooth proper curve application of `P07.site@1`. The diagram of
pointed refinements is still an input. Torsors and Kummer theory below
certify the cohomology and give explicit representatives. They do not
specify the differential, dimensions or update.

## Record

Let $C_0/\mathbb F_q$ be any smooth projective geometrically connected
curve, $C$ its geometric base change to $K$, $V=C(C;C)$ the rational
complex of [P07.6](site.md#construction), `a766a6a`, and $\pi$ the
base-changed $q$-power morphism of $C_0$. Use $F=\pi^*$, $k=\mathbb Q_\ell$
for $\ell\nmid q$. Write $g=\dim_K H^1(C,\mathcal O_C)$ for the genus,
used only in the verification. Set
\[
 R(1)=\lim_m\mu_{\ell^m}(K),\qquad
 k(-1)=\operatorname{Hom}_{\mathbb Z_\ell}(R(1),k).
\]
The transition on roots of unity is the $\ell$th power. The one-dimensional
line $k(-1)$ will carry update $q$. The symbol $P_C$ below denotes the
**middle** survivor, different from the full positive-cut primitive space
of P07.2.

A torsor for a sheaf $A$ of abelian groups is locally a copy of $A$ acting
freely and transitively on its local lifts. There is no distinguished
zero lift. The comparison may use auxiliary sheaves of abelian groups,
with the same $T,\eta,Q$ as in P07.6. For finite constant coefficients it
reads entirely in terms of local lifts, refinements and their differences.
No torsor or bundle is selected by a measured character.

**Arrows and equivalence.** Retain pullbacks and the spans of P07.7,
including their composites, on cochains. Use changes of trivialization,
representative and geometric presentation only through the specified
equivalences. Specialize the outgoing legs to finite locally free maps for
the norm dictionary. There is no Hilbert structure in this statement.
An extension by $s$ uses the same $C$ and $\pi^s$.

## P07.12 · Curve modes from the pointed complex

**Inputs.** The above data, with no Picard group, rational point, genus
or eigenvalue supplied to the construction. The elementary Kummer witnesses
use additional coefficient sheaves solely on the verification side.

**Output.** The full charge-one cohomology with its update is
\[
 \begin{array}{c|c|c}
 i&H^i(V)&F\\ \hline
 0&k&1\\
 1&P_C&\pi^*\\
 2&k(-1)&q\\
 \text{other}&0&0 .
 \end{array}
\]
Here $P_C$ is the space of degree-one closed comparison tables modulo
boundaries. It identifies with
\[
 \operatorname{Hom}_{\mathbb Z_\ell}
 \left(R(1),\lim_m \operatorname{Pic}^0(C)[\ell^m]\right)
 \otimes_{\mathbb Z_\ell} k
\]
with transition multiplication by $\ell$ on the target and pullback of
bundles by $\pi$. Its dimension is $2g$. No eigenspace or cyclic quotient
is taken. Torsor lifts give representatives for all the finite middle
classes. A compatible family of Kummer boundaries gives the other even
mode without a rational base point. Finite locally free transfer on the
middle sector corresponds to the norm on line bundles.

**Dependencies.** P07.6 `a766a6a`
[resolution](site.md#p076--incidence-resolution) ⟨1⟩1–7,
P07.7 `a766a6a` [transfers](transfers.md#p077--weighted-transfer-and-composition)
⟨1⟩1–6, P07.8 `80997e7` [curve hypothesis](quotient.md#p078--strict-descent-with-the-stabilizer-retained)
⟨1⟩5 / ⟨2⟩1. E1–E4, E6–E7 at `847f0a0` and
[E8](sources.md#e8--local-lifts-and-kummer-comparison) in the accompanying
source record. We spell out the identification rather than substituting a
prescribed middle module.

**⟨1⟩1.** At finite level $H^0$ is the constant line, with identity update.

**Proof.** By P07.6 ⟨1⟩2 / ⟨2⟩4, the kernel of the first insertion
difference consists of the global sections of the initial sheaf.
A locally constant function on the connected curve is constant.
Pullback preserves its value. This passes to the limit by P07.6 ⟨1⟩6.

**⟨1⟩2.** For an abelian sheaf $A$ the degree-one classes of its table
resolution have an explicit torsor dictionary.

**Proof.** P07.6 ⟨1⟩2 and 5 give an exact sheaf resolution and compute
abelian cohomology for these tables. Those two arguments use only
exact stalks and products, including for nonconstant $A$.

> **⟨2⟩1.** A torsor $\mathcal T$ gives a well-defined class.
>
> **Proof.** Choose any lift $s_x\in\mathcal T_x$ at each marked
> geometric point. For a local torsor section $t$ define the table
> $s-t$ by subtracting its germ from that lift. Put
> $z=Q(s-t)$ locally. Another $t$ differs by an actual section of
> $A$, which $Q$ kills in degree zero. Hence the local answers glue
> to a cycle by $Q^2=0$. Changing $s$ changes it by the boundary of
> a global table. This is the E8 convention: in the extension made
> from formal torsor lifts modulo their translation differences, $s$
> lifts the constant one as a table. Its differential is $Q(s-t)$
> since the local section $t$ has zero differential.
>
> **⟨2⟩2.** A cycle $z$ gives a torsor $\mathcal T_z$ of tables $v$
> satisfying $Qv=-z$ locally.
>
> **Proof.** Local existence is exactness of the sheaf resolution at
> $T^2 A$. The differences are sections of $A$, again by exactness,
> giving the simply transitive action. A change $z\mapsto z+Qw$
> identifies the torsors by $v\mapsto v-w$.
>
> **⟨2⟩3.** The two assignments are inverse and natural for pullback.
>
> **Proof.** A local $t$ for the original torsor gives $v=t-s$ in
> $\mathcal T_z$, respecting translations and giving a local and hence
> global isomorphism of torsors. Conversely, for $\mathcal T_z$ take
> at $x$ the germ of any $v$ and subtract the image of its evaluated
> value $v(x)\in A_x$ under the unit $A_x\to(T A)_x$. This gives a
> well-defined lift $s_x$ independent of $v$, since the germ of a
> section of $A$ is recovered from that value. Now $s-v=-v$ as a
> table of differences on every such neighbourhood, so ⟨2⟩1 returns
> $-Qv=z$. Pullback of chosen lifts gives the same germ formulas by
> P07.6 ⟨1⟩7, and other choices give the same class by ⟨2⟩1.
>
> **⟨2⟩QED.**
>
> **Proof.** Steps ⟨2⟩1–3 give the dictionary. Addition of torsor
> classes is addition of translation differences, as seen by using
> pairs of lifts modulo opposite translations in the two torsors.

**⟨1⟩3.** At $N=\ell^m$ the middle group with coefficients $\mu_N$
is $\operatorname{Pic}^0(C)[N]$. The transition is multiplication by
$\ell$ and its inverse limit is free of rank $2g$.

**Proof.** The geometric curve is irreducible by P07.8 ⟨1⟩5 / ⟨2⟩1.
Use E6, Chapter 59, Lemma 69.1, and E8 for the following details.

> **⟨2⟩1.** The finite identification is induced by extension of the
> translation coefficients from $\mu_N$ to $\mathbb G_m$.
>
> **Proof.** By E8 the $N$th power on $\mathbb G_m$ is étale-locally
> surjective since $N$ is invertible. The global units are $K^\times$
> and the power map on them is onto, as in E6, Lemma 69.1. The Kummer
> sequence therefore identifies $H^1(C,\mu_N)$ with the kernel of $N$
> on the Picard group under the generator-torsor identification of E8
> and ⟨1⟩2. The degree of any torsion bundle is zero.
>
> **⟨2⟩2.** The transition is onto with the indicated ranks.
>
> **Proof.** In the square from the $\ell N$ to the $N$ Kummer
> sequence take the $\ell$th power on the first multiplicative group
> and the identity on the second. It restricts to the indicated
> power on roots and gives multiplication by $\ell$ on the classes in
> ⟨2⟩1. E6 identifies each finite group noncanonically with
> $(\mathbb Z/N)^{2g}$. The kernel of the transition has size
> $\ell^{2g}$, being exactly the $\ell$-torsion. The image therefore
> has size $N^{2g}$ and is the whole target.
>
> **⟨2⟩3.** Bases lift through the tower.
>
> **Proof.** The kernel of a transition is the last $\ell$-power
> multiple of the larger group by its free-module type. Hence lifts of
> a basis are a basis modulo $\ell$, and form a basis upstairs by the
> unit determinant test over $\mathbb Z/\ell^{m+1}$. A compatible choice
> exhibits the inverse limit as free of the stated rank.
>
> **⟨2⟩QED.**
>
> **Proof.** Steps ⟨2⟩1–3 provide the claimed system. The bases in
> ⟨2⟩3 prove its rank and are absent from the construction.

**⟨1⟩4.** In degree two the Kummer coboundary of a degree-one bundle
is a compatible generator for $\mu_{\ell^m}$, with pullback weight $q$.

**Proof.** Construct the representatives before evaluating their weight.

> **⟨2⟩1.** There is such a bundle over the geometric field without a
> chosen rational point over the original field.
>
> **Proof.** A nonempty finite type curve over an algebraically closed
> field has a closed point of residue field $K$. Its degree-one divisor
> defines a bundle. Equivalently use surjectivity of the degree map in
> E6, Chapter 59, §69 immediately before Lemma 69.1. All such bundles
> have the same Kummer class by that lemma, which identifies the
> cokernel on the Picard group by degree modulo $N$.
>
> **⟨2⟩2.** These generators have compatible actual representatives.
>
> **Proof.** Use ⟨1⟩2 on the generator torsor of the bundle to obtain
> a multiplicative degree-one cycle $z$. Choose $w_0=z$, then tables
> $w_{m+1}$ with $w_{m+1}^{\ell}=w_m$. The powers are surjective on
> these degree-one tables by E8 and exactness of $\Gamma T^2$ in
> P07.6 ⟨1⟩2 / ⟨2⟩1. In multiplicative notation $Q$ uses inverses
> for negative signs. Then $Qw_m$ is a cycle in $T^3\mu_{\ell^m}$
> since $(Qw_m)^{\ell^m}=Qz=1$. These cycles reduce to one another.
> They realize the Kummer connecting classes by lifting and taking
> the differential. A different lift changes a finite class by a
> boundary, and the adic class is unique by P07.6 ⟨1⟩6.
>
> **⟨2⟩3.** The update multiplies these classes by $q$.
>
> **Proof.** On the geometric function field $L=K(C)$ the image of
> $\pi^*$ is $L^q$, since the morphism raises the finite-field model
> functions to the $q$th power and $K$ is perfect. For nonconstant $t$
> the extension $L/K(t)$ is finite because $L$ is finitely generated
> of transcendence degree one. Raising to the $q$th power preserves
> this degree over $K(t^q)$. The powers $1,t,\ldots,t^{q-1}$ are a
> basis over $K(t^q)$ in $K(t)$ by separating polynomial exponents
> modulo $q$. The tower law gives $[L:L^q]=q$. Thus $\pi$ has degree
> $q$, and E6, Lemma 69.2, gives the assertion for every $N$.
>
> **⟨2⟩QED.**
>
> **Proof.** E6 makes the class of ⟨2⟩1 a generator, ⟨2⟩2 realizes
> the tower, and ⟨2⟩3 computes its action.

**⟨1⟩5.** The constant-coefficient answer is the asserted table in
degrees zero through two and vanishes elsewhere.

**Proof.** Over $K$ the sheaf $\mu_{\ell^m}$ is constant with fibre a
free rank-one $\Lambda_m$-module. Each primitive root lifts to a
primitive root one level higher, since an $\ell$th root of one of
order $\ell^m$ has order $\ell^{m+1}$. Tensoring table cochains with
this rank-one module gives the root-coefficient cochains by entrywise
multiplication, as is checked by choosing one basis and then observing
the map itself is canonical. The pullback $\pi^*$ fixes these constant
coefficients because $\pi$ is a $K$-morphism. Untwist by taking Hom
from that line at each level, then take the inverse limit and invert
$\ell$ as in P07.6 ⟨1⟩6. Compatible bases show this is exactly Hom
from $R(1)$ followed by inversion, independent of the choices.
Apply ⟨1⟩1, 3 and 4 and the higher vanishing of E6. Thus degree one
is odd under the derived crossing and both constant and top lines are
even. Iterating $\pi$ gives the respective powers without any spectral
choice.

**⟨1⟩6.** A finite locally free transfer on $\mu_N$ is compatible with
the norm on the induced bundle classes.

**Proof.** For $b:Z\to Y$ finite locally free, the map
$b_*\mathbb G_m\to\mathbb G_m$ taking a unit to the determinant of its
multiplication on the finite locally free algebra is multiplicative,
independent of basis and commutes with base change. On a geometric
local fibre factor a root of unity is constant, since its polynomial
has distinct roots and the factor is local. Its determinant is that
root raised to the dimension of the factor. Thus on $\mu_N$ the map
is exactly the weighted transfer of P07.7 ⟨1⟩6 in multiplicative
notation. The square with the inclusion into $\mathbb G_m$ commutes.
The reindexing P07.7 ⟨1⟩2 applies to these abelian sheaves, so on their
torsors the induced map takes transition units to their determinants.
Indeed a bundle on $Z$ is trivial on the preimage of a neighbourhood
of each base point: over its finite semilocal algebra a generator may
be chosen modulo all maximal ideals at once by the Chinese remainder
theorem, and it generates upon localization at each by the local
basis test. Such a generator and its inverse extend to a neighbourhood
by clearing denominators in finite presentations. The corresponding
transition determinants are the transition units of
$\det b_*\mathcal L\otimes(\det b_*\mathcal O_Z)^{-1}$ by comparing
with the local free reference module. This is the norm. Composition
and pullback on the torsion classes therefore agree with the span maps
by P07.7 ⟨1⟩4–5. The calculation does not require $Z$ to be smooth.

**⟨1⟩QED.**

**Proof.** Steps ⟨1⟩1–5 give the generators, full middle module, actions
and vanishing. Step ⟨1⟩6 identifies the finite transfer maps on the
Kummer comparison. The scalar extension and update powers retain the
same diagrams by P07.6–7.

## Diagnostics and limits

* The construction does not use a name for one of the $2g$ coordinates.
  For $g=0$ the finite middle torsion groups vanish. For $g>0$ the
  whole inverse system survives even if distinct eigenvalues coalesce
  under extension. Two successive extensions act on the top class by
  $q^{st}$, not by multiplying the two separate one-step weights.
* Using the bare number of geometric lifts for an inseparable outgoing
  leg would disagree with its norm on constants. The determinant in
  ⟨1⟩6 supplies the missing local lengths.
* No choice of a complex realization or a compatible positive metric
  follows. The transfer dictionary concerns the finite legs and the
  indicated line-bundle classes. It makes no claim of a physical
  realization of all Jacobian intertwiners.
