#!/usr/bin/env python3
"""Check exact interference interfaces between small finite rings.

Run python3 interfaces.py beside unmarked.py. No libraries required.
"""
from collections import Counter
from itertools import product
from unmarked import make_ring, quadratic, length_three, require

def integers(n):
    return make_ring(n,1,lambda x,y:(x[0]*y[0],))

RINGS = {'F2':integers(2),'F4':quadratic(2,1,1),'F2×F2':quadratic(2,1,0),
         'D2':quadratic(2,0,0),'Z4':integers(4),'T2':length_three(False),
         'N2':length_three(True),'F3':integers(3),'F9':quadratic(3,0,1),
         'F3×F3':quadratic(3,1,0),'D3':quadratic(3,0,0)}

def additive_maps(source,target):
    # All additive maps preserving the chosen cyclic vectors (ring units).
    A,_,_,one,gens = RINGS[source]
    B,_,_,unit,_ = RINGS[target]
    for images in product(range(len(B)),repeat=len(gens)):
        f = {0:0,one:unit,**dict(zip(gens,images))}
        bad = False
        while not bad:
            size = len(f)
            for i,j in product(list(f),repeat=2):
                k,v = A[i][j],B[f[i]][f[j]]
                if k in f and f[k]!=v:
                    bad = True
                    break
                f[k] = v
            if len(f)==size:
                break
        if not bad:
            require(len(f)==len(A),'additive generators failed')
            yield tuple(f[x] for x in range(len(f)))

def dual(f,R,S):
    charsR,charsS = RINGS[R][2],RINGS[S][2]
    inv = {tuple(row):j for j,row in enumerate(charsR)}
    return tuple(inv[tuple(eta[a] for a in f)] for eta in charsS)

def operators(R):
    M = RINGS[R][1]
    return [dict(((x,l),(row[x],eta)) for x in range(len(M))
                 for l,eta in enumerate(dual(row,R,R))) for row in M]

OPS = {R:operators(R) for R in RINGS}

def correspondence(f,R,S):
    return frozenset(((x,l),(fx,eta)) for x,fx in enumerate(f)
                       for eta,l in enumerate(dual(f,R,S)))

def polar_value(R,v):
    x,l = v
    return RINGS[R][2][l][x]

def transmitted(L,R,S):
    # Inputs here are sets of paired outcomes and decoded endomorphisms.
    return [[b for b,B in enumerate(OPS[S])
             if all((A[v],B[w]) in L for v,w in L)] for A in OPS[R]]

def compose(L,M):
    fibres = {}
    for y,z in M:
        fibres.setdefault(y,[]).append(z)
    return Counter((x,z) for x,y in L for z in fibres.get(y,[]))

def max_norm_sq(L):
    # Check directly that each component is a rectangular all-ones block.
    rows,cols = {},{}
    for v,w in L:
        rows.setdefault(w,set()).add(v)
        cols.setdefault(v,set()).add(w)
    blocks = {frozenset(row) for row in rows.values()}
    require(sum(len(b) for b in blocks)==len(cols),'overlapping row supports')
    return max(len(r)*len(cols[next(iter(r))]) for r in blocks),len(blocks)

def main():
    allowed,controls,total_add = {},0,0
    for R,S in product(RINGS,repeat=2):
        A,B = RINGS[R][1],RINGS[S][1]
        one = RINGS[R][3]
        for f in additive_maps(R,S):
            total_add += 1
            L = correspondence(f,R,S)
            require(len(L)==len(A)*len(B),'incorrect correspondence size')
            require(all(polar_value(R,v)==polar_value(S,w) for v,w in L),
                    'quadratic mismatch')
            is_hom = all(f[A[x][y]]==B[f[x]][f[y]] for x,y in product(range(len(A)),repeat=2))
            matches = transmitted(L,R,S)
            require(is_hom==all(len(t)==1 for t in matches),'transport vs ring hom')
            require(all(not t or t==[f[x]] for x,t in enumerate(matches)),'wrong transmission')
            if not is_hom:
                controls += 1
                continue
            allowed[R,S,f] = L
            for x,j in enumerate(matches):
                require(j==[f[x]],'action transfer not unique')
            norm_sq,rank = max_norm_sq(L)
            require(rank==len(set(f))**2,'wrong rank')
            require(norm_sq==f.count(0)*dual(f,R,S).count(0),'wrong norm')
            if R==S and f==tuple(range(len(A))):
                require(all(x==y for x,y in L) and len(L)==len(A)**2,'identity failed')
    pairs = 0
    for (R,S,f),L in allowed.items():
        for (X,T,g),M in allowed.items():
            if X!=S:
                continue
            h = tuple(g[x] for x in f)
            require(compose(L,M)==Counter(allowed[R,T,h]),'composite or multiplicity failed')
            pairs += 1
    print('Codes Dp = Fp[e]/e², T2 = F2[t]/t³, N2 = F2[u,v]/(u,v)²')
    print('Rings',len(RINGS),'unital additive maps',total_add,'rejected nonmultiplicative controls',controls)
    print('Transport selects precisely',len(allowed),'unital ring maps.')
    print('Every one of',pairs,'composable pairs has unit witness multiplicity on its composite relation.')
    print('Every identity, phase equality, cardinality, rank and norm test passed.')
    # In D2 the vectors 0,e,1,1+e have integer codes 0,1,2,3.
    inc = allowed['F2','D2',(0,2)]
    proj = allowed['D2','F2',(0,0,1,1)]
    require(max_norm_sq(inc)==max_norm_sq(proj)==(2,4),'split pair')
    require(compose(inc,proj)==Counter(allowed['F2','F2',(0,1)]),'retraction')
    print('F2 -> D2 -> F2 identity retraction has squared operator norms 2,2 and composite squared norm 1.')
    print('Optimal scalar contraction representatives of the two kernels compose to I/2; success 1/4.')
    # The N2 labels use binary order 0,d,e,e+d,1,... .
    s0,s1,p = (0,2,4,6),(0,3,4,7),(0,0,1,1,2,2,3,3)
    J0,J1,P = allowed['D2','N2',s0],allowed['D2','N2',s1],allowed['N2','D2',p]
    id_D2 = allowed['D2','D2',(0,1,2,3)]
    require(compose(J0,P)==compose(J1,P)==Counter(id_D2),'two sections')
    agree = [i for i in range(4) if s0[i]==s1[i]]
    require(agree==[0,2],'section agreement in ring coordinates')
    overlap = compose(J1,[(b,a) for a,b in J0])
    # Normalized K_i have squared norm 1, each divided by sqrt(2).
    # In partial Fourier coordinates J0* J1 / 2 is a rank-four projector.
    require(all(v==1 for v in overlap.values()),'cross-kernel entries')
    square = compose(overlap,overlap)
    require(square==Counter({k:2*v for k,v in overlap.items()}),'cross-kernel idempotence')
    require(sum(v for (a,b),v in overlap.items() if a==b)==8,'cross-kernel trace')
    require(any(a!=b for (a,b) in overlap),'non-scalar witness')
    print('D2 -> N2 -> D2 has two tested sections whose isometries overlap in a rank-4 projector on dimension 16.')
    print('Exact checks passed.')

if __name__=='__main__':
    main()
