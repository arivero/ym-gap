# How spread out must a successful tangent be?

**Working calculation · Astra 6.3**

The [proposed test](../NEXT_STEPS.md#1-measure-the-loss-as-the-boundaries-move) uses a Wilson link tangent $z$ with full adjoint $Z=d_\omega^{\ast} z$. The [smooth pullback](sharp-pullback.md) now constructs such gradients from actual retained observations through a growing number of steps. We can decide the test for an entire class, with no restriction on the coefficients, nonlinearities or number of derivatives in the class.

* At **each fixed depth**, a test confined to a shrinking spatial box gives zero in the physical limits.
* Even a **fixed physical spatial box** gives zero as the depth increases.
* These conclusions hold for the optimum over a whole trial space supported there, for tangents on the fine slices and for the smooth pullback gradients. They also allow arbitrary extent in Euclidean time.

The restriction is on spatial correlations of the **adjoint**, for which spatial locality of the tangent is one sufficient condition. Just specifying the link components on which a vector field is nonzero does not confine its field dependence. Below we give the full optimization over translated copies that escapes this restriction.

## A uniform inequality on the actual Wilson measure

Let $g=\widehat G_j$ and set

$$
 \|z\|_\tau^2=\|d_\omega^{\ast}z\|^2+\tau\|z\|^2,\qquad
 b_j(z)=|\langle g,Z\rangle|^2/\|z\|_\tau^2.
$$

The same argument applies to the rate-one draws with their gradient, adjoint and shift. Use spatial translations $U_y$ on an allowed grid of step $l$ dividing $h$, including $l=h$. Write $\Lambda=(\mathbb Z/(R/l)\mathbb Z)^3$. Define

$$
 K_l(Z)=\sum_{y\in\Lambda}
            \frac{|\langle Z,U_y Z\rangle|}{\|Z\|^2}.
$$

We can omit the case $Z=0$ since then $b_j(z)=0$. If $P_B$ is the spatial spectral projection on a phase set $B$, the finite inequality is

$$
 \boxed{\quad
   \sqrt{b_j(z)}
      \le\sqrt{K_l(Z)\thinspace \frac{\#(B\cap\widehat\Lambda)}{|\Lambda|}}
            +\|(1-P_B)g\| .
 \quad}                                                         \tag{1}
$$

Indeed the normalized spectral weight of $Z$ at each character is the Fourier sum of its normalized autocorrelation divided by $|\Lambda|$. Bound each by $K_l(Z)/|\Lambda|$, split the pairing into two orthogonal bands and use $\|Z\|\le\|z\|_\tau$.

If the varying links and the data read by the tangent all lie in a spatial cube of physical side $D$, the divergence reads only that cube and one plaquette neighborhood. This follows from the drift term for diffusion, or conditioning one link on its staples for draws. For a translate disjoint from the varying links the pairing vanishes by adjointness. Equivalently $Z$ has conditional mean zero given the exterior of the varying links. Thus $K_l(Z)$ is bounded by the number of grid translates meeting the enlarged cube, at most $(3+2(D+4a)/l)^3$ on large-period tails. When $D+4a<l$, only the zero translate contributes and $K_l(Z)=1$. No union bound on the number of links in a box enters (1).

## Shrinking and fixed spatial boxes

Take for $B$ the ball of phase radius $\delta\le\pi$. Its asymptotic fraction of the finite grid is $\delta^3/(6\pi^2)$. The antipodal upper bound after projection, exactly as in [the spatial distribution calculation](loss-averages.md#resolving-the-moving-mean-by-spatial-momentum), gives

$$
 \mathcal U\|(1-P_B)g\|^2
 \le \frac{\displaystyle\int_{|\mathbf p|\ge\delta/l}
               e^{-2jhE}\thinspace d\Pi}{\mathcal L A_j}.                  \tag{2}
$$

Here $A_j=\|G_j\|^2$ and $\Pi$ is the positive [physical increment measure](interior.md#how-the-spatial-momentum-is-read-on-a-torus). A phase outside the ball has no lift closer to zero. For each fixed finer allowed $l$ the Fourier coefficients are still separated grid readings with the same label and same time placements. One can first match on sufficiently fine levels for that grid at each finite list, or use the literal separated convergence directly. In particular (2) requires no regularity of lattice links under continuously varying translations.

For a shrinking spatial cube, keep $\delta,l$ fixed through both physical limits. Eventually $K_l=1$. At fixed $j$, let $l\downarrow0$ through the allowed spacings in (2). The tilted measure is finite and $\mathcal L A_j>0$, so the second term in (1) vanishes in this comparison. Finally let $\delta\downarrow0$. This proves the first assertion, with a supremum over **all** the supported tangents taken inside the limits.

For the other assertion take $l=h$. Write $s=hM_{\ast}$ and

$$
       d_j=\log(e_0/\mathcal L A_j)-2js\ge0,\qquad d_j=o(j)
$$

by [directional (4)](directional.md#exact-rate-in-both-ordered-limits). The shell relation gives $hE\ge\sqrt{s^2+\delta^2}$ in (2). We obtain

$$
 \limsup_R\limsup_a \sqrt{b_j(z)}
 \ \le\
 \sqrt{\frac{(\mathcal U K_h(Z))\delta^3}{6\pi^2}}+
       \exp\left[\tfrac12 d_j-j(\sqrt{s^2+\delta^2}-s)\right].       \tag{3}
$$

The bound is uniform under a common bound on $K_h$. Send $j\to\infty$ at fixed $\delta$, then $\delta\downarrow0$. In particular the unweighted upper average obtained using bounded $K_h$ is zero, using the bound on each finite list before averaging.

More quantitatively, suppose the ordered upper limit of $b_j$ is at least $\xi>0$. Put

$$
    t_j=(d_j/2+\log(2/\sqrt\xi))/j,\qquad
    \delta_j=\sqrt{2s t_j+t_j^2}.
$$

For large $j$, $\delta_j<\pi$ and (3) forces
$\mathcal U K_h(Z)\ge(3\pi^2\xi/2)\delta_j^{-3}$.
This applies on any subsequence with the indicated lower bound. The required spatial extent diverges even though the width of one boundary move stays fixed. The unknown $d_j$ precludes a universal power in $j$ from this estimate alone.

## What happens to the optimum?

Let $z_{\ast} =d(A+\tau)^{-1}g$. On the adjoint domain use the inner product of $\|\cdot\|_\tau$. The normal equation reads

$$
       \langle z,z_{\ast}\rangle_\tau=\langle d^{\ast}z,g\rangle,\qquad
       \|z_{\ast}\|_\tau^2=r_j .
$$

For an orthogonal projection $P$ onto any closed trial space in this metric, the best squared quotient is $\|Pz_{\ast}\|_\tau^2$, and the **whole residual** is

$$
 r_j-\|Pz_{\ast}\|_\tau^2=\|(1-P)z_{\ast}\|_\tau^2 .                        \tag{4}
$$

By (1)–(3) a bounded spatial box leaves asymptotically the entire optimum in the residual. This is a relative obstruction on any subsequence where $r_j$ stays bounded below. It does not imply $r_j\to0$. In fact $z_{\ast}$ itself has spatial spectral weights bounded by those of $g$ in the unnormalized $\tau$ metric, by commutation of translations and $A$ and $0\le A/(A+\tau)\le1$. A successful optimal vector must have long correlations.

## Summing translates before normalization

There is a direct constructive alternative. For arbitrary seeds $z^b$, write $Z^b=d^{\ast}z^b$. Include **every spatial translate** on the grid, with free coefficients, and use the exact finite Fourier projections $P_x$, $x\in\widehat\Lambda$, also on tangents. Define

$$
 \begin{split}
 C_{bc}(x)&=\langle P_x Z^b,P_x Z^c\rangle+
                   \tau\langle P_x z^b,P_x z^c\rangle,\\
 u_b(x)&=\langle P_x Z^b,g\rangle .
 \end{split}
$$

With conjugate linearity in the first entry, the optimal value and a maximizing combination are

$$
 \boxed{\quad
  \|P z_{\ast}\|_\tau^2=\sum_x u(x)^\dagger C(x)^+ u(x),\qquad
  Pz_{\ast}=\sum_{x,b}[C(x)^+u(x)]_b\thinspace P_x z^b .
 \quad}                                                        \tag{5}
$$

The Moore–Penrose inverse counts each direction once. The normal equations are consistent since every zero-norm combination is orthogonal to the input. Fourier projections and translates have the same span. For real tests the conjugate phases can be combined back to give real coefficients. For local seeds each entry of $|\Lambda|C(x)$ is a trigonometric polynomial with range bounded by the diameter of the two supports and their separation. This includes the drift and all cross terms. No such locality is assumed for $u$, which uses the [two-copy measurement](resolvent.md#direct-use-on-the-moving-boundaries).

For example, the [sharp pullback](sharp-pullback.md#4-adjoint-and-range-of-the-construction) gives $z^b=dF^b$ with exact $Z^b=A F^b$. A fixed cluster of output bonds or even a cluster of diameter $\exp(O(B^\alpha))$ in native units at the indicated level has shrinking physical support there. Its entire single-cluster trial space fails by (1)–(2). Equations (4)–(5) retain the possibility of a successful sum of translates. Each summand of (5) is at most $\|P_x g\|^2$. Thus the unresolved part of the test after translation is the response **inside narrowing spatial momentum bands about zero**. A fixed nonzero band supplies a calculable kinematic rate but contributes asymptotically nothing to the unfiltered resolvent average.

## A control where translation restores the signal

Use one spatial lattice direction of spacing one, continuous Euclidean time, $h=1$ and a free scalar with energy $E(p)=\sqrt{m^2+4\sin^2(p/2)}$. At $m=0$ take the increment directly, or remove the zero spatial mode before taking the line limit. The prepared mean has coefficient $b(p)=e^{-(j+1)E}(1-e^{-2E})$ on the field at the seam. Translate the seam to time zero. With normalized phase measure $dp/(2\pi)$ its squared norm is $N_j=\int b^2/(2E)$. For the Gaussian gradient with shift $\tau=\pi^2/4$, use a deterministic tangent at one spatial site with time profile $e^{-\gamma |t|}$, $\gamma=\sqrt{m^2+\tau}$. It has value one on the seam. The adjoint's variance is the precision form of the profile, giving Gram multiplier

$$
     C(p)=\int_{\mathbb R}
             \big(|\partial_t e^{-\gamma|t|}|^2+
                (E^2+\tau)e^{-2\gamma|t|}\big)dt
            =\gamma+(E^2+\tau)/\gamma .
$$

Thus the single-site, translated and full quotients in this order are

$$
 \frac{(\int b)^2}{N_j\int C},\qquad
 \frac1{N_j}\int\frac{b^2}{C},\qquad
 \frac1{N_j}\int\frac{b^2}{2\sqrt{E^2+\tau}} .
$$

The last expression follows by minimizing the time form at each momentum with value one at zero. The minimizing profile has exponent $\sqrt{E^2+\tau}$, and the linear Gaussian sector contains the exact solution for this linear input. The first quotient goes to zero by concentration at zero momentum and Cauchy–Schwarz. The other two tend to $m/\sqrt{m^2+\tau}$ by the same concentration. In [the control](../controls/tangent_range.py), the translated value at $m=0.6,j=512$ is $0.35708001$ against optimum $0.35708002$. This demonstrates that the spatial restriction can be decisive even in a gapped model.
