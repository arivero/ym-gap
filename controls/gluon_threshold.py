#!/usr/bin/env python3
"""Independent spectral examples and inequalities for gluon-threshold.md.

Free fields, finite spectral measures and a Fourier kernel. These tests do
not determine a gluon, baryon or lepton mass in the interacting theory.
"""

from math import exp, pi, sqrt, tanh

import numpy as np
from scipy.integrate import quad
from scipy.special import betainc


def close(x, y, tol=4e-11):
    np.testing.assert_allclose(x, y, rtol=tol, atol=tol)


def support():
    # Canonical commutator of d0 phi_M with phi_M, times a free spinor.
    M, m = 1.24, .16
    for p in (0., .1, .7, 1.1):
        output = sqrt(m*m+p*p)
        if output >= M:
            continue
        vector = sqrt(M*M+p*p)
        for nu in (output+vector, output-vector):
            assert abs(nu)+1e-14 >= M-output
            close(abs(nu-output), vector)
        if p == 0:
            close(abs(output-vector), M-m)
        else:
            assert abs(output-vector) > M-output
    # In a free two-field product the vacuum creates a pair and the same
    # local word can convert one constituent to the other.
    p = np.linspace(0, 3, 10)
    incoming, outgoing = np.hypot(m, p), np.hypot(M, 2*p)
    assert np.all(incoming+outgoing >= M+m)
    close(incoming[0]+outgoing[0], M+m)

    # Local high derivatives can shrink a low vacuum tail without shrinking
    # a spacelike form factor. For integer n, I_x(n,n) is a polynomial.
    # Choose m=1, threshold 4 in invariant mass squared, compact test [-1,9].
    s = np.array([-1., 0., 4., 9.])
    def poly(n):
        values = betainc(n, n, .5+(2-s)/16)
        return values/values[1]
    assert 0 < poly(100)[2] < poly(10)[2]
    assert poly(200)[2] < 2e-6
    close(poly(1000)[:2], np.ones(2))
    print("Free commutators attain the boundary; a small vacuum tail need not bound a form factor.")


def pole_response():
    # Matrix mass, with only the baryon entry varying.
    bare, baryon, mix = .4, 1.7, .07+.04j

    def masses(g):
        return np.linalg.eigvalsh([[bare, mix], [mix.conjugate(), baryon*g]])

    low, high = masses(1.)
    h = 2e-5
    response = (masses(1+h)[0]-masses(1-h)[0])/(2*h)
    close(response, baryon*(bare-low)/(high-low))
    assert 0 < response < baryon
    # Allowing the other entry to run can keep the pole exactly fixed.
    for g in (.7, 1., 1.6):
        varied = low+abs(mix)**2/(g*baryon-low)
        close(np.linalg.eigvalsh([[varied, mix], [mix.conjugate(), baryon*g]])[0], low)
    print(f"Light pole derivative with fixed mixing {response:.8g}   conditional edge <= {2*low:.8g}")


def inverse_derivative():
    # Integrate the Laplace representation directly, without its pole sum.
    for nu in (1.001, 1.05, 2., 4.3, 13.):
        def integrand(u):
            return 2*nu*u*tanh(pi*u/2)/((u*u+(nu-1)**2)*(u*u+(nu+1)**2))
        value = quad(integrand, 0., np.inf, epsabs=1e-12, epsrel=1e-12)[0]
        close(value, 1/nu)

    # Independent estimate of the L1 norm by cutting |sin| into half-periods.
    def truncated_norm(count):
        def one(u):
            a = pi*u
            half = (1+exp(-a))/(1+u*u)
            summed = -np.expm1(-a*count)/(-np.expm1(-a))
            return tanh(a/2)*half*summed
        return quad(one, 0., np.inf, epsabs=1e-12, epsrel=1e-12)[0]

    for count in (1, 4, 32, 256):
        val = truncated_norm(count)
        assert 0 <= pi/2-val <= 1/(pi*count)

    # Periodic sharpness example after Cesaro smoothing. The derivative is
    # an average of a square wave, hence bounded by one.
    err = []
    for n in (16, 128, 4096):
        k = np.arange(1, n, 2)
        amplitude = (4/pi)*np.sum((1-k/n)/k**2)
        err.append(pi/2-amplitude)
    assert 0 < err[-1] < .002 < err[1] < err[0]
    print(f"Inverse derivative   norm={pi/2:.9g}   triangle-wave ratio={amplitude:.9g}")


def two_readings():
    # Check the gap displacement with two scalar output channels. These
    # signals are prescribed directly, without postulating an operator algebra.
    M, edge = 2., .45
    eig = np.array([.21, .35, 1.4])
    v = np.array([.63, -.8j, .7])
    trial = v + np.array([.01, .02j, -.04])
    frequencies = np.array([M-eig[0], -(M-eig[1]), M+eig[2]])
    s, t = .8, 2.5
    def reading(a):
        return np.dot(abs(trial)**2, np.exp(-a*eig))
    observed = (reading(s+t)-exp(-t*edge)*reading(s))/(1-exp(-t*edge))
    low = eig <= edge
    assert 0 < observed <= np.linalg.norm(trial[low])**2
    amp = max(0., sqrt(observed)-np.linalg.norm(trial-v))
    assert amp <= np.linalg.norm(v[low])
    bound = 2*(M-edge)*amp/pi
    assert bound <= np.linalg.norm((frequencies*v)[low])
    for shift in (-.7, 0., 1.5):
        rate = 2*(M-edge-abs(shift))/pi
        assert rate*np.linalg.norm(v[low]) <= np.linalg.norm(((frequencies-shift)*v)[low])
    print(f"Two readings with mismatch   divergence >= {bound:.8g}")


def local_estimate():
    # Integrate the projected resolvents in (4B) for a finite set of allowed
    # energy pairs. This only tests the signs and weights after the selection.
    E, M = .31, 1.4
    energies = np.array([0., .12, E, M-E, 1.25, 1.44, 2.45])
    H = np.diag(energies)
    z = np.random.default_rng(42).standard_normal((2, len(H), len(H)))
    j, g = z+z.transpose(0, 2, 1)
    g[(energies[:, None]+energies[None, :]) < M] = 0.
    d = 1j*(H@j-j@H)
    for i in np.flatnonzero(energies <= E):
        def integrand(s):
            first = sum(d[i,k]*np.exp(-s*(e-energies[i]))*g[k,0]
                        for k, e in enumerate(energies) if e >= M)
            second = sum(g[i,k]*np.exp(-s*e)*d[k,0]
                         for k, e in enumerate(energies) if e >= M-energies[i])
            return (1j*(first+second)).real
        close(quad(integrand, 0, np.inf)[0], (j@g-g@j)[i,0])
    # Quadrant integral in the local coefficient, with r and s as in (4C).
    for R, delta in [(0., .85), (.7, 1.2), (1.3, .11)]:
        def angular(r):
            return quad(lambda t: (R+r*np.cos(t))**2, 0, pi/2)[0]
        quadrant = quad(lambda r: r*exp(-delta*r)*angular(r), 0, np.inf)[0]
        close(quadrant, pi*R**2/(2*delta**2)+4*R/delta**3+3*pi/(2*delta**4))
    print("Local bound   both resolvent orderings and spatial-volume coefficient")

def current():
    # Physical plane waves, metric +---. Test the spinor divergence in (20)
    # and build the entire one-particle charge from (19) in moving frames.
    I = np.eye(2)
    zero = np.zeros((2, 2))
    sig = np.array([[[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]]])
    gam = np.array([np.block([[zero, I], [I, zero]])]
                   + [np.block([[zero, a], [-a, zero]]) for a in sig])
    for i, g in enumerate(gam):
        for j, h in enumerate(gam):
            close(g@h+h@g, 2*np.diag([1, -1, -1, -1])[i, j]*np.eye(4))

    def slash(v):
        return np.einsum("i,ijk->jk", v, gam)

    def wave(m, p):
        return np.r_[np.hypot(m, np.linalg.norm(p)), -p]

    def fermion(m, p, sign):
        energy = wave(m, p)[0]
        sp = np.einsum("i,ijk->jk", p, sig)
        # Exact positive square roots for E +/- sigma.p
        den = np.sqrt(2*(energy+m))
        u = np.vstack(((energy+m)*I-sp, sign*((energy+m)*I+sp)))/den
        close(slash(wave(m, p)) @ u, sign*m*u)
        return u/np.sqrt(2*energy)

    def fields(m, p, sign, mode):
        k = wave(m, p)
        if mode == 0:
            s = (1j*sign*slash(k)+1j*m*np.eye(4))/np.sqrt(2*k[0])
            return s, np.zeros_like(s), np.zeros_like(s)
        direction = np.eye(3)[mode-1]
        eps = np.r_[p[mode-1]/m, -direction-p*p[mode-1]/(m*(k[0]+m))]
        close(k[0]*eps[0]-k[1:]@eps[1:], 0)
        close(eps[0]**2-eps[1:]@eps[1:], -1)
        a = slash(eps)/np.sqrt(2*k[0])
        f = 1j*sign*(slash(k)@a-a@slash(k))/2
        return f-1j*m*a, f, m*a

    p = np.array([.6, -.2, .4])
    k = np.array([-.3, .7, .91])
    for M, m in [(1.2, 1.2), (1.2, .4), (.68, 0.)]:
        for sign in (-1, 1):
            for eta in (-1, 1):
                u = fermion(m, p, eta)
                for mode in range(4):
                    bos = M if mode else m
                    j, f, K = fields(bos, k, sign, mode)
                    div = 1j*j@slash(sign*wave(bos, k)-eta*wave(m, p))@u
                    close(div, (M-m)*(K+1j*f)@u)
                    if mode:
                        fixed = j+1j*(1-m/M)*K
                        df = 1j*fixed@slash(sign*wave(M, k)-eta*wave(m, p))@u
                        close(df, (M*M-m*m)*K@u/M)

    for p0 in (np.zeros(3), p, 2*k):
        m = 1.2
        q = np.zeros((2, 8, 8), dtype=complex)
        for j in range(4):
            for sign in [1, -1]:
                part = (fields(m, p0, sign, j)[0] @ gam[0])[:2]
                # A pair of creation or annihilation operators has total
                # spatial momentum zero, but nonzero frequency.
                close(part @ fermion(m, -p0, -sign), 0)
                column = part @ fermion(m, p0, sign)
                if sign == 1:
                    q[:, j+2, :2] = column
                else:
                    q[:, 6:, j+2] = column
        spin = wave(m, p0)[0]*I - np.einsum("i,ijk->jk", p0, sig)
        for j in range(2):
            for l in range(2):
                adjoint = q[l].T.conj()
                close(q[j]@q[l]+q[l]@q[j], 0)
                close(q[j]@adjoint+adjoint@q[j], 2*spin[j, l]*np.eye(8))
        if not p0.any():
            close(np.linalg.norm(q[:, 3:6, :2])**2, 3*np.linalg.norm(q[:, 2, :2])**2)
    print("Mass split current   both divergences, pair cancellation, rest and boosted brackets")


if __name__ == "__main__":
    support()
    pole_response()
    inverse_derivative()
    two_readings()
    local_estimate()
    current()
