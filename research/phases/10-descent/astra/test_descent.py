"""Exact finite diagnostics for the proposed P10 comparisons.

Run with python3 -B research/phases/10-descent/astra/test_descent.py.
No class field theory or local-field package is used.
"""

from itertools import product
from unittest import TestCase, main


def add_mod(left, right, order):
    return tuple((a + b) % order for a, b in zip(left, right, strict=True))


def dyadic_entry(u, v):
    if v % 2:
        x = (u * pow(v, -1, 4)) % 4
        return (3 - x * x if u % 2 == 0 else x * x - 2) % 4
    x_inv = (v * pow(u, -1, 4)) % 4
    return (3 * x_inv * x_inv - 1) % 4


class ScalarDiagnostics(TestCase):
    def test_order_three_phase_and_gauge(self):
        # C3, trivial Z/3 coefficients and normalized cochains.
        # Pure states use exponents of exp(2 pi i / 3), with common
        # normalization implicit. Absent keys stand for zero amplitudes.
        n = 3
        pairs = list(product(range(1, n), repeat=2))
        boundary = set()
        for tail in product(range(n), repeat=n - 1):
            b = (0,) + tail
            boundary.add(tuple((b[g] + b[h] - b[(g+h) % n]) % n
                               for g, h in pairs))
        carry = tuple((g+h) // n for g, h in pairs)
        state = {}
        for j, b in product(range(n), boundary):
            shifted = add_mod(b, tuple(j*x for x in carry), n)
            self.assertNotIn(shifted, state)
            state[shifted] = -j % n
        self.assertEqual(len(state), 9)
        for word in product(range(n), repeat=len(pairs)):
            translated = {add_mod(k, word, n): e for k, e in state.items()}
            if word in state:
                j = -state[word] % n
                self.assertEqual(translated,
                                 {k: (e+j) % n for k, e in state.items()})
            else:
                self.assertTrue(state.keys().isdisjoint(translated))
        self.assertEqual(-state[carry] % n, 1)
        self.assertEqual(-state[tuple(-x % n for x in carry)] % n, 2)

    def test_right_multiplication_sign(self):
        # In a degree-n carry algebra, S_g acts on the right by e^(-g).
        # Relative powers of pi left over after reduction give the
        # semilinear discrepancy. Its inverse must be the carry.
        for n in (2, 3, 5):
            for i, g, h in product(range(n), repeat=3):
                x_first, r = divmod(i-h, n)
                x_second, s = divmod(r-g, n)
                direct, t = divmod(i-((g+h) % n), n)
                self.assertEqual(s, t)
                self.assertEqual(direct - x_first - x_second, (g+h) // n)

    def test_primitive_dyadic_pairs(self):
        state = (0, 1, 0, -1)
        count = 0
        for u, v in product(range(4), repeat=2):
            if (u | v) % 2 == 0:
                continue
            count += 1
            a = dyadic_entry(u, v)
            self.assertEqual(dyadic_entry(3*u, 3*v), a)
            translated = [0] * 4
            for j, amplitude in enumerate(state):
                translated[a*j % 4] = amplitude
            self.assertEqual(tuple(translated), tuple(-x for x in state))
            self.assertEqual(a*a % 4, 1)
        self.assertEqual(count, 12)

    def test_odd_unit_charts(self):
        for p in (3, 5, 7, 11, 13):
            for u, v in product(range(p), repeat=2):
                if not (u or v):
                    continue
                if v:
                    x = u * pow(v, -1, p) % p
                    entry = (3-x*x) % p or (x*x-2) % p
                else:
                    entry = (3*(v*pow(u, -1, p))**2-1) % p
                self.assertEqual({entry*j % p for j in range(1, p)},
                                 set(range(1, p)))



class LinkedDiagnostics(TestCase):
    def test_idle_reference_and_common_frame(self):
        # F4 = F2[a] / (a^2 + a + 1), represented by coefficient bits.
        def mul(x, y):
            return ((x if y & 1 else 0)
                    ^ (((x << 1) ^ (7 if x & 2 else 0)) if y & 2 else 0))

        def group_product(g, h):
            a, b, c = g
            x, y, z = h
            return a ^ x, b ^ y, c ^ z ^ mul(a, y)

        def act(x, frame):
            rho = (x, 0, mul(x, x))
            sigma_inverse = (x, 0, 0)
            return group_product(group_product(rho, frame), sigma_inverse)

        frames = set(product(range(4), repeat=3))
        solutions = []
        for x in range(4):
            self.assertEqual({act(x, t) for t in frames}, frames)
            solutions.append({t for t in frames if act(x, t) == t})
        self.assertEqual([len(s) for s in solutions], [64, 16, 16, 16])
        self.assertEqual(solutions[1] & solutions[2], set())
        # Omitting the idle leg only tests equality of the two outputs.
        self.assertEqual(sum(act(1, t) == act(2, t) for t in frames), 16)


if __name__ == "__main__":
    main()
