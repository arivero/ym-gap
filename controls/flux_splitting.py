#!/usr/bin/env python3
"""Exact singlet Fock reduction and algebraic monotonicity in flux-splitting.md."""
from itertools import combinations
import sympy as sp

# Mode 6*site + 3*spin + colour. The missing scalar colour is fixed to 0.
def change(s, i, j):
    """Nonzero action of c_i^dagger c_j, including the Fock permutation."""
    a, b = 1 << i, 1 << j
    if i == j:
        if s & b:
            yield s, 1
    elif (s & b) and not (s & a):
        between = max(a, b) - 2*min(a, b)
        yield s ^ a ^ b, (-1)**(s & between).bit_count()


def operators(states):
    pos = {s: i for i, s in enumerate(states)}
    k, c = sp.zeros(len(states)), sp.zeros(len(states))
    for col, s in enumerate(states):
        for i in range(12):
            for dest, sign in change(s, i, (i+6) % 12):
                k[pos[dest], col] -= sign
        # C_R/C_F from fundamental completeness.
        c[col, col] -= sp.Rational((s >> 6).bit_count()**2, 8)
        for a in range(3):
            for b in range(3):
                for j in [6, 9]:
                    for l in [6, 9]:
                        for mid, v in change(s, j+a, j+b):
                            for dest, w in change(mid, l+b, l+a):
                                c[pos[dest], col] += sp.Rational(3, 8)*v*w
    assert k == k.T and c == c.T
    return k, c


def block():
    states = [sum(1 << j for j in up) + (1 << d)
              for up in combinations([0, 1, 2, 6, 7, 8], 3)
              for d in [3, 9, 4, 10, 5, 11]
              if sorted([j % 3 for j in up]+[d % 3]) == [0, 0, 1, 2]]
    K, C = operators(states)
    # Ordered orthogonal closure, with the first nonzero coefficient set to one.
    basis = [sp.eye(len(states))[:, states.index(15)]]
    for b in basis:
        for a in [K, C]:
            u = a*b
            for t in basis:
                u -= t*(t.dot(u)/t.dot(t))
            if not u.is_zero_matrix:
                basis.append(u/next(x for x in u if x))
    A = sp.Matrix.hstack(*basis)
    G = A.T*A
    assert G == sp.diag(1, 4, 6, 4, sp.Rational(16, 3), 1, 8, 2, 16)
    project = G.inv()*A.T
    S = sp.diag(1, 1, 1, 1, -1, 1, 1, -1, 1)
    k, c = [S*project*op*A*S for op in [K, C]]
    assert all(m[i, j] <= 0 for m in (k, c) for i in range(9)
               for j in range(9) if i != j)
    assert all(((sp.eye(9)-k-c+3*sp.eye(9))**8)[0,j] > 0 for j in range(9))
    assert k.eigenvals()[-4] == 1
    assert len(c.nullspace()) == 2
    P = sp.Matrix.hstack(*c.nullspace())
    assert c*k*P == k*P and P.T*G*k*P == sp.zeros(2)
    assert (P.T*G*P).inv()*P.T*G*k*k*P == sp.diag(4, sp.Rational(14,3))
    # Three up, one of each colour. The second-quantized kernel acts
    # before the scalar colour is contracted.
    odd = [sum(1 << (i+6*((b >> i) & 1)) for i in range(3)) for b in range(8)]
    ko, co = operators(odd)
    B = sp.zeros(8,4)
    for i, s in enumerate(odd):
        jobs = sorted([j for j in range(12) if (s >> j) & 1], key=lambda j:j%3)
        B[i,(s >> 6).bit_count()] = (-1)**sum(a > b for h,a in enumerate(jobs)
                                                for b in jobs[h+1:])
    assert co*B == B*sp.diag(0,1,1,0)
    assert ko*B == -B*sp.Matrix([[0,3,0,0],[1,0,2,0],[0,2,0,1],[0,0,3,0]])
    u = sp.Symbol('u')
    w = B*sp.Matrix([1,u,u,1])
    q = sp.zeros(len(states),1)
    for i,s in enumerate(odd):
        for d in [3,9]:
            q[states.index(s+(1 << d))] += (-1)**(s >> d).bit_count()*w[i]
    p=(3*u+1)/4
    assert S*project*q == sp.Matrix([1,p,u,p,0,1,(1-u)/4,(u-1)/2,0])
    assert k.row(6) == sp.Matrix([[0,0,0,0,-1,0,0,0,-1]])
    assert k.row(7) == 2*k.row(6)
    assert c.row(6) == sp.Matrix([[0,0,0,-3,0,0,3,0,0]])/4
    assert c.row(7) == sp.eye(9).row(7)
    return k,c


def increasing(k,c):
    v,z,x,y=sp.symbols('v z x y')
    r=3/(1+v)
    det=(k+x*c-y*sp.eye(9)).det(method='domain-ge')
    f=sp.cancel(det.subs({x:2-r+3/r,y:z-1-r})).as_numer_denom()[0]
    assert sp.degree(f,z)==9
    # Any horizontal tangent requires a common z root of f and f_v.
    chain=sp.subresultants(f,f.diff(v),z)
    lin,res=chain[-2:]
    assert sp.degree(lin,z)==1 and sp.degree(res,z)==0
    lo,hi=sp.Rational(16665165,10**6),sp.Rational(16665167,10**6)
    def positive(g):
        return [(a,b) for (a,b),m in sp.intervals(g,eps=sp.Rational(1,10**8)) if b>0]
    roots=positive(res)
    boxes=[(sp.Rational(1,5),sp.Rational(1,4)),(1,2),(lo,hi)]
    assert len(roots)==len(boxes)
    for (a,b),(l,h) in zip(roots,boxes):
        assert l<a<=b<h
        signs=[]
        for Z in [-3, sp.Rational(24,25) if l==lo else sp.Rational(7,2)]:
            p=lin.subs(z,Z)
            assert all(B<l or A>h for A,B in positive(p))
            signs.append(sp.sign(p.subs(v,l)))
        assert signs[0]*signs[1]==1



def quartic():
    # Build generators normalized to tr T_A T_B = delta_AB/2.
    T=[]
    for i,j in combinations(range(3),2):
        a,b=sp.zeros(3),sp.zeros(3)
        a[i,j]=a[j,i]=sp.Rational(1,2)
        b[i,j],b[j,i]=-sp.I/2,sp.I/2
        T.extend((a,b))
    T.extend([sp.diag(1,-1,0)/2,sp.diag(1,1,-2)/(2*sp.sqrt(3))])
    mass=sp.Matrix(8,8,lambda i,j: (T[i]*T[j]+T[j]*T[i])[2,2]/2)
    assert mass.eigenvals()=={0:3,sp.Rational(1,4):4,sp.Rational(1,3):1}
    a=6*sp.trace(mass**2)
    assert a==sp.Rational(13,6)
    u,v,y=sp.symbols('u v y')
    assert sp.expand(3*u**2+2*u*v+v**2-2*u**2-(u+v)**2)==0
    assert 16**2-4*32*a==-sp.Rational(64,3)
    assert (16-sp.Rational(2,3))**2-4*28*a < 0
    assert sp.solve(28*y**2-sp.Rational(47,3)*y+a,y)==[sp.Rational(1,4),sp.Rational(13,42)]
    print('Fundamental vector mass spectrum, quartic and one-flavor exception pass')


if __name__ == '__main__':
    quartic()
    k,c=block()
    print('Exact Fock blocks, exchange, charge projection and signs pass')
    increasing(k,c)
    print('All positive resultant roots excluded from the lowest branch')
