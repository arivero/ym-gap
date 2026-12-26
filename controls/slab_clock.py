"""Nested Wilson redraw clock. A comparison law and an exact finite Markov control."""
from fractions import Fraction as F
from itertools import product
from math import ceil, fsum, isclose, sqrt



def reference(j, b):
    # Exactly form the second difference for numerical stability.
    def weight(n):
        return F(1,n**6)-F(2,(n+1)**6)+F(1,(n+2)**6)
    a = [weight(n) for n in range(j+1,j+b+2)]
    return [float((l-r)/a[0]) for l,r in zip(a,a[1:])]


def optimum(j, cost):
    # Increase the support until the final optimized tail is zero.
    size = int(cost)+4
    while True:
        w = reference(j,size)
        lo,hi = 0.,w[0]
        for _ in range(90):
            gamma = (hi+lo)/2
            q = [max(0.,min(1.,sqrt(x/gamma)-1)) for x in w]
            if fsum(q) > cost:
                lo = gamma
            else:
                hi = gamma
        if not q[-1]:
            break
        size *= 2
    assert isclose(fsum(q),cost,rel_tol=1.e-10)
    assert all(x>=y for x,y in zip(q,q[1:]))
    return fsum(x*y/(1+y) for x,y in zip(w,q))


def test_shell():
    b=2**(2/9)
    C=4/7*(1-b**-3.5)-(b-1)
    D=1-b**-8-8/7*(1-b**-3.5)
    print('cost, response, deterministic at equal asymptotic cost:', C,D,(1-(1+C)**-8)/2)
    assert C < .071606 and D > .2320986
    print('depth, mean advance, response, optimum at that mean')
    for j in [0,1,7,30,126,510,2046]:
        m = j+2
        k = ceil((b-1)*m)
        q = [max(0.,2*(1+n/m)**-4.5-1) for n in range(k)]
        w = reference(j,k)
        d = fsum(x*y/(1+y) for x,y in zip(w,q))
        cost = fsum(q)
        best = optimum(j,cost)
        print(j,cost,d,best)
        assert cost <= C*m+1 and d >= D and best >= d-1.e-11
    assert abs(d-D)<.001


def finite():
    # A reversible two-state path with nonuniform stationary measure.
    # B=0,1,2,3 replaces the first B sites conditional on the suffix.
    states = list(product(range(2),repeat=4))
    pi = [F(3,5), F(2,5)]
    T = [[F(4,5),F(1,5)],[F(3,10),F(7,10)]]
    law = [pi[a]*T[a][b]*T[b][c]*T[c][d] for a,b,c,d in states]
    assert sum(law)==1
    mass = [F(i,10) for i in [1,4,3,2]]
    q = [sum(mass[i+1:]) for i in range(3)]

    def dot(f,g):
        return sum(a*b*c for a,b,c in zip(f,g,law))

    def condition(v,k):
        def at(x):
            group = [i for i,y in enumerate(states) if y[k:]==x[k:]]
            return sum(law[i]*v[i] for i in group)/sum(law[i] for i in group)
        return [at(x) for x in states]

    def operator(v):
        pv = [condition(v,k) for k in range(4)]
        return [v[i]-sum(p*u[i] for p,u in zip(mass,pv)) for i in range(16)]

    f = [x[0]-pi[1] for x in states]
    g = [condition(f,k) for k in range(4)]
    a = [dot(v,v) for v in g]
    # Solve (lambda+K)y=f by exact Gaussian elimination on the raw probability space.
    shift = F(3,5)
    cols = [operator([F(i==j) for i in range(16)]) for j in range(16)]
    mat = [[cols[j][i]+shift*(i==j) for j in range(16)]+[f[i]] for i in range(16)]
    for i in range(16):
        row = [v/mat[i][i] for v in mat[i]]
        mat = [row if i==j else [u-r[i]*v for u,v in zip(r,row)] for j,r in enumerate(mat)]
    y = [r[-1] for r in mat]
    answer = dot(f,operator(y))/a[0]
    required = sum((a[i]-a[i+1])*q[i]/(shift+q[i]) for i in range(3))/a[0]
    assert answer == required
    print('finite resolvent:',answer)


if __name__ == '__main__':
    finite()
    test_shell()
