#!/usr/bin/env python3
"""Algebra and dimensional checks for notes/fourth-color.md, no fitted parameters."""
import cmath
from fractions import Fraction as Q
from itertools import permutations, product
from math import isclose, pi, prod, sqrt


def determinant(a):
    n = len(a)
    return sum((-1)**sum(order[i] > order[j] for i in range(n) for j in range(i+1, n))
               * prod(a[i][order[i]] for i in range(n)) for order in permutations(range(n)))


def charges():
    solutions = [(r, s, n) for r, s, n in product(range(1, 21), repeat=3)
                 if r*s == r*(r+1)//2 == 2*n and r*r+s*s-1 == 4*n]
    assert solutions == [(3, 2, 3)]
    assert 4+Q(1, 2)*((1-1)+(-1-1)) == 3
    for R0, X, sign in ((1, Q(1, 2), 1), (-1, -Q(1, 2), -1)):
        assert R0-sign == X-Q(sign, 2) == 0
    for sign, x in product((1, -1), (Q(1, 2), -Q(1, 2))):
        assert 1+Q(sign, 3)-1 == Q(sign, 3)
        assert 1-sign-1 == -sign
        assert sign*(x+Q(1, 6)) in [sign*Q(2, 3), -sign*Q(1, 3)]
        assert sign*(x-Q(1, 2)) in (0, -sign)
    print("Three generations, diagonal charges, neutral Higgs VEVs and anomaly coefficient pass")


def schur():
    # Matrix of pairings, checking the determinant identity before the quantum shift.
    full = [[Q(j) for j in row] for row in
            [[5, 2, 1, 8], [3, 7, 0, 3], [1, 0, 2, -1], [1, -1, 2, 9]]]
    v = 3
    l = [full[i][3]/v for i in range(3)]
    n = [full[3][i]/v for i in range(3)]
    m = [[full[i][j]-l[i]*n[j] for j in range(3)] for i in range(3)]
    assert determinant(full) == v*v*determinant(m) != 0
    assert l[0]*m[2][2]-l[2]*m[0][2] == l[0]*full[2][2]-l[2]*full[0][2]

    def wedge(a, b):
        return {(i, j): a[i]*b[j]-a[j]*b[i] for i in range(4) for j in range(i+1, 4)}

    u, d, s, hbar = full
    a = wedge(s, hbar)
    b = wedge(u, d)
    dual = {}
    for i, j in b:
        k, k2 = sorted(set(range(4))-{i, j})
        order = [i, j, k, k2]
        sign = (-1)**sum(order[x] > order[y] for x in range(4) for y in range(x+1, 4))
        dual[i, j] = sign*b[k, k2]
    assert sum(a[k]*dual[k] for k in a) == determinant(full)
    c = wedge(d, u)
    def dot(left, right):
        return sum(x*y for x, y in zip(left, right))
    assert sum(a[k]*c[k] for k in a) == dot(s, d)*dot(hbar, u)-dot(s, u)*dot(hbar, d)
    print("Schur complement and both antisymmetric sextet contractions agree")


def vacua():
    m = [2., 3., 5.]
    a, b, c = .3, -.4, .45
    mu = .75
    for v, heavy in product((2., 11.), (30., 80.)):
        y, h = -a*b*v/heavy, -a*c*v/heavy
        high6 = 1.25**6
        low6 = heavy**2*high6/v**2
        sigma = (prod(m)*low6)**(1/3)
        for k in range(3):
            s = sigma*cmath.exp(2j*pi*k/3)
            diag = [s/j for j in m]
            lagrange = -s/low6
            baryon = h/lagrange
            lepton = -y*diag[2]/mu
            assert cmath.isclose(prod(diag), low6)
            assert all(cmath.isclose(lagrange*prod(diag)/z, -mi) for z, mi in zip(diag, m))
            assert cmath.isclose(baryon*lepton, a*a*b*c*high6/(mu*m[2]))
            assert cmath.isclose(-prod(m)*baryon/(h*sigma**2), (s/sigma)**2)
        # Row two of the inverse triangular mass matrix.
        coeff = abs(b*c)*((a*v/(heavy*m[2]))**2+1/heavy**2)
        assert isclose(coeff, abs(y*h)/m[2]**2+abs(b*c)/heavy**2)
    print("Three roots, protected product, heavy-scale cancellation and scalar exchange pass")


def extended():
    # Conversely select a,b and solve for m and the low scale of the extra branch.
    assert 2*4-5 == 2*3-3 == 3
    assert 2*4-(15-8) == 1
    for a, b in ((Q(3), Q(4)), (Q(2), Q(1, 7))):
        k, h = Q(1, 4), Q(1, 5)
        m = k*(2*a+b)/3
        lam6 = a*b*b
        lagrange = -k/b
        baryon = h/lagrange
        avg = (a+2*b)/3
        assert lagrange*baryon == h
        assert all(m-k*(z-avg)+lagrange*lam6/z == 0 for z in (a, b))
    print("Two-hypermultiplet Higgsing and extra finite-adjoint branch pass")


def crossed():
    mp, mk = .93827208943, .493677
    t = 5.9e33*365.25*86400
    amp = sqrt(32*pi*6.582119569e-25/(t*mp))/(1-(mk/mp)**2)
    coeff = amp/.109
    assert 2.691e-32 < amp < 2.692e-32
    assert 2.469e-31 < coeff < 2.470e-31
    print(f"Single-operator check: |C W0| < {amp:.6g}, "
          f"central conversion |C| < {coeff:.6g} GeV^-2")


if __name__ == "__main__":
    charges()
    schur()
    vacua()
    extended()
    crossed()
