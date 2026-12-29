# Which maps can be made deterministic, alone and together?

**Proposed · P02.rings@1 · v1.** There are several inequivalent meanings
of deterministic. A linear amplitude may itself be required at every
input. One may require its conditional pure output for every pure input
on which that is defined. One may require only its action on the
decoded record states, allowing residual coherence. Finally one may
compare just classical records. These conditions have different answers.

## Results and proofs

### P02.12 · Deterministic levels and minimum environment

**Inputs.** Finite commutative rings and any unital $f:R\to S$.
Use synchronized standard frames as in P02.10. Put $X=R^2$, $Y=S^2$
and $h=f^2:X\to Y$. A record channel is a completely positive
trace-preserving map $\Phi:M_X\to M_Y$ satisfying
$\Phi(|x\rangle\langle x|)=|hx\rangle\langle hx|$.
The environment is initially pure and may be discarded, with all
output records retained in the indicated Hilbert space. For cost
claims here allow calibrated control.

**Output.**

* A nonzero scalar multiple of $P_f$ is itself a deterministic
  single-amplitude implementation exactly for injections, up to phase
  then $P_f$ itself. It is unitary exactly for isomorphisms. The unscaled
  $C_f,K_f$ in (11) are contractions only for isomorphisms.
* A channel producing the normalized pure output of $P_f$ on every
  pure input not killed by it exists exactly for injections or for
  image size one. In the latter case the channel can replace every
  input by the sole output ray.
* All record channels have precisely the form
  \[
     \Phi_C(E_{xy})=C_{xy}|hx\rangle\langle hy|,\qquad
     C\ge0,\quad C_{xx}=1,\quad
          C_{xy}=0\ \text{if }x\ne y,\ hx=hy .                     \tag{14}
  \]
  The minimum environment for this channel has dimension
  $\operatorname{rank}C$. Minimized over record channels the dimension
  is $k_f^2$ with $k_f=|\ker f|$. A record channel has a
  trace-preserving left inverse exactly when $h$ is injective and $C$
  has rank one. An inverse on both sides further requires bijectivity.
* On diagonal records alone $x\mapsto hx$ is strict, deterministic and
  functorial for every arrow. Its measure-and-prepare extension to the
  full matrix algebras sends the identity arrow to dephasing.

**Depends.** Local P02.10 at 0cfa29ae2bc6b47b0d5292ef0cb8222f98599954
for the normalizations and kernels, and P02.7 at
f10cf813b2b2a712f3897ddbefe1388f64f3c0dc for pure-environment
factorization, applied to these finite wires.

**⟨1⟩1.** The claims for a literal single amplitude hold.

**Proof.** By P02.10 ⟨1⟩3 all singular values on the support of $P_f$
are $k_f$, with rank $|\operatorname{im} f|^2$. A trace-preserving
single amplitude is an isometry, hence requires full column rank.
This is equivalent to injectivity and then $k_f=1$. Full row rank
gives bijectivity as well. The other unscaled norms are
$\sqrt{k_f l_f}$, which can be at most one only for $k_f=l_f=1$.

**⟨1⟩2.** The pure conditional output criterion holds.

**Proof.** If the kernel of $P_f$ is nonzero and the matrix has rank
at least two, choose a unit vector $v$ in that kernel and $w_1,w_2$
with independent images. Take normalized inputs $v+t w_j$ as nonzero
real $t$ tends to zero. Their image projectors after normalization are
constant in $t$ but differ for $j=1,2$. A channel is linear and
continuous on finite matrices, so both outputs would have to tend to
the same output on $|v\rangle\langle v|$. This is impossible.
Injections work by ⟨1⟩1. Rank one works by preparing the same output
on every input. For unital ring maps the image-size-one case requires
the zero target.

**⟨1⟩3.** Formula (14) is exact, with the indicated environment cost.

**Proof.** Analyze an isometric dilation.

> **⟨2⟩1.** Every dilation takes $|x\rangle$ to
> $|hx\rangle\otimes u_x$ for unit environment vectors $u_x$.
>
> **Proof.** Stacking the Kraus operators of P02.7 gives an isometry.
> Every component orthogonal to $|hx\rangle$ must have zero squared
> norm by the pure record output. The norm is one.
>
> **⟨2⟩2.** The coefficient matrix is
> $C_{xy}=\langle u_y,u_x\rangle$ and satisfies (14).
>
> **Proof.** Trace out the vectors in ⟨2⟩1. The resulting Gram
> transpose is positive, with diagonal one. The isometry forces
> orthogonality at distinct inputs in each fibre. Conversely a positive
> $C$ admits such vectors by the matrix factorization in P02.7 ⟨1⟩2,
> and the same equations give an isometry.
>
> **⟨2⟩3.** Rank gives the optimal cost for $C$ and the optimum over
> $C$ is $k_f^2$.
>
> **Proof.** The span of the vectors in ⟨2⟩2 has dimension
> $\operatorname{rank}C$. A single fibre needs $k_f^2$ orthogonal
> vectors. In each nonempty fibre separately enumerate the inputs by
> the same $k_f^2$ element orthonormal basis. These choices attain the
> bound on all fibres at once.
>
> **⟨2⟩QED.** The explicit dilation and converse give every channel and
> its exact minimum pure-environment dimension.

**⟨1⟩4.** A channel in (14) has a channel left inverse exactly in the
stated case.

**Proof.** Repeated output records prevent a left inverse, so $h$ is
injective. Suppose a recovery exists. Stack its Kraus operators into
an isometry. On the states $|hx\rangle$ it must give
$|x\rangle\otimes v_x$ by the purity argument in ⟨1⟩3 / ⟨2⟩1.
Recovering $E_{xy}$ gives $C_{xy}\langle v_y,v_x\rangle=1$.
Thus every $|C_{xy}|=1$, forcing all the unit vectors $u_x$ to be
collinear and $C$ to have rank one. Conversely these vectors give
an isometry up to a common environment, whose inverse on the range
extends to a channel by replacing states on the orthogonal complement
by a fixed state and discarding cross terms. Surjectivity onto the
full matrix space further forces a bijection by dimension, and a
bijective isometry gives both inverses.

**⟨1⟩5.** The classical and measure-and-prepare conclusions hold.

**Proof.** Each stochastic column is the point mass at $hx$.
Products of these kernels give the point masses at the composite.
Measurement of the input record basis sets $C=I$ in (14).
Composition again gives $C=I$ and the identity function thus gives
the diagonal projection, which removes off-diagonal entries whenever
$|X|>1$.

**⟨1⟩QED.** Steps ⟨1⟩1–5 prove the four levels. The costs concern
pure disposable environments. They do not equate loss of coherence
with a smaller probability of success.

### P02.13 · Exact criterion for all deterministic record diagrams

**Inputs.** Any small subcategory, or small category with a functor
to finite rings, assigning the record functions $h_f=f^2$ on the
decoded wires. Include all equalities of arrows to be enforced, such
as commuting squares. Require a channel per arrow satisfying (14),
strict channel identities and strict composition. Optionally require
specified injections to give their coherent basis inclusions, and
specified product arrows to respect the tensor identification of P02.10.

**Output.** All solutions are exactly the matrices of (14) satisfying
\[
           C^{1}_{xy}=1,\qquad
           C^{gf}_{xy}=C^f_{xy}C^g_{h_f x,h_f y}.                 \tag{15}
\]
Use the entrywise product on the paired inputs for each required tensor
law and the all-ones matrix on prescribed coherent injections.
Existence alone is decided by the following rule with **no continuous
variables**. Introduce a predicate $x\sim_f y$ per arrow. Close the
following implications from the least forced set of true pairs.

1. Make each $\sim_f$ an equivalence relation. Make it universal for
   identities and prescribed coherent injections.
2. Enforce both directions
   \[
        x\sim_{gf}y\quad\Longleftrightarrow\quad
            x\sim_f y\ \text{ and }\ h_f x\sim_g h_f y .
   \]
   For required tensor equalities enforce the analogous conjunction
   on paired coordinates. Identify entries of equal arrows.

Reject exactly if a forced pair is distinct in one fibre of $h_f$.
Otherwise the equivalence class indicator matrices give a simultaneous
solution. The test terminates for a finite category with its composition
table. In an infinite category a violation has a finite derivation. This
criterion characterizes admissible subcategories without choosing one
as privileged. In particular all injections admit coherent channels and
all surjections admit a simultaneous choice, while all finite rings and
all their maps together fail.

**Depends.** P02.12 above with the same record assumptions. No
faithfulness on non-record states is required. Extra covariance can be
handled by explicitly requiring the corresponding simultaneous
permutation invariance of the predicates and matrices.

**⟨1⟩1.** Equations (15) and the displayed additional matrix laws
characterize strict functoriality.

**Proof.** Evaluate two channels on $E_{xy}$ using (14). The first
coefficient is $C^f_{xy}$ and the next is $C^g_{h_f x,h_f y}$. The
matrix unit at the end is nonzero even if its indices coincide.
Identities have every coefficient one. Tensor products multiply the
two coefficients on paired indices. These units span the operator
spaces.

**⟨1⟩2.** The closure rules are necessary.

**Proof.** In any solution define $x\sim_f y$ by $|C^f_{xy}|=1$.
By P02.12 ⟨1⟩3 these are exactly collinear unit environment vectors,
so this is an equivalence relation. It never contains two distinct
elements of one fibre. Each factor in (15) has modulus at most one,
so a product has modulus one exactly when both factors do. The other
rules follow in the same way from ⟨1⟩1. Every derivation of the
listed implications therefore forces a true pair in this solution.

**⟨1⟩3.** The test is sufficient, including for any small diagram.

**Proof.** Begin with the required pairs and iterate the rules, using
the two conclusions separately for any forward conjunction. Take the
union of all finite derivations. Each rule has finitely many premises,
so this union is closed, and it lies in every closed set. In a finite
problem the iteration stops after at most the number of possible pairs
of inputs summed over arrows in strict additions. If no forbidden pair
appears, set $C^f_{xy}=1$ for related pairs and zero otherwise. These
are Gram matrices of the class labels as orthonormal vectors. They
satisfy (14), and conjunction gives multiplication of indicators
exactly. Apply ⟨1⟩1. The construction also respects a required symmetry
by closing the rules under its permutations.

**⟨1⟩4.** The indicated subcategories and failure are genuine.

**Proof.** We separate the three cases.

> **⟨2⟩1.** For injections take every predicate universal.
>
> **Proof.** No distinct pair in one fibre exists. Every matrix is the
> all-ones matrix and satisfies (15) and the product rule.
>
> **⟨2⟩2.** For surjections without a required tensor law, take the
> universal relation on isomorphisms and equality on other arrows.
>
> **Proof.** A composite surjection between finite sets in this
> category is bijective exactly when both arrows are bijective.
> If the first arrow is not bijective the first predicate already
> enforces equality. If only the second is nonbijective the pullback
> of equality along the first bijection enforces equality.
>
> **⟨2⟩3.** Two different sections of one ring retraction are fatal
> to any such functor.
>
> **Proof.** Write $p s_i=1$. Rule 2 forces the images of both
> $h_{s_i}$ to be single classes for $\sim_p$. These classes share
> zero, so they coincide. At an input where the sections differ the
> resulting distinct outputs are in one fibre of $h_p$. Such sections
> occur, for instance, for any nonzero finite ring $B$ and nonzero
> finite $B$-module $M$. Form the square-zero rings
> $R=B\oplus M$ and $S=B\oplus(M\oplus M)$, with product
> $(b,u)(c,v)=(bc,bv+cu)$. Project off the last summand and use
> $u\mapsto(u,0)$ and $u\mapsto(u,u)$. The product formula verifies
> both unital sections and their difference.
>
> **⟨2⟩QED.** These cases give the subcategories and the universal
> obstruction, with or without extra requirements in the last case.

**⟨1⟩QED.** Steps ⟨1⟩1–3 prove the complete matrix and discrete
criteria and ⟨1⟩4 verifies nontrivial cases. The criterion with product
requirements uses the additional tensor rules throughout. The bare
surjection construction of ⟨1⟩4 / ⟨2⟩2 need not preserve tensors.

## Sources

[Programme p. 18](../../../../proposal/programme/18.tex) and
[the companion on two sections](../../../../proposal/experiments/finite_algebras/README.md)
at 5af2b6838e3e881f43197efa3c01919f4f002a71 motivate the channel
question. These proofs do not assume any section theorem.

## Open scope

One can require translation covariance, an unmarked physical test for
the resulting channels, a common recovery with bounded error or a
shared memory. Those are different contracts. P02.13 already allows
all Kraus ranks and arbitrary disposable environments on each arrow.

## Diagnostics

For a single retraction and one section, choose one class on the
section image and singleton classes elsewhere for the retraction.
This does not make the attempt with a second section consistent.
For the product of a proper quotient with the identity, the naive
dephase-everything rule would erase the spectator too.
