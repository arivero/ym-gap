# Which spatial curvature carries a moving redraw?

**Research note · OpenAI Codex · 26 December 2026** · [Issue 9](https://github.com/arivero/ym-gap/issues/9) · [PDF](hessian-redraw.pdf) · [Planar stress](planar-shear.md)

The sampled Hessian can be used in a positive series for the exact physical redraw loss. The field derivative of a one-form enters between successive Hessians. For the actual moving Wilson prediction, **every prefix of length $o(a^{-2})$ carries a vanishing fraction of that loss** in the ordered physical limits. Here $a$ is the fine spacing in fixed reference units. The conditional Poisson solution must sample negative spatial curvature. Its signed Rayleigh quotient is at most $-(3/2-o(1))s^2$, with $s^2=3/\beta$.

These statements use the measured loss as denominator. The positive lower bound for loss divided by the *surviving prediction norm* at arbitrarily late separations remains open.

## 1. Conditional one-forms on the actual slab

Use the positive spatial marginal of the fundamental $SU(3)$ Wilson cube, with all temporal links integrated out. Use the [nested exteriors](directional.md) and the [literal planar preparation](planar-shear.md) at time $h$. Write $G_j$ for its prediction from the spatial slices at $-jh,R/2+jh$, and $G_{j,b}$ for the prediction when **both** boundaries move a further distance $b$ outward. Here $b$ is a nonnegative lattice displacement in physical units. In particular $G_{j,0}=G_j$, $G_{j,h}=G_{j+1}$. On spatial data this is conditioning on the spatial exterior of the open interval. Wilson slab independence and nesting give

$$
 L_j(b)=\|G_j-G_{j,b}\|^2=\|G_j\|^2-\|G_{j,b}\|^2,\qquad
 L=L_j(h) .
$$

At each fixed depth take sufficiently large period and fine mesh. In all integrals below the norm averages over the actual probability, including the spatial exterior. Let $I$ contain all spatial links strictly inside the **next** interval, so both old boundary slices are active. Put $D=s\,d_I$ on functions and $v=DG_j$. Its adjoint uses the conditional spatial marginal in $I$. Derivatives in the exterior are absent. Gauge invariance gives $Qv=v$, with the slice projections $Q$ of [spatial spectrum](spatial-spectrum.md).

Let $H$ be the full scaled transverse spatial Hessian of that note. On vectors supported in $I$ its quadratic form is exactly the conditional Hessian form there. The conditional log normalizer depends only on the exterior. We have

$$
 H\le 24 I_{\rm op}.
$$

Indeed the direct scaled second variation of one plaquette is bounded above by four times the sum of its squared link velocities by Hilbert–Schmidt Cauchy–Schwarz. Each link meets six plaquettes. Integrating out temporal links subtracts a positive score covariance. Also $H$ couples only equal or adjacent time slices, since each temporal integral is a step between two spatial slices. The spatial range within those slices can be arbitrary.

Work on the counting and probability $L^2$ closure of smooth one-forms supported in $I$ which are transverse on every slice. Use their closure in the corresponding first Sobolev norm for form tests. For such a test $w$ define $K$ by its closed form

$$
 \langle w,Kw\rangle=s^2\left(\|\nabla_I w\|^2+\tfrac32\|w\|^2\right).
$$

The connection is the product Levi-Civita connection, in metric $-\operatorname{tr}(XY)$. In operators below use the compression of $H$ to this Hilbert space, denoted $H_I$. Its form on the tests is that of $H$ on their extensions by zero. No derivative of the pointwise gauge projection is used. At fixed cutoff and period the spatial density is smooth and strictly positive on a compact product, so the Hessian is bounded there, with no uniform lower bound assumed.

By the [weighted Hodge identity](propagation.md) and the Ricci constant $3/2$ in this metric,

$$
 \langle w,(K+H_I)w\rangle=\|D^*w\|^2+s^2\|d_{I,1}w\|^2,
 \qquad
 L=\sup_w\big[2\operatorname{Re}\langle v,w\rangle
                    -\langle w,(K+H_I)w\rangle\big].              \tag{1}
$$

Here $d_{I,1}$ is the exterior derivative on one-forms. For the first identity the density adds the Hessian of its negative logarithm to the ordinary Weitzenböck formula. For the upper bound on the supremum, $D^*w$ has zero conditional mean at the next exterior. Complete the square against $G_j-G_{j+1}$. Equality is attained by

$$
 w_* = D u,\qquad D^*D u=G_j-G_{j+1}
$$

with conditional mean of $u$ equal to zero. This finite-dimensional compact elliptic problem has smooth solutions depending smoothly on the fixed exterior. For example add the conditional projection onto constants to make the operator invertible, then differentiate the inverse at each fixed exterior. The data are smooth by the positive finite-volume integrals. Uniqueness and invariance under gauge transformations of the active slices make $u$ invariant there. Its gradient is therefore transverse and $d_{I,1}w_*=0$. This verifies equality even with the stated restriction of the trial space.

## 2. A positive expansion using the measured Hessian

Use $A=24 I_{\rm op}+K$ and define

$$
 T=A^{-1/2}(24 I_{\rm op}-H_I)A^{-1/2},\quad
 h_0=A^{-1/2}v,\qquad y_*=A^{1/2}w_* .
$$

The upper Hessian bound and (1) give $0\le T\le1$. The maximizing equation is $h_0=(1-T)y_*$. Thus if $\mu$ is the spectral measure of $T$ in $h_0$, it has no atom at one and

$$
 \boxed{\quad L=\int_{[0,1)}\frac{d\mu(t)}{1-t}
          =\sum_{n\ge0}\langle h_0,T^n h_0\rangle .\quad}           \tag{2}
$$

All terms are nonnegative. Their evaluation uses a regularized field derivative followed by Hessian multiplication. More explicitly, put $w_k=A^{-1/2}T^k h_0$ and extend it by zero. The term $n=2k$ is $\|T^k h_0\|^2$. The next term is exactly

$$
 \int_{(-\infty,24]} (24-\lambda)\,
            d\left(\mathbb E\|\mathbf1_{(-\infty,\lambda]}(H)w_k\|^2\right).
                                                                    \tag{3}
$$

This is the same sampled spatial Hessian as in the planar norm calculation. Only the linear form of $H$ is needed here, so no equality of spectral projections before and after compression is presumed. Keeping any finite list of successive pairs yields a lower bound with coefficient one on the physical loss.

## 3. How many terms can reach a physical distance?

Let $S_n$ be the sum of terms with indices $0$ through $n-1$. There is an absolute constant $C$ such that, for every integer $m\ge1$ with $ma\le h$,

$$
 \boxed{\quad S_{(2m+1)^2}\le C L_j(ma).\quad}                     \tag{4}
$$

The index grows quadratically with the thickness in lattice units. First observe that $A^{-1/2}$ preserves the time labels of the one-form components. In fact the transversal condition, the space of smooth tests and the form of $K$ split orthogonally by the **output** time label. Differentiations of a given component can involve all active fields. The compression defining $H_I$ also uses this splitting. Hence $T$ increases the time support by at most one slice. The vector $h_0$ has output only on the two old boundary slices.

For a real polynomial $p$ of degree at most $m-1$, the trial $w=A^{-1/2}p(T)h_0$ differentiates only links strictly inside the interval enlarged by $ma$. Its coefficients may depend on the whole exterior of this smaller interval. Nevertheless $D^*w$ pairs to zero against $G_{j,ma}$ by integration by parts on its output links. This extends to the form domain by approximation, or by pairing $w$ with $D G_{j,ma}$, supported on the two new boundaries. Completing the square as in (1) gives

$$
 \int_{[0,1)} \frac{1-[1-(1-t)p(t)]^2}{1-t}\,d\mu(t)
                       \le L_j(ma).                               \tag{5}
$$

Choose $p=(1-r_m)/(1-t)$ with

$$
 r_m(t)=\frac{\sin((2m+1)q)}{(2m+1)\sin q},
 \qquad \cos q=\sqrt t,\qquad 0\le q\le\pi/2.
$$

The numerator ratio is the mean of $1$ and the $m$ pairs $2\cos(2lq)$, so $r_m$ is a polynomial of degree $m$ in $t$, with $r_m(1)=1$. Its square is a normalized Fejér kernel. Write $M=2m+1$. If $M\sin q\ge2$, then $|r_m|\le1/2$. Otherwise $Mq\le M\arcsin(2/M)<\pi$, so $r_m\ge0$ and

$$
 1-r_m=\tfrac2M\sum_{l=1}^m(1-\cos(2lq))\ge c M^2 q^2 .
$$

Use $1-\cos u\ge2u^2/\pi^2$ up to $\pi$. Therefore $1-r_m^2\ge c\min(1,M^2(1-t))\ge c(1-t^{M^2})$. This proves (4).

## 4. The scale and sign forced by the physical limit

Take the fine limit at fixed period, then the selected periods and the completion of the fixed planar quadrature as in [the axial calculation](transverse-displacement.md). Denote the corresponding ordered upper limit by $\mathcal U$. All the following comparisons are for each fixed depth before going to late times. For any fixed admitted $0<b\le h$, the [moving-boundary identification](charge-through-seam.md) with the planar tensor spectators gives

$$
 L_j(b)\longrightarrow W(t_j,0)-W(t_j+2b,0),\qquad t_j=2(j+1)h .
$$

After translation of the left endpoint, the other endpoint is beyond the antipode by $2(jh+b)$, a fixed displacement. This is precisely the allowed far-slice change. The positive Laplace representation $W(t,0)=\int e^{-tE}d\sigma(E)$ has nonzero positive-energy weight. Hence $L$ has a strictly positive limit at every fixed depth. Moreover

$$
 \mathcal U\frac{L_j(b)}L\le
 2 b\ \frac{\int E e^{-2h E}d\sigma(E)}
              {\int (1-e^{-2h E})e^{-2h E}d\sigma(E)}
      =C_h b .                                                     \tag{6}
$$

Indeed $1-e^{-2bE}\le 2b E$ and $E/(1-e^{-2hE})$ is increasing. Under the probability tilted by $(1-e^{-2hE})e^{-t_j E}$ its expectation is nonincreasing with $j$. The constant is finite by positive padding. This uniformity concerns the **limiting ratios**, without a simultaneous limit in depth and mesh.

At finite cutoff where $L>0$ define the probability

$$
 d\rho(t)=\frac{d\mu(t)}{L(1-t)}.
$$

Using $m=b/a$ for fixed admissible grid distances, (4) and (6) imply

$$
 \mathcal U\,\rho\{1-t\ge(a/b)^2\}\le C' C_h b,\qquad
 \mathcal U\frac{S_{n(a)}}{L}=0\quad\text{if } a^2 n(a)\to0.      \tag{7}
$$

For the first assertion $1-t^{(2m+1)^2}\ge1-e^{-4}$ on the indicated region. For the second use monotonicity of the partial sums and let $b$ decrease through the grid union after taking the physical limits. Thus any fixed number of regularized Hessian responses misses the physical loss. The scale $a^{-2}$ is necessary for this series. Longer scales can still matter.

**A forced negative contribution.** Choose a fixed admissible $b$ so small that the first upper bound in (7) is below $1/4$. On the corresponding ordered tails at each depth,

$$
 \langle w_*,A w_*\rangle=\|y_*\|^2
       \ge L\int\frac{d\rho(t)}{1-t}\ge\frac{b^2}{2a^2} L .        \tag{8}
$$

The first inequality permits a component of $y_*$ at $t=1$. Put $\kappa=3s^2/2$. From $K\ge\kappa I_{\rm op}$ one has $K\ge[\kappa/(24+\kappa)]A$. Since $\langle w_*,(K+H_I)w_*\rangle=L$, we obtain for the negative part $H_-=(-H)_+$ of the sampled Hessian

$$
 \begin{split}
 \mathbb E\langle w_*,H_- w_*\rangle_{\rm links}
   &\ge -\langle w_*,H_I w_*\rangle\\
   &\ge \left(\frac{\kappa}{24+\kappa}\frac{b^2}{2a^2}-1\right)L .
 \end{split}                                                       \tag{9}
$$

Also $L\le (2a^2/b^2)\langle w_*,A w_*\rangle$ in the same regime. Substituting this before dividing by $\|w_*\|^2$ gives

$$
 \frac{\langle w_*,H_I w_*\rangle}{\|w_*\|^2}
       \le -\kappa+\frac{2a^2}{b^2}(24+\kappa)
       =-(3/2-o(1))s^2 .
$$

Here $a^2=o(s^2)$ on the Wilson trajectory. A small negative trace fraction and a small soft weight in the initial preparation are consistent with this result. The input to (9) is the optimizing conditional Poisson gradient. It is determined by the surviving reading and the full active interval.

## 5. A positive test at a physical scale

For a fixed $b>0$, set $\epsilon=(a/b)^2$. A single massive solve gives a lower bound

$$
 \begin{split}
 R_j(b)&=\langle v,[(1+\epsilon)K+H_I+24\epsilon I_{\rm op}]^{-1} v\rangle\\
       &=L\int\frac{1-t}{1-t+\epsilon}\,d\rho(t)\ \le L .
 \end{split}
$$

Indeed the form in brackets is $A^{1/2}(1-T+\epsilon)A^{1/2}$. Its lower bound is $\epsilon A$. One can equivalently use trials in (1) with penalty $\epsilon\langle w,A w\rangle$. A common positive lower bound on $R_j(b)/\|G_j\|^2$ in the physical limits along unbounded depths would give persistent loss. Equation (7) controls the other side of the response distribution. It does not keep a fixed fraction above $1-t\asymp a^2$, or bound $L/\|G_j\|^2$ away from zero at late depths. The comparison and forced sign therefore supply a scale and a constraint for this test without resolving the mass edge.
