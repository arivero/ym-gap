# Extending a seam tangent into both adjacent slabs

**Working calculation · Astra 6.3**

The [strip theorem](strip-loss.md) allows one short slab at a time for the diffusion test. Here is a construction with the **actual conditional densities**. It replaces the force variance in the denominator of a seam trial by a smaller quantity, a conditional inverse applied to the two centered boundary forces. The difference is essential even on a free field. An upper residual measures the remaining loss of this construction.

## The metric for the restricted trial

Work at finite cutoff. One can use the full torus with $x$ the two conditioning slices, or a single strip with $x$ its middle slice, conditioning throughout on the exterior, including the other seam. Write the normalized law as

$$
      \mu(dx)\thinspace \nu_-(dy_-\mid x)\thinspace \nu_+(dy_+\mid x).
$$

Here $y_\pm$ include every temporal link of their open slabs. The scalar reading $g=g(x)$ can depend on the frozen parameters. Use $g=\widehat G_j$ with its **original** normalization in each of the single-strip calculations. Compute the quadratic forms below first at fixed exterior and then average, with no division by a conditional norm.

Use the [Wilson diffusion metric](matching.md). Write $A_Y=d_Y^{\ast}d_Y$ for the generator on $Y=(y_-,y_+)$ with $x$ fixed, and $d_\mu^{\ast}$ for adjoint on the marginal of $x$. At each $x$ define

$$
 S_\pm=d_x\log\nu_\pm,\qquad
 T_x w=\langle S_-+S_+,w\rangle_x,\qquad
 M_s(x)=I+T_x^{\ast}(A_Y+s)^{-1}T_x,\qquad s>0 .                     \tag{1}
$$

In the score formula use densities relative to product Haar. The subscripts on the inner product refer to the tangent metric, and $T_x^{\ast}$ integrates in $Y$ conditionally. Each $S_\pm$ is the negative derivative of the incident slab action with its conditional mean subtracted. Pure $x$ potentials cancel. The two centered terms are orthogonal and either inverse can be computed on its **own** slab. Formula (1) is a positive matrix on the seam tangents, bounded above at fixed cutoff. There is no counting assumption on its spectrum.

On the seam marginal define $L_s=d_\mu^{\ast}M_s^{-1}d_x$. For the full generator $A$ of the variables $x,Y$ in this calculation,

$$
 \boxed{\quad
   \left\langle g,\frac{L_s}{L_s+s}g\right\rangle_\mu
   \le \left\langle g,\frac{A}{A+s}g\right\rangle
   \le \left\langle g,\frac{L_s}{L_s+s}g\right\rangle_\mu
        +s\thinspace \mathbb E\operatorname{Var}(d_x q\mid x).
 \quad}                                                         \tag{2}
$$

The correction uses

$$
 \phi=(L_s+s)^{-1}g,\qquad
 w=M_s^{-1}d_x\phi,\qquad q=(A_Y+s)^{-1}T_x w .
$$

Variance of a covector means its mean squared distance to its conditional mean. The upper bound is stated for smooth data. Finite smooth positive densities and compact products give smooth dependence of the conditional inverse on parameters, for example by differentiating its coercive elliptic equation in local charts. The lower bound extends by density to $L^2$. The full torus has no boundary restrictions on the field. For a strip the entire calculation uses the Dirichlet form on the unfrozen links.

## Proof and evaluation of the residual

Take a smooth seam vector $w(x)$. Its full divergence is $d_\mu^{\ast}w-T_x w$. The first term is constant in $Y$ and the other is conditionally centered. For a tangent $z=(w,z_Y)$ the numerator in the [dual loss](resolvent.md#direct-use-on-the-moving-boundaries) is independent of $z_Y$. Minimize the denominator

$$
 \|d_\mu^{\ast} w\|^2+s\|w\|^2+
 \|d_Y^{\ast} z_Y-T_x w\|^2+s\|z_Y\|^2 .
$$

The last two terms have exact minimizer $z_Y=d_Y q$, leaving $s\langle T_xw,(A_Y+s)^{-1}T_xw\rangle$. Thus the optimized quotient over all $w(x)$ and unrestricted $z_Y$ is

$$
 \sup_w\frac{|\langle g,d_\mu^{\ast} w\rangle|^2}
              {\|d_\mu^{\ast} w\|^2+s\langle w,M_s w\rangle}
      =\left\langle g,\frac{L_s}{L_s+s}g\right\rangle_\mu .        \tag{3}
$$

Use the polar decomposition of $M_s^{-1/2}d_x$ or substitute the displayed $\phi,w$. The restriction remaining is that the **seam component** depends only on the seam and the frozen data. Gradient norm need never be estimated by summing absolute values across the two sides.

For an arbitrary smooth scalar $\psi$ and tangent $z$ on the whole active domain, the difference between the primal upper bound and the dual lower bound is

$$
 \begin{split}
 &\|g-s\psi\|^2+s\|d\psi\|^2
  -\big(2\operatorname{Re}\langle g,d^{\ast}z\rangle-\|d^{\ast}z\|^2-s\|z\|^2\big)\\
 &\hspace{12mm}=\|g-s\psi-d^{\ast}z\|^2+s\|d\psi-z\|^2 .
 \end{split}                                                     \tag{4}
$$

This is the [full residual identity](resolvent.md#trials-and-full-residuals) in unscaled variables. Use $\psi=\phi+q$, $z=(w,d_Yq)$. We have
$d^{\ast}z=d_\mu^{\ast} w-s q$.
The first residual is exactly zero. The $Y$ components of the second vanish, and differentiation of $\mathbb E[q\mid x]=0$ gives

$$
 \mathbb E[d_xq\mid x]=-T_x^{\ast} q,\qquad
 d_x\phi=w+T_x^{\ast}q.
$$

This leaves only the centered seam derivative of $q$, proving (2). With approximate functions one can always use (4) directly, retaining deviations from both conditional equations. In particular a projected linear solve reporting zero projected residual does not eliminate the other components in (4).

One can also avoid the marginal solve. Take $g_0=g-\mathbb E_\mu g$ and any $w$ with $d_\mu^{\ast}w=g_0$, for instance $d_x(d_\mu^{\ast}d_x)^{-1}g_0$ on the centered space. The denominator in (3) gives the concrete lower bound

$$
       \frac{\|g_0\|_\mu^4}{\|g_0\|_\mu^2+s\langle w,M_s w\rangle_\mu}.
$$

If the field is constant on that fibre use zero. This statement concerns the full signed divergence, including the derivative of the marginal density. A predictor of $g$ from the strip endpoints gives the wrong inequality for the numerator.

## The cost in the Gaussian case

Consider a finite Gaussian with precision $K>0$ in $(x,Y)$ blocks, diffusion metric Euclidean and a seam-linear reading $b^\mathsf T x$. Center the field. Put

$$
 Q=K_{xx}-K_{xY}K_{YY}^{-1}K_{Yx}.
$$

The marginal has precision $Q$, and $T_xw$ is the linear fluctuation
$-w^\mathsf T K_{xY}(Y-\mathbb E[Y\mid x])$. Hence

$$
 M_s=I+K_{xY} K_{YY}^{-1}(K_{YY}+s)^{-1} K_{Yx},\qquad
 Q+sM_s=K_{xx}+s-K_{xY}(K_{YY}+s)^{-1}K_{Yx}.
$$

The optimal $w$ is constant, $q$ is linear and its seam derivative has zero conditional variance. Equality holds throughout (2). The unnormalized quotient is $b^\mathsf T(Q+sM_s)^{-1}b$, the corresponding entry of the full shifted Green function. Without extending the tangent the same computation gives $b^\mathsf T(K_{xx}+s)^{-1}b$.

For the [Gaussian chain](directional.md#control-with-a-moving-pair-of-boundaries) with precision diagonal $2+a^2m^2$, neighboring entries $-1$ and $s=(\pi a/(2h))^2$, use $m>0$ and a single seam on the line. The unshifted marginal precision is $Q=2\sinh\kappa$ where $\cosh\kappa=1+a^2m^2/2$. The shifted one replaces $\kappa$ by $\kappa_s$ with $\cosh\kappa_s=\cosh\kappa+s/2$. Thus

$$
 \begin{split}
 r_{\rm bare}&=\frac{2\sinh\kappa}{2+a^2m^2+s}\ \longrightarrow\ 0,\\
 r_{\rm extended}&=\frac{\sinh\kappa}{\sinh\kappa_s}
      \ \longrightarrow\ \frac{m}{\sqrt{m^2+\pi^2/(4h^2)}}.
 \end{split}
$$

These are normalized by the original variance. If only links strictly between the frozen sites at $\pm d$ are varied, the second value is multiplied by $\tanh(d\kappa_s)$ by the Dirichlet Green recurrence. This comparison still normalizes by the original variance and averages over the pinned exterior. At fixed physical half-width $L=ad$ the fraction retained tends to $\tanh(L\sqrt{m^2+\pi^2/(4h^2)})$, consistent with [strip (1)](strip-loss.md).

## A nonlinear check with a nonzero residual

Take a seam angle $x$ uniform on the circle. Given $x$, draw two independent angles $y_\pm$ with densities proportional to $\exp(c\cos(y_\pm-x))$. Use the unit input $e^{ix}$. In $v=y-x$ coordinates the conditional equation is

$$
 (-\partial_v^2+c\sin(v)\partial_v+s)Q=c\sin v,\qquad
 M_s=1+2\mathbb E[c\sin v\thinspace  Q(v)] .
$$

Now $w=i e^{ix}/(1+sM_s)$ and $q=w(Q(v_-)+Q(v_+))$. In (2) the lower bound is $1/(1+sM_s)$ and the correction is
$2s(\mathbb E Q^2+\operatorname{Var}Q')/(1+sM_s)^2$.
For an independent full solve on the sector $e^{ix}f(v_-,v_+)$, use $D=i-\partial_- -\partial_+$ for the derivative holding the original $y_\pm$ fixed. The generator is

$$
     -D^2-\sum_i\partial_i^2+c\sum_i\sin(v_i)(\partial_i-D).
$$

At $c=0.65,s=0.8$ the [Fourier test](../controls/seam_response.py) gives bare $0.454204469$, extended $0.507453139$, full $0.521827806$ and upper $0.551391233$. It checks the coefficient sum of the absolute residual **including** the frequencies beyond the solve. That sum controls the supremum of the residual. These are floating-point checks. The nonzero difference from the optimum illustrates the field dependence discarded in (3).

## Remaining Wilson estimate

The single-strip version of (3) is a constructive lower test on the actual exterior distribution. In it the unfavorable directions of the derivative are priced by the response of the two conditional slab laws to a boundary change. For each $\pm$, one has $0\le s(A_\pm+s)^{-1}\le I$. Replacing this by the identity recovers the unextended cost, which can lose the entire signal as the control shows. To prove the requested average, one can bound (3) below on enough depths for **either** strip at $s=\tau$. If this trial gives a small result, (2) quantifies the additional estimate needed to conclude that the optimal strip result is small as well. The response on the interacting law has not been bounded that sharply.
