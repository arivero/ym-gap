"""Trace identity in the transverse Gaussian shell, with genuine SU(3) color."""
from math import pi
import numpy as np
from wilson import adj, basis


def casimir():
    # Construction metric -tr/3.
    t = np.sqrt(3) * basis()
    comm = t[:, None] @ t - t @ t[:, None]
    ad = np.einsum("aij,bcij->bac", t.conj(), comm).real / 3
    np.testing.assert_allclose(-np.einsum("aij,bji->ab", ad, ad), 18*np.eye(8), atol=1e-12)
    return ad


def cost(direction, radius, row, scale):
    n = direction
    p0 = np.eye(4) - np.outer(n, n)
    p = np.kron(p0, np.eye(8))
    k_n = np.einsum("i,ijk->jk", n, row)
    pk = np.kron(p0, k_n)
    krow = np.hstack(row) @ p
    qp = np.kron(n[:, None], np.eye(8)) @ krow / radius
    response = qp + adj(qp) - scale * pk/radius
    # Differentiate C_ij = delta_ij / r² - k_i k_j / r⁴ directly.
    dc = np.zeros_like(p, dtype=complex)
    for i, unit in enumerate(np.eye(4)):
        t = -2*n[i]*np.eye(4) - np.outer(unit, n) - np.outer(n, unit) + 4*n[i]*np.outer(n, n)
        dc += np.kron(t, row[i]) / radius**3
    value = np.trace(response @ p @ response / radius**2 - response @ dc)
    check = (np.linalg.norm(p @ response @ p + pk/radius)**2/radius**2
             + (3*np.linalg.norm(krow)**2 - np.linalg.norm(pk)**2)/radius**4)
    np.testing.assert_allclose(value, check, atol=1e-11)
    return value.real * radius**4


def incoming_square(n, u, ad):
    """Transpose the map in the output colors before taking the variance."""
    p = np.eye(4) - np.outer(n, n)
    colors = np.eye(32).reshape(32, 4, 8)
    fields = np.einsum("ij,ajc->aic", p, colors)
    # K for each output basis vector, acting on an input field color.
    h = -1j*np.einsum("oia,abc->oibc", colors, ad)
    mixed = np.einsum("jb,j,oibc,wic->ow", u, n, h, fields)
    transverse = -np.einsum("jb,i,oibc,wjc->ow", u, n, h, fields)
    np.testing.assert_allclose(np.vdot(mixed, transverse), 0, atol=1e-12)
    np.testing.assert_allclose(np.linalg.norm(mixed)**2, 54*np.linalg.norm(n @ u)**2)
    np.testing.assert_allclose(np.linalg.norm(transverse)**2, 18*np.linalg.norm(p @ u)**2)
    return np.linalg.norm(mixed + transverse)**2


def test():
    rng = np.random.default_rng(20261213)
    h = rng.normal(size=(4, 8))
    ad = casimir()
    row = -1j*np.einsum("ia,abc->ibc", h/np.linalg.norm(h), ad)
    # Four columns of an orthogonal matrix integrate quadratic angular functions exactly.
    dirs = np.linalg.qr(rng.normal(size=(4, 4)))[0].T
    for coefficient in (1., 0., -1.):
        avg = np.mean([cost(n, r, row, coefficient) for r in (.7, 1.8) for n in dirs])
        ratio = (avg/(8*pi**2))/(33/(4*pi**2))
        np.testing.assert_allclose(ratio, 9/22 + 9/44*(1-coefficient)**2, atol=1e-13)
        print(f"transverse coefficient {coefficient:4.1f}   relative cost {ratio:.12f}")
    u = rng.normal(size=(4, 8))
    u /= np.linalg.norm(u)
    square = np.mean([incoming_square(n, u, ad) for n in dirs])
    total = np.mean([cost(n, 1., row, 1.) for n in dirs])
    np.testing.assert_allclose(square, 27, atol=1e-12)
    np.testing.assert_allclose(total - square, 0, atol=1e-12)
    print(f"optimized incoming square {square:.8f}   mean cubic cost {total-square:.2e}")


if __name__ == "__main__":
    test()
