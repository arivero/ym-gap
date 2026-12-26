#!/usr/bin/env python3
"""Free integral checks for the Wilson plane note. Only NumPy is needed.

Integrate the time variable analytically, then Gauss quadrature in three
spatial variables. Cross-check at generic momenta against the complex
transverse Fourier rows before any reflection averages.
"""

from itertools import product
import numpy as np


def time_integrals(w):
    root = np.sqrt(w * (w + 4))
    j = 1 / root
    k = 1 / (w + 2 + root)
    first = (1 - w * j) / 2
    second = (1 - w * first) / 2
    return j, k, first, second


def averages(n):
    nodes, weights = np.polynomial.legendre.leggauss(n)
    nodes = (nodes + 1) * np.pi / 2
    weights = weights / 2
    x, y = np.meshgrid(nodes, nodes, indexing="ij")
    xy = np.outer(weights, weights)
    u = 4 * (np.sin(x/2)**2 + np.sin(y/2)**2)
    s, t = np.sin(x), np.sin(y)
    c, e = np.cos(x/2)**2, np.cos(y/2)**2
    a3 = np.array([(s*s + c)/2, s*t/2, (t*t + e)/2])
    j2 = time_integrals(u)[0]
    a4 = np.array([(c - j2*s*s)/2, -j2*s*t/2, (e - j2*t*t)/2])
    b3 = np.zeros_like(a3)
    b4 = np.zeros_like(a4)
    bp3, bp4, bp34 = np.zeros((3, n, n))
    for z, weight in zip(nodes, weights):
        u3 = 1 - np.cos(z)
        v = u + 2*u3
        j, k, first, second = time_integrals(v)
        b3 += weight * j * (
            np.cos(z/2)**2 * np.array([s*s, s*t, t*t])
            + np.sin(z)**2 * np.array([c, 0*c, e])
        )
        b4 += weight * k * np.array([c-s*s/v, -s*t/v, e-t*t/v])
        bp3 += weight*j * (s*s*u3/2 + c*u3*u3)
        bp4 += weight*second * (c - s*s/v)
        bp34 += weight*first * c*u3

    def mean(a):
        return np.sum(xy*a)

    # Reflections kill off-diagonals for a single point. At zero
    # external momentum the two planar frequencies agree instead.
    atom = 16 * (mean(a3[0])*mean(b3[0]) + mean(a4[0])*mean(b4[0]))
    shared = atom + 16 * (mean(bp3) + 3*mean(a4[0])*mean(bp4) + mean(bp34))
    shear, diag = 0., 0.
    for a, b in [(a3, b3), (a4, b4)]:
        shear += 8*mean(a[0]*b[2] + a[2]*b[0] + 2*a[1]*b[1])
        diag += 32*mean(a[0]*b[0] + a[2]*b[2] - 2*a[1]*b[1])

    w = 4*np.sin(nodes/2)**2
    j, k, _, _ = time_integrals(w)
    b0 = np.array([weights @ (np.sin(nodes)**2*j), weights @ k])
    np.testing.assert_allclose(b0, .5 - 1/np.pi, atol=1e-12, rtol=0)
    return np.array([atom, 4*atom, shared, shear, diag])


def check_rows():
    # Keep both orientations in each factor as separate signed loops.
    for k in (np.array([.7, -1.2, 1.8, .2]), np.array([-2.8, .9, .4, -2.])):
        p = np.exp(1j*k) - 1
        a = (1 + np.exp(-1j*k))/2
        q = np.eye(3) - np.outer(p[:3], np.conj(p[:3])) / (p[:3] @ p[:3].conj())
        spatial = np.eye(4)[:, :3]
        rows = {}
        for i, nu in product((0, 1), (2, 3)):
            # Displace a positive plaquette by -e_i and/or -e_nu.
            base = p[i]*spatial[nu] - p[nu]*spatial[i]
            rows[i, nu] = sum(np.exp(-1j*(u*k[i]+v*k[nu]))*base
                              for u, v in product((0, 1), repeat=2))/4
            np.testing.assert_allclose(rows[i, nu], a[i]*a[nu]*base, atol=2e-15)
        s = np.sin(k[:2])
        c = np.diag(np.cos(k[:2]/2)**2)
        for nu in (2, 3):
            d = np.array([rows[i, nu] for i in (0, 1)])
            result = d @ q @ d.conj().T
            if nu == 2:
                expected = np.outer(s, s)*np.cos(k[2]/2)**2 + c*np.sin(k[2])**2
            else:
                expected = np.sin(k[3])**2 * (c - np.outer(s, s)/sum(abs(p[:3])**2))
            np.testing.assert_allclose(result, expected, atol=2e-15)


if __name__ == "__main__":
    check_rows()
    print("order    clover S      clover D      shared S       dense S       dense D")
    prev = None
    for order in (16, 32, 64):
        result = averages(order)
        print(f"{order:5d}", *(f"{v:13.9f}" for v in result))
        if order == 64:
            np.testing.assert_allclose(prev, result, atol=3e-6, rtol=0)
        # The estimates above are numerical controls only.
        prev = result
