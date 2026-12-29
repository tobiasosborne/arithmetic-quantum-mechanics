#!/usr/bin/env python3
"""Correlation order and the interpolation experiment.

After removing the constant triangle phases, sample one ray in each of
delta, Fourier and C, and m independent outcomes from B. Use exponents
(a_i,c_i,b) as in DERIVATION.md. Everything here uses exact integers.
Pure Python 3.10+ next to extension_probe.py.
"""
import argparse
from math import comb
from extension_probe import Field, source, control, congruence, leg, require


def signature(p, data, a, c, b):
    """Normalized characteristic sum equals p^(-rank/2)*epsilon_p^rank*sign.
    epsilon_p is 1 at 1 mod 4 and i at 3 mod 4. The Gram matrices already
    include the negative sign of the completed square and an arbitrary
    common change of coordinates.
    """
    (B,C,D), _ = data
    n,m = len(B),len(a)
    H=[]
    for i in range(m+1):
        for j in range(n):
            line=[]
            for k in range(m+1):
                for h in range(n):
                    if i==k==m:
                        t = b*C[j][h]+sum(c)*D[j][h]
                    elif i==k:
                        t = a[i]*B[j][h]+c[i]*D[j][h]
                    elif i==m or k==m:
                        t = -c[min(i,k)]*D[j][h]
                    else:
                        t = 0
                    line.append(t%p)
            H.append(line)
    rank, sign=congruence(H,p)
    return (rank,sign*leg(2,p)**rank)


def point(p,P,x):
    val=1
    for v in reversed(P):
        val=(x*val+v)%p
    return val


def multiply(p, values):
    out=1
    for v in values:
        out=out*v%p
    return out


def interpolate(p, P):
    """Realize the monic irreducible of degree m, low coefficients P."""
    m=len(P)
    nodes=list(range(2,m+2))
    require(m<=p-2,"insufficient interpolation nodes")
    b=P[0]*pow(multiply(p,(-r for r in nodes)),-1,p)%p
    c=[point(p,P,r)*pow(r*multiply(p,(r-s for s in nodes if s!=r)),-1,p)%p
       for r in nodes]
    a=[ci*pow(1-r,-1,p)%p for r,ci in zip(nodes,c)]
    require(all(a) and all(c),"interpolation node is a root")
    for x in range(p):
        value=b*multiply(p,(x-r for r in nodes))
        value+=x*sum(ci*multiply(p,(x-s for s in nodes if s!=r)) for r,ci in zip(nodes,c))
        require((value-point(p,P,x))%p==0,"interpolation error")
    return a,c,b


def read_character(p, data, P, red=False):
    """Read chi_{p^m}(f(r)) for P(r)=0 using only observable phase data.

    'data' contains the three Gram matrices and the character of f(0)f(1);
    only the measured Gram matrices are needed here.
    """
    a,c,b=interpolate(p,P)
    if red:
        c[0]=(c[0]+1)%p
    rank,sign=signature(p,data,a,c,b)
    (B,C,D),_=data
    n,m=len(B),len(a)
    if rank < n*(m+1):
        return 0
    # chi(det B), chi(f(0)) and chi(f(1)) from the calibrated forms alone.
    chiB,chiC,chiD=(congruence([row[:] for row in M],p)[1] for M in (B,C,D))
    # Measured matrices are -B^(-1), -C^(-1), -D^(-1) up to congruence.
    # Common minus signs cancel. Res(f,P)=(-1)^(nm)*Norm(f(r)).
    # The determinant of the block form in the measured dual coordinates is
    # det(-B^(-1))^(m+1)*(prod a_i)^n*Res(f,P) / (det T * det(T-I)^m).
    chiT=chiC*chiB
    chiTmI=chiD*chiB
    factor=(leg(2,p)**rank * chiB**(m+1) * leg(multiply(p,a),p)**n *
            leg(-1,p)**(n*m) * chiT * chiTmI**m)
    return sign*factor


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--red",action="store_true",help="change the first C-to-B frequency")
    args=parser.parse_args()
    pair=([2,0,0,0,0,0],[2,4,0,0,0,1])
    for low, expected in zip(pair,(-1,1)):
        d=source(5,low)
        sig=signature(5,d,[1,-1],[-1,-2],1)
        require(sig==(18,expected),"5-ray mean mismatch")
        print(f"p=5, monic low-to-high {low}, ordered weights a=(1,-1) c=(-1,-2) b=1: raw mean {expected:+}/5^9")
    census={-1:0,0:0,1:0}
    probes=[(5,[2,0,0,0,0,0],(2,3)),(5,[2,4,0,0,0,1],(2,3)),
            (7,[1,2,0,0,0],(2,3,4)),(7,[1,-1],(2,3,4)),
            (7,[1,0,1],(2,3,4)),(7,[1,0,0,1],(2,3,4))]
    for p,low,degrees in probes:
        data=source(p,low)
        for m in degrees:
            K=Field(p,m)
            for i in range(p):
                # Translate the public test polynomial by an element of F_p.
                P=tuple(sum(a*comb(k,j)*pow(-i,k-j,p)
                            for k,a in enumerate((*K.g,1)) if k>=j)%p
                        for j in range(m))
                r=K.add(K.bas[1],K.const(i))
                result=read_character(p,data,P,args.red)
                want=control(K,low,r)
                require(result==want,f"p={p}, f={low}, P={P}, got {result} vs {want}")
                census[result]+=1
    require(all(census.values()),"missing a character class")
    print(sum(census.values()),"independently checked interpolation probes,",census)


if __name__=="__main__":
    try:
        main()
    except ValueError as exc:
        raise SystemExit("FAIL: "+str(exc))
