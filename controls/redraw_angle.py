"""Alternating redraws of interlaced time bands for a stationary Gaussian Markov process. Checks of notes/redraw-angle.md. Needs NumPy, about three seconds."""
import numpy as np

rng = np.random.default_rng(10)
N, PERIODS, H = 12, 12, 1.
L = H*PERIODS
t = np.arange(N*PERIODS)*H/N
gap = np.abs(t[:, None]-t[None, :])
gap = np.minimum(gap, L-gap)
inside = (t/H) % 1


def setup(E, w):
    C = np.cosh(E*(L/2-gap))/np.cosh(E*L/2)
    B = np.minimum(inside, 1-inside)*H <= w+1e-9
    A = np.abs(inside-.5)*H <= w+1e-9
    return C, A, B


def cosine(E, w):
    C, A, B = setup(E, w)
    R = [np.linalg.cholesky(C[np.ix_(K, K)]+1e-13*np.eye(K.sum())) for K in (A, B)]
    M = np.linalg.solve(R[1], np.linalg.solve(R[0], C[np.ix_(A, B)]).T)
    return np.linalg.svd(M, compute_uv=False)[0]


formula = lambda E, w: np.cosh(E*w)/np.cosh(E*(H/2-w))
for E in (.3, 1., 2.5):
    for w in (0., 1/12, 1/6):
        assert abs(cosine(E, w)-formula(E, w)) < 1e-6
print("largest cosine of the two families: formula (2) holds for nine cases")

for E, w in ((.7, 1/6), (1.5, 1/6), (1.5, 1/12)):
    C, A, B = setup(E, w)
    proj = []
    for K in (A, B):
        P = np.zeros_like(C)
        P[K] = np.linalg.solve(C[np.ix_(K, K)], C[K])
        proj.append(P)
    S = (proj[0]+proj[1])/2
    F, G = np.zeros(len(t)), np.zeros(len(t))
    f, g = np.abs(t-4) <= .1, np.abs(t-7.5) <= .05
    F[f], G[g] = rng.normal(size=f.sum()), rng.normal(size=g.sum())
    dist, exact, v, first = 3.35, G@C@F, F, None
    for k in range(1, 12):
        v = S@v
        if first is None and abs(G@C@v-exact) > 1e-9*abs(exact):
            first = k
    root = np.linalg.cholesky(C)
    top = np.linalg.eigvalsh((lambda M: (M+M.T)/2)(root.T@S@np.linalg.inv(root.T)))[-1]
    assert abs(top-(1+formula(E, w))/2) < 1e-6 and first-1 >= 2*dist/H-2
    print("E = %.1f, w = %.3f: top of S %.6f, first degree that changes the correlation at distance %.2f: %d, bound on the energy %.4f"
          % (E, w, top, dist, first, 2/H*np.arccosh(1/formula(E, w))))

for x in (1e-3, .3, 8.):
    thin, wide = 2*np.arccosh(1/formula(x, 0.))/x, 2*np.arccosh(1/formula(x, 1/6))/x
    pair = 2*np.arccosh(1/formula(x, 0.)**2)/x
    print("E h = %.3f: bound over E, thin bands %.4f, w = h/6 %.4f; two quanta, bound over M %.4f" % (x, thin, wide, pair))
    assert abs(thin-1) < 1e-6
print("all checks pass")
