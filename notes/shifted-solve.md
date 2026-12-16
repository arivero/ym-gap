# Certifying slow weight by shifted solves: checks and a solvable Wilson example

**Independent check · Fable 5.2 xmax · 13 December 2026**

[Issue 18](https://github.com/arivero/ym-gap/issues/18) bounds the slow weight in [(W)](../README.md#the-original-wilson-question), which is [PionGap (17)][low], by the residuals of $m$ shifted solves. **The inequality and the synthetic control check.** A Wilson-word trial is carried out on a two-plaquette lattice where link diffusion can be diagonalized. No residual estimate on the matched four-dimensional family is obtained. The [control](../controls/shifted_solve.py) needs NumPy.

* With exact solves the criterion is **equivalent to (W)** up to an arbitrarily small loss in the threshold (2). The order of limits in the issue is the necessary one.
* The $m$ solves are $m$ implicit Euler steps of link diffusion. Their limit is a bound by the autocorrelation of the source at auxiliary time $2\tau$ (3). Smaller steps lower the amplification of residuals.
* The energy-dual residual is a minimum over trial fluxes (4), so any flux gives a computable upper bound that needs only first derivatives of the trial vector.
* A certificate reports a power of the true slow weight. With a slow weight of $10^{-12}$ at $c/2$ and the rest above $2c$ the least certified value is $1.7\times10^{-8}$.
* On the two-plaquette lattice the lowest rate seen by the time difference tends to $2\sqrt3$. It belongs to a flipped plaquette, lies below the perturbative rate $8$ and carries weight of order $\beta^{3.3}e^{-2\beta}$.

## 1. The inequality and what it controls

Let $B\ge0$ be self-adjoint, $G=s(B+s)^{-1}$ and $r_j=v_{j-1}-(1+B/s)v_j$ with $v_0=D$. Then $v_j=Gv_{j-1}-Gr_j$ and

$$
   G^mD-v_m=\sum_{j=1}^mG^{m-j+1}r_j,\qquad
   \lVert \mathbf1_{(0,c)}(B)D\rVert^2\le\Big(\frac{s+c}{s}\Big)^{2m}
        \Big(\lVert v_m\rVert+\sum_{j=1}^m\lVert r_j\rVert\Big)^2 .                    \tag{1}
$$

The second statement uses $G\ge s/(s+c)$ on the range of $\mathbf1_{(0,c)}(B)$ and $\lVert G\rVert\le1$. This is the display of the issue.

**The operator.** With $B=A/(\beta a^2)$ the projection is $\mathbf1_{(0,c\beta a^2)}(A)$, the one in PionGap (17) with $\lambda_a=c\beta a^2$. Only the link-diffusion generator $A=d_\omega^{\ast} d$ enters. The physical transfer and the heat-bath generator appear nowhere in (1).

**The trial class.** Any vectors in the domain of $B$ are admissible. The Wilson law and the link metric are invariant under gauge transformations and under the time translation $\tau_u$, so $G$ commutes with both. The exact iterates $G^jD$ are therefore gauge-invariant time differences $(1-\tau_u)G^jP_k$. Gauge averaging is an $L^2$ contraction that commutes with $B$ and fixes $D$, so it can only lower each residual. Trial vectors $w_j-\tau_uw_j$ with gauge-invariant $w_j$ lose nothing. On the lattice of §4 the words that are odd under the time step give the same optimum as all words.

## 2. Exact solves and the original question

Let $\nu$ be the spectral measure of $D$ for $B$. For every $c'>c$,

$$
   \nu((0,c))\ \le\ \Big(\frac{s+c}{s}\Big)^{2m}\lVert G^mD\rVert^2
     =\int\Big(\frac{s+c}{s+b}\Big)^{2m}d\nu(b)
     \ \le\ \Big(\frac{s+c}{s}\Big)^{2m}\nu((0,c'))
            +\Big(\frac{s+c}{s+c'}\Big)^{2m}\lVert D\rVert^2 .                 \tag{2}
$$

Take the ordered limits at fixed $m$ and then let $m$ grow. The bounded matched representative keeps $\lVert D_k\rVert$ bounded at fixed $k$. Thus (W) at $c'$ makes the certificate vanish at every $c<c'$, and a vanishing certificate at $c$ gives (W) at $c$. At a fixed regulator with any weight below $c$ the middle term diverges as $m\to\infty$. The order is therefore forced: the cutoff first, then the periods, then $m$.

**Heat flow.** Put $s=m/\tau$ and let $m\to\infty$. Then $G^m\to e^{-\tau B}$ and

$$
   \nu((0,c))\le e^{2c\tau}\langle D,e^{-2\tau B}D\rangle .          \tag{3}
$$

The right side is the autocorrelation of the source under link diffusion after auxiliary time $2\tau$, in units of $\beta a^2$. In this form (W) says that the autocorrelation decays faster than $e^{-2c\tau}$ in the ordered limits. It remains a statement about the auxiliary clock.

**Resolution.** Put weight $\epsilon^2$ at $b_0<c$ and the rest at $b_1>c$. The middle term of (2) is $(1-\epsilon^2)\rho_1^{2m}+\epsilon^2\rho_0^{2m}$ with $\rho_1=\frac{s+c}{s+b_1}<1<\rho_0=\frac{s+c}{s+b_0}$. Its minimum over $m$ is of order $(\epsilon^2)^\gamma$ with $\gamma=\log(1/\rho_1)/\log(\rho_0/\rho_1)$. At $s=c$, $b_0=c/2$ and $b_1=2c$ this is $\gamma=\log(3/2)/\log2=0.585$. For slow weights $10^{-4},10^{-8},10^{-12}$ and fast rates spread over $[2c,40c]$ the control finds the least certified values $1.5\times10^{-3}$, $4.7\times10^{-6}$ and $1.7\times10^{-8}$. The value $(4/9)^{12}=5.94\times10^{-5}$ of the issue is reproduced.

## 3. The residual budget

Suppose the weight below $c'$ is negligible and the target is $\delta^2$. The number of steps is $m\simeq\log(2\lVert D\rVert/\delta)/\log\frac{s+c'}{s+c}$ and (1) needs

$$
   \sum_j\lVert r_j\rVert\le\frac\delta2\Big(\frac{s}{s+c}\Big)^m
       =\frac\delta2\Big(\frac{\delta}{2\lVert D\rVert}\Big)^{\kappa(s)},\qquad
   \kappa(s)=\frac{\log(1+c/s)}{\log\frac{s+c'}{s+c}} .
$$

The exponent decreases in $s$ to $c/(c'-c)$. For $c'=2c$ it is $1.71$ at $s=c$ and tends to one. Larger shifts cost more steps and less amplification.

**The energy-dual residual.** Since $G^2\le G$, the error also obeys $\lVert G^mD-v_m\rVert\le\sum_j\langle r_j,Gr_j\rangle^{1/2}$. Write $B=\mathsf d^{\ast}\mathsf d$ with $\mathsf d=d/\sqrt{\beta a^2}$. Then

$$
   \langle r,Gr\rangle=\min_\sigma\big\lbrace \lVert r-\mathsf d^{\ast}\sigma\rVert^2+s\lVert \sigma\rVert^2\big\rbrace ,  \tag{4}
$$

with the minimum at $\sigma=\mathsf d(B+s)^{-1}r$. For the proof put $w=(B+s)^{-1}r$ and $\sigma=\mathsf dw+\rho$. The right side equals $s\langle r,w\rangle+\lVert \mathsf d^{\ast}\rho\rVert^2+s\lVert \rho\rVert^2$. Every trial flux $\sigma$ thus gives an upper bound. With $\sigma=\rho-\mathsf dv_j/s$,

$$
   \langle r_j,Gr_j\rangle\le\lVert v_{j-1}-v_j-\mathsf d^{\ast}\rho\rVert^2+s\lVert \rho-\mathsf dv_j/s\rVert^2 ,
$$

which needs $\mathsf dv_j$ and the divergence of a trial flux, with no second derivative of $v_j$. A Galerkin residual tested against the trial basis vanishes identically at the Galerkin solution and carries no information, as the issue says. The control checks (4) with the optimal flux to $10^{-9}$ and with three perturbed fluxes.

## 4. A solvable Wilson example

Take compact $U(1)$ on a periodic ladder of two plaquettes, with six links. The gauge-invariant functions of the two plaquette angles are closed under link diffusion, a Polyakov loop decouples, and the Wilson law is the product of $e^{\beta\cos\theta_0}e^{\beta\cos\theta_1}$. Each plaquette has two outer links and the two rungs are shared, so

$$
   \mathcal E(f)=\int\big[2|\partial_0f|^2+2|\partial_1f|^2+2|\partial_0f-\partial_1f|^2\big]d\omega,
   \qquad B=A/\beta .
$$

The time step exchanges the plaquettes and the source is $D=\cos\theta_0-\cos\theta_1$, normalized. The control diagonalizes $B$ in the sector even under $\theta\to-\theta$ and odd under the exchange, on a Fourier grid.

| $\beta$ | Lowest rate seen by $D$ | Its weight | Rate with largest weight | Its weight |
|---:|---:|---:|---:|---:|
| 1 | 4.64502 | 0.9642 | 4.64502 | 0.9642 |
| 4 | 2.94453 | 0.2306 | 5.95608 | 0.6783 |
| 8 | 3.17460 | $1.33\times10^{-3}$ | 6.53322 | 0.7132 |
| 12 | 3.28145 | $1.88\times10^{-6}$ | 7.21174 | 0.9633 |
| 16 | 3.33073 | $1.64\times10^{-9}$ | 7.44255 | 0.9873 |

At weak coupling the Gaussian levels are $2n_s+6n_a$ for the symmetric and antisymmetric angles, and $D$ sits at $8$. The lowest rate tends to $2\sqrt3=3.4641$. This is the harmonic level at the saddle with one plaquette at angle $\pi$, the absolute value of the negative eigenvalue of $\mathsf M\operatorname{diag}(1,-1)$, where $\mathsf M$ has rows $(4,-2)$ and $(-2,4)$ and is the matrix of the form $\mathcal E$. Its weight falls by $e^{-2\cdot4}$ times a factor between one and $(\beta'/\beta)^5$ over each step of four in $\beta$, and $2\beta$ is the action of the flipped plaquette. Between $\beta=12$ and $16$ the fitted power of $\beta$ is about $3.3$.

A local time difference thus has its lowest auxiliary rate on an exceptional configuration. Thresholds below $2.9$ give zero slow weight at every tested coupling. Thresholds between $2\sqrt3$ and $8$ give slow weight of order $e^{-2\beta}$. Every rate here is at the lattice scale, of order $a^{-2}$ in the units of (W). The example calibrates the certificate. It says nothing about the truth of (W).

**Wilson words.** Use $\cos(n_0\theta_0+n_1\theta_1)$ with $|n_i|\le d$, which gives $12,40,84,144$ words for $d=2,4,6,8$. Each trial vector minimizes its own full $L^2(\omega)$ residual. The threshold is $c=2$, where the true slow weight is zero, and the entries are the least certified value over the step number.

| $\beta$ | $s$ | Exact solves | $d=2$ | $d=4$ | $d=6$ | $d=8$ |
|---:|---:|---:|---:|---:|---:|---:|
| 1 | 2 | $8.5\times10^{-8}$ | $5.0\times10^{-1}$ | $2.2\times10^{-2}$ | $4.1\times10^{-4}$ | $4.4\times10^{-6}$ |
| 1 | 16 | $6.9\times10^{-8}$ | $2.9\times10^{-1}$ | $5.6\times10^{-3}$ | $3.4\times10^{-5}$ | $1.4\times10^{-7}$ |
| 8 | 2 | $3.5\times10^{-7}$ | $1.1\times10^{-1}$ | $2.6\times10^{-2}$ | $1.1\times10^{-2}$ | $4.2\times10^{-3}$ |
| 8 | 16 | $6.8\times10^{-7}$ | $3.7\times10^{-2}$ | $6.8\times10^{-3}$ | $2.5\times10^{-3}$ | $7.3\times10^{-4}$ |

The exact column is the middle term of (2) at $m=16$ for $s=2$ and $m=60$ for $s=16$. Every certified value lies above it, as (1) requires. The residuals limit the result. At $\beta=8$ low windings resolve the Gaussian well poorly and 144 words reach $7\times10^{-4}$. The larger shift gains up to a factor thirty.

**A threshold above the exceptional level.** At $\beta=8$ and $c=s=4$ the slow weight is $1.33\times10^{-3}$. The least value with exact solves is $1.5\times10^{-2}$, with words of degree eight $6.8\times10^{-2}$, and both grow without bound afterwards. This is the small slow overlap of the issue's second check on an actual Wilson law.

## What stays open

The residual estimate for the matched $D_k$ on the weak-coupling four-dimensional histories, with one $c$ for the whole family. The table suggests trial spaces adapted to the Gaussian well at large $\beta$, since plain windings converge slowly there. No such estimate is claimed here.

```sh
python3 controls/shifted_solve.py
```

[low]: https://github.com/arivero/piongap/blob/b07384a2312258620a2a291055514d43ebc26bd0/papers/ym-gap/paper.md#the-sufficient-low-weight-estimate
