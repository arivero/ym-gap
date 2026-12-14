"""Tables of the stored conditional line-lifetime runs of controls/line_lifetime.py.

Reads the JSON files that line_lifetime.py writes (default directory
controls/data/line_lifetime, or the directory given as the first argument) and
tabulates, with jackknife errors over the replicas: the weak-coupling series run_*
against the screened lattice sum 18 G(N, M0/beta) and the unscreened 18 c3(N); the
order of the conditional measure near beta = 5.25 (scan_*, fine_*, k*_* and the
beta = 6 runs); the screening mass fitted to the shape of the connected pair
correlation D(r) = pair[1][r] - pair[1][N/2] against the squared on-axis lattice
propagator, with its weighted mean over the bulk runs, N sqrt(M0/beta) >= 3.4; the
residuals of Y in the bulk runs; the r x 1 loop overlaps against 16 (g(0) - g(r)); and
the inner-sweep plateaus of adj[1] (plateau_*, which enter no other table). It only
tabulates stored simulation output: it runs no simulation, and nothing here proves a
statement about the continuum theory. Ends with "pass" when the sanity assertions hold.
"""
import glob
import json
import os
import sys
from functools import lru_cache

import numpy as np

C3, C4 = 0.252731009859, 0.154933390
M0 = 36*(C4 - 1/8)


def khat1(N):
    return 4*np.sin(np.pi*np.arange(N)/N)**2


@lru_cache(None)
def marginal(N, mu2=0.):
    """w(k1) = N^-3 sum_{k2,k3} 1/(khat^2 + mu2); the zero mode is dropped when mu2 = 0.
    Momenta j and N-j are folded, so the work is about (N/2)^3."""
    j = np.arange(N//2 + 1)
    a, m = khat1(N)[j], np.where((j == 0) | (2*j == N), 1., 2.)
    den = a[:, None] + (a[:, None] + a[None, :]).ravel()[None, :] + mu2
    if mu2 == 0:
        den[0, 0] = np.inf
    w = ((m[:, None]*m[None, :]).ravel()/den).sum(1)/N**3
    return w[np.minimum(np.arange(N), N - np.arange(N))]


def nbig(mu2):
    """Side for the infinite-volume screened sum: N sqrt(mu2) >= 12 and N >= 96."""
    return max(96, 2*int(np.ceil(6/np.sqrt(mu2))))


def green(N, mu2=0.):
    """G(N, mu2) = (1/N^3) sum_k 1/(khat^2 + mu2), the propagator at the origin."""
    return marginal(N, mu2).sum()


@lru_cache(None)
def onaxis(N, mu2):
    """g(r) = G(N, mu2; r) for r = 0..N/2, the on-axis lattice propagator."""
    return np.cos(2*np.pi*np.outer(np.arange(N//2 + 1), np.arange(N))/N) @ marginal(N, mu2)


@lru_cache(None)
def shape(N, mu2):
    """t(r) = g(r)^2 - g(N/2)^2, r = 1..N/2-1."""
    g = onaxis(N, mu2)
    return g[1:N//2]**2 - g[N//2]**2


LOGS = np.linspace(np.log(1e-4), np.log(2.), 241)


@lru_cache(None)
def templates(N):
    return np.array([(lambda t: t/t[0])(shape(N, np.exp(x))) for x in LOGS])


def fit_mu2(N, y, e):
    """Minimise sum_r ((y_r - t(r)/t(1))/e_r)^2, r = 2..rmax, over log mu2 in [1e-4, 2]:
    grid scan, then golden section to 1e-7 in log mu2. Returns mu2, chi2, bound hit."""
    def chi(x):
        t = shape(N, np.exp(x))
        return (((y - t[1:len(y) + 1]/t[0])/e)**2).sum()
    i = int(np.argmin((((y - templates(N)[:, 1:len(y) + 1])/e)**2).sum(1)))
    lo, hi, q = LOGS[max(i - 1, 0)], LOGS[min(i + 1, len(LOGS) - 1)], (np.sqrt(5) - 1)/2
    while hi - lo > 1e-7:
        a, b = hi - q*(hi - lo), lo + q*(hi - lo)
        lo, hi = (lo, b) if chi(a) < chi(b) else (a, hi)
    x = (lo + hi)/2
    return np.exp(x), chi(x), i in (0, len(LOGS) - 1)


def green4(N):
    """Four-dimensional c4(N): the fourth momentum enters as a mass."""
    return np.mean([green(N, x) for x in khat1(N)])


def constants():
    c3 = (128*green(128) - 64*green(64))/64
    c4 = (48**2*green4(48) - 24**2*green4(24))/(48**2 - 24**2)
    assert abs(c3 - C3) < 1e-5 and abs(c4 - C4) < 1e-5, (c3, c4)
    print(f"c3 = {c3:.9f} (Richardson 64/128; N(c3(N)-c3) at N=128: "
          f"{128*(green(128)-C3):+.4f})   c4 = {c4:.9f} (24/48; N^2(c4(N)-c4) at N=48: "
          f"{48**2*(green4(48)-C4):+.4f})   M0 = 36(c4-1/8) = {M0:.5f}")


def load(path):
    d = json.load(open(path))
    p, M = d["params"], d["count"]
    if M <= 0:
        raise ValueError("count is zero")
    av = {k: np.asarray(v, float)/M for k, v in d["sums"].items()}
    return {"name": os.path.basename(path), "N": int(p["side"]), "beta": float(p["beta"]),
            "K": int(p["inner"]), "R": int(p["replicas"]), "M": M, "av": av,
            "measurements": p.get("measurements", M),
            "loops": "loopf" in av, "kind": os.path.basename(path).split("_")[0]}


def samples(av):
    """Replica means and the R leave-one-replica-out means."""
    R = len(av["adj"])
    return [{k: v.mean(0) for k, v in av.items()}] + \
        [{k: (v.sum(0) - v[i])/(R - 1) for k, v in av.items()} for i in range(R)]


def jack(f, sm):
    """f of the replica means and its jackknife error; nan where f is undefined."""
    with np.errstate(divide="ignore", invalid="ignore"):
        vals = np.array([f(a) for a in sm])
    return vals[0], np.sqrt((len(sm) - 2)*vals[1:].var(0))


def var_y(m):
    return .5*(m[2] - m[0]**2 + m[3] - m[1]**2)


def observables(run):
    N, b, h = run["N"], run["beta"], run["N"]//2
    av, o = samples(run["av"]), {}
    o["ylin"] = jack(lambda a: b*(1 - a["adj"][0]), av)
    o["adj1"] = jack(lambda a: a["adj"][0], av)
    o["adjh"] = jack(lambda a: a["adj"][h - 1], av)
    u = jack(lambda a: np.log(a["adj"][h - 1])/(h*np.log(a["adj"][0])), av)
    o["U"] = u if o["adjh"][0] > 10*o["adjh"][1] else (np.nan, np.nan)
    o["pairh"] = jack(lambda a: a["pair"][h - 1, h], av)
    up = jack(lambda a: np.log(a["pair"][h - 1, h])/(h*np.log(a["pair"][0, h])), av)
    o["Upair"] = up if o["pairh"][0] > 10*o["pairh"][1] else (np.nan, np.nan)
    o["cpair"] = jack(lambda a: np.log(a["pair"][0, h])/np.log(a["adj"][0]), av)
    o["pair"] = jack(lambda a: a["pair"][0, 1:h + 1], av)
    o["rho"] = jack(lambda a: (a["moments"][4] - a["moments"][0]*a["moments"][1])
                    / var_y(a["moments"]), av)
    m = av[0]["moments"]
    o["meany"], o["vary"] = (m[0] + m[1])/2, var_y(m)
    o["plaq"] = jack(lambda a: a["diag"][0], av)
    if run["loops"]:
        o["yloop1"] = jack(lambda a: b*(1 - a["loopf"][0]), av)
        o["yloopn"] = jack(lambda a: b*(1 - a["loopf"][h - 1]), av)
        o["cloop"] = jack(lambda a: np.log(a["loopa"][0])/np.log(a["loopf"][0]), av)
    o["g"], o["c3n"] = green(N, M0/b), green(N)
    o["scr"] = screening(N, b, av) if run["kind"] == "run" else None
    if run["kind"] == "run" and run["loops"] and b >= 12:
        o["loops"] = loop_offsets(run)
    return o


def screening(N, b, sm):
    """Shape fit of D(r)/D(1) for the screening mass, with a jackknife over refits."""
    h = N//2
    D = lambda a: a["pair"][0, 1:h] - a["pair"][0, h]
    d, de = jack(D, sm)
    ok = (d > 3*de)[:min(6, h - 1)]
    rmax = int(np.cumprod(ok).sum())
    if rmax < 3:
        return {"rmax": rmax}
    ratio = lambda a: D(a)[1:rmax]/D(a)[0]
    y, e = jack(ratio, sm)
    fits = [fit_mu2(N, ratio(a), e) for a in sm]
    mu = np.array([f[0] for f in fits])*b
    tp, t0 = shape(N, M0/b), shape(N, 0.)
    chi = lambda t: (((y - t[1:rmax]/t[0])/e)**2).sum()
    return {"rmax": rmax, "mu": (mu[0], np.sqrt((len(mu) - 2)*mu[1:].var())),
            "chi2": fits[0][1], "edge": sum(f[2] for f in fits),
            "a1": jack(lambda a: D(a)[0]*b*b/(16*tp[0]), sm), "chip": chi(tp), "chi0": chi(t0)}


def fmt(v, e, d=5, scale=1.):
    if not np.isfinite(v):
        return "-"
    v, e = v*scale, e*scale
    return f"{v:.{d}f}(" + (f"{e*10**d:.0f})" if np.isfinite(e) else "?)")


def table_a(runs):
    loops = any(r["loops"] for r in runs)
    print(f"\nTable A  weak-coupling series (run_*): Y = beta(1 - adj[1]) against 18 G(N, M0/beta) "
          f"and 18 c3(N); Cpair, Cloop offsets in 1e-4")
    head = (f"{'N':>3} {'beta':>6} {'K':>4} {'Ylin':>12} {'18G':>8} {'18c3(N)':>8} "
            f"{'U':>11} {'Upair':>11} {'Cpair-8/9':>11} {'rho':>11} {'<Y>':>7} {'var Y':>7}")
    if loops:
        head += f" {'Yloop(1)':>12} {'Yloop(N/2)':>12} {'Cloop-9/4':>11}"
    print(head)
    for r in runs:
        o = r["obs"]
        line = (f"{r['N']:3} {r['beta']:6g} {r['K']:4} {fmt(*o['ylin'], 4):>12} {18*o['g']:8.4f} "
                f"{18*o['c3n']:8.4f} {fmt(*o['U'], 4):>11} {fmt(*o['Upair'], 4):>11} "
                f"{fmt(o['cpair'][0] - 8/9, o['cpair'][1], 2, 1e4):>11} {fmt(*o['rho'], 4):>11} "
                f"{o['meany']:7.4f} {o['vary']:7.3f}")
        if r["loops"]:
            line += (f" {fmt(*o['yloop1'], 4):>12} {fmt(*o['yloopn'], 4):>12} "
                     f"{fmt(o['cloop'][0] - 9/4, o['cloop'][1], 2, 1e4):>11}")
        elif loops:
            line += f" {'-':>12} {'-':>12} {'-':>11}"
        print(line)


def table_b(runs):
    print("\nTable B  order of the conditional measure: overlaps at L = 1")
    print(f"{'beta':>6} {'N':>3} {'K':>4} {'P_spatial':>10} {'adj[1]':>13} {'pair r=1':>9} "
          f"{'r=2':>8} {'r=3':>8} {'r=N/2':>14} {'rho':>8}   file")
    for r in runs:
        o, h = r["obs"], r["N"]//2
        p, pe = o["pair"]
        cols = " ".join(f"{p[i]:8.5f}" if i < h else f"{'-':>8}" for i in (1, 2))
        print(f"{r['beta']:6g} {r['N']:3} {r['K']:4} {o['plaq'][0]:10.6f} {fmt(*o['adj1']):>13} "
              f"{p[0]:9.5f} {cols} {fmt(p[h - 1], pe[h - 1], 6):>14} {o['rho'][0]:8.4f}   "
              f"{r['name']}")


def table_c(runs):
    print(f"\nTable C  screening mass from the shape of D(r) = pair[1][r] - pair[1][N/2] "
          f"against t(r) = g(r)^2 - g(N/2)^2, r = 1..rmax; prediction mu2 beta = M0; "
          f"a1 = D(1) beta^2/(16 t(1)) at mu2 = M0/beta; * = fit at a bound")
    print(f"{'N':>3} {'beta':>6} {'N mu':>6} {'rmax':>4} {'mu2*beta':>12} {'M0':>7} "
          f"{'chi2':>7} {'dof':>3} {'a1':>11} {'chi2 pred':>9} {'chi2 m=0':>9}")
    for r in runs:
        c = r["obs"]["scr"]
        head = f"{r['N']:3} {r['beta']:6g} {r['N']*np.sqrt(M0/r['beta']):6.2f} {c['rmax']:4}"
        if "mu" not in c:
            print(head + f" {'-':>12}")
            continue
        flag = "*" if c["edge"] else " "
        print(head + f" {fmt(*c['mu'], 3):>11}{flag} {M0:7.4f} {c['chi2']:7.2f} {c['rmax'] - 2:3} "
              f"{fmt(*c['a1'], 3):>11} {c['chip']:9.1f} {c['chi0']:9.1f}")


def screening_mean(runs):
    use = [r for r in runs if r["N"]*np.sqrt(M0/r["beta"]) >= 3.4 and r["beta"] >= 12
           and "mu" in r["obs"]["scr"]]
    if not use:
        print("Weighted mean of mu2*beta: no bulk run with beta >= 12 has a fit")
        return None
    x, e = np.array([r["obs"]["scr"]["mu"] for r in use]).T
    w = 1/e**2
    mean, err = (w*x).sum()/w.sum(), 1/np.sqrt(w.sum())
    chi2 = (w*(x - mean)**2).sum()
    print(f"Weighted mean of mu2*beta over bulk runs with beta >= 12: {mean:.4f} +- {err:.4f} "
          f"(M0 = {M0:.4f}), chi2 = {chi2:.2f}, dof = {len(use) - 1}; (N, beta) = "
          + ", ".join(f"({r['N']}, {r['beta']:g})" for r in use))
    return mean, err


def loop_offsets(run):
    """Yloop(r) - 16 (g(0) - g(r)), r = 1..N/2, screened and massless, and the Yloop errors."""
    N, b, h = run["N"], run["beta"], run["N"]//2
    y, e = jack(lambda a: b*(1 - a["loopf"][:h]), samples(run["av"]))
    return [y - 16*(g[0] - g[1:]) for g in (onaxis(N, M0/b), onaxis(N, 0.))], e


def table_d(runs):
    print("\nTable D  loop overlaps: offset Yloop(r) - 16 (g(0) - g(r)); at leading order the "
          "offset is zero; a constant offset is an O(1/beta) correction common to all widths")
    print(f"{'N':>3} {'beta':>6} {'N mu':>6} {'propagator':>10} {'r=1':>8} {'r=2':>8} {'r=3':>8} "
          f"{'r=4':>8} {'r=N/2':>8} {'spread':>8} {'err Yloop(N/2)':>15}")
    for r in runs:
        (scr, free), e = r["obs"]["loops"]
        nmu = r["N"]*np.sqrt(M0/r["beta"])
        for label, off, tail in (("screened", scr, f"{e[-1]:15.4f}"), ("massless", free, "")):
            cols = " ".join(f"{off[i]:+8.4f}" if i < len(off) else f"{'-':>8}"
                            for i in (0, 1, 2, 3))
            print(f"{r['N']:3} {r['beta']:6g} {nmu:6.2f} {label:>10} {cols} {off[-1]:+8.4f} "
                  f"{np.ptp(off):8.4f} {tail}".rstrip())


def plateau(path):
    d = json.load(open(path))
    v = np.asarray(d["values"], float).mean(0)[:, :, d["columns"].index("adj[1]")]
    m, e = v.mean(1), v.std(1, ddof=1)/np.sqrt(v.shape[1])
    p = d["params"]
    print(f"\nPlateau {os.path.basename(path)}: N = {p['side']}, beta = {p['beta']:g}, "
          f"{len(d['values'])} configs x {v.shape[1]} replicas; adj[1] against inner sweeps k")
    for k, a, b in zip(d["k"], m, e):
        print(f"  k = {k:4}  adj[1] = {a:.6f} +- {b:.6f}")
    assert d["k"][0] == 0 and np.abs(v[0] - 1).max() < 1e-12, (path, v[0])


def combine(rs):
    """Inverse-variance mean of Ylin over runs sharing (N, beta)."""
    y, e = np.array([r["obs"]["ylin"] for r in rs]).T
    w = 1/e**2
    return (w*y).sum()/w.sum(), 1/np.sqrt(w.sum())


def by_side(runs, b):
    sides = sorted({r["N"] for r in runs if r["beta"] == b})
    return {N: [r for r in runs if r["beta"] == b and r["N"] == N] for N in sides}


def residuals(runs):
    """Largest lattice per beta against the finite- and infinite-volume screened sums."""
    tests, betas = [], sorted({r["beta"] for r in runs if r["beta"] >= 6})
    if not betas:
        return tests
    mu_min = M0/betas[-1]
    n = nbig(mu_min)
    drift = abs(green(2*n, mu_min) - green(n, mu_min))
    tests.append((drift < 1e-7, f"G_inf doubling {n} -> {2*n} changes it by {drift:.1e}"))
    lim = -18*np.sqrt(M0)/(4*np.pi)
    print(f"\nLargest lattice per beta (same-(N, beta) runs combined by inverse variance). The "
          f"screened form predicts that (Y - 18 c3) sqrt(beta) tends to -18 sqrt(M0)/(4 pi) = "
          f"{lim:.4f} with corrections of order beta^(-1/2), and that the two middle columns stay "
          f"of order one; the unscreened form predicts that the last column tends to zero. "
          f"G_inf = G(Nbig, M0/beta), Nbig sqrt(mu2) >= 12; doubling Nbig at beta = "
          f"{betas[-1]:g} changes it by {drift:.1e}.")
    print(f"{'beta':>6} {'N':>3} {'runs':>4} {'N mu':>6} {'Ylin':>12} {'(Y-18G(N))beta':>15} "
          f"{'(Y-18G_inf)beta':>16} {'(Y-18c3)sqrt(beta)':>19}")
    for b in betas:
        N, rs = max(by_side(runs, b).items())
        y, e = combine(rs)
        gi = green(nbig(M0/b), M0/b)
        dg, di, dc = (y - 18*green(N, M0/b))*b, (y - 18*gi)*b, (y - 18*C3)*np.sqrt(b)
        print(f"{b:6g} {N:3} {len(rs):4} {N*np.sqrt(M0/b):6.2f} {fmt(y, e, 4):>12} "
              f"{fmt(dg, e*b, 3):>15} {fmt(di, e*b, 3):>16} {fmt(dc, e*np.sqrt(b), 3):>19}"
              + ("" if N*np.sqrt(M0/b) >= 3.4 else "   N mu < 3.4: torus zero modes, not asserted"))
        if b >= 12 and N*np.sqrt(M0/b) >= 3.4:
            tests.append((.5 < di < 2.5, f"(Y - 18 G_inf) beta = {di:.3f} at beta = {b:g}, N = {N}"))
    return tests


def size_table(runs):
    """Ylin(N2) - Ylin(N1) for consecutive bulk sides against the screened and free sums."""
    tests = []
    print("\nSize dependence between consecutive bulk sides (N sqrt(M0/beta) >= 3.4)")
    print(f"{'beta':>6} {'N1':>3} {'N2':>3} {'Y(N2)-Y(N1)':>14} {'screened':>9} {'free':>9}")
    for b in sorted({r["beta"] for r in runs}):
        sides = {N: combine(rs) for N, rs in by_side(runs, b).items()
                 if N*np.sqrt(M0/b) >= 3.4}
        ns = sorted(sides)
        for n1, n2 in zip(ns, ns[1:]):
            d, e = sides[n2][0] - sides[n1][0], np.hypot(sides[n1][1], sides[n2][1])
            sp, fp = 18*(green(n2, M0/b) - green(n1, M0/b)), 18*(green(n2) - green(n1))
            print(f"{b:6g} {n1:3} {n2:3} {fmt(d, e, 4):>14} {sp:+9.4f} {fp:+9.4f}")
            tests.append((abs(d - sp) < abs(d - fp) and abs(d - fp) > 5*e,
                          f"size change beta = {b:g}, {n1} -> {n2}: {d:.4f}({e:.4f}), "
                          f"screened {sp:.4f}, free {fp:.4f}"))
    return tests


def k_doubling(runs):
    """Same (N, beta), different inner sweeps K: Ylin and mu2*beta differences."""
    tests = []
    pairs = [(r1, r2) for r1 in runs for r2 in runs if r1["N"] == r2["N"]
             and r1["beta"] == r2["beta"] and r1["K"] < r2["K"]]
    if pairs:
        print("\nInner-sweep check: runs sharing (N, beta), larger K minus smaller K")
    for r1, r2 in pairs:
        (y1, e1), (y2, e2) = r1["obs"]["ylin"], r2["obs"]["ylin"]
        d, e = y2 - y1, np.hypot(e1, e2)
        c1, c2 = r1["obs"]["scr"], r2["obs"]["scr"]
        mu = (f"  mu2*beta {fmt(c2['mu'][0] - c1['mu'][0], np.hypot(c1['mu'][1], c2['mu'][1]), 3)}"
              if "mu" in c1 and "mu" in c2 else "")
        print(f"  N = {r1['N']}, beta = {r1['beta']:g}, K = {r1['K']} -> {r2['K']}: "
              f"Ylin {fmt(d, e, 4)}{mu}")
        tests.append((abs(d) < 4*e, f"K doubling {r1['name']} -> {r2['name']}: {d:.4f}({e:.4f})"))
    return tests


def checks(series, order, mean, tests):
    failed = [msg for ok, msg in tests if not ok]
    assert not failed, failed
    if mean is not None:
        assert abs(mean[0] - M0) < 3*mean[1], mean
    for r in series:
        if "loops" in r["obs"] and r["N"] >= 24 and r["N"]*np.sqrt(M0/r["beta"]) >= 3.4:
            scr, free = r["obs"]["loops"][0]
            assert np.ptp(scr) < .5*np.ptp(free), (r["name"], np.ptp(scr), np.ptp(free))
    for r in series:
        o, b = r["obs"], r["beta"]
        if b >= 24:
            assert abs(o["cpair"][0] - 8/9) < 2e-3, (r["name"], o["cpair"])
            assert abs(o["rho"][0] - 1/9) < 0.006, (r["name"], o["rho"])
            if r["loops"]:
                assert abs(o["cloop"][0] - 9/4) < 5e-3, (r["name"], o["cloop"])
        if b >= 12 and np.isfinite(o["U"][0]):
            assert abs(o["U"][0] - 1) < 0.01, (r["name"], o["U"])
        if b >= 12 and np.isfinite(o["Upair"][0]):
            assert abs(o["Upair"][0] - 1) < 0.01, (r["name"], o["Upair"])
    for b in (6., 12.):
        y16 = [r["obs"]["ylin"] for r in series if r["beta"] == b and r["N"] == 16]
        y24 = [r["obs"]["ylin"] for r in series if r["beta"] == b and r["N"] == 24]
        for (v1, e1) in y16:
            for (v2, e2) in y24:
                assert abs(v1 - v2) < 4*np.hypot(e1, e2) + 1e-3, (b, v1, e1, v2, e2)
    for r in series:
        c = r["obs"]["scr"]
        if r["N"] >= 16 and 12 <= r["beta"] <= 24:
            assert "mu" in c, (r["name"], "no screening fit", c)
            assert abs(c["mu"][0] - M0) < max(.25, 3*c["mu"][1]), (r["name"], c["mu"])
            assert c["chi0"] - c["chip"] > 20, (r["name"], c["chi0"], c["chip"])
    for r in order:
        p = r["obs"]["pair"][0][r["N"]//2 - 1]
        assert not r["beta"] <= 5.0 or p < 1e-3, (r["name"], p)
        assert not r["beta"] >= 5.5 or p > 0.1, (r["name"], p)


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    folder = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "data", "line_lifetime")
    runs = []
    files = sorted(glob.glob(os.path.join(folder, "*.json")))
    plateaus = [f for f in files if os.path.basename(f).startswith("plateau_")]
    for f in sorted(set(files) - set(plateaus)):
        try:
            runs.append(load(f))
        except (OSError, ValueError, KeyError, TypeError, IndexError) as exc:
            print(f"warning: skipping {os.path.basename(f)} ({type(exc).__name__}: {exc})")
    for r in runs:
        r["obs"] = observables(r)
        if r["M"] != r["measurements"]:
            print(f"warning: {r['name']} count differs from params")
    constants()
    series = sorted((r for r in runs if r["kind"] == "run"),
                    key=lambda r: (r["N"], r["beta"], r["K"]))
    order = sorted((r for r in runs if r["kind"] in ("scan", "fine")
                    or (r["kind"].startswith("k") and r["kind"][1:].isdigit())
                    or (r["kind"] == "run" and r["beta"] == 6)),
                   key=lambda r: (r["beta"], r["N"], r["K"]))
    table_a(series)
    up = [(abs(r["obs"]["Upair"][0] - 1), abs(r["obs"]["Upair"][0] - 1)/r["obs"]["Upair"][1],
           r["N"], r["beta"]) for r in series if r["beta"] >= 12 and np.isfinite(r["obs"]["Upair"][0])]
    if up:
        a, b = max(up), max(up, key=lambda t: t[1])
        print(f"Upair, beta >= 12: largest |Upair - 1| = {a[0]:.4f} (N = {a[2]}, beta = {a[3]:g}); "
              f"largest in errors {b[1]:.1f} sigma (N = {b[2]}, beta = {b[3]:g})")
    table_b(order)
    table_c(series)
    mean = screening_mean(series)
    tests = residuals(series) + size_table(series) + k_doubling(series)
    table_d([r for r in series if "loops" in r["obs"]])
    for f in plateaus:
        plateau(f)
    checks(series, order, mean, tests)
    print(f"\n{len(runs)} run files and {len(plateaus)} plateau file(s); constants, Casimir "
          f"ratios, uniformity of adj and pair, electric fraction, N = 16/24 agreement, screening mass of the "
          f"pair correlation and its weighted mean, infinite-volume residuals, size dependence, "
          f"K doubling, loop offset spreads, plateau start and the "
          f"order of the conditional measure pass")


if __name__ == "__main__":
    main()
