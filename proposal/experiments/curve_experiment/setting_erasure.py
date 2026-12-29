#!/usr/bin/env python3
"""Can the four settings themselves be anonymous? Exact experiment over F5.

Run with Python 3 and NumPy. Uses exact integer arithmetic throughout.
All phases are exponents of w=exp(2*pi*i/5). Outcome labels are independent.
"""

from itertools import product, permutations, combinations

import numpy as np


p = 5
N = p**3
V = np.array(list(product(range(p), repeat=3)), dtype=np.int64)
WORLDS = {
    "f = X^3+2X^2+1": (1, 0, 2),
    "g = X^3+4X^2+3X+1": (1, 3, 4),
}


def require(test, message):
    if not test:
        raise AssertionError(message)


def forms(poly):
    coeff = [0, 0, 1]
    for _ in range(3):
        coeff.append(-sum(i*j for i, j in zip(coeff[-3:], poly)) % p)
    B = np.array([[coeff[i+j] for j in range(3)] for i in range(3)])
    C = np.array([[coeff[i+j+1] for j in range(3)] for i in range(3)])
    return B, C


def inverse(R):
    table = {tuple(R @ x % p): x for x in V}
    require(len(table) == N, "expected invertible form")
    return np.stack([table[tuple(e)] for e in np.eye(3, dtype=int)]).T


def triple_certificate(A, D):
    # Find M with M^t D M = A. Invertibility follows as A is invertible.
    Gram = V @ D @ V.T % p
    diagonal = np.diag(Gram)
    option = [np.where(diagonal == a)[0] for a in np.diag(A)]
    for i, j in product(*option[:2]):
        if Gram[i, j] != A[0, 1]:
            continue
        for k in option[2]:
            if (Gram[i, k], Gram[j, k]) == (A[0, 2], A[1, 2]):
                M = V[[i, j, k]].T
                require(np.array_equal(M.T @ D @ M % p, A), "bad congruence")
                return M
    raise AssertionError("triple is inequivalent")


def triples(poly):
    B, C = forms(poly)
    # A common quadratic phase subtracts the same slope from all finite
    # settings. Fourier swaps D and 0, sending every invertible A to -A^{-1}.
    return B, C, (C-B) % p, (inverse(B)-inverse(C)) % p


def transition_data(poly, character, seed):
    """Build scrambled ray sets, then compute exact relative overlap phases.

    For each ordered pair X,Y return h_xy modulo an overall pair factor.
    h_xy records <x|y> / <x0|y0> = w^h_xy up to per-ray gauge.
    """
    B, C = forms(poly)
    rng = np.random.default_rng(seed)
    perm = [rng.permutation(N) for _ in range(4)]
    row_gauge = rng.integers(p, size=(N, 1))
    # The common diagonal unitary and independent ray phases are arbitrary.
    # D is the coordinate basis. Other columns are 1/sqrt(N) times phases.
    phases = {}
    for idx, A in enumerate([np.zeros((3, 3), dtype=int), B, C], 1):
        half = pow(2, -1, p)
        chirp = half * ((V @ A) * V).sum(axis=1, keepdims=True)
        U = character * (chirp + V @ V[perm[idx]].T)
        phases[idx] = (U + row_gauge + rng.integers(p, size=(1, N))) % p
    data = {}
    delta_phase = rng.integers(p, size=(N, 1))
    for j in (1, 2, 3):
        data[0, j] = (phases[j][perm[0]] - delta_phase) % p
    for i, j in combinations((1, 2, 3), 2):
        # Exponents of the N summands of each overlap. No evaluation in C.
        exps = (phases[j][:, None, :]-phases[i][:, :, None]) % p
        H = np.stack([(exps == k).sum(axis=0) for k in range(p)])
        ref = H[:, 0, 0]
        # All overlaps are unbiased if |sum_k ref[k] w^k|^2=N and each
        # of the N^2 histograms differs from ref by a cyclic shift.
        ac = [int(ref @ np.roll(ref, t)) for t in range(p)]
        require(all(ac[0]-x == N for x in ac[1:]), "wrong overlap magnitude")
        matches = np.stack([(H == np.roll(ref, k)[:, None, None]).all(axis=0)
                            for k in range(p)])
        require((matches.sum(axis=0) == 1).all(), "relative phase unresolved")
        data[i, j] = matches.argmax(axis=0)
    for (i, j), E in list(data.items()):
        data[j, i] = (-E.T) % p
    return data


def decode(data, roles):
    # The blind decoder gets only overlaps. Choice of origin and one
    # Fourier ray are arbitrary. No curve, hidden coordinates or matrices.
    D, F, B, C = roles

    def phase(S):
        # N^2 tr(P_x P_b P_o P_f0) = w^phase(x,b).
        M = data[D, S]-data[D, F][:, :1]
        return (M - M[:1, :]) % p

    rows = phase(F)
    # Pointwise row products define additive coordinates up to GL(3,F5).
    # Three separating columns suffice, learned by rank growth.
    chosen = []
    for j in range(N):
        cand = chosen + [j]
        if len(set(map(tuple, rows[:, cand]))) > p**len(chosen):
            chosen = cand
        if p**len(chosen) == N:
            break
    require(len(chosen) == 3, "missing Fourier coordinates")
    X = rows[:, chosen]
    index = np.empty((p,)*3, dtype=int)
    index[tuple(X.T)] = np.arange(N)
    add = index[tuple(((X[:, None, :]+X[None, :, :]) % p).transpose(2, 0, 1))]
    # Check every column, including the ones omitted in the coordinate choice.
    require(np.array_equal(rows[add], (rows[:,None,:]+rows[None,:,:]) % p),
            "Fourier multiplication failed")

    def polarize(S):
        H = phase(S)
        K = (H[add] - H[:, None, :] - H[None, :, :]) % p
        require((K == K[:, :, :1]).all(), "polarization depends on ray")
        return K[:, :, 0]

    KB, KC = polarize(B), polarize(C)
    # Choose any learned coordinate basis; every determinant ratio below
    # is invariant under the simultaneous congruence changing this basis.
    ids = index[tuple(np.eye(3, dtype=int))]
    b, c = KB[np.ix_(ids,ids)], KC[np.ix_(ids,ids)]

    def det(A):
        a,b,c = A
        return int(a @ np.cross(b,c)) % p

    # F(X,Y)=XY(X-Y) det(XB-YC)/det(B). Normalize by the sum of F on
    # the three harmonic points. This requires L!=0, tested explicitly.
    L = 2*(det(2*b-c)+det(-b-c)-det(b-2*c))*pow(det(b), -1, p) % p
    require(L != 0, "harmonic normalization is undefined")
    return KB, KC, L


def histogram(z):
    # Coefficients in Z[w] with 1+w+w^2+w^3+w^4=0.
    h = np.bincount((z % p).ravel(), minlength=p)
    return h[:-1]-h[-1]


def relative_gauss(C, B):
    z = histogram(C)
    if np.array_equal(z, B):
        return 1
    if np.array_equal(z, -B):
        return -1
    raise AssertionError("unexpected zero or phase")


def from_pairs(KB, KC, L):
    # K_2=F5[u]/(u^2-2) with basis 1,u.
    # Tr(aa'+u^2 bb') = 2aa'+4bb'. For a+bu use [[2a,4b],[4b,4a]].
    b, c = np.diag(KB), np.diag(KC)
    ref = histogram(b)
    sig1 = [relative_gauss(c-a*b, ref) for a in range(p)]
    h = 2*b[:, None]+4*b[None, :]
    j = 2*c[:, None]+4*c[None, :]
    ref = histogram(h)
    sig2 = [relative_gauss(j-(a*h+8*d*KB), ref)
            for a, d in product(range(p), repeat=2)]
    # eta(-1) = +1 for both probe fields. Curves y^2=h and y^2=x(x-1)h
    # are monic with odd degree, so add one point at infinity to each.
    chi = lambda z: {0:0, 1:1, 4:-1}[z**2 % p]
    w1 = [chi(a*(a-1)) for a in range(p)]
    w2 = [chi((a*a-2*d*d)*((a-1)**2-2*d*d)) for a,d in product(range(p), repeat=2)]
    t1 = sum(x*y for x,y in zip(sig1,w1))
    t2 = sum(x*y for x,y in zip(sig2,w2))
    # Every nonzero element of F5 is square over F25.
    return ((6+sum(sig1), 26+sum(sig2)), (6+t1, 26+t2), (6+chi(L)*t1, 26+t2))


def count_direct(poly):
    # Independent reference, direct count over F5 and F25 using u^2=2.
    def mul(x, y):
        a,b = x
        c,d = y
        return ((a*c+2*b*d) % p, (a*d+b*c) % p)

    def add(x, c):
        return ((x[0]+c) % p, x[1])

    ns = [[], [], []]
    c,b,a = poly
    L = 6*(2+a-b-2*c) % p
    require(L != 0, "direct reference cannot be normalized")
    for size in (1, 5):
        points = list(product(range(p), range(size)))
        for i in (0, 1, 2):
            count = 1
            for x in points:
                h = (1, 0)
                for c in reversed(poly):
                    h = add(mul(h, x), c)
                require(h != (0,0), "cubic should be irreducible")
                v = h if i == 0 else mul(mul(h,x),add(x,-1))
                if i == 2:
                    v = mul(v, (pow(L,-1,p),0))
                count += sum(mul(y,y) == v for y in points)
            ns[i].append(count)
    return tuple(map(tuple, ns))


def main():
    left, right = map(triples, WORLDS.values())
    print("Certificates M, one per triple, M^t Q_second M = Q_first")
    for name, a, b in zip(("D0B", "D0C", "DBC", "0BC"), left, right):
        print(name, triple_certificate(a, b).tolist())
    for name, poly in WORLDS.items():
        expected = count_direct(poly)
        print(name)
        for char in range(1, p):
            data = transition_data(poly, char, seed=753+char)
            decoded = {from_pairs(*decode(data, roles)) for roles in permutations(range(4))}
            require(decoded == {expected}, f"setting erasure changed counts {decoded}")
        print("  All 24 setting assignments, all four characters and shuffled outcomes agree.")
        (e1,e2), *g2 = expected
        print(f"  Elliptic point counts over F5 and F25: {e1}, {e2}")
        for label,(n1,n2) in zip(("monic", "harmonically normalized"), g2):
            print(f"  Genus-2 ({label}) point counts over F5 and F25: {n1}, {n2}")
            a = 6 - n1
            require((a*a+n2-26)%2 == 0, "nonintegral numerator coefficient")
            b = (a*a+n2-26)//2
            print(f"  Genus-2 numerator coefficients: {[1,-a,b,-p*a,p*p]}")
    print("PASS. Exact finite check. The two examples differ after full setting erasure.")


if __name__ == "__main__":
    main()
