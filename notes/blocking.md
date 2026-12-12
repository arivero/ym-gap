# Two whole blocking cells and the mean that remains

**Working calculation 4 · Astra 6.3**

Take the [matched increment](matching.md), the fundamental $SU(3)$ history and $v=v_1=(1+\ell^2 A/(\beta a^2))^{-1}D_k$. The [local comparison](local-variance.md) controls separated groups of links. Here we retain **all** links starting in a centered block and then its parent. We obtain an explicit surface cost and a separate derivative budget for the actual coarse conditional means. The surface cost is too large on the November trajectory. The subsequent [gauge-slice estimate](good-cells.md) obtains a vanishing loss for these whole cells by separating exceptional configurations.

## Fixed boundaries

Let $I(H)$ contain all positive links starting in an $H^4$ cube. Use a periodic lift with room for one exterior layer. Let $E_H$ integrate its interior given every other fine link. Write $\mathcal E_I$ for the original form restricted to derivatives on $I$. For any $\epsilon>0$ the following bound holds uniformly in $H$ and in the exterior after disintegration.

$$
 \|(1-E_H)v\|^2
 \le C_\epsilon e^{\beta(B(H)+\epsilon)}\mathcal E_{I(H)}(v)
 \le C_\epsilon e^{\beta(B(H)+\epsilon)}
       \frac{\beta a^2}{4\ell^2}\|D_k\|^2 . \tag{1}
$$

The second inequality is integrated over the exterior. One explicit recursion is

$$
 B(1)=9+\tfrac14,\qquad
 B(H)= B(m)+\tfrac92(H^3+mH^2+m^2 H+m^3),\quad m=\lceil H/2\rceil,\ H>1.
 \tag{2}
$$

At one site delete the six plaquettes based there joining its four outgoing links. Each retains three staples, costing $3/12$ by the [sharp barrier](staple-barrier.md). Restoring the six costs $6\cdot3/2$ by unnormalized comparison. For a rectangular array bisect one side. If the transverse site count is $S$, at most $3S$ plaquettes meet both groups of starting sites. Indeed such a plaquette uses the cut direction and one of three transverse directions. Its base lies on the last lower layer, with transverse position inside the rectangle since the sole upper site is the base shifted across the cut. Delete those terms, tensorize the two child bounds, then restore at cost $9S/2$ in $B$. Previously deleted terms stay absent in a child, which can only reduce the counts used in this proof. After a round of four bisections the largest child side is at most $m$. Applying the argument with upper bounds on side lengths gives (2) also for shorter rectangular children, skipping cuts of singleton sides. Only a maximum of child constants is used, so $C_\epsilon$ occurs once.

## What changes in the hierarchy?

Use the centered block convention of [§7.1, pp. 36–38](https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=36). With $n\ge k+2$, the first and second cubes at the common root have sides $H_1=L_n$, $H_2=L_nL_{n-1}$ in fine sites. Odd block ratios make the first cube a subset of the second. The second constant in (1) is the first multiplied by

$$
 \exp\{\beta[B(L_n L_{n-1})-B(L_n)]\}.
$$

For example if both ratios are three, $B(2)=76.75$, $B(3)=369.25$ and $B(9)=8271.25$ is obtained through $9\to5\to3$. These are upper bounds for the chosen proof, with no assertion that the schedule stays at three. More generally the sides $H_t=\prod_{i=0}^{t-1} L_{n-i}$ give $B(H_t)=O(H_t^3)$ by the geometric series of halved sides. The accumulated exponent differences telescope. At fixed target level $k$ this cost is of order $\beta(a_k/a)^3$ in the logarithm, compared with only $2\log(1/a)$ available from the resolvent. Even the first bound loses its positive power since $B(1)>8\pi^2/33$.

One must distinguish the conditional mean in (1) from conditioning on a noisy predictor. Let $P_t$ condition on the exterior of $I(H_t)$ **and** $U_{n-t}$ in the common joint law. Then

$$
 \|v\|^2=\|v-P_1v\|^2+\|P_1v-P_2v\|^2+\|P_2v\|^2 .
$$

Indeed the exterior shrinks and the next output is independent of the fine field given the preceding output. Consequently $P_2P_1v=P_2v$ on this fine input, even though the conditioning sigma algebras need not be nested. The first loss and the cumulative loss are bounded by (1) for $H_1,H_2$, respectively, by contraction of expected variance under extra conditioning. The same identity with $E_{H_t}$ holds by ordinary nesting. In particular these bounds retain the boundary explicitly. They do not upper bound the full loss given only $U_{n-t}$.

## A bound directly on the coarse mean

Set $f_i=T_i v=\mathbb E[v\mid U_i]$ and $z_i=\beta_i\kappa$ at the step $i\to i-1$, with the actual step penalty. There is also a derivative estimate requiring **no** fixed exterior. For any one output bond $b$,

$$
 \frac{3}{z_i^2}\|\nabla_b f_{i-1}\|^2
 \le \|f_i\|^2-\|f_{i-1}\|^2 . \tag{3}
$$

In fact at fixed $V=U_{i-1}$ differentiate the numerator and denominator of the conditional mean under the integral over the incoming field and its predictor choices. The derivative in a unit tangent direction is the conditional expectation of

$$
 (f_i-f_{i-1})\ \partial_b[-z_i s(V_b Q_b^{-1})].
$$

The full score vector has norm at most $z_i/\sqrt3$ by the Hilbert–Schmidt norm of a unitary and the $1/3$ in the trace. Conditional Cauchy–Schwarz and integration give (3). The positive denominator and smooth output density justify differentiation at each finite cutoff. The hard incoming predictor branches are never differentiated.

In particular for arbitrary choices of one bond at each scale,

$$
 \|f_{n-2}\|^2+
 \frac{3}{z_n^2}\|\nabla_{b_1} f_{n-1}\|^2+
 \frac{3}{z_{n-1}^2}\|\nabla_{b_2} f_{n-2}\|^2\le\|v\|^2.
$$

Summing to $k$ still costs at most $\|v\|^2\le4C_k^2$ including the terminal mean. One can use the average over output bonds at each step. Using the **sum** instead would cost the number of bonds. In particular for the finitely many bonds of the two level-$k$ stencils, the summed derivative cost at that level is bounded by the stencil count times $z_{k+1}^2\|v\|^2/3$, uniform on the fixed-$k$ tails. The step coupling stays bounded there by the fixed-level bands of §7.2. These bounds survive the ordered limits as uniform estimates, without identifying a limiting gradient.

The unresolved estimate is on $\langle d_k,f_k\rangle=F_1$ and its analogues for $v_j$. A nearly constant function of each one bond can still have a sizeable collective component. The direct bisection estimate loses too much at interfaces, while (3) controls a single derivative or an average. A way forward would be to control the sum of the derivatives paired with the two stencils through successive conditional means without paying the full number of their ancestors.
