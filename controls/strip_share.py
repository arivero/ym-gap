"""Checks for the note on the strip share of a quadratic source (issues 12 and 4).

Four independent parts, none of them a Wilson simulation.
  1. A ring of ten correlated spins with exact pair redraws: the reduced axial
     state, the affinity bound on the characteristic function of the redraw
     profile, the Fejer criterion, and an all-pass filter of the source.
  2. A Gaussian ring: the exact two-particle generator with its contact term
     against the product formula, the exact correction identity and its bound.
  3. A free lattice field in two dimensions: the two-face predictor of the
     Wick square, its share, the affinity bound, the variance floor, and a
     Gaussian all-pass filter with its closed form.
  4. The massless field in four dimensions: the constants of the scaling
     profile and a lattice value for the linear predictor.
Run with OPENBLAS_NUM_THREADS=1; about twenty-five seconds. --deep adds delay 1024.
Needs NumPy and SciPy.
"""
from math import erf, log, pi, sqrt
import sys

import numpy as np


# ----------------------------------------------------------------- part 1
def fejer(profile, width):
    """Triangle collision sum of a profile on a ring, in both representations."""
    size = len(profile)
    lag = np.minimum(np.arange(size), size-np.arange(size))
    triangle = np.clip(1-lag/width, 0, None)
    direct = sum(profile[x]*profile[(x+u) % size]*triangle[u]
                 for x in range(size) for u in range(size))
    spectral = (np.fft.fft(triangle).real*abs(np.fft.fft(profile))**2).sum()/size
    return direct, spectral


def largest(profile, width):
    window = np.convolve(np.concatenate([profile, profile[:width-1]]),
                         np.ones(width), mode="valid")
    return float(window.max())


def spin_ring():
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

    redraw = []
    for z in range(sites):
        free = tuple((z+i) % sites for i in range(side))
        matrix = np.empty((dim, dim))
        for col in range(dim):
            f = np.zeros(dim)
            f[col] = 1/root[col]
            f = f.reshape(law.shape)
            matrix[:, col] = ((f-condition(f, free)).ravel())*root
        redraw.append(matrix)
    rates, modes = np.linalg.eigh(sum(redraw)/side)
    pair = (rates[:, None]+rates[None, :])/2
    pair[0, 0] = 1.
    # K_0: the integrated response operator of the pair at the origin.
    origin = modes@((modes.T@redraw[0]@modes)/pair)@modes.T/side

    f = spin[0]*spin[1]+.6*spin[0]+.3*spin[0]*spin[2]*spin[3]
    f = condition(f, tuple(k for k in range(sites) if k not in (3, 4, 6, 7)))
    f = np.broadcast_to(f, law.shape)
    f = f-(law*f).sum()
    f = f/sqrt((law*f*f).sum())

    def reduced(f):
        back = np.array([translate(f, -x).ravel()*root for x in range(sites)])
        gamma = back@origin@back.T      # gamma[x', x] = <tau^-x' v, K_0 tau^-x v>
        overlap = np.array([(law*f*translate(f, x)).sum() for x in range(sites)])
        assert abs(np.trace(gamma)-1) < 1e-11
        assert np.linalg.eigvalsh((gamma+gamma.T)/2)[0] > -1e-12
        lags = [sum(gamma[(y+x) % sites, y] for y in range(sites)) for x in range(sites)]
        assert np.abs(np.array(lags)-overlap[(-np.arange(sites)) % sites]).max() < 1e-11
        profile = np.diag(gamma).copy()
        weight = np.clip(np.fft.fft(overlap).real/sites, 0, None)
        character = abs(np.fft.fft(profile))
        affinity = np.array([np.sqrt(weight*np.roll(weight, -q)).sum()
                             for q in range(sites)])
        assert np.all(character <= affinity+1e-12)
        for width in (1, 2, 3):
            direct, spectral = fejer(profile, width)
            assert abs(direct-spectral) < 1e-12
            assert largest(profile, width)**2/8 <= direct <= 2*largest(profile, width)
        return profile, overlap, character, affinity, float((gamma*gamma.T).sum())

    profile, overlap, character, affinity, purity = reduced(f)
    # All-pass filter: signs on the real Fourier subspaces of the translations.
    sign = np.random.default_rng(12).choice([-1., 1.], size=sites//2+1)
    phase = np.array([sign[min(k, sites-k)] for k in range(sites)])
    taps = np.fft.ifft(phase).real
    g = sum(taps[x]*translate(f, x) for x in range(sites))
    profile2, overlap2, character2, affinity2, purity2 = reduced(g)
    assert np.abs(overlap-overlap2).max() < 1e-12 and abs(purity-purity2) < 1e-12
    print("1. spin ring: reduced state positive with trace one, lag sums equal the overlaps")
    print(f"   characteristic function {character[1]:.4f}, {character[2]:.4f} "
          f"against affinity {affinity[1]:.4f}, {affinity[2]:.4f}")
    print(f"   all-pass filter: overlaps equal to 1e-12, purity {purity:.4f} kept, largest "
          f"pair share {largest(profile, 2):.4f} -> {largest(profile2, 2):.4f}")


# ----------------------------------------------------------------- part 2
def gaussian_ring(length=32, mass=1., side=2, sigma=3.):
    """Two-particle sector of block redraws on a Gaussian ring."""
    eye = np.eye(length)
    precision = (mass**2+2)*eye-np.roll(eye, 1, 0)-np.roll(eye, -1, 0)
    w, f = np.linalg.eigh(precision)
    half = (f*np.sqrt(w))@f.T
    cov = (f/w)@f.T
    d = []
    for z in range(length):
        s = [(z+i) % length for i in range(side)]
        green = np.zeros((length, length))
        green[np.ix_(s, s)] = np.linalg.inv(precision[np.ix_(s, s)])
        keep = eye-green@precision
        # Conditional covariance: the Wick square maps to the projected Wick square.
        np.testing.assert_allclose(keep@cov@keep.T, cov-green, atol=1e-12)
        d.append(half@green@half)
        np.testing.assert_allclose(d[-1]@d[-1], d[-1], atol=1e-12)
    rate, basis = np.linalg.eigh(sum(d)/side)
    big = length*length
    full = np.zeros((big, big))
    for z in range(length):
        full -= np.kron(eye-d[z], eye-d[z])
    full = (full+length*np.eye(big))/side                # A on the two-particle space
    free = np.kron(sum(d)/side, eye)+np.kron(eye, sum(d)/side)
    contact = free-full                                   # B >= 0, B <= A_0/2
    assert np.linalg.eigvalsh(contact)[0] > -1e-10
    assert np.linalg.eigvalsh(free/2-contact)[0] > -1e-10
    lam, u = np.linalg.eigh(full)
    d0 = np.eye(big)-np.kron(eye-d[0], eye-d[0])
    origin = u@((u.T@d0@u)*(2/(lam[:, None]+lam[None, :])))@u.T/side

    x = (np.arange(length)+length//2) % length-length//2
    psi = np.linalg.solve(half, np.exp(-(x-.5)**2/(2*sigma**2)))
    psi /= np.linalg.norm(psi)
    two = np.outer(psi, psi)
    exact = np.array([np.roll(two, (-z, -z), (0, 1)).ravel()@origin
                      @ np.roll(two, (-z, -z), (0, 1)).ravel() for z in range(length)])
    alpha = basis.T@psi
    pairs = rate[:, None]+rate[None, :]
    survive = (alpha[None, None, :]**2/(pairs[:, :, None]/2+rate[None, None, :])).sum(axis=2)
    quartic = 2/(pairs.ravel()[:, None]+pairs.ravel()[None, :])
    product, betas = np.empty(length), np.empty(length)
    for z in range(length):
        m = (basis.T@d[z]@basis)*np.outer(alpha, alpha)
        product[z] = 2*(m*survive).sum()/side
        betas[z] = m.ravel()@quartic@m.ravel()/side
    beta = betas.sum()
    assert abs(exact.sum()-1) < 1e-10 and abs(product.sum()-1) < 1e-10
    rows = []
    both = np.kron(basis, basis)
    vec = np.outer(alpha, alpha).ravel()
    for width in (2, 8):
        cells = [(-width//2+i) % length for i in range(width)]
        p, p0 = exact[cells].sum(), product[cells].sum()
        assert abs(sqrt(p)-sqrt(p0)) <= 2*sqrt(beta)
        # Exact identity: p = p0 - beta_I + int Re <B Psi0_u, K_I Psi0_u> du.
        k4 = origin.reshape(length, length, length, length)
        strip = sum(np.roll(k4, (z, z, z, z), (0, 1, 2, 3)) for z in cells).reshape(big, big)
        mixed = both.T@(contact@strip)@both
        cross = vec@(mixed*quartic)@vec
        assert abs(p-(p0-betas[cells].sum()+cross)) < 1e-10
        rows.append((width, p, p0))
    return beta, rows


def contact_term():
    print("2. Gaussian ring, two-particle sector with the contact term")
    for sigma in (1.5, 3., 5.):
        beta, rows = gaussian_ring(sigma=sigma)
        text = ", ".join(f"width {w}: {p:.5f} / {p0:.5f}" for w, p, p0 in rows)
        worst = max(abs(p-p0) for _, p, p0 in rows)
        assert worst < .05*beta
        print(f"   kernel width {sigma}: exact / product share {text}; beta {beta:.4f}, "
              f"largest difference {worst/beta:.3f} beta")


# ----------------------------------------------------------------- part 3
def block_green(mass, side):
    offsets = [(i, j) for i in range(side) for j in range(side)]
    precision = np.zeros((side*side, side*side))
    for a, (i, j) in enumerate(offsets):
        precision[a, a] = mass**2+4
        for b, (k, m) in enumerate(offsets):
            if abs(i-k)+abs(j-m) == 1:
                precision[a, b] = -1
    return offsets, np.linalg.inv(precision)


def free_profiles(mass, delay, length, side=2, chirp=0., odd=False):
    """Redraw profiles of the two-face predictor: linear, and Wick square (product part)."""
    period = 2*delay+128
    qx = 2*pi*np.fft.fftfreq(length)[:, None]
    qt = 2*pi*np.fft.fftfreq(period)[None, :]
    precision = mass**2+4*np.sin(qx/2)**2+4*np.sin(qt/2)**2
    energy = np.arccosh(1+(mass**2+4*np.sin(qx[:, 0]/2)**2)/2)

    def slices(time):
        return ((np.exp(-energy*time)+np.exp(-energy*(period-time)))
                / (2*np.sinh(energy)*-np.expm1(-energy*period)))

    here, far = slices(0), slices(period//2)
    near, away = slices(delay//2), slices(period//2-delay//2)
    det = here**2-far**2
    kernel = np.zeros((length, period))
    kernel[:, 0] = np.fft.ifft((here*near-far*away)/det).real
    kernel[:, period//2] = np.fft.ifft((here*away-far*near)/det).real
    start = np.fft.fft2(kernel)
    if chirp:
        # All-pass filter: unimodular in the axial momentum. The odd phase keeps a real source.
        bare = 2*np.sin(qx/2)
        start = start*np.exp(1j*chirp*bare*(abs(bare) if odd else bare))
    start = start/sqrt((abs(start)**2/precision).sum()/precision.size)
    overlap = np.fft.ifft2(abs(start)**2/precision).real[:, 0]
    offsets, green = block_green(mass, side)
    symbol = np.zeros_like(precision)
    for a, (i, j) in enumerate(offsets):
        for b, (k, m) in enumerate(offsets):
            symbol = symbol+green[a, b]*np.cos(qx*(i-k)+qt*(j-m))
    rate = precision*symbol/side**2
    weight_p = abs(start)**2/precision/precision.size
    nodes, weights = np.polynomial.legendre.leggauss(12)
    edges = [0., .5]
    while edges[-1]*rate.min() < 45:
        edges.append(2*edges[-1])
    one, two, beta = np.zeros(length), np.zeros(length), 0.
    for low, high in zip(edges, edges[1:]):
        for node, weight in zip(nodes, weights):
            s = (low+high)/2+(high-low)/2*node
            now = np.fft.ifft2(np.exp(-s*rate/2)*start)
            moved = [np.roll(now, (-i, -j), axis=(0, 1)) for i, j in offsets]
            response = sum(green[a, b]*(moved[a].conj()*moved[b]).real
                           for a in range(len(offsets)) for b in range(len(offsets)))
            step = weight*(high-low)/2/side**2
            one += step*response.sum(axis=1)
            two += 2*step*(weight_p*np.exp(-s*rate)).sum()*response.sum(axis=1)
            beta += step*(response**2).sum()
    assert abs(one.sum()-1) < 1e-8 and abs(two.sum()-1) < 1e-8
    return one, two, beta, overlap


def affinity_bound(overlap, width):
    strips = len(overlap)//width
    measure = np.clip(np.fft.fft(overlap[::width]).real/strips, 0, None)
    return float(np.sqrt(measure/strips).sum()**2)


def quadratic_source(deep):
    mass = .25
    kinetic = float(np.sinh(np.arccosh(1+mass**2/2)))
    print(f"3. free field, Wick square: one-particle mass {kinetic:.5f}, edge {2*kinetic:.5f}")
    print("   delay    b    share    bound   ratio   erf law  pi share^2/(2b^2)")
    for delay, length in ((64, 256), (256, 512))+(((1024, 1024),) if deep else ()):
        one, two, beta, overlap = free_profiles(mass, delay, length)
        x = (np.arange(length)+length//2) % length-length//2
        late = delay >= 256
        root = int(sqrt(delay))
        for width in (root//4, root, 2*root):
            b = width/sqrt(delay)
            share = largest(two, width)
            bound = affinity_bound(overlap**2, width)
            law = erf(sqrt(-2*log(overlap[width]**2))/2)
            implied = pi*share**2/(2*b*b)
            assert share <= bound and abs(largest(one, width)/share-1) < .03
            assert not late or abs(share/law-1) < .015
            if width == root//4:
                assert not late or (abs(share/bound*sqrt(2)-1) < .01
                                    and abs(implied/kinetic-1) < .03)
            print(f"   {delay:5d}  {b:4.2f}  {share:.5f}  {bound:.5f}  {share/bound:.4f}  "
                  f"{law:.5f}   {implied:.5f}")
        # Variance floor: V >= c(1)^2/(2(1-c(2))), saturated by the linear predictor.
        ratios = []
        for profile, c in ((one, overlap), (two, overlap**2)):
            mean = (x*profile).sum()
            var = ((x-mean)**2*profile).sum()
            floor = c[1]**2/(2*(1-c[2]))
            # Inequality (5) with its antipodal term, step one and centre at the mean.
            far = profile[length//2-1]+profile[length//2]
            assert sqrt(var*(1-c[2])/2) >= (c[1]-length/2*far)/2 and length*far < 1e-9
            assert var >= floor
            ratios.append(var/floor)
        assert not late or (ratios[0] < 1.005 and abs(ratios[1]/2-1) < .02)
        direct, spectral = fejer(two, root)
        assert abs(direct-spectral) < 1e-10
        assert largest(two, root)**2/8 <= direct <= 2*largest(two, root)
        print(f"   {delay:5d}  variance over its floor: linear {ratios[0]:.4f}, "
              f"square {ratios[1]:.4f}; contact weight beta {beta:.5f}")
    # A Gaussian all-pass filter of the source: same overlaps, share by closed form.
    delay, length, spread = 256, 512, 2.
    base, _, _, overlap = free_profiles(mass, delay, length)
    one, _, _, overlap2 = free_profiles(mass, delay, length, chirp=spread*delay/(4*kinetic))
    assert np.abs(overlap-overlap2).max() < 1e-13
    for width in (4, 16):
        b = width/sqrt(delay)
        closed = erf(b*sqrt(kinetic/2)/sqrt(1+spread**2))
        assert abs(largest(one, width)/closed-1) < .01
        print(f"   all-pass, spread {spread}: b {b:4.2f} share {largest(base, width):.5f} -> "
              f"{largest(one, width):.5f}, closed form {closed:.5f}, overlaps equal to 1e-13")
    real, _, _, overlap3 = free_profiles(mass, delay, length, odd=True,
                                         chirp=spread*delay/(4*kinetic))
    assert np.abs(overlap-overlap3).max() < 1e-13
    assert largest(real, 4) < .8*largest(base, 4) and largest(real, 16) < .8*largest(base, 16)
    print(f"   odd phase, real source, spread {spread}: b 0.25 share {largest(real, 4):.5f}, "
          f"b 1.00 share {largest(real, 16):.5f}")


# ----------------------------------------------------------------- part 4
def massless():
    from scipy import integrate, special
    integral = integrate.quad(lambda x: np.cos(2*x)/np.cos(x)**3*np.log(1/np.tan(x)),
                              0, pi/4)[0]
    step = log(1+sqrt(2))
    closed = (24*log(2)*step-48*float(special.spence(sqrt(2)))-pi**2-4*sqrt(2)-4*step)/16
    assert abs(integral-closed) < 1e-10          # spence(z) = Li2(1-z)
    gl, gw = np.polynomial.legendre.leggauss(60)

    def axial(rho, s):
        cut = 80/(1+sqrt(s))
        p = cut*(gl+1)/2
        e = np.sqrt(rho[:, None]**2+p[None, :]**2)
        return (np.exp(-e/2-s*e*e/2)*gw[None, :]).sum(axis=1)*cut/2/pi

    def density(s):
        cut = 80/(1+sqrt(s))
        total = 0.
        for lo, hi in zip(cut*np.array([0, .02, .1, .3]), cut*np.array([.02, .1, .3, 1.])):
            rho = lo+(hi-lo)*(gl+1)/2
            total += (rho*axial(rho, s)**2*gw).sum()*(hi-lo)/2
        return 4*pi**2/(2*sqrt(pi*s))/(2*pi)*total

    def survive(s):
        return integrate.quad(lambda x: x*np.exp(-x)*special.erfc(x*sqrt(s)), 0, np.inf)[0]

    # auxiliary time s = y^2 with y = u/(1-u) and Gauss points in u
    g8, w8 = np.polynomial.legendre.leggauss(80)
    u = (g8+1)/2
    y, wy = u/(1-u), w8/2/(1-u)**2
    dens = np.array([density(v*v) for v in y])
    surv = np.array([survive(v*v) for v in y])
    linear = (wy*2*y*dens).sum()
    square = (wy*2*y*2*dens*surv).sum()
    assert abs(linear/(4*integral/pi)-1) < 1e-5 and abs(square-1.357794) < 2e-5
    tail = integrate.quad(lambda v: np.sqrt(1+v)*np.exp(-v/2), 0, np.inf)[0]**2/(2*pi)
    print("4. massless field, four dimensions: share = constant * b/sqrt(t)")
    print(f"   linear: {4*integral/pi:.4f} (heat flow {linear:.4f}), bound {4/pi:.4f}, "
          f"ratio {integral:.4f}")
    print(f"   square: {square:.4f}, bound {tail:.4f}, ratio {square/tail:.4f}")

    def lattice(t, n=40):
        cut = min(pi, 60./t)
        g, w = np.polynomial.legendre.leggauss(n)
        u = (g+1)/2
        p, w = cut*u**2, w/2*cut*2*u
        s = 4*np.sin(p/2)**2
        om = s[:, None, None]+s[None, :, None]+s[None, None, :]
        e = np.arccosh(1+om/2)
        norm = 8*(w[:, None, None]*w[None, :, None]*w[None, None, :]
                  * np.exp(-t*e)/np.sqrt(om*(4+om))).sum()/(2*pi)**3
        total = 0.
        for i in range(n):
            for j in range(i, n):
                o1 = s[i]+s[j]+s
                e1 = np.arccosh(1+o1/2)
                bar = (o1[:, None]+o1[None, :])/2
                val = (w[:, None]*w[None, :]*np.exp(-t/2*(e1[:, None]+e1[None, :]))
                       / np.sqrt(bar*(4+bar))).sum()
                total += (1 if i == j else 2)*w[i]*w[j]*val
        return 16*total/(2*pi)**4/norm

    values = [t*lattice(t) for t in (16, 32, 64)]
    gaps = [v-4*integral/pi for v in values]
    assert 3.5 < gaps[0]/gaps[1] < 4.5 and 3.5 < gaps[1]/gaps[2] < 4.5 and gaps[2] < 1e-3
    print("   lattice, single-site redraws, t = 16, 32, 64: "
          + ", ".join(f"{v:.4f}" for v in values))


if __name__ == "__main__":
    spin_ring()
    contact_term()
    quadratic_source("--deep" in sys.argv)
    massless()
    print("All checks pass")
