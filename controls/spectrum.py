"""Spectral controls for HANDOFF.md. Standard library only, no gauge ensemble."""
from math import asinh, fsum, isclose, pi, sin, sqrt


def check(ok, message):
    if not ok:
        raise ArithmeticError(message)


def moment(atoms, j):
    return fsum(w * (1 + x)**(-j) for x, w in atoms)


def thresholds():
    # The upper endpoint belongs to the complement. The time difference has
    # already removed stationary modes, hence all the spectral points are > 0.
    atoms = [(0.01, 0.02), (0.25, 3.0), (1.0, 0.8), (2.0, 0.5)]
    for b in (0.005, 0.01, 0.25, 0.7, 1, 3):
        mass = fsum(w for x, w in atoms if x < b)
        for j in (1, 2, 8, 24, 128):
            f = moment(atoms, j)
            decay = (1 + b)**(-j)
            check(decay * mass <= f <= mass + decay * moment(atoms, 0),
                  "wrong moment interval")
    tiny = [(1, 1.0), (1e-4, 1e-16)]
    check(isclose(moment(tiny, 8), 0.5**8, rel_tol=1e-12), "early fit")
    check(moment(tiny, 256)**(1 / 256) > 0.85, "late slow mode")
    print("Tiny slow atom, roots at depths 8 and 256:",
          *(f"{moment(tiny, j)**(1 / j):.6f}" for j in (8, 256)))
    # Disappearing atom. At fixed depth the ordered limiting measure is delta_1.
    # At any fixed R the large-depth root instead tends to 1/(1+R^-2).
    for period in (20, 200, 2000):
        weight = period**-2
        atoms = [(1, 1), (weight, weight)]
        check(abs(moment(atoms, 4) - 0.5**4) <= weight, "fixed-depth control")
        check(moment(atoms, 1000)**0.001 > 0.98, "reversed limits")


def resolvents():
    spectrum, source = (0.01, 0.4, 2.0), (0.7, -0.5, 0.8)
    norm = lambda v: sqrt(fsum(z**2 for z in v))
    atoms = list(zip(spectrum, (z * z for z in source)))
    previous = approx = source
    residual_sum = 0.0
    delta = 0.3
    for j in range(1, 41):
        v = tuple(y / (1 + x) for x, y in zip(spectrum, previous))
        form = fsum(x * z**2 for x, z in zip(spectrum, v))
        defect = max(delta * norm(v)**2 - form, 0)
        bound = norm(previous) / (1 + delta) + sqrt(defect / (1 + delta))
        check(norm(v) <= bound + 1e-15, "restricted recurrence")
        # A nonzero defect estimate with K = delta * ||source||^2.
        rate = 1 / (1 + min(spectrum))
        check(defect <= delta * norm(source)**2 * rate**(2 * j), "defect decay")
        w = tuple(y / (1 + x) + 1e-6 * j for x, y in zip(spectrum, approx))
        residual_sum += norm([(1 + x) * z - y
                              for x, z, y in zip(spectrum, w, approx)])
        estimate = fsum(d * z for d, z in zip(source, w))
        check(abs(moment(atoms, j) - estimate) <= norm(source) * residual_sum + 1e-14,
              "residual bound")
        previous, approx = v, w


def free_band(period, spacing, mass, u=1, threshold=0.25):
    """First-chaos spectral weight for a scalar time increment, reference length 1."""
    sites = round(period / spacing)
    check(sites % 2 == 0 and isclose(sites * spacing, period), "even torus required")
    check(isclose(u / spacing, round(u / spacing)), "shift off grid")
    weights = []
    # Combine the positive and negative frequencies. The Nyquist mode is unique.
    for n in range(1, sites // 2 + 1):
        p = 2 * pi * n / period
        x = mass**2 + (2 * sin(p * spacing / 2) / spacing)**2
        if x < threshold:
            multiplicity = 1 if n == sites // 2 else 2
            weights.append(multiplicity * 4 * sin(p * u / 2)**2 / (period * x))
    return fsum(weights), weights[0] if weights else 0.0



def band_trial(period, spacing, mass):
    """Unit trial from the first resolvent of a symmetric frequency band."""
    atoms = []
    for n in range(1, round(period / spacing) // 2):
        p = 2*pi*n/period
        if p > .25:
            break
        if p >= .125:
            x = mass**2 + (2*sin(p*spacing/2)/spacing)**2
            atoms.append((x, 8*sin(p/2)**2/(period*x)))
    g1, g2 = moment(atoms, 1), moment(atoms, 2)
    trial = [(x, w/(1+x)**2/g2) for x, w in atoms]
    check(isclose(moment(trial, 0), 1.), "band normalization")
    energy = fsum(x*w for x, w in trial)
    check(isclose(energy, g1/g2-1, abs_tol=1e-14), "band energy")
    signed = 5*g2-4*g1
    direct = fsum(w*(1-4*x)/(1+x)**2 for x, w in atoms)
    check(isclose(signed, direct, abs_tol=1e-14), "signed moments")
    check(max(0., signed) <= free_band(period, spacing, mass)[0], "projection bound")
    return max(0., signed)


def band_controls():
    print("First resolvent witness, 1/8 <= |p| <= 1/4, threshold 1/4")
    for period in (128, 512, 2048):
        values = [band_trial(period, a, 0.) for a in (.5, .125, .03125)]
        check(all(value > 0 for value in values), "massless witness")
        check(band_trial(period, .03125, 1.) == 0., "massive witness")
        print(f"{period:5}", *(f"{value:9.6f}" for value in values))
    # Midpoint quadrature is independent of the discrete spectral moments.
    step = .125 / 4096
    points = (.125+(i+.5)*step for i in range(4096))
    limit = step/pi * fsum((2*sin(p/2)/p)**2 * (1-4*p*p)/(1+p*p)**2
                           for p in points)
    check(abs(values[-1]-limit) < .001, "band integral")
    print(f"Massless continuum witness: {limit:.8f}")


def gaussian():
    print("Massless free increment, spectral weight below 0.25")
    print("    R     a=1/2     a=1/8    a=1/32     first pair at a=1/32")
    for period in (32, 128, 512, 2048):
        bands = [free_band(period, a, 0) for a in (0.5, 0.125, 0.03125)]
        check(all(free_band(period, a, 1)[0] == 0 for a in (0.5, 0.125, 0.03125)),
              "massive control")
        print(f"{period:5}", *(f"{value:9.6f}" for value, _ in bands),
              f"    {bands[-1][1]:.6f}")
    total, first = bands[-1]
    check(0.15 < total < 0.16 and first < 1e-3, "massless spectral band")
    # acosh(1+z) = 2 asinh(sqrt(z/2)) avoids cancellation at fine spacing.
    for n in (2, 3, 5):
        c, a = 0.7, 1e-5
        gamma = asinh(a * sqrt(c * n / 24)) / a
        check(isclose(gamma, 0.5 * sqrt(c * n / 6), rel_tol=1e-10), "rate conversion")


if __name__ == "__main__":
    thresholds()
    resolvents()
    gaussian()
    band_controls()
