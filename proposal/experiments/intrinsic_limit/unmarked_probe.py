#!/usr/bin/env python3
"""An operational test of the unmarked invariant, using exact phase exponents.

Python >= 3.9, standard library only. Run in the directory containing
intrinsic_limit.py. The experiment evaluates four-ray loops in all 24
charts after independent random relabeling and phase changes.
"""
from itertools import product, permutations
from random import Random

from intrinsic_limit import (require, ZERO, forms, charpoly, inverse,
                             combine, mm, mv, dot, J, cubic_data,
                             integral_J_check, matching_triples)


def simulated_device(p, f, order, rng):
    """Output tables of root exponents. Keep the hidden basis identities here."""
    N = p**3
    labels = [None, ZERO, *forms(f)[:2]]
    S1,S2,S3,S4 = (labels[i] for i in order)
    rays = list(product(range(p),repeat=3))
    rng.shuffle(rays)
    gauge = [rng.randrange(p) for x in rays]
    half = pow(2,-1,p)

    def column(S,k):
        # Exponent of sqrt(N)<S1,x|S,k>, up to one constant per column.
        # For finite slope differences, completing the square leaves a
        # Gauss phase independent of x, which cancels in the projector loop.
        g = rng.randrange(p)
        if S1 is None:
            e = [half*dot(x,mv(S,x))+dot(k,x) for x in rays]
        elif S is None:
            e = [-half*dot(k,mv(S1,k))-dot(k,x) for x in rays]
        else:
            D = inverse(combine(S,S1,-1,p),p)
            e = []
            for x in rays:
                u = tuple(a-b for a,b in zip(x,k))
                e.append(-half*dot(u,mv(D,u)))
        return [(a-b+g)%p for a,b in zip(e,gauge)]

    def loop(S,k):
        v = column(S,k)
        # Exponent of N^2 Tr(P_x P_v P_o P_r), with o the first ray.
        return [(a-v[0]+r[0]-b)%p for a,b in zip(v,r)]

    candidates = rays.copy()
    rng.shuffle(candidates)
    r = column(S2,candidates.pop())
    cols = []
    # Observe Fourier-like columns until all first-setting rays separate.
    for k in candidates:
        h = loop(S2,k)
        if len(set(zip(*(cols+[h])))) > p**len(cols):
            cols.append(h)
            if len(cols)==3:
                break
    require(len(cols)==3, "second setting fails to resolve first")
    return cols, loop(S3,rng.choice(rays)), loop(S4,rng.choice(rays))


def blind_H(p, data):
    """No polynomial, measurement roles or outcome labels are passed in."""
    cols,b,c = data
    chart = list(zip(*cols))
    require(len(set(chart)) == len(chart) == p**3, "not a coordinate chart")
    E = [(1,0,0),(0,1,0),(0,0,1)]
    def form_from_column(col):
        z = dict(zip(chart,col))
        def pol(x,y):
            u = tuple((a+b)%p for a,b in zip(x,y))
            return (z[u]-z[x]-z[y])%p
        Q = tuple(tuple(pol(x,y) for y in E) for x in E)
        half = pow(2,-1,p)
        linear = tuple((z[x]-half*dot(x,mv(Q,x)))%p for x in E)
        require(all((z[x]-half*dot(x,mv(Q,x))-dot(linear,x))%p==0
                    for x in chart), "phase residual")
        return Q
    B = form_from_column(b)
    C = form_from_column(c)
    T = mm(inverse(B,p),C,p)
    return charpoly(J(T,p),p)


def check(p):
    rng = Random(p*196)
    # g(t) = f(t-1), so the input curves have identical point counts.
    f = (1,-1,0)
    g = (1,2,-3)
    triples = matching_triples(p, f, g)
    require(len(triples)==4,"not every ordered triple matched")
    n,a,roots = cubic_data(f,p)
    require((n,a,roots)==cubic_data(g,p),"input data differ")
    print("p =",p,"input curves: points",n,"trace",a,"base roots",roots)
    print("  all four corresponding ordered triples matched by congruence")
    output_traces=[]
    for poly,expected in [(f,(-1,-1,-7)),(g,(-343,167,-25))]:
        integral_J_check(forms(poly)[2],expected,1)
        answers=set()
        for order in permutations(range(4)):
            data=simulated_device(p,poly,order,rng)
            H=blind_H(p,data)
            answers.add(H)
            require(H==tuple(x%p for x in expected),"bad unmarked H")
        require(len(answers)==1,"order dependence")
        H=answers.pop()
        nH,aH,rH=cubic_data(H,p)
        print("  24 orders. H =",H,"points",nH,"trace",aH,"base roots",rH)
        output_traces.append(aH)
        # Negative control: alter one value of the last chirped column.
        data[-1][-1]=(data[-1][-1]+1)%p
        try:
            blind_H(p,data)
        except ArithmeticError as exc:
            require(str(exc)=="phase residual","wrong control failure")
        else:
            raise ArithmeticError("single corrupted loop accepted")
    require(abs(output_traces[0])!=abs(output_traces[1]),"no separation")
    print("  both corrupted-loop controls were detected")


if __name__=="__main__":
    for p in (7,13):
        check(p)
    print("PASS")
