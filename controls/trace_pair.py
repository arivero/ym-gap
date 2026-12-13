"""Free Wick coefficient check for the trace-pair reconstruction.

S is the action-density scalar in the moving frame. The actual free Maxwell
stress trace is identically zero. No trace anomaly is simulated here.
"""
from functools import lru_cache
from itertools import combinations
from math import fsum, isclose, pi, sqrt


PLANES = tuple(combinations(range(4), 2))
COLORS = 8
ACTION = (.5,)*6
DIFFERENCE = tuple(int(1 in p)-int(0 in p) for p in PLANES)


@lru_cache(maxsize=256)
def curl_kernel(x, y):
    """Second exterior power of reflection about the hyperplane normal to x-y."""
    v = [a-b for a, b in zip(x, y)]
    length2 = fsum(a*a for a in v)
    r = [[(i == j)-2*v[i]*v[j]/length2 for j in range(4)] for i in range(4)]
    return tuple(tuple((r[i][k]*r[j][l]-r[i][l]*r[j][k]) / (pi**2*length2**2)
                       for k, l in PLANES) for i, j in PLANES)


def cycle(*slots):
    # Connected Wick cycle with one colour loop, before combinatorial factors.
    product = [[int(i == j) for j in range(6)] for i in range(6)]
    for (x, coeff), (y, _) in zip(slots, slots[1:]+slots[:1]):
        kernel = curl_kernel(x, y)
        product = [[fsum(row[k]*coeff[k]*kernel[k][j] for k in range(6))
                    for j in range(6)] for row in product]
    return COLORS*fsum(product[i][i] for i in range(6))


def two(a, b):
    return 2*cycle(a, b)


def centered_pairs(a, b, c, d):
    # Remove only the within-pair contraction product. The crossed products
    # are part of the reflected norm, unlike in a four-field cumulant.
    return (two(a, c)*two(b, d)+two(a, d)*two(b, c)
            +16*(cycle(a, b, c, d)+cycle(a, b, d, c)+cycle(a, c, b, d)))


def split(t, axis, distance):
    def point(sign):
        pos = [0., 0., 0., t]
        pos[axis] = sign*distance/2
        return tuple(pos), ACTION
    return point(-1), point(1)


def main():
    left, right = (((0., 0., 0., t), DIFFERENCE) for t in (-.5, .5))
    norm = two(left, right)
    if not isclose(norm, 8*COLORS/pi**4):
        raise ArithmeticError("stress difference normalization")
    print("r    projected coefficient    squared norm ratio    relative norm error")
    previous = float("inf")
    for distance in (.5, .25, .125, .0625, .03125, .015625):
        scale = .5*pi*pi*distance**4
        pairs = [split(.5, i, distance) for i in (0, 1)]
        mirrors = [split(-.5, i, distance) for i in (0, 1)]
        mixed = 8*scale*(cycle(left, *pairs[0])-cycle(left, *pairs[1]))
        square = scale**2*fsum((-1)**(i+j)*centered_pairs(*a, *b)
                                  for i, a in enumerate(mirrors)
                                  for j, b in enumerate(pairs))
        error2 = (square-2*mixed+norm)/norm
        if not 0 <= error2 < previous:
            raise ArithmeticError("reflected error")
        previous = error2
        print(f"{distance:.6f}  {mixed/norm:.10f}             {square/norm:.10f}"
              f"           {sqrt(error2):.10f}")
    if error2 > 1e-6 or abs(mixed/norm-1) > .001:
        raise ArithmeticError("short-distance coefficient")


if __name__ == "__main__":
    main()
