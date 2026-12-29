#!/usr/bin/env python3
"""Read quadratic characters of f over extensions from phase measurements.

Pure Python 3.10+. Source and verification use f. Probe receives only the
polarized phase data and public auxiliary finite-field arithmetic. The
calculation is exact. No amplitude-estimation complexity is asserted.
"""
import argparse
from itertools import product, combinations_with_replacement
from random import Random


def require(condition, msg):
    if not condition:
        raise ValueError(msg)


def leg(x, p):
    value = pow(x % p, (p-1)//2, p)
    return -1 if value == p-1 else value


# Public probe fields, with low-order coefficients listed first, omitting 1*x^m.
MODULI = {3: [(0,), (1,0), (1,0,2), (1,0,1,1)],
          5: [(0,), (1,1), (1,0,1), (1,0,1,1)],
          7: [(0,), (1,0), (1,0,1), (1,0,0,1)]}


class Field:
    """Elements are tuples in the polynomial basis, ordered low to high."""
    def __init__(self, p, m):
        self.p, self.m, self.q = p, m, p**m
        self.g = MODULI[p][m-1]
        self.el = list(product(range(p), repeat=m))
        self.bas = [tuple(int(i==j) for j in range(m)) for i in range(m)]
        self.zero, self.one = self.el[0], self.bas[0]
        self.squares = {self.mul(a,a) for a in self.el if a != self.zero}
        require(len(self.squares)==(self.q-1)//2 and self.zero not in self.squares,
                "invalid field square census")
        self.traces = {}
        for a in self.el:
            require(a==self.zero or self.power(a,self.q-1)==self.one,
                    "nonunit detected in auxiliary field")
            tr, w = self.zero, a
            for _ in range(m):
                tr = self.add(tr,w)
                w = self.power(w,p)
            require(all(t==0 for t in tr[1:]),"trace outside prime subfield")
            self.traces[a]=tr[0]
        self.pairs = [[self.mul(e,f) for f in self.bas] for e in self.bas]

    def const(self, i):
        return (i%self.p,) + (0,)*(self.m-1)

    def add(self, a, b):
        return tuple((x+y)%self.p for x,y in zip(a,b))

    def neg(self, a):
        return tuple((-x)%self.p for x in a)

    def mul(self, a, b):
        m, p = self.m, self.p
        vec = [0]*(2*m-1)
        for i,x in enumerate(a):
            if x:
                for j,y in enumerate(b):
                    vec[i+j] += x*y
        for i in range(2*m-2,m-1,-1):
            if vec[i]:
                for j,coeff in enumerate(self.g):
                    vec[i-m+j] -= vec[i]*coeff
        return tuple(x%p for x in vec[:m])

    def power(self, a, n):
        w = self.one
        while n:
            if n&1:
                w = self.mul(w,a)
            a = self.mul(a,a)
            n //= 2
        return w

    def trace_matrix(self, weight):
        return [[self.traces[self.mul(weight,u)] for u in row] for row in self.pairs]

    def chi(self, x):
        return 0 if x == self.zero else (1 if x in self.squares else -1)


def gram_from_triangles(p, matrix, change, offset):
    """Simulate triangle positions via direct sums of wavefunction phases.

    A four-cycle calibration has already identified the common group L of
    outcome differences. 'change' is any basis of L. 'offset' represents an
    arbitrary, unobserved displacement of the chosen reference outcomes.
    """
    n = len(matrix)
    pairs = list(combinations_with_replacement(range(n), 2))
    hist = [[0]*p for _ in range(1+n+len(pairs))]
    inv2 = (p+1)//2
    for x in product(range(p), repeat=n):
        quad = sum(x[i]*sum(t*y for t,y in zip(row,x))
                   for i,row in enumerate(matrix) if x[i])
        base = (inv2*quad + sum(t*y for t,y in zip(offset,x))) % p
        w = [sum(t*y for t,y in zip(e,x)) for e in change]
        hist[0][base] += 1
        for i,v in enumerate(w):
            hist[1+i][(base+v)%p] += 1
        for h,(i,j) in enumerate(pairs):
            hist[1+n+h][(base+w[i]+w[j])%p] += 1
    # The ratio of any two triangles is a p-th root. Identify it by the
    # unique cyclic shift of their two equal-length cyclotomic histograms.
    def shift(row):
        matches = [z for z in range(p) if row==hist[0][-z:]+hist[0][:-z]]
        require(len(matches)==1, "ambiguous or singular triangle phase")
        return matches[0]
    phases = list(map(shift,hist))
    mat = [[0]*n for _ in range(n)]
    for h,(i,j) in enumerate(pairs):
        mat[i][j] = mat[j][i] = (phases[1+n+h]-phases[1+i]-phases[1+j])%p
    return mat, hist[0]


def source(p, low):
    """This simulator has access to f. No coefficient list reaches the probe."""
    n=len(low)
    require(low[0]%p and (sum(low)+1)%p,"need f(0) f(1) nonzero")
    # ell_j is the top coefficient of t^j mod f.
    ell = [0]*(n-1)+[1]
    for j in range(n):
        ell.append(-sum(a*ell[i+j] for i,a in enumerate(low)) % p)
    B,C = ([[ell[i+j+step] for i in range(n)] for j in range(n)] for step in (0,1))
    D = [[(c-b)%p for b,c in zip(x,y)] for x,y in zip(B,C)]
    rng = Random(23 + p + n)
    change = [[int(i==j) for j in range(n)] for i in range(n)]
    for _ in range(5*n):
        if n>1:
            i,j = rng.sample(range(n),2)
            v = rng.randrange(p)
            change[i] = [(x+v*y)%p for x,y in zip(change[i],change[j])]
    u,v = ([rng.randrange(p) for _ in range(n)] for j in range(2))
    w = [(b-a)%p for a,b in zip(u,v)]
    mats, hist = zip(*(gram_from_triangles(p,A,change,r) for A,r in [(B,u),(C,v),(D,w)]))
    # Product of C and D triangles is g_C*g_D times a p-th root.
    both = [sum(hist[1][i]*hist[2][(j-i)%p] for i in range(p)) for j in range(p)]
    require(max(both)-min(both)==p**n and len(set(both))==2,"bad Gauss sign")
    product_sign = 1 if both.count(max(both))==1 else -1
    chi01 = leg(-1,p)**n * product_sign
    return mats, chi01


def congruence(matrix,p):
    """Rank and quadratic character of discriminant after removing the radical."""
    M, sign, rank = matrix, 1, 0
    while M:
        pivot = next((i for i,row in enumerate(M) if row[i]),None)
        if pivot is None:
            row = next((i for i,r in enumerate(M) if any(r)),None)
            if row is None:
                break
            j = next(k for k,v in enumerate(M[row]) if v)
            M[row] = [(x+y)%p for x,y in zip(M[row],M[j])]
            for v in M:
                v[row] = (v[row]+v[j])%p
            pivot = row
        M[0], M[pivot] = M[pivot], M[0]
        for v in M:
            v[0], v[pivot] = v[pivot], v[0]
        sign *= leg(M[0][0],p)
        rank += 1
        inv = pow(M[0][0],-1,p)
        r = M[0][1:]
        M = [[(x-w*y)%p for x,y in zip(v[1:],r)]
             for v in M[1:] for w in [v[0]*inv%p]]
    return rank, sign


def kronecker(X,Y):
    return [[x*y for x in xs for y in ys] for xs in X for ys in Y]


def probe(data, K, z, red=False):
    """Blind experiment. Inputs are three measured Gram tables, one sign,
    a public test field and its evaluation point. It never evaluates f.
    """
    (GB,GC,GD),chi01 = data
    p,m,n = K.p,K.m,len(GB)
    if K.q==3 and z==K.neg(K.one):
        # The missing frequency in F3 is available after odd extension.
        return probe(data,Field(3,3),(2,0,0),red)
    a = K.one
    b = next(x for x in K.el if x not in (K.zero,K.neg(K.one),K.neg(z)))
    c = K.mul(K.mul(b,K.add(a,K.neg(z))),K.power(K.add(b,z),K.q-2))
    k = K.add(b,c)
    require(k!=K.zero and K.mul(z,k)==K.mul(b,K.add(a,K.neg(c))),"frequency")
    U,V,W = [kronecker(K.trace_matrix(r),G) for r,G in ((a,GB),(b,GC),(c,GD))]
    cross = [[(-v)%p for v in r] for r in W]
    H = [[(x+y)%p for x,y in zip(u,w)]+e for u,w,e in zip(U,W,cross)]
    H += [e+[(x+y)%p for x,y in zip(v,w)] for v,w,e in zip(V,W,cross)]
    rank, sign = congruence(H,p)
    require(2*n*m-rank in (0,m),"unexpected radical dimension")
    # Q^n times the real part of the normalized quadratic sum has absolute
    # value 1 for full rank, otherwise it is either zero or sqrt(Q).
    if rank != 2*n*m:
        return 0
    gauss_sign = leg(-1,p)**(rank//2) * sign
    return gauss_sign * K.chi(k)**n * (1 if red else chi01**m)


def control(K, low, z):
    """Independent pointwise check using the polynomial and a square census."""
    y = K.one
    for c in reversed(low):
        y = K.add(K.mul(y,z),K.const(c))
    return K.chi(y)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--red",action="store_true",help="omit the leading Gauss correction")
    args = parser.parse_args()
    cases = [(7, [2,-2], 2, False), (7,[1,-1],2,False), (7,[4,-4],2,False),
             (3,[1,-1,0],3,True), (5,[1,0,1,0,0],4,True),
             (5,[1,2,0,0,0,0],2,True), (7,[1,2,0,0,0],4,True)]
    total=0
    for p,low,limit,smooth in cases:
        data=source(p,low)
        counts=[]
        for m in range(1,limit+1):
            K=Field(p,m)
            vals=[]
            for z in K.el:
                observed=probe(data,K,z,args.red)
                want=control(K,low,z)
                require(observed==want,
                        f"p={p} f={low} m={m} z={z} blind {observed} != control {want}")
                vals.append(observed)
                total+=1
            counts.append(K.q + sum(vals) + (1+int(len(low)%2==0) if smooth else 0))
        print(f"p={p} monic low-to-high {low}, {'smooth projective' if smooth else 'affine'} counts {counts}")
        if len(low)==5 and limit==4:
            coeff=[1]
            for j in range(1,5):
                num=sum((counts[k-1]-p**k-1)*coeff[j-k] for k in range(1,j+1))
                require(num%j==0,"Newton divisibility")
                coeff.append(num//j)
            require(coeff[4]==p*p and coeff[3]==p*coeff[1],"genus-two reciprocal polynomial")
            print("  degree-four zeta numerator, low-to-high",coeff)
    print(total,"pointwise quadratic characters agree with the independent square census.")


if __name__=="__main__":
    try:
        main()
    except ValueError as exc:
        raise SystemExit("FAIL: "+str(exc))
