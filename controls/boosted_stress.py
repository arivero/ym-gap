#!/usr/bin/env python3
"""Exact spin algebra and bounds for notes/boosted-stress.md."""
from fractions import Fraction as F
from math import comb
import sympy as sp


def angles():
    # Coordinates (p^+, p^-, p_x,p_y), p^+ = E + p_z, p^-=E-p_z.
    # Work in the common rescaled plus-one frame. Parametrize the two
    # positive half-angle tangents independently, with scale Q=1.
    z,h=sp.symbols('z h', positive=True)
    m=z*(1+h**2)/(1-z**2*h**2)
    n=h*(1+z**2)/(1-z**2*h**2)
    a=sp.cancel((1+n*n-m*m)/2)
    b=1-a
    d=sp.cancel(a+m*z)
    assert sp.cancel(d-b-n*h)==0
    assert sp.cancel(d*d-a*a-m*m)==0
    assert sp.cancel(m-z*(d+a))==sp.cancel(n-h*(d+b))==0
    def dot(u,v):
        return sp.cancel((u[0]*v[1]+u[1]*v[0])/2-u[2]*v[2]-u[3]*v[3])
    N=sp.Matrix([0,2,0,0])
    p=sp.Matrix([1,m*m,0,0])
    q=sp.Matrix([1,1+n*n,1,0])
    e=q-p
    assert dot(e,e)==-1 and sp.cancel(dot(e,p)-a)==0
    assert sp.cancel(dot(e,q)+b)==0
    xi,xf=e-a*N,e+b*N
    li,lf=p/m-m*N,q/n-n*N
    ti=(a*xi+m*li)/d
    tf=(b*xf-n*lf)/d
    assert all(sp.cancel(x)==0 for x in ti+tf)
    assert dot(ti,p)==dot(ti,q)==0 and dot(ti,ti)==-1
    for X,Z,P in [(xi,li,p),(xf,lf,q)]:
        assert dot(X,X)==dot(Z,Z)==-1
        assert dot(X,Z)==dot(X,P)==dot(Z,P)==0
    print('Unequal-mass rotation, transverse plane and half-angles pass')


def coherent():
    x,y=sp.symbols('x y',real=True)
    U=sp.Matrix([1,sp.I,0])/sp.sqrt(2)
    Z=sp.Matrix([0,0,1])
    def state(z):
        u=U+sp.sqrt(2)*z*Z-z**2*U.conjugate()
        assert sp.expand(u.dot(u))==0
        return sp.kronecker_product(u,u).expand()
    v=state(x)
    assert sp.simplify((state(y).adjoint()*v)[0]-(1+x*y)**4)==0
    B=sp.Matrix.hstack(*(v.applyfunc(lambda p:p.coeff(x,i)) for i in range(5)))
    assert sp.simplify(B.adjoint()*B)==sp.diag(*(comb(4,i) for i in range(5)))
    # An arbitrary common-axis allowed matrix entry gives a polynomial in
    # the light-front spin variables. The forbidden coefficients impose a
    # double zero at the rotated origin. Check every allowed matrix unit.
    u,w=sp.symbols('u w',real=True)
    for i in range(5):
        for j in range(5):
            if abs(4-i-j)>2:
                continue
            g=(x-u)**i*(1+x*u)**(4-i)*(y-w)**j*(1+y*w)**(4-j)
            poly=sp.Poly(g,x,y)
            lhs=poly.coeff_monomial(1)
            rhs=sum((r+s-1)*v*u**r*w**s for (r,s),v in poly.terms() if r+s>=2)
            assert sp.expand(lhs-rhs)==0
    print('Spin-two polynomial, normalized weights and all allowed angular entries pass')


def bounds():
    r,t=F(1,8),F(1,9)
    assert t/(1-t*r)<=r
    c=[1,2,F(5,2),2,1]
    total=sum((a+b-1)*r**(a+b)*x*y for a,x in enumerate(c)
              for b,y in enumerate(c) if a+b>=2)
    assert total==F(3508231,16777216)<F(1,4)
    assert (1-F(1,4)-F(1,2))/(2-F(1,2))==F(1,6)
    assert 2*2*(1-F(1,4))/9**2==F(1,27)
    print('Null detector contraction, escaped fraction and radius constants pass')


if __name__=='__main__':
    angles()
    coherent()
    bounds()
