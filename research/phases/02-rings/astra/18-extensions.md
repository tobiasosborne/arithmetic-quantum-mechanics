# Can nonsplit thickenings be recovered together with all lifts?

**Proposed · P02.rings@1 · v1.** A kernel module alone does not carry
the additive and multiplicative extension data. The following finite
equations give the whole ambiguity, even when there is no additive
section. All ring objects in this note are finite, commutative and
unital.

## Results and proofs

### P02.30 · Full square-zero extension and lifting test

**Inputs.** An accepted surjection $p:E\to R$ with $M=\ker p$ and
$M^2=0$. No splitting is supplied. For a test of possible extension
data start instead with $R,M$ a decoded ring and module and two
functions $u,v:R\times R\to M$. Normalize a **set** section
$\sigma:R\to E$ by $\sigma(0)=0,\ \sigma(1)=1$ when computing
these functions from a device. For the zero base this means $E=0$,
as a unital square-zero ring is zero.

**Output.** The following tests give exactly the extensions in
coordinates $E=R\times M$ with installed zero and unit $(0,0),(1,0)$:
\[
 \begin{split}
 (a,m)+(b,n)&=(a+b,m+n+u(a,b)),\\
 (a,m)(b,n)&=(ab,an+bm+v(a,b)).
 \end{split}                                                       \tag{28}
\]
Require symmetry of $u,v$, and
$u(0,a)=v(0,a)=v(1,a)=0$ for every $a$.
For all $a,b,c$ require
\[
 \begin{split}
 u(a,b)+u(a+b,c)&=u(b,c)+u(a,b+c),\\
 c v(a,b)+v(ab,c)&=a v(b,c)+v(a,bc),\\
 a u(b,c)+v(a,b+c)&=v(a,b)+v(a,c)+u(ab,ac).
 \end{split}                                                       \tag{29}
\]
All maps to another extension $(S,N,u',v')$ covering a unital map
$f:R\to S$ are exactly
\[
  (a,m)\longmapsto(f(a),h(m)+d(a)),                                \tag{30}
\]
where $h:M\to N$ is additive $f$-semilinear, $d(0)=d(1)=0$, and
\[
 \begin{split}
 d(a+b)+h(u(a,b))&=d(a)+d(b)+u'(f(a),f(b)),\\
 d(ab)+h(v(a,b))&=f(a)d(b)+f(b)d(a)+v'(f(a),f(b)).
 \end{split}                                                       \tag{31}
\]
The composite correction is $h'd+d'f$. Changes of normalized set
sections and isomorphisms are included. For fixed $f,h$ the lift set
is empty or a torsor under $f$-derivations into $N$, with a computable
obstruction in a finite abelian cokernel. This gives both the lift
test and the full automorphism data.

**Depends.** Local P02.28 ⟨1⟩1 at bc61f5ab2280c9d9f91458e289ec60f84bc08729
for independence of multiplying a kernel element by any lift. That
step only uses surjectivity and the square-zero condition. P02.20
at c08d73ea2e942625f2ebfb550dfa932355661df2 gives the quotient tests.
No section of additive groups or of rings is a hypothesis.

**⟨1⟩1.** Every input device produces the data of (28).

**Proof.** Each element has a unique expression $\sigma(a)+m$.
Subtraction defines
$u(a,b)=\sigma(a)+\sigma(b)-\sigma(a+b)$ and
$v(a,b)=\sigma(a)\sigma(b)-\sigma(ab)$ in $M$. The normalized
section forces the stated zero values. Expanding operations gives
(28), since $mn=0$ and multiplication by a lift is independent by
P02.28 ⟨1⟩1.

**⟨1⟩2.** Equations (29) together with the other stated tests are
necessary and sufficient.

**Proof.** We compare coefficients in (28).

> **⟨2⟩1.** The additive group laws are precisely the additive
> conditions.
>
> **Proof.** The difference of the two second coordinates for the
> two associations of three terms is the difference of the two
> sides of the first line of (29). Symmetry and normalization
> give commutativity and zero. An inverse of $(a,m)$ is
> $(-a,-m-u(a,-a))$.
>
> **⟨2⟩2.** Multiplication is associative and unital exactly as
> specified, given symmetry and zero normalization.
>
> **Proof.** In a product of $(a,m),(b,n),(c,w)$ the terms in
> $m,n,w$ are $bc m+ac n+ab w$ on both sides. The remaining
> terms give the second line of (29). Multiplication by $(1,0)$
> tests $v(1,a)=0$. Symmetry gives commutativity.
>
> **⟨2⟩3.** Distributivity is the last line of (29).
>
> **Proof.** Compare $(a,m)((b,n)+(c,w))$ to the sum of the two
> products. The terms $an+aw+(b+c)m$ cancel. The remaining
> terms are the two displayed sides. Commutativity gives the
> other distributive identity.
>
> **⟨2⟩QED.** The projection onto $R$ is now a unital surjection.
> Its kernel has addition that of $M$ and square zero by (28).
> Conversely each comparison is forced by the corresponding ring law.

**⟨1⟩3.** Formula (30) with (31) gives exactly all maps of extensions.

**Proof.** A compatible arrow restricts to an additive $h$ on the
kernel. Multiplication by lifts gives semilinearity. The image of
$(a,0)$ must be $(f(a),d(a))$. Adding $(0,m)$ then forces (30).
Checking zero and one requires normalization of $d$. Substituting
(30) into (28), the module terms cancel exactly by additivity and
semilinearity. The remaining requirements are precisely (31).
Conversely these substitutions prove all ring identities for the map.
Composition yields the indicated correction by applying (30) twice.
The identity has $f,h$ identities and $d=0$. Such a map is an
isomorphism of diagrams precisely when $f,h$ are isomorphisms,
since (30) then has the inverse given by solving for each coordinate,
and a diagram inverse restricts to inverses on both coordinates.

**⟨1⟩4.** The remaining ambiguity and obstruction are explicit.

**Proof.** On the finite group of normalized functions $d:R\to N$
take the additive map with values
\[
   \big(d(a+b)-d(a)-d(b),\
        d(ab)-f(a)d(b)-f(b)d(a)\big)_{a,b}.
\]
The prescribed right side is
$(u'(fa,fb)-h(u(a,b)),\,v'(fa,fb)-h(v(a,b)))_{a,b}$,
where $fa$ here means $f(a)$. Its class modulo the image vanishes
exactly when (31) is solvable. The kernel consists of the additive
functions satisfying the indicated derivation law. Thus translation
by the kernel acts freely and transitively on any nonempty solution
set. In particular with $f,h$ identities these are exactly changes
of the coordinate identification over fixed base and kernel.
Replacing $\sigma$ by $\sigma+d$ directly adds
$d(a)+d(b)-d(a+b)$ to $u$ and
$a d(b)+b d(a)-d(ab)$ to $v$ by ⟨1⟩1. This agrees with (31)
after reversing the direction of the coordinate comparison.

**⟨1⟩QED.** Steps ⟨1⟩1–2 give the image and inverse. Steps ⟨1⟩3–4
classify the maps, obstructions, composition and gauge, even without
a splitting. For already split extensions $u=v=0$, recovering P02.28
when sections are preserved.

### P02.31 · Iteration over arbitrary nilpotent filtrations

**Inputs.** Any finite set of finite ring extensions $E\to E/I$ with
$I^n=0$, finite diagrams of prescribed maps on their reductions and
optional constraints on the maps on successive kernel modules.
A lift must carry each designated ideal into the corresponding one.
Allow unequal nilpotence exponents and impose any stated equations
between paths.

**Output.** The simultaneous lift groupoid is computed exactly by
iterating the tests P02.30 and the path equalities. In particular all
higher infinitesimal data and the failure to lift a point through any
stage are recoverable. The assertion includes mixed characteristic
and non-principal ideals. An obstruction for a chosen intermediate
lift need not obstruct all its alternatives.

**Depends.** P02.30 above for each square-zero step, P02.20 at the
above pin for all ideal powers, P02.11 at
0cfa29ae2bc6b47b0d5292ef0cb8222f98599954 for physical compatibility.

**⟨1⟩1.** The transition $E/I^{j+1}\to E/I^j$ for $j\ge1$ has
square-zero kernel with action factoring through $E/I$.

**Proof.** The kernel is $I^j/I^{j+1}$ and $2j\ge j+1$. Multiplication
by $I$ kills this quotient, proving both statements. Pad shorter
filtrations by identities after the vanishing stage.

**⟨1⟩2.** The iterative test is exhaustive in both directions.

**Proof.** A map preserving the ideal sends every $j$th power into the
corresponding power by sums of products. It therefore supplies a
compatible map on each quotient and passes each P02.30 test. Conversely
start with the prescribed reduction diagrams, retaining all alternatives.
For each next arrow choose every semilinear kernel map satisfying the
constraints, solve (31), use (30) for its actual map and test every
specified path equation at that level. Step ⟨1⟩1 and P02.30 ⟨1⟩3–4
give exactly all such maps. At the final level they are maps of
the original rings carrying the prescribed ideals into their targets,
as follows by compatibility with the first quotient. Their lower
levels are uniquely their induced reductions. Induction therefore
gives exactly all lifts.

**⟨1⟩3.** Gauge and composition commute with the test.

**Proof.** The formulas for composition in P02.30 apply at every
level. Restriction to powers commutes with composition by applying a
map to representatives. Retain all invertible families satisfying
the intertwining squares to obtain the lift groupoid. Changes of
intermediate section coordinates conjugate these arrows by
P02.30 ⟨1⟩4. If physical witnesses are required intersect the
corresponding frame constraints of P02.11 ⟨1⟩2.

**⟨1⟩QED.** Steps ⟨1⟩1–3 prove the claim. To test a point
$R\to E/I$ keep the source constant with ideal zero and apply the
same procedure.

## Sources

No extension classification or deformation theorem is imported.
The equations and their inverses are derived from the finite devices.

## Open scope

One finite nilpotent test does not impose a common exponent on an
inverse system. Compatibility of lifts over all resolutions is an
additional limit question.

## Diagnostics

The residue map $\mathbb Z/4\to\mathbb F_2$ has square-zero kernel
isomorphic as module to that of
$\mathbb F_2[\epsilon]/(\epsilon^2)\to\mathbb F_2$. With normalized
sections, $u(1,1)$ is nonzero for the former and zero for the latter.
There is no normalized correction on the two-element base.
Thus an extension with no unital section is actually detected by
P02.30 (31), even with identical kernel-module data.
