#!/usr/bin/env python3
"""Check arbitrary matrix sectors in the exchange algebra with integers.

Elements of C[S_k] are stored as real coefficient tables with common
denominator k!. For the matrix units, square roots are handled symbolically
by verifying the Gram equations before dividing by their positive norms.
"""
from argparse import ArgumentParser
from fractions import Fraction as F
from itertools import permutations
from math import comb
from sys import exit


def require(gate, result, why):
    if not result:
        raise ValueError(f"{gate} FAIL: {why}")


def cycles(g):
    todo = set(range(len(g)))
    count = 0
    while todo:
        i = min(todo)
        count += 1
        while i in todo:
            todo.remove(i)
            i = g[i]
    return count


def check(k, mode):
    group = list(permutations(range(k)))
    den = len(group)
    # e=s-t. The first-slot stabilizer average is s and the full average t.
    E = [k*int(g[0] == 0) - (0 if mode == "central" else 1) for g in group]
    # v_i=P_(0i)e. Its coefficient at g is (k[g(0)=i]−1)/k!.
    V0 = [k*int(g[0] == 0) - 1 for g in group]
    # Evaluate the first row of the Gram matrix by group convolution.
    # (f^* h)(g) = sum_a conjugate(f(a)) h(a g).
    # All other v_j^* v_i reduce to these by a common left permutation.
    rows = [[1]*a + [-a] + [0]*(k-a-1) for a in range(1, k)]
    if mode == "row":
        rows[0][1] = 1
    W = [[k*row[h[0]] for h in group] for row in rows]
    norms = [F(k*a*(a+1), k-1) for a in range(1, k)]
    # Each w_b(hg) depends only on g(0). Evaluate the convolution at
    # every one of its possible values using all h in the group.
    for i in range(k):
        j = next(idx for idx, g in enumerate(group) if g[0] == i)
        for t in range(k):
            value = sum(v*(k*int(h[i] == t)-1) for v, h in zip(V0, group))
            want = den * E[j] * (1 if t == 0 else F(-1, k-1))
            require("G1", value == want, "simplex Gram pair")
        for a in range(k-1):
            for b in range(k-1):
                value = sum(x*k*rows[b][h[i]] for x, h in zip(W[a], group))
                want = den * E[j] * (norms[a] if a == b else 0)
                require("G2", value == want, "matrix-unit Gram pair")
    for d in (1, 2, 3, 7):
        rank_e = F(sum(x*d**cycles(h) for x, h in zip(E, group)), den)
        expected = d*comb(d+k-2, k-1) - comb(d+k-1, k)
        require("G3", rank_e == expected, "rank of local corner")
        require("G3", (rank_e > 0) == (d >= 2), "nonzero sector")
    print(f"k={k}: M_{k-1} with trace rank {(k-1)**2} on {k} qubits")


def main():
    parser = ArgumentParser(description=__doc__)
    mutations = parser.add_mutually_exclusive_group()
    for key in ("central", "row"):
        mutations.add_argument("--red-"+key, dest="mode", action="store_const", const=key)
    mode = parser.parse_args().mode
    try:
        for k in range(2, 8):
            check(k, mode)
    except ValueError as exc:
        print(exc)
        return 1
    print("G1+G2+G3 PASS: simplex Gram, orthogonalized matrix units, corner ranks")
    return 0


if __name__ == "__main__":
    exit(main())
