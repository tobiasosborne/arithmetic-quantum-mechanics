"""Finite controls for P06.16–17. Run directly with python3 -B.

The simulator stores the index in the basis before unpreparing its
uniform superposition. Thus the clean projection averages over labels
with flag zero. No spectral decomposition is used in the circuit.
"""

import math
import unittest


def carrier_transfer(pair_count, excitation):
    """Exact phase readout on the antisymmetric basis of a one-excitation bank."""
    if pair_count <= 0 or pair_count & (pair_count - 1):
        raise ValueError("use a power of two")
    bank = [0] * (2 * pair_count)
    bank[2 * excitation : 2 * excitation + 2] = [1, -1]
    bits = 0
    for bit in range(pair_count.bit_length() - 1):
        controlled = bank.copy()
        for pair in range(pair_count):
            if (pair >> bit) & 1:
                a = 2 * pair
                controlled[a], controlled[a + 1] = bank[a + 1], bank[a]
        # The two unnormalized branches of H-control-H.
        add = [x + y for x, y in zip(bank, controlled)]
        sub = [x - y for x, y in zip(bank, controlled)]
        if any(add) == any(sub):
            raise AssertionError("a label basis vector leaked into both branches")
        if any(sub):
            bits |= 1 << bit
        bank = [x // 2 for x in (sub if any(sub) else add)]
    for offset in range(2):
        j = 2 * bits + offset
        bank[offset], bank[j] = bank[j], bank[offset]
    return bits, bank


class SignedLabels:
    """Explicit selection unitary with two flag values per payload."""

    def __init__(self, matrix, m, scale):
        self.d = d = len(matrix)
        assert d and d & (d - 1) == 0
        assert scale and scale & (scale - 1) == 0
        self.scale = scale
        self.count = count = scale * (1 << m)
        labels = []
        self.rounded = []
        for i, row in enumerate(matrix):
            assert len(row) == d
            rounded_row = []
            for j, entry in enumerate(row):
                a, b = round(entry.real * (1 << m)), round(entry.imag * (1 << m))
                rounded_row.append(complex(a, b) / (1 << m))
                labels.extend([(i, j, 1 if a > 0 else -1)] * abs(a))
                labels.extend([(i, j, 1j if b > 0 else -1j)] * abs(b))
            self.rounded.append(rounded_row)
        if len(labels) > count:
            raise ValueError("insufficient normalization")
        labels.extend([None] * (count - len(labels)))
        # A table of complete signed permutations. Its inverse is the adjoint.
        self.moves = []
        for index, label in enumerate(labels):
            start = index * 2 * d
            for flag in (0, 1):
                for payload in range(d):
                    before = start + flag * d + payload
                    if label is None:
                        target, invalid, phase = payload, True, 1
                    else:
                        i, j, sign = label
                        target = payload ^ i ^ j
                        invalid = payload != j
                        phase = 1 if invalid else sign
                    after = start + (flag ^ invalid) * d + target
                    self.moves.append((before, after, phase))
        assert len({after for _, after, _ in self.moves}) == 2 * d * count

    def clean(self, x):
        assert len(x) == self.d
        return ([z / math.sqrt(self.count) for z in x] + [0j] * self.d) * self.count

    def read(self, state):
        return [
            sum(state[j :: 2 * self.d]) / math.sqrt(self.count)
            for j in range(self.d)
        ]

    def select(self, state, inverse=False):
        result = [0j] * len(state)
        if inverse:
            for src, dst, phase in self.moves:
                result[src] = state[dst] * phase.conjugate()
        else:
            for src, dst, phase in self.moves:
                result[dst] = state[src] * phase
        return result

    def reflect(self, state):
        """Apply I - 2P with P the clean projection."""
        twice = [2 * z for z in self.clean(self.read(state))]
        return [v - z for v, z in zip(state, twice)]

    def amplify(self, x):
        # Nearest odd integer to pi * scale / 2.
        a = round((math.pi * self.scale / 2 - 1) / 2)
        state = self.select(self.clean(x))
        for _ in range(a):
            first = self.reflect(state)
            back = self.select(first, inverse=True)
            state = self.select([-v for v in self.reflect(back)])
        return state


def apply_matrix(matrix, x):
    return [sum(a * b for a, b in zip(row, x)) for row in matrix]


def dist(x, y):
    assert len(x) == len(y)
    return math.sqrt(math.fsum(abs(a - b) ** 2 for a, b in zip(x, y)))


class ExchangeChecks(unittest.TestCase):
    def test_exact_carrier_labels(self):
        for size in (1, 2, 4, 8, 16, 32, 64):
            for j in range(size):
                label, bank = carrier_transfer(size, j)
                self.assertEqual(label, j)
                self.assertEqual(bank, [1, -1] + [0] * (2 * size - 2))

    def test_rectangular_corner_and_adjoint(self):
        matrix = [[0.5, 0.25j, 0, 0], [1, -0.5j, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0]]
        circuit = SignedLabels(matrix, m=2, scale=4)
        adjoint = [[z.conjugate() for z in row] for row in zip(*matrix)]
        for reverse, op in [(False, matrix), (True, adjoint)]:
            for j in range(4):
                x = [int(i == j) for i in range(4)]
                moved = circuit.select(circuit.clean(x), inverse=reverse)
                read = [4 * z for z in circuit.read(moved)]
                self.assertLess(dist(read, apply_matrix(op, x)), 1e-12)
                back = circuit.select(moved, inverse=not reverse)
                self.assertEqual(back, circuit.clean(x))
        with self.assertRaises(ValueError):
            SignedLabels(matrix, m=2, scale=2)

    def test_amplified_phase_and_work_error(self):
        # This unitary does not have dyadic entries. Compare full output
        # vectors with clean target vectors, including residual work.
        a = 1 / math.sqrt(2)
        unitary = [[a, 1j * a], [1j * a, a]]
        tolerance = 0.5
        circuit = SignedLabels(unitary, m=7, scale=16)
        inputs = [[1, 0], [0, 1], [a, -1j * a], [a, a]]
        errors = []
        for x in inputs:
            target = circuit.clean(apply_matrix(unitary, x))
            vector = circuit.amplify(x)
            self.assertLess(abs(dist(vector, [0] * len(vector)) - 1), 1e-11)
            errors.append(dist(vector, target))
        # The sum of the two squared column errors bounds the operator norm.
        self.assertLess(math.hypot(*errors[:2]), tolerance)
        self.assertLess(max(errors), tolerance)

    def test_repeated_scalar_preserves_relative_phase(self):
        circuit = SignedLabels([[-1, 0], [0, -1]], m=0, scale=32)
        x = [0.6, 0.8j]
        output = circuit.amplify(x)
        self.assertLess(dist(output, circuit.clean([-v for v in x])), 0.25)
        self.assertGreater(dist(output, circuit.clean(x)), 1.99)


if __name__ == "__main__":
    unittest.main()
