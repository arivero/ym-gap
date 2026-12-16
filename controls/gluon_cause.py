#!/usr/bin/env python3
"""Exact finite identities for gluon-cause.md: a matter supercharge gauged
without a gaugino, the link identity, the two-band saturation, the frequency
kernel, the Jost-Lehmann-Dyson envelope and the leading hopping coefficient
of the charge-odd plaquette pair. These tests determine no hadron mass.
"""

import sys
import time
from math import pi, sqrt

import numpy as np
import scipy.sparse as sp
from scipy.integrate import quad
from scipy.optimize import minimize
from scipy.special import digamma

SIG = np.array([[[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]]])
LEVI = np.zeros((3, 3, 3))
for _i, _j, _k in [(0, 1, 2), (1, 2, 0), (2, 0, 1)]:
    LEVI[_i, _j, _k], LEVI[_j, _i, _k] = 1., -1.

# PDG 2026 central values, MeV (pdg.lbl.gov/2026/listings)
MASS = dict(
    pi_pm=139.57039, mu=105.6583755, e=0.51099895069, K_pm=493.677,
    K0=497.611, Kst_pm=891.88, Kst0=895.56, phi=1019.460, p=938.27208943,
    n=939.56542194, Lambda=1115.683, Lambda_c=2286.46, Xi_c_plus=2467.79,
    Xi_c_zero=2470.50, Lambda_b=5619.57, Xi_b_zero=5791.7, Xi_b_minus=5797.0,
    D0=1864.84, D_pm=1869.66, Dst0=2006.86, Dst_pm=2010.27, Ds=1968.35,
    Dsst=2112.2,
    B_pm=5279.41, B0=5279.72, Bst=5324.75, Bs=5366.93, Bsst=5415.4)


def close(x, y, tol=4e-11):
    np.testing.assert_allclose(x, y, rtol=tol, atol=tol)


def below(name, value, tol):
    assert value < tol, f"{name}: residual {value:.3e} >= {tol:.0e}"


def hermitian(rng, n):
    z = rng.standard_normal((n, n))+1j*rng.standard_normal((n, n))
    return (z+z.conj().T)/2


# ---------------------------------------------------------------- Check 1

def fock(n, K):
    """phi_j, Pi_j on 2n oscillators; psi_{j alpha} = psi[2j+alpha]."""
    dims = [K+1]*(2*n)

    def slot(op, s, dims):
        out = sp.identity(1, format="csr")
        for t, d in enumerate(dims):
            out = sp.kron(out, op if t == s else sp.identity(d), format="csr")
        return out

    low = sp.diags(np.sqrt(np.arange(1., K+1)), 1, format="csr")
    a = [slot(low, j, dims) for j in range(n)]
    b = [slot(low, n+j, dims) for j in range(n)]
    phi = [(a[j]+b[j].conj().T)/sqrt(2) for j in range(n)]
    Pi = [1j*(a[j].conj().T-b[j])/sqrt(2) for j in range(n)]
    c = sp.csr_matrix(np.array([[0., 1.], [0., 0.]]))
    z = sp.diags([1., -1.])
    psi = []
    for m in range(2*n):
        ops = [z]*m+[c]+[sp.identity(2)]*(2*n-m-1)
        out = sp.identity(1, format="csr")
        for op in ops:
            out = sp.kron(out, op, format="csr")
        psi.append(out)
    return phi, Pi, psi


def low_vectors(n, K, count, rng):
    """Random states with total boson occupation <= 1."""
    nb, nf = (K+1)**(2*n), 4**n
    bos = [0]+[(K+1)**(2*n-1-s) for s in range(2*n)]
    idx = np.array([b*nf+f for b in bos for f in range(nf)])
    out = []
    for _ in range(count):
        v = np.zeros(nb*nf, complex)
        v[idx] = rng.standard_normal(len(idx))+1j*rng.standard_normal(len(idx))
        out.append(v/np.linalg.norm(v))
    return out


def matter_operators(P, K):
    n = P[0].shape[0]
    phi, Pi, psi = fock(n, K)
    Ib, If = sp.identity(phi[0].shape[0]), sp.identity(psi[0].shape[0])
    dag = [x.conj().T for x in psi]
    phid = [x.conj().T for x in phi]
    Pid = [x.conj().T for x in Pi]

    def B(x):
        return sp.kron(x, If, format="csr")

    def F(y):
        return sp.kron(Ib, y, format="csr")

    def BF(x, y):
        return sp.kron(x, y, format="csr")

    gB = [sum(LEVI[i, j, k]*(P[i]@P[j]-P[j]@P[i]) for i in range(3)
              for j in range(3))/2j for k in range(3)]
    one = sum(np.kron(P[i], SIG[i]) for i in range(3))
    H = sum(B(Pi[j]@Pid[j]) for j in range(n))
    for i in range(3):
        for j in range(n):
            for k in range(n):
                for l in range(n):
                    H = H+np.conj(P[i][j, k])*P[i][j, l]*B(phid[k]@phi[l])
    for x in range(2*n):
        for y in range(2*n):
            if one[x, y] != 0:
                H = H-one[x, y]*F(dag[x]@psi[y])
    Q = []
    for al in range(2):
        q = sum(BF(Pi[j], psi[2*j+al]) for j in range(n))
        for i in range(3):
            for j in range(n):
                for k in range(n):
                    for be in range(2):
                        coef = np.conj(P[i][j, k])*SIG[i][al, be]
                        if coef != 0:
                            q = q-1j*coef*BF(phid[k], psi[2*j+be])
        Q.append(sqrt(2)*q)
    mom, mag = [], []
    for k in range(3):
        m = sum(P[k][j, l]*F(dag[2*j+al]@psi[2*l+al])
                for j in range(n) for l in range(n) for al in range(2))
        for j in range(n):
            for l in range(n):
                m = m-1j*P[k][j, l]*B(Pi[j]@phi[l])
                m = m+1j*np.conj(P[k][j, l])*B(phid[l]@Pid[j])
        mom.append(m)
        mag.append(sum(gB[k][j, l]*B(phid[j]@phi[l])
                       for j in range(n) for l in range(n)))
    rhs3 = []
    for al in range(2):
        r = 0
        for k in range(3):
            for j in range(n):
                for l in range(n):
                    for be in range(2):
                        r = r+gB[k][j, l]*SIG[k][al, be]*BF(phid[j], psi[2*l+be])
        rhs3.append(1j*sqrt(2)*r)
    ccr = dict(phi=[B(x) for x in phi], Pi=[B(x) for x in Pi])
    return dict(H=H, Q=Q, mom=mom, mag=mag, rhs3=rhs3, gB=gB, ccr=ccr)


def algebra_residuals(ops, vecs):
    H, Q, mom, mag, rhs3 = (ops[k] for k in ("H", "Q", "mom", "mag", "rhs3"))
    Qd = [q.conj().T for q in Q]
    r = dict(I1=0., I2=0., sum=0., I3=0., ccr=0., I3size=0.)
    nrm = np.linalg.norm
    for v in vecs:
        for a in range(2):
            for b in range(2):
                x, y = Q[a]@(Q[b]@v), Q[b]@(Q[a]@v)
                # Q_a^2 = 0, so scale by |Q_a v||Q_b v| when a = b.
                scale = max(nrm(x)+nrm(y), nrm(Q[a]@v)*nrm(Q[b]@v))
                r["I1"] = max(r["I1"], nrm(x+y)/scale)
                lhs = Q[a]@(Qd[b]@v)+Qd[b]@(Q[a]@v)
                rhs = 2*(a == b)*(H@v)-2*sum(
                    SIG[k][a, b]*((mom[k]+mag[k])@v) for k in range(3))
                r["I2"] = max(r["I2"], nrm(lhs-rhs)/max(nrm(lhs), nrm(rhs)))
            x, y = H@(Q[a]@v), Q[a]@(H@v)
            r["I3"] = max(r["I3"], nrm(x-y-rhs3[a]@v)/(nrm(x)+nrm(y)))
            r["I3size"] = max(r["I3size"], nrm(x-y))
        total = sum(Q[a]@(Qd[a]@v)+Qd[a]@(Q[a]@v) for a in range(2))
        r["sum"] = max(r["sum"], nrm(total-4*(H@v))/nrm(total))
        phi, Pi = ops["ccr"]["phi"], ops["ccr"]["Pi"]
        for j in range(len(phi)):
            for k in range(len(phi)):
                c = phi[j]@(Pi[k]@v)-Pi[k]@(phi[j]@v)
                r["ccr"] = max(r["ccr"], nrm(c-1j*(j == k)*v))
                c = phi[j]@(Pi[k].conj().T@v)-Pi[k].conj().T@(phi[j]@v)
                r["ccr"] = max(r["ccr"], nrm(c))
    return r


def one_body(P):
    # Ordering C^n (x) C^2: index 2j+alpha, i.e. np.kron(P_i, sigma^i).
    gB = [sum(LEVI[i, j, k]*(P[i]@P[j]-P[j]@P[i]) for i in range(3)
              for j in range(3))/2j for k in range(3)]
    sP = sum(np.kron(P[i], SIG[i]) for i in range(3))
    P2 = sum(p@p for p in P)
    rhs = np.kron(P2, np.eye(2))-sum(np.kron(gB[k], SIG[k]) for k in range(3))
    return np.abs(sP@sP-rhs).max()


KEY = "I3'"


def matter_algebra():
    rng = np.random.default_rng(7)
    n, K = 2, 6
    cases = dict(noncommuting=[hermitian(rng, n) for _ in range(3)],
                 commuting=[np.diag(rng.standard_normal(n)) for _ in range(3)])
    results = {}
    for name, P in cases.items():
        ops = matter_operators(P, K)
        vecs = low_vectors(n, K, 4, rng)
        r = algebra_residuals(ops, vecs)
        r["I3'"] = one_body(P)
        r["gB"] = max(np.abs(g).max() for g in ops["gB"])
        r["mag"] = max(np.linalg.norm(m@v) for m in ops["mag"] for v in vecs)
        r["rhs3"] = max(np.linalg.norm(x@v) for x in ops["rhs3"] for v in vecs)
        results[name] = r
        print(f"  {name:13s} I1 {r['I1']:.1e}  I2 {r['I2']:.1e}  "
              f"sum=4H {r['sum']:.1e}  I3 {r['I3']:.1e}  I3' {r[KEY]:.1e}"
              f"  CCR {r['ccr']:.1e}  |[H,Q]v| {r['I3size']:.2e}"
              f"  max|gB| {r['gB']:.2e}  |Mag v| {r['mag']:.1e}  |rhs3 v| {r['rhs3']:.1e}")
    for name, r in results.items():
        for key in ("I1", "I2", "sum", "I3"):
            below(f"{name} {key}", r[key], 1e-9)
        below(f"{name} I3'", r["I3'"], 1e-12)
        below(f"{name} CCR", r["ccr"], 1e-12)
    com = results["commuting"]
    below("commuting Mag", com["mag"], 1e-13)
    below("commuting rhs3", com["rhs3"], 1e-13)
    below("commuting [H,Q]", com["I3size"], 1e-12)
    assert results["noncommuting"]["I3size"] > 1e-2
    print("Matter algebra on Fock space (n=2, K=6)   I1, I2, sum rule, I3, I3' hold")


# ---------------------------------------------------------------- Check 2

def ground_energy(P):
    P2 = sum(p@p for p in P)
    sP = sum(np.kron(p, s) for p, s in zip(P, SIG))
    lam = np.clip(np.linalg.eigvalsh(P2), 0, None)
    return np.sum(np.sqrt(lam))-np.sum(np.abs(np.linalg.eigvalsh(sP)))/2


def boson_ground(W):
    # phi=(x+iy)/sqrt2, Pi=(p-iq)/sqrt2: H = (p^2+q^2)/2 + z^T K z/2.
    A, Bm = W.real, W.imag
    Kr = np.block([[A, -Bm], [Bm, A]])
    return np.sum(np.sqrt(np.clip(np.linalg.eigvalsh(Kr), 0, None)))/2


def fermion_ground(P):
    n = P[0].shape[0]
    psi = fock(n, 0)[2]
    h = sum(np.kron(P[i], SIG[i]) for i in range(3))
    H = sum(-h[x, y]*(psi[x].conj().T@psi[y]) for x in range(2*n)
            for y in range(2*n))
    return np.linalg.eigvalsh(H.toarray()).min(), h


def matter_ground():
    rng = np.random.default_rng(11)
    low = np.inf
    for n in (2, 3, 5, 8):
        for _ in range(25):
            P = [hermitian(rng, n)*rng.uniform(.1, 3) for _ in range(3)]
            low = min(low, ground_energy(P))
            C = [np.diag(rng.standard_normal(n)) for _ in range(3)]
            close(ground_energy(C), 0., 1e-10)
    assert low >= 0, f"negative E0 {low:.3e}"
    P0 = [np.diag(rng.standard_normal(3)) for _ in range(3)]
    R = [hermitian(rng, 3) for _ in range(3)]
    ratios = []
    for t in (1e-1, 1e-2, 1e-3, 1e-4):
        ratios.append(ground_energy([a+t*r for a, r in zip(P0, R)])/t**2)
    print("  E0/t^2 for t=1e-1,1e-2,1e-3,1e-4: "
          + "  ".join(f"{x:.8f}" for x in ratios))
    # E0/t^2 = c + O(t): successive differences shrink tenfold per decade.
    steps = np.abs(np.diff(ratios))
    assert ratios[-1] > 0, "E0/t^2 not positive"
    assert steps[2] < .2*steps[1] and steps[2] < 2e-3*ratios[-1], \
        f"E0/t^2 does not settle: differences {steps}"
    # n=2 with the same construction as Check 1.
    same = np.random.default_rng(7)
    P = [hermitian(same, 2) for _ in range(3)]
    W = sum(p.conj().T@p for p in P)
    eb = boson_ground(W)
    ef, h = fermion_ground(P)
    lam = np.linalg.eigvalsh(h)
    close(np.trace(h).real, 0., 1e-13)
    close(ef, np.sum(np.minimum(-lam, 0)), 1e-12)
    close(eb, np.sum(np.sqrt(np.linalg.eigvalsh(W))), 1e-12)
    close(eb+ef, ground_energy(P), 1e-12)
    print(f"  n=2: bosonic {eb:.12f}  fermionic {ef:.12f}  sum {eb+ef:.3e}"
          f"  E0 {ground_energy(P):.3e}")
    print(f"Matter ground energy   min E0 over random triples {low:.3e} >= 0,"
          " zero when commuting, O(t^2) near commuting")


# ---------------------------------------------------------------- Check 3

def generators(N):
    if N == 2:
        return [s/2 for s in SIG]
    lam = np.zeros((8, 3, 3), complex)
    for a, (j, k) in enumerate([(0, 1), (0, 2), (1, 2)]):
        lam[2*a][j, k] = lam[2*a][k, j] = 1
        lam[2*a+1][j, k], lam[2*a+1][k, j] = -1j, 1j
    lam[6] = np.diag([1, -1, 0])
    lam[7] = np.diag([1, 1, -2])/sqrt(3)
    return list(lam/2)


def link_identity():
    rng = np.random.default_rng(3)
    c = rng.standard_normal(6)+1j*rng.standard_normal(6)
    h = 2e-3

    def f(U):
        V = U.conj().T
        return (c[0]+c[1]*U[0, 0]+c[2]*U[0, 1]*V[1, 0]
                + c[3]*np.trace(U@U)*np.conj(U[1, 1])
                + c[4]*U[1, 0]**2*V[0, 0]+c[5]*np.trace(V@V@U))

    def d1(g):
        return (-g(2*h)+8*g(h)-8*g(-h)+g(-2*h))/(12*h)

    def d2(g):
        return (-g(2*h)+16*g(h)-30*g(0.)+16*g(-h)-g(-2*h))/(12*h*h)

    worst = 0.
    for N in (2, 3):
        T = generators(N)
        for A in T:
            for B in T:
                close(np.trace(A@B), (A is B)/2, 1e-14)
        CF = (N*N-1)/(2*N)
        for _ in range(3):
            X = sum(rng.standard_normal()*t for t in T)
            w, V = np.linalg.eigh(X)
            U = V@np.diag(np.exp(1j*w))@V.conj().T
            lhs, eef, ef = 0, 0, []
            casimir_U = 0
            for t in T:
                tw, tv = np.linalg.eigh(t)

                def curve(e, tw=tw, tv=tv):
                    return tv@np.diag(np.exp(1j*e*tw))@tv.conj().T@U
                close(1j*d1(curve), -t@U, 1e-9)
                lhs = lhs-d2(lambda e: curve(e)*f(curve(e)))
                eef = eef-d2(lambda e: f(curve(e)))
                ef.append(1j*d1(lambda e: f(curve(e))))
                casimir_U = casimir_U-d2(curve)
            lhs = lhs-U*eef
            rhs = CF*U*f(U)-2*sum(t@U*e for t, e in zip(T, ef))
            res = np.abs(lhs-rhs).max()/np.abs(rhs).max()
            worst = max(worst, res, np.abs(casimir_U-CF*U).max())
    print(f"  max relative residual {worst:.2e} (4th-order differences, h={h})")
    below("link identity", worst, 1e-6)
    print("Link identity   [E^A E^A, U] f = C_F U f - 2 T^A U E^A f for SU(2), SU(3)")


# ------------------------------------------------------ lattice structure

def haar(N, rng):
    z = (rng.standard_normal((N, N))+1j*rng.standard_normal((N, N)))/sqrt(2)
    q, r = np.linalg.qr(z)
    q = q*(np.diag(r)/np.abs(np.diag(r)))
    return q/np.linalg.det(q)**(1/N)


def lattice_P(links, L, N):
    """(P_i phi)(x) = [U_{x,i} phi(x+e_i) - U_{x-e_i,i}^dag phi(x-e_i)]/(2i)."""
    V = L**3
    site = np.arange(V).reshape(L, L, L)
    P = []
    for i in range(3):
        A = np.zeros((V, N, V, N), complex)
        for x in np.ndindex(L, L, L):
            up, dn = list(x), list(x)
            up[i], dn[i] = (x[i]+1) % L, (x[i]-1) % L
            s, su, sd = site[x], site[tuple(up)], site[tuple(dn)]
            A[s, :, su, :] += links[i][tuple(x)]/2j
            A[s, :, sd, :] -= links[i][tuple(dn)].conj().T/2j
        P.append(A.reshape(V*N, V*N))
    return P


def block_norms(A, L, width):
    """Norm of each width x width block, by displacement (y - x) mod L."""
    V = L**3
    B = A.reshape(V, width, V, width)
    norms = np.linalg.norm(B, axis=(1, 3))
    coords = np.array(list(np.ndindex(L, L, L)))
    shift = (coords[None, :, :]-coords[:, None, :]) % L
    return B, norms, [tuple(d) for d in shift.reshape(-1, 3)]


def violation(A, L, width, allowed):
    _, norms, shifts = block_norms(A, L, width)
    flat = norms.reshape(-1)
    bad = [n for n, d in zip(flat, shifts) if d not in allowed]
    return max(bad) if bad else 0.


def lattice_structure():
    rng = np.random.default_rng(13)
    L = 4
    e = np.eye(3, dtype=int)

    def mod(v):
        return tuple(int(c) % L for c in v)
    # On-site P^2 blocks are tested against 3/2 separately.
    two = {mod(s*2*e[i]) for i in range(3) for s in (1, -1)} | {(0, 0, 0)}
    one = {mod(s*e[i]) for i in range(3) for s in (1, -1)}
    corner = [{mod(a*e[i]+b*e[j]) for i in range(3) for j in range(3)
               if len({i, j, k}) == 3 for a in (1, -1) for b in (1, -1)}
              for k in range(3)]
    worst, line = 0., []
    for N in (2, 3):
        V = L**3
        E0 = {}
        for name in ("free", "random"):
            if name == "free":
                links = [np.broadcast_to(np.eye(N), (L, L, L, N, N))]*3
            else:
                links = [np.array([[[haar(N, rng) for _ in range(L)]
                                    for _ in range(L)] for _ in range(L)])
                         for _ in range(3)]
            P = lattice_P(links, L, N)
            herm = max(np.abs(p-p.conj().T).max() for p in P)
            P2 = sum(p@p for p in P)
            B, _, _ = block_norms(P2, L, N)
            onsite = max(np.abs(B[s, :, s, :]-1.5*np.eye(N)).max() for s in range(V))
            hop2 = violation(P2, L, N, two)
            gB = [sum(LEVI[i, j, k]*(P[i]@P[j]-P[j]@P[i]) for i in range(3)
                      for j in range(3))/2j for k in range(3)]
            gviol = max(violation(gB[k], L, N, corner[k]) for k in range(3))
            gnorm = np.sqrt(sum(np.linalg.norm(g)**2 for g in gB))
            sP = sum(np.kron(p, s) for p, s in zip(P, SIG))
            dviol = violation(sP, L, 2*N, one)
            # P^2 = A^dag A with A = (P_1; P_2; P_3), so Tr sqrt(P^2) is the
            # sum of singular values of A: exact zero modes stay at roundoff.
            sv = np.linalg.svd(np.vstack(P), compute_uv=False)
            E0[name] = (np.sum(sv)-np.sum(np.abs(np.linalg.eigvalsh(sP)))/2)/(N*V)
            close(E0[name], ground_energy(P)/(N*V), 1e-7)
            worst = max(worst, herm, onsite, hop2, gviol, dviol)
            print(f"  SU({N}) {name:6s} |P-P^dag| {herm:.1e}  |P^2 site - 3/2| {onsite:.1e}"
                  f"  P^2 off two-link {hop2:.1e}  gB off corner {gviol:.1e}"
                  f"  sigma.P off one-link {dviol:.1e}  |gB|_F {gnorm:.4f}"
                  f"  E0/(N L^3) {E0[name]:.6f}")
            if name == "free":
                below(f"SU({N}) free gB", gnorm, 1e-12)
                assert abs(E0[name]) < 1e-9, f"SU({N}) free E0 per mode {E0[name]:.3e}"
            else:
                assert gnorm > 1., f"SU({N}) gB too small {gnorm:.3e}"
                assert 0 < E0[name] < sqrt(1.5), f"SU({N}) E0 per mode {E0[name]:.6f}"
        line.append(f"SU({N}) {E0['random']:.6f}")
    below("lattice block structure", worst, 1e-12)
    print(f"  E0 per mode on random links: {', '.join(line)}   sqrt(3/2) = {sqrt(1.5):.4f}")
    print("Lattice structure   P^2 = 3/2 on site plus two-link hops; gB on corner"
          " paths; 0 < E0 per mode < sqrt(3/2)")


# ---------------------------------------------------------------- Check 4

def band(m, eps, M):
    lam, vec = np.linalg.eigh(np.array([[m, eps], [eps, M]]))
    v = vec[:, 0]
    low = abs(v[1])
    Bnorm = np.linalg.norm(np.array([[m, eps], [eps, M]])@[0, 1]-M*np.array([0, 1]))
    close((M-lam[0])*low, eps*abs(v[0]), 1e-12)
    close(Bnorm, eps, 1e-14)
    ratio = Bnorm/((M-lam[0])*low)
    close(ratio, 1/abs(v[0]), 1e-11)
    assert ratio >= 1-1e-14 and lam[0] < lam[1]
    return lam[0]/M, low, Bnorm/M, ratio


def two_band():
    M = 1.
    print("    m/M   eps/M        r        low     Bnorm/M      ratio")
    for m in (.1, .5, .9):
        for eps in (.3, .1, 1e-2):
            r, low, b, ratio = band(m*M, eps*M, M)
            print(f"  {m:5.2f} {eps:7.3f} {r:10.6f} {low:10.6f} {b:10.3e} {ratio:10.7f}")
    print("  fixed r = 0.5, m = r M + eps^2/((1-r)M):")
    for eps in (1e-1, 1e-2, 1e-3, 1e-4):
        r0 = .5
        r, low, b, ratio = band(r0*M+eps**2/((1-r0)*M), eps*M, M)
        close(r, r0, 1e-12)
        print(f"  {'':5s} {eps:7.0e} {r:10.6f} {low:10.3e} {b:10.3e} {ratio:10.7f}")
    assert abs(ratio-1) < 1e-7 and b < 2e-4
    print("Two-band saturation   ratio = 1/|<v-,f1>| >= 1 > 2/pi, -> 1 with Bnorm -> 0 at fixed r")


# ---------------------------------------------------------------- Check 5

def laplace(t):
    """Series 1/t - 2 sum (-1)^(n+1)/(t+n pi), summed in pairs by digamma."""
    return 1/t-(digamma(t/(2*pi)+1)-digamma(t/(2*pi)+.5))/pi


def frequency_kernel():
    n = np.arange(1, 400001)
    for t in (.3, 1., 4.):
        terms = (-1.)**(n+1)/(t+n*pi)
        part = np.cumsum(terms)
        series = 1/t-(part[-1]+part[-2])
        direct = quad(lambda u: np.exp(-u*t)*np.tanh(pi*u/2), 0, np.inf,
                      epsabs=1e-13, epsrel=1e-13)[0]
        close(series, laplace(t), 1e-10)
        close(direct, laplace(t), 1e-10)
    x, w = np.polynomial.legendre.leggauss(40)
    norms = []
    for count in (1000, 4000):
        a = np.arange(count)[:, None]*pi
        t = a+(x[None, :]+1)*pi/2
        body = np.sum(w*np.abs(np.sin(t))*laplace(t))*pi/2
        norms.append(body+1/(count*pi))  # tail of (2/pi)(pi/2)/t^2
    print(f"  int |k| = {norms[-1]:.10f}   pi/2 = {pi/2:.10f}"
          f"   (cut 1000pi: {norms[0]:.10f})")
    close(norms[-1], pi/2, 1e-6)
    cut = 20.
    for nu in (1.5, 2., 3.7):
        head = quad(lambda s: np.sin(s)*np.sin(nu*s)*laplace(s), 0, cut,
                    limit=400, epsabs=1e-13, epsrel=1e-13)[0]
        tail = [quad(laplace, cut, np.inf, weight="cos", wvar=v,
                     epsabs=1e-13)[0] for v in (nu-1, nu+1)]
        transform = -1j*(head+(tail[0]-tail[1])/2)
        print(f"  nu={nu:3.1f}  transform={transform:.10f}   1/(i nu)={1/(1j*nu):.10f}")
        close(transform, 1/(1j*nu), 1e-5)
    print("Frequency kernel   series, L1 norm pi/2 and transform 1/(i nu)")


# ---------------------------------------------------------------- Check 6

def k_samples(u, d, rng):
    nu = np.linalg.norm(u)
    lead = u/nu if nu > 0 else np.eye(d)[0]
    dirs = [lead, -lead]
    if d == 3:
        g = rng.standard_normal((12, 3))
        dirs += list(g/np.linalg.norm(g, axis=1)[:, None])
    lam = np.concatenate([[0.], np.logspace(-3, 7, 500), [nu]])
    ks = [lam[:, None]*e for e in dirs]
    ks.append(u+1e-3*rng.standard_normal((20, d)))
    return np.vstack(ks)


def sheets(u0, u, s, k):
    r = np.sqrt(s+np.sum((k-u)**2, axis=1))
    return np.concatenate([u0+r, u0-r]), np.concatenate([k, k])


def admissible_scan(u0, u, s, D, M, rng):
    w, k = sheets(u0, u, s, k_samples(u, len(u), rng))
    inside = (w > D-np.linalg.norm(k, axis=1)) & (w < M)
    return not inside.any(), w


def envelope():
    rng = np.random.default_rng(5)
    for D, M in [(.3, 1.), (.6, 1.)]:
        for d in (1, 3):
            agree = adm = skip = 0
            for _ in range(3000):
                u = rng.standard_normal(d)
                u *= rng.uniform(0, 2)/np.linalg.norm(u)
                u0 = rng.uniform(-2, 1.5) if rng.random() < .5 else rng.uniform(-1, D)-np.linalg.norm(u)
                rs = rng.uniform(0, 3)
                g1, g2 = D-u0-np.linalg.norm(u), u0+rs-M
                if min(abs(g1), abs(g2)) < 2e-2:
                    skip += 1
                    continue
                claim = g1 > 0 and g2 > 0
                scan, w = admissible_scan(u0, u, rs*rs, D, M, rng)
                assert scan == claim, f"(a) fails at u0={u0}, u={u}, s={rs*rs}"
                agree += 1
                if claim:
                    adm += 1
                    slab = (w > 2*D-M+1e-12) & (w < M-1e-12)
                    assert not slab.any(), f"(b) fails at u0={u0}, u={u}, s={rs*rs}"
            print(f"  D={D} M={M} d={d}: {agree} samples agree with (a)"
                  f" ({adm} admissible, all avoid the slab; {skip} near boundary skipped)")
    print("JLD envelope   (a) admissibility criterion and (b) slab 2D-M < w < M hold")


def best_lower(kstar, D, M, rng):
    """Max of the lower sheet at k* over admissible hyperboloids."""
    d = len(kstar)

    def value(z):
        u, a, b = z[:d], z[d]**2, z[d+1]**2
        u0 = D-np.linalg.norm(u)-a
        rs = M-u0+b
        return u0-np.sqrt(rs*rs+np.sum((kstar-u)**2))

    best = None
    starts = [np.zeros(d+2), np.r_[kstar, 0, 0], np.r_[kstar/2, .1, .1]]
    starts += [rng.standard_normal(d+2) for _ in range(20)]
    for z in starts:
        res = minimize(lambda z: -value(z), z, method="Nelder-Mead",
                       options=dict(xatol=1e-12, fatol=1e-14, maxiter=20000))
        if best is None or -res.fun > value(best):
            best = res.x
    return value(best), best


def lower_bound(a, kn, D, M):
    """Bound on the lower sheet at |k| = kn, with a = D - u0 >= |u|."""
    return D-a-np.sqrt((M-D+a)**2+np.maximum(0., kn-a)**2)


def envelope_curved():
    rng = np.random.default_rng(9)
    reached = blocked = 0
    grid = np.linspace(0., 6., 6001)
    for D, M in [(.3, 1.), (.6, 1.)]:
        for kn in np.linspace(0., 6., 61):
            step = np.diff(lower_bound(grid, kn, D, M))
            assert step.max() <= 1e-14, f"bound increases in a at |k|={kn}"
            top = D-np.sqrt((M-D)**2+kn*kn)
            close(lower_bound(0., kn, D, M), top, 1e-15)
            assert top <= 2*D-M+1e-15 and (kn == 0) == (top > 2*D-M-1e-15)
        for d in (1, 3):
            e = np.eye(d)[0] if d == 1 else np.array([.6, -.48, .64])
            for kn in (0., .3, .5, 1., 2., 5.):
                kstar, top = kn*e, D-np.sqrt((M-D)**2+kn*kn)
                found = best_lower(kstar, D, M, rng)[0]
                close(found, top, 1e-7)
                # Random admissible hyperboloids obey the bound in a.
                u = rng.standard_normal((4000, d))
                u *= (rng.uniform(0, 3, 4000)/np.linalg.norm(u, axis=1))[:, None]
                a = np.linalg.norm(u, axis=1)+rng.exponential(.5, 4000)
                u0 = D-a
                rs = M-u0+rng.exponential(.5, 4000)
                gap = np.sqrt(rs*rs+np.sum((kstar-u)**2, axis=1))
                assert np.all(u0-gap <= lower_bound(a, kn, D, M)+1e-12)
                assert np.all(u0-gap <= top+1e-12) and np.all(u0+rs >= M)
                for w in (top-1e-6, top-.3, top-3.):
                    s = (D-w)**2-kn*kn
                    assert np.sqrt(s) >= M-D-1e-12
                    ok, _ = admissible_scan(D, np.zeros(d), s, D, M, rng)
                    assert ok, f"explicit hyperboloid not admissible at |k|={kn}"
                    close(D-np.sqrt(s+kn*kn), w, 1e-12)
                    reached += 1
                for w in (top+1e-3, (top+M)/2, M-1e-3):
                    assert found < w and np.all(u0-gap < w)
                    blocked += 1
    print(f"JLD envelope   (c) sup of admissible lower sheets is D - sqrt((M-D)^2+|k|^2):"
          f" {reached} targets below reached, {blocked} above not reached")


# ---------------------------------------------------------------- row sum

def row_sum():
    from fractions import Fraction as Fr
    for y in (Fr(1, 20), Fr(29, 200), Fr(1, 2)):
        closed = y**4*(3-2*y)/(1-y)**2
        assert closed <= 3*y**4/(1-y)**2
        yf = float(y)
        j = np.arange(4, 400)
        close(np.sum((j-1)*yf**j), float(closed), 1e-14)
    print("  tau      theta      alpha    2alpha       y     q_theta    q_0/tau"
          "  osc/tau  alpha_old")
    for tau in (1e-6, 1e-7, 1e-8, 1e-10):
        theta = np.log(1/(32*tau))
        kappa = .051*sqrt(tau)
        r = 16*kappa
        y = r*np.exp(theta/2)
        q_theta = 27/32+9*y**4/(1-y)**2
        q_0 = 27*tau+9*r**4/(1-r)**2
        osc = 6*r**4/(1-r)
        alpha = np.log(1/(2*kappa)-3)
        alpha_old = np.log(1/(2*(tau/48))-3)
        print(f"  {tau:.0e} {theta:9.4f} {alpha:9.4f} {2*alpha:9.4f} {y:8.5f}"
              f" {q_theta:10.6f} {q_0/tau:10.6f} {osc/tau:8.2e} {alpha_old:9.4f}")
        assert y <= .145 and q_theta < .85 and q_0 < 28*tau and osc <= 3*tau
        assert alpha < theta < 2*alpha and alpha_old > theta
    print("Row sum   closed form and bound; y <= 0.145, q_theta < 0.85,"
          " q_0 < 28 tau, osc <= 3 tau, alpha < theta < 2 alpha")


# ---------------------------------------------------------------- pair coefficient

def gammas():
    """Euclidean Hermitian chiral gammas, direction 0 is time."""
    one, zero = np.eye(2), np.zeros((2, 2))
    g = [np.block([[zero, one], [one, zero]])]
    g += [np.block([[zero, -1j*s], [1j*s, zero]]) for s in SIG]
    g = np.array(g, dtype=complex)
    for m in range(4):
        close(g[m], g[m].conj().T, 1e-15)
        for n in range(4):
            close(g[m]@g[n]+g[n]@g[m], 2*(m == n)*np.eye(4), 1e-15)
    return g


def ring_steps(o, c, s):
    """(mu, sign) steps of the loop around the unit 1-2 square at o, from corner c."""
    ring = [(o[0]+u, o[1]+v) for u, v in ((0, 0), (1, 0), (1, 1), (0, 1))]
    i, steps = ring.index(tuple(c)), []
    for k in range(4):
        a, b = ring[(i+s*k) % 4], ring[(i+s*(k+1)) % 4]
        d = (b[0]-a[0], b[1]-a[1])
        steps.append((1, d[0]) if d[0] else (2, d[1]))
    return steps


def spin_word(g, steps):
    out = np.eye(4, dtype=complex)
    for mu, sign in steps:
        out = out@(np.eye(4)-sign*g[mu])
    return out


def heisenberg():
    w = np.exp(2j*pi/3)
    X, Z = np.roll(np.eye(3), 1, axis=0), np.diag([1, w, w*w])
    G = np.array([w**a*np.linalg.matrix_power(X, b)@np.linalg.matrix_power(Z, c)
                  for a in range(3) for b in range(3) for c in range(3)])
    for h in G:
        close(h@h.conj().T, np.eye(3), 1e-14)
        close(np.linalg.det(h), 1, 1e-14)
    assert len({tuple(np.round(h, 8).ravel()) for h in G}) == 27
    return G


def pair_graph(n, g):
    """Bottom square, top square at time n, temporal line at corner (0,0).
    Returns H with the A and C links left empty, their block slices and step matrices."""
    sites = [(x, y, 0) for x, y in ((0, 0), (1, 0), (1, 1), (0, 1))]
    sites += [(x, y, n) for x, y in ((0, 0), (1, 0), (1, 1), (0, 1))]
    sites += [(0, 0, t) for t in range(1, n)]
    idx = {s: i for i, s in enumerate(sites)}
    links = []
    for t in (0, n):
        links += [((0, 0, t), 1), ((1, 0, t), 2), ((0, 1, t), 1), ((0, 0, t), 2)]
    links += [((0, 0, t), 0) for t in range(n)]
    D = 12*len(sites)
    H = np.zeros((D, D), dtype=complex)
    blk = lambda s: slice(12*idx[s], 12*idx[s]+12)
    special = {}
    for x, mu in links:
        y = tuple(x[k]+(k == (mu+2) % 3) for k in range(3))
        if (x, mu) in (((0, 0, 0), 1), ((0, 0, n), 1)):
            special[x[2]] = (blk(x), blk(y), np.eye(4)-g[mu], np.eye(4)+g[mu])
            continue
        H[blk(x), blk(y)] = np.kron(np.eye(4)-g[mu], np.eye(3))
        H[blk(y), blk(x)] = np.kron(np.eye(4)+g[mu], np.eye(3))
    return H, special[0], special[n]


def det_coefficients(Hs, J):
    """e_j of det(1 - kappa H), j <= J, from p_m = tr H^m by Newton's identities."""
    half = (J+1)//2
    pw = [Hs]
    for _ in range(half-1):
        pw.append(pw[-1]@Hs)
    p = [None]+[np.trace(P, axis1=1, axis2=2) for P in pw]
    for m in range(half+1, J+1):
        p.append(np.einsum("kij,kji->k", pw[half-1], pw[m-half-1]))
    e = [np.ones(len(Hs), dtype=complex)]
    for j in range(1, J+1):
        e.append(-sum(p[m]*e[j-m] for m in range(1, j+1))/j)
    return np.array(e)


def pair_coefficient():
    g = gammas()
    # (a) spin traces
    for mu in range(4):
        close((np.eye(4)-g[mu])@(np.eye(4)+g[mu]), np.zeros((4, 4)), 1e-15)
    corners = [(0, 0), (1, 0), (1, 1), (0, 1)]
    W = {(c, s): spin_word(g, ring_steps((0, 0), c, s)) for c in corners for s in (1, -1)}
    for w in W.values():
        close(np.trace(w), -8, 1e-13)
    up = [np.linalg.matrix_power(np.eye(4)-g[0], n) for n in range(5)]
    dn = [np.linalg.matrix_power(np.eye(4)+g[0], n) for n in range(5)]
    paths = 0
    for n in range(1, 5):
        for c in corners:
            for s0 in (1, -1):
                for sn in (1, -1):
                    tr = np.trace(W[c, s0]@up[n]@W[c, sn]@dn[n])
                    close(tr, 16*4**n*s0*sn, 1e-12)
                    paths += 1
    ratios = {}
    for n in (1, 2):
        T = {}
        for y in [(u, v) for u in (-1, 0, 1) for v in (-1, 0, 1)]:
            top = {(y[0]+u, y[1]+v) for u, v in corners}
            T[y] = sum(s0*sn*np.trace(W[c, s0]@up[n]@spin_word(g, ring_steps(y, c, sn))@dn[n])
                       for c in corners if c in top for s0 in (1, -1) for sn in (1, -1))
            want = 256*4**n*{0: 1, 1: 0, 2: -.25}[abs(y[0])+abs(y[1])]
            close(T[y], want, 1e-12)
            ratios[abs(y[0])+abs(y[1])] = T[y].real/(256*4**n)
        close(sum(T.values()), 0, 1e-10)
        for k in np.random.default_rng(7).uniform(-pi, pi, (5, 2)):
            fourier = sum(t*np.cos(k@np.array(y)) for y, t in T.items())
            close(fourier, 256*4**n*(1-np.cos(k[0])*np.cos(k[1])), 1e-11)
    print(f"Pair coefficient   spin trace 16*4^n*s0*sn on {paths} paths; T(y) = 256*4^n*"
          f"({ratios[0]:g}, {ratios[1]:g}, {ratios[2]:g}) at centre, edge, diagonal;"
          f" sum_y T = 0, Fourier sum 256*4^n*(1 - cos k1 cos k2)")
    # (b) SU(3) integrals
    a, b = np.meshgrid(*2*[np.linspace(0, 2*pi, 30, endpoint=False)], indexing="ij")
    z = np.exp(1j*np.array([a, b, -a-b]))
    dens = np.prod([abs(z[j]-z[k])**2 for j, k in ((0, 1), (0, 2), (1, 2))], axis=0)
    dens /= dens.sum()
    t = z.sum(axis=0)
    moments = [np.sum(dens*f) for f in (abs(t)**2, t**2, t.imag**2, t.imag*t.real**2)]
    for got, want in zip(moments, (1, 0, .5, 0)):
        close(got, want, 1e-13)
    G = heisenberg()
    d = np.eye(3)
    res11 = abs(np.einsum("gab,gcd->abcd", G, G.conj())/27
                - np.einsum("ac,bd->abcd", d, d)/3).max()
    res10 = abs(G.mean(axis=0)).max()
    res20 = abs(np.einsum("gab,gcd->abcd", G, G)/27).max()
    rng = np.random.default_rng(11)
    A, B = (rng.standard_normal((2, 3, 3))+1j*rng.standard_normal((2, 3, 3)))
    resAB = abs(np.mean([np.trace(A@h@B@h.conj().T) for h in G])-np.trace(A)*np.trace(B)/3)
    for name, r in (("(1,1)", res11), ("(1,0)", res10), ("(2,0)", res20), ("tr AgBg+", resAB)):
        below(f"Heisenberg {name}", r, 1e-13)
    print(f"{'':19s}Haar moments {', '.join(f'{round(m.real, 12)+0:g}' for m in moments)};"
          f" Heisenberg-27 residuals (1,1) {res11:.1e}, (1,0) {res10:.1e}, (2,0) {res20:.1e},"
          f" tr(A g B g^+) {resAB:.1e}")
    # (c) end-to-end coefficient
    B_im = G.trace(axis1=1, axis2=2).imag/3
    lead, lower = {}, {}
    for n in (1, 2):
        H0, (xa, ya, Pa, Ma), (xc, yc, Pc, Mc) = pair_graph(n, g)
        J = 8+2*n
        acc = np.zeros(J+1, dtype=complex)
        for i, Am in enumerate(G):
            Hs = np.repeat(H0[None], 27, axis=0)
            Hs[:, xa, ya] = np.kron(Pa, Am)
            Hs[:, ya, xa] = np.kron(Ma, Am.conj().T)
            Hs[:, xc, yc] = np.einsum("st,kab->ksatb", Pc, G).reshape(27, 12, 12)
            Hs[:, yc, xc] = np.einsum("st,kba->ksatb", Mc, G.conj()).reshape(27, 12, 12)
            e = det_coefficients(Hs, J)
            acc += (B_im[i]*B_im[None, :]*e).sum(axis=1)
        acc /= 729
        want = 16/27*4**n
        lead[n], lower[n] = acc[J], abs(acc[:J]).max()/want
        assert abs(acc[J].imag) < 1e-9*want and acc[J].real > 0
        close(acc[J].real, want, 1e-9)
        below(f"lower orders n={n}", lower[n], 1e-9)
    c1, c2 = 4*lead[1].real, 4*lead[2].real
    close(c1, 256/27, 1e-9)
    close(c2, 1024/27, 1e-9)
    print(f"{'':19s}det coefficient: n=1 {lead[1].real:.7f} (64/27), n=2 {lead[2].real:.7f}"
          f" (256/27); lower orders < {max(lower.values()):.1e} relative; four corners"
          f" c_1 = {c1:.7f} (256/27), c_2 = {c2:.7f} (1024/27), c_2/c_1 = {c2/c1:.9f}")
    # (d) arithmetic used in the note
    from math import log
    close(9*.4**4/(1-.4)**2, .64, 1e-12)
    assert 27/1600*20+.64 < 1
    r = .16
    assert 9*r**4/(1-r)**2 < .01
    assert 8*1.5*5.5/(1-.01) < 70
    assert 70/(1024/27) < 2 and 70/(20*256/27) < 1
    assert 5.99 < 2*log(20) < 6.
    kappa = 1e-3
    rate = 2*log(1/(2*kappa))-2*log(1/(2*kappa)-3)
    assert abs(rate-(12*kappa+36*kappa**2)) < 1e-4
    close(rate, -2*log(1-6*kappa), 1e-12)
    print(f"{'':19s}arithmetic: 9 r^4/(1-r)^2 = 0.64 at r = 0.4; 0.3375 + 0.64 < 1;"
          f" {9*r**4/(1-r)**2:.5f} < 0.01 at r = 0.16; {8*1.5*5.5/.99:.3f} < 70;"
          f" 70/c_2 = {70/(1024/27):.4f} < 2; 2 log 20 = {2*log(20):.5f};"
          f" pair rate - 2 alpha = {rate:.7f} = -2 log(1 - 6 kappa)")


# ---------------------------------------------------------------- Check 7

def masses():
    m = MASS

    def C(P, V):
        return (m[P]+3*m[V])/4

    rows = {
        "ud->sbar": [("charm", "Lambda_c", "Ds", "Dsst"),
                     ("bottom", "Lambda_b", "Bs", "Bsst"),
                     ("light", "p", "K_pm", "Kst_pm")],
        "ds->ubar": [("charm", "Xi_c_zero", "D0", "Dst0"),
                     ("bottom", "Xi_b_minus", "B_pm", "Bst")],
        "su->dbar": [("charm", "Xi_c_plus", "D_pm", "Dst_pm"),
                     ("bottom", "Xi_b_zero", "B0", "Bst")],
    }
    delta = {}
    for kind, items in rows.items():
        for flav, bar, P, V in items:
            delta[kind, flav] = m[bar]-C(P, V)
            print(f"  Delta[{kind}] {flav:6s} {bar:10s} - C({P},{V}) ="
                  f" {m[bar]:9.3f} - {C(P, V):9.4f} = {delta[kind, flav]:9.4f} MeV")
    for kind in rows:
        print(f"  Delta[{kind}] charm - bottom = "
              f"{delta[kind, 'charm']-delta[kind, 'bottom']:9.4f} MeV")
    for flav in ("charm", "bottom"):
        print(f"  Delta[ds->ubar] - Delta[ud->sbar] ({flav}) = "
              f"{delta['ds->ubar', flav]-delta['ud->sbar', flav]:9.4f} MeV")
    pm, mu, e = m["pi_pm"], m["mu"], m["e"]
    print(f"  pi+mu = {pm+mu:.7f}   pi+e = {pm+e:.8f}   pi-mu = {pm-mu:.7f}"
          f"   (pi-mu)/(pi+mu) = {(pm-mu)/(pm+mu):.9f}   Lambda/2 = {m['Lambda']/2:.4f}")
    order = [("ud->sbar", "charm"), ("ud->sbar", "bottom"), ("ud->sbar", "light"),
             ("ds->ubar", "charm"), ("ds->ubar", "bottom"),
             ("su->dbar", "charm"), ("su->dbar", "bottom")]
    table = [210.2, 216.3, 145.9, 499.1, 483.6, 492.7, 478.2]
    for key, want in zip(order, table):
        assert abs(delta[key]-want) < .06, f"Delta{key} = {delta[key]:.4f}, table {want}"
    for kind, cap in (("ud->sbar", 6.2), ("ds->ubar", 16.), ("su->dbar", 16.)):
        split = abs(delta[kind, "charm"]-delta[kind, "bottom"])
        assert split < cap, f"{kind} charm-bottom {split:.4f} >= {cap}"
    for flav in ("charm", "bottom"):
        gap = delta["ds->ubar", flav]-delta["ud->sbar", flav]
        assert 267 <= gap <= 289, f"Delta[ds]-Delta[ud] ({flav}) = {gap:.4f}"
    assert abs(pm+mu-245.23) < .01, f"pi+mu = {pm+mu:.5f}"
    assert abs(pm+e-140.08) < .01, f"pi+e = {pm+e:.5f}"
    assert abs((pm-mu)/(pm+mu)-.138) < .001, f"ratio = {(pm-mu)/(pm+mu):.6f}"
    print("Mass arithmetic   table of gluon-cause.md (16) and the window sums reproduced")


CHECKS = [matter_algebra, matter_ground, link_identity, lattice_structure, two_band,
          frequency_kernel, envelope, envelope_curved, row_sum, pair_coefficient, masses]


def main():
    start, failed = time.time(), []
    for check in CHECKS:
        try:
            check()
        except AssertionError as err:
            failed.append(check.__name__)
            print(f"FAIL {check.__name__}: {err}")
    passed = len(CHECKS)-len(failed)
    print(f"{passed}/{len(CHECKS)} checks passed in {time.time()-start:.1f} s"
          + (f"; failed: {', '.join(failed)}" if failed else ""))
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
