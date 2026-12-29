#!/usr/bin/env python3
"""Rational congruences and a setting-independent sextic normalization.

Run python3 global_certificates.py with SymPy. Neither finite-field
point counting nor floating point arithmetic is used in this verification.
"""

from itertools import permutations

from sympy import Matrix, Rational as R, eye, expand, factor, symbols, zeros

X, Y = symbols("X Y")
polys = ((1, 0, 2), (1, 3, 4))
certificates = (
    Matrix([[1, 2, -R(9, 2)], [0, 1, 0], [0, 0, 1]]),
    Matrix([[1, 1, 1], [0, 1, 2], [0, 0, 1]]),
    Matrix([[1, 1, -R(2, 3)], [0, 1, R(1, 3)], [0, 0, R(2, 3)]]),
    Matrix([[-2, 0, 0], [1, -3, 0], [1, 6, -3]]) / 3,
)


def require(ok, message):
    if not ok:
        raise AssertionError(message)


def forms(poly):
    coeff = [0, 0, 1]
    for _ in range(3):
        coeff.append(-sum(i*j for i, j in zip(coeff[-3:], poly)))
    B = Matrix(3, 3, lambda i,j: coeff[i+j])
    C = Matrix(3, 3, lambda i,j: coeff[i+j+1])
    c, b, a = poly
    h = X**3 + a*X**2*Y + b*X*Y**2 + c*Y**3
    require(expand((X*B-Y*C).det()/B.det()-h) == 0, "different characteristic polynomial")
    return B, C


def triple_forms(B, C):
    return B, C, C-B, B.inv()-C.inv()


def slopes_in_order(B, C, order):
    # Reorder, send the first setting to infinity, then the second to zero.
    settings = [None, zeros(3), B, C]
    A, *rest = [settings[i] for i in order]
    if A is not None:
        rest = [zeros(3) if M is None else -(M-A).inv() for M in rest]
    F, U, W = rest
    return U-F, W-F


def harmonic(B, C):
    # The divisor contains zero, one, infinity, and the eigenvalues of B^-1 C.
    F = expand(X*Y*(X-Y)*(X*B-Y*C).det()/B.det())
    L = sum(F.subs({X:x,Y:y}) for x,y in [(2,1),(-1,1),(1,2)])
    require(L != 0, "outside the open of harmonic normalization")
    return L, expand(F/L)


def change(F, A):
    x, y = A * Matrix([X,Y])
    return expand(F.subs({X:x, Y:y}, simultaneous=True))


def main():
    m, n = map(forms, polys)
    print("Shared rational triple certificates M^t Q_second M = Q_first")
    for label, U, W, A in zip(("D0B","D0C","DBC","0BC"), triple_forms(*m),
                               triple_forms(*n), certificates):
        require(A.T*W*A == U, "bad congruence " + label)
        print(f"  {label}   det M = {A.det()}   {A.tolist()}")
    print("Every denominator and determinant is invertible away from 2 and 3.")
    flip = Matrix([[0,1],[1,0]])
    complement = Matrix([[-1,1],[0,1]])
    maps = [eye(2), flip, complement, flip*complement,
            complement*flip, flip*complement*flip]
    for poly, (B,C) in zip(polys,(m,n)):
        L, F = harmonic(B,C)
        orbit = {change(F,A) for A in maps}
        actual = {harmonic(*slopes_in_order(B,C,order))[1]
                  for order in permutations(range(4))}
        require(actual == orbit, "descent mismatch")
        c,b,a=poly
        disc = a*a*b*b-4*b**3-4*a**3*c-27*c*c+18*a*b*c
        print(f"Cubic coefficients {poly}, leading one implicit, disc={disc}")
        print(f"  harmonic scalar {L}, normalized binary sextic {factor(F)}")
        print(f"  all 24 setting orders covered; {len(actual)} distinct transformed forms")
    print("PASS. These are identities over Q. See README for reduction hypotheses.")


if __name__ == "__main__":
    main()
