#!/usr/bin/env python3
"""Checks for notes/null-virial.md.

Exact parts use SymPy and rational arithmetic. The calibration of the
two-window test in the free massive scalar is a NumPy quadrature.
"""
from fractions import Fraction as F
import math
import sys

import numpy as np
import sympy as sp


def vacuum_ordering():
    """Section 1: the vacuum ordering has no energy-momentum support."""
    # Rational form of the bound, units P = 1. sqrt(3)/2 > 866/1000.
    assert F(866, 1000) ** 2 < F(3, 4)
    denom = 1 + F(866, 1000)                 # lower bound on (E + E')/P
    cross = F(2, 10) * F(9, 8) + 4 * F(1, 8)  # |(p+p').k| R / P
    assert cross == F(29, 40)
    slack = F(7, 8) - cross / denom          # |k| R minus the kinematic part
    threshold = slack * denom / 5            # largest allowed b^2 R / P
    assert threshold > F(1, 6)
    # Random search for a violation inside the stated range, and a witness
    # that the range cannot be extended indefinitely.
    rng = np.random.default_rng(20261216)
    worst = -np.inf
    for b, lam in [(0.5, 1 / 6), (0.2, 1 / 6), (0.05, 1 / 6), (0.5, 0.05)]:
        R = lam / b**2
        n = 400000
        p = np.column_stack([rng.uniform(-.1, .1, n), rng.uniform(-.1, .1, n),
                             rng.uniform(1, 2, n)])
        sign = rng.choice([-1.0, 1.0], n)
        d = rng.normal(size=(n, 3))
        d *= (rng.uniform(0, 1, n) ** (1 / 3) / 8 / np.linalg.norm(d, axis=1))[:, None]
        k = d / R
        k[:, 0] += sign / R
        q = p + k
        ok = (np.hypot(p[:, 0], p[:, 1]) < .1) & (np.hypot(q[:, 0], q[:, 1]) < .1)
        ok &= (q[:, 2] > 1) & (q[:, 2] < 2)
        s = rng.uniform(-b * b, 4 * b * b, n)
        s2 = rng.uniform(0, 4 * b * b, n)
        e = np.sqrt((p**2).sum(1) + s)
        e2 = np.sqrt((q**2).sum(1) + s2)
        gap = (e2 - e) - np.linalg.norm(k, axis=1)
        if ok.any():
            worst = max(worst, gap[ok].max() * R)
    assert worst < 0, worst
    # Outside the range the forward cone is reached: b = 1/2, b^2 R = 1.
    b, R = .5, 4.0
    p = np.array([0.0, 0.0, 1.05])
    k = np.array([1 / R, 0.0, 1 / (8.2 * R)])
    q = p + k
    e, e2 = math.sqrt(p @ p - b * b), math.sqrt(q @ q + 4 * b * b)
    assert np.hypot(q[0], q[1]) < .1 * 3 and e2 - e > np.linalg.norm(k)
    print('Vacuum ordering: b^2 R <= P/6 suffices (exact margin %s); '
          'largest sampled (dE-|k|)R = %.3f; forward cone reached at b^2 R = P'
          % (threshold, worst))


def fock_virial():
    """Section 2: the double commutator in free two- and three-body sectors."""
    m = sp.Symbol('m', nonnegative=True)
    for n in (2, 3):
        pp = sp.symbols('p1:%d' % (n + 1), positive=True)
        ks = [sp.symbols('k%d_1 k%d_2' % (i, i), real=True) for i in range(1, n + 1)]
        flat = [c for k in ks for c in k]
        psi = sp.Function('psi')(*flat)
        minus = sum((m**2 + k[0]**2 + k[1]**2) / (2 * p) for k, p in zip(ks, pp))
        def moment(g):
            # sum_i p_i b_i^2 with b_i = i d/dk_i
            return -sum(p * (sp.diff(g, k[0], 2) + sp.diff(g, k[1], 2))
                        for k, p in zip(ks, pp))
        def comm(g):
            return minus * moment(g) - moment(minus * g)
        first = comm(psi)                       # [P^-, I] psi
        second = minus * first - comm(minus * psi)   # [P^-,[P^-, I]] psi
        trace = sum(m**2 / p for p in pp)       # null-plane integral of Theta
        assert sp.simplify(-second - (4 * minus - 2 * trace) * psi) == 0
        dil = sum(k[0] * sp.diff(psi, k[0]) + k[1] * sp.diff(psi, k[1]) + psi
                  for k in ks)                   # -i D with D symmetric
        assert sp.simplify(first - 2 * dil) == 0
    print('Fock sectors: -[P-,[P-,I]] = 4 P- - 2 Theta_null and i[P-,I] = 2 D pass')


def internal_sl2():
    """Section 4: the internal operators and the lowest weight 3/2."""
    y1, y2 = sp.symbols('y1 y2', real=True)
    psi = sp.Function('psi')(y1, y2)
    lap = lambda g: sp.diff(g, y1, 2) + sp.diff(g, y2, 2)
    rr = y1**2 + y2**2
    c1 = lambda g: rr * (-lap(g)) + lap(rr * g)          # [y^2, -Lap]
    assert sp.simplify(rr * c1(psi) - c1(rr * psi) + 8 * rr * psi) == 0
    # Casimir (HK+KH)/2 - D^2 on azimuthal harmonic l, radial function free.
    rho, t = sp.symbols('rho t', positive=True)
    phi = sp.Symbol('phi', real=True)
    chi = sp.Function('chi')(rho)
    for l in (0, 1, 2, 3):
        g = chi * sp.exp(sp.I * l * phi)
        lap_p = lambda u: sp.diff(u, rho, 2) + sp.diff(u, rho) / rho + sp.diff(u, phi, 2) / rho**2
        H = lambda u: rho**2 * u / 2
        K = lambda u: -lap_p(u) / 2
        D = lambda u: -sp.I * (rho * sp.diff(u, rho) + u) / 2
        cas = (H(K(g)) + K(H(g))) / 2 - D(D(g))
        assert sp.simplify(cas / g - sp.Rational(l * l - 1, 4)) == 0
        ground = rho**l * sp.exp(sp.I * l * phi) * sp.exp(-rho**2 / 2)
        rot = (K(ground) + H(ground)) / 2
        assert sp.simplify(rot / ground - sp.Rational(l + 1, 2)) == 0
    # Gaussian helicity-two packet and its evolution t -> t + i tau.
    tau = sp.Symbol('tau', real=True)
    def moments(width):
        g = rho**2 * sp.exp(-width * rho**2 / 2)
        gb = rho**2 * sp.exp(-sp.conjugate(width) * rho**2 / 2)
        norm = sp.integrate(sp.simplify(g * gb) * rho, (rho, 0, sp.oo))
        radial = sp.diff(g, rho, 2) + sp.diff(g, rho) / rho - 4 * g / rho**2
        kin = sp.integrate(sp.simplify(-gb * radial) * rho, (rho, 0, sp.oo))
        pot = sp.integrate(sp.simplify(g * gb) * rho**3, (rho, 0, sp.oo))
        return sp.simplify(kin / norm), sp.simplify(pot / norm)
    kin, pot = moments(t)
    assert sp.simplify(kin - 3 * t) == 0 and sp.simplify(pot - 3 / t) == 0
    kin, pot = moments(t + sp.I * tau)
    assert sp.simplify(kin - 3 * (t**2 + tau**2) / t) == 0
    assert sp.simplify(pot - 3 / t) == 0
    assert sp.simplify(sp.diff(kin, tau, 2) - 2 * pot) == 0
    # Hard support s <= mu^2: first zero of J_2.
    j21 = float(sp.nsolve(sp.besselj(2, rho), rho, 5.1))
    assert abs(j21 - 5.135622) < 1e-5
    print('Internal sl(2,R): Casimir (l^2-1)/4, lowest weight (l+1)/2, '
          'Gaussian product 9 and quadratic growth pass; j_21^2 = %.3f' % j21**2)


def window_bound():
    """Section 3: |<v,[S,[S,I]]v>| <= w^2 ||I|| / 2 for I >= 0 on a window."""
    rng = np.random.default_rng(7)
    worst = 0.0
    for _ in range(400):
        n = int(rng.integers(2, 9))
        a = rng.normal(size=(n, n)) + 1j * rng.normal(size=(n, n))
        inertia = a @ a.conj().T
        s = np.sort(rng.uniform(0, 1, n))
        S = np.diag(s)
        dc = S @ S @ inertia - 2 * S @ inertia @ S + inertia @ S @ S
        w = s[-1] - s[0]
        ratio = np.abs(np.linalg.eigvalsh(dc)).max() / (w * w * np.linalg.eigvalsh(inertia)[-1] / 2)
        worst = max(worst, ratio)
    assert worst <= 1 + 1e-9
    # The constant is attained: two levels, rank-one inertia.
    inertia = np.array([[1, 1], [1, 1]]) / 2
    S = np.diag([0.0, 1.0])
    dc = S @ S @ inertia - 2 * S @ inertia @ S + inertia @ S @ S
    assert abs(np.abs(np.linalg.eigvalsh(dc)).max() - .5) < 1e-12
    print('Window bound: largest sampled ratio %.4f, attained by a two-level example' % worst)


def step(z):
    out = np.zeros_like(z)
    mid = (z > 0) & (z < 1)
    zz = z[mid]
    a, b = np.exp(-1 / zz), np.exp(-1 / (1 - zz))
    out[mid] = a / (a + b)
    out[z >= 1] = 1
    return out


def cutoff(u):
    """Smooth f with f = 1 on [0,1] and f = 0 on [4,oo)."""
    return step((4 - u) / 3)


def massive_pair(b, qs, nx=160, nk=220):
    """Null two-window packet in the free scalar of mass one."""
    xg, xw = np.polynomial.legendre.leggauss(nx)
    x = (xg + 1) / 2
    xw = xw / 2
    kmax = math.sqrt(b * b - 1) * 1.0001
    k = np.linspace(-kmax, kmax, nk)
    dk = k[1] - k[0]
    X = x[:, None, None]
    K1 = k[None, :, None]
    K2 = k[None, None, :]
    W = xw[:, None, None] / (X * (1 - X)) * dk * dk
    def psi(k1, k2):
        s = (k1 * k1 + k2 * k2 + 1) / (X * (1 - X))
        return (k1 + 1j * k2) ** 2 * cutoff(s / (b * b))
    base = psi(K1, K2)
    norm = (W * np.abs(base) ** 2).sum()
    out = []
    for q in qs:
        shifted = psi(K1 + (1 - X) * q, K2)
        out.append(float((2 * W * X * np.conj(shifted) * base).sum().real / norm))
    s = (K1 * K1 + K2 * K2 + 1) / (X * (1 - X))
    mean_s = float((W * np.abs(base) ** 2 * s).sum() / norm)
    mean_tr = float((W * np.abs(base) ** 2 / (X * (1 - X))).sum() / norm)
    # Second moment from the curvature of the form factor at zero transfer.
    h = 1e-2 * kmax
    f1 = float((2 * W * X * np.conj(psi(K1 + (1 - X) * h, K2)) * base).sum().real / norm)
    radius2 = 4 * (1 - f1) / h**2
    return out, mean_s, mean_tr, radius2


def calibration(fast=False):
    """Section 5: a passing instance of the two-window test, m_0 = 1."""
    n = (90, 130) if fast else (160, 220)
    qs = [0.25, 0.5, 0.75, 1.0, 1.25, 1.5, 2.0]
    rows = {}
    for b in (2.0001, 2.2, 2.5, 3.0, 4.0, 6.0):
        resp, mean_s, mean_tr, r2 = massive_pair(b, qs, *n)
        rows[b] = resp
        print('  b=%6.4f  <s>=%7.3f  <Theta_0>=%6.3f  R_perp^2=%6.3f  F(Q): %s'
              % (b, mean_s, mean_tr, r2, ' '.join('%.3f' % v for v in resp)))
        assert mean_tr >= 4 and mean_tr <= mean_s
        assert abs(resp[0] - (1 - r2 * qs[0] ** 2 / 4)) < 0.02
    # The response increases with the window at each transfer in this range.
    bs = sorted(rows)
    for i in range(len(qs)):
        col = [rows[b][i] for b in bs]
        assert all(col[j] <= col[j + 1] + 2e-3 for j in range(len(col) - 1)), (qs[i], col)
    # Locate the half-recovery transfer of the first triggered window.
    lo, hi = 0.5, 2.5
    for _ in range(28):
        mid = (lo + hi) / 2
        if massive_pair(2.0001, [mid], *n)[0][0] > .5:
            lo = mid
        else:
            hi = mid
    qstar = (lo + hi) / 2
    print('Calibration: the first triggered window has half recovery at Q = %.3f m_0; '
          'larger windows respond more strongly at every sampled transfer' % qstar)
    assert 1.0 < qstar < 2.0
    return qstar


if __name__ == '__main__':
    vacuum_ordering()
    fock_virial()
    internal_sl2()
    window_bound()
    calibration(fast='--fast' in sys.argv)
