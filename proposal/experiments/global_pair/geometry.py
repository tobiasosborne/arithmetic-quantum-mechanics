#!/usr/bin/env python3
"""Read the actual genus-one curve from the four settings.

Uses the definitions in global_pair.py. Entries of scrambled vector columns
are represented by exponents of a primitive p-th root. Only four-projector
trace phases pass from column data to the geometric decoder.
"""
from itertools import product
from random import Random

from sympy import Matrix

from global_pair import disc, f, matrices, require


def encode(M, V, p, rng):
    n = len(V)
    R = [[int(v) for v in row] for row in M.tolist()]
    Q = [sum(x[i]*x[j]*R[i][j] for i,j in product(range(3),repeat=2))
         * ((p+1)//2) % p for x in V]
    # The gauge shared by delta phases is applied after all arrays exist.
    rows = []
    for k in V:
        phase = rng.randrange(p)
        rows.append([(q+phase+sum(u*v for u,v in zip(x,k))) % p
                     for x,q in zip(V,Q)])
    rng.shuffle(rows)
    require(len(rows) == n, "missing rays")
    return rows


def experimental_data(a, p, rng):
    # The decoder below is never given a, its polynomials, these forms,
    # any output names, the additive structure, or the choice of phase unit.
    V = list(product(range(p),repeat=3))
    rng.shuffle(V)
    B,C = matrices(a)
    F,B,C = (encode(Q,V,p,rng) for Q in (0*B,B,C))
    gauge = [rng.randrange(p) for x in V]
    for S in (F,B,C):
        for row in S:
            row[:] = [(x+y)%p for x,y in zip(row,gauge)]
    origin = rng.randrange(len(V))
    reference = rng.choice(F)
    unit = rng.randrange(1,p)
    def loop(ray):
        return tuple(unit*(x-y-ray[origin]+reference[origin])%p
                     for x,y in zip(ray,reference))
    return list(map(loop,F)),loop(rng.choice(B)),loop(rng.choice(C))


def quadric_decoder(p, fourier, b, c):
    n = len(b)
    rows = list(zip(*fourier))
    inverse = {x:i for i,x in enumerate(rows)}
    require(len(inverse)==n==p**3, "unexpected size")
    zero = inverse[(0,)*n]
    def add(i,j):
        return inverse[tuple((x+y)%p for x,y in zip(rows[i],rows[j]))]

    # Choose any basis by spanning the additive group of rows.
    basis = []
    span = {zero}
    for i in range(n):
        if i not in span:
            basis.append(i)
            old = list(span)
            for x in old:
                y=x
                for _ in range(1,p):
                    y=add(y,i)
                    span.add(y)
    require(len(basis)==3 and len(span)==n,"additive dimension")
    def polar(h):
        return Matrix([[(h[add(i,j)]-h[i]-h[j])%p for j in basis] for i in basis])
    B,C = polar(b),polar(c)
    determinant = int(B.det())%p
    require(determinant != 0, "singular first form")
    return B,C


def projective_count(B,C,p):
    # One representative per projective line, with last nonzero entry 1.
    coords = [(i,j,1) for i in range(p) for j in range(p)]
    coords += [(i,1,0) for i in range(p)]+[(1,0,0)]
    Bt = [[int(v) for v in row] for row in B.tolist()]
    Ct = [[int(v) for v in row] for row in C.tolist()]
    def quadratic(Q,x):
        return sum(x[i]*x[j]*Q[i][j] for i,j in product(range(3),repeat=2))%p
    determinant = int(B.det())%p
    fibres = [determinant*quadratic(Ct,x)%p for x in coords if quadratic(Bt,x)==0]
    require(len(fibres)==p+1,"conic cardinality")
    return sum((y*y-z)%p==0 for y in range(p) for z in fibres)


def main():
    rng = Random(20261230)
    for p in (3,5,7):
        for a in (0,1,-1):
            values = []
            for _ in range(3):
                B,C = quadric_decoder(p,*experimental_data(a,p,rng))
                values.append(projective_count(B,C,p))
            independent=1+sum((y*y-f(a,x))%p==0 for x,y in product(range(p),repeat=2))
            require(set(values)=={independent},"wrong curve after scrambling")
            print(f"p={p}  a={a:2d}  decoded={values}  direct={independent}")
    print("All 27 independent scramblings agree.")
    # Check the general affine parameterization by symbolic substitution.
    from sympy import symbols, expand
    a,b,c,r = symbols("a b c r")
    T=Matrix([[0,0,-c],[1,0,-b],[0,1,-a]])
    B=Matrix([[0,0,1],[0,1,-a],[1,-a,a*a-b]])
    C=B*T
    x=Matrix([(b-r*r)/2,r+a,1])
    require(B.det()==-1 and C==C.T, "symbolic forms")
    require(expand((x.T*B*x)[0])==0,"conic parametrization")
    require(expand(B.det()*(x.T*C*x)[0]-(r**3+a*r*r+b*r+c))==0,
            "symbolic cubic")
    print("Symbolic identity for every monic cubic: PASS")
    for p in (3,5,7,11,13,17,19,23,29,31,37,41,43,47):
        for a in (0,1,-1):
            if disc(a)%p==0:
                continue
            B,C = matrices(a)
            direct=1+sum((y*y-f(a,x))%p==0 for x,y in product(range(p),repeat=2))
            require(projective_count(B,C,p)==direct,"projective counts disagree")
    print("Projective counts at all odd good primes through 47: PASS")


if __name__=="__main__":
    main()
