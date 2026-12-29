#!/usr/bin/env python3
"""Exact finite tests for ordered and unmarked four-measurement reconstruction.

Run with Python >= 3.9. Only the standard library is needed.
All phases are represented by integer exponents modulo p. A common amplitude
p^(-3/2) is understood for every non-coordinate basis ray.
"""

from collections import Counter
from itertools import combinations, permutations, product
from random import Random


def require(condition, message):
    if not condition:
        raise ArithmeticError(message)


def dot(v, w):
    return sum(x * y for x, y in zip(v, w))


def transpose(A):
    return tuple(zip(*A))


def mv(A, x, p=0):
    v = tuple(dot(row, x) for row in A)
    return tuple(a % p for a in v) if p else v


def mm(A, B, p=0):
    return transpose(tuple(mv(A, col, p) for col in transpose(B)))


def combine(A, B, scalar=1, p=0):
    result = tuple(tuple(a + scalar * b for a, b in zip(row, col))
                   for row, col in zip(A, B))
    return reduce_matrix(result, p) if p else result


def reduce_matrix(A, p):
    return tuple(tuple(x % p for x in row) for row in A)


def pullback(A, M, p=0):
    return mm(transpose(M), mm(A, M, p), p)


def determinant(A):
    (a,b,c),(d,e,f),(g,h,i) = A
    return a*(e*i-f*h) - b*(d*i-f*g) + c*(d*h-e*g)


def inverse(A, p):
    rows = [list(row + unit) for row, unit in zip(A, I)]
    for j in range(3):
        k = next(i for i in range(j, 3) if rows[i][j] % p)
        rows[j], rows[k] = rows[k], rows[j]
        d = pow(rows[j][j], -1, p)
        rows[j] = [d*a % p for a in rows[j]]
        for k in range(3):
            if k != j:
                rows[k] = [(a - rows[k][j] * b) % p
                           for a, b in zip(rows[k], rows[j])]
    return tuple(tuple(r[3:]) for r in rows)


I = ((1,0,0), (0,1,0), (0,0,1))
ZERO = ((0,0,0),)*3


def forms(poly):
    """Coefficients of a monic cubic are stored constant first, omitting 1."""
    d,c,b = poly
    T = ((0,0,-d), (1,0,-c), (0,1,-b))
    B = ((0,0,1), (0,1,-b), (1,-b,b*b-c))
    C = mm(B, T)
    require(C == transpose(C), "pencil is not symmetric")
    return B, C, T


def charpoly(A, p):
    tr = sum(A[j][j] for j in range(3))
    tr2 = sum(A[i][j] * A[j][i] for i in range(3) for j in range(3))
    return (-determinant(A) % p, (tr*tr-tr2)*pow(2,-1,p) % p, -tr % p)


def J(A,p):
    """The S3-invariant rational function of the ordered ratio."""
    A2 = mm(A,A,p)
    D = combine(A, I, -1, p)
    N = combine(A2, D, -1, p)
    return mm(mm(N, mm(N,N,p), p), inverse(mm(A2, mm(D,D,p), p),p),p)


def normalize(labels, p):
    """Send first two settings to infinity, zero by chart changes."""
    first = labels[0]
    if first is not None:
        labels = [None] + [ZERO if Q is None else
                          combine(ZERO, inverse(combine(Q,first,-1,p),p),-1,p)
                          for Q in labels[1:]]
    return [combine(Q, labels[1], -1, p) for Q in labels[2:]]


def ordered_deck(poly, p):
    B,C,T = forms(poly)
    labels = [None, ZERO, B, C]
    raw = Counter()
    invariant = Counter()
    for perm in permutations(labels):
        Bp,Cp = normalize(perm,p)
        S = mm(inverse(Bp,p),Cp,p)
        raw[charpoly(S,p)] += 1
        invariant[charpoly(J(S,p),p)] += 1
    U = combine(I,T,-1,p)
    V = inverse(T,p)
    orbits = [T, U, V, inverse(U,p), combine(I,V,-1,p),
              inverse(combine(I,V,-1,p),p)]
    require(raw == Counter({k:4*n for k,n in Counter(
                    charpoly(A,p) for A in orbits).items()}), "wrong S3 packet")
    require(invariant == Counter({charpoly(J(T,p),p):24}), "J depends on order")
    return raw, next(iter(invariant))


def cubic_data(poly,p):
    d,c,b = poly
    discriminant = b*b*c*c - 4*c**3 - 4*b**3*d - 27*d*d + 18*b*c*d
    require(discriminant % p, "bad reduction")
    values = [((x+b)*x*x + c*x + d) % p for x in range(p)]
    count = 1 + sum(y*y % p == v for v in values for y in range(p))
    return count, p+1-count, values.count(0)


def phase(Q, x, k, p):
    return (pow(2, -1, p) * dot(x, mv(Q,x)) + dot(k,x)) % p


def check_monomial_unitary(p, f, g, M, m):
    """U|x> = zeta^(M x . D M x/2) |M x> from g to f.

    m gives the permutation of the three finite settings. D is the image
    of setting zero. The outcome k becomes (M^{-1})^T k.
    """
    Bf,Cf,Tf = forms(f)
    Bg,Cg,Tg = forms(g)
    f_slopes = [ZERO,Bf,Cf]
    g_slopes = [ZERO,Bg,Cg]
    D = f_slopes[m[0]]
    require(abs(determinant(M)) == 1, "M not unimodular")
    for j,Q in enumerate(g_slopes):
        Q1 = combine(f_slopes[m[j]],D,-1)
        require(pullback(Q1,M) == Q, "integral congruence failed")
    V = list(product(range(p),repeat=3))
    Udual = transpose(inverse(M,p))
    require(len({mv(M,x,p) for x in V}) == len(V), "nonbijective delta map")
    for x in V:
        y = mv(M,x,p)
        correction = phase(D,y,(0,0,0),p)
        for k in V:
            h = mv(Udual,k,p)
            for i,Q in enumerate(g_slopes):
                LHS = (correction + phase(Q,x,k,p)) % p
                RHS = phase(f_slopes[m[i]], y,h,p)
                require(LHS == RHS, "coherent phase mismatch")
    return 3*len(V)**2


def congruence(A,B,p):
    """Solve M^t A M = B directly for 3 by 3 nonsingular forms."""
    V = list(product(range(p),repeat=3))[1:]
    AV = {x:mv(A,x,p) for x in V}
    by_norm = {i:[x for x in V if dot(x,AV[x]) % p == i] for i in range(p)}
    def solve(cols):
        i = len(cols)
        if i == 3:
            M = transpose(cols)
            require(determinant(M) % p and pullback(A,M,p)==B, "bad isometry")
            return M
        for x in by_norm[B[i][i]]:
            if all(dot(z,AV[x]) % p == B[i][j] for j,z in enumerate(cols)):
                got = solve(cols+[x])
                if got is not None:
                    return got
        return None
    return solve([])


def matching_triples(p, f, g):
    A = [None, ZERO, *forms(f)[:2]]
    B = [None, ZERO, *forms(g)[:2]]
    return [indices for indices in combinations(range(4),3)
            if congruence(normalize([A[i] for i in indices],p)[0],
                          normalize([B[i] for i in indices],p)[0],p) is not None]


def scrambled_loops(poly,p,rng):
    """Generate exact four-projector loops with independently scrambled rays.

    Delta rows and Fourier columns have a random ordering. All bases have
    independent phase gauges on each outcome, and a common phase at each
    coordinate. No labels from this function are passed to the decoder.
    """
    B,C,T = forms(poly)
    V = list(product(range(p),repeat=3))
    rng.shuffle(V)
    row_gauges = [rng.randrange(p) for x in V]
    def make_column(S,k):
        r = rng.randrange(p)
        return [(phase(S,x,k,p)+r+a) % p for x,a in zip(V,row_gauges)]
    F = [make_column(ZERO,k) for k in V]
    rng.shuffle(F)
    def loop(v):
        # Exponent of |V|^2 Tr(P_x P_v P_origin P_reference).
        return tuple((a-v[0]+F[0][0]-b) % p for a,b in zip(v,F[0]))
    return transpose([loop(col) for col in F]),loop(make_column(B,rng.choice(V))), \
           loop(make_column(C,rng.choice(V)))


def decode(p,rows,b,c):
    """Decode T as an additive permutation by matching polarizations."""
    N = len(b)
    index = {x:i for i,x in enumerate(rows)}
    require(len(index) == N, "delta points are not separated")
    plus = [[index[tuple((a+d)%p for a,d in zip(x,y))] for y in rows] for x in rows]
    def polarized(l):
        return [tuple((l[plus[x][y]] - l[x] - l[y]) % p for x in range(N))
                for y in range(N)]
    Bcols = {v:i for i,v in enumerate(polarized(b))}
    require(len(Bcols) == N,"degenerate B")
    T = [Bcols[v] for v in polarized(c)]
    require(all(T[plus[x][y]]==plus[T[x]][T[y]] for x in range(N) for y in range(N)),
            "decoded T is not additive")
    def multiple(x,a):
        z=0
        for _ in range(a):
            z=plus[z][x]
        return z
    mul = [[multiple(i,a) for a in range(p)] for i in range(N)]
    def annihilates(d,c,b):
        for i in range(N):
            j,k,l = T[i],T[T[i]],T[T[T[i]]]
            if plus[plus[mul[i][d]][mul[j][c]]][plus[mul[k][b]][l]] != 0:
                return False
        return True
    candidates = [s for s in product(range(p),repeat=3) if annihilates(*s)]
    require(len(candidates)==1, "not a cyclic cubic pencil")
    return candidates[0]


def integral_J_check(T, coeffs, denominator):
    """Compare two degree-at-most-three polynomials at four integer inputs."""
    U = combine(T,I,-1)
    T2 = mm(T,T)
    N = combine(T2,U,-1)
    A = mm(N,mm(N,N))
    D = mm(T2,mm(U,U))
    require(determinant(D)==denominator, "wrong integral leading coefficient")
    for x in (-1,0,1,2):
        xD_minus_A = combine(combine(ZERO,D,x),A,-1)
        require(determinant(xD_minus_A) == denominator*x**3 +
                sum(a*x**i for i,a in enumerate(coeffs)), "wrong integral J polynomial")


def run(name,p,f,g,M,m,h_integral,h_denominator):
    print(name, "p =",p)
    integral_J_check(forms(f)[2],h_integral,h_denominator)
    integral_J_check(forms(g)[2],h_integral,h_denominator)
    print("  integral J polynomial verified for both cubics")
    print("  phase equalities verified =",check_monomial_unitary(p,f,g,M,m))
    triples = matching_triples(p,f,g)
    print("  corresponding ordered triples matched =",len(triples),"of 4")
    rng = Random(737)
    for poly in (f,g):
        found = decode(p,*scrambled_loops(poly,p,rng))
        require(found == tuple(x%p for x in poly), "scrambled decoder failed")
        n,a,roots = cubic_data(found,p)
        require(roots==0, "chosen cubic should be irreducible")
        print("  ordered cubic (constant to quadratic) =",found,
              "points =",n, "trace =",a)
    deck,H = ordered_deck(f,p)
    require((deck,H)==ordered_deck(g,p),"unmarked packets disagree")
    require(H==tuple(x*pow(h_denominator,-1,p)%p for x in h_integral),"wrong H")
    print("  24 orders, trace packet =",sorted(Counter(
          cubic_data(poly,p)[1] for poly,mult in deck.items() for _ in range(mult)).items()))
    print("  J characteristic polynomial =",H,"points, trace =",cubic_data(H,p)[:2])
    if name=="cyclic":
        require(len(triples)==4,"not every ordered triple matched")
        require(cubic_data(f,p)[1]==1 and cubic_data(g,p)[1]==-3,"bad cyclic counts")
    else:
        require(cubic_data(f,p)[1]==1 and cubic_data(g,p)[1]==3,"bad reciprocal counts")


if __name__=="__main__":
    run("reciprocal", 3, (-1,0,1), (-1,-1,0),
        ((1,0,1),(0,1,1),(0,1,0)), (0,2,1), (-343,167,-25),1)
    run("cyclic",5, (4,-5,-1), (1,-2,-4),
        ((1,5,21),(0,0,1),(0,-1,-4)), (1,2,0), (-21952,6336,-573),16)
    print("PASS")
