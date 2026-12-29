#!/usr/bin/env python3
"""Recover the monic quadratic from anonymized coherent ray comparisons.

The readout uses invariant four-cycles and mixed triangle differences.
Input tables contain no matching between the outcomes of different ports.
Signs use the same return-phase convention as blind_seed.py.
"""
import argparse
from itertools import product
from blind_seed import P, N, CASES, physical_source, require


def plus(a,b):
    return tuple((x+y)%P for x,y in zip(a,b))


def calibration(tables, s):
    G=tables[0,s]
    out={}
    for k in range(N):
        # x0 and k0 are the first handles after independently shuffling.
        w=tuple((G[x][k]-G[0][k]+G[0][0]-G[x][0])%P for x in range(N))
        out[w]=k
    require(len(out)==N,"outcomes fail to identify characters")
    return out


def readout(tables):
    maps={s:calibration(tables,s) for s in (1,2,3)}
    L=sorted(maps[1])
    require(all(sorted(M)==L for M in maps.values()),"label sets do not align")
    zero=(0,)*N
    require(L[0]==zero,"no origin")
    u=L[1]
    line={tuple(a*x%P for x in u) for a in range(P)}
    v=next(x for x in L if x not in line)
    coord={tuple((a*x+b*y)%P for x,y in zip(u,v)):(a,b)
           for a,b in product(range(P),repeat=2)}
    require(sorted(coord)==L,"failed group-law reconstruction")
    forms=[]
    for i,j in [(1,2),(1,3),(2,3)]:
        def triangle(k,l):
            return (tables[0,i][0][k]+tables[i,j][k][l]-tables[0,j][0][l])%P
        T={a:triangle(0,maps[j][a]) for a in L}
        def rho(a,b):
            return (T[plus(a,b)]+T[zero]-T[a]-T[b])%P
        mat=[[rho(a,b) for b in (u,v)] for a in (u,v)]
        # Check the mixed second difference directly on all named handles.
        for a,b in product(L,repeat=2):
            k,l = maps[i][a],maps[j][b]
            mixed=(triangle(k,l)+triangle(0,0)-triangle(k,0)-triangle(0,l))%P
            ra,rb=coord[a],coord[b]
            bilinear=sum(ra[r]*mat[r][s]*rb[s] for r,s in product(range(2),repeat=2))
            require(mixed==(-bilinear)%P,"inconsistent coherent outcome matching")
        forms.append(mat)
    B,C,D=forms
    # Solve rho_C(Au,v)=rho_B(u,v) by character uniqueness, without
    # reconstructing the hidden coordinate assignment or choosing a reference ray phase.
    def column(w):
        a,b=w
        u,v=(a*C[0][0]+b*C[0][1])%P,(a*C[1][0]+b*C[1][1])%P
        return u,v
    inv={column(w):w for w in product(range(P),repeat=2)}
    require(len(inv)==N,"singular phase table")
    a,c=inv[tuple(B[0])]
    b,d=inv[tuple(B[1])]
    return (a+d)%P,(a*d-b*c)%P


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--red",action="store_true",help="mismatch two outcome handles in one comparison")
    args=parser.parse_args()
    for name,(s,d) in CASES.items():
        total=0
        for seed in range(3):
            source=physical_source(s,d,seed+83)
            if args.red:
                source[1,3][1],source[1,3][2]=source[1,3][2],source[1,3][1]
            for sign in (-1,1):
                tables={key:[[(sign*x)%P for x in row] for row in table]
                        for key,table in source.items()}
                require(readout(tables)==(s,d),"relative characteristic polynomial mismatch")
                total+=1
        print(f"{name:5} recovered (s,d)=({s},{d}) under {total} trials including complex conjugation")
    print("All outcome alignment and mixed second-difference checks passed.")


if __name__=="__main__":
    try:
        main()
    except ValueError as exc:
        raise SystemExit("FAIL: "+str(exc))
