#!/usr/bin/env python3
"""Four unlabelled ray bases in dimension 49. Python 3, no dependencies.

Run with python3 four_bases.py. All arithmetic is exact. Exponents modulo
seven represent seventh roots of unity. No matrix tolerance is used.
"""
from collections import Counter
from itertools import permutations, product
from random import Random

p = 7
K = range(p)
V = list(product(K, repeat=2))
half = pow(2, -1, p)
zero = (0, 0, 0, 0)
worlds = {"field": (2, 2), "split": (1, 1), "dual": (4, 4)}

def check(ok, why):
    if not ok:
        raise AssertionError(why)

def det(A):
    a,b,c,d = A
    return (a*d-b*c) % p

def inv(A):
    a,b,c,d = A
    r = pow(det(A), -1, p)
    return tuple(r*z % p for z in (d,-b,-c,a))

def sub(A,B):
    return tuple((x-y) % p for x,y in zip(A,B))

def mv(A,x):
    a,b,c,d = A
    i,j = x
    return ((a*i+b*j) % p, (c*i+d*j) % p)

def mm(A,B):
    a,c = mv(A,B[::2])
    b,d = mv(A,B[1::2])
    return a,b,c,d

def congr(A,g):
    a,b,c,d = g
    return mm((a,c,b,d),mm(A,g))

def dot(x,y):
    return (x[0]*y[0]+x[1]*y[1]) % p

def phase(A,x,k=(0,0)):
    return (half*dot(x,mv(A,x))+dot(k,x)) % p

def quad(s,d):
    B = (0,1,1,s)
    C = (1,s,s,(s*s-d) % p)
    return None,zero,B,C         # None represents the delta measurement

def normalize(row):
    # Subtract the first finite slope, Fourier transform, then translate
    # to put the second slope at zero. Fourier swaps infinity with zero.
    a,b,c,d = row
    if a is None:
        return sub(c,b),sub(d,b)
    def image(x):
        return zero if x is None else sub(zero,inv(sub(x,a)))
    return sub(image(c),image(b)), sub(image(d),image(b))

def fourier_check(A):
    # Histogram n_j gives sum n_j zeta^j. For these binary forms this
    # is exactly 7 zeta^m since 1+zeta+...+zeta^6=0. Taking all k checks
    # every Fourier coefficient of every column, up to relabelling.
    for k in V:
        m = -phase(inv(A),k) % p
        H = Counter(phase(A,x,k) for x in V)
        check(all(H[j] == 6 + 7*(j==m) for j in K), "Fourier sum")

def supports(hb,hc,rows):
    # Phase-difference Fourier intensity. Each integer histogram yields
    # |sum zeta^e|² via cyclic autocorrelation and 1+...+zeta^6=0.
    q = len(rows)
    sizes = []
    for t in K:
        intensities = []
        signal = [(c-t*b)%p for b,c in zip(hb,hc)]
        for col in zip(*rows):
            hist = Counter((s-f)%p for s,f in zip(signal,col))
            ac = [sum(hist[j]*hist[(j+r)%p] for j in K) for r in K]
            check(len(set(ac[1:]))==1, "rational squared amplitude")
            intensities.append(ac[0]-ac[1])
        size = sum(w>0 for w in intensities)
        check(sum(intensities)==q*q and
              all(w==0 or size*w==q*q for w in intensities), "flat on its support")
        sizes.append(size)
    return sizes

def recover(B,C,seed):
    # Scramble outcomes and ray phases before passing the tables to
    # the decoder. A row is a delta outcome. Entries are overlap phases.
    rng = Random(seed)
    xs = rng.sample(V,len(V))
    row_phase = [rng.randrange(p) for x in xs]
    def columns(A):
        out = []
        for k in rng.sample(V,len(V)):
            col_phase = rng.randrange(p)
            out.append([(phase(A,x,k)+r+col_phase) % p for x,r in zip(xs,row_phase)])
        return out
    F,G,H = map(columns,(zero,B,C))
    def loop(b):
        return [(b[i]+F[0][0]-F[0][i]-b[0]) % p for i in range(len(xs))]
    rows = list(zip(*(loop(b) for b in F)))
    index = {x:i for i,x in enumerate(rows)}
    check(len(index)==len(V), "Fourier rows are distinct")
    plus = [[index[tuple((a+b)%p for a,b in zip(u,v))] for v in rows] for u in rows]
    def polar(b):
        h = loop(b)
        return [tuple((h[z]-h[i]-h[j])%p for j,z in enumerate(row))
                for i,row in enumerate(plus)]
    q1,q2 = polar(G[0]),polar(H[0])
    check(all(polar(b)==q1 for b in G) and all(polar(b)==q2 for b in H),
          "polar form must not depend on a chosen outcome")
    dual = {v:i for i,v in enumerate(q1)}
    check(len(dual)==len(V), "nondegenerate pairing")
    T = [dual[v] for v in q2]
    # Enumerate the monic quadratic relations T²+dI=sT in the recovered group.
    mult = [list(0 for _ in xs)]
    for _ in range(p-1):
        mult.append([plus[j][i] for i,j in enumerate(mult[-1])])
    check(all(T!=a for a in mult), "minimal polynomial has degree two")
    answers = [(s,d) for s,d in V if all(plus[T[T[i]]][mult[d][i]] == mult[s][T[i]]
                                      for i in range(len(xs)))]

    return answers, supports(loop(G[0]),loop(H[0]),rows)

def main():
    GL = [g for g in product(K,repeat=4) if det(g)]
    forms = {name:quad(*pars) for name,pars in worlds.items()}
    diffs = {sub(x,y) for row in forms.values() for x,y in permutations(row[1:],2)}
    for A in diffs:
        fourier_check(A)
    print(f"Checked {len(diffs)} distinct ordered finite-slope differences, all 49 frequencies each.")
    print("All pairs are mutually unbiased, with squared overlap 1/49.")
    for name,row in forms.items():
        rec = [recover(*row[2:],seed) for seed in range(10)]
        s,d = worlds[name]
        expected = [7 if (t*t-s*t+d) % p==0 else 49 for t in K]
        check(all(a==[(s,d)] and sizes==expected for a,sizes in rec), "loop decoding")
        print(f"{name:6s} 10 scrambles recover (s,d) = {rec[0][0][0]}   supports t=0,...,6  {rec[0][1]}")
    # Exhaust the remaining gauge group after normalizing any ordered pair.
    normalized = {name:[normalize(r) for r in permutations(row)] for name,row in forms.items()}
    triple_orbit = Counter(congr(forms["field"][2],g) for g in GL)
    counts = [triple_orbit[A] for rows in normalized.values() for A,_ in rows]
    check(counts==[12]*72, "common ordered triple")
    print(f"All 72 ordered triples are congruent after normalization, 12 witnesses in GL(2,7) each.")
    for name,tuples in normalized.items():
        expected = {"field":0, "split":2, "dual":1}[name]
        for j,(A,D) in enumerate(tuples):
            answers,sizes = recover(A,D,100+j)
            check(len(answers)==1 and sizes.count(7)==expected, "permuted support pattern")
    print("All 72 orderings retain the number of support drops.")
    for name,(_,_,B,C) in forms.items():
        orbit = Counter((congr(B,g),congr(C,g)) for g in GL)
        for conjugate in (False,True):
            def sign(A): return sub(zero,A) if conjugate else A
            matches = {key:sum((sign(A),sign(D)) in orbit for A,D in rows)
                       for key,rows in normalized.items()}
            check(all(m==0 for x,m in matches.items() if x!=name), "separation")
            check(conjugate or matches[name]>0, "identity")
            print(f"{name:6s} conjugate={str(conjugate):5s} matching measurement permutations {matches}")
    print("PASS. Proper subtuples agree. No cross-world quadruple equivalence.")

if __name__ == "__main__":
    main()
