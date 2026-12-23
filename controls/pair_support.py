"""Trace-pair reconstruction of the stress in the massless scalar: exact error constant and size of the four-particle part.
Checks of notes/pair-support.md. Needs NumPy; about two seconds."""
from fractions import Fraction as F
from math import factorial, pi, prod
import numpy as np


# ---- exact constant. A polynomial in p = a n, q = b m is a dict {(n1,n2,n3,m1,m2,m3,a,b): coefficient}.
def odd(n):
    return prod(range(n, 0, -2)) if n > 0 else 1


def moment(e):                      # average of n1^e1 n2^e2 n3^e3 over directions
    return F(0) if any(k % 2 for k in e) else F(prod(odd(k-1) for k in e), prod(range(1, sum(e)+2, 2)))


def mul(P, Q):
    R = {}
    for x, c in P.items():
        for y, d in Q.items():
            k = tuple(i+j for i, j in zip(x, y))
            R[k] = R.get(k, 0)+c*d
    return R


def add(*terms):                    # terms are (coefficient, polynomial)
    R = {}
    for s, P in terms:
        for k, c in P.items():
            R[k] = R.get(k, 0)+s*c
    return R


def variable(i):
    k = [0]*8
    k[i] = 1
    k[6 if i < 3 else 7] = 1
    return {tuple(k): F(1)}


def norm2(P):                       # integral of a b da db over a+b <= 1, averaged over both directions, of P^2
    return sum(c*moment(k[:3])*moment(k[3:6])*F(factorial(k[6]+1)*factorial(k[7]+1), factorial(k[6]+k[7]+4))
               for k, c in mul(P, P).items())


p, q = [variable(i) for i in range(3)], [variable(i+3) for i in range(3)]
s = add((2, {(0, 0, 0, 0, 0, 0, 1, 1): F(1)}), *[(-2, mul(p[i], q[i])) for i in range(3)])
gap2 = [mul(add((1, p[i]), (-1, q[i])), add((1, p[i]), (-1, q[i]))) for i in range(2)]
stress = add((2, mul(p[0], q[0])), (-2, mul(p[1], q[1])))
Q = add((F(1, 4), mul(s, add((1, gap2[0]), (-1, gap2[1])))),
        (2, mul(mul(p[0], q[0]), gap2[0])), (-2, mul(mul(p[1], q[1]), gap2[1])))
c2 = norm2(Q)/norm2(stress)/64
print("squared norms: stress", norm2(stress), " Q", norm2(Q), " c^2 =", c2, " c = %.5f" % float(c2)**.5)
assert norm2(stress) == F(1, 1260) and c2 == F(53, 95040)

# ---- the full functions of x = r E at small depth, by sampling the phase space
rng = np.random.default_rng(20)
n = 300000


def directions(k):
    v = rng.normal(size=(n, k, 3))
    return v/np.linalg.norm(v, axis=2)[:, :, None]


a2 = rng.dirichlet([2, 2, 1], size=n)[:, :2]                        # density a b on a+b <= 1
P2 = a2[:, :, None]*directions(2)
inv = lambda e, P: 2*(e[0]*e[1]-(P[0]*P[1]).sum(-1))                # invariant mass squared of two massless particles
S = inv(a2.T, P2.transpose(1, 0, 2))
tau = 2*(P2[:, 0, 0]*P2[:, 1, 0]-P2[:, 0, 1]*P2[:, 1, 1])
a4 = rng.dirichlet([2, 2, 2, 2, 1], size=n)[:, :4]
P4 = a4[:, :, None]*directions(4)
measure = lambda k: (1/(4*pi**2))**k/factorial(k)/factorial(2*k)     # phase space of k identical massless particles with energy below one
two = measure(2)*(tau**2).mean()
for x in (.5, 1., 2., 4.):
    c = np.cos(x*(P2[:, 0, :2]-P2[:, 1, :2])/2)
    pair = S/4*(c[:, 0]-c[:, 1])+2*(P2[:, 0, 0]*P2[:, 1, 0]*c[:, 0]-P2[:, 0, 1]*P2[:, 1, 1]*c[:, 1])
    amp = 0
    for A, B in (((0, 1), (2, 3)), ((0, 2), (1, 3)), ((0, 3), (1, 2))):
        sA, sB = (inv(a4[:, list(I)].T, P4[:, list(I)].transpose(1, 0, 2)) for I in (A, B))
        d = P4[:, list(A)].sum(1)-P4[:, list(B)].sum(1)
        amp = amp+2*sA*sB*(np.cos(x*d[:, 0]/2)-np.cos(x*d[:, 1]/2))
    four = measure(4)*((pi**2*x**4/8*amp)**2).mean()
    f2, f4 = (((pair-tau)**2).mean()/(tau**2).mean())**.5, (four/two)**.5
    print("x = %.1f  two particles %.4f  leading term %.4f  four particles %.1e  retained fraction %.3f"
          % (x, f2, float(c2)**.5*x*x, f4, (pair**2).mean()/(tau**2).mean()))
    assert f4 < 1e-2*f2 and (x > 1 or abs(f2/(float(c2)**.5*x*x)-1) < .02)
print("all checks pass")
