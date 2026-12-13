"""Checks for the magnetic force, its walk, and its limiting spectral weights."""
import numpy as np

from spin_screening import rotation
from temporal_links import special_unitary
from wilson import adj, basis


def exact_curl():
    rng = np.random.default_rng(76356)
    gen = basis()
    for _ in range(10):
        links = [special_unitary(rng) for _ in range(4)]
        a, b, c, d = links
        w = a@b@adj(c)@adj(d)
        f = (w-adj(w))/2
        f -= np.trace(f)*np.eye(3)/3
        # Positions follow the oriented boundary, including the two inverse bonds.
        v = np.stack((f, adj(a)@f@a, -adj(d)@f@d, -f))
        np.testing.assert_allclose(np.linalg.norm(v)**2, 4*np.linalg.norm(f)**2)
        for i in range(4):
            for x in gen:
                def action(h):
                    test = links.copy()
                    test[i] = rotation(h, x) @ test[i]
                    u, y, z, t = test
                    return -np.trace(u@y@adj(z)@adj(t)).real

                h = 2.e-5
                diff = (action(h)-action(-h))/(2*h)
                np.testing.assert_allclose(diff, np.vdot(v[i], x).real, atol=2.e-10)
    print("Noncommuting plaquette gradients and exact force norm pass")


def walk():
    # An elementary square as a two-component edge field on a periodic grid.
    n = 11
    v = np.zeros((2, n, n, n, n))
    v[0, 0, 0, 0, 0], v[0, 0, 1, 0, 0] = 1, -1
    v[1, 0, 0, 0, 0], v[1, 1, 0, 0, 0] = -1, 1
    w = v.copy()
    p = 4*np.sin(np.pi*np.arange(n)/n)**2
    energy = sum(x for x in np.ix_(p, p, p, p))
    for k in range(16):
        value = (v*w).sum()/4
        expected = np.mean(energy*(1-energy/8)**k)/8
        np.testing.assert_allclose(value, expected, atol=2e-15)
        w = sum(np.roll(w, direction, axis=axis)
                for direction in (-1, 1) for axis in range(1, 5))/8
    print("Sixteen direct walk moments agree with the weighted dispersion")


def inverse_and_tail():
    # Compute the one-dimensional heat factor and its first energy moment.
    # Integrate over u=t/(1+t) for the four-dimensional Green function.
    x, w = np.polynomial.legendre.leggauss(200)
    u, wt = (1+x)/2, w/2
    lam = 4*np.sin(np.pi*u/2)**2

    def heat(t):
        values = np.exp(-np.outer(t, lam))
        return values@wt, values@(wt*lam)

    t = u/(1-u)
    h, g = heat(t)
    weighted = g*h**3/2
    first = np.sum(wt*weighted/(1-u)**2)
    second = np.sum(wt*weighted*t/(1-u)**2)
    np.testing.assert_allclose(first, 1/8, rtol=2e-8)
    np.testing.assert_allclose(second, .15493339023106/8, rtol=2e-8)
    t = np.array([2000., 10000.])
    h, g = heat(t)
    ratio = (g*h**3/2)*t**3*(64*np.pi**2)
    assert np.max(abs(ratio-1)) < .0003
    print(f"Inverse moments {first:.10f}, {second:.10f}, "
          f"scaled heat ratio at t=10000: {ratio[1]:.8f}")


if __name__ == "__main__":
    exact_curl()
    walk()
    inverse_and_tail()
