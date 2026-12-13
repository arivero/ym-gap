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


def transverse_check():
    """Midpoint mixed sign and two transverse spaces on a small spatial torus."""
    rng = np.random.default_rng(99810)
    gen = basis()
    sites = np.arange(8).reshape((2,)*3)
    bonds = [(x, y) for i in range(3)
             for x, y in zip(sites.flat, np.roll(sites, -1, axis=i).flat)]
    lower = [special_unitary(rng) for _ in bonds]
    spins = [special_unitary(rng) for _ in sites.flat]
    omega = [rng.normal(size=8) for _ in bonds]
    fields = [np.einsum("a,aij->ij", z, gen) for z in omega]
    variations = rng.normal(size=(2, 8))
    v, w = np.einsum("ra,aij->rij", variations, gen)

    def ad(u):
        return np.einsum("aij,bij->ab", gen.conj(), u @ gen @ adj(u)).real

    def gradient(links):
        d = np.zeros((8*len(bonds), 8*sites.size))
        for i, ((x, y), a) in enumerate(zip(bonds, links)):
            row = slice(8*i, 8*(i+1))
            d[row, 8*x:8*(x+1)] = -np.eye(8)
            d[row, 8*y:8*(y+1)] = ad(a)
        return d

    def subspaces(d):
        u, vals, _ = np.linalg.svd(d, full_matrices=True)
        assert vals.min() > 1e-3
        return u[:, len(vals):], u[:, :len(vals)]

    da = gradient(lower)
    qa, pa = subspaces(da)
    n = 16*sites.size
    assert qa.shape[1] == n

    def midpoint(h):
        transport = np.zeros((len(bonds)*8,)*2)
        upper = []
        errors = []
        for j, ((x, y), a, omega_e) in enumerate(zip(bonds, lower, fields)):
            face = rotation(h, omega_e)
            upper.append(adj(spins[x]) @ adj(face) @ a @ spins[y])
            half = (face-adj(face))/2
            half -= np.eye(3)*np.trace(half)/3
            o = ad(rotation(.5, half) @ spins[x])
            idx = slice(8*j, 8*(j+1))
            transport[idx, idx] = o
            u = spins[x] @ w @ adj(spins[x])
            direct = -np.trace(v@v@face + face@u@u - 2*v@face@u).real
            errors.append(abs(direct-np.linalg.norm(variations[0]-o@variations[1])**2))
        qb, _ = subspaces(gradient(upper))
        off = qa.T @ transport @ qb
        singular = np.linalg.svd(off, compute_uv=False)
        defect = np.linalg.norm(pa.T @ transport @ qb)**2
        np.testing.assert_allclose(defect, n-singular@singular, atol=1e-12)
        if h == .01:
            block = np.block([[np.eye(n), -off], [-off.T, np.eye(n)]])
            np.testing.assert_allclose(np.linalg.eigvalsh(block),
                                       np.r_[1-singular, 1+singular[::-1]], atol=2e-13)
        return np.array([max(errors), defect])

    assert np.max(midpoint(0.)) < 1e-12
    ratio = midpoint(.01)/midpoint(.005)
    assert np.all((ratio > 3.8) & (ratio < 4.2))
    print("Midpoint sign, transverse projection loss and paired eigenvalues pass")


if __name__ == "__main__":
    force_comparison()
    transverse_check()
