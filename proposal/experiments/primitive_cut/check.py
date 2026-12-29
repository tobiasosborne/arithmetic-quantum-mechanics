#!/usr/bin/env python3
"""Exact tests for the primitive-cut diagnostic. Standard Python 3.10+."""
from itertools import permutations, product
from math import prod
from fractions import Fraction


def require(ok, msg):
    if not ok:
        raise AssertionError(msg)


def traces(P, n):
    # Newton recurrence from -T P'(T)/P(T). P starts at its constant term.
    d = len(P)-1
    a = [d]
    for r in range(1,n+1):
        a.append(-sum(P[i]*a[r-i] for i in range(1,min(d,r-1)+1))
                 - (r*P[r] if r<=d else 0))
    return a


def gram(p,a,n):
    # Exactly congruent to the normalized Toeplitz matrix.
    return [[p**min(i,j)*a[abs(i-j)] for j in range(n)] for i in range(n)]


def det(H):
    n = len(H)
    return sum((-1)**sum(s[i]>s[j] for i in range(n) for j in range(i+1,n))
               *prod(H[i][j] for i,j in enumerate(s)) for s in permutations(range(n)))


def counts(p,a):
    N = [0]+[p**r+1-a[r] for r in range(1,len(a))]
    orbits = [0]
    for r in range(1,len(N)):
        z = N[r]-sum(d*orbits[d] for d in range(1,r) if r%d==0)
        require(z%r==0 and z>0,"invalid orbit multiplicity")
        orbits.append(z//r)
    return N,orbits


def curves(p,lower):
    # Field modulo a monic polynomial with given lower coefficients.
    n = len(lower)
    Q = p**n
    data = list(product(range(p),repeat=n))
    zero = (0,)*n
    one = (1,)+(0,)*(n-1)
    def mul(x,y):
        a = [0]*(2*n-1)
        for i,j in product(range(n),repeat=2):
            a[i+j]+=x[i]*y[j]
        for k in range(2*n-2,n-1,-1):
            for j,c in enumerate(lower):
                a[k-n+j]-=c*a[k]
        return tuple(v%p for v in a[:n])
    def power(x,m):
        y = one
        while m:
            if m&1:
                y=mul(y,x)
            x=mul(x,x)
            m>>=1
        return y
    require(all(power(x,Q-1)==one for x in data if x!=zero),
            "quotient must be a field")
    squares = {mul(x,x) for x in data}
    def eta(x):
        return 0 if x==zero else (1 if x in squares else -1)
    def poly(x,*a):
        y = zero
        for c in reversed(a):
            y=mul(y,x)
            y=((y[0]+c)%p,)+y[1:]
        return y
    def points(infty,*coeffs):
        return Q+infty+sum(eta(poly(x,*coeffs)) for x in data)
    if p==3:
        return points(1,1,-1,0,1),points(1,1,0,-1,1)
    C = points(2,2,0,0,0,0,0,1)
    A = points(1,2,0,0,1)
    B = points(1,1,0,0,2)
    require(C==A+B-(Q+1) and A==B,"quotient trace split")
    return C,A,B


def toy_cut():
    # a=(1,1,1,0)/sqrt(3), b=(e0,e1,e2,1)/2.
    # Work in the unnormalized basis v0=sqrt(2)a, v1=sqrt(6)b.
    for expected,f in [(-3,lambda x:x**3-x+1),(-1,lambda x:x**3-x*x+1)]:
        signs = [{0:0,1:-1,2:1}[f(x)%3] for x in range(3)]
        require(0 not in signs and sum(signs)==expected,"Legendre phases")
        s=sum(signs)
        H=[[2,s],[s,Fraction(3,2)*(1+sum(e*e for e in signs))]]
        F=[[0,-3],[1,s]]
        require(det(H)>0,"positive metric")
        for i,j in product(range(2),repeat=2):
            val=sum(F[k][i]*H[k][l]*F[l][j] for k,l in product(range(2),repeat=2))
            require(val==3*H[i][j],"scaled isometry")
        a=traces([1,-s,3],12)
        u,v=1,0
        for r in range(13):
            require(2*u+s*v==a[r],"moment on first cut")
            u,v=-3*v,u+s*v
        print(f"p=3 signs {signs}, det H={det(H)}, traces {a[:7]}")


def impostor(p,P,expected,fail):
    a=traces(P,100)
    require(all(P[4-i]==P[i]*p**(2-i) for i in range(3)),"reciprocity")
    N,orb=counts(p,a)
    minors=[det(gram(p,a,j)) for j in range(1,5)]
    require(minors==expected and min(minors[:3])>0 and minors[3]<0,"Gram test")
    first=next(r for r in range(1,len(a)) if a[r]**2>16*p**r)
    require(first==fail,"first scalar bound failure")
    print(f"p={p} P={P}, traces {a[:6]}, counts {N[1:6]}, orbits {orb[1:6]}")
    print(f"  leading H minors {minors}, scalar first failure at r={first}")
    if p==5:
        H=gram(p,a,4)
        v=(-7,-3,1,1)
        norm=sum(v[i]*H[i][j]*v[j] for i,j in product(range(4),repeat=2))
        require(norm==-10,"negative vector")
        print(f"  v={v}, v^t H v={norm}")


if __name__=="__main__":
    toy_cut()
    for p,polys in [(3,[(0,),(1,0),(1,-1,0)]),
                    (5,[(0,),(-2,0),(1,1,0),(-2,0,0,0)])]:
        for r,f in enumerate(polys,1):
            got=curves(p,f)
            P=([[1,3,3],[1,1,3]] if p==3 else
               [[1,0,10,0,25],[1,0,5],[1,0,5]])
            require(got==tuple(p**r+1-traces(h,r)[r] for h in P),"actual point counts")
            print(f"F_{p**r} counts {got}")
    a=traces([1,0,10,0,25],9)
    H=gram(5,a,4)
    require(det(gram(5,a,2))>0 and H[2]==[-5*x for x in H[0]]
            and H[3]==[-5*x for x in H[1]],"cyclic rank two")
    print("Repeated roots: scalar cyclic rank 2, multiplicities 2+2.")
    impostor(5,[1,-1,-6,-5,25],[4,79,4550,-422500],5)
    impostor(19,[1,-7,23,-133,361],[4,255,302366,-12867123],25)
    print("PASS. Exact finite diagnostics, no inferred geometric positivity.")
