"""Which hidden tails can an effective-mass plateau analysis reveal?

Run ``python3 controls/tail_detection.py`` from the repository root.  Only
the Python standard library is used.  No Monte Carlo data enter.

The error budget is taken from one published dataset, Athenodorou and
Teper, arXiv:2007.06422 (pure SU(3), Wilson plaquette action):

* beta = 6.50 on a 38^4 lattice (their Table 1): a*sqrt(sigma) = 0.10383,
  lightest A1++ mass a*M = 0.3474(22), first excited A1++ 0.6036 and the
  lightest E++ and T2++ masses 0.5054 and 0.5057 (their Table 13);
* plateaux start at t = a or t = 2a at this coupling (their section 4.3);
* statistical errors of pure-gauge correlators are roughly independent of t
  (their section 2).

Model of the measurement.  A normalized correlator C(0) = 1 carries a
constant absolute error eta at every time step.  The effective mass
m_eff(n) = log[C(n-1)/C(n)] (their equation (7)) then has error
eta*sqrt(C(n)^-2 + C(n-1)^-2).  eta is fixed by requiring this error to
equal the quoted 0.0022 at n = 2 for the pure exponential.  Times with
C(n) < 5*eta are discarded.  A modification of the correlator is
REVEALED at z standard errors if at one retained time its effective mass
differs from that of the unmodified correlator by more than z errors.
This is the most favourable reading of the budget: it assumes overlap one,
uncorrelated errors and knowledge of the unmodified curve.

Three families are tested, as asked in ym-gap issues 1 and 2:

* the massive control exp(-m n) + c1 exp(-m1 n);
* the massless control (1 + n a sqrt(sigma))^-p, p = 5 being the
  zero-momentum correlator of a dimension-four operator in a free massless
  theory, which falls like t^-5;
* the small-tail example exp(-m n) + eps (1 + n a sqrt(sigma))^-p of issue
  2, and a lighter level exp(-m n) + eps exp(-m' n) for issue 1.

For each family the program prints the smallest eps revealed at z = 2 and
z = 3.  These numbers describe this error model.  They establish nothing
about the Yang-Mills spectrum.
"""

from __future__ import annotations

import math

A_SQRT_SIGMA = 0.10383   # 2007.06422, Table 1, beta = 6.50
AM0 = 0.3474             # Table 13, A1++ ground state
SIG_AM0 = 0.0022         # Table 13
AM0_EX = 0.6036          # Table 13, A1++ first excited state
AM2 = 0.5054             # Table 13, E++ ground state (T2++: 0.5057)
LT = 38                  # Table 1, time extent of the 38^4 lattice
NMAX = LT // 2


def eta_from_budget(am: float = AM0, sig: float = SIG_AM0, n: int = 2) -> float:
    """Absolute error per time step that reproduces the quoted mass error."""
    c_n = math.exp(-am * n)
    c_m = math.exp(-am * (n - 1))
    return sig / math.sqrt(c_n ** -2 + c_m ** -2)


def meff(c: list[float], n: int) -> float:
    return math.log(c[n - 1] / c[n])


def meff_err(c: list[float], n: int, eta: float) -> float:
    return eta * math.sqrt(c[n] ** -2 + c[n - 1] ** -2)


def retained(base: list[float], eta: float) -> list[int]:
    return [n for n in range(1, NMAX + 1) if base[n] >= 5 * eta]


def revealed(base: list[float], mod: list[float], eta: float, z: float) -> bool:
    for n in retained(base, eta):
        if abs(meff(mod, n) - meff(base, n)) > z * meff_err(base, n, eta):
            return True
    return False


def series(f) -> list[float]:
    return [f(n) for n in range(NMAX + 1)]


def smallest_eps(base_f, extra_f, eta: float, z: float) -> float:
    """Bisection in log(eps) for the smallest revealed admixture."""
    base = series(base_f)
    lo, hi = -40.0, 2.0
    def test(le: float) -> bool:
        eps = math.exp(le)
        mod = series(lambda n: base_f(n) + eps * extra_f(n))
        return revealed(base, mod, eta, z)
    if not test(hi):
        return math.inf
    for _ in range(80):
        mid = 0.5 * (lo + hi)
        if test(mid):
            hi = mid
        else:
            lo = mid
    return math.exp(hi)


def plateau_start(c: list[float], eta: float, z: float = 2.0, run: int = 3) -> int | None:
    """First n from which `run` consecutive effective masses agree within z errors."""
    ns = retained(c, eta)
    for i, n in enumerate(ns):
        window = ns[i:i + run]
        if len(window) < run or window[-1] - window[0] != run - 1:
            continue
        ok = all(
            abs(meff(c, a) - meff(c, b))
            <= z * math.hypot(meff_err(c, a, eta), meff_err(c, b, eta))
            for a, b in zip(window, window[1:])
        )
        if ok:
            return n
    return None


def constant_fit(c: list[float], eta: float, n_from: int = 2) -> tuple[float, float, int]:
    """Weighted constant fit to m_eff over every retained time n >= n_from.

    Returns the fitted mass, chi^2 and the number of degrees of freedom.
    Errors are treated as independent, as in the rest of this model.
    """
    ns = [n for n in retained(c, eta) if n >= n_from]
    w = [meff_err(c, n, eta) ** -2 for n in ns]
    m = sum(wi * meff(c, n) for wi, n in zip(w, ns)) / sum(w)
    chi2 = sum(wi * (meff(c, n) - m) ** 2 for wi, n in zip(w, ns))
    return m, chi2, len(ns) - 1


def main() -> None:
    eta = eta_from_budget()
    print("Error model from 2007.06422, beta=6.50, 38^4")
    print(f"  a*sqrt(sigma)={A_SQRT_SIGMA}  a*M0={AM0}({SIG_AM0*1e4:.0f})"
          f"  M0/sqrt(sigma) at this beta={AM0/A_SQRT_SIGMA:.4f}")
    print(f"  absolute error per step eta={eta:.3e} (C(0)=1)")
    base0 = series(lambda n: math.exp(-AM0 * n))
    ns = retained(base0, eta)
    print(f"  retained times n=1..{ns[-1]}  (t*sqrt(sigma) up to {ns[-1]*A_SQRT_SIGMA:.3f})")
    print(f"  error of m_eff at n=2,6,10,{ns[-1]}: " + ", ".join(
        f"{meff_err(base0, n, eta):.4f}" for n in (2, 6, 10, ns[-1])))

    print("\nMassive control exp(-m n)+c1 exp(-m1 n), m1 = first excited A1++")
    for c1 in (0.05, 0.2):
        c = series(lambda n, c1=c1: math.exp(-AM0 * n) + c1 * math.exp(-AM0_EX * n))
        n0 = plateau_start(c, eta)
        vals = [meff(c, n) for n in range(n0, n0 + 3)]
        print(f"  c1={c1}: plateau from n={n0}, m_eff there={vals[0]:.4f}"
              f" (true {AM0}); m_eff(n0..n0+2) - m = "
              + ", ".join(f"{v-AM0:+.4f}" for v in vals))
        assert all(v >= AM0 for v in vals), "effective mass must bound the edge from above"
        m_fit, chi2, dof = constant_fit(c, eta)
        print(f"         constant fit n>=2: m={m_fit:.4f}, chi2/dof={chi2:.1f}/{dof}")

    print("\nMassless control (1+n a sqrt(sigma))^-p, no tail and no mass")
    for p in (1, 3, 5):
        c = series(lambda n, p=p: (1 + n * A_SQRT_SIGMA) ** -p)
        n0 = plateau_start(c, eta)
        row = ", ".join(f"n={n}: {meff(c, n)/A_SQRT_SIGMA:.3f}" for n in (1, 2, 4, 8, 16, 19))
        m_fit, chi2, dof = constant_fit(c, eta)
        print(f"  p={p}: m_eff/sqrt(sigma) {row}")
        print(f"        local 3-point plateau: "
              + ("none" if n0 is None else
                 f"from n={n0} at m_eff/sqrt(sigma)={meff(c, n0)/A_SQRT_SIGMA:.3f}")
              + f";  constant fit n>=2: m/sqrt(sigma)={m_fit/A_SQRT_SIGMA:.3f},"
              f" chi2/dof={chi2:.0f}/{dof}")

    print("\nSmall-tail example exp(-m n) + eps (1+n a sqrt(sigma))^-p")
    for p in (1, 2, 3, 5, 8):
        e2 = smallest_eps(lambda n: math.exp(-AM0 * n),
                          lambda n, p=p: (1 + n * A_SQRT_SIGMA) ** -p, eta, 2.0)
        e3 = smallest_eps(lambda n: math.exp(-AM0 * n),
                          lambda n, p=p: (1 + n * A_SQRT_SIGMA) ** -p, eta, 3.0)
        print(f"  p={p}: smallest revealed eps  z=2: {e2:.3e}   z=3: {e3:.3e}")

    print("\nLighter level exp(-m n) + eps exp(-m' n), m' = f*m")
    for f in (0.0, 0.25, 0.5, 0.75, 0.9):
        e2 = smallest_eps(lambda n: math.exp(-AM0 * n),
                          lambda n, f=f: math.exp(-f * AM0 * n), eta, 2.0)
        e3 = smallest_eps(lambda n: math.exp(-AM0 * n),
                          lambda n, f=f: math.exp(-f * AM0 * n), eta, 3.0)
        print(f"  m'/m={f:4.2f} (m'/sqrt(sigma)={f*AM0/A_SQRT_SIGMA:.3f}):"
              f"  z=2: {e2:.3e}   z=3: {e3:.3e}")

    print("\nTensor channel: lighter level below the E++ state, same eta")
    for f in (0.0, 0.5, 0.75):
        e2 = smallest_eps(lambda n: math.exp(-AM2 * n),
                          lambda n, f=f: math.exp(-f * AM2 * n), eta, 2.0)
        print(f"  m'/m2={f:4.2f}: z=2 smallest revealed eps {e2:.3e}")

    print("\nScaling: eps_min grows at least in proportion to eta, since a larger")
    print("eta also shortens the retained window.")
    e_a = smallest_eps(lambda n: math.exp(-AM0 * n),
                       lambda n: (1 + n * A_SQRT_SIGMA) ** -5, eta, 2.0)
    e_b = smallest_eps(lambda n: math.exp(-AM0 * n),
                       lambda n: (1 + n * A_SQRT_SIGMA) ** -5, 10 * eta, 2.0)
    print(f"  p=5: eta -> {e_a:.3e}, 10*eta -> {e_b:.3e}, ratio {e_b/e_a:.2f}")


if __name__ == "__main__":
    main()
