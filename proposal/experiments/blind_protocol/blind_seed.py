#!/usr/bin/env python3
"""Exact blind four-measurement experiment. Python 3.10+ standard library.

No named coordinates enter the readout. The simulator hides outcome names by
independent random permutations and changes the phases of all rays. The only
inputs to readout() are six tables of transition phases for the four bases.
Run python3 blind_seed.py. Optional --red replaces the C measurement of the
dual-number source by that of the split source. The expected signature must fail.
"""
from fractions import Fraction
from itertools import product, combinations
from random import Random
import argparse

P = 7
N = P**2
V = list(product(range(P), repeat=2))
# (s,d) means t^2 - s*t + d. Ordered bases are delta, Fourier, B, C.
CASES = {"field": (2, 2), "split": (1, 1), "dual": (4, 4)}
EXPECTED = {"field": Fraction(1, N), "split": Fraction(-1, N), "dual": Fraction(0)}


def require(cond, msg):
    if not cond:
        raise ValueError(msg)


def chirp(S, k, x):
    a, b, d = S
    i, j = x
    return (4 * (a*i*i + 2*b*i*j + d*j*j) + k[0]*i + k[1]*j) % P


def exact_overlap(lhs, rhs):
    """Sum the 49 roots exactly and recognize 7 times a seventh root.

    All coefficients of a root histogram can be shifted by the same value
    without changing its value in Z[zeta_7].
    """
    hist = [0]*P
    for a, b in zip(lhs, rhs):
        hist[(b-a) % P] += 1
    require(sorted(hist) == [6]*6 + [13], f"non-MUB overlap {hist}")
    return hist.index(13)


def physical_source(s, d, seed, replace_c=False):
    """Construct wavefunctions directly, no quadratic-sum formula."""
    rng = Random(seed)
    B = (0, 1, s)
    C = (1, s, s*s-d) if not replace_c else (1, 1, 0)
    coord = rng.sample(range(N), N)
    delta_phases = [rng.randrange(P) for _ in range(N)]
    finite = {}
    for j, form in enumerate(((0, 0, 0), B, C), 1):
        finite[j] = []
        for k in rng.sample(V, N):
            offset = rng.randrange(P)
            finite[j].append([(offset + chirp(form, k, x)) % P for x in V])
    tables = {}
    for i, j in combinations(range(4), 2):
        if i == 0:
            tables[i,j] = [[(b[x]-o) % P for b in finite[j]]
                           for x, o in zip(coord, delta_phases)]
        else:
            tables[i,j] = [[exact_overlap(a,b) for b in finite[j]]
                           for a in finite[i]]
    return tables


def readout(tables):
    """Exact counts for every quadruple, without an alignment of outcomes."""
    X, Y, Z = (tables[0,j] for j in (1,2,3))
    L, M, R = (tables[i,j] for i,j in ((1,2),(1,3),(2,3)))
    hist = [0]*P
    tri = [[0]*P for _ in range(4)]
    for x in range(N):
        # Entries in phases are exponents of normalized Bargmann triangles.
        Q = [[(Y[x][m]+R[m][l]-Z[x][l]) % P for l in range(N)] for m in range(N)]
        for row in Q:
            for t in row:
                tri[2][t] += 1
        for k in range(N):
            A = [(X[x][k]+L[k][m]-Y[x][m]) % P for m in range(N)]
            B = [(X[x][k]+M[k][l]-Z[x][l]) % P for l in range(N)]
            for a in A:
                tri[0][a] += 1
            for b in B:
                tri[1][b] += 1
            for m, a in enumerate(A):
                for b, c in zip(B, Q[m]):
                    hist[(a+b+2*c) % P] += 1
    for k,m in product(range(N), repeat=2):
        for l in range(N):
            tri[3][(L[k][m]+R[m][l]-M[k][l]) % P] += 1
    require(sum(hist)==N**4, "incomplete sample space")
    require(all(t == [N*N*13] + [N*N*6]*6 for t in tri),
            "triangle phase distributions differ")
    # Real part since sum_{j=1}^3 cos(2 pi j / 7) = -1/2.
    pairs = {hist[j]+hist[-j] for j in range(1,4)}
    require(len(pairs)==1, f"real part needs full cyclotomic reduction: {hist}")
    real = Fraction(2*hist[0]-pairs.pop(), 2*N**4)
    return hist, real


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--red", action="store_true")
    args = parser.parse_args()
    for i, (name, (s,d)) in enumerate(CASES.items()):
        h, real = readout(physical_source(s, d, seed=2026+i, replace_c=args.red and name=="dual"))
        require(real == EXPECTED[name], f"{name} real mean {real} != {EXPECTED[name]}")
        print(f"{name:5}  uniform quadruples {sum(h):,}  exponent histogram {h}  Re mean {real}")
    print("All pairs unbiased. All four triangle histograms in all three worlds agree.")
    # A cycle using one ray per basis needs all six edges of K4 after edge
    # cancellations if it is to reveal anything beyond two triangles.
    # Enumerate feasible net circulations of length at most ten.
    candidates = []
    for a,b,c in product(range(-10,11), repeat=3):
        flow = (a,b,c,a+b,c-a,b+c)
        if all(x % P for x in flow):
            candidates.append(sum(abs(x) for x in flow))
    require(min(candidates) == 10, "unexpected shorter full-support cycle")
    print("Minimum edge count with nonzero flow mod 7 on all six edges = 10.")


if __name__ == "__main__":
    try:
        main()
    except ValueError as exc:
        raise SystemExit("FAIL: "+str(exc))
