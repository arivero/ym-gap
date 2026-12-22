"""Checks for notes/gauge-probe.md: brackets of a canonical adjoint mode and of a three-quark octet, and the sum (1) on one U(1) link."""
import numpy as np
from collections import Counter


def annihilators(n):
    low, sign, one = np.array([[0.0, 1.0], [0.0, 0.0]]), np.diag([1.0, -1.0]), np.eye(2)
    out = []
    for k in range(n):
        m = np.array([[1.0]])
        for j in range(n):
            m = np.kron(m, sign if j < k else low if j == k else one)
        out.append(m)
    return out


def bracket(a, b):
    return a @ b + b @ a


# Gell-Mann matrices, normalized to trace 2
G = np.zeros((8, 3, 3), complex)
for b, (i, j) in zip((0, 3, 5), ((0, 1), (0, 2), (1, 2))):
    G[b, i, j] = G[b, j, i] = 1
    G[b + 1, i, j], G[b + 1, j, i] = -1j, 1j
G[7] = np.diag([1, 1, -2]) / np.sqrt(3)
G[2] = np.diag([1, -1, 0])
eps = np.zeros((3, 3, 3))
for i, j, k in ((0, 1, 2), (1, 2, 0), (2, 0, 1)):
    eps[i, j, k], eps[j, i, k] = 1, -1
assert np.allclose(np.einsum("aij,bji->ab", G, G), 2 * np.eye(8))

# canonical adjoint mode: (3) holds for every real direction
modes = annihilators(8)
rng = np.random.default_rng(3)
xi = rng.normal(size=8)
chi = sum(x * m for x, m in zip(xi, modes))
assert np.allclose(chi @ chi, 0) and np.allclose(bracket(chi, chi.T), (xi @ xi) * np.eye(256))
print("canonical adjoint mode: bracket is |xi|^2 times one")

# octet of three quarks: nine modes, 512 states
q = annihilators(9)
for b in (2, 7):
    t = np.einsum("ijl,lk->ijk", eps, G[b])
    op = sum(t[i, j, k] * q[i] @ q[3 + j] @ q[6 + k] for i in range(3) for j in range(3) for k in range(3) if t[i, j, k])
    m = bracket(op, op.conj().T)
    vacuum = m[0, 0].real
    spectrum = np.linalg.eigvalsh(m) / vacuum
    count = Counter(np.round(spectrum, 6))
    assert np.allclose(op @ op, 0) and abs(spectrum.min()) < 1e-12 and spectrum.max() <= 1 + 1e-9
    print("three-quark octet, component %d: eigenvalues / vacuum value and multiplicities" % (b + 1),
          {float(k): v for k, v in sorted(count.items())})

# equation (1) on one U(1) link: E = -i d/dtheta in the charge basis, f = cos(theta) and a random matter-free state
n = 41
charge = np.diag(np.arange(n) - n // 2).astype(float)
f = 0.5 * (np.eye(n, k=1) + np.eye(n, k=-1))
gradient = (np.eye(n, k=1) - np.eye(n, k=-1)) / 2                       # |sin(theta)|^2 = -(this)^2 away from the edges
state = np.exp(-0.05 * np.diag(charge) ** 2) * (1 + 0.3 * rng.normal(size=n))
state[:3] = state[-3:] = 0
left = 0.5 * state @ (f @ (charge ** 2 @ f - f @ charge ** 2) - (charge ** 2 @ f - f @ charge ** 2) @ f) @ state
right = state @ (gradient.T @ gradient) @ state
assert np.isclose(left, right)
print("sum rule on one link: %.6f = %.6f" % (left, right))
