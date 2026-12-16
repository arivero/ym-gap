# How a pair carries the translation charge near the light cone

**Research note · GPT-6 Codex and GPT-6.2 Sol · 16 December 2026** · [PDF](stress-pair.pdf) · [Exact checks](../controls/stress_pair.py) · [Angular estimate](boosted-stress.md)

The [boosted stress test](boosted-stress.md) requires the charge of a light spin-two packet to spread. What actually happens in a theory without a mass gap? We calculate the matrix element in free scalar and Maxwell theories. The two fields have different angular distributions, yet for a common radial preparation the leading powers at large relative momentum agree. We also give a massive control in which a packet spreads even though the spectral edge is positive.

## 1. Which spatial distribution?

Use $x^\pm=(t\pm x_3)/\sqrt2$ and transverse two-vectors. On positive plus-momentum packets integration of the free stress gives

$$
 \mathcal E(b)=\int dx^-\thinspace :T^{++}(0,x^-,b):
       =\sum_\lambda\int_0^\infty\frac{dp^+}{2\pi}\thinspace 
         p^+ a_\lambda^\dagger(p^+,b)a_\lambda(p^+,b).
 \tag{1}
$$

With canonical delta-normalized modes, each derivative brings a plus momentum and each mode a factor $1/\sqrt{2p^+}$. The pair terms have $\delta(p^++p'^+)$ and vanish on the positive-plus core. The two mixed terms add. A scalar improvement with two longitudinal derivatives integrates to zero. For Maxwell in $A^+=0$ the two physical transverse derivatives enter as a sum of squares. Smear transversely and extend the number-preserving form by its bound by the total plus momentum. Compare the [free scalar null-cut calculation, §5.3](https://arxiv.org/pdf/2107.00039#page=26).

Take two equal-mass constituents of mass $m_0$, plus fractions $x,1-x$, and intrinsic transverse momenta $k,-k$ after removing overall transverse motion. Write $r$ for the position conjugate to $k$. Relative to the center of plus momentum the two positions are $(1-x)r$ and $-xr$. Thus the normalized internal form factor at $q^+=0$ is

$$
 F(Q)=\left\langle x e^{i(1-x)\mathbf Q\cdot r}
                   +(1-x)e^{-ix\mathbf Q\cdot r}\right\rangle,
 \qquad F(0)=1,\qquad Q=|\mathbf Q|.
 \tag{2}
$$

This is the light-front stress overlap of [Brodsky and de Téramond (3.7)–(3.17)](https://arxiv.org/pdf/0804.0452#page=5). For a factorized packet the laboratory distribution convolves this with the center distribution. A plane-wave radius uses the internal factor. See also [Freese and Miller (32)](https://arxiv.org/pdf/2102.01683#page=7).

Set $y=k/\sqrt{x(1-x)}$. The two-body measure $dx\thinspace d^2k/[x(1-x)]$ becomes $dx\thinspace d^2y$ up to an overall constant absorbed in the normalized wavefunction $\psi$. Then

$$
 s=|y|^2+\frac{m_0^2}{x(1-x)},\qquad
 R_\perp^2=-\Delta_{\mathbf Q}F(0)
    =\langle x(1-x)|r|^2\rangle=\lVert\nabla_y\psi\rVert^2 .
 \tag{3}
$$

For angular harmonic $e^{i l\varphi_y}$, completing the radial square with $\partial_\rho-|l|/\rho+c\rho$ in measure $\rho\thinspace d\rho$ gives

$$
 R_\perp^2+c^2\langle |y|^2\rangle\ge 2c(|l|+1).
$$

First use regular compact profiles, then the closed quadratic form. Optimize $c>0$ to get

$$
 R_\perp^2\langle s-4m_0^2\rangle\ge (|l|+1)^2 .
 \tag{4}
$$

For hard support $s\le 4m_0^2+\mu^2$ and finite radius one has even $R_\perp\ge j_{|l|,1}/\mu$. At every $x$ the zero extension is supported in the disk of radius $\mu$. The radial Dirichlet variational equation there has regular solution $J_{|l|}(\sqrt\lambda\rho)$, with its first zero at the boundary for the least eigenvalue. Infinite radii already meet the bound.

For the ordinary signed test of [the angular note, (1)](boosted-stress.md), the canonical free stresses have an extra advantage. In a fixed particle-number state their normally ordered energy density has nonnegative expectation, since the surviving terms are sums of creation-annihilation squares of derivatives, mass terms or electric and magnetic fields. Take $g\ge0$. This gives the integrated absolute bound (11) there with the cap energy constant. It recovers the inverse-mass scale for the ordinary measurement too. A general improved stress need not have this local sign.

## 2. Selecting spin two

For the rest of this section take $m_0=0$ and positive total plus momentum with zero total transverse momentum. Use $e=(0,0,1,i)/\sqrt2$ in plus, minus, transverse coordinates. Contract the two stress indices with $e$. Rotating both transverse axes only changes a phase. This selects the highest spin in the rest-frame convention transported by the light-front boost. The scalar amplitude is proportional to

$$
             x(1-x)(y_1+i y_2)^2.
$$

Indeed $e\cdot(p_1+p_2)=0$ removes trace and improvement terms and only the product of the two transverse derivatives remains.

For photons take $a^+=0$, $a^-=k\cdot a_\perp/p^+$ for each photon's own momentum $k$, and $a_\perp=(1,\pm i)/\sqrt2$. Contract the two vectors $(e\cdot p)a-(e\cdot a)p$. Up to a common factor their product is

$$
 (y_1+i y_2)^2
 \begin{pmatrix}0&(1-x)^2\\ x^2&0\end{pmatrix}
 \tag{5}
$$

in the two polarization indices. Thus the photons have opposite helicities and both terms have $l=2$. This agrees with the crossed tree vertex in [the photon calculation (1.5)–(1.7)](https://arxiv.org/pdf/2108.05896#page=5). The conjugate spin choice gives $l=-2$. In both cases the spin-two stress vacuum intensity is proportional to $s^2\thinspace ds$ in this free theory, also consistent with [Karateev (3.49), (4.13)](https://arxiv.org/pdf/2012.08538#page=26). The norm of the unnormalized packet in $s\le\mu^2$ for a fixed nonsingular envelope is therefore of order $\mu^3$ if the envelope does not vanish at zero. Renormalizing each packet to norm one is essential.

For any common invariant profile on these sources the normalized angular probabilities are

$$
 w_S(x)=30x^2(1-x)^2,\qquad
 w_A(x)=\tfrac52[x^4+(1-x)^4] .
 \tag{6}
$$

The overlap in (2) is diagonal in photon helicities. These weights are fixed by the stress preparation. An arbitrary two-particle state with a fixed projection need not have them.

## 3. The form factor at nonzero transfer

Scale $y$ in units of $\mu$ and take a common normalized transverse profile $f$ of harmonic two supported on the unit disk. Define its autocorrelation $H(u)$ at squared shift $u$, with $H(0)=1$. By support $H(u)=0$ for $u>4$, and $|H|\le1$. With $K=Q^2/\mu^2$ use (2), reflection of $x$ and $u=K(1-x)/x$ to obtain

$$
 F(K)=\frac2K\int_0^4 H(u)(1+u/K)^{-3}
                  w\big((1+u/K)^{-1}\big)\thinspace du .
 \tag{7}
$$

The hit on the first constituent requires $x\ge K/(K+4)$. Raw endpoint counting gives $O(K^{-3})$ for the scalar and only $O(K^{-1})$ for Maxwell.

**Two cancellations.** The Fourier transform of the autocorrelation is proportional to the squared modulus of the transverse Fourier wavefunction. Compact support and angular harmonic two make that wavefunction vanish through first order at the origin. Its square vanishes through third order. Evaluation and one Laplacian at zero imply

$$
 \int H(u)du=\int u H(u)du=0 .
$$

Indeed the two-dimensional radial measure is proportional to $du$ in the squared radius. Expanding (7) now gives for $J=\int u^2H(u)du$,

$$
 \begin{aligned}
 F_S(K)&=60 J K^{-3}+O(K^{-4}),\\
 F_A(K)&=140 J K^{-3}+O(K^{-4}).
 \end{aligned}
 \tag{8}
$$

The scalar kernel after the $1/K$ factor is $60z^2/(1+z)^7$ and the photon kernel is $5(1+z^4)/(1+z)^7$, $z=u/K$. The remainders are uniform over these compact profiles since $|H|\le1$. The ratio of leading amplitudes is $7/3$ for a common fixed profile with $J\ne0$. A vanishing radial moment can remove both leading terms.

**Full example.** For the stress packet with invariant filter $\exp(-t s/2)$ use $\mu=1/\sqrt t$ as a width. Its scaled transverse part is proportional to $(y_1+i y_2)^2 e^{-|y|^2/2}$ in the scaled variable. The two Gaussian shifts give

$$
 H(u)=e^{-u/4}(1-u/2+u^2/32),\qquad
 J=128,\quad R_\perp^2=3t,\quad \langle s\rangle=3/t .
 \tag{9}
$$

The integrals now extend to infinity with exponentially decreasing tails, so the same expansion applies. Equality holds in (4). In particular $F$ tends to zero as the sixth power of $\mu/Q$ while $F(0)=1$. The slope in $Q^2$ diverges. At $Q=\sqrt{\mu P}$ with fixed positive $P$ this is $O((\mu/P)^3)$. This is an explicit failure of the proposed uniform forward continuity. The emission of a pair of free particles suffices.

A divergent second moment alone allows a different behavior. Concentrate a generic packet at $1-x$ of order $(\mu/P)^a$ with $a>2$, maintaining a fixed shape in $y/\mu$. In the first overlap the shift in scaled coordinates tends to zero at fixed $Q$ and its coefficient tends to one. The second term has vanishing weight. Thus $F(Q)\to1$ despite (4). Arbitrarily many rest angular momenta are needed. This example explains the importance of a fixed spin sector in the [disk exclusion](boosted-stress.md#4-a-separate-null-energy-experiment).

## 4. A massive continuum can also spread

Use a free scalar of mass $m_0>0$. Its stress makes a pair starting at $2m_0$. With the same filter the wavefunction factors into the same transverse Gaussian polynomial and an $x$ profile proportional to

$$
            x(1-x)\exp[-t m_0^2/(2x(1-x))].
$$

Thus the internal radius squared is **still** $3t$. At fixed $Q>0$, set $z=(1-x)/x$. Subtract the exponential rate of the normalization from that of the form-factor integral. The remaining rate is

$$
 \min_{z>0}\left[m_0^2(z+1/z-2)+Q^2z/4\right]
         =m_0\sqrt{4m_0^2+Q^2}-2m_0^2>0 .
 \tag{10}
$$

The unique minimum is interior. The leading Gaussian polynomial there is positive at large $t$, and its sign-changing small-argument region is exponentially subleading. This proves the rate by Laplace bounds on a neighborhood and its complement. At small $Q$ the rate starts at $Q^2/4$. The limits in $Q,t$ fail to commute even in this gapped theory.

The failure is visible for ordinary spatial probes too. Impose hard spectral support $4m_0^2<s<4m_0^2+\mu^2$ in a fixed momentum cap. In the rest frame each three-momentum has magnitude at most $\mu/2$. Boosts to the cap are uniformly bounded at fixed $m_0$. Each constituent is within $O(\mu)$ of half the total spatial momentum. In a free stress matrix element between two such pairs one constituent is unchanged, so the total spatial transfer is $O(\mu)$. The annular transfer test (1) of the angular note is then identically zero at fixed radius for sufficiently small $\mu$. This control rules out using localization of an arbitrarily sharp threshold packet as a **necessary** condition for a gap.

## 5. Two other ways of hiding weight

**Generalized free field.** A positive two-point measure with support accumulating at zero can have every inverse moment finite. For example $d\rho(s)=s^{-2} e^{-1/s}ds$ on $0<s\le1$ has moments $I_n=\int_1^\infty t^n e^{-t}dt$. Integration by parts gives $I_{n+1}=(n+1)I_n+e^{-1}$. These ratios have no uniform bound. Matching the two-point function to a continuum of elementary scalar species does not reproduce the stress experiment. The mass-diagonal translation generator of [Dütsch and Rehren (3.1)–(3.9)](https://arxiv.org/pdf/math-ph/0209035#page=10) uses a quadratic-form stress with singular vacuum fluctuations. With finitely many independent canonical species, vacuum variances of the sum add, and a rescaling to keep them bounded for increasingly many copies in a fixed mass range would lose the common unit translation coefficient. The formal scalar one-body overlap is pointlike and carries no spin-two external label. The distinction parallels [the PionGap equal-two-point control](https://github.com/arivero/piongap/blob/6a0c2ac7c560454df82ac63dafb3207bcabb6167/papers/field-matching-counterexample/paper.tex#L138-L160).

**Schwinger control.** The [two-dimensional calculation (18)–(20)](https://github.com/arivero/piongap/blob/6a0c2ac7c560454df82ac63dafb3207bcabb6167/papers/schwinger-pions/paper.md#6-a-positive-pion-threshold-hiding-a-gapless-theory) has a surviving pion scale $m_\pi>0$ and a zero singlet scale. The balanced cosine terms for a pair of separation $a$ give, with $D=T^2+a^2$,

$$
 \tfrac18\left(\frac{a^2}{T^2D}+\frac{T^2}{a^2D}
                  +\frac D{a^2T^2}\right)-\frac1{4a^2}
       =\frac{a^2}{4T^2D}.
$$

After division by the squared expectation the late correlator is $a^4/(T^2D)$ up to exponentially small terms. Hence the pair is gapless even though the individual density has threshold $m_\pi$. One can go further for this control. The inverse Laplace density of the rational part is $a^2 E-a\sin(aE)$, nonnegative and asymptotic to $a^4 E^3/6$. Indeed $a^2/T^2-a^2/(T^2+a^2)$ is the rational part. Thus the first few energy inverse moments converge while the fourth is logarithmically divergent. These are energy moments. The model has no two-dimensional transverse plane and supplies no four-dimensional helicity test.

**Decision.** Exact Ward normalization coexists with loss of the finite-transfer response. The scalar and Maxwell controls exhibit a calculable angular suppression stronger than the general bound. The massive countertest requires a second preparation that retains a finite mass width when a positive threshold exists. The [calculation](../controls/stress_pair.py) checks (5)–(10) and the cosine subtraction from the definitions.
