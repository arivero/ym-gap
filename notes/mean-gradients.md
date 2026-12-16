# Summing the response of the coarse conditional means

**Working calculation · Astra 6.3**

**Update.** The [two-copy estimate](retained-gradient.md) now controls the full gradient on the posterior mean in a growing prefix, and bounds the sum of forward losses of the actual matched input up to fixed physical levels.

There is a way to sum over **all** output bonds in the [two-step calculation](blocking.md#a-bound-directly-on-the-coarse-mean) without multiplying the loss by the volume. It gives an ordinary gradient bound **before** the independent block noise and a weaker gradient norm **after** it. Both use the same actual chain. Neither differentiates the possibly discontinuous choice of frames.

Use fundamental $SU(N)$ with metric $-\operatorname{tr}(XY)$, first $N=3$, and the [fixed history, cells](matching.md) and $D_k$. The input $f(U_n)$ may be a normalized slow trial or $v_j=(1+\ell^2 A/(\beta a^2))^{-j}D_k$. Write

$$
 f_i=\mathbb E[f\mid U_i],\qquad
 L_i^{\rm loss}=\|f_i\|^2-\|f_{i-1}\|^2
               =\mathbb E|f_i-f_{i-1}|^2 .
$$

Here and below the notation $f_i$ includes evaluation at its own field. The differences telescope in squared norm by the Markov property. At a step $i\to i-1$ write $X=U_i$, $Y=U_{i-1}$, $Q$ for the **sampled** predictor array including all shared choices before the final noise, and $z_i=\kappa\beta_i$. Conditional on $(X,Q)$, $Y$ has the product law

$$
 K_Q(dY)=\prod_b Z_{z_i}^{-1}
  \exp[-z_i s(Y_b Q_b^{-1})]\thinspace dY_b,\qquad
 s(W)=1-\operatorname{Re}\operatorname{tr}W/N .
$$

See [§7.1, pp. 36–38][kernel] and the permanent choice of $\kappa>0$ in [§48][schedule]. Do not replace the marginal of $Y$ by a Wilson action.

## The full gradient at the predictor

Put $g=f_{i-1}$ and $m_i(Q)=\int g\thinspace dK_Q$. With $a_i^{\rm err}=\mathbb E|f_i-m_i(Q)|^2$ the exact one-step loss is

$$
 L_i^{\rm loss}=a_i^{\rm err}+\mathbb E\operatorname{Var}_{K_Q}g .
$$

A useful lower bound on the second term follows by moving the **center** of each independent noise. We obtain

$$
 \boxed{\quad a_i^{\rm err}
       +\frac{N}{\kappa\beta_i}\mathbb E\sum_b|\nabla_{Q_b}m_i(Q)|^2
       \le L_i^{\rm loss} .\quad} \tag{1}
$$

To prove this fix $Q$ and a tangent vector $u=(u_b)$ in the product metric. The derivative of the log density of $K_Q$ along the product geodesic in direction $u$ is a centered scalar score. Its second moment equals minus the expectation of the second log derivative, by differentiating the constant total mass twice. Each geodesic second derivative of $s(Y_b Q_b^{-1})$ has modulus at most $|u_b|^2/N$ since $-u_b^2$ is positive with trace $|u_b|^2$. Thus the second moment is at most $(z_i/N)\|u\|^2$. Pair the score with $g-m_i$ and take the supremum over **unit vectors in the whole product**, obtaining $|\nabla_Q m_i|^2\le (z_i/N)\operatorname{Var}_{K_Q}g$. For complex $g$ apply the real calculation to both parts and add. All differentiations use a smooth positive density in the center variable at a finite cutoff. The measure used for the last expectation over $Q$ need not have a density.

The constant can be tightened by multiplying $z_i/N$ in the score bound by the mean normalized real trace under the one-bond noise. Its mean matrix is scalar by conjugation invariance and real by inversion, so this follows from the same second derivative. The coarser bound (1) suffices here.

For the first two steps the gradient coefficients are $N/(\kappa\beta_n)$ and $N/(\kappa\beta_{n-1})$. Their ratio, second divided by first, is $\beta_n/\beta_{n-1}$, tending to one by Definition 4.1 and $\log L_n=o(s_{n-1})$ with $s_i=\log(1/a_i)$. For any number of steps,

$$
 \|f_k\|^2+\sum_{i=k+1}^n
 \left(a_i^{\rm err}+\frac{N}{\kappa\beta_i}
                    \mathbb E|\nabla_Q m_i|^2\right)\le\|f\|^2 . \tag{2}
$$

This has coefficient one on the remaining conditional mean. The gradient here is taken on the predictor group before evaluation, **not** through $Q(X)$.

## A gradient of the actual posterior mean

Let $\mu$ be the marginal of $Y$, let $\nabla$ denote covariant differentiation of a one-form on that product, and put $c_i=N/2+z_i/N$. Write $\|\cdot\|_\mu$ for the marginal norm. For every smooth one-form $h$,

$$
 |\langle dg,h\rangle_\mu|^2
 \le L_i^{\rm loss}
 \left(\|\nabla h\|_\mu^2+c_i\|h\|_\mu^2
       -\|d_\mu^{\ast}h\|_\mu^2-\|d_1 h\|_\mu^2\right). \tag{3}
$$

Here $d_1$ is the exterior derivative on one-forms. The marginal has a smooth strictly positive finite-volume density by the noise convolution. This also makes $g$ smooth by the quotient formula for conditional expectation.

Indeed set $J_Q=d_{K_Q}^{\ast}h$ using the density in the **output** variable. Integration by parts gives $\mathbb E[J_Q\mid X,Q]=0$, and $\mathbb E[J_Q\mid Y]=d_\mu^{\ast}h$ by testing against functions of $Y$. Consequently

$$
 \langle dg,h\rangle_\mu
  =\langle g-f_i,J_Q-d_\mu^{\ast}h\rangle_{\rm joint}.
$$

The squared norm of the last difference is $\mathbb E|J_Q|^2-\|d_\mu^{\ast}h\|_ \mu^2$. For each $Q$ apply the [weighted Hodge identity](propagation.md#2-a-finite-inverse-between-two-supports) on the output product. The Ricci tensor is $N/2$ in this metric, since it is minus a quarter of the Killing form. The noise potential has Hessian at most $(z_i/N)I$ by the same trace estimate and product structure. Average the resulting bound on $\|J_Q\|_ {K_Q}^2+\|d_1h\|_ {K_Q}^2$ to prove (3). No convexity assumption on the posterior was used.

In particular let $C_i=\nabla_\mu^{\ast}\nabla$ on one-forms. Dropping the two negative terms and taking the dual norm gives

$$
 \|(C_i+c_i)^{-1/2}df_{i-1}\|_\mu^2\le L_i^{\rm loss}.
 \tag{4}
$$

This is a norm of the gradient over all bonds. For every fixed $B\ge0$ it implies

$$
 \|f_k\|^2+\sum_{i=k+1}^n
 \frac{\|\mathbf1_{[0,B]}(C_i)df_{i-1}\|_\mu^2}{B+c_i}
 \le\|f\|^2 ,
$$

using each step's own marginal. Equations (2) and (4) are separate bounds paid from the same losses. Adding their left sides without adding the budgets would count that loss twice. The projection in this display filters variation of the gradient as a **function of the field**. It is not a spatial momentum cutoff.

### A pointwise version on good regions

For the output score $s_Q^{\rm out}=d_Y\log K_Q(Y)$ (using Haar density), write $\Sigma(Y)=\operatorname{Cov}(s_Q^{\rm out}\mid Y)$. Differentiating the mixture density twice along geodesics gives

$$
 \Sigma(Y)=\mathbb E[\nabla^2_Y(z_i\sum_b s(Y_bQ_b^{-1}))\mid Y]
                 -\nabla^2_Y(-\log\mu(Y)).
$$

The first derivative formula for $g$ gives $dg=\operatorname{Cov}(f_i,s_Q^{\rm out}\mid Y)$. At each $Y$, project $f_i-g$ on the linear span of the centered score coordinates in the conditional Hilbert space. Its squared projection norm is $\langle dg,\Sigma^+ dg\rangle$ with the Moore–Penrose inverse, since $dg$ is orthogonal to the null space. Consequently

$$
 \int\langle dg,\Sigma^+dg\rangle\thinspace d\mu\le L_i^{\rm loss}.
$$

On any event where the **actual** marginal action has Hessian bounded below by $-K I$, $K\ge0$, it follows that the integral of $|dg|^2$ there is at most $(K+z_i/N)L_i^{\rm loss}$. This version has no frequency projection. A bound on the Hessian of a single term in the effective density would not certify the required event.

## A consequence on the November sequence

For the schedule in [§16.1, pp. 195–196][lengths], use the stated entrance delay
$\varpi_{m-1}^{c_{\rm loop}(j')}\ge C_J L(j)^4$ with the multiplier
$\varpi_m=\exp[(\log\log\widehat\beta_m)^2]$ and $j=J_m$, $j'=J_{m-1}$. Here $\widehat\beta_i=\bar\beta+b s_i$, $b=33/(4\pi^2)$ for $SU(3)$, $c_{\rm loop}\le1$ and the pre-block bounds can be taken at least one. In particular

$$
 \log L_i\le C(1+(\log\log \widehat\beta_i)^2),\qquad
 \widehat\beta_i/2\le\beta_i\le2\widehat\beta_i .
$$

For a different schedule only these growth bounds are needed for the following consequence. Choose $m=m(n)$ as the last index with $\widehat\beta_m\le\sqrt{\widehat\beta_n}$. Then $m\to\infty$ and

$$
 H_n=\sum_{i=m+1}^n\frac1{\beta_i}
 \ \ge\ c\thinspace \frac{\log\widehat\beta_n}{1+(\log\log\widehat\beta_n)^2}
 \ \longrightarrow\infty . \tag{5}
$$

Indeed consecutive reference couplings have bounded ratio. Bound $\log(\widehat\beta_i/\widehat\beta_{i-1})$ above by $C(\log L_i)/\beta_i$ and sum. All constants are uniform on the admitted period tails. The schedule statement concerns the reference couplings. It does not require the actual couplings to have a limit at a varying level.

For any unit fine $f$ there is an $i$ in this diverging range with $\beta_i L_i^{\rm loss}\le1/H_n$. At this same step,

$$
 \mathbb E|\nabla_Qm_i|^2\le\frac{\kappa}{N H_n},\qquad
 \|\mathbf1_{[0,B]}(C_i)df_{i-1}\|_\mu^2
       \le\frac{B+c_i}{\beta_i H_n},\qquad
 \mathbb E|f_i-m_i(Q)|^2\le\frac1{\beta_i H_n}.
$$

The step may depend on the input and torus. This choice is made within each finite history and its errors vanish uniformly under the stated mesh limit.

Suppose a normalized gauge-invariant slow trial has $|\langle f,D_k\rangle|\ge\alpha>0$ along some realizing tails at fixed $k$. The [common kernel identity](matching.md#a-target-for-a-conditional-variance-estimate) gives $|\langle f_i,d_i\rangle|\ge\alpha$ with $d_i=\mathbb E[d_k\mid U_i]$ at every step. Thus $\|f_i\|\ge\alpha/(2C_k)$ after enlarging $C_k$ to bound the unpulled cylinders. The predictor reading $m_i(Q)$ at the selected step has a norm at least $\alpha/(2C_k)-(\beta_i H_n)^{-1/2}$ and retains the overlap with $d_i$ up to $2C_k(\beta_i H_n)^{-1/2}$. Its paired test is on the joint law, including the sampled choices. A putative obstruction must survive even this all-bond estimate. For $v_j$ the additive budgets hold with $\|v_j\|^2\le4C_k^2$ in place of one.

One such overlap is available **without** assuming that the fine trial is slow. Let $G_k$ be the conditional mean of $D_k$ [on the antipodal reflection slices](slices.md#a-bounded-preparation-at-the-antipodes). On the admitted tails take $f=G_k/\|G_k\|$. It is a gauge-invariant unit trial with $\langle f,D_k\rangle=\|G_k\|$. For all sufficiently large fixed $k$ this stays bounded away from zero since $\|G_k\|^2$ matches the strictly positive filtered pairing $e_0$ up to vanishing level error. Thus the small-gradient predictor above can carry a nonzero measured overlap in the actual Wilson hierarchy. This is also a test of the units of the estimate.

**Remaining scale problem.** A gradient small in lattice units need not be small compared with $\beta_i a_i^2$. A smooth collective reading can vary very little per link. Equation (1) also leaves open the derivative of the actual map from the incoming links to the sampled predictor. Equation (4) leaves high connection frequencies unbounded. Thus the volume factor in the earlier single-bond sum has been avoided for these two norms, while a scale-sharp bound on the measured collective component is still needed.

[kernel]: https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=36
[schedule]: https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=400
[lengths]: https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=195
