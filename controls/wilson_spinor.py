#!/usr/bin/env python3
"""Separated Wilson spinor reading and optional synchronized CPU/GPU timings.

Run with --compare-gpu to time exactly the same double-precision Fourier
calculation on increasing grids. This is a deterministic normalization check.
"""

import argparse
from fractions import Fraction as Q
from math import factorial
from statistics import median
from time import perf_counter

import numpy as np
from box_purity import log_bounds


def sea_bounds():
    tau, eta = Q(1, 10**6), Q(1, 1000)
    angle = log_bounds(1/(60*tau))[0]
    c = 22*tau+4*eta
    lower = (Q(1, 9*36)-eta)*(1-2*c)/9
    upper = Q(2, 3)/(1-c)
    h = Q(17, 2)
    tail = upper/sum(h**j/factorial(j) for j in range(45))
    amp = Q(".0096")
    assert lower-tail > amp*amp and angle > Q("9.72")
    assert (angle-h)*amp*Q(7, 22) > Q(".0037")
    print(f"Sea   threshold > 9.72   weight > {float(lower-tail):.8g}   rate > .0037")


def inverse_check():
    """Normalized action including a varying real link-dependent mass."""
    sites = np.arange(16).reshape((2,)*4)
    pauli = np.array([[[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]]])
    gammas = [np.kron(pauli[0], a) for a in pauli]+[np.kron(pauli[2], np.eye(2))]
    mass = np.array([[6.5, -5.5], [-5.5, 6.5]])
    D = np.kron(np.eye(16*4), 4*np.eye(2)+mass).astype(complex)
    for i, g in enumerate(gammas):
        T = np.eye(16)[np.roll(sites, -1, i).ravel()]
        if i == 3:
            T *= np.where(np.arange(16) % 2, -1, 1)[:, None]
        D -= np.kron(np.kron(T, (np.eye(4)-g)/2)+np.kron(T.T, (np.eye(4)+g)/2), np.eye(2))
    link = np.random.default_rng(16).uniform(0, 1, 16)
    coupling = np.kron(np.diag(link), np.kron(np.eye(4), np.diag([1., 0.])))
    eta = .001
    shifted = D+eta*coupling
    assert np.linalg.eigvalsh((shifted+shifted.conj().T)/2)[0] >= 1-1e-12
    assert np.linalg.norm(np.linalg.inv(shifted)-np.linalg.inv(D), 2) <= eta
    sign, log_abs = np.linalg.slogdet(shifted)
    assert abs(sign-1) < 1e-12
    assert log_abs > np.linalg.slogdet(D)[1]
    # Link rotations exp(iu diag(1,-1,0)) leave V33 invariant.
    Z = np.array([[.4+.2j, .7j, -.1], [.8, .2, .5j], [.1j, .3, -.9]])
    V, _ = np.linalg.qr(Z)
    V[:, 0] /= np.linalg.det(V)
    def shifted_link(t):
        return np.diag(np.exp(1j*t*np.array([1., -1., 0.])))@V
    def O(A):
        return (A[0, 0]-A[1, 1]).imag
    d = (V[0, 0]+V[1, 1]).real
    step = 1e-5
    assert abs(shifted_link(.4)[2, 2]-V[2, 2]) < 1e-14
    assert abs((O(shifted_link(step))-O(shifted_link(-step)))/(2*step)-d) < 1e-9
    print("Nonuniform mass   positive determinant response and inverse comparison agree")


def reading(xp, side, period=64):
    """Direct antiperiodic time sum versus the infinite-time positive pole.

    Return both masses averaged with their actual weights. Transfer of the
    final two scalars synchronizes CuPy. All arrays are created on the host
    or device as appropriate; no precomputed Fourier coefficients are used.
    """
    k = 2*np.pi*xp.arange(side, dtype=xp.float64)/side
    w = 2*np.pi*(xp.arange(period, dtype=xp.float64)+.5)/period
    c = 1-xp.cos(k)
    d = xp.sin(k)**2
    m = xp.asarray([1., 12.], dtype=xp.float64)[:, None, None, None]
    b = 1+m+c[None, None, :]+c[None, :, None]+c[:, None, None]
    s = d[None, None, :]+d[None, :, None]+d[:, None, None]
    ch = (b*b+1+s)/(2*b)
    E = xp.arccosh(ch)
    z = xp.exp(-E)
    pole = xp.mean((b-z)*z/(2*b*xp.sinh(E)))
    # Real part of exp(iw) (b-exp(iw)); the odd imaginary terms cancel.
    num = b[..., None]*xp.cos(w)-xp.cos(2*w)
    raw = xp.mean(num/(2*b[..., None]*(ch[..., None]-xp.cos(w))))
    return float(raw), float(pole)


def timed(xp, side, repeats):
    before = perf_counter()
    first = reading(xp, side)
    first_time = perf_counter()-before
    assert abs(first[0]-first[1]) < 2e-12
    times = []
    for _ in range(repeats):
        start = perf_counter()
        ans = reading(xp, side)
        times.append(perf_counter()-start)
        assert max(abs(u-v) for u, v in zip(ans, first)) < 2e-12
    return first, first_time, median(times)


def compare():
    import cupy as cp
    print("Spatial side | time side | CPU ms | GPU ms | CPU/GPU | relative difference")
    for n, reps in ((4, 25), (8, 15), (16, 11), (24, 7), (32, 5), (48, 3)):
        cpu, c_first, t1 = timed(np, n, reps)
        gpu, g_first, t2 = timed(cp, n, reps)
        assert abs(cpu[0]-gpu[0]) < 2e-12
        if n == 4:
            print(f"First call after imports: CPU {1e3*c_first:.3f} ms, GPU {1e3*g_first:.3f} ms")
        print(f"{n:12d} | {64:9d} | {t1*1e3:6.3f} | {t2*1e3:6.3f} | "
              f"{t1/t2:7.2f} | {abs(cpu[0]-gpu[0])/cpu[0]:.3g}", flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--compare-gpu", action="store_true")
    args = parser.parse_args()
    if args.compare_gpu:
        compare()
    else:
        sea_bounds()
        inverse_check()
        direct, pole = reading(np, 4)
        assert abs(direct-pole) < 2e-12 and direct >= 1/(9*36)
        print(f"Wilson free upper spin   direct={direct:.12g}   pole={pole:.12g}")
