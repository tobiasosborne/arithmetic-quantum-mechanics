# Can normalized spherical fusion be read off from local modifications?

## P11.13 · Linear lattice transform v1 · Proposed

GPT-6.3 Astra, 2026-12-29. A local construction for
`P11.reciprocity@1`, valid at every nonarchimedean place of either
kind of global field. **Depends** on P11.10 at `297a524`,
[modifications.md](modifications.md) ⟨1⟩5–8 for the Hilbert and
success clauses. The algebra calculation below is direct.

**Inputs.** Let $O$ be a complete discrete valuation ring with
uniformizer $\pi$, fraction field $L$, residue field of size $Q$ and
valuation $\operatorname{ord}(\pi)=1$. Work in any finite rank $n\ge1$.
Take actual free $O$-lattices in $L^n$, with incidence and intersection
tests, refinement of their residue flags, and composition by summing
over intermediate lattices. Use pullback on functions, so the input
of a count at $M$ consists of functions evaluated on its modifications.
Use coefficients in an algebraically closed characteristic-zero field
with fixed $\sqrt Q$ (positive in the complex norm calculation).
Put $K=GL_n(O)$ and give it volume one. Use the full homogeneous lattice
space before passing to any global quotient.

For decreasing integer vectors $\lambda$ write $T_\lambda$ for the
count at relative position $\operatorname{diag}(\pi^{\lambda_i})$.
Write $T_j$ for $\lambda=(1^j,0^{n-j})$, $0\le j\le n$. Equivalently
$T_j$ counts lattices between $\pi M$ and $M$ of colength $j$ in $M$.
This latter specification uses no coordinates. Put $D=T_n$.
Only the orientation of containment, $Q$, incidence data and the
coherent counts are used, with no spectral inputs.

**Output.** The count algebra is isomorphic by its normalized flag
transform to
\[
  k[z_1^{\pm1},\ldots,z_n^{\pm1}]^{S_n},
 \qquad
 A_j=Q^{-j(n-j)/2}T_j\longmapsto e_j(z),\qquad
 D^{-1}\longmapsto(z_1\cdots z_n)^{-1}.
\]
All positions are reconstructed by a triangular finite calculation.
Changing the initial flag or uniformizer leaves the transform unchanged.
In the complex realization the involution conjugates coefficients and
sends $z_i$ to $z_i^{-1}$. These are the normalized classical Satake
coordinates defined by upper-triangular constant term with volume one
on integral unipotents. The normalization is derived here.

### Proof

**⟨1⟩1.** The $T_\lambda$ are a basis and $D$ is invertible.

**Proof.** Transitivity identifies the lattice set with $GL_n(L)/K$.
For a matrix between two lattices clear denominators by a scalar.
Choose an entry of least valuation, move it to the first position and
use integral elementary row and column operations to eliminate the
rest of its row and column. Every remaining entry is still divisible
by the pivot. Continue and remove unit factors. After undoing the
scalar and sorting, the diagonal exponents are unique because the
minimum valuation of a nonzero $a$-minor is the sum of the $a$
smallest exponents, invariant under either integral invertible change
by the minor expansion. These disjoint orbits give independent rows
at the base lattice. $D$ sends $M$ to $\pi M$ with one choice, reversed
by $\pi^{-1}$.

**⟨1⟩2.** The counts form a commutative algebra.

**Proof.** Double cosets are compact and open, and position counts are
their convolution action by P11.10 with $\Delta=1$. Here an explicit
two-sided Haar density is a constant times
$|\det g|^{-n}\prod_{ij}dg_{ij}$ on invertible matrices with additive
coordinate measure giving $O$ volume one: on columns or rows an
invertible linear change scales by its determinant norm, by elementary
operations and the index of multiplication by $\pi$. Transpose preserves
this density. Pullback by transpose reverses convolution, by substituting
$(ab)^t=b^t a^t$ and using invariance. By ⟨1⟩1 transpose preserves each
position. Thus every product equals its reverse. The same finite integer
structure constants apply over $k$.

**⟨1⟩3.** $T_1,\ldots,T_n,D^{-1}$ generate by triangular elimination.

**Proof.** Translate by a power of $D$ to make $\lambda_n=0$. Let
$h_b=\#\{i:\lambda_i\ge b\}$ for $1\le b\le\lambda_1$.

> **⟨2⟩1.** In $\prod_b T_{h_b}$ a final type $\mu$ is nonnegative,
> has $|\mu|=|\lambda|$ (sum of entries), and satisfies
> $\sum_{i\le j}\mu_i\le\sum_{i\le j}\lambda_i$ for each $j$.
>
> **Proof.** The chain gives an integral product, with additive
> determinant valuation. Expand a minor of size $n-j$ of this product
> through the successive matrices. Every term has valuation at least
> the sum of the minimum valuations for the factors, which is the sum
> of the smallest $n-j$ entries of $\lambda$ by the aligned column
> shapes. Use ⟨1⟩1 and subtract from the equal totals.
>
> **⟨2⟩2.** Type $\lambda$ has strictly positive coefficient.
>
> **Proof.** Use the indicated diagonal matrices themselves as the
> successive steps. Their product has the stated exponents.
>
> **⟨2⟩QED.** For a fixed nonnegative total there are finitely many
> partitions of length at most $n$. Eliminate smaller types in dominance
> order and divide by the positive count at the top. For a smaller
> type with nonzero last entry use its own column shapes, including
> columns of height $n$. This proves generation, with central shifts
> by $D$ for arbitrary exponents.

**⟨1⟩4.** A complete flag gives a multiplicative transform.

**Proof.** Choose an adapted integral basis and let $E_i$ be the
subspace of the first $i$ axes. For any lattice $M$ let $c_i(M)$ be
the exponent of the fractional ideal obtained by projecting
$M\cap E_i$ onto axis $i$. Use the formal weight
\[
 w_z(M)=Q^{-\frac12\sum_i(n+1-2i)c_i(M)}
                          \prod_i z_i^{c_i(M)} .
\]

> **⟨2⟩1.** If $b$ is upper triangular and invertible, then
> $c_i(bM)=\operatorname{ord}(b_{ii})+c_i(M)$.
>
> **Proof.** $b$ preserves $E_i$ and induces multiplication by $b_{ii}$
> on $E_i/E_{i-1}$.
>
> **⟨2⟩2.** There is such a $b_M$ sending $O^n$ to $M$.
>
> **Proof.** Lift each generator $\pi^{c_i(M)}$ in $M\cap E_i$.
> Their columns are triangular with nonzero diagonal. Subtract the
> last coordinate successively to see that they span $M$ integrally.
>
> **⟨2⟩3.** For any count $T$,
> $(Tw_z)(M)=w_z(M)(Tw_z)(O^n)$.
>
> **Proof.** Transport the full finite list of modifications by $b_M$
> using ⟨2⟩2 and apply ⟨2⟩1 to each term.
>
> **⟨2⟩QED.** Put $\mathcal S(T)=(Tw_z)(O^n)$. The formal vector
> $w_z$ takes value $1$ there. Thus ⟨2⟩3 gives multiplicativity and the
> unit identity. No square integrability of $w_z$ is required.

**⟨1⟩5.** The transform is the normalized constant term.

**Proof.** Write $a_c=\operatorname{diag}(\pi^{c_i})$ and $U$ for the
upper unitriangular group. At fixed $c$, ⟨1⟩4 / ⟨2⟩2 writes the
lattice as $a_c uO^n$ for $u\in U(L)$ up to $U(O)$ on the right.
Normalize the product measure on its upper entries by $\mu_U(U(O))=1$.
Left and right multiplication preserve it by triangular elimination
in increasing superdiagonal distance. The coefficient of $z^c$ is
therefore
\[
 Q^{-\frac12\sum_i(n+1-2i)c_i}
                      \int_{U(L)} f(a_c u)\,d\mu_U(u)
\]
for the representing function of a count. The prefactor is the positive
square root, or its chosen algebraic version, of the modulus of conjugation
by $a_c$ on $U$: multiply $|\pi^{c_i-c_j}|$ over $i<j$.
This also fixes the direction of every exponent.

**⟨1⟩6.** The claimed normalization holds on elementary modifications.

**Proof.** Such a lattice gives a codimension $j$ subspace of the residue
vector space. Each $c_i=\epsilon_i$ is zero or one, with a pivot precisely
when it is zero.

> **⟨2⟩1.** At fixed $\epsilon$ the number of choices is $Q^{a}$ where
> $a=\#\{i<l:\epsilon_i=1,\epsilon_l=0\}$.
>
> **Proof.** Choose a basis in column echelon form with highest nonzero
> coordinate at each pivot, coefficient one there and other pivot
> entries zero. Earlier nonpivot entries are arbitrary. This basis
> exists and is unique by eliminating earlier pivots. Each free entry
> corresponds to exactly one counted pair.
>
> **⟨2⟩2.** Its weighted total at the monomial is $Q^{j(n-j)/2}$.
>
> **Proof.** If $b$ counts the opposite pairs then
> $a-b=\sum_i(n+1-2i)\epsilon_i$ and $a+b=j(n-j)$.
> Multiply the count from ⟨2⟩1 by $Q^{-(a-b)/2}$.
>
> **⟨2⟩QED.** Summing over the $j$-element subsets gives the asserted
> elementary symmetric polynomial, including the unit and $D$.

**⟨1⟩7.** $\mathcal S$ is an isomorphism independent of the flag.

**Proof.** The $e_j$ are algebraically independent by leading monomials:
in lexicographic order the leading monomial of $\prod e_j^{b_j}$ has
exponents $\lambda_i=\sum_{j\ge i} b_j$, distinct for distinct exponent
vectors. Symmetric polynomials are generated by these functions by
subtracting that leading term for the sorted leading exponents of each
homogeneous piece, decreasing a finite list at each degree. For Laurent
polynomials first multiply by a power of $z_1\cdots z_n$. This proves
surjectivity by ⟨1⟩6 and injectivity by ⟨1⟩2–3 since a relation among
the commuting generators would be a Laurent polynomial relation among
their images. The images of the generating positions were independent
of the adapted flag and of all unit choices, so the whole map is.

**⟨1⟩8.** The adjoint and the operational scale are determined.

**Proof.** Reversing the elementary modification gives
$T_j^\dagger=D^{-1}T_{n-j}$ by ⟨1⟩1 and P11.10 ⟨1⟩5. The same powers
of $Q$ occur for $j$ and $n-j$, and $e_{n-j}/e_n=e_j(z^{-1})$.
By P11.10 ⟨1⟩8 an elementary branch divides the raw $T_j$ by
$\sum_{\epsilon} Q^{a(\epsilon)}$ from ⟨1⟩6. Recovering $A_j$ as a
calibrated amplitude therefore multiplies this branch by that sum
times $Q^{-j(n-j)/2}$. Its physical probability remains the squared
norm of the branch on a unit vector.

**⟨1⟩QED.** Steps ⟨1⟩1–3 reconstruct all positions, ⟨1⟩4–7 identify
the transform and ⟨1⟩8 gives the involution and scale.

## Adapter and tests

The number of neighbours of type one is $1+Q+\cdots+Q^{n-1}$ by
⟨1⟩6. For fixed $Q$ this determines $n$ strictly, and its flag cells
have distinct sizes. A linear change of coordinates transports the
flag and the entire list of incidence tests. Composition of such changes
composes bijections of all intermediate choices. At rank two,
$T_1^2=T_{(2,0)}+(Q+1)D$: a cyclic length-two quotient has one
intermediate submodule of length one, and the residue plane has $Q+1$.
This also exposes the error of using just the top position at a
collision. Passing to an arithmetic quotient represents this algebra
with a possible kernel by P11.10. Nothing here gives an unramified
spherical action at a genuinely ramified local vector.
