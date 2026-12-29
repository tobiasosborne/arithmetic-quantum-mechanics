#!/usr/bin/env python3
"""Read the first two point counts of three finite F_2-schemes by exact joint measurements.

Python 3 standard library only. Each hidden world uses the same four settings
(delta, Fourier, chirp Q_1, chirp Q_t) on a 16-dimensional register.
The measurement side gets no coefficients or ring operations.
"""
from fractions import Fraction
from itertools import product
from random import Random

def require(test, message):
    if not test:
        raise ArithmeticError(message)

D = 16
WIDTH = 4

def character(label,x):
    return -1 if (label & x).bit_count()%2 else 1

def make_world(s,d,rng):
    # F2[t]/(t^2 - s*t + d). Encode a+b*t by bits a,b.
    def times_t(x):
        a,b = x & 1,x>>1
        return d*b + 2*(a^s*b)
    coordinates = list(range(D))
    rng.shuffle(coordinates)
    twist = [rng.choice([-1,1]) for _ in coordinates]
    def setting(operator):
        labels = list(range(D))
        rng.shuffle(labels)
        rays = []
        for label in labels:
            sign = rng.choice([-1,1])
            rays.append([sign*phase*character(label,v)*character(v>>2,operator(v&3))
                         for phase,v in zip(twist,coordinates)])
        return rays
    return setting(lambda x:0),setting(lambda x:x),setting(times_t)

def calibrate(world):
    F,B,C = world
    f = F[0]
    # The first Fourier ray fixes phases in the coordinate basis.
    rows = [tuple(g[i]*g[0]*f[i]*f[0] for g in F) for i in range(D)]
    # Choose any binary basis for the recovered additive group.
    position = {row:i for i,row in enumerate(rows)}
    order = [rows[0]]
    for row in rows:
        if row not in order:
            order += [tuple(a*b for a,b in zip(row,r)) for r in order]
    require(len(order)==D and set(order)==set(rows),'invalid additive chart')
    def express(ray):
        return [ray[position[row]]*f[position[row]] for row in order]
    recovered = {tuple(col[0]*x for x in col) for col in map(express,F)}
    ideal = {tuple(character(k,x) for x in range(D)) for k in range(D)}
    require(recovered==ideal,'Fourier readout mismatch')
    return express(B[0]),express(C[0])

def hadamard(a):
    # Integer Walsh transform with no normalization.
    step = 1
    while step<len(a):
        for start in range(0,len(a),2*step):
            for i in range(start,start+step):
                s,t = a[i],a[i+step]
                a[i],a[i+step] = s+t,s-t
        step *= 2

def probe(B,C,r,rows):
    # F2-linear shear with pullback y_j -> y_j + sum_i rows[j]_i x_i.
    # Start with r copies of a ray from C and one B ray per auxiliary y.
    # Measure y computationally and x in the Fourier basis. No postselection.
    main = list(product(range(D),repeat=r))
    def xor_selected(x,mask):
        out = 0
        for bit,value in enumerate(x):
            if (mask>>bit)&1:
                out ^= value
        return out
    def describe(x):
        h = 1
        for value in x:
            h *= C[value]
        return h,[xor_selected(x,L) for L in rows]
    shifts = [describe(x) for x in main]
    support,total,fourth = 0,0,0
    peak = 0
    for y in product(range(D),repeat=len(rows)):
        wave = []
        for phase,shift in shifts:
            for a,b in zip(y,shift):
                phase *= B[a^b]
            wave.append(phase)
        hadamard(wave)
        for k in wave:
            if k:
                if peak==0:
                    peak = abs(k)
                require(abs(k)==peak,'nonuniform support')
                support += 1
                total += k*k
                fourth += k**4
    require(total==D**(2*r+len(rows)),'probabilities do not sum to one')
    collision = Fraction(fourth,total**2)
    require(collision*support==1,'wrong collision')
    ratio = collision*D**(r+len(rows))
    return support,collision,ratio

def main():
    # Coordinates 1 and alpha in F4, alpha^2=alpha+1.
    # For each u use binary row masks L_j such that sum_j L_j^t L_j
    # equals multiplication by u, symmetric in these coordinates.
    probes = {1:{'0':[],'1':[1]},2:{'0':[],'1':[1,2],'alpha':[1,3],'1+alpha':[2,3]}}
    oracle = {'F4':(1,1,[0,2]),'F2 x F2':(1,0,[2,2]),'F2[e]/e²':(0,0,[1,1])}
    rng = Random(78324)
    for name,(s,d,truth) in oracle.items():
        B,C = calibrate(make_world(s,d,rng))
        counts = []
        print(name)
        for r,tests in probes.items():
            n = 0
            for u,rows in tests.items():
                support,collision,ratio = probe(B,C,r,rows)
                # The only decision is whether the support is deficient.
                n += int(ratio>1)
                print(f'  F_{2**r} point {u:7s} registers={r+len(rows)}  support={support:5d}  collision={str(collision):>7s}  ratio={ratio}')
            counts.append(n)
        require(counts==truth,'wrong point counts')
        print('  Recovered F2,F4 point counts',counts)
    print('All exact tests passed. The experiment uses one to four registers, with no postselection.')

if __name__=='__main__':
    main()
