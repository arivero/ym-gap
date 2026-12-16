#!/usr/bin/env python3
"""Independent finite controls for notes/baryon-charge.md.

Uses a graded Hilbert space, an ordinary probability law and constant SU(3)
links. These are three different tests. No continuum estimates are fitted.
"""

from fractions import Fraction as Q
from math import factorial

import numpy as np
from scipy.linalg import expm, expm_frechet

from box_purity import log_bounds
from wilson import adj, basis


W3 = np.exp(2j*np.pi/3)
ROOTS = W3**np.arange(3)


def close(x, y, tol=4e-11):
    np.testing.assert_allclose(x, y, atol=tol, rtol=tol)


def comm(x, y):
    return x @ y - y @ x


def anti(x, y):
    return x @ y + y @ x


def reference(x, y):
    return np.sum(np.exp(x*ROOTS + y*ROOTS.conj()))


def margin():
    # Bound exp(-6) by inversion, with the tail bounded by a geometric sum.
    hi6 = sum(Q(6**k, factorial(k)) for k in range(41))
    lo, hi = 1/(hi6 + Q(6**41, factorial(41))/(1-Q(6, 42))), 1/hi6

    def ratio(z):
        return (1+2*z)**2 / (1+2*z*z)

    lower = log_bounds(ratio(lo))[0]
    upper = log_bounds(ratio(hi))[1]
    assert Q("0.0098782244") < lower <= upper < Q("0.0098782245")
    assert 1-76*hi-36*hi*hi > 0
    target = log_bounds(Q(20, 19))[0]
    # N=8 n^4 and d_A=8, denominator least on the permitted n>=6.
    cost = Q(2*8*8, 12**4)/(1-Q(1, (12*6)**2))
    assert cost < Q("0.0062")
    assert Q("0.009879")+Q(".010")+Q(".025")+Q(".0062") < target
    assert upper + Q("0.0414") < target
    print(f"Reference at x=y=2 {float(upper):.11f}   Wilson tail <= {float(cost):.9f}"
          f"   budget 0.051079 < {float(target):.10f}")

    # Three roots and a nonnormal ground representation have the same axes.
    c = np.roll(np.diag([2., 1., 0.5]), 1, axis=0)
    close(c @ c @ c, np.eye(3))
    close(np.trace(c @ adj(c))/3, 7/4)
    for x in (0., .3, 2., 3.5 + .6j):
        series = sum(x**(3*k)/factorial(3*k) for k in range(20))
        close(reference(x, 0), 3*series)
        close(np.trace(expm(x*c)), 3*series)
        for y in (.2, .4j):
            close(np.poly(x*c+y*adj(c)), [1, 0, -21*x*y/4, -x**3-y**3])


def moving_action():
    """Two independent source directions and one common moving gauge term."""
    # Modify the reference without changing its axes, apart from a common log
    # density. The latter cancels between periods even after differentiation.
    V = 3.25

    def log_rest(x, y, period, s):
        z = period*V
        local = z*(.31*x - .5*y + s*x*y)
        a = .001*np.exp(.4*s - .1*s*s)
        b = .002*np.exp(-.6*s)
        return local + np.log(1+x*y*(a*z**2 - b*z)) + s*s*z

    def E(x, y, s):
        return 2*log_rest(x, y, 1, s)-log_rest(x, y, 2, s)

    close(E(.5, 0, .3), 0)
    close(E(0, .2, .5), 0)
    nodes, weights = np.polynomial.legendre.leggauss(12)
    h = 2/V
    a, b = .001, .002
    x = h*(nodes+1)/2
    def mixed(t):
        k = a*(t*V)**2-b*t*V
        return k/(1+k*np.outer(x, x))**2
    close(E(h, h, 0.), (h/2)**2 * (weights @ (2*mixed(1)-mixed(2)) @ weights))
    # Include the time-dependent path contribution in each period's response.
    s = .37
    def response(t):
        z = t*V
        k = a*np.exp(.4*s-.1*s*s)*z*z
        j = b*np.exp(-.6*s)*z
        return h*h+2*s+(h*h/z)*((.4-.2*s)*k+.6*j)/(1+h*h*(k-j))
    step = 1e-5
    close((E(h, h, s+step)-E(h, h, s-step))/(2*step),
          2*V*(response(1)-response(2)), 1e-9)

def multiplets(energies, weights, vol, excited=False):
    """Three even vacua, two oscillator creators per quartet, equation (30)."""
    size = 1+4*len(energies)
    eye = np.eye(size)
    h = np.zeros(size)
    charge = np.zeros(size)
    a, q1, q2, k = np.zeros((4, size, size))
    for j, (e, weight) in enumerate(zip(energies, weights)):
        i = 1+4*j
        h[i:i+4] = e
        charge[i:i+4] = [2, 1, 1, 0]
        q1[i+1, i] = q1[i+3, i+2] = np.sqrt(2*e)
        q2[i+2, i] = np.sqrt(2*e)
        q2[i+3, i+1] = -np.sqrt(2*e)
        a[i, 0] = a[0, i+3] = weight/np.sqrt(2*e*vol)
        k[i+3, 0] = (1+j)/np.sqrt(vol)
    if excited:
        a[1, -1] = .37  # connects two distinct excited scalar energies

    def repeat(x):
        return np.kron(np.eye(3), x)

    g = np.kron(np.roll(np.eye(3), -1, axis=0),
                np.diag(np.exp(1j*np.pi*charge/3)))
    parity = repeat(np.diag((-1.)**charge))
    # The top scalar has the vacuum weight, so its return needs a branch phase.
    ret = np.zeros_like(a)
    ret[0] = a[0]
    H = repeat(np.diag(h))
    A = repeat(a-ret)+np.kron(np.diag(ROOTS), eye+ret)
    qs = list(map(repeat, (q1, q2)))
    close(np.linalg.matrix_power(g, 3), parity)
    close(g @ A @ adj(g), W3*A)
    for i, q in enumerate(qs):
        close(comm(q, H), 0)
        close(comm(adj(q), A), 0)
        close(g @ q @ adj(g), np.exp(-1j*np.pi/3)*q)
        for j, r in enumerate(qs):
            close(anti(q, r), 0)
            close(anti(q, adj(r)), 2*H if i == j else 0)
    return H, A, qs, parity, repeat(k)


def two_poles():
    t0 = 2.
    vol = (2*t0)**3
    H, A, qs, gamma, K = multiplets([.85, 1.65], [.7, 1.1], vol, True)
    e = np.diag(H)
    p = np.diag((e == 0).astype(float))
    u = np.eye(len(e))-p
    inv = np.diag(np.divide(1., e, out=np.zeros_like(e), where=e != 0))

    def st(z):
        return np.trace(gamma @ z)

    def desc(a):
        return [comm(q, a) for q in qs]+[comm(adj(q), adj(a)) for q in qs]

    def moment(a, f):
        return sum(np.trace(p @ adj(d) @ f @ d @ p) for d in desc(a)).real

    def i2(a):
        return vol*moment(a, inv @ inv)

    dlist = desc(A)
    for energy in np.unique(e[e > 0]):
        cut = np.diag((e == energy).astype(float))
        for a, fields in [(A, dlist[:2]), (adj(A), dlist[2:])]:
            close(sum(p @ adj(d) @ cut @ d @ p for d in fields),
                  4*energy*p @ adj(a) @ cut @ a @ p)

    def dmd(t, a):
        # Cyclic mixed derivative of log F at zero, no eigenvalue expansion.
        b = expm_frechet(-t*H, a, compute_expm=False)
        close(st(expm(-t*H)), 3)
        close(st(expm(-t*H) @ a), 0)
        return st(b @ adj(a)).real/3

    pc = np.linalg.norm(p @ A @ p)**2
    measured, xc = [], []
    for t in (t0, 2*t0):
        exc = dmd(t, u @ A @ u)
        assert exc > 0
        pred = pc/3+moment(A, inv @ inv @ (np.eye(len(e))-expm(-t*H)))/(12*t)+exc
        close(dmd(t, A), pred)
        measured.append(dmd(t, A))
        xc.append(exc)
    kernel = inv @ inv @ (expm(-t0*H)-expm(-2*t0*H))
    scaled = 2*measured[0]-4*measured[1]+2
    close(scaled, -2*(pc/3-1)-moment(A, kernel)/(6*t0)+2*xc[0]-4*xc[1])

    # The derivative with respect to the real mass of the full triplet projector.
    def triplet(z):
        _, basis0 = np.linalg.eigh(H-z*(A+adj(A))/2)
        return basis0[:, :3] @ adj(basis0[:, :3])

    h = 2e-4
    dp = vol*(triplet(-2*h)-8*triplet(-h)+8*triplet(h)-triplet(2*h))/(12*h)
    close(sum(np.linalg.norm(q @ dp)**2 for q in qs+list(map(adj, qs)))/vol,
          i2(A)/4, 3e-9)
    counterpart = A - anti(adj(qs[0]), comm(adj(qs[1]), K))
    close(p @ (A-counterpart) @ p, 0)
    for q in qs:
        close(comm(adj(q), counterpart), 0)
    bound = 8*np.sqrt(vol*np.trace(p @ comm(adj(K), comm(H, K))).real)
    assert 0 < abs(np.sqrt(i2(A))-np.sqrt(i2(counterpart))) <= bound

    # A rotated pair of probes and one dependent copy.
    raw = dlist[0][:, 0]
    legs = np.column_stack([inv @ (raw*(e == t)) for t in [.85, 1.65]])
    rot = np.array([[.8, .6], [-.6, .8]])
    v = legs @ rot
    d = inv @ raw
    explained = []
    for w in (v[:, :1], v, np.column_stack((v, v[:, 0]+v[:, 1]))):
        b = adj(w) @ d
        gram = adj(w) @ w
        explained.append((b.conj() @ np.linalg.pinv(gram) @ b).real)
    assert 0 < explained[0] < np.vdot(d, d).real
    close(explained[1:], np.vdot(d, d).real)
    print(f"Two poles   E_uv/(Sigma V)^2={scaled:.8g}   I2={i2(A):.7g}"
          f"   one probe explains {explained[0]/explained[1]:.5f} of the norm squared")

    # Actual source smearing at two opposite real times. Check (29) including i.
    x = (.7+.8j)*A-.31j*adj(A)
    de = e[:, None]-e[None, :]
    change = x*(np.cos(.91*de)-1)
    y = np.divide(change, 1j*de, where=de != 0, out=np.zeros_like(x))
    for t in (t0, 2*t0):
        z = x+.41*change
        wt, derivative = expm_frechet(-t*H+z, change)
        close(t*st(derivative), 1j*st(wt @ comm(z, y)))
        # Signed temperature derivative in (L14), tested on the same insertion.
        o = 1j*vol*comm(z, y)
        close(4*st(expm(-t*H) @ H @ o),
              sum(st(expm(-t*H) @ adj(q) @ comm(q, o)) for q in qs))
        # Symmetry of the interpolation under the sign of its off-diagonal blocks.
        def trace_at(w):
            tilt = p @ z @ p+u @ z @ u+w*(p @ z @ u+u @ z @ p)
            return st(expm(-t*H+tilt))
        close(trace_at(2-3j), trace_at(-2+3j))


def light_pole():
    scaled = []
    for T in (2., 4., 8., 16.):
        vol, d = (2*T)**3, 6/T
        H, A, _, gamma, _ = multiplets([d], [1.], vol)
        prob = np.diag(expm(-T*H/2))
        odd = prob[np.diag(gamma) < 0].sum()/prob.sum()
        close(odd, 2*np.exp(-3)/(1+4*np.exp(-3)))
        assert odd < .2
        mixed = []
        for t in (T, 2*T):
            for x, y in ((0., 0.), (.6j, -.9j), (.7, .4j), (1., 2.), (4., 4.)):
                for w in (1, -.4j):
                    Z = x*(A-np.diag(np.diag(A)))+y*(adj(A)-np.diag(np.diag(adj(A))))
                    heat = expm(-t*H+np.diag(np.diag(x*A+y*adj(A)))+w*Z)
                    actual = np.trace(gamma @ heat)
                    pred = reference(x, y)*(2*np.exp(-t*d/2)
                        * np.cosh(np.sqrt((t*d/2)**2+w*w*x*y/(d*vol)))-np.exp(-t*d))
                    close(actual, pred, 5e-10)
            mixed.append(np.trace(gamma @ expm_frechet(-t*H, A,
                                 compute_expm=False) @ adj(A)).real/3)
        cost = 2*mixed[0]-4*mixed[1]+2
        close(cost, -2*(np.exp(-d*T)-np.exp(-2*d*T))/(T*vol*d*d))
        scaled.append(cost*T*T)
    close(scaled, scaled[0])
    print(f"Light pole   p_odd={odd:.7f}   T^2 E_uv/(Sigma V)^2={scaled[0]:.10g}")


def thermal():
    def prob(e, t):
        p = np.exp(-t*e)
        return p/p.sum()

    # Fixed spectrum order: one even vacuum, four even spin states, four odd.
    e = np.array([0., .9, 1., 1., 1., 1.4, 1.4, .8, .8])
    T = 5.
    pi, p2 = prob(e, T), prob(e, 2*T)
    parity = np.r_[np.ones(5), -np.ones(4)]

    def cost(E, sign=1):
        return 2*np.log(np.sum(sign*np.exp(-T*E)))-np.log(np.sum(sign*np.exp(-2*T*E)))

    po = pi[5:].sum()
    close(cost(e)-cost(e, parity), np.log1p(-2*p2[5:].sum())-2*np.log1p(-2*po))
    # Both orientations, including unequal missing weights and reverse strengths.
    r, shift, uncovered = [], [], []
    for j in (0, 1):
        v = np.zeros((4, 4))
        v[2*j, :2] = [1., .87]
        v[2*j+1, 2:] = [1., .97-.1*j]
        trans = v**2 * pi[None, 1:5]
        reverse = float((v**2 * pi[5:, None]).sum())
        delta = (trans*(e[5:, None]-e[None, 1:5])).sum()/trans.sum()
        assert reverse >= trans.sum()*np.exp(-T*delta)-1e-14
        r.append(reverse)
        shift.append(delta)
        uncovered.append(float(pi[1:5].sum()-trans.sum()))
    eta = po+sum(uncovered)/2+np.sqrt((uncovered[0]-uncovered[1])**2/4
                                      + r[0]*r[1]*np.exp(T*sum(shift)))
    assert 1-max(pi) <= eta <= (3-np.sqrt(5))/2
    assert cost(e) <= -2*np.log1p(-eta)
    w = np.array([0., -.4, .2, .2, .2, .1, .1, -.3, -.3])
    slope = 2*T*((p2-pi) @ w)
    step = 1e-5
    close(slope, (cost(e+step*w)-cost(e-step*w))/(2*step), 1e-8)
    close(slope, 2*T*(pi @ (w*pi)-(pi@w)*(pi@pi))/(pi@pi))
    assert 0 < slope <= 2*T*np.sqrt(eta*(pi @ (w-pi@w)**2))/(1-eta)
    assert slope <= 2*T*np.sqrt(eta*(pi @ np.maximum(w[0]-w, 0.)**2))
    masses = np.array([.6, 2., 5.])
    spectator = 1/(1+np.exp(T*masses))
    close(spectator+spectator*np.exp(T*masses), 1.)
    # Every energy nondecreasing. Graded period cost can increase.
    graded = lambda s: cost(np.r_[0., np.full(4, .7), np.full(4, .7+s)], parity)
    close((graded(step)-graded(-step))/(2*step), 8*T*np.exp(-.7*T)*(1-np.exp(-.7*T)), 1e-8)
    print(f"Ordinary comparison   missing={1-max(pi):.6g} <= {eta:.6g}   slope={slope:.7g}")


def pfilter(y, J):
    return np.log(9)-sum((1-y/9)**j/j for j in range(1, J+1))


def winding():
    rng = np.random.default_rng(20261216)
    z = rng.normal(size=(2, 4, 3, 3))
    u, _ = np.linalg.qr(z[0]+1j*z[1])
    u[:, :, 0] /= np.linalg.det(u)[:, None]
    T = basis()
    ad = -np.einsum("aij,nbji->nab", T, u[:, None] @ T @ adj(u)[:, None]).real
    close(ad @ adj(ad), np.broadcast_to(np.eye(8), ad.shape))
    pauli = np.array([[[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]]])
    gammas = [np.kron(pauli[0], a) for a in pauli]+[np.kron(pauli[2], np.eye(2))]
    for j, a in enumerate(gammas):
        for k, b in enumerate(gammas):
            close(anti(a, b), 2*(j == k)*np.eye(4))
    # One spatial momentum in a constant noncommuting link background.
    def terms(U, nu, length, twist, rho=.94):
        full, approx = 0., 0.
        for n in range(length):
            phase = np.array([0., np.pi/4, -np.pi/2, (2*np.pi*n+twist)/length])
            shifts = U*np.exp(1j*phase[:, None, None])
            hop = sum(np.kron(np.eye(4)-g, s)+np.kron(np.eye(4)+g, adj(s))
                      for g, s in zip(gammas, shifts))/8
            assert np.linalg.norm(hop, 2) <= 1+1e-13
            d = np.eye(len(hop))-rho*hop
            lap = sum(2*np.eye(U.shape[-1])-s-adj(s) for s in shifts)
            close((d+adj(d))/2, (1-rho)*np.eye(len(d))+rho*np.kron(np.eye(4), lap)/8)
            vals = np.linalg.eigvalsh(adj(d) @ d)
            full += nu*np.log(vals).sum()/4
            approx += nu*pfilter(vals, 3).sum()/4
        return full, approx

    for U, nu, twists in ((u, 2, [0., np.pi, .8/3]), (ad, 1, [0., np.pi])):
        readings = [terms(U, nu, n, phi) for n in (8, 16) for phi in twists]
        local = [x[1] for x in readings]
        close(local, [local[0]]*len(twists)+[2*local[0]]*len(twists))
        assert abs(readings[0][0]-readings[1][0]) > 1e-7
    s = np.linspace(0, 3, 129)
    for J in (3, 8, 81, 255):
        diff = pfilter(s*s, J)-np.log(s*s+9/J)
        assert np.min(np.diff(diff)) >= -1e-12 and np.ptp(diff) < 1
        q = lambda t: t*np.exp(-pfilter(t*t, J)/2)
        assert np.max(q(s)) <= 1+1e-12 and np.min(q(s)) >= 0
        pred = np.exp(-pfilter(s*s, J)/2)*(1-s*s/9)**J
        h = 2e-6
        close((q(s+h)-q(s-h))/(2*h), pred, 1e-8)
    print("Both color representations   zero short-loop twist response, nonzero full winding")


if __name__ == "__main__":
    margin()
    moving_action()
    two_poles()
    light_pole()
    thermal()
    winding()
