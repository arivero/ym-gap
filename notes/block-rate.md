# A larger physical rate for exact overlapping blocks

**Independent calculation · Astra 6.3**

Fix the [same Wilson history and matched time difference](matching.md). Use every translated group of $2^4$ cells of physical cell side $\ell_a\to\ell>0$, one conditional draw of all its links at rate $1/16$, links assigned by initial site. Write $A$ for the sum of rates times the complementary conditional projections. The generator is bounded on each finite torus. Its norm need not stay bounded as the volume grows.

## Result

Let $\lambda>0$ be a fixed auxiliary threshold. Define

$$
 \begin{split}
 P(\alpha)&=\frac{108(\cosh\alpha-1)+198(\cosh(\alpha/2)-1)}{16},
 \qquad a(z)=P^{-1}(z)\quad (z\ge0),\\
 K_x(y)&=\frac{\sin(2x)}{\pi(\cosh(2y)+\cos(2x))},\\
 \kappa(\lambda)
 &=\sup_{s>1}\int_{\mathbb R}
 K_{\arcsin(1/s)}(y)\thinspace a\negthinspace \left(\lambda(s^2\cosh^2 y-1)\right)\thinspace dy .
 \end{split} \tag{1}
$$

This is a one-variable optimization. For **any** $0<\kappa'<\kappa(\lambda)$, centered cylinders $F,G$ with distance $r$ in the block time labels of [the finite inverse](propagation.md#2-a-finite-inverse-between-two-supports) satisfy

$$
 |\langle F,G\rangle|
 \le C_{\kappa',\lambda}\left[
    e^{-\kappa' r}\|F\|\|G\|+\|S F\|\|S G\|\right],
 \qquad S=\mathbf1_{[0,\lambda)}(A). \tag{2}
$$

This holds on each finite compatible torus, with a constant independent of the volume, mesh and number of links in the cylinders. The slow error enters linearly in the product of the norms. The high- and low-frequency measures can have either sign.

Under the [vanishing slow-weight hypothesis](propagation.md#1-conditions-and-observable) for just the actual increment at one placement, (2) gives

$$
 M_{00}\ge\frac{\kappa(\lambda)}{2\ell},
 \qquad \Delta\ge\frac{\kappa(\lambda)}{4\ell}.
 \tag{3}
$$

The second conclusion uses the [charge comparison](charge.md). The improvement over the adjustable shift is strict for every $\lambda>0$. Indeed at $s=\sqrt2$ the kernel is $1/(\pi\cosh(2y))$, of integral $1/2$, and the argument of $a$ is $\lambda\cosh(2y)$. With $J=315/32$,

$$
 \kappa(\lambda)>\tfrac12 a(\lambda)
 \ \ge\ \tfrac12\operatorname{arcosh}(1+\lambda/J).
$$

The last inequality uses $P(\alpha)\le J(\cosh\alpha-1)$.

## Finite input

Give the update at anchor $z$ time label $z_4/2$ in cell units. For a common plaquette its two relevant initial sites differ by at most one positive and one negative coordinate step. A difference of block offsets in $\{0,1\}^4$ can add at most one per coordinate, so at most one coordinate of an interacting pair of anchors can equal $+2$, and at most one can equal $-2$. Intersecting updates obey the same restriction. At time offsets $\pm2$ there are at most 54 spatial choices per sign, at $\pm1$ at most 99. The remaining matrix terms after the projection cancellation have norm at most $1/16$. Keeping both hyperbolic costs in the [weighted inverse proof](propagation.md#2-a-finite-inverse-between-two-supports) gives the Hermitian perturbation bound $P(\alpha)$, hence for $0<\theta<1$ and real $w>1$,

$$
 \left|\int\frac{x}{x+w^2-1}\thinspace d\mu(x)\right|
 \le\frac{V}{1-\theta}\exp[-r\thinspace a(\theta\lambda(w^2-1))],
 \qquad
 \mu(I)=\langle F,\mathbf1_I(A/\lambda)G\rangle .
 \tag{4}
$$

Here $V=\|F\|\|G\|$ and $\delta=\|SF\|\|SG\|$. By Cauchy–Schwarz on spectral partitions, $|\mu|([0,\infty))\le V$ and $|\mu|([0,1))\le\delta$.

Unlike the link scaling in [the wave calculation](wave-window.md), the large-shift exponent in (4) grows logarithmically in $w$. We can use the full line of real shifts via a strip. The main complication is that slow weight puts poles in the interior, potentially up to the evaluation point.

## A bounded analytic weight

Choose $0<\epsilon<1/2$, $B>0$ and $s>1-\epsilon$. Map $0<\operatorname{Re}\zeta<\pi/2$ by $w=\epsilon+s\sin\zeta$. The left boundary has $\operatorname{Re}w=\epsilon$, the right has $w=\epsilon+s\cosh y>1$ with $y=\operatorname{Im}\zeta$. The point $w=1$ lies at $x_s=\arcsin((1-\epsilon)/s)$. Define the even right boundary data

$$
 U_s(y)=\min\left\{B,\ a\left(\theta\lambda[(\epsilon+s\cosh y)^2-1]\right)\right\}
$$

and take

$$
 g_s(\zeta)=\frac1\pi\int_0^\infty U_s(y)
          [\tan(\zeta+iy)+\tan(\zeta-iy)]\thinspace dy .
$$

The paired integrand decays exponentially on compact subsets of $|\operatorname{Re}\zeta|<\pi/2$. This gives an analytic function, real and odd on the real axis. At $\zeta=x+it$ in the right strip its real part is $\int_{\mathbb R}K_x(t-y)U_s(y)\thinspace dy$. The kernel has mass $2x/\pi$ by the substitution $\tanh y$. Its mass away from any neighborhood of zero tends to zero as $x\uparrow\pi/2$. Thus the real part is between zero and $B$, tends to zero on the left and to $U_s(t)$ on the right, locally uniformly along the edges.

Maximize $g_s(x_s)$ over $s>1-\epsilon$, holding $\epsilon,\theta,B$ fixed. The continuous positive objective tends to zero at both ends. At infinity use the kernel mass. At $s\downarrow1-\epsilon$ use concentration of the kernel and $U_{1-\epsilon}(0)=0$. Fix a maximizer, denote its value by $K>0$, and put $W(w)=\exp(rg_s(\zeta))$ on the image of the strip. The sine is injective there, and the same formula extends $W$ through the left edge locally.

The key extra property of this maximization is

$$
 |W(p)|\le e^{r K}\qquad(0\le p\le1),\qquad W(1)=e^{rK}. \tag{5}
$$

At $p<\epsilon$ use the real odd extension, well defined since $s>\epsilon$. At $p=\epsilon$ the exponent is zero. For $p>\epsilon$ let $x=\arcsin((p-\epsilon)/s)$. Then $x=x_{s'}$ for $s'=s(1-\epsilon)/(p-\epsilon)\ge s$. As $U_{s'}\ge U_s$, positivity of the kernel gives $g_s(x)\le g_{s'}(x_{s'})\le K$. This bounds the weights of **all** the slow poles by the weight at the desired reading.

## Removing the poles

For each $0\le x<1$ put $p=\sqrt{1-x}$. Consider the analytic function of $\zeta$ given by

$$
 H(\zeta)=\frac1{(1+w)^2}
 \left[
 W(w)\int_{[1,\infty)}\frac{x}{x+w^2-1}\thinspace d\mu(x)
 +\int_{[0,1)} x\thinspace \frac{W(w)-W(p)}{(w-p)(w+p)}\thinspace d\mu(x)
 \right]. \tag{6}
$$

The divided difference uses the derivative at $w=p$. The possible $x=0$ term is identically zero. Local analyticity under the integral follows from these removable singularities, $\operatorname{Re}w\ge\epsilon$ and finite variation. The high part is bounded before multiplication by $W/(1+w)^2$ by $V(1+|w^2-1|/\epsilon^2)$, from the two imaginary roots of the denominator. For fixed $r$ the whole function is bounded throughout the strip. Indeed the only possible small factor $w-p$ occurs near the compact segment $[\epsilon,1]$ in the analytic domain or its left extension, where the divided difference is bounded.

On the right edge, group both $W(w)$ terms back together and use (4). The factor $e^{rU_s(y)}$ cancels at most the available decay. The subtracted term costs at most $e^{rK}\delta$ by (5) and $0\le x/(w^2-1+x)\le1$. On the left edge $|W|=1$, so the high part costs $C_\epsilon V$. The low part costs $C e^{rK}\delta$. In detail, $|w+p|\ge\epsilon$. When $w$ on the left edge is close to $p$, both are close to $\epsilon$. On a fixed complex disk about $\epsilon$ we have $\operatorname{Re}g_s(\zeta(w))<K/2$ by analyticity and the zero value there. The Cauchy estimate on a smaller disk bounds the divided difference by $C e^{rK/2}$. Away from this case use (5) and a fixed positive lower bound on $|w-p|$.

Apply the maximum principle to $H$ to obtain $|H|\le C(V+e^{rK}\delta)$ throughout. One proof uses the boundedness for each fixed $r$, multiplies by $e^{\nu\zeta^2}$ on expanding rectangles and lets $\nu\downarrow0$. The locally uniform limits for the modulus of $W$ suffice for the vertical edge estimates. At $w=1$ the first term inside the brackets of (6) is $e^{rK}\mu([1,\infty))$ and the second has modulus at most $2e^{rK}\delta$. Add the low mass at cost $\delta$. This proves (2) with exponent $K$.

Given $\kappa'\lt \kappa(\lambda)$, first choose a fixed $s>1$ in (1) giving more than $\kappa'$. Sending $\epsilon\downarrow0$, $\theta\uparrow1$ and $B\to\infty$ makes its strip integral converge to that value. At fixed $s$, the tails are bounded by $C_s(1+|y|)e^{-2|y|}$ for parameters sufficiently close to their limits. The maximized $K$ is at least this fixed $s$ value for the chosen parameters. This proves (2) for every stated exponent.

## Size and use of the bound

The exponent in (1) has the small-threshold limit

$$
 \lim_{\lambda\downarrow0}\frac{\kappa(\lambda)}{\sqrt{2\lambda/J}}=1 .
$$

Indeed $P(\alpha)\ge J\alpha^2/2$, with equality to leading order at zero. For $x=\arcsin(1/s)$, $\int_{\mathbb R} K_x(y)s\cosh y\thinspace dy=1$ by substituting $\sinh y$. Thus the quotient is at most one. At fixed $s$ dominated convergence gives a lower limit at least $\sqrt{1-s^{-2}}$, using $\sqrt{s^2\cosh^2 y-1}\ge\sqrt{1-s^{-2}}s\cosh y$. Let $s$ grow. This check also gives finiteness of (1). For direct quadrature one may use

$$
 \frac2\pi\int_0^{\arctan(1/b)}
 a\negthinspace \left(\frac{\lambda b^2}{\cos^2 t-b^2\sin^2 t}\right)dt,
 \qquad b=\sqrt{s^2-1},
$$

for the integral in (1), by $\tanh y=b\tan t$. The logarithmic endpoint singularity is integrable. The supremum states the best rate obtained by this strip construction. Optimality for the Wilson law is open.

For the matched difference, take $F=\tau_{-nu}\Theta D_k$ and $G=D_k$ as in [the propagation calculation](propagation.md#3-recovering-a-stronger-rate-in-the-mesh-limit). At fixed $k,n$ one has $r\ge nu/(2\ell_a)-O(1)$ on the tails, with the allowance uniform for large $k$. The other low norm costs at most $\|D_k\|$. If the low weight of $G$ vanishes at fixed $k$ after mesh refinement and then period growth, (2) gives a rate of $\kappa'/(2\ell)$ at all delays. The [positive moment and phase arguments](propagation.md#4-removing-c_k-and-matching-the-two-cells) remove the constant before taking $k\to\infty$. Sending $\kappa'$ to the supremum gives (3).

If the cell side divides $u$, the real even label at $d=u/2$ has $\Theta D_k=-\tau_{-2u}D_k$ and the schedule commutes with the required translations. Consequently the two low norms agree. Under the [power hypothesis](matching-cost.md) $w_k\le e^{-\delta_0 s_k+o(s_k)}$ on an unbounded subsequence and $V_k\le e^{v s_k+o(s_k)}$, (2) gives

$$
 M_{\ast}\ge\frac{\kappa(\lambda)}{2\ell}\frac{\delta_0}{v+\delta_0}.
$$

As in the link case, this uses fixed $k$ positive moments before matching. The small-threshold weight of the actual increment and the uniform control of conditional means along the heat flow remain unresolved.
