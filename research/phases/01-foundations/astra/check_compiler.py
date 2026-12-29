"""Exact integer checks for the two ordered banks in P01.9 v1.

Run with python3 -B on this file. The 1/sqrt(2) factors of each edge
column are removed, leaving integer determinants. These finite checks
test the signs, inventory and branch-independent environment factor.
They make no statistical or asymptotic inference.
"""

from itertools import permutations
from math import factorial
from fractions import Fraction


def determinant(columns):
    """Leibniz formula, with recursion only on nonzero entries."""
    if len(columns) == 1:
        return columns[0][0]
    value = 0
    for row, coefficient in enumerate(columns[0]):
        if coefficient:
            minor = [v[:row] + v[row + 1 :] for v in columns[1:]]
            value += (-1) ** row * coefficient * determinant(minor)
    return value


def possible_banks(n, p, q):
    vertices = list(range(n))
    pointers = [tuple(int(i == j) for i in vertices) for j in vertices]
    cycle = {frozenset((i, (i + 1) % n)) for i in vertices}

    def edge_column(edge):
        return tuple(int(i in edge) for i in vertices)

    for a, b in permutations(vertices, 2):
        edge = frozenset((a, b))
        if edge not in cycle or p in edge or (p != q and a != q):
            continue
        first = list(pointers)
        first[p] = None
        first[a] = edge_column(edge)
        unused = p if p != q else a
        second = [None] * n
        second[unused] = pointers[unused]
        remaining = cycle - {edge}
        visited = {unused}
        while remaining:
            candidate = next(e for e in remaining if len(e & visited) == 1)
            child = next(iter(candidate - visited))
            second[child] = edge_column(candidate)
            visited.add(child)
            remaining.remove(candidate)
        used = [v for v in first if v is not None] + second + [pointers[q]]
        assert sorted(used) == sorted(pointers + [edge_column(e) for e in cycle])
        yield first, second, pointers


def run():
    branches = coefficients = 0
    for n in range(3, 10):
        for p in range(n):
            for q in range(n):
                found = False
                for first, second, pointers in possible_banks(n, p, q):
                    found = True
                    assert determinant(second) == 1
                    for j, vector in enumerate(pointers):
                        first[p] = vector
                        assert determinant(first) == int(j == p)
                        coefficients += 1
                    branches += 1
                assert found
        success = Fraction(1, (2**n) * (n * factorial(n)) ** 2)
        assert 0 < success < 1
    print(f"P01.9: {branches} routings, {coefficients} input coefficients, sizes 3..9")


if __name__ == "__main__":
    run()
