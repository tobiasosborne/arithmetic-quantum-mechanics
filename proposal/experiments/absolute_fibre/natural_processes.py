#!/usr/bin/env python3
"""Check the rectangular permutation calculation in the process theorem.

A permutation is stored in *output order*. For instance (2,0,1) maps an
input word (x,y,z) to (z,x,y). Gaussian integers are represented as pairs.
No numerical linear algebra or approximate phase calculation is used.
"""
from argparse import ArgumentParser
from collections import Counter, defaultdict
from itertools import product, permutations
from math import factorial
from sys import exit


def permute(order, word):
    return tuple(word[j] for j in order)


def unpermute(order, word):
    v = [None] * len(order)
    for i, j in enumerate(order):
        v[j] = word[i]
    return tuple(v)


def wire(l, s, t):
    """Map (b,i) to (a,j), where P_s i = (a,w) and P_t j = (b,w)."""
    ordered_i = tuple(l + j for j in s)
    j = unpermute(t, tuple(range(l)) + ordered_i[l:])
    return ordered_i[:l] + j


def require(gate, result, why):
    if not result:
        raise ValueError(f"{gate} FAIL: {why}")


def zero_creation(w, l):
    return all(j >= l for j in w[:l])


def wires_and_coefficients(k, l, mode):
    n = k + l
    survivors = set()
    for w in permutations(range(n)):
        b_i = tuple(range(n))
        a_j = permute(w, b_i)
        incoming = set(b_i[l:]) | set(a_j[l:])
        outgoing = set(b_i[:l]) | set(a_j[:l])
        keep = outgoing <= incoming
        if mode == "creation" and (k, l) == (1, 1):
            keep = True
        require("G1", keep == zero_creation(w, l), "support and creation")
        if keep:
            survivors.add(w)
    orders = list(permutations(range(k)))
    if l > k:
        require("G1", not survivors, "spontaneous creation survived")
        return len(survivors)
    multiplicities = Counter(wire(l, s, t) for s, t in product(orders, repeat=2))
    r = k-l
    require("G2", set(multiplicities) == survivors, "trace diagram coverage")
    require("G2", set(multiplicities.values()) == {factorial(r)}, "diagram fibres")
    require("G2", len(survivors) == factorial(k)**2 // factorial(r), "dimension")
    # Deterministic two-column Kraus table A with entries in Gaussian integers.
    # G = A A*, with A indexed by order and Kraus index.
    A = {s: [((j + 1)*(idx + 1) % 5 - 2, (idx*idx + j) % 7 - 3)
             for j in range(2)] for idx, s in enumerate(orders)}

    def gram(s, t):
        terms = [(a*c + b*d, b*c - a*d) for (a, b), (c, d) in zip(A[s], A[t])]
        return tuple(sum(z) for z in zip(*terms))

    def summed(entries):
        x, y = 0, 0
        for a, b in entries:
            x += a
            y += b
        return x, y

    blocks = defaultdict(list)
    for s, t in product(orders, repeat=2):
        blocks[wire(l, s, t)].append(gram(s, t))
    coeff = {w: summed(chunk) for w, chunk in blocks.items()}

    # Evaluate the principal matrix block from the actual partial trace.
    # For |i><j|, P_u and P_v give words whose first l letters are measured
    # against the same target. Tracing the rest requires equality of tails.
    x = tuple(range(k))
    target = x[:l]
    for s, t in product(orders, repeat=2):
        i, j = unpermute(s, x), unpermute(t, x)
        left = [u for u in orders if permute(u, i)[:l] == target]
        right = [v for v in orders if permute(v, j)[:l] == target]
        actual = summed(gram(u, v)
                        for u, v in product(left, right)
                        if permute(u, i)[l:] == permute(v, j)[l:])
        predicted = coeff[wire(l, s, t)]
        if mode == "transpose":
            predicted = coeff[wire(l, t, s)]
        require("G3", actual == predicted, "positive Gram extraction orientation")
        # No surviving diagram besides the predicted one can contribute.
        via_kernel = summed(c for w, c in coeff.items()
                            if permute(w, target + i) == target + j)
        require("G3", actual == via_kernel, "coincident-symbol extraction")
    return len(survivors)


def main():
    parser = ArgumentParser(description=__doc__)
    mutations = parser.add_mutually_exclusive_group()
    for key in ("creation", "transpose"):
        mutations.add_argument("--red-"+key, dest="mode", action="store_const", const=key)
    args = parser.parse_args()
    print("Dimension of the linear space of natural maps")
    print("rows k = 0,...,4, columns l = 0,...,4")
    try:
        for k in range(5):
            row = [wires_and_coefficients(k, l, args.mode) for l in range(5)]
            print(k, *[f"{d:5}" for d in row])
    except ValueError as exc:
        print(exc)
        return 1
    print("G1 PASS: padding support excludes exactly the creation diagrams")
    print("G2 PASS: trace diagram coverage, fibre multiplicities and dimensions")
    print("G3 PASS: Gaussian-integer principal block recovers the orbit coefficients")
    if args.mode:
        print("UNEXPECTED: mutation survived")
    return 0


if __name__ == "__main__":
    exit(main())
