"""Finite-time controls for the planar spin-two two-norm observable.

Run ``python3 controls/two_norm.py`` from the repository root.  NumPy and
SciPy are required.  ``--json controls/data/two_norm.json`` writes the
reproducible table and diagnostics.  No random sampling or Wilson data enter.

The common normalization, which cancels from every reported ratio, is

    F_a(t) = integral d beta(s) s integral_0^infinity dr
             r^5 (s+r^2) K_0(t sqrt(s+r^2)) exp[-(a*t+sigma^2)*r^2].

Here a=A^2 and exp(-sigma^2*r^2) is the SQUARED source envelope.  The
free-scalar stress has d beta(s) proportional to
(1-M^2/s)^(5/2) 1_{s>M^2} ds, where M is twice the scalar mass.  A pole
means d beta(s)=delta(s-M^2) ds.  A gapless control has d beta(s)=ds.
All three use the same common normalization, allowing explicit mixtures.

The positive scaled quadratures use z=t*(sqrt(s+r^2)-sqrt(s)) and an
exponentially scaled Bessel function.  This avoids subtracting nearly
equal energies and underflow from exp(-M*t).  An independent change of
variables gives the massless control as U=t*sqrt(s+r^2), V=r^2/(s+r^2),
with independent densities U^11*K_0(U) and V^2*(1-V), respectively.

Quadrature convergence is a numerical check, not an interval-arithmetic
certificate.  The asymptotic statements and the exact moment identities
are proved in ../notes/two-norm-finite-time.md.
"""

from __future__ import annotations

import argparse
from fractions import Fraction
from functools import lru_cache
import json
import math
from pathlib import Path
from typing import Callable

import numpy as np
import scipy
from scipy.special import gammaln, k0e, roots_genlaguerre, roots_jacobi


@lru_cache(maxsize=None)
def laguerre(n: int, alpha: float) -> tuple[np.ndarray, np.ndarray]:
    """Positive quadrature for integral exp(-x)*x**alpha*f(x) dx."""
    return roots_genlaguerre(n, alpha)


def radial_scaled(L: np.ndarray | float, B: float, n: int) -> np.ndarray:
    """The radial integral, without exp(-L)*t^-10*L^2.

    L=t*m, B=a/t+sigma^2/t^2.  Rescale z=x/(1+2*B*L), so the linear
    exponential is exp(-x) also for large A.  The remaining integrand is
    positive.  Multiplication by L^2 belongs to the shell weight s=m^2.
    """
    x, w = laguerre(n, 2.0)
    L = np.atleast_1d(np.asarray(L, dtype=float))[:, None]
    scale = 1.0 + 2.0 * B * L
    z = x[None, :] / scale
    terms = (
        (L + z) ** 3
        * (2.0 * L + z) ** 2
        * k0e(L + z)
        * np.exp(-B * z * z)
        / scale**3
    )
    return terms @ w


def pole_log_norm(M: float, t: float, a: float = 0.0,
                  sigma: float = 0.0, n: int = 96) -> float:
    """Log F_a for the shell beta=delta(s-M^2); M must be positive."""
    if M <= 0.0 or t <= 0.0 or a < 0.0 or sigma < 0.0:
        raise ValueError("M,t must be positive and a,sigma nonnegative")
    L = M * t
    value = L * L * radial_scaled(L, a / t + sigma**2 / t**2, n)[0]
    return -L - 10.0 * math.log(t) + math.log(value)


def edge_log_norm(M: float, nu: float, t: float, a: float = 0.0,
                  sigma: float = 0.0, decay: float = 0.0,
                  n: int = 96) -> float:
    """Log F_a for d beta(m^2)=(m-M)^nu exp[-decay*(m-M)] dm.

    The density is specified in rest mass m, NOT in s=m^2.  This makes
    the edge exponent and the smooth spectral slope explicit.
    """
    if M <= 0.0 or nu <= -1.0 or t <= 0.0 or decay < 0.0:
        raise ValueError("Require M,t>0, nu>-1 and decay>=0")
    y, w = laguerre(n, nu)
    L = M * t + y
    value = np.dot(
        w,
        L**2
        * radial_scaled(L, a / t + sigma**2 / t**2, n)
        * np.exp(-decay * y / t),
    )
    return -M * t - (11.0 + nu) * math.log(t) + math.log(value)


def scalar_log_norm(M: float, t: float, a: float = 0.0,
                    sigma: float = 0.0, n: int = 96) -> float:
    """Log F_a for the free scalar stress, two-particle edge M=2*m_phi."""
    if M < 0.0 or t <= 0.0:
        raise ValueError("Require M>=0 and t>0")
    B = a / t + sigma**2 / t**2
    if M == 0.0:
        # beta=ds=2*m*dm; powers y^3 include ds and the shell factor m^2.
        y, w = laguerre(n, 3.0)
        value = 2.0 * np.dot(w, radial_scaled(y, B, n))
    else:
        # y=t*(m-M), density ds*(1-M^2/m^2)^(5/2).
        # Factor y^(5/2) into the generalized Laguerre weight.
        y, w = laguerre(n, 2.5)
        L0 = M * t
        L = L0 + y
        value = np.dot(
            w,
            2.0 * (2.0 * L0 + y) ** 2.5 / L**2
            * radial_scaled(L, B, n),
        )
    return -M * t - 12.0 * math.log(t) + math.log(value)


def massless_log_norm_independent(t: float, a: float = 0.0,
                                  sigma: float = 0.0, n: int = 96) -> float:
    """Independent U,V quadrature; no rest-mass/radial shell integration."""
    U, wU = laguerre(n, 11.0)
    x, wx = roots_jacobi(n, 1.0, 2.0)
    V, wV = (x + 1.0) / 2.0, wx / 16.0
    B = a / t + sigma**2 / t**2
    value = np.dot(wU * k0e(U), np.exp(-B * U[:, None] ** 2 * V) @ wV)
    return -12.0 * math.log(t) + math.log(value)


def massless_moment(order: int) -> float:
    """Exact E[(t^2*r^2)^order] for beta=ds and sigma=0."""
    n = order
    return math.exp(
        n * math.log(4.0)
        + 2.0 * (gammaln(6.0 + n) - gammaln(6.0))
        + gammaln(3.0 + n) - gammaln(3.0)
        - gammaln(5.0 + n) + gammaln(5.0)
    )


def rising_fraction(x: Fraction, order: int) -> Fraction:
    value = Fraction(1)
    for j in range(order):
        value *= x+j
    return value


def massless_moment_exact(order: int, alpha: Fraction = Fraction(0)) -> Fraction:
    """The exact rational moments in (8), for rational alpha>-1."""
    return (4**order * rising_fraction(Fraction(3),order)
            * rising_fraction(alpha+6,order)**2
            / rising_fraction(alpha+5,order))


def massless_taylor(z: Fraction, degree: int,
                    alpha: Fraction = Fraction(0)) -> Fraction:
    """Finite Taylor polynomial, with no floating-point moment arithmetic."""
    return sum(((-z)**j * massless_moment_exact(j,alpha) / math.factorial(j)
                for j in range(degree+1)),Fraction(0))


def massless_laplace(z: float, alpha: float = 0.0, n: int = 96) -> float:
    """Independent one-dimensional exact formula for beta=s^alpha ds.

    It is the normalized Laplace transform of X=t^2*r^2.  For alpha=0
    F_a/F_0=L(a/t+sigma^2/t^2)/L(sigma^2/t^2).  The rational integrand
    is independent of either Bessel quadrature used above.
    """
    if alpha <= -1.0 or z < 0.0:
        raise ValueError("Require alpha>-1 and z>=0")
    y, w = laguerre(n, alpha+5.0)
    h = 1.0 + 4.0*z*y
    return float(np.dot(w, (alpha+2.0)*h**-3 + 3.0*h**-4)
                 / ((alpha+5.0)*math.exp(gammaln(alpha+6.0))))


def ratio_and_mass(log_norm: Callable[..., float], t: float, A: float,
                   sigma: float = 0.0, n: int = 96) -> tuple[float, float]:
    """Stable ratio and inversion; A>0.  a=A^2 is NOT an extra time."""
    if A <= 0.0:
        raise ValueError("A must be positive")
    log_R = log_norm(t=t, a=A*A, sigma=sigma, n=n) - log_norm(
        t=t, a=0.0, sigma=sigma, n=n
    )
    return math.exp(log_R), math.expm1(-log_R / 3.0) / (2.0 * A*A)


def pole_first_bias(M: float, A: float, sigma: float = 0.0) -> float:
    """Coefficient c1 in Mhat=M+c1/t+O(t^-2), for one pole."""
    d = 1.0 + 2.0 * A*A * M
    return 3.5 + 2.0 / d - 2.0 * sigma**2 * M*M


def pole_second_bias(M: float, A: float, sigma: float = 0.0) -> float:
    """Coefficient c2 in Mhat=M+c1/t+c2/t^2+O(t^-3)."""
    d, gamma = 1.0+2.0*A*A*M, sigma*sigma
    return ((51.0/8.0+1.0/d+7.0/d**3)/M
            - 2.0*gamma*M*(9.0+4.0/d+2.0/d**2) + 4.0*gamma**2*M**3)


def scalar_second_bias(M: float, A: float, sigma: float = 0.0) -> float:
    """Second coefficient for the Gaussian scalar stress threshold M."""
    d, gamma = 1.0+2.0*A*A*M, sigma*sigma
    return ((25.0/2.0+1.0/d+7.0/d**2+7.0/d**3)/M
            - 2.0*gamma*M*(16.0+4.0/d+2.0/d**2) + 4.0*gamma**2*M**3)


def finite_difference_curvature(log_norm: Callable[..., float], t: float,
                                a: float, sigma: float, n: int) -> float:
    """(1-2R(a)+R(2a))/(1-R(a))^2, evaluated without 1-R cancellation."""
    base = log_norm(t=t,a=0.0,sigma=sigma,n=n)
    d1 = math.expm1(log_norm(t=t,a=a,sigma=sigma,n=n)-base)
    d2 = math.expm1(log_norm(t=t,a=2.0*a,sigma=sigma,n=n)-base)
    return (d2-2.0*d1)/(d1*d1)


def time_power(log_norm: Callable[..., float], t: float,
               sigma: float, n: int) -> float:
    """P(t), canceling an exponential and a common norm normalization."""
    logs = [log_norm(t=c*t,a=0.0,sigma=sigma,n=n) for c in (1.0,2.0,3.0)]
    return (logs[0]+logs[2]-2.0*logs[1])/math.log(4.0/3.0)


def elementary_shell_bounds(M: float, t: float, a: float,
                            gamma: float) -> tuple[float,float]:
    """Explicit Gaussian L,U from (36), normalized by the leading shell."""
    if M*t <= 0.125:
        raise ValueError("Elementary lower bracket requires M*t>1/8")
    u = 1.0+2.0*a*M
    lower = max(0.0,(1.0-1.0/(8.0*M*t))
                *(1.0-12.0*a/(t*u*u)-6.0*gamma*M/(t*u)
                  -12.0*gamma/(t*t*u*u)))
    coefficients = (1.0,4.0,25.0/4.0,19.0/4.0,7.0/4.0,1.0/4.0)
    upper = sum(c*math.factorial(j+2)/2.0/(M*t*u)**j
                for j,c in enumerate(coefficients))
    return lower,upper


def check_analytic_enclosures(n: int) -> dict:
    """Check independent analytic inequalities, not fitted remainders.

    Bounds and Taylor coefficients are analytic.  The evaluated integral
    between them is floating point, so these checks do not replace a
    quadrature-error certificate for the integral itself.
    """
    shell_count,ratio_count = 0,0
    shell_margins,ratio_margins,shell_examples = [],[],[]
    for M in (0.5,1.0,2.0):
        for t in (4.0,16.0,64.0,256.0):
            for gamma in (0.0,0.25,1.0):
                sigma = math.sqrt(gamma)
                L0,U0 = elementary_shell_bounds(M,t,0.0,gamma)
                log_norm0 = pole_log_norm(M,t,0.0,sigma,n)
                for A in (0.25,0.5,1.0):
                    a,u = A*A,1.0+2.0*A*A*M
                    lower,upper = elementary_shell_bounds(M,t,a,gamma)
                    log_norm = pole_log_norm(M,t,a,sigma,n)
                    log_leading = (math.log(8.0*math.sqrt(math.pi/2.0))
                                   +6.5*math.log(M)-M*t-3.5*math.log(t)
                                   -3.0*math.log(u))
                    normalized = math.exp(log_norm-log_leading)
                    margins = (normalized-lower,upper-normalized)
                    if min(margins) < -2e-12*max(1.0,normalized):
                        raise AssertionError("Analytic shell L/U bracket (36)")
                    shell_count += 1
                    shell_margins.extend(margins)
                    if L0 > 0.0:
                        R = math.exp(log_norm-log_norm0)
                        R_lower = u**-3*lower/U0
                        R_upper = min(1.0,u**-3*upper/L0)
                        margins = (R-R_lower,R_upper-R)
                        if min(margins) < -2e-12:
                            raise AssertionError("Analytic ratio bracket (37)")
                        ratio_count += 1
                        ratio_margins.extend(margins)
                        if M==1.0 and A==0.5 and gamma==0.25 and t>=16.0:
                            shell_examples.append({"M":M,"A":A,"gamma":gamma,
                                                   "t":t,"R_lower":R_lower,
                                                   "R":R,"R_upper":R_upper})

    if massless_moment_exact(1) != Fraction(432,5):
        raise AssertionError("Exact massless first moment")
    if massless_moment_exact(2) != Fraction(56448,5):
        raise AssertionError("Exact massless second moment")
    if massless_moment_exact(3) != Fraction(2064384):
        raise AssertionError("Exact massless third moment")
    taylor_count,remainder_count = 0,0
    taylor_examples = []
    minimum_taylor_margin = math.inf
    for alpha in (Fraction(-1,2),Fraction(0),Fraction(1)):
        for t in (128,256,512):
            for A in (Fraction(1,2),Fraction(1)):
                a = A*A
                for gamma in (Fraction(0),Fraction(1,4)):
                    z0,z1 = gamma/t**2,a/t+gamma/t**2
                    # Odd and even finite Taylor polynomials enclose each
                    # L_alpha separately.  Ratio bounds preserve positivity.
                    lower0,upper0 = massless_taylor(z0,5,alpha),massless_taylor(z0,4,alpha)
                    lower1,upper1 = massless_taylor(z1,5,alpha),massless_taylor(z1,4,alpha)
                    if lower0<=0 or lower1<=0:
                        raise AssertionError("Selected Taylor lower bound is not positive")
                    value0,value1 = (massless_laplace(float(z),float(alpha),n)
                                     for z in (z0,z1))
                    for z,lo,hi,value in ((z0,lower0,upper0,value0),
                                          (z1,lower1,upper1,value1)):
                        margins = (value-float(lo),float(hi)-value)
                        minimum_taylor_margin = min(minimum_taylor_margin,*margins)
                        if min(margins)<-3e-13:
                            raise AssertionError("Finite Taylor enclosure (12)")
                        taylor_count += 1
                    # The absolute remainder inequality is also checked
                    # where its size can be resolved in double precision.
                    for degree in (1,2,3,4):
                        polynomial = massless_taylor(z1,degree,alpha)
                        radius = (massless_moment_exact(degree+1,alpha)
                                  *z1**(degree+1)/math.factorial(degree+1))
                        if abs(value1-float(polynomial))>float(radius)+3e-13:
                            raise AssertionError("Finite Taylor absolute remainder (12)")
                        remainder_count += 1
                    R_lower,R_upper = lower1/upper0,upper1/lower0
                    R = value1/value0
                    if not float(R_lower)-3e-13<=R<=float(R_upper)+3e-13:
                        raise AssertionError("Taylor-enclosed ratio (11)-(12)")
                    mass = math.expm1(-math.log(R)/3.0)/(2.0*float(a))
                    mass_lower = math.expm1(-math.log(float(R_upper))/3.0)/(2.0*float(a))
                    mass_upper = math.expm1(-math.log(float(R_lower))/3.0)/(2.0*float(a))
                    if alpha==0 and A==Fraction(1,2) and gamma==Fraction(1,4):
                        taylor_examples.append({"alpha":float(alpha),"A":float(A),
                                                "gamma":float(gamma),"t":t,
                                                "R_lower":float(R_lower),"R":R,
                                                "R_upper":float(R_upper),
                                                "mass_lower":mass_lower,"mass":mass,
                                                "mass_upper":mass_upper})
    return {
        "shell_checks":shell_count,"ratio_checks":ratio_count,
        "minimum_shell_margin":min(shell_margins),
        "minimum_ratio_margin":min(ratio_margins),
        "shell_ratio_examples":shell_examples,
        "taylor_checks":taylor_count,"taylor_remainder_checks":remainder_count,
        "taylor_degree_lower":5,"taylor_degree_upper":4,
        "minimum_taylor_margin_allowing_roundoff":minimum_taylor_margin,
        "exact_moments":[str(massless_moment_exact(j)) for j in range(7)],
        "taylor_ratio_examples":taylor_examples,
    }


def mixed_log_norm(M: float, epsilon: float, t: float, a: float = 0.0,
                  sigma: float = 0.0, n: int = 96) -> float:
    """beta=delta(s-M^2)+epsilon*ds, positive with spectral edge zero."""
    if epsilon <= 0.0:
        raise ValueError("epsilon must be positive")
    p = pole_log_norm(M=M, t=t, a=a, sigma=sigma, n=n)
    c = math.log(epsilon) + massless_log_norm_independent(
        t=t, a=a, sigma=sigma, n=n
    )
    return float(np.logaddexp(p, c))


def assert_close(x: float, y: float, *, rtol: float, atol: float = 0.0,
                 label: str) -> None:
    if abs(x-y) > atol + rtol*abs(y):
        raise AssertionError(f"{label}: {x:.17g} != {y:.17g}")


def checks(n: int) -> dict:
    """Independent tensor, moment, quadrature and asymptotic checks."""
    # Exact tensor contraction is shared with the existing planar control.
    from transverse_displacement import tensor_check
    tensor_check()

    moment_errors = []
    U, wU = laguerre(n, 11.0)
    x, wx = roots_jacobi(n, 1.0, 2.0)
    V, wV = (x + 1.0) / 2.0, wx / 16.0
    for k in range(5):
        numerical = (
            np.dot(wU * k0e(U), U**(2*k)) / np.dot(wU, k0e(U))
            * np.dot(wV, V**k) / wV.sum()
        )
        exact = massless_moment(k)
        moment_errors.append(abs(numerical/exact - 1.0))
        assert_close(numerical, exact, rtol=2e-10, label=f"massless moment {k}")
    assert_close(massless_moment(1)/6.0, 72.0/5.0,
                 rtol=2e-14, label="72/(5t) coefficient")
    assert_close(massless_moment(1)**2/9.0-massless_moment(2)/12.0,
                 -2784.0/25.0, rtol=2e-13, label="massless t^-2 coefficient")
    exact_F = 1228800.0  # integral mu^11 K0(mu) dmu / 12 at t=1
    assert_close(math.exp(massless_log_norm_independent(1.0, n=n)),
                 exact_F, rtol=2e-10, label="massless absolute normalization")

    independent_errors, one_dimensional_errors, convergence_errors = [], [], []
    for t in (8.0, 32.0, 128.0):
        for A in (0.25, 0.5, 1.0):
            for sigma in (0.0, 0.5):
                a = A*A
                shell = scalar_log_norm(0.0, t, a, sigma, n)
                independent = massless_log_norm_independent(t, a, sigma, n)
                independent_errors.append(abs(math.expm1(shell-independent)))
                assert_close(math.exp(shell-independent), 1.0,
                             rtol=3e-8, label="independent massless quadratures")
                normalized = math.exp(independent-massless_log_norm_independent(
                    t=t,a=0.0,sigma=0.0,n=n))
                one_dimensional = massless_laplace(a/t+sigma*sigma/t**2,n=n)
                one_dimensional_errors.append(abs(normalized/one_dimensional-1.0))
                assert_close(normalized,one_dimensional,rtol=3e-10,
                             label="one-dimensional exact massless formula")
                for fn in (
                    lambda **kw: pole_log_norm(M=1.0, **kw),
                    lambda **kw: scalar_log_norm(M=1.0, **kw),
                    lambda **kw: edge_log_norm(M=1.0, nu=0.5, decay=0.4, **kw),
                    massless_log_norm_independent,
                ):
                    low = ratio_and_mass(fn, t, A, sigma, n//2)[0]
                    high = ratio_and_mass(fn, t, A, sigma, n)[0]
                    convergence_errors.append(abs(low/high-1.0))
                    assert_close(low, high, rtol=2e-8,
                                 label="two-resolution ratio convergence")

    # Subtracting the analytic 1/t term leaves a remainder of order t^-2.
    # The test checks its scaling, not equality to another implementation.
    remainder_rows = []
    for name, nu, fn in (
        ("pole", -1.0, lambda **kw: pole_log_norm(M=1.0, **kw)),
        ("scalar", 2.5, lambda **kw: scalar_log_norm(M=1.0, **kw)),
        ("edge_0.5", 0.5, lambda **kw: edge_log_norm(M=1.0, nu=0.5, decay=0.4, **kw)),
    ):
        for A in (0.25, 0.5, 1.0):
            for sigma in (0.0, 0.5):
                c1 = pole_first_bias(1.0, A, sigma) + (nu+1.0)
                scaled = []
                for t in (256.0, 512.0, 1024.0):
                    _, mass = ratio_and_mass(fn, t, A, sigma, n)
                    scaled.append(t*t*(mass-1.0-c1/t))
                # The residual change on successive doublings is O(1/t).
                # A relative test against its limiting value is unsuitable
                # when the second-order coefficient is close to zero.
                if abs(scaled[-1]-scaled[-2]) > 0.65*abs(scaled[-2]-scaled[-3])+2e-5:
                    raise AssertionError(f"t^-2 remainder not converging: {name,A,sigma,scaled}")
                row = {"model":name,"A":A,"sigma":sigma,"c1":c1,
                       "t2_remainder":scaled}
                if name in ("pole","scalar"):
                    exact_c2 = (pole_second_bias if name=="pole" else scalar_second_bias)(
                        1.0,A,sigma)
                    estimate_c2 = 2.0*scaled[-1]-scaled[-2]
                    assert_close(estimate_c2,exact_c2,rtol=2e-4,atol=2e-4,
                                 label=f"analytic second coefficient {name}")
                    row.update({"c2_exact":exact_c2,
                                "c2_richardson":estimate_c2})
                remainder_rows.append(row)

    # A finite-time Mhat can lie BELOW M for a broad source.  It is not a
    # universal one-sided bound on the edge in either direction.
    _, below = ratio_and_mass(lambda **kw:pole_log_norm(M=1.0, **kw),
                             512.0, 0.5, 2.0, n)
    if below >= 1.0:
        raise AssertionError("expected a negative finite-time source-width bias")

    gaussian_bound_margins = []
    for fn in (lambda **kw:pole_log_norm(M=1.0,**kw),
               lambda **kw:scalar_log_norm(M=1.0,**kw)):
        for t in (4.0,16.0,64.0,256.0):
            for A in (0.25,0.5,1.0):
                for sigma in (0.0,0.5,2.0):
                    _, mass = ratio_and_mass(fn,t,A,sigma,n)
                    bound = 1.0/(1.0+2.0*sigma*sigma/t)
                    gaussian_bound_margins.append(mass-bound)
                    if mass < bound-1e-11:
                        raise AssertionError("Gaussian lower comparison violated")

    # Multi-A identities valid for every positive transverse distribution.
    # Complete monotonicity implies decreasing, log-convex R(a), and
    # R(2a)>=R(a)^2.  These checks include mixtures and continuous edges.
    shape_margins = []
    for fn in (
        lambda **kw:pole_log_norm(M=1.0, **kw),
        lambda **kw:scalar_log_norm(M=1.0, **kw),
        massless_log_norm_independent,
    ):
        for t in (8.0, 32.0, 128.0):
            base = fn(t=t, a=0.0, sigma=0.5, n=n)
            vals = [math.exp(fn(t=t,a=a,sigma=0.5,n=n)-base)
                    for a in (0.0, 0.125, 0.25, 0.5, 1.0)]
            if any(vals[j+1] > vals[j]+1e-13 for j in range(len(vals)-1)):
                raise AssertionError("R(a) must decrease")
            margins = [vals[2]-vals[1]**2, vals[3]-vals[2]**2,
                       vals[4]-vals[3]**2]
            if min(margins) < -1e-13:
                raise AssertionError("R(2a)>=R(a)^2")
            shape_margins.extend(margins)

    # The gapless curvature does not approach the gamma-shape value 4/3.
    # At zero edge its fixed-a limit is E[X^2]/E[X]^2=245/162.
    gapless_curvatures = [finite_difference_curvature(
        massless_log_norm_independent,t,0.25,0.5,n) for t in (4096.0,8192.0)]
    gapless_curvature = 2.0*gapless_curvatures[-1]-gapless_curvatures[-2]
    assert_close(gapless_curvature,245.0/162.0,rtol=3e-5,
                 label="gapless finite-difference curvature")
    # For a positive edge, first t->infinity at fixed a, then a->0.
    a = 0.01
    exact_positive_curvature = ((1.0-2.0*(1+2*a)**-3+(1+4*a)**-3)
                                /(1.0-(1+2*a)**-3)**2)
    positive_curvatures = [finite_difference_curvature(
        lambda **kw:pole_log_norm(M=1.0,**kw),t,a,0.5,n)
        for t in (2048.0,4096.0)]
    positive_curvature = 2.0*positive_curvatures[-1]-positive_curvatures[-2]
    assert_close(positive_curvature,exact_positive_curvature,rtol=2e-6,
                 label="positive-edge finite-difference curvature")

    powers = []
    for name,p,fn in (
        ("pole",3.5,lambda **kw:pole_log_norm(M=1.0,**kw)),
        ("scalar",7.0,lambda **kw:scalar_log_norm(M=1.0,**kw)),
        ("massless_scalar",12.0,massless_log_norm_independent),
    ):
        values = [time_power(fn,t,0.5,n) for t in (128.0,256.0,512.0,1024.0)]
        assert_close(values[-1],p,rtol=0.005,label=f"time prefactor power {name}")
        powers.append({"model":name,"limit":p,"t":[128,256,512,1024],"P":values})

    return {
        "tensor_contraction":"exact Fraction check passed",
        "max_relative_moment_error":max(moment_errors),
        "max_relative_independent_massless_error":max(independent_errors),
        "max_relative_one_dimensional_massless_error":max(one_dimensional_errors),
        "max_relative_two_resolution_ratio_error":max(convergence_errors),
        "massless_first_coefficient":72.0/5.0,
        "massless_second_coefficient_per_A_squared":-2784.0/25.0,
        "negative_bias_control":{"M":1.0,"A":0.5,"sigma":2.0,
                                 "t":512.0,"apparent_mass":below},
        "minimum_log_convexity_margin":min(shape_margins),
        "minimum_gaussian_bound_margin":min(gaussian_bound_margins),
        "curvature":{"gapless_t4096_and8192_a0.25":gapless_curvatures,
                     "gapless_richardson":gapless_curvature,
                     "gapless_limit":245.0/162.0,
                     "positive_t2048_and4096_a0.01":positive_curvatures,
                     "positive_richardson":positive_curvature,
                     "positive_fixed_a_limit":exact_positive_curvature,
                     "positive_subsequent_small_a_limit":4.0/3.0},
        "time_powers":powers,
        "analytic_enclosures":check_analytic_enclosures(n),
        "remainder_scaling":remainder_rows,
    }


def tables(n: int) -> dict:
    rows = []
    for name, nu, fn in (
        ("pole_M1", -1.0, lambda **kw:pole_log_norm(M=1.0, **kw)),
        ("scalar_edge_M1", 2.5, lambda **kw:scalar_log_norm(M=1.0, **kw)),
        ("massless_scalar", None, massless_log_norm_independent),
    ):
        for A in (0.25, 0.5, 1.0):
            for t in (16.0, 32.0, 64.0, 128.0, 256.0, 512.0, 1024.0):
                sigma = 0.5
                R, mass = ratio_and_mass(fn, t, A, sigma, n)
                c1 = 72.0/5.0 if nu is None else pole_first_bias(1.0,A,sigma)+nu+1.0
                rows.append({"model":name,"A":A,"sigma":sigma,"t":t,
                             "R":R,"apparent_mass":mass,
                             "first_coefficient":c1,
                             "bias_corrected_mass":mass-c1/t})

    mixture_rows = []
    epsilon = 1e-20
    for t in (8.0, 16.0, 32.0, 40.0, 64.0, 72.0, 80.0, 128.0, 256.0):
        sigma, A = 0.5, 0.5
        pole = lambda **kw:pole_log_norm(M=1.0,**kw)
        mixture = lambda **kw:mixed_log_norm(M=1.0,epsilon=epsilon,**kw)
        Rp, mp = ratio_and_mass(pole,t,A,sigma,n)
        Rm, mm = ratio_and_mass(mixture,t,A,sigma,n)
        logp = pole(t=t,sigma=sigma,n=n)
        logc = math.log(epsilon)+massless_log_norm_independent(t=t,sigma=sigma,n=n)
        gapless_share = math.exp(logc-float(np.logaddexp(logp,logc)))
        mixture_rows.append({"t":t,"A":A,"sigma":sigma,"epsilon":epsilon,
                             "gapless_norm_share":gapless_share,
                             "pole_apparent_mass":mp,"mixture_apparent_mass":mm,
                             "absolute_ratio_difference":abs(Rp-Rm)})
    return {"norm_ratios":rows,"hidden_gapless_tail":mixture_rows}


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--nodes",type=int,default=96,
                        help="quadrature order (default 96; checked against half)")
    parser.add_argument("--json",type=Path,
                        help="optional output JSON, e.g. controls/data/two_norm.json")
    args = parser.parse_args()
    if args.nodes < 64 or args.nodes % 2:
        parser.error("--nodes must be an even integer >=64")
    result = {
        "description":"Gaussian free-field and positive spectral controls; no Wilson measurements",
        "conventions":{"a":"A^2","source_squared_envelope":"exp(-sigma^2*r^2)",
                       "scalar_edge":"M=2*m_phi","quadrature_nodes":args.nodes},
        "versions":{"numpy":np.__version__,"scipy":scipy.__version__},
        "checks":checks(args.nodes),
        **tables(args.nodes),
    }
    print("Tensor, exact massless moments, independent quadratures and asymptotic controls pass.")
    print("Maximum relative two-resolution ratio difference:",
          f"{result['checks']['max_relative_two_resolution_ratio_error']:.3g}")
    print("A=0.5, sigma=0.5:  model                 t       Mhat       corrected")
    for row in result["norm_ratios"]:
        if row["A"] == 0.5 and row["t"] in (32.0,128.0,512.0,1024.0):
            print(f"{row['model']:30s} {row['t']:5.0f} "
                  f"{row['apparent_mass']:11.8f} {row['bias_corrected_mass']:11.8f}")
    print("Hidden gapless tail epsilon=1e-20:")
    for row in result["hidden_gapless_tail"]:
        print(f"t={row['t']:5.0f} share={row['gapless_norm_share']:.3e} "
              f"Mhat={row['mixture_apparent_mass']:.8f} "
              f"|delta R|={row['absolute_ratio_difference']:.3e}")
    if args.json:
        args.json.parent.mkdir(parents=True,exist_ok=True)
        args.json.write_text(json.dumps(result,indent=2,sort_keys=True)+"\n")
        print(f"Wrote {args.json}")


if __name__ == "__main__":
    main()
