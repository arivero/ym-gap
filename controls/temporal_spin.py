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


def curvature(n):
    # Integrate k4 and partition [0,pi]^3 by the maximum coordinate.
    # The Jacobian u^2 regularizes the corner singularity.
    pts, weights = np.polynomial.legendre.leggauss(n)
    u = np.pi/2*(1+pts[:, None, None])
    v = (1+pts[None, :, None])/2
    w = (1+pts[None, None, :])/2
    x = 4*(np.sin(u/2)**2 + np.sin(u*v/2)**2 + np.sin(u*w/2)**2)
    def avg(a):
        return 3*np.einsum("i,j,k,ijk->", weights, weights, weights, a*u**2)/(8*np.pi**2)
    base = 1/np.sqrt(x*(x+4))
    c4 = avg(base)
    magnetic = avg(base + .5*((x+2)*base-1))
    # The first term is the same-time covariance, the second the
    # neighboring layer after integrating the temporal cosine.
    return c4, magnetic


def chart_check():
    """Test the electric subtraction against exact exponential-chart derivatives."""
    rng = np.random.default_rng(4113)
    gen = basis()

    def lie():
        return np.einsum("a,aij->ij", rng.normal(size=8), gen)

    def chord(a):
        x = (a-adj(a))/2
        return x-np.trace(x)*np.eye(3)/3

    def jet(x, u):
        # Coefficients of exp(x+t*u) through t^2, noncommutative products.
        identity = np.eye(3, dtype=complex)
        p = identity
        q = r = np.zeros_like(p)
        value = p
        first = second = np.zeros_like(p)
        for n in range(1, 25):
            p, q, r = p@x/n, (p@u+q@x)/n, (q@u+r@x)/n
            value, first, second = value+p, first+q, second+2*r
        return value, first, second

    def dot(u, v):
        return np.vdot(u, v).real

    for _ in range(12):
        x, y, a, b, q, d = (lie() for _ in range(6))
        def error(s):
            u, v = q, q+s*d
            A, B = jet(s*a, u)[0], jet(s*b, u)[0]
            left, left1, left2 = jet(s*x, u)
            right, right1, right2 = jet(s*y, v)
            W = A @ right @ adj(B) @ adj(left)
            second = -np.trace(A @ (right2 @ adj(B) @ adj(left)
                                     +2*right1 @ adj(B) @ adj(left1)
                                     +right @ adj(B) @ adj(left2))).real/s**2
            E, E0 = chord(W)/s, chord(A @ adj(B))/s
            mid = jet(-chord(W)/2, u)[0] @ A
            diff = (mid @ right1 @ adj(right) @ adj(mid) - left1 @ adj(left))/s
            current, ref = E@u-u@E, E0@u-u@E0
            predicted = dot(diff, diff)-dot(current, current)/12-dot(current, ref)/6
            return second-predicted
        # Remove the term linear in s to check the leading finite constant.
        h = .0003
        e1, e2 = error(h)+error(-h), error(h/2)+error(-h/2)
        assert abs(4*e2-e1) < 2e-6
    print("Temporal spin chart and mixed electric subtraction pass")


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
    c4, magnetic = curvature(42)
    assert abs(c4-curvature(28)[0]) < 5e-14
    assert abs(c4-0.15493339023106) < 1e-13
    assert abs(magnetic-(2*c4-1/8)) < 5e-14
    assert abs(3-9/4+6*magnetic-12*c4) < 5e-13
    print(f"midpoint magnetic contribution {6*magnetic:.10f}, curvature {12*c4:.10f}")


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

    def bracket(u, v):
        return u @ v - v @ u

    def dot(u, v):
        return np.vdot(u, v).real

    # Check the sign in the midpoint square in the regime where
    # the current difference and the electric chord have equal order.
    for _ in range(10):
        a, b, d = (np.einsum("a,aij->ij", rng.normal(size=8), gen)
                   for _ in range(3))
        lam, vec = np.linalg.eigh(-1j*b)
        errors = []
        for r in (.01, .005, .0025):
            u = a+r*d
            w = (vec*np.exp(1j*r*lam)) @ adj(vec)
            k = (w-adj(w))/2
            k -= np.trace(k)*np.eye(3)/3
            spec, cols = np.linalg.eigh(-1j*k)
            mid = (cols*np.exp(-.5j*spec)) @ adj(cols)
            direct = -np.trace((u @ u+a @ a-2*a @ u) @ w).real
            square = -np.trace((r*d) @ (r*d) @ w).real-dot(r*d, bracket(k, a))
            assert abs(direct-square) < 3e-14
            midpoint = mid @ u @ adj(mid)-a
            errors.append(abs(direct-dot(midpoint, midpoint)+dot(bracket(k, a), bracket(k, a))/4))
        assert errors[-1] < errors[0]/20 + 1e-13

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
    chart_check()
