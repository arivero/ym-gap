"""Helium-4 arithmetic and cold neutral matter near the Fe-Ni transitions (notes/iron-nickel.md).

Minimizes the Gibbs energy per baryon at given pressure over pure bcc crystals and ordered
binary crystals in a degenerate relativistic electron gas, on AME2020 masses.

Sources for the method:
  Chamel & Fantina, arXiv:2103.06073, Eqs. (8)-(13), (41)-(42), (88)-(89), Tables I, III, IV.
  Chamel, arXiv:2003.00983, Eqs. (5), (6), (37), (38), (40), Table I.
  Baiko, Potekhin & Yakovlev value of the bcc phonon moment u1 = 0.5113875 is used only as a
  check of the phonon sum written here.

Run `make iron-nickel`. `--ame mass_1.mas20` repeats the search over the full table.
`--select mass_1.mas20` rewrites the short table. Needs NumPy.
"""

import argparse
import itertools
import math
from pathlib import Path

import numpy as np

ALPHA = 1 / 137.035999084
HBARC = 197.3269804              # MeV fm
ME = 0.51099895                  # MeV
U = 931.49410242                 # MeV
LAMBDA = HBARC / ME              # fm
C_BCC = -1.444231
KL = C_BCC * ALPHA * HBARC       # lattice energy per electron: KL * ne^(1/3) * f

TABLE = Path(__file__).parent / "data" / "iron_nickel_ame2020.txt"

# name: (C, eta, zeta, fraction of species 1); arXiv:2103.06073, Table I
STRUCTURES = {
    "CsCl": (-1.444231, 0.389821, 0.389821, 1 / 2),
    "fcc1": (-1.418649, 0.403981, 0.403981, 1 / 2),
    "fcc2": (-1.39349, 0.239521, 0.592901, 1 / 3),
    "sc2": (-1.444141, 0.654710, 0.154710, 3 / 4),
    "p1": (-1.36588, 0.785206, 0.121479, 4 / 5),
    "p2": (-1.36588, 0.311629, 0.514083, 2 / 5),
    "p3": (-1.36588, 0.121479, 0.660206, 1 / 5),
    "hcp": (-1.444083, 0.345284, 0.345284, 1 / 2),
}


# ---------------------------------------------------------------- masses

def parse_ame(path):
    """Rows without estimated values: (name, Z, A, mass excess MeV, error MeV)."""
    rows = []
    for line in Path(path).read_text().splitlines():
        try:
            z, a = int(line[9:14]), int(line[14:19])
            value, error = line[28:].split()[:2]      # AME2012, 2016 and 2020 layouts
            d, e = float(value) / 1000, float(error) / 1000     # "#" marks estimates: skipped
        except ValueError:
            continue
        rows.append((f"{a}{line[20:23].strip()}", z, a, d, e))
    return rows


def read_short():
    rows = []
    for line in TABLE.read_text().splitlines():
        if line and not line.startswith("#"):
            name, z, a, d, e = line.split()
            rows.append((name, int(z), int(a), float(d) / 1000, float(e) / 1000))
    return rows


def electron_binding(z):
    """Total atomic electron binding in MeV, arXiv:2003.00983, Eq. (40)."""
    return 1.44381e-5 * z**2.39 + 1.55468e-12 * z**5.35


# ---------------------------------------------------------------- phases

class Phase:
    """A crystal. m = (mean M'c^2)/(mean A) - u, ye = Zbar/Abar, f = lattice function."""

    def __init__(self, name, m, ye, f, abar, exchange):
        self.name, self.m, self.ye, self.f, self.abar = name, m, ye, f, abar
        self.ex = ALPHA / (2 * math.pi) if exchange else 0.0

    def state(self, p):
        """Relativity parameter x at pressure p (MeV fm^-3), by Newton iteration."""
        k = 1 / (3 * math.pi**2 * LAMBDA**3)
        x = (12 * math.pi**2 * p * LAMBDA**3 / ME) ** 0.25 + (15 * math.pi**2 * p * LAMBDA**3 / ME) ** 0.2
        for _ in range(60):
            n = k * x**3
            r = math.sqrt(1 + x * x)
            pe = electron_pressure(x) * (1 + self.ex)
            val = pe + KL * self.f * n ** (4 / 3) / 3 - p
            der = ME / (3 * math.pi**2 * LAMBDA**3) * x**4 / r * (1 + self.ex) + 4 * KL * self.f * n ** (4 / 3) / (3 * x)
            step = val / der
            x = max(x - step, x / 3)
            if abs(step) < 1e-14 * x:
                return x
        raise RuntimeError("no convergence")

    def g(self, p):
        """Gibbs energy per baryon minus u, in MeV."""
        x = self.state(p)
        n = x**3 / (3 * math.pi**2 * LAMBDA**3)
        mu = ME * math.sqrt(1 + x * x)
        return self.m + self.ye * (mu * (1 + self.ex) - ME + 4 / 3 * KL * n ** (1 / 3) * self.f)


def electron_pressure(x):
    if x < 0.05:
        return ME / (15 * math.pi**2 * LAMBDA**3) * (x**5 - 5 / 14 * x**7)
    r = math.sqrt(1 + x * x)
    return ME / (8 * math.pi**2 * LAMBDA**3) * (x * (2 / 3 * x * x - 1) * r + math.asinh(x))


def z_screened(z):
    """Z_eff^(2/3), arXiv:2003.00983, Eqs. (5)-(6)."""
    b1 = 1 - 1.1866 * z**-0.267 + 0.27 / z
    zeff = z * (1 + ALPHA * 12 ** (4 / 3) / (35 * math.pi ** (1 / 3)) * b1 * z ** (2 / 3)) ** 1.5
    return zeff ** (2 / 3)


def pure(row, exchange=False, screening=False):
    name, z, a, d, _ = row
    f = z_screened(z) if screening and z > 1 else z ** (2 / 3)
    return Phase(name, (d + electron_binding(z)) / a, z / a, f, a, exchange)


def compound(r1, r2, structure="CsCl", exchange=False):
    c, eta, zeta, xi = STRUCTURES[structure]
    (n1, z1, a1, d1, _), (n2, z2, a2, d2, _) = r1, r2
    z = xi * z1 + (1 - xi) * z2
    a = xi * a1 + (1 - xi) * a2
    m = (xi * (d1 + electron_binding(z1)) + (1 - xi) * (d2 + electron_binding(z2))) / a
    f = c / C_BCC * z ** (-4 / 3) * (eta * z1 * z1 + zeta * z2 * z2 + (1 - eta - zeta) * z1 * z2)
    return Phase(f"{n1}+{n2} {structure}", m, z / a, f, a, exchange)


def crossing(a, b, lo=1e-12, hi=3e-6):
    """Pressure where g_a = g_b and b (the denser phase) takes over; None if absent."""
    if not (a.g(lo) < b.g(lo) and a.g(hi) > b.g(hi)):
        return None
    for _ in range(80):
        mid = math.sqrt(lo * hi)
        if a.g(mid) < b.g(mid):
            lo = mid
        else:
            hi = mid
        if hi / lo - 1 < 1e-11:
            break
    return math.sqrt(lo * hi)


def sequence(phases, start, pmax):
    """Ground states from pressure zero upwards: repeatedly take the lowest next crossing."""
    seq, current, p = [(start, 0.0)], start, 1e-11
    while True:
        best = None
        for other in phases:
            if other.g(pmax) >= current.g(pmax) or other.g(p) < current.g(p):
                continue
            pc = crossing(current, other, p, pmax)
            if pc is not None and (best is None or pc < best[0]):
                best = (pc, other)
        if best is None:
            return seq
        p, current = best[0] * (1 + 1e-10), best[1]
        seq.append((current, best[0]))


def analytic(a, b, exchange=False):
    """Closed-form transition between two pure bcc phases, to first order in the lattice term.

    mu (1 + alpha/2pi) + C alpha hbar c ne^(1/3) F = mu_t,  arXiv:2003.00983, Eqs. (2)-(4), (13).
    Returns mu_t, F and the electron chemical potential mu of phase a at the transition.
    """
    dy = a.ye - b.ye
    mu_t = (b.m - a.m) / dy + ME
    ca = a.f * a.ye      # Z^(5/3)/A
    cb = b.f * b.ye
    big_f = (4 / 3 * ca - a.f * b.ye / 3 - cb) / dy
    ft = KL * big_f / (3 * math.pi**2) ** (1 / 3) / HBARC
    g = mu_t / ME
    e = 1 + (ALPHA / (2 * math.pi) if exchange else 0.0)
    x = g * e * (math.sqrt(max(0.0, 1 - (e * e - ft * ft) / g**2)) - ft / e) / (e * e - ft * ft)
    return mu_t, big_f, ME * math.sqrt(1 + x * x)


# ---------------------------------------------------------------- lattice sums

def gamma_upper(s, x):
    if s == 2:
        return math.exp(-x) * (1 + x)
    if s == -0.5:
        return 2 * (math.exp(-x) / math.sqrt(x) - math.sqrt(math.pi) * math.erfc(math.sqrt(x)))
    raise ValueError(s)


def epstein_m4(half_shift, cut=5):
    """Sum over m in Z^3, m != 0, of exp(2 pi i m.c)/|m|^4, c = 0 or (1/2,1/2,1/2)."""
    total = 0.0
    for m in itertools.product(range(-cut, cut + 1), repeat=3):
        m2 = sum(v * v for v in m)
        if m2:
            sign = (-1) ** sum(m) if half_shift else 1
            total += sign * gamma_upper(2, math.pi * m2) / (math.pi * m2) ** 2
        shifted = sum((v + (0.5 if half_shift else 0)) ** 2 for v in m)
        if shifted:
            x = math.pi * shifted
            total += gamma_upper(-0.5, x) * x**0.5
    total += -1 / 2
    if not half_shift:
        total += 1 / (2 - 1.5)
    return total * math.pi**2       # Gamma(2) = 1


def screening_per_electron(z1, z2, ne, mu):
    """Static linear-response (Thomas-Fermi) screening energy of a CsCl-type crystal, MeV.

    z1 = z2 gives the bcc crystal. k_TF^2 = 4 alpha p_F mu / pi.
    """
    p = math.sqrt(mu * mu - ME * ME) / HBARC
    k2 = 4 * ALPHA * p * (mu / HBARC) / math.pi
    s_all, s_alt = epstein_m4(False), epstein_m4(True)
    even, odd = (s_all + s_alt) / 2, (s_all - s_alt) / 2
    ztot = z1 + z2
    cell = (ztot / ne) ** (1 / 3)
    total = (z1 + z2) ** 2 * even + (z1 - z2) ** 2 * odd
    return -HBARC * ALPHA * k2 * cell * total / (8 * math.pi**3 * ztot)


class Phonons:
    """Harmonic phonons of point ions on the two sites of a CsCl cell, rigid electrons.

    Cell side 1. T(q) is the Ewald sum of the second derivatives of 1/r.
    """

    def __init__(self, eta=3.0, cut=3):
        self.eta = eta
        rng = range(-cut, cut + 1)
        cells = np.array(list(itertools.product(rng, repeat=3)), float)
        self.real, self.hess = [], []
        for shift in (0.0, 0.5):
            x = cells + shift
            r = np.linalg.norm(x, axis=1)
            x, r = x[r > 0], r[r > 0]
            gauss = 2 * eta / math.sqrt(math.pi) * np.exp(-(eta * r) ** 2)
            erfc = np.array([math.erfc(eta * v) for v in r])
            d1 = -erfc / r**2 - gauss / r
            d2 = 2 * erfc / r**3 + 2 * gauss / r**2 + 2 * eta**2 * gauss
            unit = x / r[:, None]
            outer = unit[:, :, None] * unit[:, None, :]
            self.real.append(x)
            self.hess.append((d2 - d1 / r)[:, None, None] * outer + (d1 / r)[:, None, None] * np.eye(3))
        self.g_int = cells
        self.t0 = [self.t(np.zeros(3), s) for s in (0, 1)]

    def t(self, q, s):
        """s = 0: same sublattice; s = 1: the other sublattice."""
        short = np.tensordot(np.exp(1j * self.real[s] @ q), self.hess[s], axes=1)
        k = q + 2 * math.pi * self.g_int
        k2 = np.sum(k * k, axis=1)
        keep = k2 > 1e-12
        phase = (-1.0) ** (np.sum(self.g_int, axis=1) * s)
        w = 4 * math.pi * np.exp(-k2 / (4 * self.eta**2)) / np.where(keep, k2, 1) * keep * phase
        smooth = -(k * w[:, None]).T @ k
        own = 4 * self.eta**3 / (3 * math.sqrt(math.pi)) * np.eye(3) if s == 0 else 0
        return short + smooth + own

    def frequencies(self, q, z, m):
        d = np.zeros((6, 6), complex)
        tq = [self.t(q, 0), self.t(q, 1)]
        for i in range(2):
            for j in range(2):
                block = -z[i] * z[j] * tq[i != j] / math.sqrt(m[i] * m[j])
                if i == j:
                    block = block + sum(z[i] * z[k] * self.t0[i != k] for k in range(2)) / m[i]
                d[3 * i:3 * i + 3, 3 * j:3 * j + 3] = block
        w2 = np.linalg.eigvalsh((d + d.conj().T) / 2)
        if w2[0] < -1e-6 * w2[-1]:
            raise RuntimeError("unstable lattice")
        return np.sqrt(np.clip(w2, 0, None)), w2.sum()

    def mean_sum(self, species, mesh):
        """Brillouin-zone average of sum of omega, for several (z, m) pairs; also sum-rule error."""
        half = mesh // 2
        pts = [(2 * np.pi * (np.array(i) + 0.5) / mesh, len(set(itertools.permutations(i))))
               for i in itertools.combinations_with_replacement(range(half), 3)]
        out = np.zeros(len(species))
        err = 0.0
        for q, weight in pts:
            tq = [self.t(q, 0), self.t(q, 1)]
            saved, self.t = self.t, lambda _q, s, tq=tq: tq[s]
            for i, (z, m) in enumerate(species):
                w, trace = self.frequencies(q, z, m)
                out[i] += weight * w.sum()
                rule = 4 * math.pi * (z[0] + z[1]) * (z[0] / m[0] + z[1] / m[1])
                err = max(err, abs(trace / rule - 1))
            self.t = saved
        return out / half**3, err


def zero_point(r1, r2, ne, mesh):
    """Zero-point energy per baryon of CsCl minus that of the two bcc crystals at the same ne, MeV."""
    z = (r1[1], r2[1])
    m = tuple(r[2] * U + r[3] + electron_binding(r[1]) - r[1] * ME for r in (r1, r2))
    species = [(z, m), ((z[0], z[0]), (m[0], m[0])), ((z[1], z[1]), (m[1], m[1]))]
    ph = Phonons()
    sums, err = ph.mean_sum(species, mesh)
    energies = []
    for (zz, _), total in zip(species, sums):
        cell = (zz[0] + zz[1]) / ne
        # omega^2 [fm^-2] = alpha hbar c * z z / (m a^3) * (dimensionless eigenvalue)
        energies.append(0.5 * total * HBARC * math.sqrt(ALPHA * HBARC / cell))
    a = [r1[2], r2[2]]
    mix = (energies[1] + energies[2]) / 2 / (a[0] + a[1])
    u1 = sums[1] / 6 / math.sqrt(4 * math.pi * 2 * z[0] ** 2 / m[0])
    return energies[0] / (a[0] + a[1]) - mix, mix, u1, err


# ---------------------------------------------------------------- report

def nearby(rows, window=0.010):
    """Nuclides within `window` MeV per baryon of the best pure crystal at some pressure."""
    phases = [pure(r) for r in rows]
    keep = set()
    base = np.array([p.m for p in phases])
    ye = np.array([p.ye for p in phases])
    f = np.array([p.f for p in phases])
    for p in np.geomspace(1e-12, 6e-8, 120):
        ref = pure(rows[0])
        ref.f = 9.0
        x = ref.state(p)
        mu = ME * math.sqrt(1 + x * x)
        ne = x**3 / (3 * math.pi**2 * LAMBDA**3)
        approx = base + ye * (mu - ME + KL * ne ** (1 / 3) * f)
        keep.update(np.nonzero(approx < approx.min() + window)[0].tolist())
    return [rows[i] for i in sorted(keep, key=lambda i: (rows[i][1], rows[i][2]))]


def width_first_order(r1, r2, c):
    """(P2 - P1)/P12 to lowest order in alpha, ultrarelativistic: arXiv:2103.06073, Eq. (86)."""
    z1, a1, z2, a2 = r1[1], r1[2], r2[1], r2[2]
    z, a = (z1 + z2) / 2, (a1 + a2) / 2
    mean53 = (z1 ** (5 / 3) + z2 ** (5 / 3)) / 2
    return (4 * C_BCC * ALPHA / (3 * math.pi**2) ** (1 / 3) * z * a * (a2 * z1 - a1 * z2)
            / ((z1 * a - z * a1) * (z2 * a - z * a2)) * (c.f - mean53 / z))


def widths(by_name, pairs, exchange):
    out = []
    for n1, n2 in pairs:
        r1, r2 = by_name[n1], by_name[n2]
        a, b, c = pure(r1, exchange), pure(r2, exchange), compound(r1, r2, exchange=exchange)
        p12, pin, pout = crossing(a, b), crossing(a, c), crossing(c, b)
        out.append((r1, r2, a, b, c, p12, pin, pout))
    return out


def alpha_check():
    """Part A: B(4He) - B(3H) - B(3He) + B(2H) from published binding energies (MeV)."""
    bd = 2.224566                               # AME2020
    rows = (  # label, B(3H), B(3He), B(4He)
        ("experiment (AME2020)", 8.481795, 7.718040, 28.295662),
        ("arXiv:nucl-th/0208023 NLO 500", 8.54, 8.54, 29.57),
        ("arXiv:nucl-th/0208023 NLO 600", 7.53, 7.53, 23.87),
        ("arXiv:nucl-th/0208023 NNLO 500", 8.68, 8.68, 29.51),
        ("arXiv:nucl-th/0208023 NNLO 600", 8.68, 8.68, 29.98),
        ("  its np, no-Coulomb 'experiment'", 8.68, 8.68, 29.8),
        ("arXiv:2012.12396 NLO 450", 8.515, 7.751, 29.36),
        ("arXiv:2012.12396 NLO 500", 8.325, 7.574, 28.15),
        ("arXiv:2012.12396 N2LO NN only 450", 8.143, 7.397, 27.32),
        ("arXiv:2012.12396 N2LO NN only 500", 7.920, 7.194, 25.95),
        ("arXiv:2012.12396 N2LO NN+3N 450", 8.483, 7.734, 28.62),
        ("arXiv:2012.12396 N2LO NN+3N 500", 8.482, 7.739, 28.72),
    )
    print("== Part A: double difference (MeV); 0208023 has no 3He, B(3He)=B(3H) in its isospin-symmetric world")
    for label, t, h, a in rows:
        print(f"  {label:36s} {a - t - h + bd:7.3f}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--ame", help="full AME2020 mass_1.mas20")
    ap.add_argument("--select", help="rewrite the short table from mass_1.mas20")
    ap.add_argument("--shift-62ni", type=float, default=0.0, help="trial shift of the 62Ni mass, keV")
    ap.add_argument("--mesh", type=int, default=16, help="phonon mesh per direction (even)")
    args = ap.parse_args()

    if args.select:
        rows = nearby(parse_ame(args.select))
        TABLE.write_text(
            "# AME2020 (mass_1.mas20, sha256 e8599c6d...2a3307), rows without estimated values\n"
            "# that come within 10 keV/baryon of the best pure crystal for P < 6e-8 MeV fm^-3.\n"
            "# Written by iron_nickel.py --select.\n# name Z A mass_excess_keV error_keV\n"
            + "".join(f"{n} {z} {a} {d * 1000:.5f} {e * 1000:.5f}\n" for n, z, a, d, e in rows))
        return

    alpha_check()
    rows = parse_ame(args.ame) if args.ame else read_short()
    rows = [(n, z, a, d + (args.shift_62ni / 1000 if n == "62Ni" else 0), e) for n, z, a, d, e in rows]
    by_name = {r[0]: r for r in rows}
    cand = nearby(rows) if args.ame else rows
    print(f"nuclides read: {len(rows)}; candidates for compounds: {len(cand)}")

    print("\n== zero pressure: atomic mass excess per baryon (keV)")
    for r in sorted(rows, key=lambda r: r[3] / r[2])[:4]:
        print(f"  {r[0]:5s} {1000 * r[3] / r[2]:10.3f}")
    fe, ni = by_name["56Fe"], by_name["62Ni"]
    print(f"  62Ni - 56Fe: {1000 * (ni[3] / ni[2] - fe[3] / fe[2]):.3f} keV per baryon")

    pmax = 6e-8
    for label, ex, scr in (("lattice only", False, False), ("+exchange", True, False),
                           ("+exchange+screening", True, True)):
        print(f"\n== pure bcc sequence, {label}")
        seq = sequence([pure(r, ex, scr) for r in rows], pure(fe, ex, scr), pmax)
        for (a, _), (b, p) in zip(seq, seq[1:]):
            x = a.state(p)
            mu_t, _, mu_an = analytic(a, b, ex)
            print(f"  {a.name}->{b.name}: P={p:.5e}  mu_e={ME * math.sqrt(1 + x * x):.4f}"
                  f"  closed form mu_e={mu_an:.4f}  mu_t={mu_t:.4f} MeV")

    print("\n== ground states with ordered binary crystals (no exchange, no screening)")
    phases = [pure(r) for r in rows]
    for r1, r2 in itertools.combinations(cand, 2):
        for s, (_, _, _, xi) in STRUCTURES.items():
            for u, v in ((r1, r2), (r2, r1)):
                if u[1] != v[1] and not (xi == 0.5 and u is r2):
                    phases.append(compound(u, v, s))
    print(f"  phases searched: {len(phases)}")
    seq = sequence(phases, pure(fe), pmax)
    for i, (ph, p) in enumerate(seq):
        nxt = seq[i + 1][1] if i + 1 < len(seq) else pmax
        width = f"  width/P={(nxt - p) / p:.3e}" if "+" in ph.name else ""
        print(f"  {ph.name:18s} from P={p:.6e}{width}")

    pairs = (("56Fe", "62Ni"), ("62Ni", "58Fe"), ("58Fe", "64Ni"))
    print("\n== Fe-Ni CsCl intervals (compare arXiv:2103.06073, Table IV)")
    res = widths(by_name, pairs, False)
    for r1, r2, a, b, c, p12, pin, pout in res:
        dens = [ph.state(q) ** 3 / (3 * math.pi**2 * LAMBDA**3) / ph.ye
                for ph, q in ((a, pin), (c, pin), (c, pout), (b, pout))]
        print(f"  {c.name}: P1={pin:.6e}  P2={pout:.6e}  (P2-P1)/P1={(pout - pin) / pin:.3e}  P12={p12:.6e}")
        print(f"    baryon densities fm^-3: {r1[0]} max {dens[0]:.5e}; compound {dens[1]:.5e} to {dens[2]:.5e};"
              f" {r2[0]} min {dens[3]:.5e}")
        print(f"    first-order width, arXiv:2103.06073 Eq. (86): {width_first_order(r1, r2, c):.3e}")

    print("\n== at P12: margin of the compound and size of neglected terms, eV per baryon")
    for r1, r2, a, b, c, p12, pin, pout in res:
        x = a.state(p12)
        ne = x**3 / (3 * math.pi**2 * LAMBDA**3)
        mu = ME * math.sqrt(1 + x * x)
        z1, z2, a1, a2 = r1[1], r2[1], r1[2], r2[2]
        ye = c.ye
        lat = lambda z: KL * ne ** (1 / 3) * z ** (2 / 3)
        fmix = (z1 ** (5 / 3) + z2 ** (5 / 3)) / (z1 + z2)
        first = ye * KL * ne ** (1 / 3) * (c.f - fmix)
        exact = c.g(p12) - (a1 * a.g(p12) + a2 * b.g(p12)) / (a1 + a2)
        scr_c = screening_per_electron(z1, z2, ne, mu)
        scr_m = (z1 * screening_per_electron(z1, z1, ne, mu)
                 + z2 * screening_per_electron(z2, z2, ne, mu)) / (z1 + z2)
        dzp, zp, u1, err = zero_point(r1, r2, ne, args.mesh)
        others = [ph for ph in phases if abs(ph.m - c.m) + abs(ph.f - c.f) > 1e-9]
        rival = min(others, key=lambda ph: ph.g(p12))
        print(f"  {c.name}: R-1={c.f / fmix - 1:.3e}")
        print(f"    lattice energy per baryon          {1e6 * ye * lat((z1 + z2) / 2):12.1f}")
        print(f"    margin, first order in alpha       {-1e6 * first:12.5f}")
        print(f"    margin, full solution              {-1e6 * exact:12.5f}")
        print(f"    best other phase {rival.name:14s} above it by {1e6 * (rival.g(p12) - c.g(p12)):.5f}")
        print(f"    screening, shift of compound - mix {1e6 * ye * (scr_c - scr_m):12.5f}"
              f"  (absolute {1e6 * ye * scr_c:.1f})")
        print(f"    zero point, shift of compound - mix{1e6 * dzp:12.5f}  (absolute {1e6 * zp:.1f})")
        shift = ALPHA / (2 * math.pi)
        cx, ax, bx = compound(r1, r2, exchange=True), pure(r1, True), pure(r2, True)
        px = crossing(ax, bx)
        exm = cx.g(px) - (a1 * ax.g(px) + a2 * bx.g(px)) / (a1 + a2)
        print(f"    with exchange: margin {-1e6 * exm:.5f}, pressure factor {px / p12 - 1:+.3e},"
              f" alpha/2pi={shift:.3e}")
        dm = math.hypot(r1[4] / a1, r2[4] / a2)
        dmu = dm / abs(a.ye - b.ye)
        print(f"    mass errors: {1e6 * dm:.3f} eV per baryon on M/A difference, dP/P={4 * dmu * mu / (mu * mu - ME * ME):.2e}"
              f"  (= {4 * dmu * mu / (mu * mu - ME * ME) / ((pout - pin) / pin):.0f} widths)")
        print(f"    checks: u1(bcc)={u1:.6f} (0.5113875), Kohn sum rule error {err:.1e}")

    print("\n== with exchange and screening: the 58Fe phases at the 62Ni -> 64Ni transition, eV per baryon")
    full = {n: pure(by_name[n], True, True) for n in ("58Fe", "62Ni", "64Ni")}
    p = crossing(full["62Ni"], full["64Ni"])
    ground = full["62Ni"].g(p)
    print(f"  P={p:.5e}; pure 58Fe above the ground state by {1e6 * (full['58Fe'].g(p) - ground):.3f}")
    w = (full["58Fe"].ye - full["64Ni"].ye) / (full["62Ni"].ye - full["64Ni"].ye)
    err = [by_name[n][4] / by_name[n][2] for n in ("58Fe", "62Ni", "64Ni")]
    print(f"  mass error of that 58Fe excess (uncorrelated): {1e6 * math.hypot(err[0], w * err[1], (1 - w) * err[2]):.1f}")
    for n1, n2 in (("62Ni", "58Fe"), ("58Fe", "64Ni")):
        r1, r2 = by_name[n1], by_name[n2]
        c = compound(r1, r2, exchange=True)
        x = full["62Ni"].state(p)
        ne, mu = x**3 / (3 * math.pi**2 * LAMBDA**3), ME * math.sqrt(1 + x * x)
        z1, z2, a1, a2 = r1[1], r2[1], r1[2], r2[2]
        shift = c.ye * (screening_per_electron(z1, z2, ne, mu)
                        - (z1 * screening_per_electron(z1, z1, ne, mu)
                           + z2 * screening_per_electron(z2, z2, ne, mu)) / (z1 + z2))
        screened = (a1 * (full[n1].g(p) - pure(r1, True).g(p)) + a2 * (full[n2].g(p) - pure(r2, True).g(p))) / (a1 + a2)
        print(f"  {c.name} above the ground state by {1e6 * (c.g(p) + screened + shift - ground):.3f}")

    s_all, s_alt = epstein_m4(False), epstein_m4(True)
    even = (s_all + s_alt) / 2
    coeff = 4 * even * 2 ** (-2 / 3) * (3 * math.pi**2) ** (2 / 3) * 4 / math.pi / (8 * math.pi**3 * abs(C_BCC))
    print(f"\n== screening check: bcc linear response / lattice = {coeff:.4f} alpha (mu/pF) Z^(2/3);"
          f" reference ultrarelativistic coefficient {12 ** (4 / 3) / (35 * math.pi ** (1 / 3)):.4f}")


if __name__ == "__main__":
    main()
