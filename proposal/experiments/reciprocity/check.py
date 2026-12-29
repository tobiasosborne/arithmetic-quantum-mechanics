"""Small exact checks for the marked Fourier comparison. Python 3.9+, no packages."""

from collections import Counter
from functools import lru_cache
from itertools import combinations, product
from math import gcd

PAIRS = ((3, 5), (3, 7), (5, 7))


# Integer polynomials in ascending powers. The recurrence z^n-1 = prod_{d|n} Phi_d
# makes the root-sum calculation independent of any Gauss sum or reciprocity law.
@lru_cache(None)
def cyclotomic(n):
    f = [-1] + [0] * (n - 1) + [1]
    for d in range(1, n):
        if n % d:
            continue
        divisor = cyclotomic(d)
        quotient = [0] * (len(f) - len(divisor) + 1)
        for k in reversed(range(len(quotient))):
            quotient[k] = f[k + len(divisor) - 1]
            for j, a in enumerate(divisor):
                f[k + j] -= quotient[k] * a
        assert not any(f)
        f = quotient
    return tuple(f)


def reduce_poly(n, coeffs):
    """The unique power-basis coordinates of sum_k coeffs[k] zeta_n^k."""
    phi = cyclotomic(n)
    v = list(coeffs)
    for k in reversed(range(len(v) - len(phi) + 1)):
        lead = v[k + len(phi) - 1]
        for j, a in enumerate(phi):
            v[k + j] -= lead * a
    return tuple(v[:len(phi) - 1])


def root_sum(n, exponents):
    v = [0] * n
    for e in exponents:
        v[e % n] += 1
    return reduce_poly(n, v)


def integer(n, value):
    return (value,) + (0,) * (len(cyclotomic(n)) - 2)


def scale(s, v):
    return tuple(s * x for x in v)


def units(n):
    return [t for t in range(n) if gcd(t, n) == 1]


def legendre(a, p):
    assert a % p
    return 1 if a % p in {t * t % p for t in range(1, p)} else -1


# A profile B is the list of exponents B[x] for a character zeta_n^B[x].
def global_profile(n, a):
    return tuple(a * x % n for x in range(n))


def local_profile(p, q, b, c):
    n = p * q
    return tuple((q * (b * x % p) + p * (c * x % q)) % n for x in range(n))


def gauss_terms(B):
    n = len(B)
    return tuple(B[x * x % n] for x in range(n))


def mixed_sum(G, L):
    n = len(G)
    g, ell = gauss_terms(G), gauss_terms(L)
    return root_sum(n, (x - y for x in g for y in ell))


def phase_sign(G, L):
    # Evaluate the unnormalised product S_G conjugate(S_L). No sign input.
    n = len(G)
    raw = mixed_sum(G, L)
    assert raw in (integer(n, n), integer(n, -n))
    return raw[0] // n


def vandermonde(B):
    """Unnormalised determinant via exact cyclic convolution of binomials."""
    n = len(B)
    v = [1] + [0] * (n - 1)
    for j, k in combinations(range(n), 2):
        v = [v[(r - B[k]) % n] - v[(r - B[j]) % n] for r in range(n)]
    return reduce_poly(n, v)


def column(B, t):
    # Rephase EVERY Fourier column to give it a positive diagonal entry.
    # This spoils the raw trace while leaving every measurement ray intact.
    n = len(B)
    theta = -B[t * t % n]
    return tuple((theta + B[x * t % n]) % n for x in range(n))


def ray(v):
    return tuple((e - v[0]) % len(v) for e in v)


def matching(G, L):
    n = len(G)
    lookup = {ray(column(G, t)): t for t in range(n)}
    perm = [lookup[ray(column(L, t))] for t in range(n)]
    assert sorted(perm) == list(range(n))
    return perm


def orientation(perm):
    return (-1) ** sum(a > b for a, b in combinations(perm, 2))


def six_state_sum(G, L):
    """Sum the six-state traces, with their common n^-3 removed."""
    n = len(G)
    g = [column(G, t) for t in range(n)]
    ell = [column(L, t) for t in range(n)]
    # <0|P_y^T|y> <y|h><h|x> <x|P_x^T|0>, including both transposes.
    return root_sum(n, (ell[y][y] - ell[y][0] + g[x][0] - g[x][x]
                        for x, y in product(range(n), repeat=2)))


def arm(B):
    """Simulate one work register and its reference using only phase exponents."""
    n = len(B)
    f = [column(B, t) for t in range(n)]
    assert all(f[t][t] == 0 for t in range(n))  # lifted trace = sqrt(n)
    assert mixed_sum(B, B) == integer(n, n)

    # Steering on the first half of sum_x |x,x> gives conjugate(f[t]).
    # Relabel the second half by y = -t*x, and discard the overall phase.
    loaded = set()
    for t in units(n):
        inv = pow(-t, -1, n)
        loaded.add(ray(tuple(-f[t][inv * y % n] for y in range(n))))
    assert loaded == {B}
    ref = loaded.pop()
    # kick[d] is the phase from |z> -> |z+d> on this reference.
    kick = []
    for d in range(n):
        ratios = {(ref[(z - d) % n] - ref[z]) % n for z in range(n)}
        assert len(ratios) == 1
        kick.append(ratios.pop())

    terms = gauss_terms(B)
    # Echo route using <x|P_x|0>, immune to the column phases.
    echo = [(f[x][x] - f[x][0]) % n for x in range(n)]
    assert tuple(echo) == terms

    # Divide out the common bra phase by subtracting the |0> path phase.
    corrected, ignored = [], []
    for t in range(n):
        terms_t = [kick[-x * x % n] - f[t][x] + f[t][0] for x in range(n)]
        ignored.extend(terms_t)
        corr = kick[-t * t * pow(4, -1, n) % n]
        fixed = [(e + corr) % n for e in terms_t]
        assert sorted(fixed) == sorted(terms)
        corrected.append(root_sum(n, fixed))
    # With no feed-forward the sum of all unnormalised amplitudes is n.
    assert root_sum(n, ignored) == integer(n, n)
    return corrected


def check_pair(p, q):
    n = p * q
    U = units(n)
    s = (p + q) % n
    expected = (-1) ** (((p - 1) // 2) * ((q - 1) // 2))
    symbols = legendre(q, p) * legendre(p, q)
    assert symbols == expected
    # Independent scalar phase calculation from the standard determinant.
    def k(m):
        return m * (m - 1) // 2

    assert (q * k(p) + p * k(q) - k(n)) % 4 == (0 if expected == 1 else 2)

    outcomes = 0
    matched = set()
    fixed_local, freely_local = Counter(), Counter()
    for a in U:
        G, L = global_profile(n, a), local_profile(p, q, a, a)
        perm = matching(G, L)
        assert perm == [s * t % n for t in range(n)]
        w = phase_sign(G, L)
        matched.add(w)
        assert w == orientation(perm) == symbols
        assert six_state_sum(G, L) == integer(n, w * n)
        dg = vandermonde(G)
        assert any(dg) and vandermonde(L) == scale(w, dg)
        g, ell = arm(G), arm(L)
        for t, u in product(range(n), repeat=2):
            assert g[t] == scale(w, ell[u])
            outcomes += 1

        # Restrict to the CRT direct factors instead of the marked embeddings.
        inherited = local_profile(p, q, a * pow(q, -1, p), a * pow(p, -1, q))
        assert inherited == G and phase_sign(G, inherited) == 1
        # Change only the global primitive character.
        v = phase_sign(G, local_profile(p, q, 1, 1))
        assert v == w * legendre(a, p) * legendre(a, q)
        fixed_local[v] += 1

    # All local generator choices give the SAME unordered Fourier rays.
    G = global_profile(n, 1)
    for b, c in product(units(p), units(q)):
        L = local_profile(p, q, b, c)
        perm = matching(G, L)
        w = phase_sign(G, L)
        assert w == orientation(perm) == expected * legendre(b, p) * legendre(c, q)
        freely_local[w] += 1
    assert freely_local == fixed_local == Counter({1: len(U) // 2, -1: len(U) // 2})

    assert len(matched) == 1
    print(f"({p},{q})  N={n}  s={s:2}  matched={len(U):2}  W={matched.pop():+d}"
          f"  corrected_pairs={outcomes:5}  CRT_inherited=+1"
          f"  global_only(+/-)={fixed_local[1]}/{fixed_local[-1]}"
          f"  local_free(+/-)={freely_local[1]}/{freely_local[-1]}")
    return len(U), outcomes


def main():
    if not __debug__:
        raise RuntimeError("Run without -O so the exact checks execute.")
    totals = [check_pair(p, q) for p, q in PAIRS]
    print(f"PASS  {sum(k for k, _ in totals)} matched primitive characters,"
          f" {sum(r for _, r in totals)} corrected joint outcomes.")
    print("Six-state X mean = W/N^4. Without feed-forward the control X mean is 1/N.")
    print("All root sums use integers in Z[z]/Phi_N. No tolerance or sampling.")
    print("Rephased raw trace ratio = +1 for every pair. Projector signs unchanged.")


if __name__ == "__main__":
    main()
