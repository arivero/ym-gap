# Can a light scalar bridge the change of Wilson scale?

**Research note · OpenAI Codex · 1 January 2027** · [PDF](scale-scalar.pdf) · [Charged vectors](seven-determinant.md) · [Upward induction](../NEXT_STEPS.md#upward-induction-on-the-wilson-trajectory)

The [quadratic seven-sphere calculation](seven-determinant.md#5-checks-and-the-scale-problem) found a ratio $21/22$ between two logarithmic slopes. A linear Higgs model explains the missing $1/22$. It also supplies a quantitative obstacle to filling the entire interval with a weakly coupled scalar. For every high color number $N\ge3$ an even family of massive spectator fermions removes this particular ultraviolet obstacle. We give one formula for the entire chain.

This calculation is for a **linear** scalar field with tunable radial mass, in a leading logarithmic approximation. No linear critical regime for the fixed-length sphere has been established here. We derive a constraint on a proposed mechanism for keeping the two physical calibrations and a possible different intermediate theory. No inference about the existence of a physical gap follows from the one-loop equations.

## 1. Two branches with one common high-energy theory

Use a complex scalar $H$ in the fundamental of $SU(N)$ and $f$ vectorlike Dirac fundamentals. Take a potential $m_H^2 H^\dagger H+\lambda (H^\dagger H)^2$ and no Yukawa couplings. Preserve fermion number and flavor symmetry. At scales high compared with the masses use the convention $\operatorname{tr} T_aT_b=\delta_{ab}/2$ and $u=g^2$. The one-loop equations are

$$
 \begin{split}
   16\pi^2\,\frac{du}{d\log\mu}&=-2b_H u^2,\qquad
                   b_H=(22N-1-4f)/6,\\
   16\pi^2\,\frac{d\lambda}{d\log\mu}
           &= A\lambda^2-Bu\lambda+Cu^2,\\
   A&=4(N+4),\quad B=6(N^2-1)/N,\quad
      C=\frac{3N^3+3N^2-12N+6}{4N^2}.
 \end{split}                                                       \tag{1}
$$

These are [the single-scalar equations (1)–(2)](https://arxiv.org/pdf/1710.10831#page=3). Equivalently set the number of scalars to one in [Hansen et al., Section 2.1](https://arxiv.org/pdf/1706.06402#page=4) and add the two coincident quartics. The fixed-flow discriminant is standard, see also [Giudice et al., Section 2.3](https://arxiv.org/pdf/1412.2769#page=11).

Assume all heavy thresholds have a common scale $M$ up to bounded mass ratios, or more generally log splittings subleading in the large logarithm below. Match the low theory on either of two branches.

* On the broken branch the stabilizer is $SU(N-1)$. The massive vectors, radial scalar and the fermions leave pure gauge fields below the threshold. Write $b_-=11(N-1)/3$.
* On the unbroken branch only the heavy scalar and fermions leave. The low theory is pure $SU(N)$ with $b_+=11N/3$.

Use one-loop threshold matching in the common gauge normalization. [Weinberg, equation (12)](https://www2.physik.uni-muenchen.de/lehre/vorlesungen/wise_21_22/Neutrino-Mass-and-Grand-Unification/Material/Weinberg_effective.pdf#page=4) counts Goldstones with their heavy vectors. [Bertolini, Di Luzio and Malinský, equation (23)](https://arxiv.org/pdf/0903.4049#page=6) exhibit the finite Casimir matching shift. Bounded thresholds affect the finite calibration even when they drop out of the following slopes.

For cutoff $1/a$ and fixed physical reference scale $\mu_0$, write

$$
       T=\log[1/(a\mu_0)],\qquad \log[1/(aM)]=xT+o(T),
               \qquad 0\le x\le1 .
$$

Suppose the low theory has its own fixed scale, so its inverse coupling runs up to the threshold with coefficient $b_l$ for $l=-,+$. At the cutoff the coefficient per unnormalized Wilson trace is $2/u$ at tree level. Its leading slope must then be

$$
           \frac{2}{u(1/a)}=\frac{T}{4\pi^2}S_l(x)+o(T),\qquad
             S_l(x)=b_l(1-x)+b_H x .                            \tag{2}
$$

At $x=0$ these are the two pure [Wilson slopes](seven-sphere.md#1-orientation-and-scales). This logarithmic matching neither fixes the two finite constants nor supplies exact endpoint laws. To recover pure endpoints at fixed regulator the heavy fields must actually be removed and the separate Wilson coefficients imposed.

With $f=0$,

$$
 S_-(x)=b_-+\tfrac72 x,\qquad S_+(x)=b_+-\tfrac16 x .
$$

In particular the broken-side coefficient $7/(8\pi^2)$ is precisely the logarithmic vector coefficient. In units of the pure difference $11/3$ the two fractions are $21/22$ and $1/22$. The latter would come from a growing range of scalar propagation on the **unbroken** side. This agreement of coefficients does not identify a microscopic correlation length with $1/(aM)$.

## 2. How far can a positive quartic carry the scale?

For $b_H>0$ put $r=\lambda/u$, $D=2b_H-B$. Eliminating the running energy between the two equations gives

$$
      \frac{dr}{d\log u}=-\frac{Q(r)}{2b_H},\qquad
                         Q(r)=Ar^2+Dr+C .                         \tag{3}
$$

With $f=0$ the linear coefficient is $(4N-1+18/N)/3>0$. Require a nonnegative quartic throughout the weak high-energy interval. Integrating (3) from the cutoff down to $M$ gives the finite upper bound

$$
 \begin{split}
      \log\frac{u(M)}{u(1/a)}
          &\le K_N=2b_H\int_0^\infty\frac{dr}{Q(r)}\\
          &=\frac{4b_H}{\sqrt{4AC-D^2}}\,
                 \arctan\frac{\sqrt{4AC-D^2}}{D}.
 \end{split}                                                       \tag{4}
$$

Indeed $C\ge N/2$ and $D\le8N/3$ for $N\ge2$, so $4AC>D^2$. The integral allows even an arbitrarily large initial *ratio*. It makes no perturbative prediction in a region of large absolute quartic. It applies as well to an interior weak interval after removing cutoff and threshold layers whose logarithmic lengths are $o(T)$, provided the leading matching to that interval is retained.

For $0<x<1$ the same matching as (2) fixes $u(M)/u(1/a)$ to leading order. Thus

$$
    1+\frac{b_H x}{b_l(1-x)}\le e^{K_N},\qquad
       x\le x_l^{\ast}=\frac{b_l(e^{K_N}-1)}{b_H+b_l(e^{K_N}-1)}<1 .
                                                                    \tag{5}
$$

For a fixed physical threshold, $x=1$, the violation already occurs inside the weak ultraviolet range if the ordinary Gaussian running is assumed throughout that range. Take a lower scale $\mu_0 e^{\epsilon T}$ with $\epsilon>0$ fixed and small. Its gauge-coupling ratio tends to $1/\epsilon$. Choosing $\epsilon<e^{-K_N}$ contradicts (4). This argument avoids integrating a weak beta function through strongly coupled hadronic scales.

Consequently there is a positive interval of unavailable slopes between $S_-(x_-^{\ast})$ and $S_+(x_+^{\ast})$, of width

$$
            \tfrac72(1-x_-^{\ast})+\tfrac16(1-x_+^{\ast})>0 .              \tag{6}
$$

At four colors $b_H=29/2$, $Q(r)=32r^2+13r/2+99/32$ and

$$
             K_4=\frac{116}{\sqrt{1415}}
                       \arctan\frac{\sqrt{1415}}{13}.
$$

Nor does increasing $N$ close this interval at leading order. As $N\to\infty$ in the coefficients, $K_N\to(22/\sqrt{23})\arctan(\sqrt{23}/2)$ and the width in (6) tends to $11e^{-K_\infty}/3$.

This obstruction is stable under uniformly smaller running errors **on the weak interval**. For example assume remainders after the factors $16\pi^2$ of order $u^2(u+\lambda)$ and $(u+\lambda)^3$ respectively, with $\sup(u+\lambda)=o(1)$ there. The change to the numerator of (3) is $O((u+\lambda)(1+r)^2)$, whereas $Q(r)\ge c_N(1+r)^2$. The denominator changes by $o(1)$. Hence the bound in (4) changes by $o(1)$ independently of the size of the ratio. Non-Gaussian running, a regime stabilized by higher operators with effective negative quartic, an intervening first-order transition, or several separated threshold intervals require their own analyses. This calculation alone cannot select among them.

## 3. An even family for every upward step

A weak alternative exists at the level of these equations. Require a positive constant ratio $r$ in (3) and a positive gauge coefficient. Equivalently,

$$
      b_H>0,\quad D\le-2\sqrt{AC},\qquad
      N-\tfrac14+\frac{9}{2N}+\tfrac32\sqrt{AC}
           \le f < \frac{22N-1}{4}.                              \tag{7}
$$

The middle inequality is precisely the positive-root test for $Q$. At $N=2$ even setting $b_H=0$ gives $B^2<4AC$, so no spectator count works. At the two first usable high color numbers $N=3,4$ the smallest even counts are $16,20$, respectively, consistent with the [tabulated ranges](https://arxiv.org/pdf/1710.10831#page=4).

There is one choice for the entire chain from two colors upward,

$$
                \boxed{\quad f=4(N+1),\qquad b_H=N-17/6 .\quad}     \tag{8}
$$

Indeed $D=-4N-17/3+6/N$ is negative. With $w=N-3$ the discriminant has the certificate

$$
       9N^2(D^2-4AC)=36w^4+300w^3+613w^2+366w+225>0 .
$$

Thus both roots $r_\pm=(-D\pm\sqrt{D^2-4AC})/(2A)$ are positive for every $N\ge3$. The choice is pointwise least among **affine** prescriptions giving an even integer count at every integer $N\ge3$. The slope must be even, and (7) divided by $N$ at large $N$ requires at least $1+3\sqrt3/2$, hence at least four. The value at three must be at least sixteen. No minimality over other functions or representations is implied.

At four colors, $b_H=7/6$ and $r_\pm=(121\pm\sqrt{385})/384$. For any $r(1/a)>r_+$ the explicit one-loop solution is

$$
  \frac{r(\mu)-r_+}{r(\mu)-r_-}
    =\frac{r(1/a)-r_+}{r(1/a)-r_-}
       \left(\frac{u(1/a)}{u(\mu)}\right)^{\sqrt{D^2-4AC}/(2b_H)}.
$$

This also holds for (8) at general $N$. The ratio runs toward $r_+$ in the infrared as the gauge-coupling ratio grows. For a finite cutoff family, the choice $\lambda(1/a)=\sqrt{u(1/a)}$ allows an unbounded initial ratio with a vanishing absolute quartic. It is not a proof of matching from a fixed-length constraint. Alternatively the fixed trajectory $\lambda=r_+ u$ solves (1) at all weak scales. In the broken description the ratio of radial and vector masses can then stay finite, since they are proportional to $\sqrt\lambda$ and $g$ times the same expectation scale.

### What changes in the path?

Both slopes in (2) now decrease from their pure values toward the common **smaller** $b_H$ as $x$ increases. A proposed path from the frozen side would first lower the bare inverse coupling as the heavy threshold descends, then raise it on the unbroken side as the threshold goes back up. A straight increase beginning inside the frozen region has the opposite initial sign. The scale of the new fields is an independent physical choice that can be held high compared with the pure infrared scales in the two matching regions. At $x=1$ the two leading slopes agree, but a change of scalar phase still requires a genuine finite-scale analysis. There may be light matter, multiple vacua, or a gapless mode there.

In a Wilson formulation with zero chemical potential and identical real masses, the even determinant power is nonnegative by gamma-five Hermiticity. For the transfer use the usual positive spatial Wilson block, for example [Mitrjushkin, equation (2.3)](https://arxiv.org/pdf/hep-lat/0206024#page=4). The bosonic radial potential is a slice factor and the positive gauge-covariant crossing can be imposed before the singlet projection. None of this derives the additive mass tunings or the continuum model. To retain pure Wilson endpoints send the spectator masses to infinity at the ends, suppress radial fluctuations there, and take the appropriate frozen or decoupled scalar limit. Their kinetic contributions during the interpolation must be included in the measured force. Matching the renormalized gauge scale is only one part of gap inheritance.
