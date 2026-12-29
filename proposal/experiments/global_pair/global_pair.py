#!/usr/bin/env python3
"""Finite checks for the four-basis genus-one example.

Usage: python3 global_pair.py
Needs Python 3 and SymPy (for exact 3x3 matrix arithmetic).
No external data. All phase calculations are in integers modulo three.
"""
from collections import Counter
from itertools import permutations, product
from random import Random

from sympy import Matrix, eye, zeros


def require(ok, msg):
    if not ok:
        raise ArithmeticError(msg)


def f(a, x):
    return x**3 + a*x**2 - (a+1)*x + 1


def disc(a):
    b = -a-1
    return a*a*b*b - 4*b**3 - 4*a**3 - 27 + 18*a*b


def matrices(a):
    b = -a-1
    M = Matrix([[0, 0, -1], [1, 0, -b], [0, 1, -a]])
    B = Matrix([[0, 0, 1], [0, 1, -a], [1, -a, a*a-b]])
    C = B*M
    require(C == C.T and B == B.T, "nonsymmetric")
    require(M.charpoly().all_coeffs() == [1, a, b, 1], "companion")
    require(M**3+a*M**2+b*M+eye(3) == zeros(3), "regular action")
    require(Matrix.hstack(eye(3)[:, 0], M[:, 0], (M**2)[:, 0]) == eye(3),
            "cyclic vector")
    return B, C


def primitive_plane(G):
    """Integral congruence given an isotropic coordinate with a unit pairing."""
    i, j, m = next((i, j, m) for i, j, m in permutations(range(3))
                   if G[i, i] == 0 and abs(G[i, j]) == 1)
    e, h, z = (eye(3)[:, r] for r in (i, j, m))
    h = G[i, j]*h
    pair = lambda x, y: (x.T*G*y)[0]
    z = z-pair(e, z)*h
    z = z-pair(h, z)*e
    H, K = pair(h, h), pair(z, z)
    require(K == -G.det() and abs(K) == 1, "wrong discriminant")
    delta = H % 2
    h = h+delta*z-((H+delta**2*K)//2)*e
    z = z-delta*K*e
    P = Matrix.hstack(e, h, z)
    require(abs(P.det()) == 1, "nonintegral change of basis")
    require(P.T*G*P == Matrix([[0, 1, 0], [1, 0, 0], [0, 0, K]]),
            "plane normalization")
    return P


def triple_certificates(a):
    B, C = matrices(a)
    F = [B, C, C-B, B.inv()-C.inv()]
    require([Q.det() for Q in F] == [-1, 1, 1, -1], "triple determinants")
    maps = [primitive_plane(Q) for Q in F[:3]]
    maps += [primitive_plane(F[3].inv()).inv().T]
    for Q, P in zip(F, maps):
        require(P.T*Q*P == Matrix([[0, 1, 0], [1, 0, 0], [0, 0, -Q.det()]]),
                "certificate")
    return F, maps


def triple_tests():
    base, base_maps = triple_certificates(0)
    for a in range(-24, 25):
        forms, maps = triple_certificates(a)
        for Q, P, ref, U in zip(forms, maps, base, base_maps):
            A = P*U.inv()
            require(abs(A.det()) == 1 and A.T*Q*A == ref, "wrong triple map")
    print("Integral certificates at 49 parameters, four triples each: PASS")
    for a in (0, 1, -1):
        print(f"a={a:2d}  cubic discriminant={disc(a):3d}"
              f"  f(0)={f(a,0)}  f(1)={f(a,1)}")
    for a in (1, -1):
        _, maps = triple_certificates(a)
        print(f"Changes A with A^T Q_{a} A = Q_0"
              " for B,C,C-B,B^(-1)-C^(-1):")
        for P,U in zip(maps,base_maps):
            print("  ",(P*U.inv()).tolist())


def reorder_tests():
    """For all 24 permutations, normalize the first two contexts."""
    prime = 3
    for a in (0, 1, -1):
        B, C = matrices(a)
        contexts = [None, zeros(3), B, C]
        roots = Counter()
        for perm in permutations(range(4)):
            qs = [contexts[i] for i in perm]
            first = qs[0]
            if first is not None:
                # Translate first to zero, then Fourier inversion.
                qs = [zeros(3) if v is None else None if v==first
                      else -(v-first).inv_mod(prime) for v in qs]
            # Now first is delta. Translate the second to standard Fourier.
            Y, Z = [(v-qs[1]) % prime for v in qs[2:]]
            T = Y.inv_mod(prime)*Z
            nr = sum((T-x*eye(3)).det() % prime == 0 for x in range(prime))
            roots[nr] += 1
        require(roots == {int(a == 1):24}, "unexpected relative spectrum")
        print(f"a={a:2d}  F3 eigenvalue counts over 24 reorderings: {dict(roots)}")
    # For the reciprocal pair the ordering really matters.
    B, C = matrices(0)
    J, K = matrices(-1)
    # Reorder (delta,0,J,K) to (J,K,0,delta), subtract J, invert,
    # then subtract the second transformed slope.
    Q, S = J.inv()+(K-J).inv(), (K-J).inv()
    for entries in product(range(3), repeat=9):
        A = Matrix(3,3,entries)
        if (A.T*Q*A-B) % 3 == zeros(3) and (A.T*S*A-C) % 3 == zeros(3):
            require(A.det() % 3 != 0, "singular reorder map")
            print("a=-1 agrees with a=0 over F3 if settings may be reordered.")
            print("  Reorder (2,3,1,0), congruence", A.tolist())
            return
    raise ArithmeticError("expected a permutation equivalence")


def vecdot(v, w):
    return sum(x*y for x,y in zip(v,w)) % 3


def vectors(S, rng):
    """Values of d^(1/2) <x|S,k> are cube roots. Return exponents."""
    V = list(product(range(3), repeat=3))
    rows = []
    S = [[int(v) for v in r] for r in S.tolist()]
    for k in V:
        phase = rng.randrange(3)
        row = []
        for x in V:
            y = [vecdot(r,x) for r in S]
            row.append((2*vecdot(x,y)+vecdot(k,x)+phase) % 3)
        rows.append(row)
    rng.shuffle(rows)
    return rows


def z3(hist):
    """Exactly reduce an integral sum of powers of z, z^2+z+1=0."""
    return hist[0]-hist[2],hist[1]-hist[2]


def znorm(x):
    return x[0]**2-x[0]*x[1]+x[1]**2


def loop_measurement(F, B, C, rng):
    """No polynomial, arithmetic label, or hidden multiplication table enters."""
    d = len(F)
    o = rng.randrange(d)
    R = rng.choice(F)
    # h_G(x) = d^2 Tr(P_x G P_o R), stored by exponents, arbitrary delta phases.
    def h(G):
        return [(G[x]-R[x]-G[o]+R[o]) % 3 for x in range(d)]
    allJ = [h(J) for J in F]
    b,c = h(rng.choice(B)),h(rng.choice(C))
    # Sum six four-projector loops. J is independently uniform in F.
    # The control omits the two h_C factors.
    control = [0,0,0]
    signal = [0,0,0]
    for j in allJ:
        for i,k in product(range(d),repeat=2):
            u = j[i]+j[k]+b[i]+b[k]
            control[u % 3] += 1
            signal[(u+c[i]+c[k]) % 3] += 1
    u,w = z3(control),z3(signal)
    require(znorm(u) == d**3, "B normalization")
    # det(C+B) / det(B) = -f(-1), and eta_3(-1) = -1.
    if w == u:
        last = -1
    elif w == tuple(-x for x in u):
        last = 1
    elif znorm(w) == 3*znorm(u):
        last = 0
    else:
        raise ArithmeticError("not a cubic signal")
    return -2-last, u,w


def phase_tests():
    rng = Random(20261229)
    for a in (0, 1, -1):
        answers = set()
        for rep in range(5):
            B, C = matrices(a)
            F,B,C = (vectors(Q,rng) for Q in [zeros(3), B, C])
            perm = list(range(27))
            rng.shuffle(perm)
            gauge = [rng.randrange(3) for _ in perm]
            for setting in (F,B,C):
                for ray in setting:
                    ray[:] = [(ray[j]+gauge[j])%3 for j in perm]
            answers.add(loop_measurement(F,B,C,rng))
        require(len(answers)==1, "outcome gauge dependence")
        trace, control, signal = answers.pop()
        count = 1+sum((y*y-f(a,x)) % 3 == 0 for x,y in product(range(3),repeat=2))
        require(trace==4-count, "loop trace differs from point count")
        print(f"a={a:2d}  loop sums in basis (1,z): control={control},"
              f" signal={signal}  trace={trace}  #E(F3)={count}")


def polynomial_remainder(a,b):
    # Lists of coefficients start at degree zero. b is monic.
    a = list(a)
    for n in range(len(a)-1,len(b)-2,-1):
        c = a[n]
        for j,x in enumerate(b):
            a[n-len(b)+1+j] = (a[n-len(b)+1+j]-c*x)%3
    return tuple(a[:len(b)-1])


def field(r):
    # First monic irreducible of degree r by trial division.
    divisors = [w+(1,) for m in range(1,r//2+1)
                for w in product(range(3),repeat=m)]
    modulus = next(w+(1,) for w in product(range(3),repeat=r)
                   if all(any(polynomial_remainder(w+(1,),d)) for d in divisors))
    V = list(product(range(3),repeat=r))
    def mul(x,y):
        t = [0]*(2*r-1)
        for i,c in enumerate(x):
            for j,d in enumerate(y):
                t[i+j] = (t[i+j]+c*d)%3
        return polynomial_remainder(t,modulus)
    return V, mul


def count_extensions():
    print("Direct counts over extensions of F3, including the point at infinity")
    first = {0:-3,1:-2,-1:-1}
    recurrence = {a:[2,u] for a,u in first.items()}
    for r in range(1,8):
        V,mul = field(r)
        squares = Counter(mul(x,x) for x in V)
        values = [(x,mul(x,x),mul(mul(x,x),x)) for x in V]
        traces = {}
        for a in (0,1,-1):
            count=1
            for x,x2,x3 in values:
                y2=tuple((x3[k]+a*x2[k]-(a+1)*x[k]+int(k==0))%3 for k in range(r))
                count += squares[y2]
            tr=3**r+1-count
            seq = recurrence[a]
            if r>1:
                seq.append(seq[1]*seq[-1]-3*seq[-2])
            require(tr==seq[r], "recurrence mismatch")
            require((tr-a**r)%3 == 0, "coefficient residue mismatch")
            traces[a]=tr
        print(f"  r={r} traces by a: {traces}")


def prime_tests():
    print("Direct point counts at good primes, in a=0,1,-1 order")
    for p in (3,5,7,11,13,17,19,23,29,31):
        answers=[]
        for a in (0,1,-1):
            if disc(a)%p==0:
                answers.append("bad")
                continue
            n=1+sum((y*y-f(a,x))%p==0 for x,y in product(range(p),repeat=2))
            answers.append(n)
        print(f"  p={p:2d}   {answers}")


if __name__=="__main__":
    triple_tests()
    reorder_tests()
    phase_tests()
    count_extensions()
    prime_tests()
