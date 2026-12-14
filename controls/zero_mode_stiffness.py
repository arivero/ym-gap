"""Check the leading-order stiffness of the eight soft modes of one temporal layer.

Scope. Periodic 4^3 lattice, SU(3) spins V_x, energy S(V) = s^-2 sum_(x,i)
[3 - Re tr(V_x B_i(x) V_(x+i)^dag A_i(x)^dag)] with A = exp(s a), B = exp(s b). The exact
Hessian at the minimizer Vbar, reduced to the eight constant modes by a Schur complement
Heff, is compared with K1[c,c'] = s^2/N^3 sum_(x,i) <[T_c, a_perp], [T_c', b'_perp]>
(symmetrized), where exp(s b') = Vbar_x B Vbar_(x+i)^dag and perp removes the lattice
gradient part and keeps the constant part. K1 agrees to relative order s; K2 (both fields
replaced by their transverse average) and K3 (no projection) fail. Backgrounds: (i) b = a,
(ii) b = a + e with e transverse, (iii) a and b independent; s = 0.02 and 0.04.

Not claimed. The backgrounds are random test fields (standard Gaussian components in
Gell-Mann order, seed 20261213 + N, drawn as a, e, b), not Wilson samples. Nothing is said
about the Wilson measure, larger lattices or higher orders in s.
Supports notes/line-lifetime.md, section on the screening mass.
"""
import numpy as np

from wilson import adj, basis

SEED = 20261213
GEN = basis()[[1, 0, 6, 3, 2, 5, 4, 7]]  # T_c = i lambda_c / sqrt 2
PRODUCT = np.einsum("cij,djk->cdik", GEN, GEN)
SYM = (PRODUCT + PRODUCT.swapaxes(0, 1))/2
STRUCT = -np.einsum("kij,ceji->cek", GEN, PRODUCT - PRODUCT.swapaxes(0, 1)).real


def alg(comp):
    return np.einsum("...c,cij->...ij", comp, GEN)


def components(x):
    return -np.einsum("cij,...ji->...c", GEN, x).real


def exp_ah(x):
    w, v = np.linalg.eigh(1j*x)
    return (v*np.exp(-1j*w)[..., None, :])@adj(v)


def log_su(m):
    """Logarithm of unitaries whose phases lie in (-pi/2, pi/2), via eigh of the sine part."""
    _, v = np.linalg.eigh((m - adj(m))/2j)
    phase = np.angle(np.einsum("...ji,...jk,...ki->...i", v.conj(), m, v))
    assert np.abs(phase).max() < np.pi/2
    x = (v*(1j*phase)[..., None, :])@adj(v)
    np.testing.assert_allclose(exp_ah(x), m, rtol=0, atol=1e-12)
    return x


class Lattice:
    def __init__(self, n):
        self.n, self.sites = n, n**3
        grid = np.arange(n**3).reshape(n, n, n)
        self.up = np.array([np.roll(grid, -1, axis=i).ravel() for i in range(3)])
        k = np.meshgrid(*3*[2*np.pi*np.fft.fftfreq(n)], indexing="ij")
        self.grad = np.array([np.exp(1j*ki) - 1 for ki in k])
        self.lap = (abs(self.grad)**2).sum(0)

    def perp(self, f):
        """Remove the gradient part of a bond field f[i, x, c]; the constant part stays."""
        g = np.fft.fftn(f.reshape(3, *3*[self.n], 8), axes=(1, 2, 3))
        lap = np.where(self.lap > 0, self.lap, np.inf)[..., None]
        scalar = np.einsum("ixyz,ixyzc->xyzc", self.grad.conj(), g)/lap
        longitudinal = np.fft.ifftn(self.grad[..., None]*scalar, axes=(1, 2, 3)).real
        return f - longitudinal.reshape(f.shape)


def bonds(lat, v, a, b):
    return [(v@b[i]@adj(v[lat.up[i]]), adj(a[i])) for i in range(3)]


def energy_gradient(lat, v, a, b, s):
    """S(V) from the loop phases (no cancellation near 1) and its gradient in phi."""
    e, g = 0., np.zeros((lat.sites, 8))
    for i, (u, q) in enumerate(bonds(lat, v, a, b)):
        e += (2*np.sin(np.angle(np.linalg.eigvals(u@q))/2)**2).sum()/s**2
        g += components(u@q)/s
        g[lat.up[i]] -= components(q@u)/s
    return e, g.ravel()


def hessian(lat, v, a, b, s):
    """Second derivative in the coordinates V_x -> exp(s phi_x) V_x."""
    h = np.zeros((lat.sites, 8, lat.sites, 8))
    x = np.arange(lat.sites)
    for i, (u, q) in enumerate(bonds(lat, v, a, b)):
        y = lat.up[i]
        h[x, :, x, :] -= np.einsum("cdij,bji->bcd", SYM, u@q).real
        h[y, :, y, :] -= np.einsum("cdij,bji->bcd", SYM, q@u).real
        mixed = np.einsum("cij,bjk,dkl,bli->bcd", GEN, u, GEN, q).real
        h[x, :, y, :] += mixed
        h[y, :, x, :] += mixed.swapaxes(1, 2)
    return h.reshape(8*lat.sites, -1)


def move(v, step, s):
    return exp_ah(alg(s*step.reshape(-1, 8)))@v


def minimize(lat, a, b, s):
    """Saddle-free Newton steps with backtracking from V = 1, to |grad| < 1e-10 max(|g0|, 1)."""
    v = np.tile(np.eye(3, dtype=complex), (lat.sites, 1, 1))
    tol = 1e-10*max(np.linalg.norm(energy_gradient(lat, v, a, b, s)[1]), 1)
    for _ in range(300):
        e, g = energy_gradient(lat, v, a, b, s)
        if np.linalg.norm(g) < tol:
            return v
        w, vec = np.linalg.eigh(hessian(lat, v, a, b, s))
        step = -vec@((vec.T@g)/np.maximum(abs(w), 1e-12))
        step *= min(1, .3/(s*np.linalg.norm(step.reshape(-1, 8), axis=1).max()))
        rate = 1.
        while (np.linalg.norm(g) > 1e4*tol and rate > 1e-8 and e + 1e-4*rate*(g@step)
               < energy_gradient(lat, move(v, rate*step, s), a, b, s)[0]):
            rate /= 2
        v = move(v, rate*step, s)
    raise AssertionError("Newton iteration did not converge")


def stiffness(f, g):
    """sum over bonds of <[T_c, f], [T_c', g]>, symmetrized in c, c'."""
    m = np.einsum("cek,dfk,ef->cd", STRUCT, STRUCT, np.einsum("ixe,ixf->ef", f, g))
    return (m + m.T)/2


def check_zero_background(lat, rng):
    x = alg(rng.standard_normal(8))
    series = sum(np.linalg.matrix_power(x, k)/np.prod(np.arange(1., k+1)) for k in range(40))
    np.testing.assert_allclose(exp_ah(x), series, rtol=0, atol=1e-12)
    np.testing.assert_allclose(log_su(exp_ah(.3*x)), .3*x, rtol=0, atol=1e-12)
    one = np.tile(np.eye(3, dtype=complex), (3, lat.sites, 1, 1))
    shift = np.eye(lat.sites)[lat.up]
    lap = 6*np.eye(lat.sites) - (shift + shift.swapaxes(1, 2)).sum(0)
    h = hessian(lat, one[0], one, one, .02)
    np.testing.assert_allclose(h, np.kron(lap, np.eye(8)), rtol=0, atol=1e-10)


def soft_modes(lat, a, b, s):
    top, bottom = exp_ah(alg(s*a)), exp_ah(alg(s*b))
    v = minimize(lat, top, bottom, s)
    h = hessian(lat, v, top, bottom, s)
    assert np.abs(h - h.T).max() < 1e-12
    u, t = np.random.default_rng(SEED + 1).standard_normal(8*lat.sites), 1e-4
    fd = (energy_gradient(lat, move(v, t*u, s), top, bottom, s)[1]
          - energy_gradient(lat, move(v, -t*u, s), top, bottom, s)[1])/(2*t)
    assert np.linalg.norm(fd - h@u) < 1e-9*np.linalg.norm(h@u)
    w, vec = np.linalg.eigh(h)
    assert w[0] > 0 and abs(w[8]/(4*np.sin(np.pi/lat.n)**2) - 1) < .1
    # Schur complement onto the constant modes P: Heff = (P^T H^-1 P)^-1.
    p = np.kron(np.ones((lat.sites, 1)), np.eye(8))/np.sqrt(lat.sites)
    inverse = p.T@(vec@((vec.T@p)/w[:, None]))
    heff = np.linalg.inv((inverse + inverse.T)/2)
    # Top field in the frame of the minimizer: exp(s b') = Vbar_x B Vbar_(x+i)^dag.
    moved = components(log_su(v@bottom@adj(v[lat.up])))/s
    mean = lat.perp((a + moved)/2)
    candidates = (stiffness(lat.perp(a), lat.perp(moved)), stiffness(mean, mean),
                  stiffness(a, moved))
    errors = [np.linalg.norm(s**2/lat.sites*k - heff)/np.linalg.norm(heff) for k in candidates]
    return w[:8]/s**2, errors


def main():
    n = 4
    lat = Lattice(n)
    check_zero_background(lat, np.random.default_rng(SEED))
    rng = np.random.default_rng(SEED + n)
    a = rng.standard_normal((3, lat.sites, 8))
    e = lat.perp(rng.standard_normal((3, lat.sites, 8)))
    e *= np.linalg.norm(a)/np.linalg.norm(e)
    assert np.abs(sum(e[i] - e[i][np.argsort(lat.up[i])] for i in range(3))).max() < 1e-12
    # (name, bottom field, K1 error / s bound, whether K2 must fail)
    cases = [("(i) b=a", a, .3, False), ("(ii) b=a+e", a + e, .4, True),
             ("(iii) b indep", rng.standard_normal((3, lat.sites, 8)), 1.3, True)]
    k1_errors = {}
    for s in (.02, .04):
        for name, b, slope, k2_fails in cases:
            soft, (k1, k2, k3) = soft_modes(lat, a, b, s)
            print(f"N={n} s={s:.2f} {name:14s} soft/s^2 {soft.min():6.3f}..{soft.max():6.3f}  "
                  f"K1 {k1:.2e}  K2 {k2:.2e}  K3 {k3:.2e}")
            assert k1 < slope*s and k3 > .3 and (k2 > .2 or not k2_fails)
            k1_errors.setdefault(name, []).append(k1)
    ratios = [err[1]/err[0] for err in k1_errors.values()]
    assert all(1.5 < r < 3 for r in ratios)
    print(f"Laplacian identity, positive Hessians, ninth eigenvalue, K1 error ratios "
          f"{', '.join(f'{r:.2f}' for r in ratios)} from s=0.02 to 0.04, K2/K3 misses pass")


if __name__ == "__main__":
    main()
