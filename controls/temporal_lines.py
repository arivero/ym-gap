"""Matrix checks for temporal-lines.md. No sampling of the Wilson law."""
from itertools import product

import numpy as np

from temporal_links import special_unitary
from temporal_spin import c3_integral
from wilson import adj, basis


def color():
    rng = np.random.default_rng(12896)
    generators = basis()
    comm = np.asarray([[x@y-y@x for y in generators] for x in generators])
    ad = np.einsum("bij,acij->abc", generators.conj(), comm).real
    independent = np.asarray([np.kron(a, np.eye(3)) for a in generators]
                             + [np.kron(np.eye(3), a.conj()) for a in generators])
    for matrices, expected in ((generators, 8/3), (ad, 6), (independent, 16/3)):
        np.testing.assert_allclose(-sum(matrices @ matrices),
                                   expected*np.eye(matrices.shape[1]), atol=1e-14)
    # A common center cancels in a pair, whereas a single line averages to zero.
    a, b = special_unitary(rng), special_unitary(rng)
    z = np.exp(2j*np.pi/3)
    np.testing.assert_allclose(sum(z**j*a for j in range(3)), 0, atol=1e-14)
    np.testing.assert_allclose(np.kron(z*a, (z*b).conj()), np.kron(a, b.conj()),
                               atol=1e-14)
    # Uniformly choose one signed generator with covariance c3 in each direction.
    # This tests the coefficient of I - M M* including its factor of two.
    c3 = c3_integral(36)
    for matrices, casimir in ((ad, 6), (independent, 16/3)):
        dim = matrices.shape[-1]
        vals, vectors = np.linalg.eigh(-1j*matrices)

        def defect(s):
            c = np.cos(s*np.sqrt(len(matrices)*c3)*vals)
            m = ((vectors*c[:, None, :]) @ adj(vectors)).mean(axis=0)
            return (np.eye(dim)-m@adj(m))/s**2

        result = (4*defect(.001)-defect(.002))/3
        np.testing.assert_allclose(result, c3*casimir*np.eye(dim), atol=5e-9)
    print(f"adjoint rate {18*c3:.9f}, paired rate {16*c3:.9f} in L/beta")


def determinant():
    rng = np.random.default_rng(139)
    for length in (1, 3, 5, 28):
        prod = np.eye(3)
        lower = 1.
        for _ in range(length):
            m = .72*special_unitary(rng)+.28*special_unitary(rng)
            lower *= abs(np.linalg.det(m))**(2/3)
            prod = prod @ m @ special_unitary(rng)
        assert np.linalg.norm(prod)**2/3 >= lower-1e-15


def trace_comparison():
    # Singular K and a full-rank K, both entrywise positive. The symmetric
    # marked kernel has a negative eigenvalue in both experiments.
    u = np.array([1., .8, .65])
    q = np.array([[.2, .86, .59], [.86, .21, .94], [.59, .94, .36]])
    n = 8
    for ridge in (0., .62):
        k = np.outer(u, u) + ridge*np.eye(3)
        j = k*q
        w, v = np.linalg.eigh(k)
        a, b = np.linalg.eigh(j)
        assert a[0] < 0 and np.linalg.norm(k@j-j@k) > .001
        z = np.trace(np.linalg.matrix_power(k, n))
        sums = np.zeros(n+1)
        for word in product(range(3), repeat=n):
            path = (word, word[1:]+word[:1])
            sums[0] += k[path].prod()
            sums[1:] += k[path].prod()*q[path].cumprod()
        sums /= z
        np.testing.assert_allclose(sums[0], 1, atol=1e-12)
        pos = w > 1e-10
        prob = w[pos, None]**n/z*(v[:, pos].T@b)**2
        ratio = a[None, :]/w[pos, None]
        for length in range(1, n+1):
            direct = np.trace(np.linalg.matrix_power(j, length)
                              @ np.linalg.matrix_power(k, n-length))/z
            np.testing.assert_allclose(sums[length], direct, atol=1e-12)
            spec = np.sum(prob*ratio**length)
            if ridge == 0 and length == n:
                assert spec < direct
            else:
                np.testing.assert_allclose(spec, direct, atol=1e-12)
            even = length+(length % 2)
            assert sums[length]+1e-12 >= sums[even] >= sums[1]**even-1e-12
    print("Noncommuting products and all lengths of both transfer rings pass")


if __name__ == "__main__":
    color()
    determinant()
    trace_comparison()
