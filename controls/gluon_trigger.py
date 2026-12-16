#!/usr/bin/env python3
"""Check all 52 scalar, 34 Weyl and eight vector modes of the SU(3) example.

The check starts from the matrix superpotential and moment maps.  It compares
their differentials with independent predictions in custodial representations.
The last two diagnostics are tree calculations, without sampling a gauge law.
"""
from dataclasses import dataclass
import numpy as np
from wilson import basis

T = -1j * basis() / np.sqrt(2)
N = 26
E = np.eye(N, dtype=complex)
REAL = np.vstack((E, 1j * E)) / np.sqrt(2)
DIRECTIONS = np.vstack((REAL, (REAL[:, None] + REAL[None, :]).reshape(-1, N)))
TRI = np.diag([1., 1., 0.])


@dataclass(frozen=True)
class Couplings:
    g: float
    lam: float
    y: float
    h: float
    w: float
    mu: float
    dx: float  # additive squared mass from the singlet metric

    @property
    def v2(self):
        return self.w**2 * (1 + (self.h / self.lam)**2)

    @property
    def zeta(self):
        return self.mu / (2 * self.w**4)


def pack(p, c, x):
    return np.concatenate([a.reshape(*a.shape[:-2], -1)
                           for a in (p, c, x)], axis=-1)[..., :-1]


def unpack(z):
    p, c, x = np.split(z, [9, 18], axis=-1)
    x = np.concatenate((x, np.zeros_like(x[..., :1])), axis=-1)
    return (a.reshape(*z.shape[:-1], 3, 3) for a in (p, c, x))


def dag(x):
    return x.swapaxes(-1, -2).conj()


def tr(x):
    return np.trace(x, axis1=-2, axis2=-1)


def cofactor(x):
    a, b, c = np.moveaxis(x, -2, 0)
    return np.stack((np.cross(b, c), np.cross(c, a), np.cross(a, b)), axis=-2)


def weight(couplings):
    value = np.full((3, 3), couplings.y)
    value[:2, :2] = couplings.lam
    value[-1, -1] = 0
    return value


def line(q, z=0.):
    p = np.diag([q.w, q.w, z]).astype(complex)
    return pack(p, p, -(q.h / q.lam) * z * TRI)


def superpotential(q, z):
    p, c, x = unpack(z)
    b, bt = np.linalg.det(p), np.linalg.det(c)
    return (q.h * (b + bt) + 0.5 * q.zeta * (b - bt)**2
            + np.sum(weight(q) * x * (c @ p - q.v2 * TRI), axis=(-1, -2)))


def grad(q, z):
    p, c, x = unpack(z)
    k = weight(q) * x
    t = q.zeta * (np.linalg.det(p) - np.linalg.det(c))[..., None, None]
    return pack((q.h + t) * cofactor(p) + c.swapaxes(-1, -2) @ k,
                (q.h - t) * cofactor(c) + k @ p.swapaxes(-1, -2),
                weight(q) * (c @ p - q.v2 * TRI))


def dterms(q, z):
    p, c, _ = unpack(z)
    return q.g * np.einsum("aij,...ji->...a", T, p @ dag(p) - dag(c) @ c).real


def potential(q, z):
    return (np.sum(abs(grad(q, z))**2, axis=-1)
            + 0.5 * np.sum(dterms(q, z)**2, axis=-1))


def coefficient(function, center, directions, k, degree):
    # Discrete Fourier coefficient of a polynomial on each complex line.
    r = np.exp(2j * np.pi * np.arange(degree + 1) / (degree + 1))
    return sum(function(center + a * directions) * a**(-k) for a in r) / len(r)


def mass_matrices(q):
    z0 = line(q)
    f = grad(q, z0)
    assert np.max(abs(f - coefficient(lambda z: superpotential(q, z),
                                     z0, E, 1, 6))) < 1e-11
    # The boson Hessian is taken in canonical real coordinates at the origin
    # of the X singlet.  D^2 has degree four and |F|^2 has degree ten.
    radius = 0.43
    nodes = np.arange(6, dtype=float)**2
    coeff = np.linalg.solve(np.vander(nodes, increasing=True).T, np.eye(6)[1])
    second = np.zeros(len(DIRECTIONS))
    for j in range(6):
        dz = j * radius * DIRECTIONS
        second += coeff[j] * (potential(q, z0 + dz) + potential(q, z0 - dz))
    second /= radius**2
    diag = second[:2*N]
    scalar = (second[2*N:].reshape(2*N, 2*N) - diag[None, :] - diag[:, None]) / 2
    _, _, x = unpack(REAL)
    sx = (x[:, 0, 0] + x[:, 1, 1]) / np.sqrt(2)
    scalar += 2 * q.dx * np.outer(sx, sx.conj()).real
    np.testing.assert_allclose(scalar, scalar.T, atol=1e-11)

    # Each row of orbits is a complex color variation, without its factor i.
    p, c, _ = unpack(z0)
    orbits = pack(T @ p, -c @ T, np.zeros_like(T))
    vector = 2 * q.g**2 * (orbits.conj() @ orbits.T).real
    mixing = np.sqrt(2) * q.g * orbits.conj()
    hol = coefficient(lambda z: grad(q, z), z0, E, 1, 5)
    np.testing.assert_allclose(hol, hol.T, atol=2e-12)
    fermion = np.block([[hol, mixing.T], [mixing, np.zeros((8, 8))]])
    np.testing.assert_allclose(fermion @ np.r_[f.conj(), np.zeros(8)], 0, atol=1e-11)
    gauge = np.hstack((-orbits.imag, orbits.real))
    np.testing.assert_allclose(scalar @ gauge.T, 0, atol=1e-11)
    return scalar, fermion, vector


def sqsing(x):
    return np.linalg.svd(np.asarray(x), compute_uv=False)**2


def predictions(q):
    # First measure all masses in units of w.
    g, l, y, h, mu = q.g, q.lam, q.y, q.h, q.mu / q.w
    s2 = np.sqrt(2)
    v8 = np.sqrt(2/3) * g
    vector = 3*[2*g*g] + 4*[g*g] + [v8**2]
    # Triplets
    s = 3*[0., 2*g*g, 2*(l*l - h*h), 2*(l*l + h*h), 2*l*l, 2*l*l]
    f = 3*[2*l*l, 2*l*l, 2*g*g, 2*g*g]
    # Two doublet indices, complex coordinates
    mix = np.linalg.eigvalsh([[g*g + 2*h*h, -2*h*y], [-2*h*y, y*y]])
    s += 4*[0., h*h+y*y, h*h+y*y, y*y, *mix]
    f += 8*list(sqsing([[g, -h], [0, y]]))
    # Singlets of positive charge-conjugation parity
    sx = 2*np.outer([l, h], [l, h]) + np.diag([q.dx/q.w**2, 0.])
    s += 2*[2*(l*l + h*h), *np.linalg.eigvalsh(sx)]
    f += [0., 2*(l*l + h*h), 2*(l*l + h*h)]
    # Singlets of negative charge-conjugation parity
    a = [[v8**2+4*h*h, 2*s2*mu*h], [2*s2*mu*h, mu**2+2*h*h]]
    s += [0., mu**2+2*h*h, *np.linalg.eigvalsh(a)]
    f += list(sqsing([[0., s2*h, v8], [s2*h, mu, 0.], [v8, 0., 0.]]))
    return tuple(np.sort(np.array(x)) * q.w**2 for x in (s, f, vector))


def check(q):
    z = line(q)
    scalar, fermion, vector = mass_matrices(q)
    s, f, v = predictions(q)
    for measured, pred in zip((np.linalg.eigvalsh(scalar), np.sort(sqsing(fermion)),
                               np.linalg.eigvalsh(vector)), (s, f, v)):
        np.testing.assert_allclose(measured, pred, atol=4e-11, rtol=2e-11)
    energy = 2 * q.h**2 * q.w**4 * (1 + (q.h / q.lam)**2)
    for zeta in (0., -0.5+0.9j, 1.8-0.7j):
        np.testing.assert_allclose(potential(q, line(q, zeta)), energy, atol=1e-12)
    np.testing.assert_allclose(np.sqrt(energy),
                               (3*q.h/(np.sqrt(2)*q.g**2))
                               * np.sqrt(1 + (q.h/q.lam)**2) * v[0], atol=1e-12)
    gold = -grad(q, z).conj() / np.sqrt(energy)
    _, _, x = unpack(gold)
    np.testing.assert_allclose(np.linalg.norm(x)**2,
                               q.h**2 / (q.lam**2 + q.h**2), atol=1e-12)
    assert len(s) == 52 and len(f) == 34 and len(v) == 8
    print(f"mu={q.mu:g}, dx={q.dx:g}, w={q.w:g}   "
          f"scalar zeros={sum(s < 1e-12)} (includes 8 eaten)   "
          f"Weyl zeros={sum(f < 1e-12)}   m_vector,min={np.sqrt(v[0]):.8g}   "
          f"sqrt(V)={np.sqrt(energy):.8g}")


def spectral_price():
    q = Couplings(.8, .7, .9, .001, 1., .3, .04)
    check(q)
    assert min(q.g, q.lam, q.y) >= 128*q.h
    assert q.zeta*q.v2**1.5 >= 128*q.h
    off, v8 = np.sqrt(2)*q.h*q.w, np.sqrt(2/3)*q.g*q.w
    def odd(mu):
        return np.array([[0, off, v8], [off, mu, 0], [v8, 0, 0]])
    r = np.min(np.linalg.svd(odd(q.mu), compute_uv=False))
    np.testing.assert_allclose(q.mu, r+off**2*r/(v8**2-r**2), rtol=2e-13)
    # Both the baryonic and the gaugino components are present.
    vals, vecs = np.linalg.eigh(odd(q.mu))
    assert min(abs(vecs[1:, np.argmin(abs(vals))])) > 1e-4
    mscalar = np.sqrt(predictions(q)[0][10])
    assert 0 < r < mscalar < v8
    print(f"Odd sector   r={r:.9f}   scalar={mscalar:.9f}   vector={v8:.9f}")
    # Project the two opposite color charges at zero lift.
    neutral = np.array([0., v8, -off])/np.hypot(v8, off)
    np.testing.assert_allclose(odd(0.) @ neutral, 0., atol=1e-13)
    assert q.lam/np.hypot(q.lam, q.h)*neutral[1] > .99


def potential_checks():
    # Bound (A), plus (5) with and without relative determinant lifting.
    rng = np.random.default_rng(20261216)
    for mu in (0., 1.3):
        q = Couplings(.8, .7, .9, .005, 1., mu, 0.)
        points = []
        for width in (.001, .01, .1, 1., 10.):
            noise = rng.normal(size=(2, 128, N))
            points.append(line(q, .3+.7j)+width*(noise[0]+1j*noise[1]))
        z = np.vstack(points)
        p, c, _ = unpack(z)
        R = p @ dag(p)+dag(c) @ c
        m2 = 2*q.g**2*np.einsum("bij,ajk,cki->bac", R, T, T).real
        least = np.linalg.eigvalsh(m2)[:, 0]
        pot = potential(q, z)
        assert np.min(pot) > potential(q, line(q))
        assert np.all(q.h*least <= 29*q.g**2*np.sqrt(pot))
        # The determinant comparison in (11) has the sign of the dominant frame.
        for x in (0., 1e-4, .37, 10.):
            v = np.sort(abs(rng.normal(size=(256, 3))), axis=1)
            lhs = np.sqrt((v+x).prod(axis=1))-np.sqrt(v.prod(axis=1))
            assert np.all(lhs+1e-13 >= (2/3)*x*np.sqrt(v[:, -1]+x))
    # Single orientation. Keep only the derivative h d(det C), and the
    # singlet terms. All remaining gauge-invariant constraints hold.
    for scale in (2., 4., 8., 16., 32.):
        p = np.diag([scale, scale, np.sqrt(scale**2-q.v2**2/scale**2)])
        c = np.diag([q.v2/scale, q.v2/scale, 0.])
        np.testing.assert_allclose(c@p, q.v2*TRI, atol=1e-13)
        np.testing.assert_allclose(dterms(q, pack(p, c, 0*TRI)), 0., atol=1e-12)
        np.testing.assert_allclose(np.linalg.norm(q.h*cofactor(c)),
                                   q.h*q.v2**2/scale**2)

if __name__ == "__main__":
    check(Couplings(0.8, 0.7, 0.9, 0.005, 1., 0., 0.))
    check(Couplings(0.8, 0.7, 0.9, 0.005, 1., 1.3, 0.04))
    # Additional point to resolve h-dependent entries, outside the uniform
    # hierarchy of the global estimate. Only the local matrices are tested.
    check(Couplings(0.69, 0.78, 0.85, 0.13, 1.17, 0.52, 0.019))
    spectral_price()
    potential_checks()
