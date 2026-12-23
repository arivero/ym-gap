"""Checks for notes/clock-and-gap.md (issue 8). Run: OPENBLAS_NUM_THREADS=1 python3 controls/clock_and_gap.py

A  shell identity with a numerically differentiated covariance, SU(3), metric -tr/3
B  exact second-order Ward identity on a non-abelian Wilson line (sign of the cubic term)
C  second-order kernel of the Yang-Mills gradient flow equals the minimizer
D  Gaussian chain: loss, both responses, band redraws
E  normalized block spin of the O(N) model: Jacobian growth (N-2)/(N-1) W
F  exponent arithmetic against the cited one-loop coefficients
"""
from fractions import Fraction
from math import pi
import numpy as np

rng = np.random.default_rng(8)


# ---------------------------------------------------------------- su(3) data
def gell_mann():
    l = np.zeros((8, 3, 3), dtype=complex)
    l[0][0, 1] = l[0][1, 0] = 1
    l[1][0, 1] = -1j; l[1][1, 0] = 1j
    l[2][0, 0] = 1; l[2][1, 1] = -1
    l[3][0, 2] = l[3][2, 0] = 1
    l[4][0, 2] = -1j; l[4][2, 0] = 1j
    l[5][1, 2] = l[5][2, 1] = 1
    l[6][1, 2] = -1j; l[6][2, 1] = 1j
    l[7] = np.diag([1, 1, -2]) / np.sqrt(3)
    return l


E = 1j * np.sqrt(1.5) * gell_mann()          # orthonormal for <X,Y> = -tr(XY)/3


def pair(x, y):
    return (-np.trace(x @ y) / 3).real


def comps(x):
    return np.array([pair(x, e) for e in E])


F = np.array([[comps(E[a] @ E[b] - E[b] @ E[a]) for b in range(8)] for a in range(8)])  # [e_a,e_b] = F[a,b,c] e_c
AD = np.transpose(F, (0, 2, 1))              # (ad_a)[c,b] = F[a,b,c]
CA = -sum(AD[a] @ AD[a] for a in range(8))
assert np.allclose(CA, 18 * np.eye(8))
B0 = 11 * 18 / (24 * pi**2)                  # = 33/(4 pi^2)


def kmats(h):
    """K_mu = -i ad_{h_mu}, h of shape (4, 8)."""
    return -1j * np.einsum("ma,acb->mcb", h, AD)


# ---------------------------------------------------------------- A
def cov(k):
    r2 = k @ k
    return (np.eye(4) - np.outer(k, k) / r2) / r2


def shell_cost(k, K, xcoef, noise):
    r = np.linalg.norm(k); n = k / r
    P0 = np.eye(4) - np.outer(n, n)
    P = np.kron(P0, np.eye(8))
    Kn = np.einsum("m,mab->ab", n, K)
    krow = np.hstack(list(K))                                  # 8 x 32
    nK = np.kron(n[:, None], np.eye(8)) @ krow                 # 32 x 32
    qbp = nK @ P / r
    KnP = np.kron(P0, Kn)
    Y = rng.normal(size=(32, 32)) + 1j * rng.normal(size=(32, 32))
    X = -xcoef * KnP / r + noise * P @ (Y + Y.conj().T) @ P
    B = qbp + qbp.conj().T + X
    C = np.kron(cov(k), np.eye(8))
    eps = 1e-5
    Cdot = np.zeros((32, 32), dtype=complex)
    for nu in range(4):
        dk = np.zeros(4); dk[nu] = eps
        Cdot += np.kron((cov(k + dk) - cov(k - dk)) / (2 * eps), K[nu])
    lhs = np.trace(B @ C @ B - B @ Cdot)
    rhs = (np.linalg.norm(X + KnP / r)**2 / r**2
           + (3 * np.linalg.norm(krow @ P)**2 - np.linalg.norm(KnP)**2) / r**4)
    cross = -np.trace(B @ Cdot).real
    square = np.trace(B @ C @ B).real
    return lhs, rhs, square * r**4, cross * r**4


def part_a():
    h = rng.normal(size=(4, 8)); h /= np.linalg.norm(h)
    K = kmats(h)
    worst = 0.0
    for _ in range(5):
        k = rng.normal(size=4)
        lhs, rhs, _, _ = shell_cost(k, K, rng.normal(), 0.3)
        worst = max(worst, abs(lhs - rhs) / abs(rhs))
    print(f"A  pointwise identity, random transverse block: max relative error {worst:.1e}")
    frame = np.linalg.qr(rng.normal(size=(4, 4)))[0].T        # exact angular mean of quadratics
    for x, expect in ((0.0, Fraction(27, 44)), (1.0, Fraction(9, 22)), (-1.0, Fraction(27, 22))):
        vals = [shell_cost(1.3 * n, K, x, 0.0) for n in frame]
        tot = np.mean([v[0].real for v in vals]) * 1.3**4
        sq = np.mean([v[2] for v in vals]); cr = np.mean([v[3] for v in vals])
        ratio = tot / (8 * pi**2) / B0
        assert abs(ratio - float(expect)) < 1e-7
        print(f"A  X = {-x:+.0f} K_n P/r: square {sq:7.3f}  cross {cr:7.3f}  total/b0 = {ratio:.6f} = {expect}")


# ---------------------------------------------------------------- B
def expm_ah(x):
    w, v = np.linalg.eigh(-1j * x)
    return (v * np.exp(1j * w)) @ v.conj().T


def logm_u(u):
    w, v = np.linalg.eig(u)
    x = (v * (1j * np.angle(w))) @ np.linalg.inv(v)
    return (x - x.conj().T) / 2


def comm(x, y):
    return x @ y - y @ x


def part_b():
    L = 4
    A = [sum(c * e for c, e in zip(0.5 * rng.normal(size=8), E)) for _ in range(L)]
    h = sum(c * e for c, e in zip(rng.normal(size=8), E)); h /= np.sqrt(pair(h, h))

    def s(fields):
        w = np.eye(3, dtype=complex)
        for x in fields:
            w = w @ expm_ah(x)
        return pair(h, logm_u(w))

    TA = [-(j + 0.5) * comm(h, A[j]) for j in range(L)]

    def c3(d):      # (1/2) d_t^2 d_eps s(tA + eps h)
        def g(eps):
            return (s([d * a + eps * h for a in A]) - 2 * s([eps * h for a in A])
                    + s([-d * a + eps * h for a in A])) / (2 * d**2)
        return (g(d) - g(-d)) / (2 * d)

    def c2(d):      # d_t d_u s(tA + u TA)
        def v(t, u):
            return s([t * a + u * b for a, b in zip(A, TA)])
        return (v(d, d) - v(d, -d) - v(-d, d) + v(-d, -d)) / (4 * d**2)

    rich = lambda f, d: (4 * f(d / 2) - f(d)) / 3
    cubic, hess = rich(c3, 0.01), rich(c2, 0.01)
    local = sum(pair(h, comm(a, comm(a, h))) for a in A) / 12
    b1 = sum(A)
    out = L / 12 * pair(h, comm(b1, comm(b1, h)))
    print(f"B  Wilson line, L = {L}: (1/2)S3(A,A,h) = {cubic:+.6f},  -S2(A,T_h A) = {-hess:+.6f}")
    print(f"B  local input term {local:+.6f}, output term {out:+.6f}, residual of the identity "
          f"{cubic + hess + local - out:+.1e}")
    assert abs(cubic + hess + local - out) < 2e-5 * abs(out)


# ---------------------------------------------------------------- C
def cbr(x, y):
    """Complex-bilinear bracket on components."""
    return np.einsum("abc,a,b->c", F, x, y)


def part_c():
    h = rng.normal(size=(4, 8)); h /= np.linalg.norm(h)
    K = kmats(h)
    k = rng.normal(size=4); r = np.linalg.norm(k); n = k / r
    a = rng.normal(size=(4, 8)) + 1j * rng.normal(size=(4, 8))     # mode at +k, both polarizations
    modes = {+1: a, -1: a.conj()}
    P0 = np.eye(4) - np.outer(n, n)
    Z = np.zeros((4, 8), dtype=complex)
    for sgn in (+1, -1):
        q = sgn * k
        aT_m, aL_m = P0 @ modes[-sgn], np.outer(n, n) @ modes[-sgn]
        aT_p = P0 @ modes[sgn]
        for mu in range(4):
            for nu in range(4):
                # transverse-transverse, time integral 1/(2 r^2)
                Z[mu] += cbr(aT_m[nu], -1j * q[mu] * aT_p[nu]) / (2 * r**2)
                # longitudinal at -q against transverse field strength at q, time integral 1/r^2
                Z[mu] += cbr(aL_m[nu], 1j * q[nu] * aT_p[mu]) / r**2
    flow = np.einsum("ma,ma->", h, Z)
    P = np.kron(P0, np.eye(8))
    Kn = np.einsum("m,mab->ab", n, K)
    qbp = np.kron(n[:, None], np.eye(8)) @ np.hstack(list(K)) @ P / r
    H = qbp + qbp.conj().T - np.kron(P0, Kn) / r
    form = a.reshape(32).conj() @ H @ a.reshape(32)
    print(f"C  flow zero mode at second order {flow.real:+.8f} (imag {abs(flow.imag):.0e}),"
          f"  a^dagger H a with H_TT = -K_n P/r: {form.real:+.8f}")
    assert abs(flow - form) < 1e-10


# ---------------------------------------------------------------- D
def chain_k(n, z, mu2):
    s = np.roll(np.eye(n), 1, axis=0)
    return z * ((2 + mu2) * np.eye(n) - s - s.T)


def part_d():
    a, w, hphys, n = 0.05, 1.0, 0.5, 1200
    m = round(hphys / a)
    Eg = np.arccosh(1 + (a * w)**2 / 2) / a
    Kc = chain_k(n, 1.0, (a * w)**2); C = np.linalg.inv(Kc)
    loss = 1 - (C[0, 3 * m] / C[0, 2 * m])**2
    print(f"D  chain a = {a}, omega = {w}, h = {hphys}: loss {loss:.6f}, 1 - exp(-2hE) = {1 - np.exp(-2 * hphys * Eg):.6f}")
    bref = 1.0
    print("D   Z/b     diffusion response  closed form   redraw response   closed form   loss")
    for z in (1.0, 0.1, 0.01, 0.001):
        K1 = chain_k(n, z, (a * w)**2)
        C1 = np.linalg.inv(K1)
        lossz = 1 - (C1[0, 3 * m] / C1[0, 2 * m])**2
        t = bref * pi**2 * a**2 / (8 * hphys**2)
        num = np.linalg.inv(K1 + t * np.eye(n))[0, 0] / C1[0, 0]
        Et = np.arccosh(np.cosh(a * Eg) + t / (2 * z)) / a
        cf = np.sinh(a * Eg) / np.sinh(a * Et)
        # two modes mixed at 45 degrees on each site pair; second mode has stiffness bref, frequency 3
        K2 = chain_k(n, bref, (a * 3.0)**2)
        Dsite = (K1[0, 0] + K2[0, 0]) / 2
        lam = pi**2 * a**2 / (8 * hphys**2)
        rot = np.array([[1, 1], [-1, 1]]) / np.sqrt(2)
        Ks = np.kron(np.diag([1.0, 0.0]), K1) + np.kron(np.diag([0.0, 1.0]), K2)
        U = np.kron(rot, np.eye(n))
        Ksite = U @ Ks @ U.T
        assert np.allclose(np.diag(Ksite), Dsite)
        g = U @ np.eye(2 * n)[:, 0]                         # slice functional of mode 1 in site variables
        Cs = np.linalg.inv(Ksite)
        gen = Ksite / Dsite                                 # redraw generator on coefficients of linear functionals
        resp = g @ Cs @ gen @ np.linalg.solve(gen + lam * np.eye(2 * n), g) / (g @ Cs @ g)
        Eh = np.arccosh(np.cosh(a * Eg) + lam * Dsite / (2 * z)) / a
        cfh = np.sinh(a * Eg) / np.sinh(a * Eh)
        assert abs(num - cf) < 1e-9 and abs(resp - cfh) < 1e-9 and num <= lossz
        print(f"D  {z:6.3f}   {num:.6f}            {cf:.6f}      {resp:.6f}          {cfh:.6f}      {lossz:.6f}")
    xs = np.linspace(1e-3, 40, 40000)
    gapf = 1 - np.exp(-2 * xs) - xs / np.sqrt(xs**2 + pi**2 / 8)
    print(f"D  continuum loss minus response at Z = b, minimum over 0 < h omega < 40: {gapf.min():+.2e} (positive)")
    # band redraws: maximal correlation of two families of kept bands, for two stiffnesses
    a2, hs, per = 0.05, 24, 10                                # h = 24 sites, half width w = 4 sites
    nn = hs * per; w2 = 2.0
    out = []
    for z in (1.0, 1e-3):
        Cb = np.linalg.inv(chain_k(nn, z, (a2 * w2)**2))
        idx = np.arange(nn)
        keepQ = np.where(np.minimum(idx % hs, hs - idx % hs) <= 4)[0]
        keepP = np.where(np.abs(idx % hs - hs // 2) <= 4)[0]
        M = np.linalg.solve(Cb[np.ix_(keepP, keepP)], Cb[np.ix_(keepP, keepQ)]) @ \
            np.linalg.solve(Cb[np.ix_(keepQ, keepQ)], Cb[np.ix_(keepQ, keepP)])
        out.append(np.sqrt(np.max(np.linalg.eigvals(M).real)))
    E2 = np.arccosh(1 + (a2 * w2)**2 / 2) / a2
    hh, ww = hs * a2, 4 * a2
    print(f"D  band cosine: Z = 1: {out[0]:.6f}, Z = 0.001: {out[1]:.6f}, "
          f"cosh(Ew)/cosh(E(h/2-w)) = {np.cosh(E2 * ww) / np.cosh(E2 * (hh / 2 - ww)):.6f}")
    assert abs(out[0] - out[1]) < 1e-8


# ---------------------------------------------------------------- E
def part_e():
    for N in (3, 6):
        Lb = 16
        x, y = np.meshgrid(np.arange(Lb), np.arange(Lb), indexing="ij")
        pi_f = np.zeros((Lb, Lb, N - 1))
        for c in range(N - 1):                               # smooth random transverse field
            for _ in range(6):
                kx, ky = rng.integers(0, 4, size=2)
                pi_f[..., c] += 0.02 * rng.normal() * np.cos(2 * pi * (kx * x + ky * y) / Lb + rng.uniform(0, 6))
        sig = np.concatenate([np.sqrt(1 - (pi_f**2).sum(-1))[..., None], pi_f], axis=-1).reshape(-1, N)
        mean = sig.mean(0); M2 = mean @ mean; S = mean / np.sqrt(M2)
        W = 1 - M2
        # sum over an orthonormal tangent basis at sigma_x of |P_perp(S) u|^2 = N - 2 + (S.sigma_x)^2
        Q = np.mean((N - 2 + (sig @ S)**2) / (N - 1)) / M2
        print(f"E  O({N}) block spin: Q - 1 = {Q - 1:.6e},  (N-2)/(N-1) W = {(N - 2) / (N - 1) * W:.6e}")
        assert abs((Q - 1) / ((N - 2) / (N - 1) * W) - 1) < 5e-2


# ---------------------------------------------------------------- F
def part_f():
    b0, bt = Fraction(11, 3), Fraction(-13, 3)               # units N/(16 pi^2), Baulieu-Zwanziger (6.43), (6.47)
    zt = bt / (2 * b0)
    alpha_min = Fraction(3 * 18, 16) / Fraction(33, 4)       # (3 C_A/16 pi^2) / (33/4 pi^2)
    print(f"F  b_t0/(2 b_0) = {zt};  1 - alpha_min/b_0 = {1 - alpha_min};  diffusion exponent {1 + zt}"
          f" = alpha_min/b_0 = {alpha_min};  Luescher-Schaefer power of g_0: {2 * (1 + zt)}")
    assert 1 - alpha_min == -zt and Fraction(9 * 18, 32) / Fraction(33, 4) == Fraction(27, 44)
    print(f"F  threshold 24 pi^2/33 = {24 * pi**2 / 33:.5f};  b_0 * 7.20 - 6 = {33 / (4 * pi**2) * 7.2 - 6:.7f}")


if __name__ == "__main__":
    part_a(); part_b(); part_c(); part_d(); part_e(); part_f()
    print("all checks passed")
