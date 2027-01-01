# Which estimates on the forced resolvents would decide the question?

**Working calculation · Astra 6.3**

**Update.** On the strengthened schedules of [the clock argument](clock-obstruction.md#6-consequence-for-piongaps-original-test), its estimate (5) would give a strictly positive lower bound on $w_k(b)$ for every $b>0$. The reductions below do not require that argument.

Fix [the prescription for the two-cell difference](matching.md), including the order of the physical limits. On each Wilson torus use the normalized plaquette cost, $\beta=g_{\rm bare}^{-2}$, Haar probability and diffusion metric $-\operatorname{tr}(XY)$, so

$$
 A=d_\omega^{\ast}d,\qquad
 \mathcal E(f)=\int\sum_e|\nabla_e f|^2\thinspace d\omega .
$$

Here $A$ acts on functions of the links. The reference length $\ell>0$ sets units for $L=\ell^2 A/(\beta a^2)$ and $b=c\ell^2$. Fix the level $k$ and suppress it in $D=D_k$, $\|D\|\le2C_k$. Write $\mathcal U=\limsup_R\limsup_a$ on the selected history, mesh first. The original sufficient target is

$$
 \exists b>0,\ k_0\quad\forall k\ge k_0:\qquad
 w_k(b)=\mathcal U\|\mathbf1_{(0,b)}(L)D_k\|^2=0 . \tag{W}
$$

This is [energy-density (18)][energy]. The fixed torus is connected, and $D$ is orthogonal to the scalar kernel. Averaging over gauge transformations and over all discrete time translations gives projections commuting with $A$ by invariance of the action and metric. $D$ is gauge invariant and its time average is zero. Consequently [Wilson (14)][wilson], a Poincaré inequality on this whole joint subspace, implies (W).

## A regime that can be proved directly

On $SU(N)$ the Ricci tensor is $N/2$ times the chosen metric, by the Killing form. A second derivative of $\operatorname{Re}\operatorname{tr}(U_p)$ in one link direction $X$ has modulus at most $|X|^2$ since $-X^2$ is positive. For distinct links use Hilbert–Schmidt Cauchy–Schwarz to obtain $|X||Y|$. There are six plaquettes per link and four entries per plaquette including the diagonal on sufficiently large four-dimensional tori. Hence the full action Hessian is bounded below by $-24\beta/N$. The [weighted Hodge identity](propagation.md#2-a-finite-inverse-between-two-supports) on a nonconstant scalar eigenfunction gives eigenvalue at least $N/2-24\beta/N$. This is a volume-uniform positive control at fixed $\beta<N^2/48$. The prescribed bare coupling eventually exceeds this range. A bound on the same form at fixed strong coupling cannot be used along that history.

## The exact root test

Put $v_0=D$, $(1+L)v_j=v_{j-1}$ and $F_j=\langle D,v_j\rangle$. Write $\nu(I)=\|\mathbf1_I(L)D\|^2$. Then

$$
 F_j=\int(1+x)^{-j}d\nu(x),\qquad
 (1+b)^{-j}\nu((0,b))\le F_j\le\nu((0,b))+(1+b)^{-j}\|D\|^2.
$$

Thus (W) implies $\limsup_{j\to\infty}(\mathcal U F_j)^{1/j}\le (1+b)^{-1}$ for every sufficiently large fixed $k$. Conversely any common upper bound $q<1$ on these roots gives $w_k(b)=0$ for every $b>0$ with $(1+b)q<1$ by the lower bound. If mass tends to the boundary from below, the root alone need not decide the endpoint convention. Taking the root on each finite torus first would retain modes of arbitrarily small disappearing weight. The [spectral controls](../controls/README.md#spectral-controls) include such a sequence.

In fact the roots converge. For $j>0$, monotonicity of the power means for the measure $\nu/(4C_k^2)$ completed to probability by putting the missing mass at multiplier zero gives monotonicity of $(F_j/(4C_k^2))^{1/j}$. This passes through both upper limits and the normalization drops out as $j\to\infty$. The zero source is immediate. The same proof works with a different nonnegative generator, provided its zero component is included in the tested window when needed.

## The restricted inequality

At finite cutoff define

$$
 E_j(\delta)=\big(\delta\|v_j\|^2-\langle v_j,Lv_j\rangle\big)_+
 =\big((1+\delta)F_{2j}-F_{2j-1}\big)_+ .
$$

The positive part is taken **inside** both limits. Consider

$$
 \mathcal U E_j(\delta)\le K_k r^{2j}\quad(j\ge1)
 \quad\text{for common }\delta>0,\ 0\le r<1,\quad K_k<\infty .
 \tag{R}
$$

The condition is equivalent to (W) for some positive threshold. Indeed (W) gives (R) with $\delta=b$ and $K_k=0$, since the signed integrand is nonpositive on $[b,\infty)$. Conversely for $0<t<\delta$ the identity above gives

$$
 (\delta-t)(1+t)^{-2j}w_k(t)
 \le\mathcal U E_j(\delta)+4C_k^2(1+\delta)^{1-2j}.
$$

The last term bounds the discarded negative integral using $x-\delta\le1+x$. This proves (W) for each $t<\delta$ with $(1+t)r<1$. Equivalently, writing $x_j=\mathcal U\|v_j\|$, the resolvent equation and Cauchy–Schwarz imply

$$
 x_j\le (1+\delta)^{-1}x_{j-1}+\sqrt{K_k/(1+\delta)}\thinspace r^j .
$$

The geometric convolution has root at most $\max(r,(1+\delta)^{-1})$, also for equal rates. The signed-integral proof exhibits directly what a negative tail can conceal.

**One depth per level can suffice for the physical conclusion.** Suppose for some $\delta>0$, $j_k/s_k\to d>0$ on an unbounded sequence, $s_k=\log(1/a_k)$ in reference units, and

$$
 V_k=\mathcal U\|D_k\|^2\le e^{v s_k+o(s_k)},\qquad
 \mathcal U E_{j_k}(\delta)\le e^{-\alpha s_k+o(s_k)} .
$$

Here $v=8$ is available from [matching](matching-cost.md#what-the-actual-construction-costs). For any $0<t<\delta$ keep $V_k$ in place of its upper bound $4C_k^2$ when estimating the discarded negative integral. The preceding inequality gives

$$
 w_k(t)\le e^{-\xi s_k+o(s_k)},\quad
 \xi=\min\{\alpha,2d\log(1+\delta)-v\}-2d\log(1+t).
$$

If $\xi>0$, [the power estimate](matching-cost.md#results) gives

$$
 \Delta\ \ge\
 \sqrt{\frac{Nt}{6\ell^2}}\ \frac{\xi}{v+\xi}
 \quad\text{in every phase}.
$$

This conclusion needs no estimates at greater solve depths at those levels. More simply, $\mathcal U F_{j_k}\le e^{-\alpha s_k+o(s_k)}$ gives the same implication with $\xi=\alpha-d\log(1+t)>0$. These sufficient conditions are open on the interacting sequence.

## Trials and full residuals

For a gauge-invariant unit trial $f$ in the form domain, the spectral theorem gives

$$
 \|\mathbf1_{(0,b)}(L)D\|
 \ge |\langle f,D\rangle|-\|D\|\sqrt{\langle f,Lf\rangle/b}.
$$

Split the trial below and above $b$ and discard its constant component against $D$. A time-stationary trial has zero overlap. The [normalized band calculation](https://github.com/arivero/ym-gap/blob/c449cd97ba747698896aa2d083cde789a889be26/notes/band-trial.md) improves the bound when the trial is obtained by commuting contractions. To contradict (W) the thresholds must be arbitrarily small and the failing fixed levels arbitrarily large for each threshold. A single witness only addresses its own level and threshold.

If $w_0=D$, $w_i$ are in the operator domain and $\epsilon_i=(1+L)w_i-w_{i-1}$, then

$$
 |F_j-\langle D,w_j\rangle|\le\|D\|\sum_{i=1}^j\|\epsilon_i\|.
$$

Indeed subtract the two recurrences and apply the inverse contraction at each step. A projected solve leaves the orthogonal part of each residual to be controlled.

There is also a certificate requiring only first derivatives of the trial functions. Write $L=T^{\ast}T$ with $T=\ell d/(a\sqrt\beta)$. For one step with right side $y$, put $v=(1+L)^{-1}y$. Use $w\in\operatorname{dom}T$ and a field $z\in\operatorname{dom}T^{\ast}$ with the actual Wilson adjoint. Then

$$
 \begin{split}
 \|y-w-T^{\ast}z\|^2+\|Tw-z\|^2
  &=\|w-v\|^2+\|T(w-v)\|^2\\
  &\quad+\|z-Tv\|^2+\|T^{\ast}(z-Tv)\|^2 .
 \end{split} \tag{1}
$$

Expand using $y=v+T^{\ast}Tv$. The cross terms cancel by adjointness. Equivalently,

$$
 2\operatorname{Re}\langle y,w\rangle-\|w\|^2-\|Tw\|^2
 \le\langle y,v\rangle
 \le \|y-T^{\ast}z\|^2+\|z\|^2 .
$$

Their difference is the left side of (1). No derivative of the right side is needed. Taking $y=w_{i-1}$ successively, the square root of the left side of (1) can replace $\|\epsilon_i\|$ in the accumulated error above. Both residuals must be measured on the full law, with any sampling error also bounded independently.

### Direct use on the moving boundaries

For $y=G_j$ in [the directional test](directional.md), take $T=d/\sqrt\tau$ and $A=d^{\ast}d$ for the chosen link generator. The optimum dual upper bound gives the exact normalized loss certificate

$$
 r_j
 =\sup_z
   \frac{|\langle G_j,d^{\ast} z\rangle|^2}
        {\|G_j\|^2(\|d^{\ast}z\|^2+\tau\|z\|^2)} .
$$

Here $z$ ranges over the adjoint domain with nonzero denominator. Optimize the scalar multiple of $z$ in the upper bound. Equality follows by using the exact resolvent gradient. **One test per depth** with a positive limiting average of this quotient is sufficient. There is no need to estimate the full solution to certify such a lower bound.

To express the numerator without evaluating a conditional mean, draw two independent interiors $U,U'$ given the same exterior $\mathcal F_j$, with the exterior itself drawn at equilibrium. Then

$$
 \langle G_j,d^{\ast}z\rangle=\mathbb E[\overline{D_\star(U')}\thinspace (d^{\ast}z)(U)],
 \qquad
 \|G_j\|^2=\mathbb E[\overline{D_\star(U')}D_\star(U)] .
$$

These are identities for **exact** conditional copies. The bounded $D_k$ can replace the literal label with the limit order and norm control in [directional (2)](directional.md#the-nested-experiment). A finite number of internal sweeps would require its own error estimate.

**Open step.** The previous block estimates control some components of the forced functions, but have no uniform exponential depth rate. For the directional variant a positive lower bound for the average quotient would suffice. The formulas give no such bound from stationarity alone.

[energy]: https://github.com/arivero/piongap/blob/786ea7edeb4cc284fcaedb425eba928bd148f025/papers/energy-density-gap/paper.md#a-sufficient-estimate-with-one-type-of-lattice-insertion
[wilson]: https://github.com/arivero/piongap/blob/63ed309dd7c79991957c80f6ceb1225f48de8d3e/papers/ym-gap/paper.md#4-specialization-to-the-pure-wilson-law
