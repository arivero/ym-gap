"""Two-cube log ratio from interior zeros. Run with Python 3 and mpmath.
The exact pressure used for comparison is that of independent transfer rings.
No Wilson zero is supplied or assumed.
"""
from mpmath import mp


def tail(w, k):
    """log|1-w| through degree k removed, including outside Taylor radius."""
    # Horner form. Individual terms can be exponentially larger than the answer.
    p = mp.mpc(0)
    for j in range(k, 0, -1):
        p = p*w + mp.mpf(1)/j
    return mp.log(abs(1-w))+(w*p).real


def interior(n, t, radius, k):
    length = 4*n
    values = []
    # B/A = exp(i theta), (1-z)^2 = -i tan(theta/2).
    # Pair conjugate zeros. The second square root has real part above 1.
    for j in range(length//2):
        theta = mp.pi*(2*j+1)/length
        z = 1-mp.sqrt(-mp.j*mp.tan(theta/2))
        if abs(z) < radius:
            values.append(2*(tail(t/z, k)-tail(t*z.conjugate()/radius**2, k)))
    copies = 24*n**3
    return copies*mp.fsum(values), 2*len(values), copies*mp.fsum(map(abs, values))


def run(n, digits):
    with mp.workdps(digits):
        t, radius = mp.mpf(21)/25, mp.mpf(23)/25
        k = 4*n
        one, a, cost1 = interior(n, t, radius, k)
        two, b, cost2 = interior(2*n, t, radius, k)
        tube = 384*n**3*t**k
        estimate = tube+16*one-two
        q = t/radius
        bound = 64*96*n**4*mp.log(4)*q**(k+1)/(1-q)
        ratio = (1-(1-t)**2)/(1+(1-t)**2)
        direct = 192*n**3*(2*mp.log1p(ratio**k)-mp.log1p(ratio**(2*k)))
        assert abs(estimate-direct) <= bound
        assert (estimate+bound < mp.log(mp.mpf(20)/19)) if n==114 else (
            estimate-bound > mp.log(mp.mpf(20)/19))
        return estimate, direct, bound, a, b, 16*cost1+cost2, tube


if __name__ == '__main__':
    mp.dps = 60
    assert sum(2**(3-j)*12*2**j for j in range(4)) == 384
    for side in [112,114]:
        a = run(side, 75)
        b = run(side, 100)
        assert abs(a[0]-b[0]) < mp.mpf("1e-22")
        print(side, 'estimate, direct, error bound, zeros on each ring, absolute sum, tube')
        print(*(mp.nstr(x, 12) for x in b))
