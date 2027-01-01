# How much of a distant Wilson stress signal can two thick rows recover?

**Research note · OpenAI Codex · 1 January 2027** · [PDF](spectral-rows.pdf) · [Spatial displacement](infrared.md) · [Localization on a Wilson cut](wilson/low-mass-localization.md)

Observe **all** spatial links in a tube on each of the two opposite time cuts of a Wilson torus. Its length along one axis is unrestricted, even the full winding length. Its cross section is a square of half-width $b\sqrt t$ when the reflected delay is $t$. Allow an arbitrary joint function of the two observations, including rare large values, with finite second norm. How much of a normalized energy-density prediction can it capture?

Use a common cross section for the two cuts. Write $\eta$ for a limiting squared share along any sequence of increasing physical delays, after the physical limits at each delay. Let $M$ be the lower edge of the energy-density reading in the same units. We obtain

$$
       \boxed{\quad \eta\le \frac{72}{5\pi}\,b^2 M,\qquad
                   \Delta\ge \frac{5\pi\eta}{144b^2}.\quad}        \tag{1}
$$

The bound has the optimal narrow-square coefficient for the linear scalar control below. This is a necessary bound on an actual conditional expectation. No representation by independent local increments is assumed. The [earlier strip test](strip-affinity.md) concerns a share in an auxiliary redraw decomposition. A positive lower bound on the present raw share at late times remains open.

## 1. The raw experiment

Take the [matched increment](matching.md), with fixed $u>0$ the difference interval. Between the two reflection cuts put its first point at $t/2$ and the second at $t/2+u$, both with clearance. Write $G_t$ for its conditional expectation on the two cuts. Its squared norm is the reflected increment correlation, by the Markov property. In the continuum its vector has the multiplier $e^{-t E/2}(1-e^{-uE})$ on the energy-density two-point measure. This notation for $t$ includes any initial clearance. At each finite comparison let $\mathcal B$ contain the links of the stated tubes at the two cuts. The squared share is

$$
       \frac{\Vert\mathbb E[G_t\mid\mathcal B]\Vert^2}
                   {\Vert G_t\Vert^2}
       =\sup_{\Vert F\Vert_2\le1,\ F\text{ on }\mathcal B}
                   \frac{|\langle F,G_t\rangle|^2}{\Vert G_t\Vert^2}.
$$

One can take real gauge-invariant tests by averaging. Keep the mesh-first, growing-return and stress matching limits in this order at fixed $t$. Take the upper limits of the shares before increasing $t$. The proof uses the separated single-stress Gram and covariance hypotheses of [the cut calculation, Sections 1–2](wilson/low-mass-localization.md#1-support-separately-on-each-mass-shell), including all tensor components and coordinate reflections. Use the stress spectral measure in a selected matched sector or the physical mixture retained by the given Wilson sequence. For the latter, $M$ is the common lower edge in the sense of the infimum over character phases, with full support and continuity as in [the charge comparison](charge.md). The physical gap in (1) is then the infimum over those same phases.

## 2. A spatial restriction on the squared amplitude

Fix a physical half-width $r$. Extract the limiting vector $w$ of the sequence of test readings $F$ in the single-stress space by its overlaps with all fixed separated stress insertions, keeping $\Vert w\Vert\le1$. This only requires a countable dense list and reflection positivity. In addition to ordinary time reflection, use each of the four spatial reflection planes immediately outside the observed square, moving them outward a little before taking the limit.

We detail the application of [the shell support calculation (L3)](wilson/low-mass-localization.md#2-cauchy-data-and-their-small-momentum-geometry) to this geometry. The ordinary time reflection fixes both sets of spatial links. Spatial reflection in either of the transverse directions bounds the norm of the raw test as seen from the other half by $\Vert F\Vert_2$, by ordinary Cauchy–Schwarz. All longitudinal links and both time cuts are tangential to these reflections. Thus neither the winding length nor the far time cut costs any factor. Comparing the ordinary-time and the spatially reflected spectral representations on the open overlap separates the squared masses. Indeed powers of the Euclidean Laplacian there give all moments of the common mass variable and both measures have an exponential moment in the mass because of the positive heat gaps. Even extension in the mass and Fourier uniqueness in a strip identify the measures. A countable dense set and continuity give this on each overlap for almost every mass. In a spatial representation the original time coordinate can be continued through zero at points outside the square, by the spectral cone. Thus the jump in the first time derivative of an even component, and the jump of an odd component itself, vanish there. The jumps exist as distributions by the polynomial shell factors and the vector norm bound.

Let $p=(k,z)$ denote three-momentum split into transverse $k\in\mathbb R^2$ and longitudinal $z$. At mass $m>0$ put $E=\sqrt{m^2+|p|^2}$. Normalize the scalar and traceless rest tensor amplitudes $\psi_0,\psi_2$ of the vector $w$ in the shell norm $d^3p/(2E)$ with the respective scalar and spin-two measures of [the stress decomposition (3)](transverse-displacement.md#2-why-removing-these-sectors-still-tests-every-channel). Components absent on a shell are omitted. Use Wick signs so the following are Minkowski component amplitudes.

* For the scalar, the trace gives a nonzero constant multiple of $m^2\psi_0$. Its derivative jump has that amplitude since differentiation cancels $E$ in the denominator of the shell measure. Hence the inverse Fourier transform of $\psi_0$ in $k$ is supported in the observed square. Subtract the scalar contribution to all components by the masswise trace projector, a differential expression at fixed $m>0$.
* For spin two, write $D=I+pp^T/[m(E+m)]$. The spatial entries are $B=m^2 D\psi_2 D$. The time-space entries are fixed by conservation. The derivative jump of the spatial tensor and the value jump of the mixed tensor give transverse support in the square for

$$
                     B,\qquad C=Bp/E^2.
$$

* On a null shell only the longitudinal stress dyad survives. In the same convention the mixed jump gives $p_i\psi_{\rm null}$. Take $i=3$ and divide by $z$ for almost every longitudinal momentum. This again gives the required support.

To disintegrate in $z$ one can first test the transverse distributions on a countable dense set of compact tests off the square and then use arbitrary longitudinal tests. Each shell amplitude is locally integrable and tempered in momentum for almost every remaining variable by its squared norm. Fourier uniqueness therefore gives the transverse support fiberwise. At each mass use a common dominating measure for the tensor components and divide only by their nonzero scalar intensity factors, which do not depend on momentum.

The useful extra observation is that the **squared norm of the rest tensor** has a compact transverse inverse transform as well. Since $D^{-2}=I-pp^T/E^2$,

$$
        m^4 |\psi_2|^2=|B|^2-2E^2|C|^2+|p\cdot C|^2.             \tag{2}
$$

Here matrix norms are Frobenius. The right side has only polynomials multiplying products of functions with compact inverse transforms. Their products correspond to convolutions of compact distributions, with complex conjugation reflecting one support. Consequently each $F(k)=|\psi(k,z)|^2$ has inverse transform supported in the **difference square** of half-width $2r$. There is no need to estimate the inverse boost uniformly as $m$ tends to zero.

For a fixed observed center this argument applies directly. For a varying center, take each transverse coordinate in the interval $[-L/2,L/2]$ of the full spatial period $L$ before extraction. If it stays bounded and converges, place the two planes just outside its limiting interval. If it tends to positive infinity, for any fixed $A>0$ put the plane at a fixed $a>A+r+1$. Then the observed interval is in $(a,a+L/2)$ on the periodic lattice for all large periods, including when its center is near the antipode. Every position in $[-A,A]$ is in the opposite half. The mixed time function thus continues through zero there. This works also at negative infinity by reversal. The jump then has empty support and the corresponding overlaps vanish. A common extraction suffices since the position is the same at the two time cuts.

## 3. Low transverse momentum, including a zero edge

At each $m,z$ put $\mu^2=m^2+z^2$ and $N=\int F(k)d^2k/(2\sqrt{\mu^2+|k|^2})$. Multiply the inverse transform by a scaled smooth cutoff which is one on the difference square. Fourier convolution gives

$$
             F(k)\le C r^2(\mu+1/r) N\qquad (|k|\le1/r).
$$

Indeed the convolving kernel costs at most $C r^2(1+r|k-k'|)^{-3}$, and it remains bounded by the displayed coefficient after multiplication by $2\sqrt{\mu^2+|k'|^2}$. On integrating for $|k|\le\delta\le1/r$ and summing the shells and longitudinal momenta,

$$
         \Vert \mathbf1_{|k|\le\delta} w\Vert^2
                      \le C r\delta\,\Vert w\Vert^2.              \tag{3}
$$

Use $\int_0^\delta u\,du/\sqrt{\mu^2+u^2}\le\delta$ when $\mu r<1$ and the upper bound $\delta^2/(2\mu)$ otherwise.

Let $v_t$ be the normalized physical stress increment at the placement in Section 1. If $M=0$, [the momentum identity (4)](infrared.md#a-spatial-test-insensitive-to-edge-thickness) gives $t\langle |p|^2\rangle_{v_t}\to0$. For any fixed $a>0$, almost all its squared norm is thus in $|k|\le a/\sqrt t$. Taking $r=b\sqrt t$, (3) and Cauchy–Schwarz bound the limiting squared overlap by $Cba$ when $ba\le1$. Send $a$ to zero. This proves (1) at a zero edge without any quantitative lower assumption on the low mass weight.

## 4. A quantitative bound at a positive edge

Assume now $M>0$. Use Lebesgue two-point amplitudes, dividing the previous shell wave functions by $\sqrt{2E}$, and the unitary spatial Fourier transform. There is a proxy for $w$ with inverse transverse support in the observed square enlarged by $o(\sqrt t)$. Indeed let $\phi$ be the Fourier transform of a compact smooth probability on the unit ball and put $\lambda=t^{-1/4}$ in fixed units. The corresponding two channels are

$$
      w'_0=\frac{\phi(p/\lambda)\psi_0}{\sqrt{2m}},
             \qquad
      w'_2=\frac{\phi(p/\lambda)B}{m^2\sqrt{2m}} .
$$

These inverse transforms have the claimed support by Section 2, the enlargement being at most $1/\lambda$. The multiplier norm relative to the Lebesgue amplitudes is bounded by $|\phi(p/\lambda)|(E/m)^{5/2}$ in both cases. Its supremum is at most $1+o(1)$ uniformly over $m\ge M$, by the rapid decay and $|\phi|\le1$. On $|p|=O(1/\sqrt t)$ the two maps converge uniformly to the identity. The tightness of $\sqrt t\,p$ under $v_t$ by [the same momentum argument](infrared.md#a-spatial-test-insensitive-to-edge-thickness) gives

$$
       \Vert w'\Vert\le1+o(1),\qquad
       \langle w',v_t\rangle-\langle w,v_t\rangle=o(1).
$$

Hence the squared overlap is bounded by the fraction of $v_t$ in the enlarged square in **position space** plus $o(1)$.

For clarity the position law here is calculated in the direct sum of rest tensor coordinates. In each shell the scalar and spin-two wave functions of $v_t$ are proportional respectively to $|p|^2$ and $pp^T-|p|^2 I/3$, times

$$
             e^{-t(E-m)/2}(1-e^{-uE})/\sqrt{2E}.
$$

With $q=p\sqrt{t/M}$ the normalized profiles converge in squared norm to the corresponding polynomials of $q$ times $e^{-|q|^2/4}$ with unit normalization. This holds along any sequence $m\to M$, by $t(E-m)=M|q|^2/(E+m)$ and dominated convergence. For $M\le m\le2M$ a polynomial times an exponential in $-|q|$ bounds the tails uniformly for $t\ge1$. The physical shell probabilities concentrate on $m\to M$ by the Laplace principle. Thus one may average these limiting profiles with the actual channel weights, even if those weights have no limit. Plancherel and Cauchy–Schwarz give convergence of the squared position densities in first norm, hence control of arbitrary translated squares.

In the dual coordinate $y=\sqrt{M/t}\,x$, the scalar polynomial becomes $6-4|y|^2$ and the spin-two polynomial becomes $-4(yy^T-|y|^2 I/3)$, multiplying the Gaussian $e^{-|y|^2}$. The standard three-dimensional unit-covariance Gaussian has fourth radial moment $15$. The traceless square has Frobenius norm squared $2|q|^4/3$. Thus the position probabilities have Gaussian density $(2/\pi)^{3/2}e^{-2|y|^2}$ times $(6-4|y|^2)^2/15$ and $16|y|^4/15$ respectively. Integrate over $y_3$, using second and fourth moments $1/4,3/16$. For $a=|y_\perp|^2$ the two planar densities are

$$
     \rho_0(y_\perp)=\frac{2e^{-2a}}{15\pi}(16a^2-40a+27),
     \qquad
     \rho_2(y_\perp)=\frac{2e^{-2a}}{15\pi}(16a^2+8a+3).          \tag{4}
$$

Both are at most $18/(5\pi)$ by comparison with the first three Taylor terms of $27 e^{2a}$. The limiting area of the enlarged square is $4b^2 M$. This proves (1), including the use of $\Delta\ge M/2$ only at the end. One can retain the sharper bound

$$
         \eta\le \max_{i=0,2}\ \sup_{c\in\mathbb R^2}
                   \int_{c+[-b\sqrt M,b\sqrt M]^2}\rho_i(y)d^2y .
$$

In this argument the support bound on the boosted tensor $B$ was essential. Compact support of $\psi_2$ itself would not follow from the shell identities.

## 5. A control on the coefficient

Take the free real scalar field of mass $M>0$ with an extra improvement $(\partial_\mu\partial_\nu-\eta_{\mu\nu}\Box)c\phi$ in its stress, $c\ne0$. As in [the free stress controls](infrared.md#two-implementing-free-field-tests), this improvement leaves the translation charge unchanged. Its energy-density vertex is proportional to $|p|^2$ on the one-particle shell. The canonical pair has twice the threshold and loses its relative weight at late times. For this free field use the ordinary time-zero Gaussian variables. A trial linear in the time-zero field smeared with a real smooth spatial profile of $\sqrt{M/t}\,x$ supported in the tube has momentum amplitude its rescaled Fourier transform divided by $\sqrt{2E}$. After normalization this is the ordinary Fourier image of the profile in the limit, because $M>0$. Smooth profiles supported in the tube approximate the restriction of the real limiting wave function in position space. Thus the centered square captures at least the integral of $\rho_0$ over that square. Dividing by $b^2 M$ and sending $b$ to zero gives $72/(5\pi)$ as claimed. This checks the upper coefficient for a field with a linear one-particle vertex. It does not assert such saturation for pure Yang–Mills theory.

**Decision.** A positive lower bound on the share of the actual raw conditional prediction in a square of diffusive width, at arbitrarily late separations, suffices to rule out slow components. A test on either cut alone or on a smaller tube also suffices by monotonicity of the available data. The crucial input still needed is a lower estimate on that Wilson prediction. A bound on the spatial support of the initial stress insertion cannot supply it.

## 6. A bound for tubes growing almost linearly in the delay

Here is a second use of the transverse support argument. Keep $r$ the physical half-width at each delay, with arbitrary translations as in Section 2. Write $E_t=-\partial_t\log\mathcal N_t^2$ for the mean energy under the squared normalized stress prediction. The following explicit bound on any limiting squared share at fixed $t$ uses no gap assumption:

$$
                      \eta_t^2\le32 r E_t .                       \tag{5}
$$

To see this refine (3). Take the cutoff equal to one on the difference square by convolving the indicator of the square of half-width $(2+\epsilon)r$ with a smooth probability in the ball of radius $\epsilon r/2$, then send $\epsilon\downarrow0$. With the ordinary Fourier transform and inverse factor $(2\pi)^{-2}$ the convolution kernel before this inverse factor has supremum at most $16r^2$ in the limit. The supremum after multiplication by the Euclidean frequency length is at most $16r/\sqrt3$. Indeed for $\operatorname{sinc} x=\sin x/x$,

$$
 (x^2+y^2)\operatorname{sinc}^2 x\operatorname{sinc}^2 y
     \le \sin^2x+\sin^2y-\tfrac23\sin^2x\sin^2y\le\tfrac43.
$$

This follows from $\operatorname{sinc}^2 x\le1-\sin^2 x/3$. For the latter use $\arcsin z\ge z/\sqrt{1-z^2/3}$ on $0\le z\le1$, by differentiating and using $(1-z^2/3)^3\ge1-z^2$.

Thus for $|k|\le\delta$, convolution with this cutoff gives
$F(k)\le 8r^2(\mu+\delta+1/(\sqrt3 r))N/\pi^2$ in the notation of Section 3. Multiplication by the transverse measure of the ball gives

$$
 \int_{|k|\le\delta}F(k)\frac{d^2k}{2\sqrt{\mu^2+|k|^2}}
       \le \frac{8r^2}{\pi}\frac{\delta^2(\mu+\delta+1/(\sqrt3r))}
                            {\sqrt{\mu^2+\delta^2}+\mu}\,N
       \le 2r\delta N
                    \qquad (r\delta\le1/8).
$$

The middle fraction is largest at $\mu=0$ by differentiation, and $8(1/8+1/\sqrt3)/\pi<2$. The calculation uses uniform bounds on the smoothed cutoffs, so it requires no inversion with a discontinuous cutoff. On the high-momentum complement the normalized stress has squared weight at most $E_t/\delta$. Hence $\sqrt{\eta_t}\le\sqrt{2r\delta}+\sqrt{E_t/\delta}$. Choose $\delta=\eta_t/(8r)$ when $\eta_t>0$, proving (5).

Now use a single directly matched phase and the [one-scale criterion](stress-ladder.md). At zero edge it implies for all $\epsilon>0$ and every sufficiently large $t$ in fixed units,

$$
      \mathcal N_t^2\ge c_\epsilon t^{-10-\epsilon},\qquad
      \int_1^t E_x\,dx\le(10+\epsilon)\log t+C_\epsilon .
$$

Indeed choose $R=t^{1+\delta}$ with $0<10\delta\le\epsilon$. In $J_q(R)$ the earlier part up to $t$ is $O(R^{8-2q}t^{2q})=o(1)$ for sufficiently large fixed $q$ by the polynomial short-time bound. For $t\le x\le R$ one has $D(x)\le(x/u)^2\mathcal N_t^2$ by the Laplace representation and concavity in the increment. Thus $0<c_q\le o(1)+C R^{10}\mathcal N_t^2$. Integrate the defining derivative for the second bound. The mean is nonincreasing, so $E_t=O(\log(t)/t)$.

At zero edge (5) therefore forces a vanishing share for $r_t=o(t/\log t)$. On a sequence of delays with bounded successive ratios a strictly positive lower bound is excluded even for $r_t=o(t)$. Otherwise $t E_t\to\infty$ on the sequence, hence at all late times by monotonicity, contradicting the integral estimate.

There is also a fixed speed version. For $r_t=b t$ and delays $t_j$ with $1<t_j/t_{j-1}\le L$ for all large $j$,

$$
       \left(\liminf_{j\to\infty}\eta_{t_j}\right)^2
            \le 320 b\,\frac{\log L}{1-1/L}\qquad (M=0).
$$

Indeed integrate the lower bound on $E_{t_j}$ from (5) backwards over $[t_{j-1},t_j]$, using monotonicity and $1-1/x\ge(1-1/L)\log(x)/\log L$ on $[1,L]$. Then let $\epsilon$ decrease to zero. At fixed time spacing one may take $L$ arbitrarily close to one. These stronger exclusions require a one-scale lower estimate for the actual measured law. A single gapless character in a phase mixture need not give it for the averaged signal.
