#!/usr/bin/env python3
"""Rational free-vector box bound and thermal matrix controls for gap-response.md."""

from collections import Counter
from fractions import Fraction as Q
from itertools import product
from math import acos, exp, factorial, isqrt, log, log1p, pi, sqrt

import numpy as np
from scipy.integrate import quad
from scipy.linalg import expm

from box_purity import log_bounds

U = 10**35


def lower(v):
    return Q(v.numerator*U//v.denominator, U)


def upper(v):
    return -lower(-v)


def pi_interval():
    def bounds(z):
        partial = sum((-1)**j*Q(1, (2*j+1)*z**(2*j+1)) for j in range(14))
        return partial, partial+Q(1, 29*z**29)
    a, b = bounds(5)
    c, d = bounds(239)
    return 16*a-4*d, 16*b-4*c


def root(z):
    p = isqrt(z.numerator*10**26//z.denominator)
    return Q(p, 10**13), Q(p+1, 10**13)


def negative_exp(y, up):
    # Alternating sums for exp(-y/64), followed by directed squaring.
    assert 0 < y < 64
    bound = upper if up else lower
    k = 18 if up else 17
    t = -y/64
    poly = Q(1)
    for j in range(k, 0, -1):
        poly = 1+t*poly/j
    out = bound(poly)
    for _ in range(6):
        out = bound(out*out)
    return out


def vector_bounds():
    p, q = pi_interval()
    assert p > 3 and sum(Q(3**k, factorial(k)) for k in range(11)) > 20
    shells = Counter(sum(a*a for a in n) for n in product(range(-9, 10), repeat=3))
    # For k>=10, successive (24k^2+2)/20^k have ratio less than 1/15.
    tail = Q(72*(24*10**2+2), 20**10)*Q(15, 14)
    assert Q(24*11**2+2, (24*10**2+2)*20) < Q(1, 15)

    def cost(x):
        low, high = Q(0), tail
        for b, count in [(Q(1), 1), (Q(3, 2), 4), (Q(3), 3)]:
            for n2, size in shells.items():
                lo = root(b*x*x+p*p*n2)[0]
                hi = root(b*x*x+q*q*n2)[1]
                zl, zu = negative_exp(hi, False), negative_exp(lo, True)
                assert 0 < zl < zu < 1
                mult = 3*size*count
                low += mult*2*zl
                high += mult*upper(2*zu/(1-zu*zu))
        print(f"x={float(x):.4f}   {float(low):.11f} < P_vec < {float(high):.11f}")
        return low, high

    lo, hi = log_bounds(Q(20, 19))
    assert cost(Q("8.0597"))[0] > hi
    assert cost(Q("8.0598"))[1] < lo
    assert cost(Q(9))[1] < Q(".025")


def spectral_flow():
    # The first three eigenspaces rotate under a Hermitian generator. The
    # changing high eigenvalues must not enter the transported functional.
    rng = np.random.default_rng(20261216)
    a = rng.normal(size=(5, 5))+1j*rng.normal(size=(5, 5))
    g = (a+a.T.conj())/4
    g[:3, :3] = 0.
    np.fill_diagonal(g, 0.)  # choose no rotation internal to an eigenline
    e = np.array([0, .08, .27, 1.4, 2.5])
    slope = np.array([0., 0., 0., .6, -.25])
    H = np.diag(e)
    comm = lambda a, b: a@b-b@a
    B = np.diag(slope)+1j*comm(g, H)
    close(B[(e[:, None]+e[None, :]) < 1], 0.)
    # Smooth frequency profile supported in (-0.3,0.3). Outside the band
    # D_ij=B_ij/(i(E_j-E_i)), the exact reciprocal in (3).
    freq = e[None, :]-e[:, None]
    profile = np.zeros_like(freq)
    small = abs(freq) < .3
    profile[small] = np.exp(1-1/(1-(freq[small]/.3)**2))
    R = profile*B
    D = np.divide(B-R, 1j*freq, out=np.zeros_like(B), where=freq != 0)
    close(B, 1j*comm(D, H)+R)
    close(R[:3], 0.)
    # Over this path the frequency windows stay separated and D=g.
    close(D, g)
    U = expm(.3j*D)
    eig, vec = np.linalg.eigh(U @ np.diag(e+.3*slope) @ U.T.conj())
    close(eig[:3], e[:3])
    low = vec[:, :3] @ vec[:, :3].T.conj()
    close(low, U[:, :3] @ U[:, :3].T.conj())


def close(a, b, tol=4e-11):
    np.testing.assert_allclose(a, b, atol=tol, rtol=tol)


def midpoint():
    # One even vacuum, a degenerate even pair and two odd states. Symmetric
    # changes inside a degeneracy must count in the energy-diagonal variance.
    e = np.array([0., .7, .7, 1.1, 1.82])
    gamma = np.array([1., 1., 1., -1., -1.])
    rng = np.random.default_rng(4)
    z = rng.normal(size=(5, 5))
    B = (z+z.T)/2*(gamma[:, None] == gamma[None, :])
    T = 2.
    H = np.diag(e)

    def zt(t, sign):
        return sign @ np.exp(-t*e)

    one = np.ones(5)
    def inner(t, A, B):
        v = np.exp(-t*e/2)
        return np.sum(A*B*np.outer(v, v))

    for sigma in (T/2, T, 1.3*T):
        center = np.exp(-sigma*e)/zt(sigma, one)
        A = B-np.eye(5)*(center@np.diag(B))
        C = inner(sigma, A, A)
        atom = inner(sigma, A*(e[:, None] == e[None, :]), A)
        assert atom < C
        for sign in (one, gamma):
            Z1, Z2 = zt(T, sign), zt(2*T, sign)
            D2 = (zt(2*T-sigma, one)/Z1**2-2*zt(3*T-sigma, one)/(Z1*Z2)
                  +zt(4*T-sigma, one)/Z2**2)
            coef = sign*(np.exp(-2*T*e)/Z2-np.exp(-T*e)/Z1)
            close((coef**2)@np.exp(sigma*e), D2)
            slope = 2*T*(coef@np.diag(A))
            def cost(u):
                v = expm(-T*(H+u*B))
                return 2*log(abs(sign@np.diag(v)))-log(abs(sign@np.diag(v@v)))
            step = 1e-5
            close(slope, (cost(step)-cost(-step))/(2*step), 1e-8)
            assert abs(slope) <= 2*T*sqrt(atom*D2)
            if sigma == T:
                z1, z2, z3 = (zt(k*T, one) for k in (1, 2, 3))
                r1, r2 = Z1/z1, Z2/z2
                close(D2*z1, (1/r1-1/r2)**2+(z1*z3/z2**2-1)/r2**2)
        # Three separated readings. Use the same filter on the two halves.
        def K(u):
            return np.exp((u-sigma/2)*e) @ (A*A) @ np.exp((-u-sigma/2)*e)
        q = .19*sigma
        R = np.array([[K(0), K(q)], [K(q), (K(0)+K(2*q))/2]])
        coeff = np.linalg.solve(R, [1., 1.])
        coeff /= coeff.sum()
        filtered = coeff@R@coeff
        assert atom <= filtered < C
        print(f"sigma={sigma:g}   diagonal {atom:.6g} <= filtered {filtered:.6g} < raw {C:.6g}")
        # Midpoint estimate with the untested low-pair term retained.
        short = .4*sigma
        low = inner(short, A*((e[:, None]+e[None, :]) < 1.2), A)
        assert C <= low+exp(-.6*(sigma-short))*(inner(short, A, A)-low)
        G = np.diag([.2, .5, -.8, -.3, 1.7])
        G -= np.eye(5)*(center@np.diag(G))
        bstar = -inner(sigma, A, G)/inner(sigma, G, G)
        for b in (-.7, .28):
            direct = inner(sigma, A+b*G, A+b*G)
            close(direct, inner(sigma, A+bstar*G, A+bstar*G)
                  + (b-bstar)**2*inner(sigma, G, G))


def length():
    alpha = lambda p: acos(exp(-p/4))
    target = log(20/19)
    pb = 2*log1p(2*exp(-6))-log1p(2*exp(-12))
    print("Ordinary midpoint integral allowances   "
          f"{2*(alpha(target)-alpha(pb)):.8g} and "
          f"{2*(alpha(target-.0062)-alpha(pb+.010)):.8g}")

    # A spectrum that turns around twice. Net change is zero, variation is not.
    T = 2.
    e0 = np.array([0., 1.9, 2.8])
    direction = np.array([0., -.2, .1])
    def values(s):
        e = e0+direction*np.sin(2*pi*s)
        w = direction*2*pi*np.cos(2*pi*s)
        p = np.exp(-T*e)
        p /= p.sum()
        slope = 2*T*(p*p/np.dot(p, p)-p)@w
        speed = T/2*sqrt(p@((w-p@w)**2))
        return -log(np.dot(p, p)), max(0., slope), speed
    i0 = alpha(values(0.)[0])
    positive, arc = [quad(lambda s: values(s)[j], 0, 1, points=[.25, .75])[0]
                     for j in (1, 2)]
    upper_bound = -4*log(np.cos(i0+arc)/np.cos(i0))
    assert 0 < positive <= upper_bound
    close(values(0.)[0], values(1.)[0])
    print(f"Turning path   positive variation {positive:.7g} <= {upper_bound:.7g}")


if __name__ == "__main__":
    vector_bounds()
    spectral_flow()
    midpoint()
    length()
