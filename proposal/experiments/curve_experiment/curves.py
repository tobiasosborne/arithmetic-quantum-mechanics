#!/usr/bin/env python3
"""A blind four-setting decoder for two curves over F_3.

Uses only the Python standard library. Run python3 curves.py.
All phases are exponents of w = exp(2 pi i/3). The checker uses no floats.
The names of the four settings are known. Outcomes in each are shuffled.
"""

from collections import Counter
from itertools import product
from random import Random

P = 3
V = list(product(range(P), repeat=3))
N = len(V)
WORLD = {
    "f = X^3-X+1": (1, 2, 0),   # low coefficients first, leading one implicit
    "g = X^3-X^2+1": (1, 0, 2),
}


def require(condition, message):
    if not condition:
        raise AssertionError(message)


def mat(f):
    return tuple(tuple(f(i, j) % P for j in range(3)) for i in range(3))


def transpose(A):
    return mat(lambda i, j: A[j][i])


def sub(A, B):
    return mat(lambda i, j: A[i][j] - B[i][j])


def compose(A, B):
    return mat(lambda i, j: sum(A[i][k] * B[k][j] for k in range(3)))


def dot(v, w):
    return sum(a * b for a, b in zip(v, w)) % P


def eval_bilinear(A, x, y):
    return dot(x, tuple(dot(row, y) for row in A))


def det(A):
    a, b, c = A
    return sum(a[i] * (b[(i+1) % 3] * c[(i+2) % 3]
                      - b[(i+2) % 3] * c[(i+1) % 3]) for i in range(3)) % P


def inv(A):
    # Solve separately on all basis columns. No floating point inversion.
    columns = {tuple(dot(row, v) for row in A): v for v in V}
    require(len(columns) == N, "expected invertible matrix")
    return transpose(tuple(columns[e] for e in mat(lambda i, j: i == j)))


def build(poly):
    # l is the coefficient of X^2 in R = F_3[X]/poly.
    # B_ij=l(X^(i+j)), C_ij=l(X^(i+j+1)).
    L = [0, 0, 1]
    for _ in range(3):
        L.append(-dot(poly, L[-3:]) % P)
    B = mat(lambda i, j: L[i+j])
    C = mat(lambda i, j: L[i+j+1])
    require(all(det(A) for A in [B, C, sub(C, B)]), "pair not transverse")
    return B, C


def triple_check():
    # A common quadratic phase shifts all finite settings by the same form.
    # Fourier exchanges delta and zero, and sends A invertible to -inv(A).
    # These four reductions bring each retained triple to (delta,0,Q).
    def normalized(poly):
        B, C = build(poly)
        return (B, C, sub(C, B), sub(inv(B), inv(C)))

    left, right = map(normalized, WORLD.values())
    print("Certificates for ordered triples, M^t Q_second M = Q_first")
    for named, Q1, Q2 in zip(("D0B", "D0C", "DBC", "0BC"), left, right):
        M = next(M for M in product(V, repeat=3) if det(M) and
                 compose(transpose(M), compose(Q2, M)) == Q1)
        print(f"  {named}  M = {M}")


def observed_loops(poly, seed, character):
    # Prepare the four ray sets. A row is a scrambled delta outcome.
    # Every chirp basis entry has modulus 1/sqrt(N) and phase exponent
    # psi(x'Ax/2+k'x) with psi(z)=w^(character*z), 1/2 = 2 in F_3.
    B, C = build(poly)
    rng = Random(seed)
    xs = rng.sample(V, N)
    row_gauge = [rng.randrange(P) for _ in xs]
    tables = []
    for A in [mat(lambda i, j: 0), B, C]:
        ks = rng.sample(V, N)
        col_gauge = [rng.randrange(P) for _ in ks]
        U = [[(character * (2 * eval_bilinear(A, x, x) + dot(k, x))
               + row_gauge[i] + col_gauge[j]) % P for j, k in enumerate(ks)]
             for i, x in enumerate(xs)]
        tables.append(U)
    # Check every pair of bases is unbiased, in Eisenstein integers.
    for i, A in enumerate(tables):
        for j, D in enumerate(tables):
            for a, b in product(range(N), repeat=2):
                counts = Counter((D[x][b] - A[x][a]) % P for x in range(N))
                value = from_histogram(counts)
                target = N if i != j else (N**2 if a == b else 0)
                require(norm(value) == target, "orthonormality or MUB failure")
    # Keep only N^2 tr(P_x P_b P_o P_f0), o and f0 arbitrarily the first
    # outcomes in the scrambled D and Fourier settings. All gauges cancel.
    F = tables[0]
    return [
        [tuple((A[x][k]-A[0][k]+F[0][0]-F[x][0]) % P for k in range(N))
         for x in range(N)] for A in tables
    ]


def decode_loops(tables):
    # No polynomial, operator, scalar-field labels, or vector coordinates.
    F, HB, HC = tables
    lookup = {row: i for i, row in enumerate(F)}
    require(len(lookup) == N, "Fourier rows do not separate delta outcomes")
    plus = [[lookup[tuple((x+y) % P for x, y in zip(v, w))]
             for w in F] for v in F]

    def polarize(H):
        K = []
        for i in range(N):
            row = []
            for j in range(N):
                values = {(uv-u-v) % P for uv, u, v in
                          zip(H[plus[i][j]], H[i], H[j])}
                require(len(values) == 1, "polarization depends on ray")
                row.append(values.pop())
            K.append(row)
        return K

    return polarize(HB), polarize(HC)


class Extension:
    """Known scalar probes k=F_(3^r), independent of the hidden systems."""
    def __init__(self, r):
        # X, X^2+1, X^3-X-1
        self.r = r
        modulus = {1: (0,), 2: (1, 0), 3: (2, 2, 0)}[r]
        self.q = P**r
        self.elems = range(self.q)
        self.basis = [P**i for i in range(r)]
        ds = [[(x // a) % P for a in self.basis] for x in self.elems]

        def pack(v):
            return sum((x % P) * a for x, a in zip(v, self.basis))

        def multiply(a, b):
            terms = [0]*(2*r-1)
            for i, x in enumerate(ds[a]):
                for j, y in enumerate(ds[b]):
                    terms[i+j] += x*y
            for i in reversed(range(r, len(terms))):
                for j, c in enumerate(modulus):
                    terms[i-r+j] -= c * terms[i]
            return pack(terms)

        self.mul = [[multiply(a,b) for b in self.elems] for a in self.elems]
        self.add = [[pack([x+y for x, y in zip(ds[a], ds[b])]) for b in self.elems]
                    for a in self.elems]
        for x in range(1, self.q):
            require(len(set(self.mul[x])) == self.q, "extension is not a field")
        self.tr = [self.trace(x) for x in self.elems]
        require(set(self.tr) == {0, 1, 2}, "trace not onto prime field")

    def trace(self, x):
        out = 0
        for _ in range(self.r):
            out = self.add[out][x]
            x = self.mul[self.mul[x][x]][x]
        return out

    def trace_matrix(self, a, basis):
        return [[self.tr[self.mul[a][self.mul[x][y]]] for y in basis] for x in basis]


def from_histogram(h):
    # w^2=-1-w.
    return (h[0] - h[2], h[1] - h[2])


def norm(z):
    a, b = z
    return a*a + b*b - a*b


def decoded_counts(KB, KC, k, shift_basis=False):
    # Extension by repetitions of the same four settings. Tr(a e_i e_j)
    # is known auxiliary data. No f-dependent coefficients enter.
    r = k.r
    basis = k.basis.copy()
    if shift_basis:
        # Invertible triangular and scale changes of probe coordinates.
        for i in range(r-1):
            basis[i] = k.add[basis[i]][basis[i+1]]
        basis[-1] = k.mul[2][basis[-1]]
    H = k.trace_matrix(1, basis)
    As = [k.trace_matrix(a, basis) for a in k.elems]
    base = [0]*P
    hist = [[0]*P for _ in k.elems]
    # Collect KB,KC diagonals over the r-fold product of delta outcomes.
    flat = [x for row in H for x in row]
    for xs in product(range(N), repeat=r):
        b = [KB[x][y] for x in xs for y in xs]
        c = [KC[x][y] for x in xs for y in xs]
        base[dot(flat, b)] += 1
        h = dot(flat, c)
        for a, A in enumerate(As):
            exp = h - sum(A[i][j]*b[r*i+j] for i in range(r) for j in range(r))
            hist[a][exp % P] += 1
    G = from_histogram(base)
    require(norm(G) == k.q**3, "bad reference norm")
    minus_one = 1 if k.q % 4 == 1 else -1
    values = []
    for row in hist:
        z = from_histogram(row)
        if norm(z) == k.q * norm(G):
            values.append(0)  # root. The companion pencil has nullity one.
        else:
            require(z in (G, (-G[0], -G[1])), "unexpected normalized phase")
            values.append(minus_one * (1 if z == G else -1))
    return values, G


def independent_counts(poly, k):
    # Count y directly. This part has the hidden equation, and no loop data.
    result = []
    for x in k.elems:
        F = 1
        for c in reversed(poly):
            F = k.add[k.mul[x][F]][c]
        result.append(sum(k.mul[y][y] == F for y in k.elems)-1)
    return result


def forgotten_roles():
    # The two F3 worlds become equivalent after permuting the settings.
    # Start with (B,C,0,D) in world f. Subtract B, apply Fourier, then
    # add (C-B)^(-1). The standardized last two slopes are the pair below.
    B, C = build(next(iter(WORLD.values())))
    Q = inv(sub(C, B))
    zero = mat(lambda i, j: 0)
    slopes = sub(inv(B), sub(zero, Q)), Q
    M = ((1,1,2), (1,0,1), (1,1,1))
    require(det(M), "singular certificate")
    target = build(list(WORLD.values())[1])
    require(all(compose(transpose(M), compose(Y, M)) == X
                for X, Y in zip(slopes, target)), "setting erasure certificate")
    print("Setting roles matter. When forgotten, f:(B,C,0,D) maps to g:(D,0,B,C).")


def main():
    triple_check()
    forgotten_roles()
    for name, poly in WORLD.items():
        print(name)
        # Compare two scramblings, two nontrivial characters, two probe bases.
        cases = [decode_loops(observed_loops(poly, seed, character))
                 for seed, character in [(317, 1), (721, 2)]]
        Ns = []
        for r in (1, 2, 3):
            k = Extension(r)
            labels = independent_counts(poly, k)
            for idx, (KB, KC) in enumerate(cases):
                decoded, G = decoded_counts(KB, KC, k, shift_basis=bool(idx))
                require(decoded == labels, "decoded character differs from direct counting")
            count = 1 + k.q + sum(decoded)
            Ns.append(count)
            print(f"  F_{k.q}   eta counts = {dict(sorted(Counter(decoded).items()))}"
                  f"   points = {count}   Frobenius trace = {k.q+1-count}")
        n1, n2, n3 = Ns
        tr = 4-n1
        require(n2 == 10-(tr**2-6), "degree two recurrence failed")
        require(n3 == 28-(tr**3-9*tr), "degree three recurrence failed")
        term = "T" if tr == -1 else f"{-tr}T"
        print(f"  local numerator = 1 + {term} + 3T^2")
    print("PASS. All calculations exact, including the phase sums.")


if __name__ == "__main__":
    main()
