#!/usr/bin/env python3
"""Exact tests for current-support.md. Work in a timelike rest frame."""
from fractions import Fraction as F
import sympy as sp

i=sp.I
s=[sp.eye(2),sp.Matrix([[0,1],[1,0]]),sp.Matrix([[0,-i],[i,0]]),sp.diag(1,-1)]
ep=i*s[2]
zero=sp.zeros(2)


def diamond():
    # Unit missing diamond. Arbitrary margin h from the limiting propagation
    # radius. Take the spatial ring r=1/2-h, endpoint slack h.
    h=sp.Symbol('h',positive=True)
    r=sp.S.Half-h
    W=sp.S.One/3
    R=2*W-2*h
    d=sp.expand((W+r-h)**2-r**2-R**2)
    assert d==h/3-h**2
    assert sp.expand((1-h)-W-R)==h
    assert sp.expand(W-R)==-sp.S.One/3+2*h
    print('Cauchy ball margins and one-third diamond pass')


def projector():
    R=sp.eye(6)-sp.Matrix.vstack(*s[1:])*sp.Matrix.hstack(*s[1:])/3
    assert R*R==R==R.adjoint() and R.rank()==4
    L=sp.Matrix.vstack(*(sp.Matrix.hstack(*(
        (int(j==k)*s[h]+int(h==k)*s[j])/2-int(j==h)*s[k]/3
        for k in range(1,4))) for h in range(1,4) for j in range(1,4)))
    assert L.rank()==4 and L*R==L
    assert sp.simplify(L.adjoint()*L-5*R/2)==sp.zeros(6)
    x=sp.symbols('p:3',real=True)
    B=sp.Matrix.vstack(*(a*s[0] for a in x))
    assert sp.simplify(B.adjoint()*R*B-sp.Rational(2,3)*sum(a*a for a in x)*s[0])==zero
    print('Spin-3/2 projector, stress variation and P-wave factors pass')
    return R


def va(R):
    # Three future null momenta with timelike sum. Omit the overall
    # Noether normalization of the cubic term.
    p=[sp.Matrix([E,x,y,0]) for E,x,y in [(3,3,0),(4,0,4),(5,-3,-4)]]
    lam=[sp.Matrix([E,-x-i*y])/sp.sqrt(E) for E,x,y,z in p]
    def sl(v):
        return v[0]*s[0]-sum((v[a]*s[a] for a in range(1,4)),zero)
    for a,b in zip(lam,p):
        assert sp.simplify(a*a.adjoint()-sl(b))==zero
    b=[a.conjugate() for a in lam]
    def piece(j,k,a):
        f=((ep*lam[0]).T*s[a]*(ep*b[j]))[0]
        return f*sl(p[j]-p[0])*ep*b[k]
    cubic=sp.Matrix.vstack(*(piece(1,2,a)-piece(2,1,a) for a in range(1,4)))
    bracket=(b[1].T*ep*b[2])[0]
    target=bracket*sp.Matrix.vstack(*(p[0][j]*lam[0] for j in range(1,4)))
    assert sp.simplify(R*(cubic+4*target))==sp.zeros(6,1)
    assert sp.simplify((cubic.adjoint()*R*cubic)[0])>0
    print('Cubic Goldstino amplitude has nonzero transverse spin-3/2 projection')


def weights():
    for a,b,j,d in [(4,4,4,2),(4,3,3,2),(4,1,3,1),(2,1,3,0),
                     (2,1,1,1),(0,1,1,0)]:
        assert max(0,(a+b-j)//2)==d
    l,p=F('105.6583755'),F('139.57039')
    assert (2*l,p+l,p-l)==(F('211.316751'),F('245.2287655'),F('33.9120145'))
    print('Angular powers and charged example pass')


if __name__=='__main__':
    diamond()
    va(projector())
    weights()
