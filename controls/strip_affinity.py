"""Finite checks for the spectral-affinity bound on a moving strip (issues 12, 19).

Three independent parts. The theta integral is evaluated from both of its
expansions. A correlated spin ring tests the redraw isometry and the bound
at a finite regulator with moving strip centres. A free lattice field gives
the integrated strip share of a local two-face predictor. None of these is
a Wilson simulation.
"""
from math import erf, exp, log, pi, sqrt

import numpy as np


def theta(a, x):
    """Wrapped Gaussian with Fourier coefficients exp(-a n^2/2), Haar density."""
    if a >= 1:
        n = np.arange(1, int(sqrt(80/a))+2)
        return 1+2*np.cos(np.outer(x, n))@np.exp(-a*n*n/2)
    j = np.arange(-6, 7)
    return sqrt(2*pi/a)*np.exp(-(x[:, None]+2*pi*j)**2/(2*a)).sum(axis=1)


def affinity(a):
    """Squared Haar mean of sqrt(theta_a), by the periodic trapezoid rule."""
    points = 1 << max(10, int(np.ceil(np.log2(200/sqrt(min(a, 1.))))))
    x = 2*pi*np.arange(points)/points
    x = np.where(x > pi, x-2*pi, x)
    return float(np.sqrt(theta(a, x)).mean()**2)


def invert(share):
    """Least a with affinity(a) >= share, by bisection on the increasing map."""
    low, high = 1e-9, 60.
    for _ in range(80):
        mid = sqrt(low*high)
        low, high = (mid, high) if affinity(mid) < share else (low, mid)
    return high


def theta_integral():
    x = np.linspace(-pi, pi, 4001)
    for a in (.6, 1., 2.5):
        fourier = 1+2*sum(exp(-a*n*n/2)*np.cos(n*x) for n in range(1, 40))
        gauss = sqrt(2*pi/a)*sum(np.exp(-(x+2*pi*j)**2/(2*a)) for j in range(-9, 10))
        np.testing.assert_allclose(fourier, gauss, rtol=0, atol=2e-13)
    grid = np.exp(np.linspace(log(1e-4), log(25.), 240))
    values = np.array([affinity(a) for a in grid])
    assert np.all(np.diff(values) > 0) and values[-1] < 1
    # The line Gaussian gives sqrt(2a/pi); one neighbouring strip gives the other.
    assert np.all(values <= np.sqrt(2*grid/pi)*(1+1e-12))
    assert np.all(values <= np.sqrt(-np.expm1(-grid))*(1+1e-12))
    assert abs(affinity(1e-3)/sqrt(2e-3/pi)-1) < 1e-12
    for a in (8., 12.):
        tail = (1-affinity(a))*exp(a)
        assert abs(tail-(.5+13/32*exp(-a))) < 2e-5
    print(" share   exact a    pi share^2/2   -log(1-share^2)")
    for share in (.1, .3, .5, .7, .8, .9, .95):
        exact, small, strip = invert(share), pi*share**2/2, -log(1-share**2)
        assert exact >= max(small, strip)*(1-1e-9)
        print(f"  {share:4.2f}  {exact:8.5f}    {small:8.5f}       {strip:8.5f}")
    low, high = .5, .99
    for _ in range(60):
        mid = (low+high)/2
        low, high = (mid, high) if pi*mid**2/2 > -log(1-mid**2) else (low, mid)
    assert .78 < low < .80
    print(f"the two closed forms cross at share {low:.5f}")


def spin_ring():
    """Exact block redraws on a correlated ring of ten binary spins."""
    sites, side = 10, 2
    dim = 1 << sites
    spin = [np.array([1., -1.]).reshape([2 if i == j else 1 for i in range(sites)])
            for j in range(sites)]
    energy = sum(.45*spin[i]*spin[(i+1) % sites]-.2*spin[i]*spin[(i+2) % sites]
                 + .3*spin[i]*spin[(i+1) % sites]*spin[(i+3) % sites]+.1*spin[i]
                 for i in range(sites))
    law = np.exp(energy)
    law /= law.sum()
    root = np.sqrt(law).ravel()

    def condition(f, free):
        return np.broadcast_to((law*f).sum(axis=free, keepdims=True)
                               / law.sum(axis=free, keepdims=True), law.shape)

    def translate(f, x):
        return f.transpose([(k-x) % sites for k in range(sites)])

    # Matrices of D_z = 1 - P_z on L^2 of the law, in an orthonormal basis.
    redraw = []
    for z in range(sites):
        free = tuple((z+i) % sites for i in range(side))
        matrix = np.empty((dim, dim))
        for col in range(dim):
            f = np.zeros(dim)
            f[col] = 1/root[col]
            f = f.reshape(law.shape)
            matrix[:, col] = ((f-condition(f, free)).ravel())*root
        np.testing.assert_allclose(matrix, matrix.T, atol=1e-13)
        np.testing.assert_allclose(matrix@matrix, matrix, atol=1e-13)
        redraw.append(matrix)
    rates, modes = np.linalg.eigh(sum(redraw)/side)
    assert abs(rates[0]) < 1e-12 and rates[1] > .05
    local = [modes.T@d@modes for d in redraw]

    readings = {
        "local reading": spin[0]*spin[1]+.6*spin[0]+.3*spin[0]*spin[2]*spin[3],
        "two-seam predictor": condition(
            spin[0]*spin[1]+.5*spin[0], tuple(k for k in range(sites)
                                               if k not in (3, 4, 6, 7))),
    }
    cuts = (0., .4, 1.1, 2.3, 4.5, 9., np.inf)
    rng = np.random.default_rng(1912)
    for name, f in readings.items():
        f = np.broadcast_to(f, law.shape)
        f = f-(law*f).sum()
        f = f/sqrt((law*f*f).sum())
        v = modes.T@(f.ravel()*root)
        overlap = [float((law*f*translate(f, x)).sum()) for x in range(sites)]
        pair = (rates[:, None]+rates[None, :])/2
        pair[0, 0] = 1.
        # shares[i, z]: integrated response of cube z over the i-th time interval.
        shares = np.empty((len(cuts)-1, sites))
        for i, (start, stop) in enumerate(zip(cuts, cuts[1:])):
            kernel = (np.exp(-start*pair)-(0 if stop == np.inf else np.exp(-stop*pair)))/pair
            shares[i] = [v@((m*kernel)@v)/side for m in local]
        assert abs(shares.sum()-1) < 1e-11
        # The response map intertwines translations and is an isometry.
        full = 1/pair
        for x in (1, 3):
            moved = modes.T@(translate(f, x).ravel()*root)
            gram = sum(v@((m*full)@moved) for m in local)/side
            assert abs(gram-overlap[x]) < 1e-11
        for width in (1, 2, 5):
            strips = sites//width
            windows = np.array([[shares[i, [(c+k) % sites for k in range(width)]].sum()
                                 for c in range(sites)] for i in range(len(cuts)-1)])
            fixed = windows.sum(axis=0).max()
            moving = windows.max(axis=1).sum()
            assert moving >= fixed-1e-13
            coefficient = np.array([overlap[(n*width) % sites] for n in range(strips)])
            measure = np.fft.fft(coefficient).real/strips
            assert measure.min() > -1e-13 and abs(measure.sum()-1) < 1e-12
            measure = np.clip(measure, 0, None)
            bound = float(np.sqrt(measure/strips).sum()**2)
            assert moving <= bound+1e-12
            for _ in range(20):
                weight = rng.uniform(.2, 3., strips)
                weight /= weight.mean()
                assert moving <= (measure/weight).sum()+1e-12
            if strips >= 5:
                # The two-sided comparison with one neighbouring translate.
                reach = (strips-1)//2
                profile = windows.sum(axis=0)
                for c in range(sites):
                    ends = (profile[(c+reach*width) % sites]
                            + profile[(c-reach*width) % sites])/2
                    assert profile[c] <= ends+sqrt(1-coefficient[1]**2)+1e-12
            print(f"{name}, strip width {width}: fixed {fixed:.5f}, moving "
                  f"{moving:.5f}, affinity bound {bound:.5f}")


def block_green(mass, side):
    """Dirichlet Green function of a square block and its offsets."""
    offsets = [(i, j) for i in range(side) for j in range(side)]
    precision = np.zeros((side*side, side*side))
    for a, (i, j) in enumerate(offsets):
        precision[a, a] = mass**2+4
        for b, (k, m) in enumerate(offsets):
            if abs(i-k)+abs(j-m) == 1:
                precision[a, b] = -1
    return offsets, np.linalg.inv(precision)


def free_field(mass, delay, widths, side=2, length=1024):
    """Integrated strip shares for the two-face predictor of a free field."""
    period = 2*delay+128
    qx = 2*pi*np.fft.fftfreq(length)[:, None]
    qt = 2*pi*np.fft.fftfreq(period)[None, :]
    precision = mass**2+4*np.sin(qx/2)**2+4*np.sin(qt/2)**2
    energy = np.arccosh(1+(mass**2+4*np.sin(qx[:, 0]/2)**2)/2)

    def slices(time):
        # Axial transform of the covariance at a time offset on the ring.
        return ((np.exp(-energy*time)+np.exp(-energy*(period-time)))
                / (2*np.sinh(energy)*-np.expm1(-energy*period)))

    np.testing.assert_allclose(slices(3), np.fft.ifft(1/precision, axis=1).real[:, 3],
                               rtol=1e-9)
    here, far = slices(0), slices(period//2)
    near, away = slices(delay//2), slices(period//2-delay//2)
    det = here**2-far**2
    kernel = np.zeros((length, period))
    kernel[:, 0] = np.fft.ifft((here*near-far*away)/det).real
    kernel[:, period//2] = np.fft.ifft((here*away-far*near)/det).real
    start = np.fft.fft2(kernel)
    norm = (abs(start)**2/precision).sum().real/(length*period)
    start /= sqrt(norm)
    # Reflection through a face: the predictor overlap is the two-point function.
    overlap = (np.fft.ifft2(abs(start)**2/precision).real)[:, 0]
    direct = np.fft.ifft(slices(delay)).real
    np.testing.assert_allclose(overlap, direct/direct[0], atol=1e-10)

    offsets, green = block_green(mass, side)
    symbol = np.zeros_like(precision)
    for a, (i, j) in enumerate(offsets):
        for b, (k, m) in enumerate(offsets):
            symbol = symbol+green[a, b]*np.cos(qx*(i-k)+qt*(j-m))
    rate = precision*symbol/side**2
    assert rate.min() > 0
    nodes, weights = np.polynomial.legendre.leggauss(12)
    edges = [0., .5]
    while edges[-1]*rate.min() < 45:
        edges.append(2*edges[-1])
    profile = np.zeros(length)
    for low, high in zip(edges, edges[1:]):
        for node, weight in zip(nodes, weights):
            s = (low+high)/2+(high-low)/2*node
            now = np.fft.ifft2(np.exp(-s*rate/2)*start).real
            moved = [np.roll(now, (-i, -j), axis=(0, 1)) for i, j in offsets]
            response = sum(green[a, b]*moved[a]*moved[b]
                           for a in range(len(offsets)) for b in range(len(offsets)))
            profile += weight*(high-low)/2*response.sum(axis=1)/side**2
    left = (abs(start)**2*np.exp(-edges[-1]*rate)/precision).sum().real/(length*period)
    assert left < 1e-12 and abs(profile.sum()-1) < 1e-9
    rows = []
    for width in widths:
        strips = length//width
        window = np.convolve(np.concatenate([profile, profile[:width-1]]),
                             np.ones(width), mode="valid")
        share = float(window.max())
        measure = np.clip(np.fft.fft(overlap[::width]).real/strips, 0, None)
        bound = float(np.sqrt(measure/strips).sum()**2)
        assert share <= bound+1e-10
        rows.append((width, share, bound, -2*log(overlap[width])))
    return rows


def free_shares(deep):
    mass = .25
    pole = float(np.arccosh(1+mass**2/2))
    kinetic = float(np.sinh(pole))
    print(f"free field, lattice mass {mass}: pole {pole:.5f}, kinetic {kinetic:.5f}")
    print("  delay  width   share     bound   share/bound  erf law   "
          "pi share^2/(2 b^2)  a(share)/b^2")
    for delay, length in ((64, 256), (256, 512))+(((1024, 1024),) if deep else ()):
        root = int(sqrt(delay))
        rows = free_field(mass, delay, [root//4, root//2, root, 2*root], length=length)
        for width, share, bound, a in rows:
            b = width/sqrt(delay)
            law = erf(sqrt(a/2))
            implied = pi*share**2/(2*b*b)
            print(f"  {delay:5d}  {width:5d}  {share:.5f}  {bound:.5f}   {share/bound:.5f}"
                  f"    {law:.5f}      {implied:.5f}          {invert(share)/(b*b):.5f}")
            # The order-one share follows the Gaussian law of the Poisson kernel.
            assert delay < 256 or abs(share/law-1) < .01
        # The narrow strip attains the sharp constant and returns the mass.
        width, share, bound, a = rows[0]
        assert delay < 256 or (share/bound > .99 and
                               abs(pi*share**2*delay/(2*width**2)/kinetic-1) < .02)
    # A vanishing edge at fixed delay: both the share and its bound go to zero.
    previous = 1.
    for light in (.12, .06, .03):
        (width, share, bound, a), = free_field(light, 128, [8], length=512)
        assert share < previous and share <= bound
        previous = share
        print(f"  lattice mass {light:5.3f} at delay 128, width 8: share {share:.5f}, "
              f"bound {bound:.5f}")


if __name__ == "__main__":
    from sys import argv
    theta_integral()
    spin_ring()
    free_shares("--deep" in argv)
    print("Theta integral, exact redraw ring and free strip shares pass")
