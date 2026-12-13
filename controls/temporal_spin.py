"""Independent Wilson spin checks in the Frobenius metric, no gauge ensemble."""
from itertools import product

import numpy as np

from temporal_links import special_unitary
from wilson import adj, basis


def c3_integral(n):
    # Integrate k3, split the square into two triangles, remove the
    # zero-frequency singularity by k1=u and k2=uv. Gauss nodes are interior.
    points, weights = np.polynomial.legendre.leggauss(n)
    u = np.pi/2*(1 + points[:, None])
    v = (1 + points[None, :])/2
    x = 4*(np.sin(u/2)**2 + np.sin(u*v/2)**2)
    return (weights @ (u / np.sqrt(x*(x+4))) @ weights)/(2*np.pi)


def magnetic_integral(n):
    # Integrate out the time frequency analytically.
    points, weights = np.polynomial.legendre.leggauss(n)
    x = 4*np.sin(np.pi/4*(1+points))**2
    k = x[:, None, None]
    l = x[None, :, None]
    a = 2+k+l+x[None, None, :]
    inv = (a/np.sqrt((a-2)*(a+2))-1)/2
    return np.einsum("i,j,k,ijk->", weights, weights, weights, k**4*(k+l)*inv)/8


def magnetic_fourier(n):
    # Direct lattice projection including the time dependence.
    angles = 2*np.pi*np.arange(n)/n
    x = 4*np.sin(angles/2)**2
    k = x[:, None, None]
    l = x[None, :, None]
    numer = k**4*(k+l)
    denom = k+l+x[None, None, :]
    total = 0
    for v, c in zip(x, np.cos(angles)):
        d = denom+v
        d[0, 0, 0] = 1.0
        total += c*np.mean(numer/d)/n
    return total


def check_constants():
    c3 = c3_integral(80)
    assert abs(c3-c3_integral(48)) < 4e-14
    assert abs(c3-.252731009858663) < 2e-14
    c = magnetic_integral(48)
    assert c > 10/196
    assert abs(c-magnetic_fourier(40)) < 1e-10
    print(f"return integral {c3:.12f}, coefficient in beta units {144*c3:.10f}")
    print(f"adjacent magnetic fourth-difference overlap {c:.10f}")


def check_force():
    rng = np.random.default_rng(20261213)
    gen = basis()
    colors = np.arange(8)
    comm = gen[:, None] @ gen[None] - gen[None] @ gen[:, None]
    ad = np.einsum("aij,bcij->bac", gen.conj(), comm).real
    np.testing.assert_allclose(np.sum(ad @ ad, axis=0), -6*np.eye(8), atol=1e-13)
    np.testing.assert_allclose(np.einsum("aij,amj->im", ad, ad), 6*np.eye(8), atol=1e-13)

    def rotation(u):
        return np.einsum("aij,bij->ab", gen.conj(), u @ gen @ adj(u)).real

    def exp_color(j, h):
        values, u = np.linalg.eigh(-1j*gen[j])
        return (u*np.exp(1j*h*values)) @ adj(u)

    points = list(product(range(2), repeat=3))
    size = 8*8*len(points)
    links = [(j, j ^ (1 << axis), special_unitary(rng), special_unitary(rng))
             for j in range(len(points)) for axis in range(3)]
    spins = np.array([special_unitary(rng) for _ in points])
    rot = np.array([rotation(v) for v in spins])
    mat = np.zeros((size, size))
    grad = np.zeros((len(points), 8))
    correction = np.zeros_like(rot)
    s = .17

    def action(v):
        return -sum(np.trace(a @ v[j] @ adj(b) @ adj(v[i])).real
                    for i, j, a, b in links)/s**2

    for i, j, a, b in links:
        for x, y, u, v in ((i, j, a, b), (j, i, adj(a), adj(b))):
            patch = slice(x*64, (x+1)*64)
            other = slice(y*64, (y+1)*64)
            mat[patch, patch] += np.eye(64)
            mat[patch, other] -= np.kron(rotation(u), rotation(v))
            w = u @ spins[y] @ adj(v) @ adj(spins[x])
            coeff = np.einsum("aij,ij->a", gen.conj(), w).real
            grad[x] -= coeff/s**2
            correction[x] += np.eye(8)-rotation(w)+np.einsum("a,aij->ij", coeff, ad)

    for x, a in product(range(len(points)), colors):
        def shifted(h):
            values = spins.copy()
            values[x] = exp_color(a, h) @ values[x]
            return action(values)
        numeric = (shifted(1e-5)-shifted(-1e-5))/2e-5
        assert abs(numeric-grad[x, a]) < 3e-8
    # Weighted divergence on L_a R gives -sum L_a^2 R as the trace term.
    div = s**2 * (6*rot + np.einsum("xa,aij,xjk->xik", grad, ad, rot))
    forcing = div + (correction-6*s**2*np.eye(8)) @ rot
    np.testing.assert_allclose(mat @ rot.ravel(), forcing.ravel(), atol=3e-14)
    inverse = np.linalg.inv(mat+.2*np.eye(size))
    row = inverse[:64]
    cost = sum(np.linalg.norm(row[:, 64*i:64*(i+1)] -
                              row[:, 64*j:64*(j+1)] @
                              np.kron(rotation(a), rotation(b)).T)**2
               for i, j, a, b in links)
    assert abs(cost-np.trace(row @ mat @ row.T)) < 5e-13
    print("Noncommuting spin force, Casimir, transported row energy pass")


if __name__ == "__main__":
    check_constants()
    check_force()
