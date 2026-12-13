"""Finite matrix identities behind the spatial-marginal Hessian count.

The small periodic arrays test the algebra. They are not Wilson samples.
"""
import numpy as np

from temporal_links import special_unitary
from wilson import adj, basis


def shifts(rng, amplitude=None):
    # A two-site period keeps all matrices small. The two positive links
    # joining a pair of sites are distinct independent variables.
    lattice = np.arange(16).reshape((2,)*4)
    generators = basis()
    for axis in range(4):
        t = np.zeros((128, 128))
        for x, y in zip(lattice.flat, np.roll(lattice, -1, axis=axis).flat):
            if amplitude is None:
                u = special_unitary(rng)
            else:
                x0 = np.einsum("a,aij->ij", rng.normal(size=8), generators)
                vals, vecs = np.linalg.eigh(-1j*x0)
                u = (vecs*np.exp(1j*amplitude*vals))@adj(vecs)
            ad = np.einsum("aij,bij->ab", generators.conj(),
                           u@generators@adj(u)).real
            t[8*x:8*(x+1), 8*y:8*(y+1)] = ad
        yield t


def check_array(t, rng):
    n = len(t[0])
    eye = np.eye(n)
    d = [u-eye for u in t]
    gradient = np.vstack(d[:3])
    site = sum(u.T@u for u in d)
    f = rng.normal(size=(3, n))
    curl = sum(np.linalg.norm(d[i]@f[j]-d[j]@f[i])**2
               for i in range(3) for j in range(i))
    div = np.linalg.norm(gradient.T@f.ravel())**2
    kinetic = sum(np.linalg.norm(d[i]@f[j])**2 for i in range(3) for j in range(3))
    correction = sum(f[j]@(d[j]@d[i].T-d[i].T@d[j])@f[i]
                     for i in range(3) for j in range(3))
    np.testing.assert_allclose(curl+div, kinetic+correction, rtol=2e-13)
    assert abs(correction) > 1e-4

    left, sigma, right = np.linalg.svd(gradient, full_matrices=True)
    assert sigma.min() > 1e-9
    u, q = left[:, :n]@right, left[:, n:]
    a = (right.T*sigma)@right
    np.testing.assert_allclose(u@a, gradient, atol=4e-13)
    big = np.eye(3*n)
    g, gp = [], []
    for shift in t:
        lift = np.kron(np.eye(3), shift)
        s = lift@gradient-gradient@shift
        reverse = lift.T@gradient-gradient@shift.T
        y = u.T@lift@u-shift
        np.testing.assert_allclose(y@a+a@y, u.T@s+reverse.T@u, atol=4e-13)
        g.append(lift-big)
        gp.append(q@(q.T@g[-1]@q)@q.T+u@(shift-eye)@u.T)
    g, gp = np.vstack(g), np.vstack(gp)
    projected = (gp@q).T@(gp@q)
    cost = sum(np.linalg.norm(u.T@b@q)**2 for b in np.split(g, 4))
    np.testing.assert_allclose(np.trace(q.T@g.T@g@q-projected), cost, rtol=2e-13)
    main = np.linalg.eigvalsh(site)
    trans = np.linalg.eigvalsh(projected)
    np.testing.assert_allclose(np.linalg.eigvalsh(gp.T@gp),
                               np.sort(np.r_[main, trans]), atol=5e-13)
    np.testing.assert_allclose(np.linalg.eigvalsh(g.T@g),
                               np.repeat(main, 3), atol=5e-13)

    # Count the actual discarded singular vectors. A Frobenius upper
    # bound can be much larger, especially on the rough field.
    error = np.linalg.svd(g-gp, compute_uv=False)
    for x in (.13, .45, 1.8, 4.2, 8.3, 11., 13.):
        eps = .08
        rank = np.count_nonzero(error > eps*np.sqrt(x))
        both = np.count_nonzero(trans <= x)+np.count_nonzero(main <= x)
        low = 3*np.count_nonzero(main <= x*(1-eps)**2)-rank
        high = 3*np.count_nonzero(main <= x*(1+eps)**2)+rank
        assert low <= both <= high
    print(f"curl correction {correction:+.7f}, projection trace loss {cost:.7f}, "
          "site subtraction and count brackets pass")


if __name__ == "__main__":
    gen = np.random.default_rng(8145)
    check_array(list(shifts(gen)), gen)
    # A small noncommuting connection also exercises the small singular values.
    check_array(list(shifts(gen, amplitude=.012)), gen)
