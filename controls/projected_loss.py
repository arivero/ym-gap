"""Vary an actual nested family while moving a Laplace vector.

Check the determinant bound, complex root weights and Poisson increment
calculation of the two variation notes with independent quadrature.
"""
from math import log, pi

import numpy as np


def moving_grams(count):
    # A finite analogue of reflecting a time-translated input and then
    # discarding more of the right boundary. The contractions need not
    # commute with one another or with the transfer energy.
    rng = np.random.default_rng(20261213)
    y = np.linspace(0, .6, 9)
    frame, _ = np.linalg.qr(rng.standard_normal((2*count+len(y), len(y))))
    h = np.column_stack([np.exp(-j*y) for j in range(2*count+1)])/np.sqrt(len(y))
    ambient = frame @ h
    np.testing.assert_allclose(ambient.T @ ambient, h.T @ h, atol=1e-14)
    b = [frame[j:].T @ frame[j:] for j in range(count+1)]
    assert np.linalg.norm(b[3] @ b[-1] - b[-1] @ b[3]) > 1e-4
    for j in range(count):
        assert np.linalg.eigvalsh(b[j]-b[j+1])[0] > -1e-12
        val = h[:, j] @ b[j] @ h[:, j]
        np.testing.assert_allclose(val, np.linalg.norm(ambient[j:, j])**2)
    return b, y


def poisson_check():
    start = 32
    degree = 5
    b, y = moving_grams(2*start)
    coeff = [np.exp(-1.5*start*y)/np.sqrt(len(y))]
    for k in range(1, degree+1):
        coeff.append(coeff[-1]*(-start*y)/k)
    v = np.stack(coeff, axis=1)
    eye = np.eye(degree+1)
    mats = [v.T @ m @ v + 1e-6*eye for m in b[start:]]
    det = [np.linalg.slogdet(m)[1] for m in mats]
    roots = []
    for m in mats:
        p = np.zeros(2*degree+1)
        for i in range(degree+1):
            p[i:i+degree+1] += m[i]
        # Polynomial written in a centered unit coordinate. Move the
        # roots back to absolute depth before the Poisson calculation.
        z = start*(1.5+np.polynomial.polynomial.polyroots(p))
        roots.append(z)
        assert np.min(np.abs(z.imag)) > 1e-7
    d = np.linspace(-1., 1., 101)
    rays = np.array([d**j for j in range(degree+1)])
    forms = np.einsum("ic,nij,jc->nc", rays, mats, rays)
    for i, delta in enumerate(-np.diff(det)):
        assert np.max(np.log(forms[i]/forms[i+1])) <= delta+1e-12
    # Independent quadrature of the differentiated Poisson average. At
    # x=t+r*tan(theta) the Jacobian leaves -cos(2 theta)/(pi*r).
    for i in (0, 7, 17, 26):
        t = start+i+.35
        z = roots[i]
        for r in (1., 7.5):
            n = 1 << 16
            theta = pi*((np.arange(n)+.5)/n-.5)
            x = (t+r*np.tan(theta))/start-1.5
            w = np.array([x**j for j in range(degree+1)])
            u = np.log(np.einsum("ic,ic->c", w, mats[i] @ w))
            direct = -np.mean(np.cos(2*theta)*u)/r
            height = r+np.abs(z.imag)
            by_roots = np.sum(height/((t-z.real)**2+height**2))
            # The endpoint singularities in theta are logarithmic.
            assert abs(direct-by_roots) < 2e-4/r
    for r in (1., 4., 16., 32.):
        # Integrated kernel derivative on [a,b]. Its L1 norm on the
        # whole line equals 4 asinh((b-a)/(2r))/pi.
        totals = []
        for i, z in enumerate(roots[:-1]):
            height = r+np.abs(z.imag)
            end = start+i+1
            totals.append(np.sum(np.arctan((end-z.real)/height)
                                 - np.arctan((end-1-z.real)/height)))
        losses = -np.diff(det)
        reach = start-np.arange(1, start+1)
        bound = 2*pi*degree + losses @ (4*np.arcsinh(reach/(2*r))/pi)
        assert sum(totals) <= bound+1e-10
    print(f"Translated projections: {len(mats)} Grams, log determinant loss "
          f"{det[0]-det[-1]:.6g}, Poisson and root estimates pass")


if __name__ == "__main__":
    poisson_check()
