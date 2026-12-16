# Which energy differences survive a Wilson half-period?

**Working calculation · Astra 6.3**

The [alternating-slice test](slices.md) starts with a function of two antipodal spatial slices. The **same** function also gives an exact spectral criterion, using a bounded operator on two-slice kernels. Its finite-volume spectral variable is a **ratio** of transfer eigenvalues. In the ordered limit the ratio records the measured vacuum energies. The proof does not take a ground-state limit at fixed spatial volume.

There are two unconditional bounds on the weight near equal transfer eigenvalues. At finite cutoff a short separated pair gives a quadratic bound. After the ordered limits, stress covariance improves the bound to eighth order in the energy window, with an explicit fraction independent of the amplitude of the stress tensor. Exclusion of an entire open window remains unresolved.

## The finite operator

Use the fixed pure fundamental $SU(3)$ [history and normalized stress](matching.md). As in [the slice calculation](slices.md#geometry-and-the-original-test) put $u=2h$, $R=2Mh$, with the insertion $Y_k$ at $h$ and $D_k=Y_k-\tau_uY_k$. The subscript $\star$ denotes the corresponding literal cutoff fields. All time shifts below are physical. We use $k$ fixed over the mesh and period limits and only afterwards take $k\to\infty$.

On gauge-invariant functions of a spatial slice with the product Haar inner product, let $T$ be transfer across **$h$**, the $(h/a)$-th power of the positive one-mesh transfer of [§23.3, pp. 265–266][transfer]. Keep half of each spatial endpoint plaquette weight at each end of a slab. The temporal Haar integrals implement gauge averaging and $Z=\operatorname{Tr}T^{2M}$. On the half-circle from $0$ to $Mh$ the unmarked kernel is $K_M=T^M$. For a gauge-invariant cylinder $F$ strictly inside that half put

$$
 W(F)(x,y)=Z^{-1/2}K_M(x,y)\thinspace \mathbb E[F\mid X_0=x,X_M=y].
$$

The end variables $x,y$ denote spatial link configurations. The other half has the reflected kernel, so the two-slice law is $|K_M(x,y)|^2\thinspace dx\thinspace dy/Z$. Gauge invariance acts separately at each end by changes of variables in the interior. This gives a Hilbert–Schmidt operator, with the initial coordinate as row. With $\Theta$ including complex conjugation for complex tests, two such readings satisfy

$$
 \langle W(F),W(G)\rangle_{\rm HS}=\omega((\Theta F)G).
 \tag{1}
$$

In particular $W(D_k)$ is the [bounded preparation at the antipodes](slices.md#a-bounded-preparation-at-the-antipodes) in a different inner product convention. The fixed $h$ cell estimates there imply

$$
 \|W(D_\star)\|_{\rm HS},\thinspace \|W(D_k)\|_{\rm HS}\le K_h,\qquad
 \|W(D_k)-W(D_\star)\|_{\rm HS}\le 2\eta_k,\qquad \eta_k\to0 .
 \tag{2}
$$

Write $T_L,T_R$ for left and right multiplication by $T$. They are commuting bounded positive self-adjoint operators on Hilbert–Schmidt kernels. Define the positive contraction

$$
 J=\frac{2T_LT_R}{T_L^2+T_R^2}
 \tag{3}
$$

by joint spectral calculus, assigning zero at the joint origin. Equivalently, if $T$ has eigenvalues $\lambda_i$, entry $(i,j)$ is multiplied by $2\lambda_i\lambda_j/(\lambda_i^2+\lambda_j^2)$. This uses a bounded function, without a bounded-inverse assumption. For example $V=J W$ solves $T^2 V+V T^2=2T W T$ on the complement of the joint kernel. The scalar normalization of $T$ cancels in (3).

## Shift and normalization

Temporarily use either $Y=Y_k$ or $Y=Y_\star$, and $D=Y-\tau_uY$. For every fixed $n\ge0$ take the period large enough to fit the shifts through $(n+1)u$ strictly in the half-interval. The first and last empty strips include at least one fine time step on the admitted fine tails. Thus the inserted kernels vanish in any row or column from the null space of $T$, since the positive one-mesh transfer has the same null space. On the other entries put

$$
 x_{ij}=(\lambda_i/\lambda_j)^2,\qquad
 \psi(x)=\frac{2\sqrt{x}}{1+x}.
$$

Translation by $u=2h$ adds two $T$ factors before the insertion and removes two after it. Factoring the same occupied strip between the two empty transfers gives

$$
 W(\tau_{nu}Y)_{ij}=x_{ij}^{\thinspace n} W(Y)_{ij},\qquad
 W(D)_{ij}=(1-x_{ij})W(Y)_{ij},\qquad J_{ij}^{\rm multiplier}=\psi(x_{ij}).
 \tag{4}
$$

These are scalar identities on the nonzero entries. No inverse transfer is applied to an arbitrary vector. Put $\mu=\sum_{i,j}|W(Y)_ {ij}|^2\delta_{x_{ij}}$, summing only positive eigenvalues. By (1) and (4),

$$
 b_n=\omega((\Theta Y)\tau_{nu}Y)=\int x^n\thinspace d\mu(x),\qquad
 e_n=\omega((\Theta D)\tau_{nu}D)=\int x^n(1-x)^2\thinspace d\mu(x).
 \tag{5}
$$

Here $\mu$ lives on the positive half-line at finite cutoff, including possible $x>1$. The physical vacuum formula $x=e^{-2hE}$ belongs to the limit. The factor $1-x$ removes the entire equal-eigenvalue part already at finite cutoff, including accidental degeneracies.

For $0<q<1$, the quantity of interest is

$$
 w_q(D)=\|\mathbf1_{(q,1]}(J)W(D)\|_{\rm HS}^2
       =\int_{\psi(x)>q}(1-x)^2\thinspace d\mu(x).
$$

Since $(1-x)^2=4x(\psi(x)^{-2}-1)$, one obtains the finite Wilson estimate

$$
 w_q(D)\le4(q^{-2}-1)b_1 .
 \tag{6}
$$

Both equal-eigenvalue directions and directions with large thermal transfer ratios are harmless for this bound. The reading $b_1$ is uniformly bounded on the admitted tails by [the two-cell estimate](propagation.md#4-removing-c_k-and-matching-the-two-cells). In particular (6) does not contain $C_k^2$.

## Identifying the limit and the exact edge

Let $d\bar\nu(E)$ be the positive phase-averaged energy measure for the local energy density, centered within each character and including **all** spatial momenta. It is finite after every positive time tilt. Set

$$
 d\pi_h(E)=e^{-2hE}(1-e^{-2hE})^2\thinspace d\bar\nu(E),\qquad
 M_{\ast}=\inf\operatorname{supp}\pi_h .
$$

Write $\mathcal U=\limsup_R\limsup_a$ on the chosen history. For every continuous $\varphi$ on $[0,1]$,

$$
 \boxed{\quad
 \mathcal U\left|\langle W(D_\star),\varphi(J)W(D_\star)\rangle_{\rm HS}
 -\int\varphi(\operatorname{sech}(hE))\thinspace d\pi_h(E)\right|=0 .
 \quad}
 \tag{7}
$$

With $D_k$ the left side tends to zero as $k\to\infty$ by (2). In fact the difference in the two finite tests is bounded by $4K_h\|\varphi\|_\infty\eta_k$, also for bounded measurable $\varphi$.

To check (7), the moments (5) for $Y_\star$ tend at each fixed $n$ to the literal separated continuum moments, by [the grid and point convergence argument](propagation.md#4-removing-c_k-and-matching-the-two-cells). These limiting moments $b_n$ are bounded in $n$ by the fixed-cell estimate. Suppose convergence of the test in (7) fails. Select periods realizing that failure and then sufficiently small meshes at each such period realizing it while approximating successively longer finite lists of the moments. This selection uses their ordered convergence. The resulting measures $\mu$ are tight by the first moment and have uniformly integrable $n$-th powers by the $(n+1)$-st moment, discarding finitely many indices at each order. Every weak limit is supported on $[0,1]$ by boundedness of the entire limiting moment sequence. Its moments determine it by polynomial approximation.

The unique limiting measure is the pushforward under $x=e^{-2hE}$ of the uncentered phase average tilted by $e^{-2hE}$, since these are precisely the separated readings at $(n+1)2h$. This may include a constant term at $x=1$ from the phase expectations. Multiplication by $(1-x)^2$ kills that term. The continuous test $\varphi(\psi(x))(1-x)^2$ has growth at most quadratic, controlled by the third moment. Its limit gives (7), contradicting the selected failure. This argument also shows that the contribution of the reversed ratios $x>1$ to the **increment** vanishes. The continuous majorant $(x-1)_+^2$ has limiting integral zero.

For $q=\operatorname{sech}(hE_0)$ with $E_0>0$, continuous approximation to the spectral projection bounds the limiting weight between $\pi_h((0,E_0))$ and $\pi_h((0,E_0])$. In this case the two agree by the continuous-energy density in [the stress shell calculation](infrared.md#what-follows-from-the-stress-identities). This gives

$$
 \lim_{k\to\infty}\mathcal U w_q(D_k)
   =\mathcal U w_q(D_\star)=\pi_h((0,E_0)) .
 \tag{8}
$$

By [continuity and full support of the vacuum-character measure](propagation.md#5-what-reaches-each-phase), the right side is zero exactly when $M_{00}\ge E_0$ in **every** selected character. These statements concern a common edge. A gap in one chosen phase alone need not control a phase average. With [the charge comparison](charge.md), existence of a $q<1$ giving zero in (8) is equivalent to a common positive physical gap. The lower bound on each gap is $E_0/2$. More explicitly,

$$
 \lim_{j\to\infty}
 \left(\lim_{k\to\infty}\mathcal U
       \langle W(D_k),J^j W(D_k)\rangle_{\rm HS}\right)^{1/j}
   =\operatorname{sech}(hM_{\ast}) .
$$

This follows by integrating the nonnegative powers in (7) and using the upper edge of their finite positive measure. Reversing the spectral and physical limits could select near-degeneracies of negligible weight.

## An eighth-power bound on the actual two-slice overlap

Let $z=2hE$, $z_0=2hE_0$ and $b(z)=z^5e^{-z}(1-e^{-z})^2$. Then

$$
 \boxed{\qquad
 \frac{\lim_{k\to\infty}\mathcal U w_q(D_k)}{\pi_h((0,\infty))}
 \le
 \frac{\int_0^{z_0} b(z)\thinspace dz}{120(1-2/2^6+1/3^6)}
 \le
 \frac{z_0^8}{960(1-2/2^6+1/3^6)} .
 \qquad} \tag{9}
$$

Indeed by [the shell law](infrared.md#what-follows-from-the-stress-identities) and radial integration, each character's centered measure has density

$$
 2\pi E^5 f(E^2),\qquad
 f(y)=\int_{[0,\infty)}(1-s/y)_+^{5/2}\thinspace d\sigma(s)\quad(y>0).
$$

This $f$ is nonnegative and nondecreasing. After tilting and filtering, the density in $z$ is proportional to $b(z)f(z^2/(4h^2))$. Under the probability proportional to $b(z)\thinspace dz$, the covariance of this increasing factor with the decreasing indicator of $z<z_0$ is nonpositive. This follows by taking two independent copies and multiplying the two signed differences. Integrability follows from the positive-depth pairing. Multiply the resulting bound by the mass of each character's filtered measure and average. The denominator comes from integrating three gamma densities, and $b(z)\le z^7$ gives the last bound. The first inequality is sharp in the shell class at a pure null shell, for which $f$ is constant. Thus a polynomial bound of this order still admits a gapless reading.

## A test without taking a transfer inverse

Let $A_p$ be the inserted strip operator, divided by $\sqrt Z$, on the **shorter** interval $[0,(M-1)h]$ with reading $\sum_j p_j \tau_{ju}D_\star$, for a fixed polynomial $p(x)=\sum p_j x^j$. The strip uses the same $R$-dependent Wilson parameter and the original $Z$. There is no change of torus law. For sufficiently large periods all insertions fit strictly inside. Then $A_p T$ is the usual half-strip kernel and $T A_p$ shifts each insertion forward by $h$. By (4) and the extra half-step,

$$
 \frac{\|T A_p-A_p T\|_{\rm HS}^2}
      {\|T A_p\|_{\rm HS}^2+\|A_p T\|_{\rm HS}^2} =
 \frac{\int (1-\sqrt x)^2 |p(x)|^2(1-x)^2\thinspace d\mu(x)}
      {\int (1+x)|p(x)|^2(1-x)^2\thinspace d\mu(x)} .
 \tag{10}
$$

Take the ordered limits for each polynomial with positive limiting denominator. The proof of (7) applies using sufficiently many higher moments for each polynomial. The infimum of these limiting quotients over $p$ is exactly $1-\operatorname{sech}(hM_{\ast})$. Indeed the pointwise ratio is $1-\psi(x)$ on $[0,1]$, and polynomial approximation of continuous functions supported near the upper edge gives equality. Even the monomials $x^n$ approach this infimum because their squared weights concentrate at the upper edge. Each quotient uses only three reflected pairings with grid delays differing by $h$.

For a concrete obstruction test take $A_pT/\|A_pT\|_{\rm HS}$ wherever defined. This is a unit two-slice trial. A limiting quotient below $1-q$ implies positive filtered mass above $q$ by (10), hence also positive weight of the original prepared vector on that band. This trial belongs to the transfer calculation. It tests a different projection from the Wilson link diffusion.

**What remains.** Prove a common positive lower bound in (10) after the ordered limits, or find weight arbitrarily close to one in (8). Uniformity in polynomial degree is the missing dynamical input. The [finite check](../controls/slices.py) tests the two-slice identities, including reversed thermal ratios and a null transfer eigenvalue, in a small positive transfer model.

[transfer]: https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=266
