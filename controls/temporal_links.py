"""Finite matrix checks of the temporal-pair witness for SU(3)."""

import numpy as np
from wilson import adj, basis


def special_unitary(rng):
    q, _ = np.linalg.qr(rng.normal(size=(3, 3)) + 1j*rng.normal(size=(3, 3)))
    q[:, 0] /= np.linalg.det(q)
    return q


def covariance_spaces(generators):
    """The even quadratic image of real Lie directions spans the Hermitian part."""
    herm = np.concatenate((1j*generators, np.eye(3)[None, :, :] / np.sqrt(3)))
    products = [a @ b + b @ a for a in generators for b in generators]
    pairs = np.einsum("aij,bij->ab", herm.conj(), products).real
    assert np.linalg.matrix_rank(pairs) == 9
    # In the scalar case the traceless projection is absent.
    print("Quadratic product image rank", np.linalg.matrix_rank(pairs))


def projected_norm(generators):
    """Compare every variation to the bound by taking a least singular value."""
    rng = np.random.default_rng(20261213)
    for trial in range(10):
        x, y, v, w = [np.eye(3) if not trial else special_unitary(rng) for _ in range(4)]
        product = x @ w @ generators @ adj(y)
        tangents = np.concatenate((adj(v) @ (generators[:, None] @ product),
                                   -adj(v) @ (product @ generators[:, None])))
        reduced = np.einsum("aij,bkij->bak", generators.conj(), tangents).reshape(16, -1)
        gram = (reduced @ adj(reduced)).real
        eigenvalues = np.linalg.eigvalsh(gram)
        assert eigenvalues.min() >= 5/3 - 1e-12
        if not trial:
            # Looking only at the two linear terms misses the other eight directions.
            assert np.linalg.matrix_rank(reduced.real, tol=1e-12) == 8
            np.testing.assert_allclose(eigenvalues, [5/3]*8 + [3]*8, atol=1e-13)
        print(f"mixed map {trial:2d}   least squared norm {eigenvalues.min():.9f}")


def adjoint_pair(generators):
    """A pair without a common commuting Lie direction."""
    theta = np.array([-.7, .1, .6])
    u = np.diag(np.exp(1j*theta))
    v = np.roll(np.eye(3), 1, axis=1)
    rot = np.concatenate([g @ generators @ adj(g) - generators for g in (u, v)], axis=1)
    flat = rot.reshape(8, -1)
    values = np.linalg.eigvalsh((flat @ adj(flat)).real)
    assert values.min() > 0.1
    print(f"two plaquette rotations   least squared norm {values.min():.9f}")


def four_link_test(generators):
    """Complex matrix units suffice, since each argument can also be multiplied by i."""
    units = np.eye(9).reshape(9, 3, 3)
    a = units[:, None] @ units
    c = adj(units)[:, None] @ adj(units)
    # Cycle the trace to the inserted tangent in each of the three slots.
    x = a[:, :, None, None] @ c
    y = units[None, :, None, None] @ c @ units[:, None, None, None]
    z = -adj(units)[None, None, None, :] @ a[:, :, None, None] @ adj(units)[None, None, :, None]
    coeff = np.einsum("aij,b...ji->ba...", generators, np.stack((x, y, z))).reshape(24, -1)
    np.testing.assert_allclose(coeff @ adj(coeff), 27*np.eye(24), atol=1e-12)
    h = 1j*np.diag([1., 1., -2.])
    assert np.trace(h @ h @ h).imag == 6
    print("spatial plaquette mixed coefficient rank 24, imaginary cubic trace 6")


if __name__ == "__main__":
    base = basis()
    covariance_spaces(base)
    projected_norm(base)
    adjoint_pair(base)
    four_link_test(base)
