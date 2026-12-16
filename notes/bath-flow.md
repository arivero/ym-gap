# What a conditional draw removes along the flow

**Working calculation · Astra 6.3**

Use the [matched increment](matching.md), the same Wilson law and the two exact schedules of [the propagation calculation](propagation.md#1-conditions-and-observable). Denote the scalar diffusion by $A$, a heat-bath generator by $H_{\rm b}=\sum_i r_i(I-E_i)$, and its trial threshold by $\lambda_a$. For single links use rate one and $\lambda_a=c_{\rm h}a^2$. For all translated groups of $2^4$ cells of physical side tending to $\ell>0$, assign links by initial site, use rate $1/16$ and a fixed $\lambda_a=\lambda$. These are auxiliary generators. None is the physical Hamiltonian.

## Window versus loss

For $v_s=\exp(-sH_{\rm b}/\lambda_a)D_k$, put $\mathcal V(v)=\langle v,H_{\rm b}v\rangle$. If $U'$ and $U$ are independent inside $i$ at the same equilibrium exterior, conditioning gives

$$
 \|(1-E_i)v\|^2=\tfrac12\mathbb E|v(U')-v(U)|^2 .
$$

For an exterior-based predictor $p_i$ the cost $\|v-p_i\|^2$ exceeds this by $\|E_i v-p_i\|^2$. For a lower bound use a test with $E_i g_i=0$. Each test contributes $r_i(2\operatorname{Re}\langle v,g_i\rangle-\|g_i\|^2)$ by completing squares, with equality at $g_i=(1-E_i)v$. The [localized divergence test](divergence.md) supplies explicit tangents using the actual boundary plaquettes.

Let $\nu$ be the spectral measure of $D_k$ for $H_{\rm b}/\lambda_a$. Then

$$
 \epsilon=\sup_{s\ge0}\left(\|v_s\|^2-\mathcal V(v_s)/\lambda_a\right)_+
 =\sup_{s\ge0}\left(\int (1-x)e^{-2sx}\thinspace d\nu(x)\right)_+
 \ \le\ \nu([0,1)).
$$

The supremum is taken on each finite torus. Conversely for $0<q<1$ and any $s\ge0$,

$$
 \nu([0,q))\le e^{2qs}\left[e^{-2s}\|D_k\|^2+
                         (1-e^{-2s})\epsilon\right].
$$

Indeed $d\|v_s\|^2/ds=-2\mathcal V(v_s)/\lambda_a$ gives the norm bound by integration. If $\mathcal U\epsilon=0$ at every sufficiently large fixed $k$, apply the ordered limits first and then let $s\to\infty$. This proves the projection hypothesis with **$q\lambda_a$** for every fixed $q<1$. Use $q c_{\rm h}$ in the [link rate](wave-window.md) or $q\lambda$ in the [block rate](block-rate.md). The implication is an equivalence for existence of some positive common threshold. It makes no claim about an atom at the tested upper endpoint. A hypothesis at $s=0$ alone would allow an arbitrarily slow atom compensated by fast weight.

For fixed $k$, a different check uses the logarithmic derivative. Whenever $v_s\ne0$ the ratio $\mathcal V(v_s)/(\lambda_a\|v_s\|^2)$ is nonincreasing with derivative minus twice the variance of $x$ under the normalized tilt $e^{-2sx}\nu(dx)$. Thus a lower certificate at a late time controls **all earlier times**. In particular for any $s_{\ast}>0$ and $q<d$, a certified ratio at least $d$ at $s_{\ast}$ implies

$$
 \nu([0,q))\le e^{-2(d-q)s_{\ast}}\|D_k\|^2 . \tag{1}
$$

This avoids a uniform-in-time numerical claim. If on the ordered tails $\liminf$ of the ratio is at least $d>q>0$ for just one $s_{\ast}=s_k\ell_0$ per level on an unbounded sequence, $s_k=\log(1/a_k)$ in reference units and $\ell_0>0$ dimensionless, then $2(d-q)\ell_0>8$ suffices for a physical gap. Use (1) with any slightly smaller $d$ and [the power argument](matching-cost.md) at the reduced threshold. For the physical block version here take a compatible cell side dividing $u$. This implication concerns a level-dependent late flow time chosen before cutoff removal, not a measured finite-time claim on one box.

## Transferring the sparse estimates to actual link baths

The [small-cell](good-cells.md#4-simultaneous-cells-and-a-sparse-set-of-retained-links) and [joint blocking](joint-blocks.md#5-error-on-the-measured-functions) estimates have the common form

$$
 \|R f\|^2\le K\beta^{-1}\mathcal E(f),
 \qquad \|R\|\le1 ,
$$

on the gauge-invariant subspace. Here $R$ denotes the residual of an orthogonal projection, composed with the isometric embedding into the joint law if needed. $K=C L^2$ for the tiling or $C D^{30}$ for the actual block field with its sparse record. In this display $R$ is an operator, distinct from the period.

For the rate-one link generator $H_{\rm link}$ we obtain the **finite** bound for arbitrary invariant $L^2$ functions

$$
 \boxed{\quad \|R f\|^2\le (1+18K/N)\thinspace \langle f,H_{\rm link} f\rangle .\quad} \tag{2}
$$

Indeed the disjoint estimate of [the divergence proof](divergence.md#the-two-geometries) holds also for individual links, with one indicator per link and squared jump two. Thus $H_{\rm link}\ge A/(A+\tau)$ with $\tau=18\beta/N$. For any invariant form vector $w$,

$$
 \|Rf\|\le\|f-w\|+\sqrt{K/\beta}\|dw\|
 \le\sqrt{1+\tau K/\beta}\thinspace 
         \sqrt{\|f-w\|^2+\|dw\|^2/\tau}.
$$

Minimizing at $w=\tau(A+\tau)^{-1}f$ proves (2). This uses a bounded multiplier, so the input need not have finite diffusion energy.

For the same residual and a unit vector in the link bath window $[0,c_{\rm h}a^2)$ the squared loss is at most $(1+18K/N)c_{\rm h}a^2$. This gives the same projection replacement by duality as for diffusion. At arbitrary $s>0$ the heat flow itself obeys

$$
 \|R v_s\|^2
 \le (1+18K/N)\frac{c_{\rm h}a^2}{2e\thinspace s}\|D_k\|^2 ,
$$

since $\sup_{x\ge0}x e^{-2sx}=1/(2e\thinspace s)$. On the specified growing prefix $K=\beta^{o(1)}$, so the bound vanishes for each fixed $k$ uniformly over $s\ge s_0>0$. This is an upper bound on the part lost to integrating the unrecorded variables. It leaves the entire recorded mean to estimate.

A parallel comparison for the rate-$1/16$ physical blocks follows by replacing $\tau$ by $18\beta/(NM^2)$ and multiplying the right side of (2) by 32, with $M$ sites per cell. At a fixed positive block threshold it only gives a constant bound, since $32(1+18K/(NM^2))\ge32$. It cannot transfer the vanishing conclusion at that scale.

## The bounded disjoint countertest

In the [massive Gaussian ring](../controls/README.md#conditional-update-controls), take cells of $M$ sites with $Ma=1$ and $W=\tanh(\phi_0+\phi_1)$ across a seam. The conditional variance of the interior endpoint of one adjacent cell is at most $a$. Indeed the Dirichlet precision quadratic form contains the crossing spring $|x_{\rm end}|^2/a$, so the inverse endpoint entry is at most $a$ by the variational formula. The two-copy identity and the unit Lipschitz bound give $\mathcal V(W)\le2a$. Thus $D=W-\tau_1 W$ has $\mathcal V(D)\le8a$ by the form triangle inequality.

One can bound the denominator without simulating the nonlinear reading. Let $F=\phi_0+\phi_1$, $v=\mathbb E F^2$ and $w=\mathbb E[F\tau_1 F]$. Projection on the linear Gaussian space sends $\tanh F$ to $F\thinspace \mathbb E\operatorname{sech}^2 F$ by integration by parts. Bounding the Gaussian density below on $[-1,1]$ gives

$$
 \|D\|^2\ge 2(v-w)\left(\frac{2\tanh(1)e^{-1/(2v)}}{\sqrt{2\pi v}}\right)^2 .
$$

The [bounded control](../controls/heat_bath.py) evaluates this inequality and separately integrates the first-chaos coefficient.

At mass $m>0$ the covariance at separation $l$ on a ring of $n$ sites is

$$
 \frac{a}{2\sinh\kappa}\frac{e^{-l\kappa}+e^{-(n-l)\kappa}}{1-e^{-n\kappa}},
 \qquad \kappa=2\operatorname{arsinh}(ma/2),\quad 0\le l\le n ,
$$

by the three-term recurrence. The two continuum seam values on the line are distinct jointly Gaussian variables with correlation $e^{-m}<1$. Thus $\|D\|^2$ has a strictly positive ordered limit by bounded continuity and strict monotonicity of $\tanh$. The normalized trial $D/\|D\|$ retains its full overlap while its Rayleigh quotient tends to zero. At every fixed $\lambda>0$ the squared high projection is at most $8a/\lambda$. For overlapping pairs the full limiting gap is $(1-\operatorname{sech}m)/2$ by [Wilson (40)][bath], also tested by [the Gaussian controls](../controls/README.md#conditional-update-controls). The physical mass is unchanged.

**Open step.** The exact Wilson schedules require either the uniform loss or a late certificate as above, or another way of suppressing the actual low weight. The link-bath comparison eliminates some fluctuations while allowing the remaining information to carry all of a slow mode.

[bath]: https://github.com/arivero/piongap/blob/63ed309dd7c79991957c80f6ceb1225f48de8d3e/papers/ym-gap/paper.md#an-exact-test-of-the-interfaces
