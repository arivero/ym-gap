"""Limiting weight of one matched shear on its spatial directions. Checks of notes/shear-weight.md.

Run: OPENBLAS_NUM_THREADS=2 python3 controls/shear_weight.py      (NumPy, two seconds)

One colour of the Gaussian limit on the periodic lattice L^4 in real space: link field a with covariance Delta^{-1} on the curls.
S = b F13 F23 + c E[F14 F24 | spatial links].  The gradient over the spatial links is built from the conditional mean by linear
regression and compared with the Fourier formulas of the note, evaluated on the same lattice.
"""
import sys
import numpy as np

L = int(sys.argv[1]) if len(sys.argv) > 1 else 4
sites = np.array(np.unravel_index(np.arange(L ** 4), (L,) * 4)).T
index = lambda x: int(np.ravel_multi_index(np.array(x) % L, (L,) * 4))
unit = np.eye(4, dtype=int)
link = lambda x, m: index(x) + m * L ** 4                                   # direction m = 0..3, 3 is time
n = 4 * L ** 4


def curl(x, i, j):
    """row of (d a)_ij(x) = a_j(x+i) - a_j(x) - a_i(x+j) + a_i(x)"""
    row = np.zeros(n)
    for y, m, s in ((x + unit[i], j, 1), (x, j, -1), (x + unit[j], i, -1), (x, i, 1)):
        row[link(y, m)] += s
    return row


K = np.zeros((n, n))                                                        # d* d, the action of the Gaussian field
for x in sites:
    for i in range(4):
        for j in range(i + 1, 4):
            r = np.flatnonzero(c := curl(x, i, j))
            K[np.ix_(r, r)] += np.outer(c[r], c[r])
w, V = np.linalg.eigh(K)
keep = w > 1e-9
cov = (V[:, keep] / w[keep]) @ V[:, keep].T                                 # propagator on the curls (transverse gauge)
o = np.zeros(4, int)
F = {(i, j): curl(o, i, j) for i in range(4) for j in range(4) if i != j}
space = np.arange(3 * L ** 4)                                               # spatial links of all slices
# conditional mean of the electric curls given the gauge invariant spatial data (all spatial curls and time differences up to gauge):
# regress on the spatial links after projecting out spatial gradients slice by slice
D = np.zeros((3 * L ** 4, L ** 4))
for x in sites:
    for m in range(3):
        D[link(x, m), index(x + unit[m])] += 1
        D[link(x, m), index(x)] -= 1
U, s, _ = np.linalg.svd(D, full_matrices=False)
U = U[:, s > 1e-9]
Q = np.eye(3 * L ** 4) - U @ U.T                                            # transverse projector on the spatial links
Css = Q @ cov[np.ix_(space, space)] @ Q
E = np.array([F[0, 3], F[1, 3]])
Ces = E @ cov[:, space] @ Q
reg = Ces @ np.linalg.pinv(Css, rcond=1e-10, hermitian=True)                # E[E_j | spatial] = reg_j . (Q a)
A, B = F[0, 2][space], F[1, 2][space]                                       # magnetic F13, F23 as rows on the spatial links
# gradient of b F13 F23 + c m1 m2 (the conditional covariance of E1, E2 is constant):  b (A F23 + B F13) + c (reg1 m2 + reg2 m1)
aa = lambda u, v: u @ Css @ v                                               # covariance of two linear functions of the spatial links
colours = 8
nMM = aa(B, B) * A @ A + aa(A, A) * B @ B + 2 * aa(A, B) * A @ B
nEE = aa(reg[1], reg[1]) * reg[0] @ reg[0] + aa(reg[0], reg[0]) * reg[1] @ reg[1] + 2 * aa(reg[0], reg[1]) * reg[0] @ reg[1]
nME = (aa(B, reg[1]) * A @ reg[0] + aa(B, reg[0]) * A @ reg[1] + aa(A, reg[1]) * B @ reg[0] + aa(A, reg[0]) * B @ reg[1])
real = colours * np.array([nMM, 2 * nME, nEE])
# Fourier side on the same lattice; at zero spatial frequency the projectors are the identity
k = 2 * np.pi * sites / L
p = np.exp(1j * k) - 1
Lam, sp = (abs(p) ** 2).sum(1), (abs(p[:, :3]) ** 2).sum(1)
ok = Lam > 1e-12
inv, inv3 = np.where(ok, 1 / np.where(ok, Lam, 1), 0), np.where(sp > 1e-12, 1 / np.where(sp > 1e-12, sp, 1), 0)
mean = lambda f: f.sum().real / L ** 4
u = 1 - np.cos(k)
kap, kap3 = mean(u[:, 0] * u[:, 1] * inv), mean(u[:, 0] * u[:, 1] * inv3)
EF = colours * mean(2 * (u[:, 0] + u[:, 1]) * inv)                          # E|F|^2, tends to 4
T = lambda i, j: (i == j) - p[:, i] * p[:, j].conj() * inv3                 # spatial transverse projector
time = abs(p[:, 3]) ** 2
M = {(i, j): colours * mean(time * T(i, j) * inv) for i in (0, 1) for j in (0, 1)}      # E<m_i, m_j>
electric = mean(time * (M[1, 1] * T(0, 0) + M[0, 0] * T(1, 1) + 2 * M[0, 1] * T(0, 1)))
note = np.array([8 * EF + 16 * kap, 32 * kap, electric])
print("L = %d: kappa = %.5f (at most 1/8), kappa_3 = %.5f (at most 1/6), E|F|^2 = %.4f, E|m|^2 = %.4f" % (L, kap, kap3, EF, M[0, 0]))
print("real space: magnetic %.6f, twice cross %.6f, electric %.6f" % tuple(real))
print("Fourier   : magnetic %.6f, twice cross %.6f, electric %.6f" % tuple(note))
assert np.allclose(real, note, atol=1e-8)
# infinite lattice: midpoint sums, extrapolated
def constants(m):
    t = 2 * np.pi * (np.arange(m) + .5) / m
    c = 1 - np.cos(t)
    three = c[:, None, None] + c[None, :, None] + c[None, None, :]
    k3 = (c[:, None, None] * c[None, :, None] / (2 * three)).mean()
    k4 = np.mean([(c[:, None, None] * c[None, :, None] / (2 * (three + x))).mean() for x in c])
    return np.array([k4, k3])
x, y = constants(24), constants(48)
kap, kap3 = y + (y - x) / 15                                                 # error of order m^-4
N = lambda b, c: (32 + 16 * kap) * b * b + 32 * kap * b * c + (32 / 9 + 32 * kap3 * (kap3 - kap)) * c * c
print("infinite lattice: kappa = %.6f, kappa_3 = %.6f, N(1,1) = %.4f, N(1,0) = %.4f, N(0,1) = %.4f, least N on b^2+c^2=1: %.4f"
      % (kap, kap3, N(1, 1), N(1, 0), N(0, 1), min(N(np.cos(t), np.sin(t)) for t in np.linspace(0, np.pi, 2001))))
assert kap < 1 / 8 and kap < kap3 < 1 / 6 and min(N(np.cos(t), np.sin(t)) for t in np.linspace(0, np.pi, 2001)) > 14 / 9
# the limiting weight W of (3), its integral, the inverse moments and the coefficient at low x, for b = c = 1
def moments(m):
    t = 2 * np.pi * (np.arange(m) + .5) / m
    c, si = 1 - np.cos(t), np.sin(t)
    a1, a2, a3 = (2 * c.reshape(shape) for shape in ((m, 1, 1), (1, m, 1), (1, 1, m)))
    re12 = c.reshape(m, 1, 1) * c.reshape(1, m, 1) + si.reshape(m, 1, 1) * si.reshape(1, m, 1)
    three = a1 + a2 + a3
    out = np.zeros(3)
    for x4, s4 in zip(c, si):
        re34 = a3 / 2 * x4 + si.reshape(1, 1, m) * s4
        W = 4 * a1 + 4 * a2 + 8 * a3 + 16 * kap * re12 + 32 * kap * re34 + 2 * x4 * (4 / 3 * (2 - (a1 + a2) / three) + 16 * (kap3 - kap) * re12 / three)
        lam = three + 2 * x4
        out += [W.mean(), (W / lam).mean(), (W / lam ** 2).mean()]
    return out / m
A, B = moments(16), moments(32)
assert abs(B[0] - N(1, 1)) < 1e-3
first, second = B[1] / N(1, 1), (B[2] + (B[2] - A[2]) / 3) / N(1, 1)          # second moment: error of order m^-2
print("matched shear: integral of W = %.4f, first inverse moment %.5f (plaquette 0.125), second %.5f (plaquette c4/8 = 0.01937)" % (B[0], first, second))
rng = np.random.default_rng(9)
q = rng.normal(size=(400000, 4))
q *= .02 / np.linalg.norm(q, axis=1)[:, None]
e = np.exp(1j * q) - 1
a = abs(e) ** 2
W = 4 * a[:, 0] + 4 * a[:, 1] + 8 * a[:, 2] + (16 * kap * e[:, 0] * e[:, 1].conj() + 32 * kap * e[:, 2] * e[:, 3].conj()).real
W += a[:, 3] * (4 / 3 * (2 - (a[:, 0] + a[:, 1]) / a[:, :3].sum(1)) + 16 * (kap3 - kap) * (e[:, 0] * e[:, 1].conj()).real / a[:, :3].sum(1))
print("low x: W / Lambda averaged over directions %.4f (40/9 = 4.4444), relative to a plaquette %.4f" % (W.mean() / a.sum(1).mean(), 40 / 9 / N(1, 1) * 8))
assert abs(W.mean() / a.sum(1).mean() - 40 / 9) < .03
print("all assertions hold")
