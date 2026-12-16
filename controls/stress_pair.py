#!/usr/bin/env python3
"""Exact transverse free-stress, Gaussian and moment controls."""
import sympy as sp

x,u,v=sp.symbols('x u v',real=True)
I=sp.I
s=sp.Symbol('s',positive=True)
def dot(a,b):
    return a[0]*b[1]+a[1]*b[0]-a[2]*b[2]-a[3]*b[3]


def photon(p,h):
    a=sp.Matrix([0,(p[2]+I*h*p[3])/p[0],1,I*h])/sp.sqrt(2)
    assert sp.simplify(dot(p,a))==0
    e=sp.Matrix([0,0,1,I])/sp.sqrt(2)
    return dot(e,p)*a-dot(e,a)*p


def weights():
    p=sp.Matrix([x,(u**2+v**2)/(2*x),u,v])
    q=sp.Matrix([1-x,(u**2+v**2)/(2*(1-x)),-u,-v])
    assert sp.simplify(dot(p+q,p+q)-(u*u+v*v)/(x*(1-x)))==0
    a=sp.Matrix(2,2,lambda i,j:sp.cancel(-2*x*(1-x)*
        dot(photon(p,1-2*i),photon(q,1-2*j))/(u+I*v)**2))
    assert (a-sp.Matrix([[0,(1-x)**2],[x**2,0]])).applyfunc(sp.expand)==sp.zeros(2)
    angular=[(x*(1-x))**2,sum(f*f for f in a)]
    weights=[sp.factor(f/sp.integrate(f,(x,0,1))) for f in angular]
    assert weights[0]==30*x**2*(x-1)**2
    assert sp.simplify(weights[1]-sp.Rational(5,2)*(x**4+(1-x)**4))==0
    for f in weights:
        assert sp.integrate(2*x*f,(x,0,1))==1
    return weights


def gaussian(f):
    # Unit Gaussian scale. Shift the integration variable by half
    # the displacement d and integrate each monomial separately.
    d,z=sp.symbols('d z',real=True)
    arg=((u+d/2-I*v)*(u-d/2+I*v))**2
    def moment(n):
        return 0 if n%2 else sp.factorial2(n-1)/2**(n//2)
    raw=sum(a*moment(i)*moment(j) for (i,j),a in sp.Poly(arg,u,v).terms())
    assert sp.expand(raw/2-sp.laguerre(2,d*d/4))==0
    H=sp.laguerre(2,s/4)*sp.exp(-s/4)
    assert [sp.integrate(s**j*H,(s,0,sp.oo)) for j in range(3)]==[0,0,128]
    # The autocorrelation uses squared shift s. -4 H'(0) is the
    # transverse second moment in dimensionless units.
    assert -4*H.diff(s).subs(s,0)==3
    for weight,lead in zip(f,[60,140]):
        kernel=2*weight.subs(x,1/(1+z))/(1+z)**3
        assert kernel.diff(z,2).subs(z,0)/2==lead
    print('Opposite photon helicities, normalized profiles, Gaussian shifts and both tails pass')


def thresholds():
    m,q,r=sp.symbols('m q r',positive=True)
    a=m*m*(r+1/r-2)+q*q*r/4
    at=2*m/sp.sqrt(4*m*m+q*q)
    assert sp.simplify(a.diff(r).subs(r,at))==0
    assert sp.simplify(a.subs(r,at)-m*(sp.sqrt(4*m*m+q*q)-2*m))==0
    # The balanced Schwinger cosine pair with R^2=t^2+a^2.
    t,b=sp.symbols('t b',positive=True)
    D=t*t+b*b
    c=(b*b/(t*t*D)+t*t/(b*b*D)+D/(b*b*t*t))/8
    assert sp.cancel(4*b*b*c-1-b**4/(t*t*D))==0
    print('Massive saddle and gapless Schwinger pair normalization pass')


if __name__=='__main__':
    gaussian(weights())
    thresholds()
