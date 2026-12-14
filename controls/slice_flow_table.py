"""Tables of the stored one-slice flow runs of controls/slice_flow.py.

Reads the JSON files that slice_flow.py writes (default directory controls/data/slice_flow, or
the directory given as the first argument): calib_* (weak coupling) and flow_* (pairs (N, beta)
at a fixed physical box, with flow radius sqrt(8t) a fixed fraction of L = N). With jackknife
errors over the replicas it tabulates the energy per site e, the connected slice-sum correlator
C(tau), chi = C(0), rho = C(tau)/C(0), E2 = t^2 e, X = t^(5/2) chi, Rchi = X/E2^2, the second
difference D2 = rho(n) - 2 rho(2n) + rho(3n) (n = N/8) and meff L = 8 log(rho(N/8)/rho(N/4)).
Each quantity is printed next to its leading-order lattice value on the same lattice (the
primary reference), the box-matched large-N limit of that value and the infinite-volume
continuum free (two-gluon) form, followed by a lower bound on the weight of the one-slice
source in an energy band. Cross-lattice tables give N^4 e, N^5 chi, rho at common tau/L and
cosh effective masses. Table 4 is the least band weight over all probability measures mu on
x = wL in [0, inf] with |sum mu kappa_tau - rho(tau)| <= z sigma(tau), tau = 1..N/2, where
kappa_tau(w) = (e^{-w tau} + e^{-w(N - tau)})/(1 + e^{-wN}) (positivity of the transfer matrix);
the number printed is a dual certificate checked on a fine grid (needs SciPy). Calibration
(calib_*): for N >= 16 every flow time is asserted; on smaller tori only t = 0, because there
the zero-momentum modes escape the flow. The script tabulates stored Monte Carlo output and
leading-order formulas. It runs no simulation, and nothing here proves a statement about the
continuum theory. Ends with "pass" when the sanity assertions hold.

Leading order. The flowed linear field has per-colour propagator g0^2 delta_ij D(k; tau) between
slices, D(k; tau) = (1/N) sum_k3 cos(k3 tau)/(khat^2 + khat3^2)
              = (exp(-m tau) + exp(-m(N - tau)))/(2 sinh m (1 - exp(-m N))),  4 sinh^2(m/2) = khat^2,
and the slice energy is the quadratic form S = (1/2) N^-3 sum_k A(-k)^T M(k) A(k) per colour,
M = sum_{i<j} w_ij v_ij v_ij^T, v_ij = khat_i e_j - khat_j e_i (M khat = 0, so only the transverse
part, damped by exp(-t khat^2), enters), w = 1 (plaquette) or cos^2(k_i/2) cos^2(k_j/2) (clover).
Wick's theorem for the mean and for the covariance of two such forms (the two pairings k' = -k
and k' = k each give tr M^2) yields, with n_c = 8 and g0^2 = 6/beta,
  e_LO = n_c g0^2 N^-3 sum_k (1/2) tr M exp(-2t khat^2) D(k; 0),
  C_LO(tau) = n_c g0^4 N^-3 sum_k (1/2) tr M^2 exp(-4t khat^2) D(k; tau)^2.
Continuum: t^2 e -> n_c g^2/(32 pi^2), t^(5/2) chi -> 3 n_c g^4/(2048 pi^(3/2)), Rchi -> 3 pi^(5/2)/16,
rho(tau) -> I(tau)/I(0), I(tau) = int_0^inf k^4 exp(-4t k^2 - 2k tau) dk.
"""
import glob
import json
import os
import re
import sys
from fractions import Fraction
from functools import lru_cache

import numpy as np

NC = 8
RCHI_FREE = 3*np.pi**2.5/16
FRACS = ((1, 8), (1, 4), (3, 8), (1, 2))
BANDS = ((2, 64), (4, 64), (4, 32), (4, 16), (6, 24))
ZS = (2, 3)
# (x0, x1) in units of 1/L for the production family: x0 = N a M of the lightest A1++ glueball, x1 = the
# lowest excited level, the smaller of N a M of the first excited A1++ glueball and the free two-torelon
# level 2(sigma L^2 - pi/3) = 18.0 at L sqrt(sigma) = 3.17. Infinite-volume values from Athenodorou and
# Teper, arXiv:2007.06422, Table 1 and Tables 7-12, interpolated linearly in beta between their
# neighbouring couplings.
# Cubic interpolation in beta of the plaquettes of Athenodorou and Teper, arXiv:2007.06422, Table 1,
# on larger lattices.
REF_PLAQUETTE = {(8, 5.7): 0.54915, (12, 5.8905): 0.58060, (16, 6.0519): 0.59924, (24, 6.323): 0.62435}
REF_LEVELS = {(8, 5.7): (7.85, 15.0), (12, 5.8905): (9.64, 16.3), (16, 6.0519): (10.34, 18.0),
              (24, 6.323): (10.50, 18.0)}
PLANES = ((0, 1), (0, 2), (1, 2))


@lru_cache(None)
def forms(N):
    """khat^2 and, for d = P, C, (1/2) tr M and (1/2) tr M^2 over the spatial momenta k != 0."""
    k = 2*np.pi*np.arange(N)/N
    kk = np.stack(np.meshgrid(k, k, k, indexing="ij")).reshape(3, -1)[:, 1:]
    kh, c2 = 2*np.sin(kk/2), np.cos(kk/2)**2
    out = []
    for clover in (False, True):
        M = np.zeros((kh.shape[1], 3, 3))
        for i, j in PLANES:
            v = np.zeros((kh.shape[1], 3))
            v[:, j], v[:, i] = kh[i], -kh[j]
            w = c2[i]*c2[j] if clover else np.ones(kh.shape[1])
            M += w[:, None, None]*v[:, :, None]*v[:, None, :]
        assert np.abs(np.einsum("nij,jn->ni", M, kh)).max() < 1e-12, "M khat != 0"
        out.append((.5*np.einsum("nii->n", M), .5*np.einsum("nij,nji->n", M, M)))
    return (kh**2).sum(0), out


@lru_cache(None)
def lo(N, t, d, taus=None):
    """e_LO/g0^2 and C_LO(tau)/g0^4 for tau in taus (default 0..N/2) on the N^3 x N lattice;
    D(k; tau) in closed form."""
    s, fm = forms(N)
    h1, h2 = fm[d]
    m = 2*np.arcsinh(np.sqrt(s)/2)
    D = lambda x: (np.exp(-m*x) + np.exp(-m*(N - x)))/(2*np.sinh(m)*(1 - np.exp(-m*N)))
    w = h2*np.exp(-4*t*s)
    e = NC*(h1*np.exp(-2*t*s)*D(0)).sum()/N**3
    C = np.array([NC*(w*D(x)**2).sum()/N**3 for x in (range(N//2 + 1) if taus is None else taus)])
    return e, C


def large_n(run, big=96):
    """Box-matched large-N limit of the P-form LO at the flow radii of run: for each f >= 1,
    rho_LO at tau/L = 0, 1/8, ..., 1/2, Rchi_LO and D2_LO on the big^4 lattice, t = (big/N)^2 t_N."""
    out = {}
    for f, t in enumerate(run["t"][1:], 1):
        tb = (big/run["N"])**2*t
        e, C = lo(big, tb, 0, tuple(big*j//8 for j in range(5)))
        rho = C/C[0]
        out[f] = (rho, C[0]/(tb**1.5*e**2), rho[1] - 2*rho[2] + rho[3])
    return out


def lo_shape(N, t, d):
    """Coupling-free LO quantities: rho_LO(tau), Rchi_LO, D2_LO (nan unless 8 | N)."""
    e, C = lo(N, t, d)
    rho = C/C[0]
    rchi = C[0]/(t**1.5*e**2) if t > 0 else np.nan
    return rho, rchi, d2(rho, N)


def d2(rho, N):
    n = N//8
    return rho[n] - 2*rho[2*n] + rho[3*n] if N % 8 == 0 else np.nan


Q = np.linspace(0, 8, 16001)


def rho_free(x):
    """I(tau)/I(0) of the continuum two-gluon form at x = tau/sqrt(t)."""
    i = lambda y: np.trapezoid(Q**4*np.exp(-4*Q**2 - 2*Q*y), Q)
    return i(x)/i(0)


def d2_free(N, t):
    n = N/8
    return sum(c*rho_free(j*n/np.sqrt(t)) for c, j in ((1, 1), (-2, 2), (1, 3)))


def means(blocks):
    """Per-replica means of the offset-subtracted sbar and g over all blocks."""
    cnt, sb, g = blocks
    return {"R": len(sb), "M": int(cnt.sum()), "sbar": sb.sum(1)/cnt.sum(), "g": g.sum(1)/cnt.sum()}


def load(path):
    d = json.load(open(path))
    p = d["params"]
    if np.sum(d["sums"]["count"]) <= 0:
        raise ValueError("count is zero")
    blocks = (np.asarray(d["sums"]["count"], float), np.asarray(d["sums"]["sbar"], float),
              np.asarray(d["sums"]["g"], float))
    return dict({"name": os.path.basename(path), "kind": os.path.basename(path).split("_")[0],
                 "N": int(p["side"]), "beta": float(p["beta"]), "params": p,
                 "eps": d.get("eps"), "steps": d.get("steps"),
                 "diag": None if d.get("diag") is None else np.asarray(d["diag"], float),
                 "t": np.asarray(d["flow_times"], float), "sref": np.asarray(d["sref"], float),
                 "blocks": blocks}, **means(blocks))


def merge(runs):
    """Merge runs whose names differ only by a trailing _s<k>: the replicas are concatenated after
    re-referencing every later file to the first file's sref (delta = sref_first - sref_this):
    sbar -> sbar - count delta, g -> g - 2 delta sbar + count delta^2, per replica and block."""
    groups = {}
    for r in runs:
        groups.setdefault(re.sub(r"_s\d+\.json$", ".json", r["name"]), []).append(r)
    out = []
    for group in groups.values():
        first = group[0]
        if len(group) > 1:
            cnt, sb0, g0 = first["blocks"]
            sbs, gs = [sb0], [g0]
            for r in group[1:]:
                for key in ("side", "beta", "flow_times", "eps_max", "blocks", "measurements", "gap", "nor"):
                    assert r["params"][key] == first["params"][key], (r["name"], key)
                c, sb, g = r["blocks"]
                assert np.array_equal(c, cnt) and np.array_equal(r["t"], first["t"]) and \
                    r["eps"] == first["eps"] and r["steps"] == first["steps"], r["name"]
                d, cb = first["sref"] - r["sref"], c[None, :, None, None]
                sbs.append(sb - cb*d)
                gs.append(g - 2*d[..., None]*sb[..., None] + cb[..., None]*d[..., None]**2)
            blocks = (cnt, np.concatenate(sbs), np.concatenate(gs))
            diag = None if any(r["diag"] is None for r in group) else np.concatenate([r["diag"] for r in group])
            first = dict(first, blocks=blocks, diag=diag, **means(blocks))
            print(f"merged {', '.join(r['name'] for r in group)}: {first['R']} replicas")
        out.append(first)
    return out


def derive(run, sbar, g):
    N, t = run["N"], run["t"][:, None]
    e = (run["sref"] + sbar)/N**3
    C = (g - sbar[..., None]**2)/N**3
    rho = C/C[..., :1]
    E2, X = t**2*e, t**2.5*C[..., 0]
    out = {"e": e, "chi": C[..., 0], "rho": rho, "E2": E2, "X": X, "Rchi": X/E2**2,
           "chi_e2": C[..., 0]/e**2}
    if N % 8 == 0:
        n = N//8
        out["D2"] = rho[..., n] - 2*rho[..., 2*n] + rho[..., 3*n]
        r1, r2 = rho[..., n], rho[..., 2*n]
        out["meff"] = np.where((r1 > 0) & (r2 > 0), 8*np.log(np.abs(r1/r2)), np.nan)
    return out


def estimates(run):
    """{name: (value, jackknife error)} from the replica means and leave-one-replica-out means."""
    sb, g, R = run["sbar"], run["g"], run["R"]
    sm = [(sb.mean(0), g.mean(0))] + [((sb.sum(0) - sb[i])/(R - 1), (g.sum(0) - g[i])/(R - 1))
                                      for i in range(R)]
    with np.errstate(divide="ignore", invalid="ignore"):
        vals = [derive(run, *a) for a in sm]
    out = {k: (vals[0][k], np.sqrt((R - 1)*np.array([v[k] for v in vals[1:]]).var(0)))
           for k in vals[0]}
    out["rho_samples"] = np.array([v["rho"] for v in vals])
    return out


def jack(vals):
    """Value and jackknife error from (R+1, ...) samples; nan where any sample is nan."""
    v, R = vals[0], len(vals) - 1
    err = np.sqrt((R - 1)*vals[1:].var(0))
    bad = np.isnan(vals).any(0)
    return np.where(bad, np.nan, v), np.where(bad, np.nan, err)


def fmt(v, e, d=4):
    if not np.isfinite(v):
        return "-"
    return f"{v:.{d}f}(" + (f"{e*10**d:.0f})" if np.isfinite(e) else "?)")


def num(v, d=4):
    return f"{v:.{d}f}" if np.isfinite(v) else "-"


def fmtg(v, e):
    """Value(error) with two significant digits of the error."""
    if not (np.isfinite(v) and np.isfinite(e) and e > 0):
        return "-" if not np.isfinite(v) else f"{v:.4g}"
    return fmt(v, e, int(min(8, max(0, 1 - np.floor(np.log10(e))))))


def calibration(run, est):
    """Rows of ratios to LO; returns (failures, [(check, |deviation|, tolerance)])."""
    N, g2 = run["N"], 6/run["beta"]
    print(f"\nCalibration {run['name']}: N = {N}, beta = {run['beta']:g}, g0^2 = {g2:.4f}, "
          f"R = {run['R']}, M = {run['M']}; ratios to leading order on the same lattice; "
          f"q = (chi/chi_LO)/(e/e_LO)^2 is coupling independent")
    if N < 16:
        print("  On this small torus the zero-momentum modes are not suppressed by the flow and "
              "dominate at large flow time; only t = 0 is asserted.")
    bad, checks = [], []
    for f, t in enumerate(run["t"]):
        for d, dn in enumerate("PC"):
            eLO, CLO = lo(N, t, d)
            re = est["e"][0][f, d]/(g2*eLO), est["e"][1][f, d]/(g2*eLO)
            rc = est["chi"][0][f, d]/(g2**2*CLO[0]), est["chi"][1][f, d]/(g2**2*CLO[0])
            q = (v*eLO**2/CLO[0] for v in (est["chi_e2"][0][f, d], est["chi_e2"][1][f, d]))
            rho, erho = est["rho"][0][f, d], est["rho"][1][f, d]
            cols = " ".join(f"{fmt(rho[k], erho[k], 3):>10}/{CLO[k]/CLO[0]:.3f}"
                            for k in range(1, N//2 + 1))
            print(f"  t={t:6.3f} {dn}: e/e_LO {fmt(*re):>11}  chi/chi_LO {fmt(*rc):>11}  q {fmt(*q):>11}  "
                  f"rho/rho_LO(tau=1..{N//2}) {cols}")
            for name, r in (("e/e_LO", re[0]), ("chi/chi_LO", rc[0])):
                for factor in (2, 4, 8, .5):
                    if abs(r/factor - 1) < .15:
                        print(f"  *** {name} at t = {t:g}, {dn} is close to a factor {factor:g}: {r:.4f} ***")
            if N >= 16:
                rows = [("e/e_LO", re[0] - 1, .10), ("chi/chi_LO", rc[0] - 1, .25)] + \
                       [(f"rho({k})", rho[k] - CLO[k]/CLO[0], .03) for k in (1, 2)]
            else:
                rows = [("e/e_LO", re[0] - 1, .02), ("chi/chi_LO", rc[0] - 1, .10)] if t == 0 else []
            for name, dev, tol in rows:
                checks.append((f"{run['name']} t={t:g} {dn} {name}", abs(dev), tol))
                if not abs(dev) < tol:
                    bad.append(f"{run['name']} t={t:g} {dn} {name}: deviation {dev:+.4f}, tolerance {tol}")
    return bad, checks


def ref_plaquette(r):
    return next((v for (n, b), v in REF_PLAQUETTE.items() if n == r["N"] and abs(b - r["beta"]) <= 1e-6), None)


def table0(runs):
    print("\nTable 0  unflowed plaquette Re tr U_p/3 (per-replica means, standard error over replicas); "
          "reference: Athenodorou and Teper, arXiv:2007.06422, interpolated; diff = mean of the two "
          "orientations minus reference, units of 1e-5")
    print(f"  {'N':>3} {'beta':>7} {'R':>4} {'spatial':>13} {'temporal':>13} {'reference':>9} {'diff':>9}")
    for r in runs:
        if r["diag"] is None:
            print(f"  {r['N']:3} {r['beta']:7.4f} {r['R']:4}   no diag stored")
            continue
        m, e = r["diag"].mean(0), r["diag"].std(0, ddof=1)/np.sqrt(len(r["diag"]))
        ref = ref_plaquette(r)
        both = r["diag"].mean(1)
        tail = "" if ref is None else (f" {ref:9.5f} {fmt((both.mean() - ref)*1e5, both.std(ddof=1)/np.sqrt(len(both))*1e5, 1):>9}")
        print(f"  {r['N']:3} {r['beta']:7.4f} {r['R']:4} {fmt(m[0], e[0], 6):>13} {fmt(m[1], e[1], 6):>13}" + tail)


def table1(runs, ests, big):
    print(f"\nTable 1  equal-time quantities at fixed sqrt(8t)/L; Rchi_LO on the same lattice "
          f"(primary reference); free, infinite volume: Rchi = 3 pi^(5/2)/16 = {RCHI_FREE:.4f}")
    print(f"  box-matched large-N limit of Rchi_LO (P, N = 96 at the same sqrt(8t)/L): "
          + ", ".join(f"f={f}: {v[1]:.4f}" for f, v in big.items()))
    print(f"{'f':>2} {'N':>3} {'beta':>7} {'t':>7} {'E2_P':>13} {'E2_C':>13} {'X_P':>13} "
          f"{'X_C':>13} {'Rchi_P':>12} {'Rchi_C':>12} {'LO_P':>7} {'LO_C':>7}")
    for f in (1, 2, 3):
        for r, s in zip(runs, ests):
            if f >= len(r["t"]):
                continue
            t = r["t"][f]
            q = [fmt(s[k][0][f, d], s[k][1][f, d], 5 if k != "Rchi" else 3)
                 for k in ("E2", "X", "Rchi") for d in (0, 1)]
            lo_r = [num(lo_shape(r["N"], t, d)[1], 3) for d in (0, 1)]
            print(f"{f:2} {r['N']:3} {r['beta']:7.4f} {t:7.4f} " + " ".join(f"{c:>13}" for c in q[:4])
                  + " " + " ".join(f"{c:>12}" for c in q[4:]) + " " + " ".join(f"{c:>7}" for c in lo_r))


def table2(runs, ests, big):
    print("\nTable 2  rho(tau) = C(tau)/C(0) at fixed tau/L; LO_P = rho_LO(P) on the same lattice "
          "(primary reference); free inf.vol = continuum I(tau)/I(0), infinite volume, same tau/sqrt(t)")
    print("  box-matched large-N limit of rho_LO (P, N = 96 at the same sqrt(8t)/L), tau/L = 1/8, 1/4, 3/8, 1/2: "
          + "; ".join(f"f={f}: " + " ".join(f"{x:.4f}" for x in v[0][1:]) for f, v in big.items()))
    print(f"{'f':>2} {'N':>3} {'tau/L':>5} {'tau':>3} {'rho_P':>12} {'rho_C':>12} {'LO_P':>7} "
          f"{'free inf.vol':>12}")
    for f in (0, 1, 2, 3):
        for r, s in zip(runs, ests):
            N = r["N"]
            if f >= len(r["t"]):
                continue
            t = r["t"][f]
            for a, b in FRACS:
                if (a*N) % b:
                    continue
                tau = a*N//b
                free = rho_free(tau/np.sqrt(t)) if t > 0 else np.nan
                print(f"{f:2} {N:3} {f'{a}/{b}':>5} {tau:3} {fmt(s['rho'][0][f, 0, tau], s['rho'][1][f, 0, tau]):>12} "
                      f"{fmt(s['rho'][0][f, 1, tau], s['rho'][1][f, 1, tau]):>12} "
                      f"{num(lo_shape(N, t, 0)[0][tau]):>7} {num(free):>12}")


def table3(runs, ests, big):
    print("\nTable 3  D2 = rho(N/8) - 2 rho(N/4) + rho(3N/8) and meff L = 8 log(rho(N/8)/rho(N/4)); "
          "LO_P on the same lattice (primary reference); free inf.vol = continuum, infinite volume")
    print("  box-matched large-N limit of D2_LO (P, N = 96): "
          + ", ".join(f"f={f}: {v[2]:.4f}" for f, v in big.items()))
    print(f"{'f':>2} {'N':>3} {'D2_P':>12} {'D2_C':>12} {'LO_P':>7} {'free inf.vol':>12} "
          f"{'meffL_P':>11} {'meffL_C':>11}")
    for f in (0, 1, 2, 3):
        for r, s in zip(runs, ests):
            N = r["N"]
            if N % 8 or f >= len(r["t"]):
                continue
            t = r["t"][f]
            print(f"{f:2} {N:3} {fmt(s['D2'][0][f, 0], s['D2'][1][f, 0]):>12} "
                  f"{fmt(s['D2'][0][f, 1], s['D2'][1][f, 1]):>12} {num(lo_shape(N, t, 0)[2]):>7} "
                  f"{num(d2_free(N, t) if t > 0 else np.nan):>12} "
                  f"{fmt(s['meff'][0][f, 0], s['meff'][1][f, 0], 2):>11} "
                  f"{fmt(s['meff'][0][f, 1], s['meff'][1][f, 1], 2):>11}")


def multiplier(kl):
    """m(k) for u = L/8, 2s = u, as a function of k L."""
    return (np.exp(-kl/8) + np.exp(-5*kl/8))*(1 - np.exp(-kl/8))**2


def band_weight(runs, ests):
    print("\nBand weight  lower bound on the weight of a unit one-slice source (P) in "
          "k L in [k0 L, k1 L], from D2_P - 2 sigma; m(k) = [e^{-2sk} + e^{-(L-2s-2u)k}](1 - e^{-uk})^2, "
          "2s = u = L/8")
    bands = [(2, 64), (4, 64)]
    sups = {b: multiplier_sups(b) for b in bands}
    for b, (lo_, hi, mid) in sups.items():
        print(f"  [{b[0]}, {b[1]}]: sup m below {lo_:.5f}, above {hi:.5f}, inside {mid:.5f}")
    print(f"{'f':>2} {'N':>3} {'D2_P - 2sd':>11} " + " ".join(f"{f'[{a},{b}]':>9}" for a, b in bands))
    for f in (1, 2, 3):
        for r, s in zip(runs, ests):
            if r["N"] % 8 or f >= len(r["t"]):
                continue
            low = s["D2"][0][f, 0] - 2*s["D2"][1][f, 0]
            w = [(low - a - b)/c for a, b, c in sups.values()]
            cells = ["-" if not np.isfinite(x) else f"{x:.4f}" if x > 0 else "none" for x in w]
            print(f"{f:2} {r['N']:3} {num(low, 5):>11} " + " ".join(f"{c:>9}" for c in cells))


def columns(runs):
    return " ".join(f"{f'N={r['N']}':>14}" for r in runs)


def table1b(runs, ests):
    print("\nTable 1b  equal-time quantities in box units: N^4 e and N^5 chi")
    for d, dn in enumerate("PC"):
        for key, p, name in (("e", 4, "N^4 e"), ("chi", 5, "N^5 chi")):
            print(f"  {name}_{dn:<3} " + columns(runs))
            for f in range(4):
                cells = [fmtg(s[key][0][f, d]*r["N"]**p, s[key][1][f, d]*r["N"]**p)
                         if f < len(r["t"]) else "-" for r, s in zip(runs, ests)]
                print(f"  f={f:<8} " + " ".join(f"{c:>14}" for c in cells))


def table2b(runs, ests):
    print("\nTable 2b  rho at common tau/L (blank: tau not on the lattice)")
    fr_all = sorted({Fraction(k, r["N"]) for r in runs for k in range(1, r["N"]//2 + 1)})
    fr_c = [Fraction(a, b) for a, b in FRACS]
    for d, dn, frs in ((0, "P", fr_all), (1, "C", fr_c)):
        for f in range(4):
            print(f"  rho_{dn} f={f} tau/L " + columns(runs))
            for q in frs:
                cells = []
                for r, s in zip(runs, ests):
                    tau = q*r["N"]
                    cells.append("" if tau.denominator != 1 or f >= len(r["t"]) else
                                 fmt(s["rho"][0][f, d, int(tau)], s["rho"][1][f, d, int(tau)]))
                print(f"  {str(q):>17} " + " ".join(f"{c:>14}" for c in cells))


def cosh_mass(rho, N):
    """m L from rho(tau)/rho(tau+1) = cosh(m(N/2-tau))/cosh(m(N/2-tau-1)), tau = 1..N/2-1, by
    bisection on the last axis of rho; nan where rho <= 0 or the ratio is <= 1."""
    a = N/2 - np.arange(1, N//2)
    r1, r2 = rho[..., 1:N//2], rho[..., 2:N//2 + 1]
    ok = (r1 > 0) & (r2 > 0) & (r1 > r2)
    with np.errstate(divide="ignore", invalid="ignore"):
        lr = np.log(np.where(ok, r1/r2, 2.))
    lc = lambda y: y + np.log1p(np.exp(-2*y))          # log cosh y + log 2
    lo_, hi = np.zeros_like(lr), lr + 1                  # log ratio >= m - log 2
    for _ in range(100):
        mid = (lo_ + hi)/2
        low = lc(mid*a) - lc(mid*(a - 1)) < lr
        lo_, hi = np.where(low, mid, lo_), np.where(low, hi, mid)
    return np.where(ok, N*(lo_ + hi)/2, np.nan)


def table3b(runs, ests, bad):
    print("\nTable 3b  cosh effective mass m L (P) between tau and tau+1, labelled tau/L-(tau+1)/L")
    thr = {r["N"]: 4*r["N"]*np.arcsinh(np.sin(np.pi/r["N"])) for r in runs}
    print("  lowest LO level x_thr = 2 m(k_min) N = 4 N asinh(sin(pi/N)): "
          + ", ".join(f"N={N}: {x:.3f}" for N, x in sorted(thr.items())))
    for N, x in thr.items():
        xmin = lo_measure(N, 0.)[0].min()
        if not abs(xmin - x) <= 1e-10:
            bad.append(f"x_thr(N={N}) = {x:.12f} differs from the smallest LO atom {xmin:.12f}")
    rows = sorted({(Fraction(2*k + 1, 2*r["N"]), k, r["N"]) for r in runs for k in range(1, r["N"]//2)})
    masses = [jack(cosh_mass(s["rho_samples"][:, :, 0], r["N"])) for r, s in zip(runs, ests)]
    for f in range(4):
        print(f"  f={f} {'':>13} " + columns(runs))
        for _, k, N in rows:
            cells = [fmt(m[0][f, k - 1], m[1][f, k - 1], 2) if r["N"] == N and f < len(r["t"]) else ""
                     for r, m in zip(runs, masses)]
            print(f"  {k/N:.3f}-{(k + 1)/N:.3f} {'':>5} " + " ".join(f"{c:>14}" for c in cells))


@lru_cache(None)
def multiplier_sups(band):
    """Suprema of the second-difference multiplier m(kL) below, above and inside the band."""
    kl = np.linspace(0, 4000, 2000001)
    m = multiplier(kl)
    return m[kl < band[0]].max(), m[kl > band[1]].max(), m[(kl >= band[0]) & (kl <= band[1])].max()


def kappa(x, N):
    """kappa_tau(x/N) for tau = 1..N/2, shape (len(x), N/2)."""
    x, t = np.asarray(x, float)[:, None], np.arange(1, N//2 + 1)[None, :]
    return (np.exp(-x*t/N) + np.exp(-x*(N - t)/N))/(1 + np.exp(-x))


@lru_cache(None)
def lp_grid(N, band):
    k0, k1 = band
    x = np.unique(np.concatenate([[0.], np.geomspace(1e-3, 80*N, 1200),
                                  [k0*(1 - 1e-9), k0, k1, k1*(1 + 1e-9)]]))
    return x, kappa(x, N), (x >= k0) & (x <= k1)


@lru_cache(None)
def check_grid(N, band):
    parts = [[0.], np.geomspace(1e-4, 400*N, 30000)]
    for k in band:
        parts += [np.linspace(k*(1 - 1e-2), k, 2500), np.linspace(k, k*(1 + 1e-2), 2500)]
    x = np.unique(np.concatenate(parts))
    return x, kappa(x, N), (x >= band[0]) & (x <= band[1])


def least_weight(N, rho, sig, band, z):
    """Certified least band weight from the dual LP: maximise c0 + sum c rho - z sum |c| sigma over
    m(x) = c0 + sum c_tau kappa_tau(x/N) <= 1 on the band, <= 0 off it, c0 <= 0, on the LP grid,
    refined by the worst points of the check grid until m violates the bounds by less than 1e-9;
    then W = [value - delta]/(1 + delta) with delta the largest violation on the check grid.
    rho, sig: tau = 1..N/2. Returns (W, delta, primal LP optimum) or None if the primal is infeasible."""
    from scipy.optimize import linprog
    T = N//2
    x, K, inb = lp_grid(N, band)
    xf, Kf, inf_ = check_grid(N, band)
    cost = np.concatenate([[-1.], -(rho - z*sig), rho + z*sig])
    for _ in range(12):
        res = linprog(cost, A_ub=np.hstack([np.ones((len(x), 1)), K, -K]), b_ub=inb.astype(float),
                      bounds=[(None, 0)] + [(0, None)]*(2*T), method="highs")
        if res.status != 0:
            break
        c0, c = res.x[0], res.x[1:T + 1] - res.x[T + 1:]
        viol = c0 + Kf@c - inf_
        delta = max(0., viol.max(), c0)
        if delta <= 1e-9:
            break
        new = np.argsort(viol)[-64:]
        new = new[viol[new] > 1e-10]
        x, K, inb = np.append(x, xf[new]), np.vstack([K, Kf[new]]), np.append(inb, inf_[new])
    A = np.vstack([np.hstack([K.T, np.zeros((T, 1))]), -np.hstack([K.T, np.zeros((T, 1))])])
    pr = linprog(np.append(inb.astype(float), 0.), A_ub=A, b_ub=np.concatenate([rho + z*sig, z*sig - rho]),
                 A_eq=np.ones((1, len(x) + 1)), b_eq=[1.], bounds=(0, None), method="highs")
    if res.status != 0:
        assert pr.status == 2, ("dual unbounded but primal not infeasible", res.status, pr.status)
        return None
    W = (c0 + c@rho - z*np.abs(c)@sig - delta)/(1 + delta)
    return W, delta, (pr.fun if pr.status == 0 else np.nan)


def two_point(N, rho, sig, band, z, tau1):
    """[rho(tau1) - z sigma - kappa_tau1(k1)]/[1 - kappa_tau1(k1)] - [rho(N/2) + z sigma]/kappa_{N/2}(k0);
    rho, sig indexed by tau = 0..N/2."""
    if tau1 is None:
        return np.nan
    k1 = kappa([band[1]], N)[0, tau1 - 1]
    kh = kappa([band[0]], N)[0, N//2 - 1]
    return (rho[tau1] - z*sig[tau1] - k1)/(1 - k1) - (rho[N//2] + z*sig[N//2])/kh


def second_difference(N, rho, sig, band, z):
    """[D2 - z(sigma_n + 2 sigma_2n + sigma_3n) - sup_off m]/(sup_in m - sup_off m), n = N/8."""
    if N % 8 or band not in BANDS[:2]:
        return np.nan
    n = N//8
    below, above, inside = multiplier_sups(band)
    off = max(below, above)
    d2v = rho[n] - 2*rho[2*n] + rho[3*n] - z*(sig[n] + 2*sig[2*n] + sig[3*n])
    return (d2v - off)/(inside - off)


def certify(N, rho, sig, band, z, bad, where):
    """least_weight plus assertions 2 and 3; returns W or None."""
    out = least_weight(N, rho[1:], sig[1:], band, z)
    if out is None:
        return None
    W, delta, lp = out
    if not delta <= 1e-6:
        bad.append(f"{where}: certificate violation delta = {delta:.2e}")
    if np.isfinite(lp) and not abs(W - lp) <= 1e-5:
        bad.append(f"{where}: W = {W:.8f} differs from the LP optimum {lp:.8f}")
    simple = [two_point(N, rho, sig, band, z, t) for t in (N//8 if N % 8 == 0 else None, N//4)]
    for v in simple + [second_difference(N, rho, sig, band, z)]:
        if np.isfinite(v) and not W >= v - 1e-6:
            bad.append(f"{where}: W = {W:.6f} below a simple certificate {v:.6f}")
    return W


SYNTH_MEASURES = [{10.: .6, np.inf: .4}, {1.: .3, 12.: .5, 300.: .2},
                  {0.: .05, 9.: .25, 20.: .2, np.inf: .5}]
X1S = (0, 4, 8, 16, 32)


def upper_below(N, rho, sig, x1, z):
    """min over tau = 1..N/2 of (rho + z sigma)/kappa_tau(x1/N), clipped to [0, 1]; rho, sig from tau = 0."""
    return float(np.clip(((rho[1:] + z*sig[1:])/kappa([x1], N)[0]).min(), 0, 1))


def table4c(runs, ests):
    print("\nTable 4c  upper bound on the weight below x1 (P): kappa_tau(w) decreases in w, so every "
          "probability measure obeys mu[0, x1/L] <= rho(tau)/kappa_tau(x1/N); U(x1) = min over tau of "
          "(rho + z sigma)/kappa_tau(x1/N), clipped to [0, 1]")
    print(f"  {'':>10} " + " ".join(f"{f'U({x}) z=2':>10}" for x in X1S) + f" {'U(16) z=3':>10}")
    for r, s in zip(runs, ests):
        N = r["N"]
        for f in range(len(r["t"])):
            rho, sig = s["rho"][0][f, 0], s["rho"][1][f, 0]
            u = [upper_below(N, rho, sig, x, 2) for x in X1S] + [upper_below(N, rho, sig, 16, 3)]
            print(f"  N={N:<3} f={f} " + " ".join(f"{v:10.4f}" for v in u))


def synthetic_check():
    """Known measures on N = 16 with sigma = 1e-4: the certificate never exceeds the true weight."""
    N, bad = 16, []
    low = None
    for i, mu in enumerate(SYNTH_MEASURES):
        fin = {x: w for x, w in mu.items() if np.isfinite(x)}
        rho = np.concatenate([[1.], np.array(list(fin.values()))@kappa(list(fin), N)])
        sig = np.full(N//2 + 1, 1e-4)
        for band in BANDS:
            true = sum(w for x, w in fin.items() if band[0] <= x <= band[1])
            W = certify(N, rho, sig, band, 2, bad, f"synthetic {i} {band}")
            if W is None or not W <= true + 1e-9:
                bad.append(f"synthetic measure {i} band {band}: W = {W} vs true {true}")
            if i == 0 and band == (4, 64):
                low = W
                if W is None or not W >= .45:
                    bad.append(f"synthetic measure 0 band (4, 64): W = {W} < 0.45")
    return bad, low


def table3c(runs, ests):
    print("\nTable 3c  moment energies in units of 1/L (P): E_inv = N log((Sig+1)/(Sig-1)), "
          "Sig = sum_tau rho(tau), bounds the bottom of the support from above (Sig <= coth(w_min/2)); "
          "E_1 = N (1 - rho(1)) bounds the mean energy from below (1 - kappa_1(w) <= w); "
          "E_log = -N log rho(1) <= mean energy (Jensen), >= E_1; in units of 1/sqrt(8t) the free "
          "continuum mean is 4.2554")
    for name in ("E_inv", "E_1"):
        print(f"  {name:<12} " + columns(runs))
        vals = []
        for r, s in zip(runs, ests):
            N, rs = r["N"], s["rho_samples"][:, :, 0]
            if name == "E_inv":
                sig = 1 + 2*rs[..., 1:N//2].sum(-1) + rs[..., N//2]
                with np.errstate(divide="ignore", invalid="ignore"):
                    v = np.where(sig > 1, N*np.log((sig + 1)/(sig - 1)), np.nan)
            else:
                v = N*(1 - rs[..., 1])
            vals.append(jack(v))
        for f in range(4):
            cells = [fmt(v[0][f], v[1][f], 3) if f < len(r["t"]) else "-" for r, v in zip(runs, vals)]
            print(f"  f={f:<10} " + " ".join(f"{c:>14}" for c in cells))
    with np.errstate(divide="ignore", invalid="ignore"):
        logs = [jack(np.where(s["rho_samples"][:, :, 0, 1] > 0, -r["N"]*np.log(s["rho_samples"][:, :, 0, 1]),
                              np.nan)) for r, s in zip(runs, ests)]
    scale = lambda r, f: np.sqrt(8*r["t"][f])/r["N"]
    lo1 = lambda r, f: -r["N"]*np.log(lo_shape(r["N"], r["t"][f], 0)[0][1])
    for name, f0, cell in (
            ("E_log", 0, lambda r, v, f: fmt(v[0][f], v[1][f], 3)),
            ("E_log s8t/L", 1, lambda r, v, f: fmt(v[0][f]*scale(r, f), v[1][f]*scale(r, f), 3)),
            ("E_log LO", 0, lambda r, v, f: f"{lo1(r, f):.3f}"),
            ("LO s8t/L", 1, lambda r, v, f: f"{lo1(r, f)*scale(r, f):.3f}")):
        print(f"  {name:<12} " + columns(runs))
        for f in range(f0, 4):
            cells = [cell(r, v, f) if f < len(r["t"]) else "-" for r, v in zip(runs, logs)]
            print(f"  f={f:<10} " + " ".join(f"{c:>14}" for c in cells))


def table5(runs):
    print("\nTable 5  block drift (P), per replica then mean and standard error over replicas: "
          "energy = (block 0 - blocks 1..B-1)/mean e; chi = (first half - second half)/mean of halves")
    print(f"  {'file':<24} f {'e drift':>10} {'error':>9} {'ratio':>6} {'chi drift':>10} {'error':>9} {'ratio':>6}")
    for r in runs:
        cnt, sb, g = r["blocks"]
        N, B, R = r["N"], len(cnt), r["R"]
        e = lambda sl: (r["sref"][None] + sb[:, sl].sum(1)/cnt[sl].sum())/N**3          # (R, F, 2)
        dE = (e(slice(0, 1)) - e(slice(1, B)))/e(slice(0, B)).mean(0)
        def chi(sl):
            m = sb[:, sl].sum(1)/cnt[sl].sum()
            return (g[:, sl, ..., 0].sum(1)/cnt[sl].sum() - m**2)/N**3
        c1, c2 = chi(slice(0, B//2)), chi(slice(B - B//2, B))
        dC = (c1 - c2)/((c1 + c2)/2)
        for f in range(len(r["t"])):
            cells = []
            for x in (dE[:, f, 0], dC[:, f, 0]):
                m, err = x.mean(), x.std(ddof=1)/np.sqrt(R)
                cells.append(f"{m:+10.5f} {err:9.5f} {m/err:+6.2f}")
            print(f"  {r['name']:<24} {f} " + " ".join(cells))


def wls(A, y, e):
    """Weighted least squares: parameters, covariance (A^T W A)^-1, chi2, dof."""
    Aw, yw = A/e[:, None], y/e
    cov = np.linalg.inv(Aw.T@Aw)
    p = cov@Aw.T@yw
    return p, cov, float(((yw - Aw@p)**2).sum()), len(y) - A.shape[1]


def fit_selftest():
    N = np.array([12., 16., 24.])
    p = wls(np.stack([np.ones(3), 1/N**2], 1), 2 + 3/N**2, np.ones(3))[0]
    return [] if abs(p[0] - 2) <= 1e-12 else [f"fit self-test: Q0 = {p[0]!r} instead of 2"]


def table6(runs, ests):
    print("\nTable 6  extrapolation Q = Q0 + Q1/N^2 at fixed t/L^2 (weighted least squares, lattices "
          "independent); joint P+C: common Q0, separate slopes")
    if sum(r["N"] >= 12 for r in runs) < 2:
        print("  needs at least two lattices with N >= 12")
        return
    print(f"  {'Q':<10} {'f':>1} {'fit':<10} {'Q0':>16} {'chi2':>7} {'dof':>3}")

    def row(q, f, label, A, y, e):
        p, cov, chi2, dof = wls(A, y, e)
        print(f"  {q:<10} {f} {label:<10} {fmtg(p[0], np.sqrt(cov[0, 0])):>16} "
              f"{(f'{chi2:.2f}' if dof > 0 else '-'):>7} {dof:>3}")

    def fits(q, f, vals, joint):
        """vals: list of (N, value(P), error(P), value(C), error(C)) over lattices."""
        for nmin in (12, 16):
            sel = [v for v in vals if v[0] >= nmin and np.isfinite(v[1:3]).all() and v[2] > 0
                   and (not joint or (np.isfinite(v[3:]).all() and v[4] > 0))]
            if len(sel) < 2:
                continue
            N, yP, eP, yC, eC = map(np.array, zip(*sel))
            A = np.stack([np.ones(len(N)), 1/N**2], 1)
            row(q, f, f"P N>={nmin}", A, yP, eP)
            if joint:
                row(q, f, f"C N>={nmin}", A, yC, eC)
                if nmin == 12:
                    z = np.zeros(len(N))
                    J = np.vstack([np.stack([np.ones(len(N)), 1/N**2, z], 1),
                                   np.stack([np.ones(len(N)), z, 1/N**2], 1)])
                    row(q, f, "P+C N>=12", J, np.concatenate([yP, yC]), np.concatenate([eP, eC]))

    for q in ("E2", "X", "Rchi"):
        for f in (1, 2, 3):
            fits(q, f, [(r["N"], s[q][0][f, 0], s[q][1][f, 0], s[q][0][f, 1], s[q][1][f, 1])
                        for r, s in zip(runs, ests) if f < len(r["t"])], True)
    for a, b in ((1, 4), (1, 2)):
        for f in range(4):
            vals = [(r["N"], s["rho"][0][f, 0, a*r["N"]//b], s["rho"][1][f, 0, a*r["N"]//b], np.nan, np.nan)
                    for r, s in zip(runs, ests) if f < len(r["t"]) and (a*r["N"]) % b == 0]
            fits(f"rho_P({a}/{b})", f, vals, False)


def table4(runs, ests, bad):
    print("\nTable 4  least band weight (P): W = certified minimum of mu[k0, k1] (x = wL) over probability "
          "measures with |sum mu kappa_tau - rho| <= z sigma, tau = 1..N/2; W2(n) = two-point bound at "
          "tau1 = n, z = 2")
    found = {}
    for band in BANDS:
        print(f"  band [{band[0]}, {band[1]}]/L   {'W(z=2)':>9} {'W(z=3)':>9} {'W2(N/8)':>9} {'W2(N/4)':>9}")
        for r, s in zip(runs, ests):
            N = r["N"]
            for f in range(len(r["t"])):
                rho, sig = s["rho"][0][f, 0], s["rho"][1][f, 0]
                W = [certify(N, rho, sig, band, z, bad, f"{r['name']} f={f} {band} z={z}") for z in ZS]
                found[(r["name"], f, band)] = W[0]
                found.update({(r["name"], f, band, z): w for z, w in zip(ZS, W)})
                w2 = [two_point(N, rho, sig, band, 2, t) for t in (N//8 if N % 8 == 0 else None, N//4)]
                cells = ["infeasible" if w is None else f"{w:.4f}" for w in W] + [num(v) for v in w2]
                print(f"  N={N:<3} f={f} {'':>9} " + " ".join(f"{c:>9}" for c in cells))
    return found


@lru_cache(None)
def lo_measure(N, t):
    """Exact LO spectral measure of the P source: D(k;tau)^2 = [e^{-2m tau} + e^{-2m(N-tau)} + 2e^{-mN}]
    /(2 sinh m (1 - e^{-mN}))^2 gives an atom at x = 2 m(k) N with kernel kappa_tau times
    (1 + e^{-2mN}) and a tau-independent part at x = 0. Returns atoms, weights, weight at x = 0."""
    s, fm = forms(N)
    m = 2*np.arcsinh(np.sqrt(s)/2)
    base = fm[0][1]*np.exp(-4*t*s)/(2*np.sinh(m)*(1 - np.exp(-m*N)))**2
    a, b = base*(1 + np.exp(-2*m*N)), base*2*np.exp(-m*N)
    tot = a.sum() + b.sum()
    return 2*m*N, a/tot, b.sum()/tot


def table4b(runs, found, bad):
    print("\nTable 4b  leading-order control (P): exact LO weight in each band on the same lattice "
          "next to W(z=2) of Table 4, and the LO weight at x = 0 (thermal term)")
    print(f"  {'':>10} " + " ".join(f"{f'LO[{a},{b}]':>10} {'W':>7}" for a, b in BANDS) + f" {'LO x=0':>9}")
    for r in runs:
        N = r["N"]
        for f, t in enumerate(r["t"]):
            x, w, w0 = lo_measure(N, t)
            rho = w@kappa(x, N) + w0
            dev = np.abs(rho - lo_shape(N, t, 0)[0][1:]).max()
            if not dev <= 1e-10:
                bad.append(f"LO measure N={N} t={t:g}: rho reproduced to {dev:.1e} only")
            cells = []
            for band in BANDS:
                W = found.get((r["name"], f, band))
                cells.append(f"{w[(x >= band[0]) & (x <= band[1])].sum():10.4f} "
                             f"{'-' if W is None else f'{W:.4f}':>7}")
            print(f"  N={N:<3} f={f} " + " ".join(cells) + f" {w0:9.2e}")


def single_level(N, rho, sig, tmin):
    """Fit rho(tau) = A kappa_tau(x/N), tau = tmin..N/2, weights 1/sig (rho, sig indexed from tau = 0).
    Returns (A, x, chi2, dof)."""
    from scipy.optimize import least_squares
    tau = np.arange(tmin, N//2 + 1)

    def kap(x):
        a, b, d = np.exp(-x*tau/N), np.exp(-x*(N - tau)/N), 1 + np.exp(-x)
        return (a + b)/d, (-(tau*a + (N - tau)*b)/N*d + (a + b)*np.exp(-x))/d**2

    def resid(p):
        return (p[0]*kap(p[1])[0] - rho[tau])/sig[tau]

    def jac(p):
        k, dk = kap(p[1])
        return np.stack([k, p[0]*dk], 1)/sig[tau][:, None]

    res = least_squares(resid, [.8, 10.], jac=jac, bounds=([0., .5], [5., 80.]),
                        xtol=1e-14, ftol=1e-14, gtol=1e-14)
    return res.x[0], res.x[1], float((res.fun**2).sum()), len(tau) - 2


def single_level_selftest():
    N, bad = 16, []
    rho = np.concatenate([[1.], .7*kappa([9.], N)[0]])
    for tmin in (1, 2):
        A, x, _, _ = single_level(N, rho, np.full(N//2 + 1, 1e-3), tmin)
        if not (abs(A - .7) <= 1e-6 and abs(x - 9) <= 1e-6):
            bad.append(f"single-level self-test tmin={tmin}: A = {A!r}, x = {x!r}")
    return bad


def fit_jack(N, rs, sig, tmin):
    """single_level on the full sample rs[0] with jackknife errors from rs[1:] (same weights)."""
    A, x, chi2, dof = single_level(N, rs[0], sig, tmin)
    R = len(rs) - 1
    jk = np.array([single_level(N, rs[i], sig, tmin)[:2] for i in range(1, R + 1)])
    eA, ex = np.sqrt((R - 1)*jk.var(0))
    return A, eA, x, ex, chi2, dof


def table7(runs, ests):
    print("\nTable 7  single-level description rho(tau) = A kappa_tau(x/L) (weighted least squares, "
          "diagonal errors; chi2 is uncorrelated and is not a goodness-of-fit probability); LO = same fit "
          "of the leading-order correlation on the same lattice with the same weights")
    print("  lowest LO level x_thr: " + ", ".join(
        f"N={N}: {4*N*np.arcsinh(np.sin(np.pi/N)):.3f}" for N in sorted({r["N"] for r in runs})))
    print(f"  {'N':>3} {'f':>1} {'form':>4} {'tmin':<10} {'A':>12} {'x = mL':>12} {'chi2/dof':>12} "
          f"{'A_LO':>7} {'x_LO':>7}")
    for r, s in zip(runs, ests):
        N, rs = r["N"], s["rho_samples"]
        wins = sorted({1, -(-N//8)})
        for f in range(1, len(r["t"])):
            for d, dn in enumerate("PC"):
                sig = s["rho"][1][f, d]
                for tmin in wins:
                    if N//2 - tmin + 1 < 3:
                        continue
                    A, eA, x, ex, chi2, dof = fit_jack(N, rs[:, f, d], sig, tmin)
                    label = f"{tmin}" + (" (=N/8)" if len(wins) == 1 else " (N/8)" if tmin > 1 else "")
                    lo_ = ""
                    if d == 0:
                        A0, x0, _, _ = single_level(N, lo_shape(N, r["t"][f], 0)[0], sig, tmin)
                        lo_ = f"{A0:7.3f} {x0:7.2f}"
                    print(f"  {N:3} {f} {dn:>4} {label:<10} {fmt(A, eA, 3):>12} {fmt(x, ex, 2):>12} "
                          f"{f'{chi2:.1f}/{dof}':>12} {lo_}".rstrip())


def level_weights(N, rho, x0, x1, tau):
    """A_up = rho/kappa_tau(x0/N) and the divisor kappa_tau(x0/N) - kappa_tau(x1/N) of A_low."""
    k0, k1 = kappa([x0, x1], N)[:, tau - 1]
    return rho/k0, (rho - k1)/(k0 - k1), k0, k0 - k1


def level_selftest():
    N, bad = 16, []
    for x1, exact in ((18., True), (25., False)):
        for tau in range(1, N//2 + 1):
            rho = .8*kappa([10.], N)[0, tau - 1] + .2*kappa([x1], N)[0, tau - 1]
            up, low = level_weights(N, rho, 10., 18., tau)[:2]
            ok = abs(low - .8) <= 1e-12 and up >= .8 if exact else low <= .8 + 1e-12 <= up
            if not ok:
                bad.append(f"level-weight identity x1={x1} tau={tau}: A_up = {up!r}, A_low = {low!r}")
    for i, mu in enumerate(SYNTH_MEASURES):
        fin = {x: w for x, w in mu.items() if np.isfinite(x)}
        rho = np.concatenate([[1.], np.array(list(fin.values()))@kappa(list(fin), N)])
        for x1 in X1S:
            u, true = upper_below(N, rho, np.zeros(N//2 + 1), x1, 2), sum(w for x, w in fin.items() if x <= x1)
            if not u >= true - 1e-12:
                bad.append(f"U self-test measure {i} x1={x1}: U = {u!r} below the true weight {true}")
    rho1 = .8*kappa([10.], N)[0, 0] + .2*kappa([18.], N)[0, 0]
    e1, elog = N*(1 - rho1), -N*np.log(rho1)
    if not (e1 <= elog + 1e-12 and elog <= .8*10 + .2*18 + 1e-12):
        bad.append(f"moment identity: E_1 = {e1!r}, E_log = {elog!r}, mean 11.6")
    return bad


def table8(runs, ests):
    print("\nTable 8  weight of the lowest level given published levels x0 < x1 (P): A_up = rho/kappa(x0) "
          ">= a_0, A_low = [rho - kappa(x1)]/[kappa(x0) - kappa(x1)] <= a_0 when no level lies between; "
          "A_low' uses 0.97 x0")
    print("  x0, x1 (units of 1/L): " + ", ".join(f"N={N}: {x0:.2f}, {x1:.1f}" for (N, _), (x0, x1) in REF_LEVELS.items()))
    print(f"  {'N':>3} {'f':>1} {'tau':>3} {'tau/L':>5} {'rho':>12} {'A_up':>12} {'A_low':>12} {'A_low\'':>8}")
    brackets = {}
    for r, s in zip(runs, ests):
        N = r["N"]
        ref = [v for (n, b), v in REF_LEVELS.items() if n == N and abs(b - r["beta"]) <= 1e-6]
        if not ref:
            print(f"  {r['name']}: not in the reference family, skipped")
            continue
        x0, x1 = ref[0]
        for f in range(1, min(4, len(r["t"]))):
            for tau in range(-(-N//8), N//4 + 1):
                rho, sig = s["rho"][0][f, 0, tau], s["rho"][1][f, 0, tau]
                up, low, k0, dk = level_weights(N, rho, x0, x1, tau)
                low2 = level_weights(N, rho, .97*x0, x1, tau)[1]
                lo_, hi = brackets.get((N, f), (-np.inf, np.inf))
                brackets[(N, f)] = max(lo_, low - 2*sig/dk), min(hi, up + 2*sig/k0)
                print(f"  {N:3} {f} {tau:3} {str(Fraction(tau, N)):>5} {fmt(rho, sig):>12} "
                      f"{fmt(up, sig/k0, 3):>12} {fmt(low, sig/dk, 3):>12} {low2:8.3f}")
    for (N, f), (lo_, hi) in brackets.items():
        print(f"  bracket (2 sd)  N={N} f={f}: [{lo_:.3f}, {hi:.3f}]")
    return brackets


def family(runs, ests, found, brackets, lp):
    """Family assertions on the lattices of REF_LEVELS; returns (number of checks run, failures)."""
    fam = [(r, s) for r, s in zip(runs, ests)
           if any(n == r["N"] and abs(b - r["beta"]) <= 1e-6 for n, b in REF_LEVELS)]
    fam.sort(key=lambda p: p[0]["N"])
    ran, bad = 0, []

    def check(name, ok, text):
        nonlocal ran
        ran += 1
        print(f"family {name}: {text}: {'ok' if ok else 'FAILED'}")
        if not ok:
            bad.append(f"family {name}: {text}")

    if not fam:
        print("family checks skipped: no lattice of the reference family")
        return 0, []
    if lp and all(len(r["t"]) > 3 for r, _ in fam):
        w = [(r["N"], found[(r["name"], 3, (4, 32), 2)], found[(r["name"], 3, (4, 32), 3)]) for r, _ in fam]
        check("a", all(a is not None and b is not None and a >= .70 and b >= .65 for _, a, b in w),
              "f=3 band [4,32] W(z=2) >= 0.70, W(z=3) >= 0.65: " + ", ".join(
                  f"N={N} {a if a is None else round(a, 4)}/{b if b is None else round(b, 4)}" for N, a, b in w))
    else:
        print("family a skipped: needs SciPy and f = 3")
    big = [(r, s) for r, s in fam if r["N"] >= 16]
    if lp and big:
        w = [(r["N"], found[(r["name"], 0, (4, 32), 2)],
              upper_below(r["N"], s["rho"][0][0, 0], s["rho"][1][0, 0], 16, 2)) for r, s in big]
        check("b", all(a is not None and a <= .05 and u <= .30 for _, a, u in w),
              "f=0, N>=16: W(z=2)[4,32] <= 0.05, U(16) <= 0.30: " + ", ".join(
                  f"N={N} {a if a is None else round(a, 4)}/{u:.4f}" for N, a, u in w))
    else:
        print("family b skipped: needs SciPy and a family lattice with N >= 16")
    mid = [(r, s) for r, s in fam if r["N"] >= 12]
    if len(mid) >= 3:
        N = np.array([r["N"] for r, _ in mid], float)
        yP, eP, yC, eC = (np.array([s["X"][k][3, d] for _, s in mid]) for d in (0, 1) for k in (0, 1))
        z = np.zeros(len(N))
        J = np.vstack([np.stack([np.ones(len(N)), 1/N**2, z], 1), np.stack([np.ones(len(N)), z, 1/N**2], 1)])
        p, cov, chi2, dof = wls(J, np.concatenate([yP, yC]), np.concatenate([eP, eC]))
        dev = abs(yP[-1] - yC[-1])/yC[-1]
        check("c", chi2/dof <= 3 and .26 <= p[0] <= .31 and dev <= .08,
              f"X f=3 joint P+C N>=12: Q0 = {p[0]:.4f}({np.sqrt(cov[0, 0])*1e4:.0f}), chi2/dof = {chi2:.2f}/{dof}; "
              f"|X_P - X_C|/X_C at N={int(N[-1])} = {dev:.4f}")
    else:
        print("family c skipped: needs three family lattices with N >= 12")
    if len(fam) >= 2:
        c0 = [s["chi"][0][0, 0]*r["N"]**5 for r, s in fam]
        c3 = [s["chi"][0][3, 0]*r["N"]**5 for r, s in fam]
        growth = [b/a for a, b in zip(c0, c0[1:])]
        agree = abs(c3[-2]/c3[-1] - 1)
        check("d", min(growth) >= 3 and agree <= .15,
              "N^5 chi_P f=0 growth " + ", ".join(f"{g:.2f}" for g in growth)
              + f"; f=3 two largest differ by {agree:.4f}")
    else:
        print("family d skipped: needs two family lattices")
    br = [(r["N"], brackets.get((r["N"], 3))) for r, _ in fam]
    check("e", all(b is not None and b[0] <= b[1] for _, b in br),
          "f=3 bracket lo <= hi: " + ", ".join(f"N={N} [{b[0]:.3f}, {b[1]:.3f}]" if b else f"N={N} -" for N, b in br))
    pl = [(r["N"], r["diag"].mean() - ref_plaquette(r)) for r, _ in fam if r["diag"] is not None]
    if pl:
        check("f", all(abs(d) <= 5e-5 for _, d in pl), "|plaquette - reference| <= 5e-5: "
              + ", ".join(f"N={N} {d*1e5:+.1f}e-5" for N, d in pl))
    else:
        print("family f skipped: no diag stored")
    return ran, bad


def load_sub(folder, sub):
    """Merged flow_* runs of a subdirectory of the data directory."""
    return merge([load(p) for p in sorted(glob.glob(os.path.join(folder, sub, "flow_*.json")))])


def volume_groups(vol, flows):
    """Groups (beta, runs sorted by N) of volume/flow_* runs plus the main-directory run of that beta."""
    groups = []
    for beta in sorted({r["beta"] for r in vol}):
        g = sorted([r for r in vol + flows if abs(r["beta"] - beta) <= 1e-6], key=lambda r: (r["N"], r["name"]))
        ok = all(len(r["t"]) == len(g[0]["t"]) and np.allclose(r["t"], g[0]["t"], rtol=0, atol=1e-12)
                 and r["eps"] is not None and len(r["eps"]) == len(g[0]["eps"] or [])
                 and np.allclose(r["eps"], g[0]["eps"], rtol=0, atol=1e-12) for r in g)
        if not ok:
            print(f"warning: volume group beta = {beta:g} skipped, flow times or eps differ: "
                  + ", ".join(r["name"] for r in g))
            continue
        groups.append((beta, g))
    return groups


def scan_row(r, s, f, lp, bad, where):
    """Lattice-unit quantities of one run at flow index f (P): values for the assertions and printed cells."""
    N, t, rs = r["N"], r["t"][f], s["rho_samples"][:, :, 0]
    with np.errstate(divide="ignore", invalid="ignore"):
        ml = jack(np.where(rs[:, f, 1] > 0, -np.log(rs[:, f, 1]), np.nan))
    v = {"N": N, "f": f, "chi": (s["chi"][0][f, 0], s["chi"][1][f, 0]), "ml": ml,
         "e_c": fmtg(s["e"][0][f, 0], s["e"][1][f, 0]), "chi_c": fmtg(s["chi"][0][f, 0], s["chi"][1][f, 0]),
         "ce2_c": fmtg(s["chi_e2"][0][f, 0], s["chi_e2"][1][f, 0]), "ml_c": fmt(ml[0], ml[1])}
    if not lp:
        return v
    band = (.5*N, 4.*N)
    rho, sig = s["rho"][0][f, 0], s["rho"][1][f, 0]
    fits = []
    for tmin in (1, 2):
        if f == 0 or N//2 - tmin + 1 < 3:
            fits += ["-", "-"]
            continue
        A, eA, x, ex = fit_jack(N, rs[:, f], sig, tmin)[:4]
        fits += [fmt(A, eA, 3), fmt(x/N, ex/N, 3)]
        v[f"am{tmin}"] = (x/N, ex/N)
    W = [certify(N, rho, sig, band, z, bad, f"{where} {r['name']} f={f} z={z}") for z in ZS]
    x, w, _ = lo_measure(N, t)
    amlo = [np.nan if f == 0 else single_level(N, lo_shape(N, t, 0)[0], sig, tmin)[1]/N for tmin in (1, 2)]
    v.update(amlo1=amlo[0], fits_c=" ".join(f"{c:>10}" for c in fits),
             w_c=" ".join(f"{'infeas.' if u is None else f'{u:.4f}':>7}" for u in W),
             lo_c=" ".join(f"{('-' if np.isnan(u) else f'{u:.3f}'):>7}" for u in amlo),
             wlo_c=f"{w[(x >= band[0]) & (x <= band[1])].sum():6.3f}")
    return v


def table9(beta, runs, ests, lp, bad):
    print(f"\nTable 9  volume dependence at fixed lattice spacing (P), beta = {beta:g}, lattice units: e, chi "
          "and chi/e^2 are intensive; a m = x/N from the single-level fit; W = certified least weight of "
          "a w in [0.5, 4]; LO on the same lattice")
    print("  N = " + ", ".join(str(r["N"]) for r in runs) + ("" if lp else
          "; SciPy not available: fit, W and LO-fit columns skipped"))
    head = f"  {'N':>3} {'t':>6} {'e':>12} {'chi':>12} {'chi/e^2':>11} {'-log rho1':>11}"
    if lp:
        head += (f" {'A(1)':>10} {'am(1)':>10} {'A(2)':>10} {'am(2)':>10} {'W2':>7} {'W3':>7}"
                 f" {'thr/N':>6} {'amLO(1)':>7} {'amLO(2)':>7} {'WLO':>6}")
    vals = []
    for f in range(4):
        print(f"  f={f}")
        print(head)
        for r, s in zip(runs, ests):
            if f >= len(r["t"]):
                continue
            v = scan_row(r, s, f, lp, bad, "volume")
            vals.append(v)
            row = (f"  {r['N']:3} {r['t'][f]:6.3f} {v['e_c']:>12} {v['chi_c']:>12} {v['ce2_c']:>11} "
                   f"{v['ml_c']:>11}")
            if lp:
                row += (f" {v['fits_c']} {v['w_c']} {np.arcsinh(np.sin(np.pi/r['N']))*4:6.3f} "
                        f"{v['lo_c']} {v['wlo_c']}")
            print(row)
    return vals


def volume_checks(beta, runs, vals, lp):
    """Assertions g-j on one volume group; returns failures."""
    bad = []

    def check(name, ok, text):
        print(f"volume {name}: {text}: {'ok' if ok else 'FAILED'}")
        if not ok:
            bad.append(f"volume {name}: {text}")

    for key, name, label in (("chi", "g", "chi_P"), ("ml", "h", "-log rho_P(1)")):
        pulls = [(abs(a[key][0] - b[key][0])/np.hypot(a[key][1], b[key][1]), a["f"], a["N"], b["N"])
                 for a in vals for b in vals if a["f"] == b["f"] and a["N"] < b["N"]]
        worst = max(pulls)
        check(name, worst[0] <= 3, f"beta = {beta:g}, {label} equal between all N within 3 sd, every f: "
              f"largest pull {worst[0]:.2f} (f={worst[1]}, N={worst[2]} vs {worst[3]})")
    ref = [(n, x0) for (n, b), (x0, _) in REF_LEVELS.items() if abs(b - beta) <= 1e-6]
    if not lp or not ref:
        print(f"volume i skipped: {'SciPy not available' if not lp else 'no REF_LEVELS entry for this beta'}")
    else:
        am = ref[0][1]/ref[0][0]
        pulls = [(abs(v["am2"][0] - am)/v["am2"][1], v["f"], v["N"]) for v in vals if "am2" in v]
        worst = max(pulls)
        check("i", worst[0] <= 3, f"beta = {beta:g}, am(2) within 3 sd of x0/N0 = {am:.5f}, f >= 1: "
              f"largest pull {worst[0]:.2f} (f={worst[1]}, N={worst[2]})")
    if lp:
        last = max(v["f"] for v in vals)
        lo_ = sorted((v["N"], v["amlo1"]) for v in vals if v["f"] == last)
        drop = 1 - lo_[-1][1]/lo_[0][1]
        check("j", drop >= .15, f"beta = {beta:g}, amLO(1) at f={last} falls from {lo_[0][1]:.3f} (N={lo_[0][0]}) "
              f"to {lo_[-1][1]:.3f} (N={lo_[-1][0]}): {100*drop:.1f} percent >= 15")
    else:
        print("volume j skipped: SciPy not available")
    return bad


def table10(runs, lp, bad):
    """runs: list of (source, run, estimates) of one (N, beta)."""
    r0 = runs[0][1]
    print(f"\nTable 10  flow-time dependence at fixed lattice (P), N = {r0['N']}, beta = {r0['beta']:g}, lattice "
          "units; sources main, volume, flowtime; W = certified least weight of a w in [0.5, 4]; LO on the "
          "same lattice")
    head = (f"  {'src':<8} {'t':>6} {'s8t/N':>6} {'eps':>7} {'e':>12} {'chi':>12} {'-log rho1':>11}")
    if lp:
        head += (f" {'A(1)':>10} {'am(1)':>10} {'A(2)':>10} {'am(2)':>10} {'W2':>7} {'W3':>7}"
                 f" {'amLO(1)':>7} {'amLO(2)':>7} {'WLO':>6}")
    else:
        head += "  (SciPy not available: fit, W and LO columns skipped)"
    print(head)
    order, out = {"main": 0, "volume": 1, "flowtime": 2}, []
    rows = sorted(((r["t"][f], order[src], src, r, s, f) for src, r, s in runs for f in range(1, len(r["t"]))),
                  key=lambda q: q[:2])
    for t, _, src, r, s, f in rows:
        v = scan_row(r, s, f, lp, bad, src)
        eps = r["eps"][f - 1] if r["eps"] is not None and len(r["eps"]) >= f else np.nan
        row = (f"  {src:<8} {t:6.3f} {np.sqrt(8*t)/r['N']:6.3f} {num(eps, 5):>7} {v['e_c']:>12} {v['chi_c']:>12} "
               f"{v['ml_c']:>11}")
        if lp:
            row += f" {v['fits_c']} {v['w_c']} {v['lo_c']} {v['wlo_c']}"
        print(row)
        out.append((t, src, r, s, f, v))
    return out


AW_LOW = 1.0   # threshold a*omega of the low-energy weight in Table 10b and check l


def table10b(rows):
    """Second block of Table 10 (P, lattice units); returns per-row values for the flow-time checks."""
    r0 = rows[0][2]
    print(f"\nTable 10b  flow-time dependence at fixed lattice (P), N = {r0['N']}, beta = {r0['beta']:g}, lattice "
          f"units; LO on the same lattice; meanLO = mean of a omega under the LO measure; U(z) = upper bound "
          f"on the weight at a omega < {AW_LOW:g} (Table 4c), LO(<{AW_LOW:g}) = LO weight there")
    print(f"  {'src':<8} {'t':>6} {'Rchi':>12} {'RchiLO':>7} {'rho(1)':>11} {'LO(1)':>7} {'rho(2)':>11} {'LO(2)':>7}"
          f" {'-logLO1':>8} {'meanLO':>7} {'U z=2':>6} {'U z=3':>6} {f'LO(<{AW_LOW:g})':>7}")
    vals = []
    for t, src, r, s, f, v in rows:
        N = r["N"]
        rhoLO, rchiLO = lo_shape(N, t, 0)[:2]
        x, w, w0 = lo_measure(N, t)
        rho, sig = s["rho"][0][f, 0], s["rho"][1][f, 0]
        u = [upper_below(N, rho, sig, N*AW_LOW, z) for z in ZS]
        low = w[x/N < AW_LOW].sum() + w0
        d = dict(t=t, src=src, chi=v["chi"], ml=v["ml"], mlLO=-np.log(rhoLO[1]), u3=u[1], low=low)
        vals.append(d)
        print(f"  {src:<8} {t:6.3f} {fmt(s['Rchi'][0][f, 0], s['Rchi'][1][f, 0], 3):>12} {rchiLO:7.3f} "
              f"{fmt(rho[1], sig[1]):>11} {rhoLO[1]:7.4f} {fmt(rho[2], sig[2]):>11} {rhoLO[2]:7.4f} "
              f"{d['mlLO']:8.3f} {(w*x/N).sum():7.3f} {u[0]:6.3f} {u[1]:6.3f} {low:7.3f}")
    return vals


def flow_checks(vals):
    """Assertions k, l, m on one Table 10 block; returns failures."""
    bad = []

    def check(name, ok, text):
        print(f"flow {name}: {text}: {'ok' if ok else 'FAILED'}")
        if not ok:
            bad.append(f"flow {name}: {text}")

    pairs = [(a, b) for i, a in enumerate(vals) for b in vals[i + 1:] if abs(a["t"] - b["t"]) <= 1e-12
             and a["src"] != b["src"]]
    if pairs:
        pulls = [(abs(a[k][0] - b[k][0])/np.hypot(a[k][1], b[k][1]), k, a["t"], a["src"], b["src"])
                 for a, b in pairs for k in ("chi", "ml")]
        worst = max(pulls)
        check("k", worst[0] <= 3, f"chi and -log rho(1) agree between sources at common t within 3 sd: "
              f"largest pull {worst[0]:.2f} ({'chi' if worst[1] == 'chi' else '-log rho1'}, t = {worst[2]:g}, "
              f"{worst[3]} vs {worst[4]})")
    else:
        print("flow k skipped: no flow time shared by two sources")
    tmax = max(v["t"] for v in vals)
    last = [v for v in vals if abs(v["t"] - tmax) <= 1e-12]
    gap = min(v["low"] - v["u3"] for v in last)
    check("l", gap >= .1, f"t = {tmax:g}: U(a omega < {AW_LOW:g}) at z = 3 below LO(<{AW_LOW:g}) by at least 0.1: "
          + ", ".join(f"{v['src']} U = {v['u3']:.3f} vs LO {v['low']:.3f}" for v in last))
    ts = sorted({round(v["t"], 12) for v in vals})
    if len(ts) >= 2:
        a = [v for v in vals if abs(v["t"] - ts[-2]) <= 1e-12][-1]
        b = [v for v in vals if abs(v["t"] - ts[-1]) <= 1e-12][-1]
        pull = (b["ml"][0] - a["ml"][0])/np.hypot(a["ml"][1], b["ml"][1])
        check("m", pull > 5 and b["mlLO"] < a["mlLO"],
              f"-log rho(1) rises from t = {ts[-2]:g} to {ts[-1]:g} by more than 5 sd while LO falls: "
              f"{fmt(*a['ml'])} -> {fmt(*b['ml'])} ({pull:.1f} sd), LO {a['mlLO']:.3f} -> {b['mlLO']:.3f}")
    else:
        print("flow m skipped: needs two flow times")
    return bad


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    folder = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "data", "slice_flow")
    runs = []
    for path in sorted(glob.glob(os.path.join(folder, "calib_*.json")) +
                       glob.glob(os.path.join(folder, "flow_*.json"))):
        try:
            runs.append(load(path))
        except (OSError, ValueError, KeyError, TypeError, IndexError) as exc:
            print(f"warning: skipping {os.path.basename(path)} ({type(exc).__name__}: {exc})")
    print(f"{os.path.basename(os.path.normpath(folder))}: " + (", ".join(r["name"] for r in runs) or "no runs"))
    files = sorted((r for r in runs if r["kind"] == "flow"), key=lambda r: (r["N"], r["beta"], r["name"]))
    runs = merge(runs)
    calib = [r for r in runs if r["kind"] == "calib"]
    flows = sorted((r for r in runs if r["kind"] == "flow"), key=lambda r: (r["N"], r["beta"], r["name"]))
    bad, checks = fit_selftest(), []
    for r in calib:
        b, c = calibration(r, estimates(r))
        bad, checks = bad + b, checks + c
    if not calib:
        print("no calib_* file: calibration not checked")
    ests = [estimates(r) for r in flows]
    if flows:
        big = large_n(flows[0])
        table0(flows)
        table1(flows, ests, big)
        table1b(flows, ests)
        table2(flows, ests, big)
        table2b(flows, ests)
        table3(flows, ests, big)
        table3b(flows, ests, bad)
        table3c(flows, ests)
        band_weight(flows, ests)
        table5(files)
        table6(flows, ests)
    try:
        import scipy.optimize  # noqa: F401
        lp = True
    except ImportError:
        lp = False
        print("SciPy not available: Table 4 (least band weight) and its assertions are skipped")
    if lp:
        b, low = synthetic_check()
        bad += b
        print(f"\nsynthetic LP check (N = 16, three known measures, sigma = 1e-4, z = 2): "
              f"{len(BANDS)*3} bands certified, W never above the true weight; measure (i), "
              f"band [4, 64]: W = {low:.4f} (true 0.6)" if low is not None else "")
    found = table4(flows, ests, bad) if lp and flows else {}
    if flows:
        table4b(flows, found, bad)
        table4c(flows, ests)
    if lp:
        bad += single_level_selftest()
        if flows:
            table7(flows, ests)
    elif flows:
        print("SciPy not available: Table 7 (single-level description) is skipped")
    bad += level_selftest()
    brackets = table8(flows, ests) if flows else {}
    vol, ft = load_sub(folder, "volume"), load_sub(folder, "flowtime")
    nvol = nflow = 0
    for beta, group in volume_groups(vol, flows):
        vals = table9(beta, group, [estimates(r) for r in group], lp, bad)
        bad += volume_checks(beta, group, vals, lp)
        nvol += 1
    for N, beta in sorted({(r["N"], r["beta"]) for r in ft}):
        same = lambda rs: [r for r in rs if r["N"] == N and abs(r["beta"] - beta) <= 1e-6]
        rows = table10([(src, r, estimates(r)) for src, rs in (("main", flows), ("volume", vol), ("flowtime", ft))
                        for r in same(rs)], lp, bad)
        bad += flow_checks(table10b(rows))
        nflow += 1
    nfam, b = family(flows, ests, found, brackets, lp) if flows else (0, [])
    bad += b
    if checks:
        worst = max(checks, key=lambda c: c[1]/c[2])
        print(f"calibration: {len(checks)} checks, largest |deviation|/tolerance {worst[1]/worst[2]:.2f} "
              f"({worst[0]}: {worst[1]:.4f} of {worst[2]})")
    for r, s in zip(flows, ests):
        if r["N"] % 8 == 0:
            for f in range(1, len(r["t"])):
                v, e = s["rho"][0][f, 0, r["N"]//8], s["rho"][1][f, 0, r["N"]//8]
                if not v > 5*e:
                    bad.append(f"{r['name']} f={f}: rho_P(N/8) = {v:.4f} +- {e:.4f}")
    assert not bad, "\n".join(bad)
    print(f"assertions: calibration ({len(calib)} files), rho_P(N/8) > 5 sd ({len(flows)} flow files)"
          + (", LP certificates, single-level self-test" if lp else "") + ", level-weight and moment identities"
          + (", family" if nfam else "") + (", volume" if nvol else "")
          + (", flow time" if nflow else "") + ": pass")


if __name__ == "__main__":
    main()
