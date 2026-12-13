"""Mixed-force identity on a finite SU(3) spin quadrature.

This checks the derivative of the logarithm AFTER the spin sum. It does not
estimate a screening length from simulated configurations.
"""
import numpy as np

from temporal_links import special_unitary
from wilson import adj, basis


def rotation(t, generator):
    vals, vectors = np.linalg.eigh(-1j*generator)
    return (vectors*np.exp(1j*t*vals)) @ adj(vectors)


def force_comparison():
    rng = np.random.default_rng(81462)
    samples = [special_unitary(rng) for _ in range(3)]
    spin = np.array([v*np.exp(2j*np.pi*k/3) for v in samples for k in range(3)])
    # Integrate every spin of a ring, retaining periodic closure.
    n = 6
    lower = [special_unitary(rng) for _ in range(n)]
    upper = [special_unitary(rng) for _ in range(n)]
    e, f = basis()[2], basis()[6]
    scale = 1.7

    def trace(a, b):
        return np.trace(a@spin[None, :]@adj(b)@adj(spin[:, None]),
                        axis1=-2, axis2=-1).real

    factors = [np.exp(scale*trace(a, b)) for a, b in zip(lower, upper)]
    for mat in factors:
        perm = np.arange(len(spin)).reshape(-1, 3)[:, [1, 2, 0]].ravel()
        np.testing.assert_allclose(mat[np.ix_(perm, perm)], mat, atol=1e-13)
    z = np.trace(np.linalg.multi_dot(factors))

    def mean(weights):
        return np.trace(np.linalg.multi_dot([m*w for m, w in zip(factors, weights)]))/z

    for j in (0, 1, 3, 5):
        def log_mass(t, u):
            a, b = lower.copy(), upper.copy()
            a[0], b[j] = rotation(t, e)@a[0], rotation(u, f)@b[j]
            mats = factors.copy()
            for i in {0, j}:
                mats[i] = np.exp(scale*trace(a[i], b[i]))
            return np.log(np.trace(np.linalg.multi_dot(mats)))

        x, y = [1.]*n, [1.]*n
        x[0] = trace(e@lower[0], upper[0])
        y[j] = trace(lower[j], f@upper[j])
        cov = mean([a*b for a, b in zip(x, y)])-mean(x)*mean(y)
        direct = 0.
        if j == 0:
            direct = mean([trace(e@lower[0], f@upper[0])]+[1.]*(n-1))
        expected = scale**2*cov+scale*direct

        def diff(h):
            return sum(a*b*log_mass(a*h, b*h) for a in (-1, 1) for b in (-1, 1))/(4*h*h)

        observed = (4*diff(.0015)-diff(.003))/3
        np.testing.assert_allclose(observed, expected, rtol=2e-6, atol=3e-9)
        print(f"bond {j}  mixed log derivative {observed:+.9f}  "
              f"from conditional moments {expected:+.9f}")


if __name__ == "__main__":
    force_comparison()
