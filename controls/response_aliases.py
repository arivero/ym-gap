"""A single Wilson block at nonzero and zero Bloch momentum, all aliases.

One color suffices for the flat operators. The model precision is d* d on
one-forms at the Wilson cutoff, and L=3 keeps the full dense matrices small.
"""
from itertools import permutations, product
from math import pi

import numpy as np


def adjoint(x):
    return x.conj().T


def box(k, length):
    """The scalar multiplier of the centered uniform box in each direction."""
    return np.sinc(length * k/(2*pi)) / np.sinc(k/(2*pi))


def frame_row(k, b, r):
    # For a plane wave, average the line integral from x to x' over
    # coordinate orders. x' has box multiplier b and x has multiplier r.
    # An axis already traversed uses x', an unvisited axis still uses x.
    result = np.zeros_like(k, dtype=complex)
    for order in permutations(range(4)):
        phase = r.copy()
        for mu in order:
            phase[:, mu] = 1
            denom = 2j*np.sin(k[:, mu]/2)
            result[:, mu] += np.divide(
                (b[:, mu] - r[:, mu]) * phase.prod(axis=1), denom,
                out=np.zeros_like(denom), where=denom != 0,
            )
            phase[:, mu] = b[:, mu]
    return result / 24


def operators(p, length=3, smooth=4):
    p = np.asarray(p)
    half = length//2
    aliases = np.array(list(product(range(-half, half+1), repeat=4)))
    k = (p + 2*pi*aliases)/length
    hat = 2*np.sin(k/2)
    phat = 2*np.sin(p/2)
    # Weighted centering of the frame minimizing the pair objective.
    b = box(k, (2*smooth+6)*length+1)
    w = box(k, length)**smooth
    s = (frame_row(k, b, w) - frame_row(k, b, np.ones_like(w)))/length**2
    # A straight connector observed in midpoint Fourier conventions.
    # The sign of the alias at the endpoint is included in phat/hat.
    avg = w.prod(axis=1)/length**2
    ratio = np.divide(phat, hat, out=np.full_like(k, length), where=hat != 0)
    P = (np.eye(4)[:, None, :] * (avg[:, None]*ratio)).reshape(4, -1)
    D = P + np.outer(1j*phat, s.ravel())
    gradient = (1j*hat[:, :, None] * np.eye(len(k))[:, None, :]).reshape(len(k)*4, -1)
    check = np.testing.assert_allclose
    check(P @ gradient, 1j*phat[:, None]*avg, atol=1e-14)
    check(D @ gradient, np.outer(1j*phat, np.ones(len(k))/length**2), atol=1e-14)
    # All matrices use the counting inner product on a single Bloch fibre.
    squared = (hat**2).sum(axis=1)
    K = np.diag(squared.repeat(4)) - gradient @ adjoint(gradient)
    return D, P, K, phat


def test():
    rng = np.random.default_rng(20261213)
    check = np.testing.assert_allclose
    for p in ([0., 0., 0., 0.], [.7, 0., 0., 0.], [.23, -.41, .83, 2.2],
              [-pi, 1.5, .25, -pi]):
        D, P, K, phat = operators(p)
        n = len(K)
        # Normal equations lose precision near the corners of the zone.
        left, singular, right = np.linalg.svd(D, full_matrices=False)
        R = (adjoint(right)/singular) @ adjoint(left)
        E = np.eye(n) - adjoint(right) @ right
        check(E, np.eye(n) - R @ D, atol=1e-12)
        check(D @ R, np.eye(4), atol=5e-14)
        check(D @ E, np.zeros_like(D), atol=5e-14)
        Z = E @ K
        # The rank stays fixed even at p=0. All constant fields lie in ker K.
        u, values, vh = np.linalg.svd(Z)
        rank = int(np.sum(values > 1e-9))
        assert rank == 3*(n//4-1)
        Y = (adjoint(vh[:rank])/values[:rank]) @ adjoint(u[:, :rank])
        F = Y @ Z
        check(F, adjoint(F), atol=2e-13)
        check(F @ F, F, atol=2e-13)
        # Skew flow in a tangent fibre with an arbitrary map T.
        T = rng.normal(size=D.shape) + 1j*rng.normal(size=D.shape)
        J = R @ T @ E - E @ adjoint(T) @ adjoint(R)
        check((J + adjoint(J)) / np.linalg.norm(J), 0, atol=2e-13)
        check(D @ J, T @ E, atol=2e-13)
        print(f"p={p}   rank(EK)={rank}   least positive singular value {values[rank-1]:.6g}")
        if np.linalg.norm(phat) == 0:
            check(F[:, n//2-2:n//2+2], 0, atol=2e-13)
            continue
        pi_prime = np.eye(4) - np.outer(phat, phat)/(phat @ phat)
        G = np.linalg.pinv(K, hermitian=True, rcond=1e-12)
        Gc = np.linalg.pinv(K + adjoint(P) @ pi_prime @ P, hermitian=True, rcond=1e-12)
        check(F @ G @ adjoint(P) @ pi_prime, 0, atol=1e-10)
        check(F @ (G-Gc), 0, atol=1e-10)
        delta = np.linalg.eigvalsh(G - Gc)
        assert delta[0] > -1e-10 and np.sum(delta > 1e-10) == 3
        check(np.trace(K @ G).real - rank, 3, atol=1e-10)


if __name__ == "__main__":
    test()
