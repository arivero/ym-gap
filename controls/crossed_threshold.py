#!/usr/bin/env python3
"""Check the charged two-copy current and its crossed path directly in Weyl modes."""
import sympy as sp

I = sp.I
eye = sp.eye(2)
zero = sp.zeros(2)
sigma = [sp.Matrix([[0, 1], [1, 0]]), sp.Matrix([[0, -I], [I, 0]]),
         sp.diag(1, -1)]
g = [sp.BlockMatrix([[zero,eye],[eye,zero]]).as_explicit()] + [
    sp.BlockMatrix([[zero,a],[-a,zero]]).as_explicit() for a in sigma]
V,P,m = sp.symbols('V P m',positive=True)
one = sp.eye(4)


def scalar_paths():
    # eta = + for b annihilation, - for lepton creation.
    # sign = + for a creator in the meson field, - for an annihilator.
    def column(eta, sign, mode):
        f = sp.Matrix.vstack(eye,eta*eye)/sp.sqrt(2)
        if mode == 0:
            s = (I*sign*P*g[0]+I*V*one)/sp.sqrt(2*P)
        else:
            a = -g[mode]/sp.sqrt(2*V)
            s = I*sign*V*(g[0]*a-a*g[0])/2-I*V*a
        return (I*s*g[0]*f)[:2,:]
    amps = []
    for mode in range(4):
        forward = column(1,1,mode)[0,0]*column(-1,-1,mode)[0,0]
        # b d^dagger b^dagger|0> = -d^dagger|0> for different species
        crossed = -column(-1,1,mode)[0,0]*column(1,-1,mode)[0,0]
        amps.append((sp.factor(forward),sp.factor(crossed)))
    assert amps == [(-(P+V)**2/(4*P),(P-V)**2/(4*P)),(0,0),(0,0),(V,0)]
    for a in range(2):
        for b in range(2):
            for j in range(2):
                for k in range(2):
                    def term(r,t):
                        return sum(column(1,1,d)[r,j]*column(-1,-1,d)[t,k]
                                   -column(1,-1,d)[t,j]*column(-1,1,d)[r,k]
                                   for d in range(4))
                    assert sp.simplify(term(a,b)+term(b,a))==0
    print('Rest Weyl modes: both ordered paths and every symmetrized spin component pass')


def divergence():
    # Algebraic moving mass shells. Contravariant momenta along two distinct axes.
    ef, pf = 5*m/4, 3*m/4
    for eta in [1,-1]:
        f=sp.Matrix.vstack(ef*eye+m*eye-pf*sigma[0],eta*(ef*eye+m*eye+pf*sigma[0]))
        p=ef*g[0]-pf*g[1]
        assert sp.expand(p*f-eta*m*f)==sp.zeros(4,2)
        for M in [P,V]:
            k=(5*g[0]-3*g[3])*M/4
            for sign in [1,-1]:
                ds=I*sign*k
                if M==P:
                    op=ds+I*V*one
                    rhs=(V*m-P**2)*one+I*(V-m)*ds
                else:
                    a=(3*g[0]-5*g[3])/4
                    F=(ds*a-a*ds)/2
                    op=F-I*V*a
                    rhs=(V-m)*(V*a+I*F)
                assert sp.expand((op*(ds-I*eta*p)-rhs)*f)==sp.zeros(4,2)
    print('Unequal masses: moving on-shell divergence for both particle signs passes')


def comparisons():
    q=sp.Rational
    pion,mu,v=map(q,['139.57039','105.6583755','775.11'])
    assert pion+mu==q('245.2287655') and pion-mu==q('33.9120145')
    assert q('0.48277')<((v-pion)/(v+pion))**2<q('0.48278')
    assert q('1.551')<12*v*pion/(v+pion)**2<q('1.552')
    for b,p,v,lo,hi in [('938.27208943','493.677','891.88','210.2','216.3'),
                        ('939.56542194','497.611','895.56','210.2','216.3'),
                        ('1197.449',pion,v,'483.6','499.1'),
                        ('1321.71','493.677','891.88','483.6','499.1')]:
        c=(q(p)+3*q(v))/4
        assert not q(lo)<=q(b)-c<=q(hi)
        print('Centroid test (MeV): %.2f .. %.2f, observed %.2f, residual %.2f'
              %(c+q(lo),c+q(hi),q(b),q(b)-c))


if __name__ == '__main__':
    scalar_paths()
    divergence()
    comparisons()
