"""Checks for the shifted-solve bound on slow source overlap (issue 18).

A synthetic spectrum tests the arithmetic and the limits of the certificate.
The Wilson part uses compact U(1) on a periodic ladder of two plaquettes,
where link diffusion acts on functions of the two plaquette angles and can
be diagonalized for comparison. Trial vectors are Wilson words. This is a
finite identity test at fixed coupling, with no matched four-dimensional
observable and no statistical sampling.
"""
from math import exp, log, sqrt

import numpy as np


def synthetic():
    c = s = 1.
    rng = np.random.default_rng(18)
    fast = rng.uniform(2*c, 40*c, 400)
    weight = rng.uniform(0, 1, 400)
    weight /= weight.sum()

    def bound(steps, rates, mass):
        return ((s+c)/s)**(2*steps)*(mass*(s/(s+rates))**(2*steps)).sum()

    for steps in (1, 4, 12, 30):
        assert bound(steps, fast, weight) <= (4/9)**steps*(1+1e-12)
    worst = bound(12, np.array([2*c]), np.array([1.]))
    assert abs(worst-(4/9)**12) < 1e-18 and abs(worst/5.94e-5-1) < 1e-3
    # Slow overlap eps^2 at c/2: the bound first falls, then grows without limit.
    for eps2 in (1e-4, 1e-8, 1e-12):
        rates = np.append(fast, c/2)
        mass = np.append(weight*(1-eps2), eps2)
        values = np.array([bound(m, rates, mass) for m in range(1, 200)])
        best = int(values.argmin())+1
        assert values.min() >= eps2 and values[-1] > 1e6*values.min()
        # With every fast rate at 2c the minimum scales as eps2^(log(3/2)/log 2).
        model = np.array([(4/9)**m*(1-eps2)+eps2*(16/9)**m for m in range(1, 200)])
        power = log(model.min())/log(eps2)
        print(f"slow weight {eps2:.0e}: best step {best}, certified {values.min():.3e}; "
              f"two-level model {model.min():.3e} = weight^{power:.3f}")
    assert abs(power-log(1.5)/log(2)) < .03
    # Two-sided comparison with a wider window c' > c at fixed step number.
    wide = 1.7*c
    rates = rng.uniform(0, 30, 2000)
    mass = rng.uniform(0, 1, 2000)**6
    mass /= mass.sum()
    for steps in (1, 5, 20):
        value = bound(steps, rates, mass)
        assert mass[rates < c].sum() <= value
        assert value <= (((s+c)/s)**(2*steps)*mass[rates < wide].sum()
                         + ((s+c)/(s+wide))**(2*steps))
    # Inexact solves on a dense symmetric matrix: telescoping residuals.
    size = 60
    basis = np.linalg.qr(rng.normal(size=(size, size)))[0]
    levels = rng.uniform(0, 12, size)
    b = (basis*levels)@basis.T
    source = rng.normal(size=size)
    source /= np.linalg.norm(source)
    solve = np.linalg.inv(np.eye(size)+b/s)
    exact, trial, budget, dual = source, source, 0., 0.
    for steps in range(1, 9):
        exact = solve@exact
        new = solve@trial+1e-3*rng.normal(size=size)
        residual = trial-(np.eye(size)+b/s)@new
        budget += np.linalg.norm(residual)
        dual += np.sqrt(residual@solve@residual)
        trial = new
        gap = np.linalg.norm(exact-trial)
        assert gap <= dual+1e-12 <= budget+2e-12
        slow = ((basis.T@source)[levels < c]**2).sum()
        assert slow <= ((s+c)/s)**(2*steps)*(np.linalg.norm(trial)+dual)**2
    print("synthetic spectrum, two-sided window comparison and residual telescoping pass")


def ladder(beta, points=41):
    """Link diffusion on the two plaquette angles, in the symmetric picture."""
    angle = 2*np.pi*np.arange(points)/points
    freq = np.fft.fftfreq(points, 1/points)
    derivative = np.fft.ifft(1j*freq[:, None]*np.fft.fft(np.eye(points), axis=0),
                             axis=0).real
    one = derivative+np.diag(beta*np.sin(angle)/2)
    eye = np.eye(points)
    # Two outer links per plaquette and two shared rungs: the form [[4,-2],[-2,4]].
    square, cross = one.T@one, np.kron(one.T, one)
    generator = (4*np.kron(square, eye)+4*np.kron(eye, square)-2*cross-2*cross.T)/beta
    density = np.exp(beta*(np.cos(angle)[:, None]+np.cos(angle)[None, :])/2).ravel()
    ground = density/np.linalg.norm(density)
    assert np.linalg.norm(generator@ground) < 1e-8
    first, second = np.meshgrid(angle, angle, indexing="ij")
    source = ground*(np.cos(first)-np.cos(second)).ravel()
    return generator, ground, first.ravel(), second.ravel(), source/np.linalg.norm(source)


def sector(generator, source, points):
    """Rates and weights of the source: charge-even functions odd under the swap."""
    index = np.arange(points*points).reshape(points, points)
    i, j = np.divmod(np.arange(points*points), points)
    orbit = np.stack([index[i, j], index[-i % points, -j % points],
                      index[j, i], index[-j % points, -i % points]])
    sign = np.array([1., 1., -1., -1.])
    keep = (orbit[0] == orbit.min(axis=0)) & (orbit[0] != orbit[2]) & (orbit[0] != orbit[3])
    orbit = orbit[:, keep]
    # Every remaining orbit has four distinct points, so each vector has norm two.
    assert np.all(orbit[0] != orbit[1])
    reduced = sum(sign[a]*sign[b]*generator[np.ix_(orbit[a], orbit[b])]
                  for a in range(4) for b in range(4))/4
    vector = (sign[:, None]*source[orbit]).sum(axis=0)/2
    assert abs(vector@vector-1) < 1e-10
    rates, modes = np.linalg.eigh(reduced)
    return rates, (modes.T@vector)**2


def words(ground, first, second, degree, odd_only=False):
    """Wilson words cos(n0 t0 + n1 t1) with windings at most the degree."""
    columns = []
    for n0 in range(0, degree+1):
        for n1 in range(-degree, degree+1):
            if n0 == 0 and n1 <= 0:
                continue
            word = np.cos(n0*first+n1*second)
            if odd_only:
                word = word-np.cos(n0*second+n1*first)
                if abs(n1) > n0 or abs(n1) == n0:
                    continue
            columns.append(ground*word)
    return np.array(columns).T


def certificate(generator, source, trial, c, s, steps):
    """Residual-minimizing trial solves and the resulting upper bounds."""
    image = trial+generator@trial/s
    frame, triangle = np.linalg.qr(image)
    current, budget, bounds = source, 0., []
    for step in range(1, steps+1):
        part = frame.T@current
        budget += np.linalg.norm(current-frame@part)
        current = trial@np.linalg.solve(triangle, part)
        bounds.append(((s+c)/s)**(2*step)*(np.linalg.norm(current)+budget)**2)
    return np.array(bounds)


def wilson_words():
    # The lowest rate seen by the time difference is carried by a flipped plaquette.
    saddle = 2*sqrt(3)
    print("  beta  lowest rate   its weight   weight*exp(2 beta)  main rate  its weight")
    record = {}
    for beta, points in ((1., 41), (4., 41), (8., 41), (12., 51), (16., 61)):
        generator, ground, first, second, source = ladder(beta, points)
        rates, weight = sector(generator, source, points)
        seen = np.flatnonzero(weight > 1e-13)
        low, main = seen[0], weight.argmax()
        record[beta] = rates[low], weight[low]
        print(f"  {beta:4.1f}   {rates[low]:8.5f}    {weight[low]:.3e}       {weight[low]*exp(2*beta):8.4f}"
              f"       {rates[main]:8.5f}   {weight[main]:.5f}")
        assert rates[low] > 2.9 and abs(weight.sum()-1) < 1e-10
    assert abs(record[16.][0]-saddle) < 2.2/16 and abs(record[12.][0]-saddle) < 2.2/12
    for small, large in ((8., 12.), (12., 16.)):
        ratio = record[large][1]/record[small][1]
        assert exp(-8) < ratio < exp(-8)*(large/small)**5
    print(f"  flipped-plaquette level 2 sqrt(3) = {saddle:.5f}; perturbative level 8")

    c = 2.
    print("  beta  shift  exact solves   words of degree 2, 4, 6, 8 (least certified value)")
    for beta in (1., 8.):
        generator, ground, first, second, source = ladder(beta)
        rates, weight = sector(generator, source, 41)
        assert weight[rates < c].sum() < 1e-12
        for s, steps in ((c, 16), (8*c, 60)):
            exact = ((s+c)/(s+rates))**(2*np.arange(1, steps+1)[:, None])@weight
            best = []
            for degree in (2, 4, 6, 8):
                trial = words(ground, first, second, degree)
                bounds = certificate(generator, source, trial, c, s, steps)
                assert np.all(bounds >= exact*(1-1e-9)-1e-13)
                if degree <= 4:
                    # Time differences of words give the same optimum as all words.
                    odd = certificate(generator, source, words(
                        ground, first, second, degree, True), c, s, steps)
                    np.testing.assert_allclose(odd, bounds, rtol=1e-6, atol=1e-13)
                best.append(bounds.min())
            assert all(x >= y for x, y in zip(best, best[1:]))
            print(f"  {beta:4.1f}  {s:5.1f}   {exact[-1]:9.3e}     "
                  + "  ".join(f"{x:.2e}" for x in best))
        assert best[-1] < 2e-3

    # A threshold above the flipped-plaquette level: no step number helps.
    c = s = 4.
    generator, ground, first, second, source = ladder(8.)
    rates, weight = sector(generator, source, 41)
    slow = weight[rates < c].sum()
    exact = ((s+c)/(s+rates))**(2*np.arange(1, 61)[:, None])@weight
    bounds = certificate(generator, source, words(ground, first, second, 8), c, s, 60)
    assert 1e-3 < slow < 2e-3 and exact.min() >= slow and exact[-1] > 100*slow
    assert bounds.min() >= exact.min()
    print(f"threshold 4 at beta 8: slow weight {slow:.3e}, least value with exact "
          f"solves {exact.min():.3e}, with words of degree 8 {bounds.min():.3e}")

    # Energy-dual residual: the dual norm is a minimum over trial fluxes.
    rng = np.random.default_rng(81)
    beta, points, s = 8., 41, 2.
    size = points*points
    angle = 2*np.pi*np.arange(points)/points
    freq = np.fft.fftfreq(points, 1/points)
    one = (np.fft.ifft(1j*freq[:, None]*np.fft.fft(np.eye(points), axis=0), axis=0).real
           + np.diag(beta*np.sin(angle)/2))
    q = [np.kron(one, np.eye(points)), np.kron(np.eye(points), one)]
    gradient = [(q[0], 2.), (q[1], 2.), (q[0]-q[1], 2.)]
    assembled = sum(m*d.T@d for d, m in gradient)/beta
    np.testing.assert_allclose(assembled, generator, atol=1e-9)
    residual = ground*(np.cos(2*first-second)-np.cos(2*second-first))
    potential = np.linalg.solve(generator+s*np.eye(size), residual)
    dual = s*residual@potential
    assert dual <= residual@residual
    for attempt in range(4):
        flux = [d@potential/sqrt(beta)+(attempt > 0)*.05*rng.normal(size=size)
                for d, m in gradient]
        divergence = sum(m*d.T@f for (d, m), f in zip(gradient, flux))/sqrt(beta)
        upper = (np.linalg.norm(residual-divergence)**2
                 + s*sum(m*f@f for (d, m), f in zip(gradient, flux)))
        assert upper >= dual*(1-1e-10)
        assert attempt > 0 or abs(upper/dual-1) < 1e-9
    print("Wilson words on the two-plaquette ladder and the flux bound pass")


if __name__ == "__main__":
    synthetic()
    wilson_words()
