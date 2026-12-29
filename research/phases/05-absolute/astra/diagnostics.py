"""Exact finite diagnostics for P05. No archived code or third-party packages."""

from collections import defaultdict
from fractions import Fraction
from itertools import permutations, product
from math import factorial
from unittest import TestCase, main


def reorder(word, perm):
    """Read the input positions listed in perm, the inverse-image convention."""
    return tuple(word[j] for j in perm)


def undo(word, perm):
    original = [None] * len(perm)
    for position, source in enumerate(perm):
        original[source] = word[position]
    return tuple(original)


def word_list(size, degree):
    return tuple(product(range(size), repeat=degree))


def parity(perm):
    return (-1) ** sum(a > b for j, a in enumerate(perm) for b in perm[j + 1 :])


def apply_sparse(columns, vector):
    answer = defaultdict(int)
    for source, value in vector.items():
        for target, scalar in columns[source].items():
            answer[target] += value * scalar
    return {key: value for key, value in answer.items() if value}


def sign_column(left, right):
    """54 times the sign experiment on one physical three-plus-three word."""
    z = ((2, (0, 1, 2)), (-1, (1, 2, 0)), (-1, (2, 0, 1)))
    outputs = defaultdict(int)
    for g in permutations(range(3)):
        for (c, a), (d, b) in product(z, repeat=2):
            x = reorder(reorder(left, g), a)
            y = reorder(reorder(right, g), b)
            outputs[x, y] += c * d * parity(g)
    return {key: value for key, value in outputs.items() if value}


def split_pairs(d, e, alphabet, reduce):
    """Enumerate pairs of column lists M,N with N^t M=I over a finite semiring."""
    vectors = word_list(alphabet, e)
    dot = {
        (x, y): reduce(sum(a * b for a, b in zip(x, y)))
        for x, y in product(vectors, repeat=2)
    }
    for ket in product(vectors, repeat=d):
        choices = [
            [v for v in vectors if all(dot[v, ket[j]] == int(i == j) for j in range(d))]
            for i in range(d)
        ]
        for bra in product(*choices):
            yield ket, bra


def multiset_violation(ket, bra, reduce):
    """Direct pullback of a multiset-equality functional, using raw column sums."""
    d, e = len(ket), len(ket[0])
    source, target = word_list(d, 2), word_list(e, 2)
    match = [(u, v) for u, v in product(target, repeat=2) if sorted(u) == sorted(v)]
    for x, y in product(source, repeat=2):
        actual = reduce(
            sum(
                ket[x[0]][u[0]] * ket[x[1]][u[1]]
                * bra[y[0]][v[0]] * bra[y[1]][v[1]]
                for u, v in match
            )
        )
        expected = int(sorted(x) == sorted(y))
        if actual != expected:
            return x, y, actual, expected
    return None


class ExactDiagnostics(TestCase):
    def test_P05_4_and_P05_6_mixed_charge_extraction(self):
        # Input and output have one control at each indicated degree. Use
        # several Kraus columns. Explicit environment words are independent
        # of the coefficient twirl on permutation labels.
        for r in range(5):
            indices = [(m, p) for m in range(r, 5) for p in permutations(range(m))]
            coeff = {
                (l, i): ((u + 1) * (u + 2 * l + 5)) % 13 - 6
                for l in range(3)
                for u, i in enumerate(indices)
            }
            rows = {}
            for m, p in indices:
                retained = tuple(range(r, m))
                x = undo(retained + tuple(range(r)), p)
                row = defaultdict(int)
                for s in permutations(range(m)):
                    value = reorder(x, s)
                    if value[: m - r] == retained:
                        for l in range(3):
                            row[l, value[m - r :]] += coeff[l, (m, s)]
                rows[m, p] = row
            for i, j in product(indices, repeat=2):
                direct = sum(value * rows[j].get(k, 0) for k, value in rows[i].items())
                twirl = 0
                for h in permutations(range(r)):
                    def act(index):
                        m, p = index
                        return m, p[: m - r] + reorder(p[m - r :], h)
                    twirl += sum(coeff[l, act(i)] * coeff[l, act(j)] for l in range(3))
                self.assertEqual(direct, twirl, (r, i, j))

    def test_P05_8_instrument_weights(self):
        start = {(0, 1, 0): 1}
        def plus(state, swap):
            result = defaultdict(Fraction)
            for x, val in state.items():
                result[x] += Fraction(val, 2)
                result[reorder(x, swap)] += Fraction(val, 2)
            return result
        intermediate = plus(start, (1, 0, 2))
        end = plus(intermediate, (0, 2, 1))
        first = sum(x * x for x in intermediate.values())
        both = sum(x * x for x in end.values())
        self.assertEqual((1 - first, first - both, both),
                         (Fraction(1, 2), Fraction(1, 8), Fraction(3, 8)))

    def test_P05_9_sign_and_logical_weights(self):
        a = ((1, 0, 2), (0, 2, 1))
        b = ((2, 1, 0), (0, 2, 1))
        for d, e in ((1, 1), (1, 3), (2, 2), (2, 3), (3, 3)):
            inputs = tuple(product(word_list(d, 3), word_list(e, 3)))
            columns = {xy: sign_column(*xy) for xy in inputs}
            trace = 0
            logical_weight = 0
            stats = defaultdict(int)
            for xy, col in columns.items():
                twice = apply_sparse(columns, col)
                self.assertEqual(twice, {k: 54 * v for k, v in col.items()})
                trace += col.get(xy, 0)
                x, y = xy
                logical_weight += (2 - 2 * (len(set(x)) == 1)) * (
                    2 - 2 * (len(set(y)) == 1)
                )
                for setting, (s, t) in enumerate(product(a, b)):
                    stats[setting] += col.get((reorder(x, s), reorder(y, t)), 0)
            probability = Fraction(trace, 54 * len(inputs))
            self.assertEqual(probability, Fraction((d*d-1)*(e*e-1), 9*d*d*e*e))
            self.assertEqual(Fraction(logical_weight, 9 * len(inputs)), 4 * probability)
            if trace:
                self.assertEqual(
                    tuple(Fraction(stats[j], trace) for j in range(4)),
                    (Fraction(1, 2), Fraction(1, 2), Fraction(1, 2), -1),
                )
            else:
                self.assertTrue(d == 1 or e == 1)

    def test_P05_10_noisy_spectator(self):
        for m in range(6):
            words = word_list(2, m)
            for perm in permutations(range(m)):
                purity_factor = Fraction(sum(reorder(x, perm) == x for x in words), len(words))
                self.assertEqual(purity_factor == 1, perm == tuple(range(m)))

    def test_P05_15_characteristic_two(self):
        # Exhaust the possible single-column contributions in the orbit
        # condition. Every sum still has zero off-diagonal entry.
        contributions = {(a * b + b * a) % 2 for a, b in product(range(2), repeat=2)}
        self.assertEqual(contributions, {0})
        for d in range(1, 6):
            labels = word_list(d, 2)
            columns = []
            for x in labels:
                if x <= x[::-1]:
                    columns.append({x, x[::-1]})
                    if x < x[::-1]:
                        columns.extend([{x}, {x[::-1]}])
            for i, j in product(labels, repeat=2):
                value = sum(i in col and j in col for col in columns) % 2
                self.assertEqual(value, int(i == j[::-1]))

    def test_P05_17_capped_semiring(self):
        def cap(x):
            return min(2, x)
        counts = {}
        for d, e in ((1, 3), (2, 2), (2, 3)):
            count = 0
            for ket, bra in split_pairs(d, e, 3, cap):
                self.assertIsNone(multiset_violation(ket, bra, cap), (ket, bra))
                count += 1
            counts[d, e] = count
        self.assertTrue(all(counts.values()))
        print("Capped split pairs checked", counts)
        # Without the ring-image test, the very same table would look
        # invariant in characteristic two. Find a concrete violating pair.
        def parity_mod_2(x):
            return x % 2
        witness = next(
            (ket, bra, failure)
            for ket, bra in split_pairs(2, 2, 2, parity_mod_2)
            if (failure := multiset_violation(ket, bra, parity_mod_2)) is not None
        )
        self.assertIsNotNone(witness)
        print("F2 multiset table rejected", witness)

    def test_P05_18_prime_thresholds(self):
        # R_p has third-coordinate difference one between the exceptional
        # value and its pairing sum. Check the nontrivial split equations.
        for p in (2, 3, 5, 7, 11):
            first = None
            for r in range(2, p + 1):
                divisibilities = []
                for mask in range(1, 1 << (r - 1)):
                    boundaries = [0] + [i + 1 for i in range(r-1) if mask & (1 << i)] + [r]
                    multiplicity = factorial(r)
                    for left, right in zip(boundaries, boundaries[1:]):
                        multiplicity //= factorial(right - left)
                    divisibilities.append(multiplicity % p == 0)
                if all(divisibilities):
                    first = r
                    break
            self.assertEqual(first, p)


if __name__ == "__main__":
    main(verbosity=2)
