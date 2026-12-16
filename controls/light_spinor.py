#!/usr/bin/env python3
"""Exact error budget and a finite rotor/spinor check for light-spinor.md.

The rotor is a test of the operator identities, not an SU(3) simulation.
"""
from fractions import Fraction as F
from math import factorial

import numpy as np
from scipy.integrate import quad

from box_purity import log_bounds


def constants():
    tau = F(1, 10**6)
    theta = log_bounds(1/(32*tau))[0]
    assert theta > F("10.3497")
    # exp(t) <= 1/(1-t), exp(-t) >= 1-t, and a partial sum for exp(65).
    exp65 = sum(F(65)**j/factorial(j) for j in range(120))
    C = 3*72**2*(1+tau)**3/(tau**3*(1-10*tau))
    tail = F(".00096")
    assert C/exp65 < tail**2
    assert 3*C/exp65 < F(".00167")**2
    gamma, lam, d = F(1, 10**4), F(1, 1000), F(2)
    R = 12*gamma+lam
    p_hi = F(31416, 10000)
    # Strictly rational Machin upper bound.
    assert 16*sum(F((-1)**j, 5**(2*j+1)*(2*j+1)) for j in range(7)) \
        - 4*(F(1, 239)-F(1, 3*239**3)) < p_hi
    r = 4*p_hi*R/d
    assert 2*(4*F("2.72")+3)**3+1 < 5600
    assert 1/(1-25*tau)/3 < F(".578")**2
    prop = (2*r+5600*r**3)/(1-25*tau/2)
    assert prop < F(".04245")
    assert (1-25*tau)**2/72 > F(".11784")**2
    lower = (F(".11784")-F(".04245")-F(".00167"))/F(".578")
    assert lower > F(".12")
    assert (theta-3)*F(".12") > F(".88")
    a = F(".233")
    assert F("1.415")**2 > 2 and F("2.449")**2 < 6
    assert (1-25*tau)/(3*F("1.415"))-4*R/(d*F("2.449")) > a
    assert (theta-3)*a/p_hi > F(".54")
    print(f"Rational lower bounds   transition > {float(lower):.6g}"
          f"   cost > {float((theta-3)*lower):.6g}   rate > {float((theta-3)*a/p_hi):.6g}")


def close(x, y, tol=4e-11):
    np.testing.assert_allclose(x, y, atol=tol, rtol=tol)


def rotor():
    # A finite set of angles with the positive real-coordinate transfer kernel.
    n, t = 7, .8
    phase = 2*np.pi*np.arange(n)/n
    O = np.diag(np.sin(phase))
    R = np.ones((n, n))/n
    p = 1j*(R @ O-O @ R)
    close(np.linalg.norm(p, 2), 1/np.sqrt(2))
    K = np.exp(t*np.cos(phase[:, None]-phase[None, :]))/n
    W = np.diag(np.exp(.23*np.cos(phase)))
    T = W @ K @ W
    vals, vecs = np.linalg.eigh(T)
    assert min(vals) > 0
    T /= vals[-1]
    omega = vecs[:, -1]
    # One coordinate in the proof of (2) gives this single-link analogue.
    actual = omega @ O @ np.linalg.inv(T) @ O @ omega
    bound = np.exp(2*t)*(1+t)/t
    assert 0 < actual <= bound
    amplitude = omega @ p @ O @ omega
    comm = p @ O-O @ p
    close(2*amplitude, omega @ comm @ omega)
    double = (np.sin(phase)[:, None]-np.sin(phase)[None, :])**2
    close(amplitude, .5j*(omega @ double @ omega)/n)
    assert amplitude.imag > 0
    print(f"Rotor   inverse moment {actual:.7g} <= {bound:.7g}"
          f"   projected overlap {amplitude.imag:.7g}")
    return -(vecs*np.log(vals/vals[-1]))@vecs.T


def bracket():
    # Three independent real link components, in a small tensor product.
    s = np.array([[[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]]])
    c = np.array([[0, 0], [1, 0.]])
    creators = [np.kron(c, np.eye(2)), np.kron(s[2], c)]
    p = [np.kron(np.kron(s[1], np.eye(2)), np.eye(2)),
         np.kron(np.kron(np.eye(2), s[1]), np.eye(2)),
         np.kron(np.eye(4), s[1])]
    q = [sum(np.kron(a, sum(g[z, r]*creators[r] for r in range(2)))
             for a, g in zip(p, s)) for z in range(2)]
    target = np.kron(sum(a @ a for a in p), np.eye(4))
    for j in range(2):
        for k in range(2):
            close(q[j]@q[k]+q[k]@q[j], 0.)
            close(q[j]@q[k].conj().T+q[k].conj().T@q[j], (j == k)*target)


def filtered_row(H):
    n, size = 5, len(H)
    m, d = .24, .69
    # Positive normalized autocorrelation of a compact filter.
    def h(v):
        return np.cos(np.pi*v)**4
    norm = quad(lambda x: h(x)**2, -.5, .5)[0]
    def f(e):
        v = abs((e-m)/d)
        if v >= 1:
            return 0.
        return quad(lambda x: h(x)*h(x+v), -.5, .5-v)[0]/norm

    def apply(mat):
        vals, vecs = np.linalg.eigh(mat)
        return (vecs*np.array([f(e) for e in vals]))@vecs.T

    close(f(m), 1.)
    close(f(m+d), 0.)
    A = np.kron(np.eye(n), H+m*np.eye(size))
    gamma, lam = 1.e-4, 4.e-4
    shift = np.roll(np.eye(n), 1, axis=0)
    B = A+np.kron(gamma*(2*np.eye(n)-shift-shift.T), np.eye(size))
    B += np.diag(lam*np.sin(np.arange(n*size))**2)
    blocks = (apply(B)-apply(A)).reshape(n, size, n, size).transpose(0, 2, 1, 3)
    cost = np.linalg.norm(blocks, ord=2, axis=(-2, -1)).sum(axis=1).max()
    r = 4*np.pi*(4*gamma+lam)/d
    assert 0 < cost < 2*r+5600*r**3
    print(f"Filtered one-dimensional hopping row   {cost:.6g} <= {2*r+5600*r**3:.6g}")


if __name__ == "__main__":
    constants()
    bracket()
    filtered_row(rotor())
