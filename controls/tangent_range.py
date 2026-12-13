"""Spatial Fourier optimization and the flat predictor norm. Pure Python."""
from math import exp, expm1, fsum, hypot, isclose, pi, sin, sqrt


def check_flat(step, convolutions):
    """Check all four block-coordinate residue sums by tensorization."""
    w = {0: 1}
    offsets = range(-(step // 2), 1 + step // 2)
    for _ in range(convolutions):
        nxt = {}
        for x, v in w.items():
            for dx in offsets:
                nxt[x + dx] = nxt.get(x + dx, 0) + v
        w = nxt
    columns = [sum(v for x, v in w.items() if x % step == r) for r in range(step)]
    longitudinal = [sum(columns[(r - k) % step] for k in range(step))
                    for r in range(step)]
    # Compute the row and column sums of the nonnegative 4D path average.
    # The constant array attains the product bound for the squared norm.
    total = step**convolutions
    row = step * sum(w.values())**4 / total**4
    col = max(columns)**3 * max(longitudinal) / total**4
    assert min(columns) == max(columns) and isclose(row * col, step**-2)


def gaussian(depth, mass, grid=32768):
    """One spatial lattice direction, continuous Euclidean time, h = 1."""
    tau = pi**2 / 4
    gamma = hypot(mass, sqrt(tau))
    sums = []
    # Midpoints on (0,pi), folded by reality, with the time integrals exact.
    for i in range(grid):
        p = pi * (i + .5) / grid
        energy = hypot(mass, 2 * sin(p / 2))
        # Remove the common exponential scale in all normalized quotients.
        b = -expm1(-2 * energy) * exp(-(depth+1) * (energy - mass))
        gram = gamma + (energy**2 + tau) / gamma
        sums.append((b**2 / (2 * energy), b, gram, b**2 / gram,
                     b**2 / (2 * hypot(energy, sqrt(tau)))))
    norm, cross, cost, all_shifts, optimum = (fsum(xs) / grid for xs in zip(*sums))
    return cross**2 / (norm * cost), all_shifts / norm, optimum / norm


if __name__ == "__main__":
    for length in (3, 5, 9):
        for order in (4, 7):
            check_flat(length, order)
    print("depth mass   one site   all shifts   optimum")
    for m in (0., .6):
        for j in (0, 8, 64, 512):
            single, summed, opt = gaussian(j, m)
            print(f"{j:5d} {m:4.1f} {single:11.8f} {summed:11.8f} {opt:11.8f}")
            assert 0 < single <= summed <= opt + 1e-14 and opt < 1
        assert isclose(summed, opt, rel_tol=1e-6)
        assert abs(opt - m / hypot(m, pi / 2)) < .002
        assert single < .025 and single < .04 * opt
