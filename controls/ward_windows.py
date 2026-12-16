#!/usr/bin/env python3
"""Exact matching, inverse moment and planar difference checks for ward-windows."""
import sympy as sp
from itertools import product


def scalar_pair():
    r=sp.Symbol('r',positive=True)
    x=sp.symbols('x:4',real=True)
    v=sp.symbols('v:4',real=True)
    free=1/(4*sp.pi**2*sum(t**2 for t in x))
    tensor=[sum(u**2 for u in v)/2-u**2 for u in v]
    theta=sum(tensor)
    pairs=[]
    for j in range(4):
        values={t:r*int(i==j) for i,t in enumerate(x)}
        cov=sp.Matrix(4,4,lambda a,b:-sp.diff(free,x[a],x[b]).subs(values))
        # Wick expansion of Theta*Theta, scalar contraction included.
        pairs.append(2*sp.trace(cov.T*cov)+4*(sp.Matrix(v).T*cov*sp.Matrix(v))[0])
    for i,j in product(range(4),repeat=2):
        assert sp.expand(sp.pi**2*r**4*(pairs[i]-pairs[j])/8-tensor[i]+tensor[j])==0
    assert sp.expand((theta+sum(sp.pi**2*r**4*(pairs[3]-pairs[j])/8 for j in range(3)))/4-tensor[3])==0
    print('All ordered scalar trace differences and the temporal reconstruction pass')


def spectral():
    # Finite positive-measure checks, with arbitrary positive spectral
    # variables, primitive norms and regulator.
    x,y,a,b,e=sp.symbols('x y a b e',positive=True)
    w=[(a,x),(b,y)]
    def J(n):
        return sum(c/(u+e)**n for c,u in w)
    exact=sum(c*u**2/(u+e)**6 for c,u in w)
    surplus=sum(c*e*(2*u+e)/(u+e)**6 for c,u in w)
    assert sp.cancel(J(4)-exact-surplus)==0
    assert sp.factor((J(0)*J(-2)-J(-1)**2)-a*b*(x-y)**2)==0
    t=sp.symbols('t')
    assert sp.expand(sum((-1)**j*sp.binomial(4,j)*t**(4-j) for j in range(5))-(t-1)**4)==0
    # The choice of radius threshold in the three-point test.
    R,P,C=sp.symbols('R P C',positive=True)
    cutoff=1/(4*sp.sqrt(C)*R*(P*R)**sp.Rational(3,2))
    assert 4*C*(P*R)**3*cutoff**2*R**2==sp.Rational(1,4)
    print('Moment surplus, variance identity, fourth time difference and gap margin pass')


if __name__=='__main__':
    scalar_pair()
    spectral()
