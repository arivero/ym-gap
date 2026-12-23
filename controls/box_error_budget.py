"""Error budget of the one-box criterion: Hellinger distance to product laws. Checks of notes/box-error-budget.md. Needs NumPy, one second."""
import numpy as np

rng = np.random.default_rng(6)


def deficit(p):
    mu = np.linalg.svd(np.sqrt(p), compute_uv=False)**2
    return 1-(mu**2).sum(), 1-mu[0]


def rho(p, q):
    return np.sqrt(((np.sqrt(p)-np.sqrt(q))**2).sum())


def law(a, b, spread):
    p = np.outer(rng.dirichlet(np.ones(a)), rng.dirichlet(np.ones(b)))*np.exp(spread*rng.normal(size=(a, b)))
    return p/p.sum()


for _ in range(3000):
    a, b = rng.integers(2, 9, size=2)
    p = law(a, b, rng.uniform(0, 2))
    q = p*np.exp(rng.uniform(0, 1)*rng.normal(size=p.shape))
    q /= q.sum()
    (d, t), (_, u) = deficit(p), deficit(q)
    x, y = rng.integers(a), rng.integers(b)
    minors = sum((np.sqrt(p[i, j]*p[k, l])-np.sqrt(p[i, l]*p[k, j]))**2 for i in range(a) for k in range(a) for j in range(b) for l in range(b))/2
    assert abs(minors-d) < 1e-9
    assert 2*t*(1-t) <= d+1e-12 and d <= 2*t-t*t+1e-12
    assert abs(np.sqrt(t)-np.sqrt(u)) <= rho(p, q)+1e-12
    assert rho(p, q)**2 <= np.abs(p-q).sum()+1e-12
    # discarded cells, rows against one law, mutual information
    cut = np.where(rng.random(p.shape) < .2, 0, p)
    dist = np.sqrt((np.linalg.svd(np.sqrt(cut), compute_uv=False)[1:]**2).sum())
    assert np.sqrt(t) <= dist+np.sqrt((p-cut).sum())+1e-9
    r, c = p.sum(1), rng.dirichlet(np.ones(b))
    assert t <= ((np.sqrt(p)-np.sqrt(np.outer(r, c)))**2).sum()+1e-12
    c = p.sum(0)
    assert t <= (p*np.log(p/np.outer(r, c))).sum()+1e-12
    # channels on both sides do not increase t; refinement by the residual dependence
    A, B = rng.dirichlet(np.ones(4), size=a).T, rng.dirichlet(np.ones(5), size=b).T
    assert deficit(A@p@B.T)[1] <= t+1e-12
print("identity, bounds (1), Lipschitz property, discarded cells, rows, mutual information and channels: pass")

for _ in range(500):
    fine = law(8, 8, 1.)
    X, Y = np.repeat(np.arange(4), 2), np.repeat(np.arange(4), 2)
    G = (X[None, :] == np.arange(4)[:, None]).astype(float)
    Q = G@fine@G.T
    row, col = fine.sum(1), fine.sum(0)
    assert deficit(Q)[1] <= deficit(fine)[1]+1e-12
    channel = Q[np.ix_(X, Y)]*np.outer(row/(G@row)[X], col/(G@col)[Y])
    assert abs(deficit(channel)[1]-deficit(Q)[1]) < 1e-12
    assert np.sqrt(deficit(fine)[1]) <= np.sqrt(deficit(Q)[1])+rho(fine, channel)+1e-12
print("refinement with fixed conditional laws of the fine labels: pass")
# the product of the marginals inside a pair of cells is no product channel: X, Y uniform bits, fine labels x = (X, Y), y = Y
bad = np.zeros((4, 2))
for i in range(4):
    bad[i, i % 2] = .25
assert abs(deficit(bad)[1]-.5) < 1e-12

t0 = 1-np.sqrt(.95)
seen = (1-np.sqrt(1-2*.02))/2
margin = np.sqrt(t0)-np.sqrt(seen)
print("threshold t = %.5f, sqrt t = %.4f; observed d = 0.02 leaves %.4f" % (t0, np.sqrt(t0), margin))
print("allowed alone: bins %.1e, total variation %.1e (before: %.1e), bin width %.2f" % (margin**2, margin**2/2, ((.05-.02)/4)**2, 2*np.log(1+margin)))
print("log(20/19) = %.4f, pressure bound %.5f, one massless scalar has %.1f times this" % (np.log(20/19), np.log(20/19)/16, np.pi**2/90*16/np.log(20/19)))

w = 33/1250
phi = 2*np.log(1+w)-np.log(1+w*w)
dphi = 2*(1-w)/((1+w)*(1+w*w))
rate = -np.log(w)-3*(phi+w*w*(1-2*np.log(w)))/(w*dphi)
print("rate constant at w = 33/1250: %.4f, admitted deficit %.5f" % (rate, 2*w/(1+w)**2))
assert rate > .2 and 2*w/(1+w)**2 > .05
print("all checks pass")
