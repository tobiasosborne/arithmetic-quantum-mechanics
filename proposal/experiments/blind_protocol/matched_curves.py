#!/usr/bin/env python3
"""Equal one-quartet laws, distinguished by a replicated experiment.

Pure Python 3.10+, next to extension_probe.py. The experiment accesses the
basis-free phase tables through source(), following four-cycle calibration
of outcome differences. Coefficients are used only by the simulator and the
separate square-census comparison. Pass --red to change the second constant
and check that the equality test is live.
"""
import argparse
from itertools import product
from collections import Counter
from extension_probe import Field, source, control, probe, congruence, leg, require


def single_quartet(data, p):
    """Fourier transform of three calibrated triangle phases under uniform
    independent choice of rays. A quadratic sum equals p^(-r/2) times the
    indicated sign times epsilon_p^r, where epsilon_p=1 or i. Rank/sign are
    computed separately by diagonalization; there is no polynomial lookup.
    """
    (U,V,W), _ = data
    signature = {}
    for a,b,c in product(range(p),repeat=3):
        cross = [[(-c*t)%p for t in w] for w in W]
        H = [[(a*x+c*y)%p for x,y in zip(u,w)]+e for u,w,e in zip(U,W,cross)]
        H += [e+[(b*x+c*y)%p for x,y in zip(v,w)] for v,w,e in zip(V,W,cross)]
        rank, char = congruence(H,p)
        signature[a,b,c] = (rank, char*leg(2,p)**rank)
    return signature


def count_curves(p, f, g):
    data = [source(p,h) for h in (f,g)]
    laws = [single_quartet(d,p) for d in data]
    require(laws[0]==laws[1],"one-quartet Fourier transforms differ")
    # The uncalibrated phases have the same factors as well, because the
    # determinants of B,C,C-B depend only on n,f(0),f(1) and the monic sign.
    require(f[0]==g[0] and sum(f)%p==sum(g)%p,"Gauss phase mismatch")
    print(f"p={p}: all {p**3} joint harmonics equal, (rank,sign) census: {dict(Counter(laws[0].values()))}")
    # Controls count y² = h(x) by enumerating the square fibres.
    fields = [Field(p,m) for m in range(1,5)]
    for h,d in zip((f,g),data):
        counts=[]
        for K in fields:
            observed = [probe(d,K,z) for z in K.el]
            expected = [control(K,h,z) for z in K.el]
            require(observed==expected,f"pointwise character mismatch in field of order {K.q}")
            counts.append(K.q + sum(observed) + 1 + int(len(h)%2==0))
        coeff=[1]
        for j in range(1,5):
            num = sum((counts[k-1]-p**k-1)*coeff[j-k] for k in range(1,j+1))
            require(num%j==0,"Newton divisibility")
            coeff.append(num//j)
        require(coeff[4]==p*p and coeff[3]==p*coeff[1],"reciprocal identity failed")
        print("  monic low-to-high",h,"smooth counts",counts,"zeta numerator",coeff)
        yield counts, coeff


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--red",action="store_true")
    args = parser.parse_args()
    red = 1 if args.red else 2
    field5 = list(count_curves(5,[2,0,0,0,0,0],[red,4,0,0,0,1]))
    require(field5==[([6,46,126,526],[1,0,10,0,25]),([6,16,126,676],[1,0,-5,0,25])],"sextic regression")
    field3 = list(count_curves(3,[1,0,0,0,2],[1,2,0,1,2]))
    require(field3[0][0][:2]==[5,15] and field3[1][0][:2]==[5,17],"quintic regression")
    print("Both pairs separate at the quadratic extension. All pointwise controls agree.")


if __name__=="__main__":
    try:
        main()
    except ValueError as exc:
        raise SystemExit("FAIL: "+str(exc))
