# How much of the late stress measurement can a spatial preparation capture?

**Working calculation · Astra 6.3**

Use the [positive spatial estimate](spatial-stress-bound.md). Write $t=jh$, $E=\sqrt{p^2+s}$, $p=|\mathbf p|$, $v(E)=e^{-hE}(1-e^{-2hE})$, $w_t=e^{-tH}v$, and $M=M_{\ast}$. All norms are physical after the ordered Wilson limits. We calculate the asymptotic overlap of the spatial preparations and give a construction that can also capture a continuous mass threshold. The new trial has a universal positive coefficient $(1-e^{-2})/(2-e^{-2})>0.46$, independently of the mass measure and depth.

## 1. The share from one preparation scale

Let $P$ project onto the whole spatial orbit of $v$, and write

$$
     W(E)=\frac{v(E)^2}{2E},\qquad W(0)=0,\qquad
                  I(p)=\int W(\sqrt{p^2+s})\thinspace d\sigma(s) .
$$

Here $\sigma$ is the phase-averaged invariant mass intensity. By [spatial stress (3)](spatial-stress-bound.md#1-the-invariant-mass-intensity-of-the-wilson-reading), $I(0)>0$ and $I$ is continuous at zero by domination. Then

$$
        \boxed{\quad\lim_{t\to\infty}
                \frac{\|P w_t\|^2}{\|w_t\|^2}
                      =\frac{W(M)\sigma(\{M^2\})}{I(0)} .\quad}     \tag{1}
$$

In particular this computes the full contribution from a lowest stable mass in the averaged reading. A positive measured value gives a lower bound on $1-e^{-2h M}$ by multiplication by $2/3-o_h(1)$.

For the proof use the spatial Gram projection in [spatial stress §4](spatial-stress-bound.md#4-use-on-the-actual-wilson-histories). Given $p$, its fraction is

$$
    \frac{(\int e^{-tE}W(E)\thinspace d\sigma)^2}
         {I(p)\int e^{-2tE}W(E)\thinspace d\sigma}.
$$

Average this fraction with the momentum probability of $w_t$. Under its joint energy and momentum law, $E\to M$, $s\to M^2$, $p\to0$ in probability by the Laplace principle. If $W(M)\sigma(\{M^2\})>0$, divide each integral with a time factor by that factor at $E_p=\sqrt{p^2+M^2}$. Along any $t\to\infty$, $p\to0$, the remaining exponential tends to the indicator of the lowest shell, dominated by one with an integrable common envelope for $W$. Thus the displayed fraction tends to the claimed value. Boundedness by one gives (1).

In general split $w_t$ into $s\le M^2+\delta$ and its complement. The latter is negligible in relative norm for fixed $\delta>0$. On the former the squared projection fraction in a fibre is at most $\int_{s\le M^2+\delta}W(E)\thinspace d\sigma/I(p)$ by Cauchy–Schwarz. Send $p$ to zero in the concentrating average, then $\delta$ to zero. This proves the matching upper bound even when the right side is zero.

A concrete spatial coefficient realizes the positive value in (1). For $M>0$ take the multiplier $\exp[-t p^2/(2M)]$ on $v$. Its overlap square after normalizing both vectors tends to (1). Indeed on the lowest shell the time tilt relative to $e^{-tM}$ has the same Gaussian limit at $p=O(t^{-1/2})$. The squared norm of the spatial trial is asymptotic to

$$
           4\pi I(0)t^{-7/2}\int_0^\infty y^6 e^{-y^2/M}dy .
$$

The corresponding squared norm of the lowest-shell part of $w_t$ has the same leading factor with $I(0)$ replaced by $W(M)\sigma(\{M^2\})e^{-2tM}$. All larger shells together cost $o(t^{-7/2}e^{-2tM})$ in that norm by the fixed-shell integral and dominated convergence, as justified below. Thus a heat kernel in the **three spatial variables** suffices here.

## 2. A preparation allowing continuous mass weight

Here is a different family using also translations in time. Fix the positive trial parameter $m_0$ in energy units and any nonzero smooth real radial $\phi(p)$ supported on $1/h<p<2/h$. Normalize it by

$$
                   \int_0^\infty p^6\phi(p)^2\thinspace dp=1 .
$$

Use parameters $t\ge h$ and choose a low-momentum profile

$$
       f_t(p)=N_t\exp[-t p^2/(2m_0)]\thinspace \mathbf1_{p<1/(2h)},
         \qquad \int_0^\infty p^6 f_t(p)^2\thinspace dp=1 .
$$

For a fixed mass $m=\sqrt s$ let $E=\sqrt{p^2+m^2}$ and set

$$
       W_1(E)=\frac{e^{-2hE}(1-e^{-2hE})}{2E},\qquad W_1(0)=h ,
       \quad
       J_\phi(m)=\int p^6\phi(p)^2 W(E)\thinspace dp ,
       \quad
       r_t(m)^2=\frac{\int p^6 f_t(p)^2 W_1(E)\thinspace dp}{J_\phi(m)} .
$$

These are **one-dimensional integrals of known functions** with no spectral measure. The denominator is positive at every mass. The nonnegative $r_t$ is continuous in the mass and uniformly bounded. Indeed writing $y=hm$, $z=hE$, one has $W_1(E)\le 2h e^{-2y}/(1+y)$. On the upper band $1\le z\le y+2$, hence $W(E)\ge h e^{-2y} e^{-4}(1-e^{-2})^2/[4(1+y)]$.

At this $t$ consider all vectors

$$
      U_{t,a}(\mathbf p,s)= v(E)\thinspace a(s)\thinspace [f_t(p)+r_t(\sqrt s)\phi(p)] . \tag{2}
$$

The two regions are disjoint. The **same** mass amplitude multiplies them, with the displayed known relative factor. We can choose $a$ separately at every depth. Everything below uses only the dispersion, $h$ and the specified profiles.

Let $B_h=1-e^{-2hH}$. We claim

$$
    \boxed{\quad \|B_h^{-1/2}U_{t,a}\|^2\le K\|U_{t,a}\|^2,\qquad
                   K=1+\frac1{1-e^{-2}} .\quad}                  \tag{3}
$$

Indeed at each mass the inverse-form cost of the lower part is exactly the **ordinary** squared norm of the upper part by the choice of $r_t$. The upper part has energy at least $1/h$, so its own inverse cost is at most $(1-e^{-2})^{-1}$ times that norm. Integrate and sum the two contributions. This proves (3) for all $a$ giving finite norm, with no bound needed on the number of physical masses involved.

For an arbitrary late vector the overlap test is therefore

$$
       \frac{\langle w_t,B_h w_t\rangle}{\|w_t\|^2}
          \ \ge\ \frac{1}{K}
                \frac{|\langle U_{t,a},w_t\rangle|^2}
                     {\|U_{t,a}\|^2\|w_t\|^2} .                  \tag{4}
$$

This lower bound holds before any assumption on the low end of the mass measure. It is the same inverse-form argument as [spatial stress (1)](spatial-stress-bound.md). The coefficient is paid once, independently of the depth.

## 3. One fixed prescription for the amplitude

Take $a_t(s)=e^{-t\sqrt s}$. The normalized overlap in (4) has the following limit when $M>0$, with **no assumption of an atom or a rate of onset**:

$$
        \boxed{\quad
       \frac{1-e^{-2hM}}{2-e^{-2hM}}
                 \left(\frac{2\sqrt{M m_0}}{M+m_0}\right)^7 .
        \quad}                                                     \tag{5}
$$

Thus the family covers a positive continuous edge as well. Any one fixed $m_0>0$ works. To check for positive loss one need not know $M$ or adjust $m_0$ to it.

Here are the limiting details. Write $m=\sqrt s$ and let $Z_t=\int e^{-2tm}\thinspace d\sigma(s)$. Under the corresponding probability the mass tends to $M$ by positivity and the Laplace principle. At fixed $m>0$,

$$
  t^{7/2}\int_0^\infty p^6 e^{-2t(E-m)}W(E)\thinspace dp
            \longrightarrow W(m)\int_0^\infty y^6 e^{-y^2/m}\thinspace dy .
$$

The limit is uniform on compact positive mass intervals. Put $p=y/\sqrt t$ and use $2t(E-m)=2y^2/(E+m)$. For $t\ge h$ this is at least $2y^2/(2m+y/\sqrt h)$. The resulting integral is bounded by a fixed polynomial in $1+m$ times $C_h e^{-2hm}$ using the bound on $W_1$ and splitting at $y=m\sqrt h$. This gives the domination also used in §1. The squared norm of (2) divided by $4\pi Z_t$ tends to $W(M)+W_1(M)$ by the normalized lower profile and the exact normalization of the upper one. The mixed integral divided by $4\pi Z_t$ and multiplied by $t^{7/4}$ has only the lower-band contribution in the limit. The upper one is exponentially small for masses in any compact interval bounded away from infinity. For the tails use Cauchy–Schwarz and the preceding polynomial bound. The limit of the mixed integral is

$$
       W(M)\thinspace 
       \frac{\int_0^\infty y^6 e^{-y^2(1/M+1/m_0)/2}\thinspace dy}
            {(\int_0^\infty y^6 e^{-y^2/m_0}\thinspace dy)^{1/2}} .
$$

Dividing the squared result by the two norm limits gives (5) since the Gaussian moment scales with the seventh power of the length. At a zero edge the left side in (4) tends to zero, so (3) gives a zero limiting captured fraction as well.

## 4. Implementing the probe on the physical readings

The mass multiplier in (2) may be evaluated by finite sums of **ordinary forward time translates and spatial translates** in the reflected space. This uses the same local Wilson label at every placement. At fixed $t$ use the finite measure $v(E)^2 d\mu$ of [the stress calculation](spatial-stress-bound.md#1-the-invariant-mass-intensity-of-the-wilson-reading), with the stronger weight $B_h^{-1}$ as well. The stronger measure is finite by exponential damping and the same shell estimate near zero. For $x=e^{-hE}$ on $[0,1]$, the multiplier

$$
     \exp[-t\sqrt{[h^{-2}\log^2 x-p^2]_+}]\thinspace [f_t(p)+r_t(\sqrt{[h^{-2}\log^2 x-p^2]_+})\phi(p)]
$$

is continuous up to $x=0$ with value zero, apart from the chosen radial cutoff. Smooth that cutoff first in $L^2$ of the stronger measure. Spatial momentum has an absolutely continuous marginal there. On a sufficiently large spatial frequency cube the multiplier extends continuously and periodically by zero. Approximate by polynomials in $x$ and Fourier polynomials in momentum. Choose the period of the latter from the allowed dense grids. The extra periodic images cost only the high-momentum tail of the stronger measure times the bounded approximation amplitude. This proves simultaneous approximation in ordinary and inverse norm. Polynomial powers are forward displacements through integer multiples of $h$. Each finite list passes through [the original antipodal reflection](transfer.md#the-finite-operator) and matching before the approximation is tightened. There is no need to change the action or use a parameter-dependent bare label. The inverse-form bound in (4) is established on the limiting probe itself.

The positive estimate (4) asks for one normalized overlap on an unbounded sequence. It accommodates a continuous edge via a known linear combination of readings. The remaining task is to prove a positive lower bound on that overlap in the actual Wilson theory without assuming $M>0$. Formula (5) determines its sensitivity under a positive edge and does not supply that input.
