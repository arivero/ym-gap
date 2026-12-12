"""Free 4D conserved stress, second chaos after the inner mesh limit.

No interacting ensemble. Compare mode sums to direct contractions and to
the analytic massless coefficient. All real fields use both Fourier signs.
"""
from itertools import combinations, product
from math import cos, fsum, isclose, isqrt, pi, sin, sqrt


def sinc(x):
    return sin(x)/x if x else 1.


def norm2(p):
    return sum(x*x for x in p)


def angular(p, q):
    """Trace of the two rank-three projectors with a time reflection."""
    inner = sum(x*y for x, y in zip(p[:3], q[:3])) - p[3]*q[3]
    return 1 + 2*inner**2/(norm2(p)*norm2(q))


def check_projectors():
    planes = list(combinations(range(4), 2))

    def projector(p):
        rows = [[p[i]*(j == b)-p[j]*(i == b) for b in range(4)]
                for i, j in planes]
        return [[sum(x*y for x, y in zip(l, r))/norm2(p)
                 for l in rows] for r in rows]

    signs = [1 if j == 3 else -1 for i, j in planes]
    for p, q in product(((1, 0, 0, 0), (0, 0, 0, -1), (-2, 1, 1, 3),
                         (2, 0, -3, 1)), repeat=2):
        a, b = projector(p), projector(q)
        trace = fsum(signs[i]*signs[j]*a[i][j]*b[j][i]
                     for i in range(6) for j in range(6))
        if not isclose(trace, angular(p, q), abs_tol=1e-14):
            raise ArithmeticError("electric/magnetic contraction")


def direct(period, radius2, mass, u, smear, colors):
    """Enumerate both independent four-momenta for a small ring."""
    d = 2*pi/period
    bound = int(sqrt(radius2)/d)
    modes = []
    for p in product(range(-bound, bound+1), repeat=4):
        r2 = norm2(p)*d*d
        if not 0 < r2 < radius2:
            continue
        weight = r2/(r2+mass**2)
        for x in p:
            weight *= sinc(x*d*smear/2)**4
        modes.append((p, r2, weight))
    power = fsum(wp*wq*angular(p, q)*4*sin((p[3]+q[3])*d*u/2)**2
                 for p, rp, wp in modes for q, rq, wq in modes
                 if rp+rq < radius2)
    return colors*power/(2*period**8)


def band(period, c, mass=0., u=1., smear=.1, group=3):
    """Grouped mode sum. Avoid exact outer-shell ties in the finite tests."""
    radius2 = group*c-2*mass**2
    if radius2 <= 0:
        return 0.
    d = 2*pi/period
    cap = radius2/d**2
    if abs(round(cap)-cap) < 1e-8:
        raise ValueError("use a nonintegral squared mode cutoff")
    top = int(cap)
    # Store spatial squared radii and signed multiplicities including the
    # separable tent smear. The second directional moment is isotropic.
    w = [sinc(i*d*smear/2)**4*(1 if i == 0 else 2) for i in range(isqrt(top)+1)]
    spatial = [0.]*(top+1)
    spatial[0] = 1.
    for _ in range(3):
        new = [0.]*(top+1)
        for r, val in enumerate(spatial):
            if val:
                for i in range(isqrt(top-r)+1):
                    new[r+i*i] += val*w[i]
        spatial = new

    # For each 4D shell store plain and cosine-weighted (total, spatial,
    # temporal) masses. Prefix sums implement the ball in eight dimensions.
    shells = [[0.]*6 for _ in range(top+1)]
    for r, val in enumerate(spatial):
        for j in range(isqrt(top-r)+1):
            t = r+j*j
            if not t:
                continue
            weight = val*w[j]*t*d*d/(t*d*d+mass*mass)
            factors = (weight, weight*r/t, weight*j*j/t)
            for i, factor in enumerate(factors):
                shells[t][i] += factor
                shells[t][i+3] += factor*cos(j*d*u)
    sums = [[0.]*6]
    for row in shells[1:]:
        sums.append([x+y for x, y in zip(sums[-1], row)])

    def tr(p, q):
        return p[0]*q[0]+2*(p[1]*q[1]/3+p[2]*q[2])
    power = fsum(tr(p, sums[top-i])-tr(p[3:], sums[top-i][3:])
                 for i, p in enumerate(shells))
    return (group**2-1)*power/period**8


def redraw_residual(side, length, mass):
    """Norm of the shared-link correction / a² on a transverse cosine pair.

    One spatial polarization oscillates in time. Only parallel link overlaps
    K_ef / D contribute, with four same-time and two adjacent-time neighbours.
    """
    a = length / side
    diag = 6 + (a*mass)**2
    angle = 2*pi/side
    eigenvalue = 4*sin(angle/2)**2 + (a*mass)**2
    # Squared inner product between a normalized whitening direction and
    # the cosine mode, constant in the three spatial coordinates.
    weights = [(eigenvalue/diag)*2*cos(angle*j)**2/side**4 for j in range(side)]
    residual2 = side**3 * fsum(w*(w + (4*w+weights[j-1]+weights[(j+1) % side])/diag**2)
                              for j, w in enumerate(weights))
    expected = (eigenvalue/diag)**2/side**4 * (1.5+(8+cos(2*angle))/diag**2)
    if not isclose(residual2, expected, rel_tol=1e-12):
        raise ArithmeticError("shared redraw correction")
    return sqrt(residual2)/a**2


def main():
    check_projectors()
    print("Norm of simultaneous redraw correction divided by a² at period 4")
    for mass in (0., 1.):
        rows = [redraw_residual(n, 4., mass) for n in (8, 16, 32, 64)]
        print(f"m={mass:g}", *(f"{value:.8f}" for value in rows))
        if not isclose(rows[-2]/rows[-1], 4., rel_tol=.01):
            raise ArithmeticError("quadratic refinement of redraw residual")
    for mass in (0., .3):
        for u in (1., 2.5):
            test = band(15., .31, mass=mass, u=u)
            brute = direct(15., 3*.31-2*mass**2, mass, u, .1, 8)
            if not isclose(test, brute, rel_tol=1e-12):
                raise ArithmeticError("shell sum vs mode pairs")
    print("Massless T44 time difference, low second-chaos weight / leading power")
    print("     c       R             weight             ratio")
    for c in (.25, .0625, .015625, .00390625):
        # Keep many Fourier modes across the shrinking physical window.
        period = round(2*pi*28/sqrt(3*c))
        test = band(period, c)
        leading = 8*(3*c)**5/(40960*pi**4)
        print(f"{c:10.7f} {period:5}         {test:.9e}       {test/leading:.6f}")
    if not isclose(test, leading, rel_tol=.006):
        raise ArithmeticError("infrared coefficient")
    if band(151., .25, mass=1.) != 0. or band(151., .71, mass=1.) <= 0.:
        raise ArithmeticError("massive two-mode edge")


if __name__ == "__main__":
    main()
