"""Evolve a Gaussian seam increment. Check the divergence bound at each time."""
from math import asinh, cos, exp, fsum, isclose, pi, sinh, sin


def dot(x, y):
    return fsum(a*b for a, b in zip(x, y, strict=True))


def evolve(b, windows, width, kappa, time):
    """exp[-time (I-P^T)] b. P averages the covering bridge means."""
    size = len(windows[0])
    right = [sinh((j+1)*kappa) / sinh((size+1)*kappa) for j in range(size)]
    left = right[::-1]
    result = [0.] * len(b)
    weight = exp(-time)
    for order in range(80):
        result = [x + weight*y for x, y in zip(result, b)]
        update = [0.] * len(b)
        for sites in windows:
            inside = [b[i] for i in sites]
            update[sites[0]-1] += dot(left, inside) / width
            update[(sites[-1]+1) % len(b)] += dot(right, inside) / width
        b = update
        weight *= time/(order+1)
    if weight > 1e-30:
        raise ArithmeticError("Poisson truncation")
    return result


def periodic_solve(b, a, shift):
    """Apply (K + shift I)^-1 by the periodic Green function, mass one."""
    n = len(b)
    k = 2*asinh((a*a+a*shift)**.5/2)
    pref = a / (2*sinh(k)*(1-exp(-n*k)))
    kernel = [pref*(exp(-j*k)+exp(-(n-j)*k)) for j in range(n)]
    return [fsum(v*kernel[i-j] for j, v in enumerate(b) if v) for i in range(n)]


def bridge_form(b, a):
    """b^T K_D^-1 b by elimination with zero exterior."""
    diag = [2+a*a]*len(b)
    x = [a*v for v in b]
    for j in range(1, len(b)):
        diag[j] -= 1/diag[j-1]
        x[j] += x[j-1]/diag[j-1]
    x[-1] /= diag[-1]
    for j in reversed(range(len(b)-1)):
        x[j] = (x[j]+x[j+1])/diag[j]
    return dot(b, x)


def test_flow(m, width, time, cells=8):
    n, a = cells*m, 1/m
    windows = [[(start*m+j) % n for j in range(width*m)] for start in range(cells)]
    k = 2*asinh(a/2)
    b = [0.]*n
    b[-1] = b[0] = 1.
    b[m-1] = b[m] = -1.
    b = evolve(b, windows, width, k, time)
    norm2 = dot(b, periodic_solve(b, a, 0))
    # One-dimensional analogue of notes/divergence.md. Two neighbours of
    # strength 1/a give tau = D/(a*C) after the half-row estimate.
    C, D = (1, 2) if width == 1 else (4, 8/m**2)
    tau = D/(a*C)
    potential = [v/C for v in periodic_solve(b, a, tau)]
    certified = dot(b, potential)
    trial = exact = 0.
    for sites in windows:
        values = [b[i] for i in sites]
        exact += bridge_form(values, a) / width
        # The window begins at its anchor. Its weight rises then falls.
        h = [potential[i]*(1 if width == 1 else 2*(1-abs(j/m-1)))
             for j, i in enumerate(sites)]
        padded = [0., *h, 0.]
        cost = a*dot(h, h) + fsum((x-y)**2/a for x, y in zip(padded, padded[1:]))
        trial += (2*dot(values, h)-cost) / width

    # Independent check of both the normalization and the shifted multiplier.
    modes = []
    for j in range(n):
        angle = 2*pi*j/n
        power = sum(fsum(v*trig(i*angle) for i, v in enumerate(b) if v)**2
                    for trig in (cos, sin)) / n
        modes.append((power, a+4*sin(angle/2)**2/a))
    if not (isclose(fsum(w/x for w, x in modes), norm2, rel_tol=1e-10)
            and isclose(fsum(w/(x+tau) for w, x in modes)/C, certified, rel_tol=1e-10)
            and 0 < certified <= trial+1e-12 and trial <= exact+1e-12):
        raise ArithmeticError("divergence comparison")
    return tuple(value/norm2 for value in (certified, trial, exact))


def main():
    print("M  width  time    lower     trial     exact  (per surviving variance)")
    for time in (0, 1, 4):
        for width in (1, 2):
            rows = []
            for m in (8, 32, 128):
                row = test_flow(m, width, time)
                rows.append(row)
                print(f"{m:3}  {width}      {time}", *(f"{v:9.6f}" for v in row))
            if width == 1 and rows[-1][-1] >= rows[0][-1]/8:
                raise ArithmeticError("disjoint seam did not slow down")
            if width == 2 and rows[-1][0] <= .08:
                raise ArithmeticError("overlap certificate too small")


if __name__ == "__main__":
    main()
