#!/usr/bin/env python3
"""Blind collision protocol with exact integer phase arithmetic, Python 3.

Each state is a tuple of exponents modulo p with all magnitudes D^(-1/2),
in a secretly permuted and rephased computational basis. No numerical roots.
"""
from fractions import Fraction
from itertools import product
from random import Random

def require(test, message):
    if not test:
        raise ArithmeticError(message)

def quadratic(p,s,d):
    # For 1,t in F_p[t]/(t^2-s*t+d), these are the forms recording
    # the t-coefficient of xy and txy respectively.
    return (0,1,s),(1,s,s*s-d)

def hide_bases(p,s,d,rng):
    V = list(product(range(p),repeat=2))
    origin,first,second = (0,0,0),*quadratic(p,s,d)
    rng.shuffle(V)
    twist = [rng.randrange(p) for _ in V]
    half = (p+1)//2
    def rays(S):
        a,b,c = S
        out = []
        for k,l in V:
            phase = rng.randrange(p)
            out.append(tuple((phase+h+k*x+l*y+half*(a*x*x+2*b*x*y+c*y*y))%p
                             for (x,y),h in zip(V,twist)))
        rng.shuffle(out)
        return out
    return rays(origin),rays(first),rays(second)

def calibrate(p, Fourier):
    # The arbitrary first computational position acts as origin. Dephase
    # every column with the first Fourier ray. The normalized transition
    # rows form a group under entrywise multiplication of the phases.
    D = len(Fourier)
    f = Fourier[0]
    rows = [tuple((g[i]-f[i]-g[0]+f[0])%p for g in Fourier) for i in range(D)]
    lookup = {row:i for i,row in enumerate(rows)}
    require(len(lookup)==D,'duplicate row')
    return [[lookup[tuple((a+b)%p for a,b in zip(u,v))] for v in rows] for u in rows]

def two_copy_wires(p,plus,a,b):
    # Pull back amplitudes along the invertible map
    # (m,y) |-> (a m + b y, b m - a y).
    D = len(plus)
    require((a*a+b*b)%p!=0,'singular wire')
    scalars = [[0]*D]
    for _ in range(p-1):
        scalars.append([plus[j][k] for j,k in enumerate(scalars[-1])])
    A,B,minusA = (scalars[k%p] for k in (a,b,-a))
    wires = [[(plus[A[m]][B[y]],plus[B[m]][minusA[y]]) for y in range(D)] for m in range(D)]
    require(len({pair for row in wires for pair in row})==D**2,'not a permutation')
    return wires

def two_copy(p,f,h,wires):
    # Use f to set the phases of the individual computational kets. Encode
    # that basis identically in all registers. Its arbitrary global phase
    # cancels from the controlled permutation on two copies.
    rel = [(x-y)%p for x,y in zip(h,f)]
    tensor = [[(rel[i]+rel[j])%p for i,j in row] for row in wires]
    # Exact separability of the output, witnessed by all the cross ratios.
    require(all((e+tensor[0][0]-row[0]-tensor[0][j])%p==0
                for row in tensor for j,e in enumerate(row)), 'entangled output')
    return tuple((row[0]+phase)%p for row,phase in zip(tensor,f))

def one_synthesis(p,f,h,u):
    # Equality projection on h^tensor-u, followed by f^* on each spare output.
    # After normalization, only the exponent changes. No i is measured.
    D = len(h)
    require(len(f)==D and u>=1,'invalid synthesis')
    return tuple((u*x-(u-1)*y)%p for x,y in zip(h,f)),Fraction(1,D**(2*(u-1)))

def overlap(p,state,g):
    # Squared inner product. The p root exponents have multiplicities N[b].
    # Abs² has coefficients A[k]=sum_b N[b] N[b+k].
    # In these examples every A[1]...A[p-1] agrees, so the exact result
    # follows by sum_{k=1}^{p-1} zeta^k = -1.
    hist = [0]*p
    for x,y in zip(state,g):
        hist[(x-y)%p] += 1
    coeff = [sum(n*hist[(i+j)%p] for i,n in enumerate(hist)) for j in range(p)]
    require(len(set(coeff[1:]))==1,'irrational probability encountered')
    return Fraction(coeff[0]-coeff[1],len(state)**2)

def distribution(p,state,setting):
    probabilities = [overlap(p,state,g) for g in setting]
    require(sum(probabilities)==1 and min(probabilities)>=0,'invalid Born normalization')
    return (sum(x*x for x in probabilities),sum(x>0 for x in probabilities))

def nullity_oracle(p,s,d,u):
    B,C = quadratic(p,s,d)
    a,b,c = [(x-u*y)%p for x,y in zip(C,B)]
    return sum((a*x+b*y)%p==0 and (b*x+c*y)%p==0
               for x,y in product(range(p),repeat=2))

def main():
    rng = Random(546261)
    p = 7
    D = p*p
    print('D=49. Each row gives the integer u, support size and measured collision probability.')
    worlds = [('field',2,2),('split',1,1),('dual',4,4)]
    signatures = set()
    for name,s,d in worlds:
        F,H,G = hide_bases(p,s,d,rng)
        plus = calibrate(p,F)
        # One unlabelled Fourier ray, every chirp outcome, and a second
        # test sweeping every Fourier ray against one fixed chirp ray.
        pairs = [(F[0],h) for h in H]+[(f,H[0]) for f in F[1:]]
        row = []
        for u in range(1,p):
            expected = Fraction(nullity_oracle(p,s,d,u),D)
            tests = pairs if u in (2,3) else pairs[:3]
            a,b = next((a,b) for a,b in product(range(1,p),range(p)) if (a*a+b*b)%p==u)
            if u in (2,3):
                require((a,b)=={2:(1,1),3:(1,3)}[u],'unexpected calibration')
            wires = two_copy_wires(p,plus,a,b)
            for f,h in tests:
                state = two_copy(p,f,h,wires)
                collision,support = distribution(p,state,G)
                alternative,_ = one_synthesis(p,f,h,u)
                require(distribution(p,alternative,G)==(collision,support),
                        'postselected control disagrees')
                require(collision==expected and support*collision==1,'character moment failed')
            row.append((u,support,collision))
        signatures.add((row[1][2],row[2][2]))
        print(name.ljust(6), ' '.join(f'{u}: {size} @ {prob}' for u,size,prob in row))
    require(len(signatures)==3,'two tests failed to distinguish the worlds')
    print('The collision probabilities at u=2 and u=3 distinguish all three.')
    print('The deterministic two-copy wires for u=2,3 use (a,b)=(1,1),(1,3).')
    print('Only the optional equality-projection control uses postselection, with one-shot successes',
          Fraction(1,D**2),Fraction(1,D**4))
    print('Gauge blinding, Born normalization, kernel formula and selection tests passed.')

if __name__=='__main__':
    main()
