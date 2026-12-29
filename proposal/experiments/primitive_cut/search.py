#!/usr/bin/env python3
"""Find reciprocal quartics with an indefinite four-time Gram after three positive times."""
from math import isqrt
from check import traces, det, gram, counts


def candidates(p):
    for a in range(-isqrt(16*p),isqrt(16*p)+1):
        for b in range((a*a-4*p)//2-1,(a*a+4*p)//2+2):
            P=[1,-a,b,-p*a,p*p]
            x=traces(P,40)
            if any(det(gram(p,x,n))<=0 for n in (2,3)) or det(gram(p,x,4))>=0:
                continue
            try:
                counts(p,x)
            except AssertionError:
                continue
            fail = next((r for r in range(1,41) if x[r]**2>16*p**r),41)
            yield (fail,a,b),P


if __name__=="__main__":
    for p in (5,19):
        (fail,a,b),P=max(candidates(p))
        print(f"p={p}, selected P={P}, first scalar failure at r={fail}")
