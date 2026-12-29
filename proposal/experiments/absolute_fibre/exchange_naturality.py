#!/usr/bin/env python3
"""Compute the exact commutant of relabeling and one Fourier, for small primes.

Only standard library Python 3.10+ is needed. No complex approximations.
All simultaneous symbol relabelings identify operator entries with orbits of
input/output pairs. A necessary diagonal constraint comes from conjugating
cyclic translations by Fourier, then taking permutation differences.

Commutation with Fourier after relabeling is exactly equivalent to commutation
with the integer masks [x.y=b] - [x.y=0], b=1,...,p-1. Indeed, the nontrivial
Fourier kernels arise by relabeling output indices by each nonzero scalar,
and form a basis for the functions of x.y with zero sum. Gaussian elimination
over Q therefore gives the complex dimension, including for small p.
"""
from argparse import ArgumentParser
from collections import defaultdict
from fractions import Fraction as F
from itertools import permutations, product


def orbit(word):
    names = {}
    return tuple(names.setdefault(x, len(names)) for x in word)


def survives_phase(y, x, p):
    # Z conjugated by swapping symbols i and j, divided by Z, has phases
    # zeta^(j-i) and zeta^(i-j) at i and j, so differences must agree mod p.
    return len({(y.count(i) - x.count(i)) % p for i in range(p)}) == 1


def pivot(row, pivots):
    # Preserve the rational echelon basis with distinct leading positions.
    for i in range(len(row)):
        a = row[i]
        if not a:
            continue
        if i not in pivots:
            pivots[i] = tuple(F(x, a) for x in row)
            return
        row = [x - a*y for x, y in zip(row, pivots[i])]


def exchange_rank(words, k, allowed):
    pivots = {}
    for sigma in permutations(range(k)):
        # Wire permutations produce 0 or 1 on each pair orbit.
        indices = {allowed[orbit(tuple(x[i] for i in sigma) + x)] for x in words}
        pivot([int(i in indices) for i in range(len(allowed))], pivots)
    return len(pivots)


def commutant(p, k):
    words = list(product(range(p), repeat=k))
    orbits, allowed = set(), {}
    right, left = defaultdict(list), defaultdict(list)
    for i, y in enumerate(words):
        for j, x in enumerate(words):
            key = orbit(y + x)
            orbits.add(key)
            if survives_phase(y, x, p):
                ind = allowed.setdefault(key, len(allowed))
                right[i].append((j, ind))
                left[j].append((i, ind))
    rank_swap = exchange_rank(words, k, allowed)
    target = len(allowed) - rank_swap
    dots = [[sum(a*b for a, b in zip(y, x)) % p for x in words] for y in words]
    pivots = {}
    for i, j in product(range(len(words)), repeat=2):
        rows = [[0] * len(allowed) for _ in range(p)]
        for t, idx in right[i]:
            rows[dots[t][j]][idx] += 1
        for t, idx in left[j]:
            rows[dots[i][t]][idx] -= 1
        for r in rows[1:]:
            pivot([a-b for a, b in zip(r, rows[0])], pivots)
        if len(pivots) == target:
            # The explicit independent wire permutations commute with all the
            # masks by permutation invariance of dot product. The bound is exact.
            break
    return len(orbits), len(allowed), len(allowed) - len(pivots), rank_swap


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--red-small", action="store_true",
                        help="assume that every small carrier has only exchanges")
    args = parser.parse_args()
    print("p  k  symbol-orbits  phase-compatible  commutant  exchange-rank")
    for p in (2, 3, 5, 7):
        for k in (1, 2, 3):
            s, a, r, w = commutant(p, k)
            print(f"{p}  {k}  {s:13}  {a:16}  {r:9}  {w:13}")
            if args.red_small:
                r = w
            # The two low-prime groups give independent trace moments.
            if p == 2 and r != F(4**k + 2*2**k, 8):
                print("G0 FAIL: dihedral trace moment")
                return 1
            if p == 3 and r != F(9**k + 27, 36):
                print("G0 FAIL: order-36 trace moment")
                return 1
            if not s >= a >= r >= w:
                raise RuntimeError("dimension chain fails")
            if p > 2*k and r != w:
                raise RuntimeError("cofinal-prime bound fails")


if __name__ == "__main__":
    raise SystemExit(main())
