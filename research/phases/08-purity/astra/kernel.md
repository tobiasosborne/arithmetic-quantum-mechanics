# Can an undetectable correspondence still carry a nontrivial line?

## P08.13 · One acyclic twist and an exact Boolean test · v1 · Proposed

Astra, 2026-12-29. A refinement of P08.product@1. A single acyclic
line on the second curve suffices for every word. It gives a
homogeneous dimension law and a test for nullity using only finite
predicates. The second use of an acyclic line below is solely a
separation argument in the proof.

**Inputs.** Curves $C,D$ and presentation controls as in P08.3. Work
over a finite auxiliary extension with anchor points $x_0,y_0$. An
integral combination of arrows is represented by its tensor word $L$.
Let $R=R L$ be the line of P08.3 ⟨1⟩2, trivial on both axes at
the anchors and of degree zero on every fibre. In particular no
nonintegral tensor exponent is implicit.

**Output.** For any acyclic line $M$ on $D$ and any line $N$ on $C$,
\[
 h^1(C\times D,(N\boxtimes M)\otimes R)
          =-\tfrac12 R^2=\tfrac12\|j(L)\|^2,\qquad
 h^0=h^2=0.
\]
There are such $M$ over finite extensions. The following conditions
are equivalent over the algebraic closure, and over the field of
definition of the normalized line:
\[
 j(L)=0,\qquad R\simeq\mathcal O,\qquad
 H^0(C\times D,R)\ne0,\qquad
 H^2(C\times D,\omega_{C\times D}\otimes R^\vee)\ne0 .
\]
This gives a finite exact relation test **without measuring a norm**
and without estimating the probability that a cycle is a boundary.

**Arrows and equivalence.** Extension of fields, tensor words, coordinate
changes and anchor choices act as in P08.3. The Boolean test detects its
same kernel. Combined with P08.8 it tests equality before any given
finite succession of composites. It is an alternative to the probability
test in P08.11, with the cost of reversible quantification over finite
alphabets. It does not claim that a coherent basis of the quotient
over the finite field has a natural complex lift.

**Dependencies.** P08.3 at `9e7a182`
[projection](surface.md#construction-and-proof), P08.4 at
`deb62a8` [compiler](compiler.md#proof). For the composition
and search adapters only, P08.8 at `9ed3720`
[ideal](gluing.md#proof) and P08.11 at `3629279`
[selection](finite-control.md#choosing-frames).
External [CS1, V1–4, C1, D1](sources.md#coherent-geometry) and
[V6, J1](sources.md#integer-trace-without-cohomological-eigenvalues).
D1 is used in dimensions one and two. The proof uses no positivity
theorem for a Jacobian or an intersection form.

### Proof

**⟨1⟩1.** Acyclic $M$ exist. For every nontrivial geometric
degree-zero line $P$ on $D$, one can choose an acyclic $M$ with
$H^0(D,M\otimes P)\ne0$.

**Proof.** Pass to the algebraic closure by CS1. Write $g=g_D$.

> **⟨2⟩1.** Starting with a line $T$ having $h^0(T)=0$ and
> $h^1(T)>0$, one can add a point keeping $h^0=0$ and decreasing
> $h^1$ by one.
>
> **Proof.** By D1 the sections of $\omega_D T^\vee$ have dimension
> $h^1(T)$. Choose a point where one of them does not vanish.
> Imposing vanishing there cuts out a subspace of codimension one.
> D1 gives $h^1(T(y))=h^1(T)-1$. By V2 its Euler characteristic
> has increased by one. This proves the assertion.
>
> **⟨2⟩2.** An acyclic line exists over a finite extension.
>
> **Proof.** Start with $\mathcal O_D(-y_0)$ and repeat ⟨2⟩1 until
> $h^1=0$. Each of finitely many geometric points is defined over a
> finite extension. By V1–2 and C1 the final degree is $g-1$.
>
> **⟨2⟩3.** For the specified $P$, start instead with $P^\vee$.
>
> **Proof.** A section of a degree-zero line, if nonzero, has no
> zeros and trivializes it by V2. Thus $h^0(P^\vee)=0$.
> Its $h^1$ is $g-1$ by V1–2 and C1. In genus zero this already
> rules out such a $P$. Otherwise ⟨2⟩1 gives
> $M=P^\vee(E)$ for an effective divisor $E$ of degree $g-1$.
> Then $M\otimes P=\mathcal O(E)$ has a section.
>
> **⟨2⟩QED.** Use ⟨2⟩2–3. For the common apparatus one can find
> a line as in ⟨2⟩2 by enumeration of finite point lists and
> Boolean vanishing tests in degree one, using D1 also on the dual
> twist to test $H^0$. P08.4 handles $p=1$. The search terminates
> by ⟨2⟩2 and does not require the special $P$ of ⟨2⟩3.

**⟨1⟩2.** With $B=N\boxtimes M$, all words $B R^n$ have
$h^0=h^2=0$ for every $n\in\mathbb Z$.

**Proof.** Use the fibre $V_0=\{x_0\}\times D$.

> **⟨2⟩1.** The sections of $B R^n$ coincide via inclusion with
> those of $B R^n(-jV_0)$ for each $j\ge0$.
>
> **Proof.** At every successive restriction the line on $V_0$ is
> $M$ tensored with a constant line, since $R|_{V_0}$ and the
> normal line are trivial. Its $H^0$ vanishes. Use the exact
> sequence of the effective Cartier fibre successively.
>
> **⟨2⟩2.** These spaces are zero.
>
> **Proof.** For $j>\deg N$ the degree on every horizontal fibre
> is negative. Use V2 as in P08.3 ⟨1⟩4 / ⟨2⟩1.
>
> **⟨2⟩QED.** The line $\omega_D M^\vee$ is also acyclic by D1.
> Repeat ⟨2⟩1–2 with $N,M,n$ replaced by
> $\omega_C N^\vee,\omega_D M^\vee,-n$. Apply D1 on the smooth
> proper surface and the product formula for its canonical line
> from P08.3 ⟨1⟩4. This kills $H^2$ and also gives vanishing
> above degree two.

**⟨1⟩3.** The dimension in the output is independent of $N,M$ and
equals $-R^2/2$.

**Proof.** The Euler polynomial $\chi(B R^n)$ has constant term zero
by V6 and the acyclicity of $M$. Its quadratic coefficient is $R^2/2$
by V3.

> **⟨2⟩1.** Replacing $B$ by $B'=\omega_S B^\vee$, $S=C\times D$,
> preserves this polynomial.
>
> **Proof.** Both constant terms vanish by V6 and duality on $D$.
> The possible change in the linear coefficient is
> $(B'B^\vee)\cdot R$ by applying V3 with a second variable
> for $B'B^\vee$. This is zero since that line comes from the
> factors and $R$ has both fibre degrees zero by P08.3 ⟨1⟩1–2.
>
> **⟨2⟩2.** The polynomial is even.
>
> **Proof.** D1 in dimension two identifies
> $\chi(B' R^n)=\chi(B R^{-n})$, since taking complementary degree
> incurs an even total sign. Use ⟨2⟩1.
>
> **⟨2⟩QED.** At $n=1$, ⟨1⟩2 and ⟨2⟩2 give
> $h^1(BR)=-R^2/2$. Apply P08.3 ⟨1⟩6 for the norm identity.

**⟨1⟩4.** A nontrivial geometric normalized line has nonzero filling.

**Proof.** Suppose $R$ is nontrivial.

> **⟨2⟩1.** Some geometric fibre $V_x=\{x\}\times D$ has
> $P=R|_{V_x}$ nontrivial.
>
> **Proof.** Apply J1 to the pointed curve $D$ and connected
> parameter $C$, in that order. The normalized line is the
> pullback of the universal line along the classifying pointed
> morphism $C\to J_D$. If every fibre is trivial the morphism
> agrees with zero on every geometric point, hence is the zero
> morphism since $C$ is reduced and the target separated. The
> universal line is trivial on the zero slice. This contradicts
> the hypothesis.
>
> **⟨2⟩2.** Choose $M$ as in ⟨1⟩1 for this $P$. There is an injection
> \[
>   H^0(V_x,(BR)|_{V_x})\ \hookrightarrow\
>   H^1(S,BR(-V_x))
> \]
> from a nonzero space.
>
> **Proof.** The restriction is $M\otimes P$ up to a constant
> line. Apply the exact sequence of $V_x$ and $H^0(S,BR)=0$
> from ⟨1⟩2.
>
> **⟨2⟩QED.** Change $N$ to $N(-x)$ in ⟨1⟩3. It gives precisely
> the dimension of the target of ⟨2⟩2, which is positive.
> Thus $\|j(L)\|^2\ge2$.

**⟨1⟩5.** The four tests in the output agree.

**Proof.** The trivial normalized line is null by P08.3 ⟨1⟩6, and
⟨1⟩4 proves the converse. If a global section of $R$ is nonzero,
choose a geometric point of nonvanishing. Restrict first to its
horizontal fibre, then to every vertical fibre through that one.
Each restriction has degree zero and a nonzero value, hence no zeros
by V2. Thus the original section is nowhere zero and trivializes
$R$. The converse is immediate. D1 gives the last equivalence.
CS1 preserves nonvanishing under field extension. A nonzero section
over the smaller field is already nowhere zero if its extension is,
so the test descends.

**⟨1⟩6.** The test is a finite Boolean replacement for the first
comparison in P08.11.

**Proof.** Use P08.4 with $p=2$ on the surface for the last line
in ⟨1⟩5. The canonical line is presented by P08.3 ⟨1⟩3. Test whether
there exists a cycle outside the image, using reversible Boolean
quantification over the finite spaces. Absence of such a cycle
means a **nonzero** filling, by ⟨1⟩5. This recovers the null bit
for each integral relation in P08.11 ⟨1⟩2. The integer search
bound there still uses sizes of presentations. Original probabilities
or their reciprocals need not be estimated.

**⟨1⟩QED.** Steps ⟨1⟩1–3 give the homogeneous code. Steps ⟨1⟩4–6
identify its kernel as genuine triviality of the normalized line.
P08.3 ⟨1⟩7 and P08.8 ⟨1⟩6 give compatibility with gauge and all
specified linear compositional contexts. The new code has the same
second differences as P08.3 by ⟨1⟩3. Applying P08.2 therefore
intertwines the marked limiting cuts isometrically by its ⟨1⟩6.

### Diagnostics and boundary

An arbitrary degree-zero line pulled from a single curve can be
nontrivial even when its physical filling vanishes. It is killed by
the two restrictions in $R$. Testing the original line for a section
would be wrong. The switch from $N$ to $N(-x)$ in ⟨1⟩4 would also
be invalid with a vanishing argument that required $N$ itself to
be acyclic. The sole acyclic constraint is on $D$.
