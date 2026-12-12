"""Check the mixed Wilson Hessian in the time direction. No sampling or gap fit."""
import argparse
import numpy as np


def adj(x):
    return x.swapaxes(-1, -2).conj()


def basis():
    """Anti-Hermitian generators with -tr(X_i X_j) = delta_ij."""
    out = []
    for i, j in [(0, 1), (0, 2), (1, 2)]:
        e = np.zeros((3, 3), dtype=complex)
        e[i, j] = 1 / np.sqrt(2)
        out.extend([e - e.T, 1j * (e + e.T)])
    out.extend([1j * np.diag([1, -1, 0]) / np.sqrt(2),
                1j * np.diag([1, 1, -2]) / np.sqrt(6)])
    x = np.asarray(out)
    np.testing.assert_allclose(-np.einsum("iab,jba->ij", x, x), np.eye(8), atol=1e-14)
    return x


def geometry(side):
    # Link 4*x+mu starts at x. Time is axis 3. Only factor 1 is one slice up.
    sites = np.arange(side**4).reshape((side,) * 4)
    tstep = np.roll(sites, -1, axis=3)
    cells = []
    for mu in range(3):
        step = np.roll(sites, -1, axis=mu)
        cells.append(np.stack([4 * sites + 3, 4 * tstep + mu,
                               4 * step + 3, 4 * sites + mu], axis=-1))
    return np.stack(cells, axis=4).reshape(-1, 4)


def blocks(links, cells, x, xp):
    """Three 8x8 real blocks per temporal plaquette, beta=1."""
    u = xp.asarray(links)[xp.asarray(cells)]
    u[:, 2:] = adj(u[:, 2:]).copy()
    x = xp.asarray(x)
    factors = [u[:, i, None] for i in range(4)]
    # Left variation exp(s X)U becomes -U^* X on an inverse link.
    d = [x @ v if i < 2 else -v @ x for i, v in enumerate(factors)]
    out = []
    for other in (0, 2, 3):
        # Start the cyclic trace at the upper link. Collapse the two arcs
        # before multiplying basis indices, to avoid a 64-fold matrix batch.
        a, b = d[1], d[other]
        j = 2
        while j != other:
            a = a @ factors[j]
            j = (j + 1) % 4
        j = (other + 1) % 4
        while j != 1:
            b = b @ factors[j]
            j = (j + 1) % 4
        trace = a.reshape(-1, 8, 9) @ b.swapaxes(-1, -2).reshape(-1, 8, 9).swapaxes(1, 2)
        out.append(-trace.real / 3)
    result = xp.stack(out, axis=1)
    return result if xp is np else xp.asnumpy(result)


def differences(links, cells, x, h):
    """Independent host mixed difference on actual group paths."""
    vals, vecs = np.linalg.eigh(-1j * x)
    step = (vecs * np.exp(1j * h * vals)[:, None, :]) @ adj(vecs)
    u = links[cells]
    result = np.zeros((len(cells), 3, 8, 8))
    for k, other in enumerate((0, 2, 3)):
        for s, left in [(1, step), (-1, adj(step))]:
            for t, right in [(1, step), (-1, adj(step))]:
                p = [u[:, i, None, None] for i in range(4)]
                p[1] = left[:, None] @ p[1]
                p[other] = right[None, :] @ p[other]
                loop = p[0] @ p[1] @ adj(p[2]) @ adj(p[3])
                action = 1 - np.trace(loop, axis1=-2, axis2=-1).real / 3
                result[:, k] += s * t * action
    return result / (4 * h**2)


def check(side, xp, identity):
    cells, x = geometry(side), basis()
    nlinks = 4 * side**4
    if identity:
        links = np.broadcast_to(np.eye(3, dtype=complex), (nlinks, 3, 3)).copy()
    else:
        rng = np.random.default_rng(20261212)
        z = rng.normal(size=(2, nlinks, 3, 3))
        links, _ = np.linalg.qr(z[0] + 1j * z[1])
        links[:, :, 0] /= np.linalg.det(links)[:, None]
    np.testing.assert_allclose(np.linalg.det(links), 1, atol=1e-13, rtol=0)
    np.testing.assert_allclose(links @ adj(links) - np.eye(3), 0, atol=1e-13)
    hess = blocks(links, cells, x, xp)
    # Cover all three orientations at a regular site and at the periodic seam.
    sample = np.r_[0:3, (len(cells) - 3):len(cells)]
    coarse = differences(links, cells[sample], x, 0.004)
    fine = differences(links, cells[sample], x, 0.002)
    error = np.max(np.abs(hess[sample] - (4 * fine - coarse) / 3))
    if not error < 1e-8:
        raise ArithmeticError(f"mixed finite differences disagree by {error}")
    if xp is not np:
        np.testing.assert_allclose(hess, blocks(links, cells, x, np), atol=1e-13, rtol=0)
    norms = np.linalg.svd(hess, compute_uv=False)[..., 0]
    rows = np.zeros(nlinks)
    np.add.at(rows, cells[:, 1], norms.sum(axis=1))
    np.add.at(rows, cells[:, [0, 2, 3]], norms)
    if not (norms.max() <= 1 / 3 + 1e-12 and rows.max() <= 2 + 1e-12):
        raise ArithmeticError("Wilson mixed derivative or time row bound exceeded")
    if identity:
        np.testing.assert_allclose(rows.reshape(-1, 4)[:, :3], 4 / 3, atol=1e-13)
        np.testing.assert_allclose(rows[3::4], 2, atol=1e-13)
    label = "identity" if identity else "noncommuting"
    print(f"{side}^4 {label}  blocks={norms.size}  max_norm={norms.max():.9f}  "
          f"max_row={rows.max():.9f}  difference_error={error:.3g}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--gpu", action="store_true", help="compare CuPy with NumPy")
    parser.add_argument("--side", type=int, default=4, choices=[4, 6, 8])
    args = parser.parse_args()
    xp = np
    if args.gpu:
        import cupy as xp
        print("GPU", xp.cuda.runtime.getDeviceProperties(0)["name"].decode(),
              "CuPy", xp.__version__, "NumPy", np.__version__)
    for identity in (True, False):
        check(args.side, xp, identity)
