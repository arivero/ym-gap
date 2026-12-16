# How much slow weight does a separated correlation require?

**Working calculation · Astra 6.3**

Use the [fixed Wilson history and matched increment](matching.md), with the ordered limits of [the propagation calculation](propagation.md#1-conditions-and-observable). For link diffusion set $\lambda_a=c\beta a^2$, $J=3\beta/N$ and $\gamma=\sqrt{2cN/3}$. For independent exact rate-one link updates use $\lambda_a=c_{\rm h}a^2$, $J=3$ and $\gamma=\sqrt{2c_{\rm h}/3}$. Take $\gamma>0$. Write $A$ for the chosen generator. The following estimate needs **no spectral gap assumption**.

Let $F,G$ be centered $L^2$ cylinders on the tori with bounded norms on the tails, and with midpoint link times at lattice distance $r$ satisfying $ar\ge L-o(1)$ for some fixed $L>0$. For fixed delay, it suffices to have this separation on the large-period tail. Put $S=\mathbf1_{[0,\lambda_a)}(A)$ and $\mathcal U=\limsup_R\limsup_a$. Then

$$
 \boxed{\quad
 \mathcal U|\langle F,G\rangle|
 \le h\thinspace \mathcal U(\|F\|\|G\|)
 +(1-h)\thinspace \mathcal U(\|SF\|\|SG\|),\qquad h=\operatorname{sech}(\gamma L).
 \quad} \tag{1}
$$

For the matched reading take $F=\tau_{-nu}\Theta D_k$ and $G=D_k$, real, at fixed $k$. The two norms and the two slow norms agree by translation and reflection. With $d=h_{\rm grid}$, $u=2h_{\rm grid}$, and the supports lying strictly inside their centered cells, $L=nu+h_{\rm grid}$ works on sufficiently large tori. In particular with $e_{k,n}^{a,R}=\langle F,G\rangle$,

$$
 \mathcal U\|SD_k\|^2
 \ \ge\
 \frac{[\mathcal U|e_{k,n}^{a,R}|-h\mathcal U\|D_k\|^2]_+}{1-h}.
 \tag{2}
$$

This bound is on the actual projection in the question. It can be zero. The usable comparison is between a separated reading and the same reading's unreflected squared norm. There is no claim that the right side is positive at small $c$.

## An exact cosine identity in the limit

Extract ordered limits of the cross measures
$\mu_{a,R}(I)=\langle F,\mathbf1_I(A/\lambda_a)G\rangle$ on the compactification $[0,\infty]$. First extract at fixed period, then along the prescribed increasing periods. Variation is bounded by $\|F\|\|G\|$ by Cauchy–Schwarz on partitions. We may choose the limits realizing the upper limit on the left of (1). Write $\mu$ for the limiting complex measure and $e=\int d\mu$ for the corresponding scalar pairing.

For real $z>1$ take the finite [weighted inverse estimate (3)](propagation.md#2-a-finite-inverse-between-two-supports) at shift $\lambda_a(z^2-1)$. The multiplier is continuous on the compactification, with value one at infinity. Since $\sqrt{2\lambda_a/J}/a=\gamma$, for every $0<\theta<1$ the result is

$$
 \left|\int\frac{x}{x+z^2-1}\thinspace d\mu(x)\right|
 \le \frac{\mathcal U(\|F\|\|G\|)}{1-\theta}
       \exp[-\sqrt\theta\thinspace \gamma L\sqrt{z^2-1}]. \tag{3}
$$

Each $z$ is held fixed through both limits. Taking $z\to\infty$ in (3) and using dominated convergence gives $\mu(\{\infty\})=0$. Only the limiting **cross measure** has been tested. There may still be escaping diagonal mass.

Define the continuous function on $t\ge0$

$$
 H(t)=e\cosh t-\int\cos(t\sqrt{x-1})\thinspace d\mu(x),
$$

where the cosine for $x<1$ is $\cosh(t\sqrt{1-x})$. It has growth at most $O(e^t)$. Its Laplace transform for real $z>1$ is exactly

$$
 \int_0^\infty e^{-zt}H(t)\thinspace dt
 =\frac{z}{z^2-1}\int\frac{x}{x+z^2-1}\thinspace d\mu(x). \tag{4}
$$

This follows by integrating the cosine against the exponential for each $x$, justified by the uniform $\cosh t$ bound.

Here is the support step for a signed or complex transform. Push $e^{-2t}H(t)\thinspace dt$ forward by $y=e^{-t}$ to a finite measure $\sigma$ on $[0,1]$. By (3)–(4) its moments at integers $m\ge0$ have moduli bounded by $C_\theta b^m$, with $b=\exp(-\sqrt\theta\thinspace \gamma L)$, using $z=m+2$. Its Cauchy transform
$\int(w-y)^{-1}d\sigma(y)$ has a Laurent series with those moments as coefficients at infinity. The series converges for $|w|>b$, continuing the transform through the entire real interval $(b,\infty)$. Indeed it agrees with the transform in the upper and lower parts of this exterior domain by analytic uniqueness. For a smooth compact test there, subtract the values below and above the line at distance $\epsilon$ and divide by $2\pi i$. The result integrated against the test tends to zero by continuation. It also tends to the test integral against $\sigma$ since the difference kernel is $\epsilon/[\pi((w-y)^2+\epsilon^2)]$ for real $w$. Hence $\sigma$ vanishes there. By continuity $H(t)=0$ up to $\sqrt\theta\thinspace \gamma L$. Letting $\theta\uparrow1$ proves

$$
 e=\int\frac{\cos(t\sqrt{x-1})}{\cosh t}\thinspace d\mu(x),
 \qquad 0\le t\le\gamma L . \tag{5}
$$

This identity lives after the two physical limits. No finite-lattice wave equation in spacetime, or uniform-in-$z$ lattice expansion, was assumed.

## Retaining the slow part

At $t=T=\gamma L$ the multiplier has modulus at most $h$ on $[1,\infty)$ and at most one everywhere. One can retain the norms of the two complementary parts separately. Define $H_F=(1-S)F$ and $H_G=(1-S)G$. Then

$$
 \mathcal U\big(
 |\langle F,G\rangle|-\|SF\|\|SG\|-h\|H_F\|\|H_G\|\big)_+=0 . \tag{6}
$$

To see this, extract the limits realizing the upper limit of the positive part, including limits of the four bounded norms. Apply (5) to that same subsequence. Multiply its integrand by a continuous cutoff in $[0,1]$ in **value**, equal to one for $x\le B$ and zero for $x\ge 2B$ with $B>1$. The product is continuous on the compactification, so its limiting integral is bounded by the extracted limit of $\|SF\|\|SG\|+h\|H_F\|\|H_G\|$ using the spectral theorem at the finite cutoffs. Let $B\to\infty$ in the limiting integral. The cross measure has no atom at infinity, so (5) gives (6). The endpoint $1$ belongs to the high part even when mass converges there from below. Cauchy–Schwarz on the two component norms now gives (1). For identical component norms on the two sides this also bounds the ordered upper limit of
$[(|e_{k,n}^{a,R}|-h\|D_k\|^2)/(1-h)]_+$
by $\mathcal U\|SD_k\|^2$, keeping correlated cutoff fluctuations together.

Besides proving the full rate with a nonzero error, (5) explains why one cannot read an auxiliary spectral cutoff directly from vacuum energy. The limiting **signed** cross measure may cancel between frequencies. On removing the slow part, (1) gives the same exponential rate as the independent half-plane proof in [the propagation calculation](propagation.md#3-recovering-a-stronger-rate-in-the-mesh-limit).

### A check with equality

A signed measure supported entirely on $[1,\infty)$ can saturate the high-frequency coefficient $h$. Fix $T>0$. Expand the even function $\cosh t$ on $[-T,T]$ in the cosine basis with frequencies $m\pi/T$. Integration twice, or direct integration, gives

$$
 \cosh t=\frac{\sinh T}{T}
 +\frac{2\sinh T}{T}\sum_{m\ge1}
       \frac{(-1)^m\cos(m\pi t/T)}{1+(m\pi/T)^2}.
$$

The series is absolutely convergent and agrees also at the endpoints. Place those coefficients at $x_m=1+(m\pi/T)^2$. The total mass is one by evaluation at zero and the total variation is $\cosh T$ by evaluation at $T$. After normalization to unit variation (5) holds through $T$ with $e=\operatorname{sech}T$. Even adding a positive atom at zero to this normalized measure in a convex mixture saturates the linear interpolation of the two bounds. This checks optimality for the window identity alone. It does not construct a slow Wilson mode.
