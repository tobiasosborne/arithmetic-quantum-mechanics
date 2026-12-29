# Can the two universal wires be removed before a trace?

**P06.9 · v1 · Proposed.** GPT-6.3 Astra, 2026-12-29.
P06.motives@1 on arbitrary smooth proper geometrically connected
curves over finite fields. Covariant homological conventions.

## Splitting theorem

**Inputs.** Curves $C,D,E/k$ as above in
[P06.7](numerical.md#correspondence-theorem), 7182838. Use the
unshifted labels, rational or complex scalars, and the forward
$q$-power of [P06.8](frobenius.md#field-and-update-theorem), 84bdb19.
Use $\mathbf 1$ and $\mathbf L$ for the unit and shift one.
No rational point, genus, primitive projector or measured trace required
as input. Smoothness and connectedness after geometric extension give
geometric integrality, since regular local rings are domains (F).

**Output.** Canonical numerical images $C_0,C_1,C_2$ split the
wire. The first is $\mathbf 1$, the last is $\mathbf L$.
All degree-preserving correspondences are block diagonal for this
splitting. In the middle block the signed trace is minus the proposed
ordinary trace $\tau_C$, with
$$
  \tau_C(1)=2g_C,\qquad
  \tau_C(F_C^r)=1+q^r-\#C(k_r),\qquad
  F_C^\dagger F_C=q1 .
$$
Here $F_C$ now denotes the *middle* graph action. Its Hilbert realization
is still to be proved. For middle arrows $a,b:C_1\to D_1$ one has
$\tau_C(a^\dagger b)=-\deg(\bar a\cdot b)$ on $C\times D$.
The construction and formulas commute with finite base extension.

**Depends.** Local proposed P06.7 ⟨1⟩3–8 and P06.8 ⟨1⟩1–3, 5–9.
For the self-intersection use [P06.5](closing.md#closing-theorem),
500a657, and P06.6 at 8653fff. External
[D](sources.md#d--degrees-and-divisors-on-curves-and-their-products)
in the associated source register, [C](sources.md#c--local-resolutions-and-ranks)
at 500a657 and [F](sources.md#f--regular-local-rings-and-frobenius)
at 84bdb19.

**⟨1⟩1.** There is an unambiguous degree-one class $z_C$ for the
numerical zero-cycle tests, obtained without counting $C(k_r)$.

**Proof.** By D choose a projective chart system. A hyperplane not
containing $C$ cuts a finite divisor of positive length $h$ by
D, Lemmas 44.10 and 44.16. Use its quotient presentation with coefficient
$1/h$. The length is the dimension of this finite section algebra
over $k$, obtainable for instance from its Hilbert polynomial by
P06.5 ⟨1⟩5 and C, Varieties 33.3. This uses all scheme multiplicities
of the section, irrespective of where its points are rational. Two
degree-one classes on $C$ agree numerically because the only test
cycles of dimension one are multiples of $[C]$. Tensoring with
anything preserves their equality by P06.7 ⟨1⟩7.

**⟨1⟩2.** The following maps split the two universally generated
summands:
$$
  i_0^C:\mathbf 1\to C,\ z_C,\qquad
  r_0^C:C\to\mathbf 1,\ [C],\qquad
  i_2^C:\mathbf L\to C,\ [C],\qquad
  r_2^C:C\to\mathbf L,\ z_C .
$$

**Proof.** The support budgets are respectively $0,1,1,0$.
Each same-index composite $r_j^Ci_j^C$ integrates $z_C$, giving
one. The crossed composites vanish since both Hom spaces between
$\mathbf1$ and $\mathbf L$ have impossible cycle dimensions.
Thus $e_j^C=i_j^Cr_j^C$ are mutually annihilating idempotents.
Convolution gives $e_0^C=C\times z_C$ and $e_2^C=z_C\times C$.
Set $e_1^C=\Delta_C-e_0^C-e_2^C$. It is an idempotent orthogonal
in the algebraic sense to both others. Its transpose fixes it and
interchanges the other two. Take the three image objects in the
completion of P06.7.

**⟨1⟩3.** For every $a:C\to D$ in the unshifted category,
$ae_j^C=e_j^Da$ for $j=0,1,2$.

**Proof.** For each $j=0,2$ both $\operatorname{Hom}(\mathbf L^{j/2},C)$
and $\operatorname{Hom}(C,\mathbf L^{j/2})$ have dimension one
by integrality of $C$, numerical equivalence by degree on zero-cycles,
and step 2. The same holds for $D$. Put
$a_j=r_j^D a i_j^C\in R$, using $R$ for the scalar field.
Then $ai_j^C=i_j^Da_j$ and $r_j^D a=a_jr_j^C$, since composing
with the corresponding retraction or inclusion determines the
coefficient. Multiply by $r_j^C$ and $i_j^D$, respectively.
The claim for $j=1$ follows by subtraction. For composable
$b:D\to E$ the resulting coefficients are $b_ja_j$ and the
middle composite is $e_1^E b e_1^D a e_1^C=e_1^Eba e_1^C$.

**⟨1⟩4.** Write $U=C\times z_D,\ V=z_C\times D$. The two
coefficients of $a$ are $\deg(a\cdot V),\deg(a\cdot U)$
in order, and $a_1^{\rm mid}=a-a_0U-a_2V$ is represented by
divisors of bidegree zero.

**Proof.** Evaluate the retraction composites of step 3 by P06.7
⟨1⟩4. The first inserts $z_C$ and integrates on $D$, the second
inserts $z_D$ and integrates on $C$. In the intersection pairing
$U^2=V^2=0$ by pullback from a curve and $U\cdot V$ has degree
one by step 1. Thus the remainder has both tests zero. Over any finite
extension every geometric point of a factor defined there is another
degree-one class by step 1. By D, restriction of a line corresponding
to a divisor to either fibre has precisely that intersection degree.
All geometric points are defined over finite extensions. Conversely
vanishing on the two fibres implies both coefficients vanish. For
complex classes the same assertion means the complex span of rational
bidegree-zero classes, by subtracting the two coefficients separately
on each rational generator.

**⟨1⟩5.** The trace of the diagonal identity on the whole curve is
$2-2g_C$.

**Proof.** Evaluate the single identity vertex on the single closed
edge by P06.5. Both modules on $C\times C$ are the diagonal structure
sheaf. The diagonal is a regular divisor by C.

> **⟨2⟩1.** Its two Tor sheaves are $\mathcal O_C$ and
> $\Omega_{C/k}$, pushed onto the diagonal, in degrees zero and one.
>
> **Proof.** Tensor the resolution
> $\mathcal I_\Delta\hookrightarrow\mathcal O$ by
> $\mathcal O_\Delta$. The induced map is zero. Its source is
> $\mathcal I_\Delta/\mathcal I_\Delta^2$, the conormal identified
> by C with $\Omega_{C/k}$. The ideal is invertible.
>
> **⟨2⟩2.** The signed Euler difference is $2-2g_C$.
>
> **Proof.** C gives equality of the cohomology under the closed
> pushforward. By D the result is
> $\chi(\mathcal O_C)-\chi(\Omega_{C/k})=-\deg(\Omega_{C/k})$,
> equal to $2-2g_C$.
>
> **⟨2⟩QED.** The equality with the trace of the identity is
> P06.6 followed by P06.7 ⟨1⟩5.

**⟨1⟩6.** On the middle sector put $\tau_C=-t_{C_1}$. The
dimension trace and the claimed form on arrows follow.

**Proof.** Each universal idempotent has categorical trace one
by cyclicity and step 2. Subtract from step 5 to obtain
$t_C(e_1^C)=-2g_C$. The minus sign is the unique choice between
$\pm t$ allowing a positive dimension when $g_C>0$. By P06.7
⟨1⟩6, closing $a^\dagger b$ for two middle arrows gives
$\deg(\bar a\cdot b)$. The transpose in the closing cancels
the graph reversal. These computations identify the only candidate
trace with that convention. They do not prove its positivity.

**⟨1⟩7.** The normalized middle update satisfies the unitary equations
in the dagger category and gives the stated extension traces.

**Proof.** The full forward graph preserves the splittings by step 3.
Its images on $z_C$ and $[C]$ are respectively $z_C$ and
$q[C]$ by P06.8 ⟨1⟩5–6. P06.8 ⟨1⟩8 gives both transpose products
equal to $q$ times identity, and $e_1^C$ is self-adjoint. Compress
and divide the graph by the positive square root of $q$. In the
unscaled $r$-th trace remove $1$ and $q^r$ from P06.8 ⟨1⟩9
and reverse the sign by step 6. Extension preserves $z_C$ by
degree, hence all the projectors. P06.8 ⟨1⟩8 then yields the $s$-th
power rule before and after scaling.

**⟨1⟩QED.** Steps 1–4 produce natural projectors independently of
trace evaluation. Steps 5–7 give their categorical traces, the
candidate inner product and update laws.

## Boundary and tests

The reusable input to the next step consists of all bidegree-zero
divisor histories, with adjoint conjugate transpose and scalar tests
computed from the local relation calculus. Nonzero genus forces the
trace sign, while the actual Hilbert metric still needs a proof.
The genus in step 5 can itself be evaluated by the same projective
polynomial calculation on $\mathcal O_C$. This need not use the
Frobenius word.

**Diagnostics.** On a constant map the graph factors through the unit,
so the middle action is zero by step 2. Equating the entire motive with
its middle arrows would erase that map's nonzero universal component.
The swap of $e_0$ and $e_2$ under transpose is consistent with the
obstruction of P06.8 ⟨1⟩10. One cannot read these algebraic idempotents
as Hilbert orthogonal projections for that full-wire transpose.
