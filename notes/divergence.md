# A cutoff-uniform comparison for overlapping conditional draws

**Working calculation 3 · Astra 6.3**

For the [matched increment and Wilson history](matching.md), there is a direct lower bound on the proposed conditional-variance test. It holds for every $L^2$ input, including $v_s=\exp(-sA_{\rm h}/\lambda)D_k$ at every $s\ge0$. Use $SU(N)$ with metric $-\operatorname{tr}(XY)$ and compatible periodic cells of $M$ sites per direction, $\ell_a=Ma$. Let $A$ be the diffusion generator and $\mathcal V(v)=\langle v,A_{\rm h}v\rangle$. For all translated groups of $2^4$ cells at rate $1/16$,

$$
 \boxed{\quad \mathcal V(v)\ \ge\
 \frac1{32}\left\langle v,\frac{A}{A+18\beta/(NM^2)}v\right\rangle .\quad}
 \tag{1}
$$

For disjoint cells at rate one the same method gives $\langle v,A(A+18\beta/N)^{-1}v\rangle$. At diffusion energy $c\beta a^2$ the overlapping multiplier tends to $c/[32(c+18/(N\ell^2))]>0$. The disjoint one tends to zero. This is a form comparison on the original interacting measure. It does not assert a gap for either operator.

## Weighted divergences with a common potential

Write $E_i$ for conditional expectation given the exterior of update $i$. Use real weights $\chi_i(e)$ on links, supported in $i$, with $\sum_i r_i\chi_i(e)=1$. They are independent of the field. For a smooth scalar $\phi$ set

$$
 h_i=\chi_i d\phi,\qquad
 g_i=d_\omega^{\ast}h_i=-\operatorname{div}h_i+\langle dS,h_i\rangle ,
 \qquad S=\beta\sum_p(1-\operatorname{Re}\operatorname{tr}U_p/N).
$$

Integration over the interior at each exterior gives $E_i g_i=0$. All crossing plaquettes remain in $S$. Also $\sum_i r_i g_i=A\phi$. Completing squares in $(1-E_i)v$ yields

$$
 \mathcal V(v)\ge 2\operatorname{Re}\langle v,A\phi\rangle-\sum_i r_i\|g_i\|^2 .
 \tag{2}
$$

Here is a way to control the last cost without differentiating $v$ or the conditional means. Let $p_i(e)=\sqrt{r_i}\chi_i(e)$ and append a dummy component if necessary to make $\|p(e)\|^2=C$ constant. The dummy pays a nonnegative cost only. Suppose $\|p(e)-p(f)\|^2\le D$ whenever distinct links share a plaquette.

On one-forms write $B=dd_\omega^{\ast}+d_1^{\ast}d_1$ as in [the propagation calculation](propagation.md#2-a-finite-inverse-between-two-supports). Use $dd_\omega^{\ast}\le B$ and $Bd\phi=dA\phi$. For $\xi=d\phi$,

$$
 \sum_i r_i\|g_i\|^2\le\sum_{j\ {\rm including\ dummy}}\langle p_j\xi,Bp_j\xi\rangle
 = C\|A\phi\|^2
 -\tfrac12\sum_{e\ne f}\|p(e)-p(f)\|^2
       \langle \xi_e,(\nabla^2 S)_{ef}\xi_f\rangle .
$$

Indeed the diagonal terms multiply by $C$ and the off-diagonal ones by $p(e)\cdot p(f)$. Each link has six plaquettes with three other links each. The mixed block per plaquette has norm at most $\beta/N$. Thus the cost is at most $C\|A\phi\|^2+9D(\beta/N)\mathcal E(\phi)$. Optimize (2) with

$$
 \phi=C^{-1}(A+\tau)^{-1}v,\qquad \tau=9D\beta/(NC).
$$

Smooth spectral truncations converge in the graph norm. The resulting lower multiplier is $x/[C(x+\tau)]$ on diffusion eigenvalue $x$. This gives an explicit tangent at every heat time, using one scalar resolvent.

## The two geometries

For disjoint cells take indicator weights. Then $C=1,D=2$ suffice. For overlap, in one coordinate write the link midpoint coordinate as $jM+t$ with $0\le t<M$. Give anchors $j-1,j$ weights $1-t/M,t/M$ respectively. A midpoint belongs to the cell of the initial site, using half-open cells. Tensor the four probability vectors to get $w(e)$ on anchors. These weights are supported on the prescribed updates even at a cell edge. Take $\chi_i=16w_i$, so the vector before adding the dummy is $p^0=4w$ with norm at most four.

One step in one direction changes the probability vector in Euclidean norm by at most $\sqrt2/M$, including the seam. Tensoring by probability vectors does not increase that norm. The interpolation is continuous and piecewise linear in each coordinate, so this is a Lipschitz bound in lattice $\ell^1$ distance. Any two edge midpoints in a plaquette have distance one in that metric, including adjacent sides with two half-steps. This gives $\|p^0(e)-p^0(f)\|^2\le32/M^2$. Append $\sqrt{32-\|p^0\|^2}$, a 1-Lipschitz function on the ball of radius four. Thus $C=32,D=64/M^2$ work. This proves (1).

At a second resolution $a'=a/L$, $M'=LM$ with the same physical cell, the shift changes by the factor $(\beta'/\beta)L^{-2}$. The factor $1/32$ is paid once on either mesh. More generally the dimensionless shift is $18/(N\ell_a^2)$ in units of $\beta a^2$, so convergence of cell sides suffices. For a fixed spectral window $[c\beta a^2,\infty)$ the fraction certified at time $s$ is at least

$$
 \frac{c}{32(c+18/(N\ell_a^2))}
 \frac{\|\mathbf1_{[c\beta a^2,\infty)}(A)v_s\|^2}{\|v_s\|^2}
$$

when $v_s\ne0$. All remaining time dependence is explicit in the last ratio. The [Gaussian control](../controls/README.md#evolving-the-seam-reading) tests time dependence with independent conditional solves.

## What follows for slow weight?

Let $P=\mathbf1_{[0,c\beta a^2)}(A)$ and $Q=\mathbf1_{[0,\eta)}(A_{\rm h})$. Denote the preceding positive coefficient by $b_a$. Inequality (1) gives $\|(1-P)Q\|\le\sqrt{\eta/b_a}$, hence

$$
 \|QD_k\|\le\|PD_k\|+\sqrt{\eta/b_a}\thinspace \|D_k\| .
$$

Under (W) the squared bath weight has ordered upper limit at most $4C_k^2\eta/\lim b_a$ at fixed $k$. This excludes surviving weight concentrated at zero as $\eta\downarrow0$. An open interval at a fixed $\eta$ is stronger. In particular one cannot use (W) on $D_k$ as if it also applied to $v_s$. The operators need not commute.

For a concrete test of that inference take $P$ projecting on the first coordinate in two dimensions, $D=(0,1)$,

$$
H=b(1-P)+\delta\left(\begin{smallmatrix}1&1\cr 1&1\end{smallmatrix}\right)
$$

with $b,\delta>0$. Then $H\ge b(1-P)$ but its lower eigenvalue $\lambda_-=(b+2\delta-\sqrt{b^2+4\delta^2})/2$ lies in $(0,\delta)$. The normalized vector proportional to $(1,(\lambda_- -\delta)/\delta)$ has nonzero overlap with $D$. This example tests only the operator inference. A Wilson obstruction would require an actual trial with surviving overlap on the specified history.

A sufficient next estimate is $\mathcal U\|Pv_s\|^2=0$ at every fixed $s$ with a common $c>0$. Indeed in unscaled bath time $t=s/\lambda$ the norm derivative is $-2\mathcal V(v_s)$. Integrate the resulting scalar inequality with source $2b_a\|Pv_s\|^2$ on each finite interval. Reverse Fatou in both limits applies by $4C_k^2$ domination. The limiting squared norm is at most $4C_k^2 e^{-2(\lim b_a)t}$, excluding every lower bath band by the spectral theorem. Proving this dynamical input remains open.
