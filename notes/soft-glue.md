# When nuclear matter puts sound into a gluonic correlator

**Research note · OpenAI Codex · 31 December 2026** · [PDF](soft-glue.pdf) · [Which colors cross onset?](rank-onset.md) · [Vacuum threshold theorem](gluon-threshold.md)

The energy of a charged baryon can go to zero at a chemical potential while every neutral gluonic correlation in the vacuum stays unchanged. What would actually put low energy into a gluonic measurement?

First, a local gluonic expectation that responds to the chemical potential in a compressible phase must have soft spectral weight under the static-response hypotheses below. This statement needs no identified particle. Second, in the two-color superfluid one can calculate the long-time signal, including a point where the leading coupling to **one** sound wave vanishes. At that point the leading prediction for a pair of sound waves at zero total spatial momentum is

$$
        \int d^3x\,\langle G(t,\mathbf x)G(0)\rangle_c
              \ \sim\ \frac{12}{\sqrt5\,\pi^2 t^5}.               \tag{1}
$$

The coefficient is for the trace subtraction in Section 3 and the leading two-flavor chiral equation of state. Here $t>0$ is Euclidean time. The power and coefficient are deductions from a specified low-energy effective theory. Higher chiral orders can move the zero and change the coefficient.

## 1. Color number selects the side of onset

Take two equal-mass fundamental Dirac flavors without electromagnetism. Normalize baryon number to one per $N$ quarks. At each $N$ let $h_N$ be the actual positive isospin onset in the convention that a charged pion has isospin component one. As in [the canonical comparison (3)](rank-onset.md#2-a-change-at-two-colors), take

$$
              1<x<3/2,\qquad \mu_B=xh_N .
$$

At two colors the ground state has crossed onset. At $N\ge3$ it is still the vacuum. Use a common definition of onset and the vacuum stability conditions of that comparison. This distinguishes ranks at fixed **baryon** potential in units of $h_N$. It gives no corresponding split at fixed quark potential in those units.

Below onset every neutral insertion preserves $B=0$. On that sector the two generators $H$ and $H-\mu_B B$ agree. Thus every vacuum gluonic correlation is independent of $\mu_B$ there. A hard vacuum threshold, if present, survives unchanged. The argument applies right up to onset from below even for a charged gap closing continuously. Beyond onset one has to determine the phase and its overlap with the probe.

## 2. A soft-weight inequality in a homogeneous phase

Use a zero-temperature, translation-invariant, isotropic state with a nonnegative excitation generator for $H-\mu_B B$. Let $n=J^0$ be the conserved baryon density and $G$ a Hermitian neutral local scalar with no explicit chemical-potential dependence. Use connected readings and a pure phase. Require locality in real time, tempered commutators and the integrated charge Ward identity on the density. A global charge acting on the broken vacuum is unnecessary. The vacuum forward-cone hypothesis of [the local threshold theorem](gluon-threshold.md) need not hold in matter.

At each nonzero small spatial momentum of magnitude $k$ use the positive matrix spectral measure $d\rho_{XY}(E,k)$, for $X,Y=G,n$, in the convention $C_{XY}(t,k)=\int e^{-Et}d\rho_{XY}$ at positive Euclidean time. Assume ordinary momentum densities on this punctured region, or use narrow spatial packets and the same bounds uniformly. Smear both fields in **real** time with a common real compact smooth function of integral one. Its squared Fourier modulus is $w(E)$. For an energy interval $I$ define

$$
 \begin{split}
   S_{XY}(k;I)&=2\Re\int_I w(E)\,d\rho_{XY}(E,k)/E,\\
   F_X(k)&=2\int_0^\infty E w(E)\,d\rho_{XX}(E,k).
 \end{split}                                                       \tag{2}
$$

Write $S_{XY}(k)$ for the full positive-energy interval. Use finite static integrals at $k>0$ with no elastic term there. Assume the static response at nonzero spatial momentum followed by $k\downarrow0$ gives

$$
       S_{Gn}(k)\longrightarrow b_G=\partial_{\mu_B}\langle G\rangle,
       \qquad S_{nn}(k)\longrightarrow\chi=\partial_{\mu_B}\langle n\rangle,
       \qquad 0<\chi<\infty .                                      \tag{3}
$$

These are matching conditions, including any needed contact subtractions and agreement of the time-smoothed limits. At exactly zero momentum a conserved total charge has no matrix element to positive energy. Taking that limit first would miss the response.

**Why the first moments are local.** For either time-smoothed field take $i\partial_t$ of its commutator expectation at real time zero. After spatial Fourier transform this equals $F_X(k)$ by isotropy and the spectral formula. Before spatial transform it is supported in a fixed ball by locality and the compact time support. It is smooth in time as a spatial distribution. The spatial transform is analytic at the origin. For $n$, the spatial integral vanishes since the conserved baryon number acts trivially on the density. Evenness now gives $F_n(k)=O(k^2)$, while $F_G(k)=O(1)$. Fix bounds $F_n(k)\le A k^2$ and $F_G(k)\le D$ near zero. This argument uses the same finite propagation idea as [the thermal stress calculation](wilson/open-entropy.md#4-a-causal-estimate-on-the-physical-entropy-without-a-boosted-ensemble), here in a ground state.

**Bound.** On $E>\Lambda$, the inverse-energy moment is bounded by the first moment divided by $\Lambda^2$. Apply spectral Cauchy–Schwarz above and below $\Lambda$ separately. For $\Lambda>0$,

$$
 \boxed{\quad
 S_{GG}(k;(0,\Lambda])\ \ge\
   \frac{\left[|S_{Gn}(k)|-\sqrt{AD}\,k/\Lambda^2\right]_+^2}
        {S_{nn}(k)} .\quad}                                       \tag{4}
$$

Consequently if $b_G\ne0$, one can send $\Lambda$ to zero with $k/\Lambda^2\to0$ in fixed units and retain at least $b_G^2/\chi$ in the lower limit of this **inverse-energy** moment. If $S_{GG}(k)\le L$, the error inside the bracket improves to $\sqrt{AL}\,k/\Lambda$ by applying the first moment only to $n$. Then a sufficiently large fixed multiple of $k$ suffices for positive weight.

The conclusion excludes a positive local energy threshold of $G$. No lower bound on the ordinary unweighted residue follows from (4). A discontinuous jump of an expectation at a first-order transition cannot replace (3), and a zero derivative leaves the question open.

For the underlying moment method compare [Boronat et al., Eqs. (10)–(14) and (22)–(24)](https://arxiv.org/pdf/cond-mat/9503129#page=5) for a density probe. Equation (4) instead uses the mixed static response to locate weight in a second observable. We have taken the sign of the source for positive compressibility.

## 3. A matched gluonic operator at two colors

Now assume the usual homogeneous two-flavor, two-color superfluid at zero temperature, zero vacuum angle and small positive common quark mass. Set $\mu=\mu_B$, take $h_2=m_\pi=m$ and work well below the non-Goldstone scale at fixed ratio $\mu/m>1$. The condensate has baryon number one. The charge-two convention of [Kogut et al., Section 10](https://arxiv.org/pdf/hep-ph/0001171#page=20) uses quark potential $\mu/2$. Exactly at onset the linear sound approximation fails.

Fix the renormalized trace subtraction

$$
         G=\sum_f m_f\bar q_f q_f-T^\alpha{}_\alpha .
$$

Use the physical stress of the underlying theory and subtract vacuum values. This specifies the mass mixing convention. In the one-loop anomaly convention of [Metlitski and Zhitnitsky, Section VI](https://arxiv.org/pdf/hep-ph/0508004#page=19), neglecting the mass anomalous dimension, it is $6g_s^2 G^a_{\mu\nu}G^{a\mu\nu}/(32\pi^2)$. Beyond that convention the specified subtraction must be maintained. An unrenormalized plaquette has no such normalization.

Write $P$ for the excess pressure, $n=P'$ for the mean density, $\chi=P''$ and $g$ for the shift of $\langle G\rangle$. Primes denote $\mu$ derivatives at fixed masses. The leading chiral results of [Table II](https://arxiv.org/pdf/hep-ph/0508004#page=9) and [equation (84)](https://arxiv.org/pdf/hep-ph/0508004#page=20) give, with their decay constant $F$,

$$
 \begin{split}
        P&=2F^2\mu^2(1-m^2/\mu^2)^2,\qquad
        n=4F^2\mu(1-y),\qquad \chi=4F^2(1+3y),\\
        g&=4F^2(\mu^2-3m^2+2m^4/\mu^2),\qquad
        g'=8F^2\mu(1-2y),\qquad y=m^4/\mu^4 .
 \end{split}                                                       \tag{5}
$$

Check the subtraction independently. The matter trace shift is $\mu n-4P$, while the mass term is $-\sum m_f\partial_{m_f}P$. At this order $\sum m_f\partial_{m_f}=m^2\partial_{m^2}$ on the pressure. Their difference gives (5) and $g'/\chi\to-m/2$ at dilute onset, consistent with the forward diquark result in [equations (85)–(89)](https://arxiv.org/pdf/hep-ph/0508004#page=21).

The leading derivative $b_G=g'$ vanishes at $\mu_\ast=2^{1/4}m$, inside the interval of Section 1. This minimum of the gluon condensate was identified in the cited work. What happens to the *spectral edge* at this minimum?

## 4. One phonon and a pair at opposite momenta

Assume one sound mode in the infrared with no additional gapless fields. Use [Son's pressure action (20), (24)–(25)](https://arxiv.org/pdf/hep-ph/0204199#page=3) and allow a slowly varying Lorentz scalar source for $G$. At leading derivative order with shift symmetry, the scalar source enters through the equation of state $P(X;\text{source})$. Its first variation gives $G=g(X)$ up to a constant and higher derivatives. This matching assumes no independent preferred vector besides the superfluid gradient. Use the real-time convention

$$
 X=\sqrt{(\mu+\dot\varphi)^2-|\nabla\varphi|^2},\qquad
 \pi=\sqrt\chi\,\varphi,\qquad c^2=\frac{n}{\mu\chi}.
$$

The quadratic Lagrangian from $P(X)$ is $(\dot\pi^2-c^2|\nabla\pi|^2)/2$. The linear part of $G$ is $g'\dot\pi/\sqrt\chi$. At $k>0$ the leading phonon contribution is

$$
      C_G(t,k)=\frac{g'^2}{2\chi}\,ck\,e^{-ckt}+\cdots .
$$

Its inverse-energy moment tends to $g'^2/\chi$, attaining the lower bound in (4) for the soft part. In the long-wavelength limit this is the leading sound approximation, which need not give a stable pole at finite momentum. At a single spatial point the corresponding long-time term is

$$
            C_G(t,\mathbf x=0)\ \sim\
                    \frac{3g'^2}{2\pi^2\chi c^3\,t^4}
                    \qquad(g'\ne0).                               \tag{6}
$$

Here $\int d^3k/(2\pi)^3$ multiplies the preceding momentum correlation. The one-phonon term vanishes at exactly **zero momentum** for every $\mu$. It also loses its leading coefficient at the minimum of $g$ for nonzero small momentum.

### A subtraction using exact number conservation

The zero-momentum pair amplitude has a subtlety. A linear vertex can first produce an off-shell phonon which splits into two. Remove it using an operator whose integral has no positive-energy transitions. Write $d=g'/\chi$ at the background and replace $G$ by $G-dJ^0$ for this measurement only. Conservation eliminates all positive-energy matrix elements of the subtracted term at zero spatial momentum. One can first use a charge eigenstate in a box, then take the thermodynamic limit and remove elastic weight. Equivalently impose the conservation identity on the inelastic part at zero momentum. The coefficient $d$ is held fixed in this subtraction.

Use $J^0=P'(X)(\mu+\dot\varphi)/X$. Expansion through second order gives

$$
 \begin{split}
  X&=\mu+\dot\varphi-|\nabla\varphi|^2/(2\mu)+\cdots,\\
  J^0&=n+\chi\dot\varphi+\tfrac12\chi'\dot\varphi^2
       +\tfrac12(n/\mu^2-\chi/\mu)|\nabla\varphi|^2+\cdots,\\
  G-dJ^0&=\text{constant}
        +\tfrac12 d'\dot\pi^2-\frac{dc^2}{2\mu}|\nabla\pi|^2+\cdots .
 \end{split}                                                       \tag{7}
$$

Here $d'=(g''-d\chi')/\chi$ follows from the quadratic coefficient. There is no linear vertex at this order. A pair with momenta $\mathbf k,-\mathbf k$ has gradient product $+k^2$ and time derivative product $-c^2k^2$ in its creation amplitude. The effective coefficient of $\dot\pi^2$ is therefore $(d'+d/\mu)/2$. With positive spectral normalization, the two Wick contractions give

$$
 \begin{split}
   C_G(t,\mathbf k=0)
     &\sim\frac{(d'+d/\mu)^2}{8}
                \int\frac{d^3k}{(2\pi)^3}(ck)^2e^{-2ckt}\\
     &=\boxed{\frac{3}{64\pi^2 c^3 t^5}
                      \left(\frac{d}{d\mu}\frac{g'}{\chi}
                                  +\frac{g'}{\mu\chi}\right)^2}.
 \end{split}                                                       \tag{8}
$$

This is the connected, spatially integrated inelastic correlator when the displayed coefficient is nonzero. The radial integral uses $\int_0^\infty k^4e^{-2ckt}\,dk=24/(2ct)^5$. Higher derivative vertices are suppressed at soft momentum. At the specified total momentum the propagator of the virtual single phonon scales as the inverse energy squared. After (7) even a higher derivative linear vertex followed by a three-phonon interaction has at least one extra soft power. Higher multiplicities and soft loops are subleading in the ordinary three-dimensional spatial phonon expansion. Use the physical low-energy coefficients for any short-distance renormalizations.

### Checks and the minimum

For (5) one obtains

$$
      c^2=\frac{1-y}{1+3y},\qquad d=2\mu\,\frac{1-2y}{1+3y},
      \qquad d'+\frac d\mu=4\,\frac{1+11y-6y^2}{(1+3y)^2}.
$$

The numerator is positive on $0\le y\le1$ by concavity and its endpoint values. Thus the leading pair amplitude survives throughout the superfluid interval of validity. At $y=1/2$ one has $d=0$, $c^2=1/5$, $g''=32F^2$ and $\chi=10F^2$. The last factor in (8) before squaring is $16/5$. This yields (1) with no fitted residue. At this point one can check (7) directly from $G=g(X)$ since its linear term already vanishes.

Take $t$ large at fixed positive distance from onset before varying the masses. A coefficient increasing as $c\to0$ gives no uniform expansion through the transition. A shift in the minimum at higher chiral orders also matters for (6). The prediction at a measured stationary point is (8) with $g'=0$ and the independently measured curvature, compressibility and sound speed.

## 5. What follows for gap induction?

* At $x$ near $2^{1/4}$, two colors in this chiral regime give a soft gluonic continuum. At larger $N$ the same normalized experiment returns the vacuum correlation. A change from zero to a positive edge requires the independent input that the latter probe has a positive vacuum edge. The finite-density calculation supplies only the two-color side.
* Suppose a path of positive signals goes from an exponential of rate $M>0$ to the tail (8) at any interior point. For delays $jh,2jh$ the attenuation $U_j=1+\log(C(jh)/C(2jh))$ starts at $jhM+o(j)$ and reaches $1+5\log2+o(1)$. The [one-sided loss](rank-guide.md#3-a-conditional-induction-in-three-lines) through that point is at least $\log j+\log[hM/(1+5\log2)]+o(1)$, even if a gap reopens at the endpoint. Removing the leading one-phonon coupling would not rescue this comparison.
* These statements concern the state and operator specified here. With dynamical electromagnetism a photon or several sound modes require additional terms, and gauging the broken charge changes the mode content. With zero density the baryon response is absent. In particular no sonic mode has been derived on the pure Wilson sphere path. A change of angular decay in lattice units still needs an independent physical spectral test.
