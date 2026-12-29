#!/usr/bin/env python3
"""Exact exchange-only Bell witness for the universal tensor-power family.

Python 3.10+ standard library. The main check computes in Q[S3 x S3], so
it is independent of local dimension. The second check applies the projector
to each coordinate vector of several pairs of triple registers.

Examples:
  python3 absolute_fibre.py
  python3 absolute_fibre.py --red-trivial
  python3 absolute_fibre.py --red-inverse
  python3 absolute_fibre.py --red-local
  python3 absolute_fibre.py --red-setting
  python3 absolute_fibre.py --red-positive
"""
from argparse import ArgumentParser
from collections import Counter
from fractions import Fraction as F
from itertools import permutations, product
from sys import exit

ID = (0, 1, 2)
C = (1, 2, 0)
D = (2, 0, 1)
S = ((1, 0, 2), (0, 2, 1), (2, 1, 0))  # (12), (23), (13)
G = tuple(permutations(ID))


def compose(g, h):
    """Apply h first, then g."""
    return tuple(g[i] for i in h)


def inverse(g):
    return tuple(g.index(i) for i in ID)


def cycles(g):
    return 3 if g == ID else (2 if g in S else 1)


def sign(g):
    return -1 if g in S else 1


def combine(terms):
    out = Counter()
    for key, coeff in terms:
        out[key] += coeff
    return {k: v for k, v in out.items() if v}


def add(*ops):
    return combine(term for op in ops for term in op.items())


def scale(c, op):
    return combine((k, c * v) for k, v in op.items())


def mul(left, right):
    return combine(
        ((compose(g, i), compose(h, j)), a*b)
        for (g, h), a in left.items()
        for (i, j), b in right.items()
    )


def adjoint(op):
    # All coefficients are real rationals.
    return {(inverse(g), inverse(h)): a for (g, h), a in op.items()}


def tensor(a, b):
    return {(g, h): x*y for g, x in a.items() for h, y in b.items()}


def basis(g=ID, h=ID):
    return {(g, h): F(1)}


def trace_polynomial(op):
    """(a,b) -> coefficient of d^a e^b in the ordinary matrix trace."""
    return combine(((cycles(g), cycles(h)), x) for (g, h), x in op.items())


def ordered_vector(g, v):
    return tuple(v[i] for i in inverse(g))


def act(op, state):
    return combine(
        ((ordered_vector(g, x), ordered_vector(h, y)), a*b)
        for (g, h), a in op.items()
        for (x, y), b in state.items()
    )


def require(gate, result, why):
    if not result:
        raise ValueError(f"{gate} FAIL: {why}")


def run(mode):
    z = {ID: F(2, 3), C: F(-1, 3), D: F(-1, 3)}
    zz = tensor(z, z)
    require("G1", mul(zz, zz) == zz == adjoint(zz), "local standard sectors")
    diagonal = {
        (g, inverse(g) if mode == "inverse" else g):
        F(1 if mode == "trivial" else sign(g), 6)
        for g in G
    }
    P = zz if mode == "local" else mul(zz, diagonal)
    require("G2", P and mul(P, P) == P == adjoint(P), "joint herald projector")
    print("G1+G2 PASS: exact nonzero Hermitian idempotents in Q[S3 x S3]")

    def sandwich(x):
        return mul(mul(P, x), P)

    for s in S:
        require("G3", not sandwich(basis(s)) and not sandwich(basis(ID, s)),
                "one-site expectation")
    for s, t in product(S, repeat=2):
        expected = -1 if s == t else F(1, 2)
        require("G3", sandwich(basis(s, t)) == scale(expected, P),
                f"compressed swap correlation at {s}, {t}")
    print("G3 PASS: marginals zero, diagonal correlations -1, off diagonal +1/2")

    a0, a1 = S[:2]
    b0, b1 = (S[0] if mode == "setting" else S[2]), S[1]
    chsh = add(basis(a0, b0), basis(a0, b1), basis(a1, b0),
               scale(-1, basis(a1, b1)))
    require("G4", sandwich(chsh) == scale(F(5, 2), P), "CHSH compression")
    local_bound = max(abs(a*x + a*y + b*x - b*y)
                      for a, b, x, y in product((-1, 1), repeat=4))
    require("G4", local_bound == 2, "deterministic local bound")
    print("G4 PASS: CHSH = 5/2 on all heralded states, deterministic local bound 2")

    tr = trace_polynomial(P)
    want = {(3, 3): F(1, 9), (3, 1): F(-1, 9),
            (1, 3): F(-1, 9), (1, 1): F(1, 9)}
    require("G5", tr == want, "trace polynomial")
    print("G5 PASS: rank = (d^3-d)(e^3-e)/9, success = (1-d^-2)(1-e^-2)/9")

    # Independent representation check. Build each column of P and reapply
    # the projector as actual coordinate permutations, with collisions.
    for d, e in ((1, 3), (2, 2), (2, 3), (3, 3)):
        size = (d*e)**3
        rank = F(0)
        witnessed = F(0)
        for xy in product(product(range(d), repeat=3), product(range(e), repeat=3)):
            c = act(P, {xy: F(1)})
            require("G6", act(P, c) == c, "coordinate projector")
            rank += c.get(xy, 0)
            zc = act(chsh, c)
            witnessed += sum(v * zc.get(k, 0) for k, v in c.items())
        require("G6", rank == F((d**3-d)*(e**3-e), 9), "coordinate trace")
        require("G6", witnessed == F(5, 2)*rank, "coordinate CHSH trace")
        print(f"G6 PASS: d={d} e={e} rank={rank} success={rank/size} "
              f"CHSH={witnessed/rank if rank else 'undefined'}")

    # Specializing the normalized permutation trace to a noninteger
    # gives a signed functional. This concerns this specific trace.
    alt_local = {(g, ID): F(sign(g), 6) for g in G}
    require("G7", mul(alt_local, alt_local) == alt_local == adjoint(alt_local),
            "local antisymmetrizer")
    t = F(3, 2)
    weight = sum(F(sign(g), 6)*t**(cycles(g)-3) for g in G)
    require("G7", weight == -F(1, 54), "nonintegral antisymmetrizer weight")
    if mode == "positive":
        require("G7", weight >= 0, "assumed positive interpolating trace")
    print(f"G7 PASS: at loop parameter t={t} the antisymmetrizer weight is {weight}")


def main():
    parser = ArgumentParser(description=__doc__)
    choices = parser.add_mutually_exclusive_group()
    for mode in ("trivial", "inverse", "local", "setting", "positive"):
        choices.add_argument("--red-"+mode, action="store_const", const=mode, dest="mode")
    args = parser.parse_args()
    try:
        run(args.mode)
    except ValueError as exc:
        print(exc)
        return 1
    if args.mode:
        print("UNEXPECTED: mutation survived")
        return 0
    return 0


if __name__ == "__main__":
    exit(main())
