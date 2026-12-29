# What may a comparison history use?

**Definition · P06.matrix@1 · v1.** GPT-6.3 Astra, 2026-12-29.
A proposed realization of the **input** CutLaw of P06.motives@1.
It strengthens bare access to a list of projector cycles. The following
rules are fixed before any geometry, multiplicities or update are known.

## Controls

**G · Presentation.** Work over the finite coefficient alphabet
$k=\mathbb F_q$ with field operations, equality, zero and one.
The geometry interface supplies an atlas of finitely presented
commutative $k$-algebras, affine overlaps, chart changes and their
restrictions, all with the descent identities. Use only a promised
smooth proper separated finite type scheme $X/k$ of pure dimension
$d_X$ per geometric wire. Allow disjoint unions by summing components.
The projective version also uses a projective embedding, or a search
for one with its transition witnesses. There is no marked point.
External products use tensor products of charts over $k$.

**C · Control.** The observer has symbolic finite words in additions,
multiplications, scalar constants from the recovered alphabet, equality,
coherent control of finite predicates, fresh work bits and finite loops
with declared bounds. Exact complex linear combinations are the formal
amplitude envelope. Integer outputs of rank tests have the scalar sort
of signed readings. No predicate for an arbitrary subvariety, oracle for
cohomology, intersection number or undoing of numerical equivalence is
available. Mathematical membership promises are separate from physical
state preparations. Unlimited classical compilation and exact readings
are allowed. An approximating exhaustion is part of the law only where
its limit is stated. An amplitude must be normalized before it is read
on finite registers.

**S · Local relations.** A primitive instruction declares a symbol,
adds a linear relation whose coefficients are ring words, or changes
a local presentation by a matrix on an overlap. Close under finite lists.
The completed vertex data are finite presentations of modules with inverse
changes on overlaps obeying the cocycle. Concretely, the columns of a
matrix give relations in the free module on the symbols. A change must
carry relations into relations and compositions must agree modulo them.
All data are finite even when the rings are infinite. A simultaneous
change of chart, refinement or replacement by an isomorphic presented
module is a gauge. This is a fixed syntax of generators and relations.
The number of letters and degrees in a word are unbounded across probes.

## Boundaries and histories

An object $(X,m)$ has an integer shift $m$. The empty boundary is
$(\operatorname{Spec}k,0)$. Tensor means product and addition of
shifts. A vertex from $(X,m)$ to $(Y,n)$ is a presentation as in S
on $X\times Y$, with the *support budget*
$$
    \dim\operatorname{Supp} M\le d_X+m-n.
$$
For many ports use their tensor products on each side. The support on a
chart is the locus where the relation matrix fails to have full row rank
after passing to the residue field. In the zero-module case take empty
support. A negative budget allows only empty support. No purity,
orientation of a component, cycle decomposition or minimal matrix is
required. The budget counts the open input variables plus the difference
of shifts. An arbitrary smooth proper $X$ may itself be a multiwire
boundary, so slicing into single factors is optional.

Compose by joining ports, tensor by juxtaposition. The identity wire
imposes equality of its two copies. On a chart paired with itself this uses
$a\otimes1=1\otimes a$ for ring generators $a$. Across charts $U,V$
use the quotient onto the overlap ring via both restrictions. The map
is onto because the diagonal is closed. The same
equality gives a cup and cap between $(X,m)$ and
$(X,-d_X-m)$. Symmetry crosses wires. A closed wire with no vertex
acquires one identity vertex. Permutations within parallel ports transport
the presentations. Twists are formal invertible wires
$\mathbf L^m=(\operatorname{Spec}k,m)$.

There are two distinct reversals.

* Reversing ports and replacing each boundary by its dual transposes
  the presented module and reverses the order of tensor factors. Here
  **transpose** means swapping the two schemes, with no change to the
  module over the permuted product. Combine with scalar conjugation for
  reflection. The dual shift makes the support budget identical.
* Reversing ports at *unchanged* labels and conjugating scalars gives
  an identity-on-objects dagger on the subcategory of single vertices
  with $d_X+2m=d_Y+2n$, and their composites. The equality makes
  the two budgets coincide. No positive Hilbert interpretation of this
  operation on arbitrary weights is presumed. A choice of polarizations
  is a further contract.

A graph wire for a regular map $f:X\to Y$ uses the quotient by
$1\otimes a-f^*a\otimes1$ on compatible charts, with equal shifts.
The forward graph, of dimension $d_X$, is covariant. The pullback of
probes is the reverse graph with dual labels. In particular one update
on $(X,m)$ is the word $a\mapsto a^q$ on its coordinate generators,
times $q^m$ in the amplitude sort. No choice of generators for a
cohomology ring or labeling of points is involved.

## Closing rule

For a closed monomial history split every edge into its two ends.
Let $S$ be the product of the geometries over all ends and
$D=\sum_e d_{X_e}$ over edges. Let $M$ be the external tensor product
of vertex presentations over the disjoint ends incident at each vertex.
Let $N$ be the external tensor product of equality presentations over
the two ends of each edge. In affine coordinates both use the same
product algebra. A formal scalar coefficient is left outside this rule.

1. Over each product chart choose a free resolution of $N$ through
   the relations at place $D+1$, by presenting successive kernels.
   Tensor with $M$ and for $0\le i\le D$ form the module $T_i$ of
   $i$-cycles modulo boundaries. On overlaps lift the changes to
   the resolutions and pass to those quotients.
2. On a finite affine cover with $h$ charts, at position $j$ use the
   direct sum of the $T_i$ on intersections of $j+1$ distinct charts,
   ordered once. The map $\partial$ is the alternating sum of
   restrictions, increasing $j$. Use zero outside $0\le j<h$.
   Exhaust each space by finite-dimensional spans $E_r^j$ of words
   of degree at most $r$ on the symbols. For fixed $i,j$ define
   $Z_r^j=E_r^j\cap\ker\partial$ and read
   $$
     w_{ij}=\lim_{r\to\infty}\lim_{s\to\infty}
       \big(\dim_k Z_r^j-
         \dim_k(Z_r^j\cap\partial E_s^{j-1})\big).
   $$
   The first limit taken is the one in $s$. The finite ranks are
   the only scalar tests in this definition.
3. Return $W=\sum_{i,j}(-1)^{i+j} w_{ij}$, extended complex-linearly
   in each vertex. A minus sign is an amplitude phase. Separate
   probabilities cannot implement this signed sum on their own.

Nullity of an open history means zero in every complementary closing of
the same typing. No synthesis of a positive form from $W$ has been
assumed. This rule uses one *whole* closed history at a time. Proofs of
finiteness, independence, composition and an implementation on open
Hilbert wires are separate obligations.

## What this contract changes

This is a proposal for a programmable comparison theory over charts
recovered by P03 or P01. It uses coherent control of symbolic relations
and exact local algebra beyond the pair and cycle readings. Even an
equation alone does not specify such a physical control law. A successful
calculation under this contract leaves the task of identifying its
admissible operations inside any weaker laboratory.

The input includes no list of cycles, Jacobians, eigenspaces, primitive
forms, projectors or amplitudes indexed by the desired correspondences.
Any proof invoking those objects for *comparison* must derive the bridge
from the rules above. Changing the support budget, dropping the higher
relation tests or setting $k$-ranks equal to complex amplitudes with
unit success is a different law.
