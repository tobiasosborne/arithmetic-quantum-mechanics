#!/usr/bin/env python3
"""Check phase intertwiners and composition for all additive unital candidates."""
from collections import Counter
from itertools import product
from finite_rings import check, tables

names = ("F4","split","dual","Z4","two_jets")
rings = {s:tables(s) for s in names}

def candidates(source,target):
    n,A,_,_ = rings[source]
    m,B,_,_ = rings[target]
    if source=="Z4":
        v=[0,1]
        for _ in range(2):
            v.append(B(v[-1],1))
        yield tuple(v)
    elif target!="Z4":  # otherwise 1+1=0 fails in the target
        for extra in product(range(m), repeat=n.bit_length()-2):
            v=[0,1]
            for a in extra:
                v += [B(x,a) for x in v]
            yield tuple(v)

def support(source,target,v):
    n,_,_,chi = rings[source]
    m,_,_,eta = rings[target]
    pullback = {tuple(chi(u,x) for x in range(n)):u for u in range(n)}
    fdual = [pullback[tuple(eta(w,v[x]) for x in range(n))] for w in range(m)]
    return {((x,fdual[w]),(v[x],w)) for x,w in product(range(n),range(m))}

def test_map(source,target,v):
    n,A,R,chi = rings[source]
    m,B,S,eta = rings[target]
    check(v[1]==1 and all(v[A(i,j)]==B(v[i],v[j]) for i,j in product(range(n),repeat=2)),
          "candidate must be additive and unital")
    K = support(source,target,v)
    # Off-diagonal phases cancel on zero entries. Check all nonzero entries.
    images = [[s for s in range(m) if all(chi(a,R(r,x))==eta(b,S(s,y))
                                         for (x,a),(y,b) in K)] for r in range(n)]
    multiplicative = all(v[R(i,j)]==S(v[i],v[j]) for i,j in product(range(n),repeat=2))
    check(all(images)==multiplicative,"intertwining criterion")
    check(all(set(row)<=set([v[r]]) for r,row in enumerate(images)),"unique slope")
    return K if multiplicative else None

def main():
    maps = {}
    count = 0
    for s,t in product(names,repeat=2):
        for v in candidates(s,t):
            count+=1
            K=test_map(s,t,v)
            if K is not None:
                maps[s,t,v]=K
    comps=0
    for (s,t,v),K in maps.items():
        for (u,w,z),L in maps.items():
            if t!=u:
                continue
            composite=tuple(z[i] for i in v)
            counts=Counter((a,c) for a,b in K for d,c in L if b==d)
            check(counts==Counter(maps[s,w,composite]),"amplitude composition")
            comps+=1
    print(f"PASS. {count} unital additive candidates, {len(maps)} ring maps, {comps} composites.")

if __name__=="__main__":
    main()
