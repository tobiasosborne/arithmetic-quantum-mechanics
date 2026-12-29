"""Exact finite checks for the arithmetic depth construction.

Requires Python >=3.9 and NumPy. No challenge uses Hilbert-sized arrays.
Run: python3 depth.py
Failure control: python3 depth.py --red  (replace one letter by a duplicate)
"""
import sys
from collections import Counter
from itertools import product, permutations
import numpy as np

P = 67                      # -1 is nonsquare, F_(67^2) = F_67[i], i^2=-1
Z, O = (0, 0), (1, 0)
ALPHABETS = ((14, 13, 2, 3), (7, 10, 5, 2),
             (11, 16, 4, 8), (18, 9, 6, 1))


def need(condition, reason):
    if not condition:
        raise SystemExit("FAILED: " + reason)


def alphabet(a, b, u, v):
    return ((a, 0), (b, 0), (u, v), (u, -v % P))


def sub(a, b):
    return (a[0]-b[0]) % P, (a[1]-b[1]) % P


def mul(a, b):
    x, y = a
    z, w = b
    return (x*z-y*w) % P, (x*w+y*z) % P


def inv(a):
    x, y = a
    k = pow(x*x+y*y, -1, P)
    return (k*x) % P, (-k*y) % P


def sigma(tup):
    return tuple((x, -y % P) for x, y in tup)


def bracket(z, b):
    # Projective coordinates [z:1] and [1:0] for infinity, here None.
    if z is None:
        return O if b is not None else Z
    return (-1 % P, 0) if b is None else sub(z, b)


def cross(a, b, c, z):
    # Send (a,b,c) to (infinity,0,1) by fractional linear substitution.
    num = mul(bracket(z,b), bracket(c,a))
    den = mul(bracket(z,a), bracket(c,b))
    return mul(num, inv(den))


A = [alphabet(*row) for row in ALPHABETS]
if sys.argv[1:] == ["--red"]:
    A[0] = (A[0][0], A[0][0], *A[0][2:])
elif sys.argv[1:]:
    raise SystemExit("Run without arguments or with --red.")


def matrices(pts, compact):
    # Records are (first real coordinate, a representative over F_(67^2)).
    # G is the pairing Tr(alpha x y). Weights make deleted fibres isometric.
    n = len(pts)
    m = len(pts[0])
    G = np.zeros((n, n), dtype=np.int64)
    M = np.zeros((m, n, n), dtype=np.int64)
    records = []
    pos = 0
    for v in pts:
        if v > sigma(v):
            continue
        records.append((pos,v))
        if v == sigma(v):
            b_count = sum(x==A[j][1] for j,x in enumerate(v))
            sign = (1 if b_count == 0 else -1) if compact else (-1)**b_count
            G[pos,pos] = sign
            for j,(a,b) in enumerate(v):
                M[j,pos,pos] = a
            pos += 1
        else:
            G[pos:pos+2,pos:pos+2] = np.diag([2,-2])
            for j,(a,b) in enumerate(v):
                M[j,pos:pos+2,pos:pos+2] = [[a,-b],[b,a]]
            pos += 2
    need(pos == n, "orbit accounting")
    need(np.array_equal(G@M, (G@M).transpose(0,2,1)), "symmetric chirps")
    # Pairwise unbiasedness follows by the nondegenerate quadratic sum.
    # G is nonsingular. All nonzero differences are componentwise units.
    for v in pts:
        need(len(set(v) | {O,Z}) == m+2, "unit differences")
    return G, M, records


def omission_check(left, right, omit):
    G, M, rec = left
    H, N, rec2 = right
    def bundles(records):
        result = {}
        for pos,t in records:
            u=t[:omit]+t[omit+1:]
            key=min(u, sigma(u))
            result.setdefault(key, []).append((pos, u!=key))
        return result
    L, R = bundles(rec), bundles(rec2)
    need(L.keys()==R.keys(), "same projected supports")
    U = np.zeros_like(G)
    for u in L:
        if u == sigma(u) and len(L[u]) == 1:
            need(len(R[u])==1, "rational singleton lift")
            U[R[u][0][0],L[u][0][0]]=1
        elif u == sigma(u):
            # Two rational lifts with signs +,- match one quadratic lift.
            need((len(L[u]),len(R[u]))==(2,1), "rational fibre sizes")
            cols = sorted((j for j,_ in L[u]), key=lambda j: -G[j,j])
            i = R[u][0][0]
            U[i:i+2,cols] = np.array([[3,1],[1,3]])*pow(4,-1,P) % P
        else:
            need(len(L[u]) == len(R[u]) and len(L[u]) in (1,2),
                 "nonrational fibre sizes")
            for (j,a),(i,b) in zip(L[u],R[u]):
                U[i:i+2,j:j+2]=np.diag([1,1 if a==b else -1])
    need(np.array_equal((U.T@H@U)%P, G%P), "simultaneous trace isometry")
    # G nonsingular proves U invertible. This verifies both the doubled and
    # single-copy constructions on every retained slope.
    for j in range(len(M)):
        if j != omit:
            need(not np.any((N[j]@U-U@M[j])%P), "simultaneous intertwiner")
            need(not np.any((U.T@H@N[j]@U-G@M[j])%P), "chirp isometry")


def profiles(pts, anchors):
    tuples=[((None,Z,O)+t if anchors else t) for t in pts]
    I = range(len(tuples[0]))
    sizes = set()
    for i,j,k in permutations(I,3):
        others = [l for l in I if l not in (i,j,k)]
        image = {tuple(cross(t[i],t[j],t[k],t[l]) for l in others)
                 for t in tuples}
        need(len(image) == len(pts), "joint eigenvalue separation")
        need({sigma(t) for t in image} == image, "Frobenius stability")
        fixed = sum(sigma(t)==t for t in image)
        sizes.add((fixed,(len(pts)-fixed)//2))
    need(len(sizes)==1, "anchor-independent factor degrees")
    return sizes.pop()


def score(t, compact):
    if not compact:
        return (-1)**sum(y!=0 for x,y in t)
    # Sum three ordinary alternating binary cubes, overlapping only at all-a.
    indices = [A[j].index(x) for j,x in enumerate(t)]
    def cube(i):
        return (-1)**indices.count(i) if set(indices) <= {0,i} else 0
    return cube(2)+cube(3)-cube(1)


def experiment(m, compact, anchors):
    pts = list(product(*A[:m]))
    need(set(score(t,compact) for t in pts) <= {-1,0,1}, "no padding")
    plus,minus=([t for t in pts if score(t,compact)==e] for e in (1,-1))
    n = len(plus)
    d = 2**(m-1)
    need(n==len(minus)==(3*d-1 if compact else 4**m//2), "equal sizes")
    L,R=matrices(plus,compact),matrices(minus,compact)
    for omit in range(m):
        def projection(Y):
            return Counter(t[:omit]+t[omit+1:] for t in Y)
        need(projection(plus)==projection(minus), "equal geometric projections")
        omission_check(L,R,omit)
    a,b = profiles(plus,anchors), profiles(minus,anchors)
    fix = (d+1,d-1) if compact else (2*d,0)
    need((a[0],b[0])==fix, "rational-point counts")
    need(2*a[1]+a[0]==n==2*b[1]+b[0], "orbit counts")
    s=m+(3 if anchors else 0)
    print(f"  m={m}  N={n}  settings={s}  anchors added={anchors}")
    print(f"    Verified all {m} deleted congruences, {s*(s-1)*(s-2)} ordered reference triples.")
    print(f"    (linear, quadratic) factor counts {a} versus {b}.")


def run():
    points=list(product(*A))
    need(len({cross(*v) for v in points})==256, "256 distinct cross-ratios")
    print("Full cross-ratio certificate over F_67[i]: 256 distinct values.")
    for compact in (True,False):
        print("Three cubes" if compact else "Full parity")
        for m in (2,3,4):
            experiment(m,compact,m<4)
    print("PASS. Single-copy p^N and doubled p^(2N) constructions both apply.")


if __name__ == "__main__":
    run()
