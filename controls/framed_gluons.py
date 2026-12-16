#!/usr/bin/env python3
"""Finite checks for the two gluonic thresholds of framed-gluons.md.

Test the actual constants and the sign of a three-frequency projector.
Use noncommuting SU(3) links on a tiny torus to check the frame and weak
scaling normalizations. This does not sample the infinite-volume measure.
"""

from fractions import Fraction as Q
import numpy as np
from wilson import adj, basis


T = -1j*basis()/np.sqrt(2)
P = np.diag([1., 1., 0.])


def close(x, y, tol=4e-11):
    np.testing.assert_allclose(x, y, atol=tol, rtol=tol)


def constants():
    tau = Q(1, 10**6)
    q0 = 27*tau+3*(tau/3)**2/(1-tau/3)**2
    qtheta = Q(27, 32)+3*Q(1, 96)**2/(1-Q(1, 96))**2
    assert q0 < 28*tau and qtheta < Q(85, 100)
    assert 18*tau+4*tau+2*tau/(1-tau/3) <= 25*tau
    assert 100*tau+(50*tau)**2 < 101*tau
    row_error = 5*101*tau+16*q0/(1-q0)
    assert row_error < 1000*tau
    c = Q(1, 18)
    eta = 2*tau**3
    rho = 1000*tau/c+tau/(1-eta)  # rational upper bound
    err = (2*rho+rho*rho+eta)/(1-eta)
    assert err < Q(4, 100)
    assert tau**4*(c+1000*tau)+tau**3 < eta
    spatial = Q(1, 1)/Q("1.27")-Q(11, 16)+Q(3, 8)/Q("5.02")
    assert spatial > Q(".17")
    assert Q(".17")-Q(11, 4)*Q(".04")-Q(".01") == Q(".05")
    # p_1 in [r,1.004r] and |p_2|,|p_3|<=.05r.
    assert Q("1.004")**2+2*Q(".05")**2 < Q("1.02")
    coeff = Q(4, 10**5)/(2*Q(22, 7))**3*c**2/100/3**4
    assert coeff > Q(1, 10**14)
    print(f"Conditional norm bound {float(qtheta):.6g}   long-range error {float(err):.6g}"
          f"   lower weight constant > {float(coeff):.5g}")


def three_readings():
    # Resolve the rational sign numerator after a common denominator.
    nodes = (Q(1, 4), Q(1), Q(4))
    weights = (Q(1), -Q(11, 8), Q(3, 8))
    poly = [0, 0, 0]
    for i, w in enumerate(weights):
        a, b = [v for j, v in enumerate(nodes) if j != i]
        for j, v in enumerate([a*b, a+b, 1]):
            poly[j] += w*v
    assert poly == [Q(87, 32), -Q(3, 8), 0]
    for value in (Q(2), Q(29, 4), Q(8)):
        readout = sum(w/(value+t) for w, t in zip(weights, nodes))
        assert (readout > 0) == (value < Q(29, 4))
        assert (readout == 0) == (value == Q(29, 4))
    # A discrete positive transfer pole reproduces the gradient comparison.
    r = .02
    p2 = r*r
    energy = 2*np.arcsinh(np.sqrt(p2)/2)
    spectral_weight = p2/(2*np.sinh(energy))
    for node in nodes:
        x = float(node)*r*r
        w = 2*np.arcsin(np.sqrt(x)/2)
        n = np.arange(-4000, 4001)
        close(np.sum(np.cos(w*n)*np.exp(-abs(n)*energy))*spectral_weight,
              p2/(p2+x))
    assert 0 < energy < 3*r and r/100 < spectral_weight < 36*r


def matrices():
    gram = np.einsum("ab,ibc,jca->ij", P, T, T)
    mass = 2*(gram+gram.T).real
    close(np.linalg.eigvalsh(mass), [2/3]+4*[1.]+3*[2.])
    # Explicit N=4 geometry count and a single independently integrated link.
    sites = np.arange(4**4).reshape([4]*4)
    loops = []
    for i in range(4):
        for j in range(i):
            qi, qj = np.roll(sites, -1, i), np.roll(sites, -1, j)
            loops.extend(zip(*(r.ravel() for r in
                               (4*sites+i, 4*qi+j, 4*qj+i, 4*sites+j))))
    adjacent = [set() for _ in range(4*4**4)]
    for loop in loops:
        for i in loop:
            adjacent[i].update(set(loop)-{i})
    assert {len(s) for s in adjacent} == {18}
    rng = np.random.default_rng(20261216)
    z = rng.normal(size=(2, 16, 3, 3))
    X, _ = np.linalg.qr(z[0]+1j*z[1])
    X[:, :, 2] /= np.linalg.det(X)[:, None]
    close(np.cross(X[:, :, 0], X[:, :, 1]).conj(), X[:, :, 2])
    psi = rng.normal(size=(16, 3, 4))+1j*rng.normal(size=(16, 3, 4))
    close((adj(X) @ psi)[:, 2, :],
          np.einsum("ni,nij->nj", np.cross(X[:, :, 0], X[:, :, 1]), psi))
    return rng, X


def spin_matrices():
    s = np.array([[[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]]])
    return [np.kron(s[0], matrix) for matrix in s]+[np.kron(s[2], np.eye(2))]


def wilson(links, shifts, mass, a):
    """Spin by (triplet + spectator) per site. Antiperiodic in direction 3."""
    n = len(links)
    full = np.kron(np.eye(n*4), 4*np.eye(4)+a*mass).astype(complex)
    for x in range(n):
        for d, g in enumerate(spin_matrices()):
            y = shifts[d, x]
            sign = -1 if d == 3 and y < x else 1
            color = np.eye(4, dtype=complex)
            color[:3, :3] = links[x, d]
            ix, iy = slice(16*x, 16*x+16), slice(16*y, 16*y+16)
            full[ix, iy] -= sign*np.kron((np.eye(4)-g)/2, color)
            full[iy, ix] -= sign*np.kron((np.eye(4)+g)/2, adj(color))
    return full


def scaling(rng, X):
    # The tiny double-length torus here tests the algebraic scaling formulas.
    sites = np.arange(16).reshape([2]*4)
    shifts = np.array([np.roll(sites, -1, i).ravel() for i in range(4)])
    z = rng.standard_normal((16, 4, 8))
    Z = np.einsum("ixa,ajk->ixjk", z, T)
    eig, vec = np.linalg.eigh(Z)
    a, G = .13, 1.15
    quadratic = 2*a*a*G*G*np.trace(P @ Z @ Z, axis1=-2, axis2=-1).real.sum()
    for i in range(4):
        for j in range(i):
            curl = z[:, i]+z[shifts[i], j]-z[shifts[j], i]-z[:, j]
            quadratic += np.sum(curl**2)/2
    mass = np.diag([.8, .8, 0., 0.])
    mass[2, 3] = mass[3, 2] = .45
    flat = np.broadcast_to(np.eye(3), Z.shape)
    base = wilson(flat, shifts, mass, a)
    inv = np.linalg.inv(base)
    residual = []
    for g in (.008, .004, .002):
        V = (vec*np.exp(1j*g*eig[..., None, :])) @ adj(vec)
        gauge = X[:, None] @ V @ adj(X[shifts.T])
        close(adj(X)[:, None] @ gauge @ X[shifts.T], V)
        # Re tr defect is half the squared Frobenius distance to the identity.
        action = 2*(a*G/g)**2*np.sum(abs((V-flat) @ P)**2)
        for i in range(4):
            for j in range(i):
                vp = V[:, i] @ V[shifts[i], j] @ adj(V[shifts[j], i]) @ adj(V[:, j])
                action += np.sum(abs(vp-np.eye(3))**2)/g**2
        D = wilson(V, shifts, mass, a)
        # Check both resolvent comparison and reality of the determinant.
        difference = D-base
        moved = np.linalg.inv(D)
        close(moved-inv, -inv @ difference @ moved)
        sign, _ = np.linalg.slogdet(D)
        close(sign, 1.)
        residual.append((abs(action-quadratic), a*np.linalg.norm(moved-inv)))
    ratios = np.array(residual)[1:]/np.array(residual)[:-1]
    assert np.min(ratios) > .35 and np.max(ratios) < .65
    # Invert the Fourier kernel, including its longitudinal component.
    k = np.array([.4, .2, -.93, .6])
    q = np.expm1(1j*a*k)/a
    s = np.vdot(q, q)
    m2 = 2*G**2/3
    projector = np.outer(q, q.conj())
    close(((s+m2)*np.eye(4)-projector) @ (np.eye(4)+projector/m2)/(s+m2), np.eye(4))
    print("Eight curvature masses, local frame, Wilson spinor and Proca covariance agree")


if __name__ == "__main__":
    constants()
    three_readings()
    scaling(*matrices())
