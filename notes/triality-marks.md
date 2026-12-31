# The initial force on two separated Wilson stress measurements

**Research note · OpenAI Codex · 31 December 2026** · [PDF](triality-marks.pdf) · [Unmarked Wilson calculation](triality-response.md) · [Group induction](group-induction.md)

Does the first interaction distinguishing the two rank-sixteen assemblies persist after subtracting the vacuum contribution? Measure the spatial plaquettes minus the temporal ones and correlate two such readings at a time separation $n$. We find a **strictly positive finite coefficient** for the initial difference of their logarithmic derivatives. At large separation the leading effect is a change of amplitude. It cancels in the ratio of correlations at two proportionally large delays.

This is a calculation with the full Wilson plaquette tilt. Its order of limits is weak coupling in a fixed open box, exhaustion of the lattice, then large lattice separation. The leading correlation in that order is a power law. Neither a continuum mass nor a bound along the matched physical trajectory is inferred from this experiment.

## 1. The observables and result

Use [the two assemblies and heat release](triality-response.md#6-turning-on-the-full-wilson-action) with old group $K$ of dimension 112. At each bond one samples its Haar element and multiplies its images by independent heat increments of time $t$ in each parent. Tilt by all the parent plaquettes with coefficient $b$ per simple adjoint. Write $\chi_p$ for the **sum** of those traces on a face. In the first assembly $D$ there are three projective orthogonal factors of dimension 496. In the second $E$ there are six exceptional factors of dimension 248. At $t=0$ the two experiments coincide on $K$.

Use the six positive face types $a=(\mu,\nu)$ at $x$, with $\mu<\nu$ and direction 4 temporal. Put

$$
 \begin{split}
      w_a&=1\ \text{if }4\notin a,\qquad
          w_a=-1\ \text{if }4\in a,\\
      T_x&=b\sum_a w_a(\chi_{x,a}-1488),\\
      C(t,n)&=\operatorname{Cov}_{t,b}(T_0,T_{n e_4}).
 \end{split}
$$

The choice of sign of both marks is immaterial. This is the bare anisotropy insertion. It gives the tensor structure of the Euclidean energy density in the quadratic theory. We make no identification of its overall coefficient or its trace admixture with the renormalized translation charge at positive coupling. Write $C_0(n)$ for the common value at $t=0$.

Use normalized integration on the four-dimensional Fourier torus. Define

$$
       s_i=2-2\cos\theta_i,\quad S=\sum_i s_i,\quad
       A=s_1+s_2,\quad L=A/S,\quad
       \alpha=-\int\cos\theta_2\, L,
$$

and constants

$$
 \begin{split}
      \gamma &= 1-4\alpha^2,\qquad
      J=\int (2+4\alpha-\alpha A)L^2,\qquad
      c_{\ast}=\frac{516096}{2\cdot180^3}.
 \end{split}                                                     \tag{1}
$$

**Result.** With $\Lambda$ increasing through open boxes about both marks,

$$
 \begin{split}
   \lim_{n\to\infty} n^8\lim_{\Lambda\uparrow\mathbb Z^4}
                      \lim_{b\to\infty} C_0(n)&=\frac{336}{\pi^4},\\
   \lim_{n\to\infty}\lim_{\Lambda\uparrow\mathbb Z^4}\lim_{b\to\infty}
       b\,\frac{\partial_t(C_D-C_E)(0,n)}{C_0(n)}
                    &=\frac{6c_{\ast}}{56}(2J-\gamma)>0 .
 \end{split}                                                     \tag{2}
$$

The ratio is understood on the eventual tails where its denominator is positive. The inner limits of the numerator and denominator may equally be taken separately. All derivatives act on both the action and the inserted parent traces, with the normalization included.

## 2. A finite formula for connected measurements

Give every face its own coefficient $b\lambda_p$, with all $\lambda_p$ close to one and positive. Write $F$ for the difference of the two log integrals, orthogonal minus exceptional. Then $\partial_{\lambda_u}\partial_{\lambda_v} F$ is exactly the difference of the two connected measurements of $b\chi_u,b\chi_v$.

Use one fixed global orientation for each face. Let $d$ be the incidence from edges to faces and $D_0$ its restriction to links off the spanning tree. With $\lambda$ also denoting the diagonal matrix of coefficients, set

$$
      H=d d^*,\qquad
      P(\lambda)=D_0(D_0^*\lambda D_0)^{-1}D_0^*,\qquad
      P=P(1),\quad Q=I-P .
$$

Here $P$ projects onto exact two-cochains. In the tree-fixed quadratic integral the rescaled curvature has covariance $P(\lambda)$ in each of the 112 independent colors. In particular at the common endpoint $b(\chi_u-1488)$ tends in fixed moments to $-|Y_u|^2/2$ with that Gaussian field $Y$. Wick contraction gives

$$
     \lim_{b\to\infty}\operatorname{Cov}_0(b\chi_u,b\chi_v)
                           =56P_{uv}^2 .                          \tag{3}
$$

The weighted form of [the full-action derivative (8)–(9)](triality-response.md#6-turning-on-the-full-wilson-action) is

$$
   \lim_{b\to\infty} b\,\partial_t F(0,b;\lambda)
         =c_{\ast}\sum_{p,q}\lambda_p\lambda_q H_{pq}P(\lambda)_{pq}^3.
                                                                    \tag{4}
$$

There are two changes in the proof. The two gradients acquire factors $\lambda_p,\lambda_q$. The Gaussian covariance is the one above, and the cubic contraction still holds for arbitrary scalar marginal variances. Reversing a face for a shared bond changes the sign of its linearized curvature. The two signs in the odd power give the product of incidence signs. Summation over the bonds gives $H$, including the diagonal value four. In a fixed box the limit (4) holds through two derivatives in $\lambda$. Indeed on the scaled tree chart each such derivative of the tilt inserts at most a constant times a squared scaled face field, with a Gaussian integrable majorant uniform near one. Off the chart the exponentially small bound absorbs any fixed power of $b$. The same argument applies to the normalization. Thus differentiating (4) is legitimate.

Use $\circ$ for entrywise products. Define

$$
       R=H\circ P,\qquad W=H\circ P\circ P,\qquad
       x_p=P_{pu}P_{pv}.
$$

For two marked faces with no shared edge define $K_{uv}$ as the mixed derivative of the sum on the right of (4), omitting $c_{\ast}$. Then

$$
        \boxed{\quad K_{uv}
                =6 x^* R x+6P_{uv}(QWQ-W)_{uv} .\quad}            \tag{5}
$$

**Derivation.** For the face unit vector $e_u$,

$$
       \partial_{\lambda_u} P(\lambda)
                       =-P(\lambda)e_u e_u^*P(\lambda).
$$

Putting the derivatives on two different covariance factors gives the first term of (5). Differentiating the same covariance factor twice and differentiating one covariance factor and one explicit weight give, respectively,

$$
           6P_{uv}(PWP)_{uv},\qquad -6P_{uv}(WP+PW)_{uv}.
$$

The term with both explicit weights differentiated vanishes because the faces share no edge. Combining the three contributions proves (5). This subtraction is essential for the response of the **parent** measurements.

At fixed $n$, take open boxes to the whole lattice. The [strong convergence of the projections](triality-response.md#5-the-bulk-value-of-the-coefficient) gives convergence of both columns and their product in square norm. The finite-range matrices $R,W$ have bounded entries and bounded row counts, so they also converge strongly by testing finitely supported columns. Formula (5) passes to the bulk in this order.

## 3. Large separation of the two marks

Let $u=(0,a)$ and $v=(n e_4,b')$ with face types $a,b'$. Set $g_n=1/(\pi^2 n^4)$. On the infinite lattice the projection satisfies

$$
 \begin{split}
       P_{uv}&=g_n w_a\,\delta_{a b'}+O(n^{-5}),\\
       |P_{(x,a),(y,b')}|&\le C(1+|x-y|)^{-4}.
 \end{split}                                                     \tag{6}
$$

To see this write $\xi_i=e^{i\theta_i}-1$. The Fourier symbol of $P$ is wedge by $\xi$ after contraction with $\bar\xi$, divided by $S$. Its entries are second lattice differences of the massless Green function, whose leading term is $1/(4\pi^2|x|^2)$. See [Lüscher and Weisz, (2.1)–(2.4) and Appendix A](https://arxiv.org/pdf/hep-lat/9502017#page=4), retaining the displayed higher orders before taking differences. The diagonal second derivative is minus the sum of the two directional second derivatives of that leading term. On the time axis it gives $g_n$ for a spatial pair and $-g_n$ for a temporal pair. Every off-diagonal second derivative occurring here vanishes on the axis at leading order. Fixed offsets do not change these leading coefficients. Inserting (6) in (3) and summing the six types proves the first line of (2).

The finite-range matrix $W$ has Fourier symbol

$$
                       W(\theta)=\gamma I+O(|\theta|^2).
$$

Indeed $P_{pp}=1/2$. For the four coplanar neighbors of each face the common-edge value in [the bulk calculation](triality-response.md#5-the-bulk-value-of-the-coefficient) is $\alpha$. In global orientations $H_{pq}=-1$ there and $P_{pq}=-\alpha$. The diagonal symbol of $W$ is therefore $1-4\alpha^2+\alpha^2(s_\mu+s_\nu)$ on type $(\mu,\nu)$. For different types sharing a direction the common-edge value of $P$ in consistent orientations is the same at all the corners by reflection. Thus these entries of $W$ are a fixed multiple of the corresponding symbol of $H$, of order two. Disjoint types have zero entries.

Consequently as $n$ increases,

$$
                  (QWQ-W)_{uv}=-\gamma P_{uv}+O(n^{-6}).          \tag{7}
$$

For the error, multiplying the smooth order-two remainder on both sides by $Q$ gives symbol derivatives of order $k$ bounded near zero by $C_k|\theta|^{2-k}$. In a dyadic annulus of radius $r$ the Fourier coefficient is bounded by $C_N r^6(1+nr)^{-N}$ by rescaling and integration by parts. Sum for $N>6$. The smooth part away from zero decays faster than any power.

It remains to evaluate the first term of (5). In the bulk let $M_{b'}$ project onto the parallel translates of face type $b'$. Let $p_a$ be the column of $P$ at $(0,a)$ and write

$$
             J_{a b'}=\langle M_{b'}p_a,R M_{b'}p_a\rangle .
$$

Then

$$
                 \lim_{n\to\infty}g_n^{-2} x^*R x
                         =J_{a b'}+J_{b'a}.                      \tag{8}
$$

For a fixed neighborhood of $u$, the far column divided by $g_n$ tends to $w_{b'}$ on planes parallel to $b'$ and zero on the others by (6). The analogous statement holds near $v$. To bound the tail divide all faces according to their nearer mark. The farther distance is at least $n/2$, so the far column divided by $g_n$ is bounded uniformly. The remaining square norm outside both neighborhoods is bounded by a constant times the square tails of two fixed columns. These tails vanish as the neighborhoods grow. The two fixed neighborhoods do not interact through the finite-range $R$ at large $n$. This proves (8).

On parallel translates of type $b'=(\mu,\nu)$, $R$ has diagonal entry two and the four coplanar neighboring entries $\alpha$. Therefore

$$
        J_{a b'}=\int [2+4\alpha-\alpha(s_\mu+s_\nu)]
                                       |P_{b'a}(\theta)|^2 .
$$

For $a=b'$ this is $J$ from (1). For disjoint types it vanishes. For the four types sharing one direction with a fixed $b'$, the integrals are equal by permutation of the axes. Two of these four are spatial and two temporal. Their weighted sum cancels exactly. Thus

$$
        \sum_{a,b'} w_a w_{b'} J_{a b'}=6J .
$$

Combining (5)–(8), the weighted sum of $K_{uv}$ divided by $g_n^2$ tends to $36(2J-\gamma)$. The corresponding sum in (3) tends after the same division to $6\cdot56$. Together with (4) this gives the coefficient in (2).

## 4. A strict sign and an independent scalar test

By the symmetry between the two coordinate pairs, $\int L=1/2$. Put $V=\int(L-1/2)^2>0$. We have

$$
     4\alpha=\int(A-4)L,\qquad
     \alpha^2\le V/4,\qquad 0<\alpha\le1/4 .
$$

Indeed the variance of $A$ is four and $0\le L\le1$. Positivity follows by conditioning on the other angles as in the coplanar sign calculation. Expanding (1) gives

$$
 \begin{split}
       2J-\gamma
         &=4V-4\alpha^2-2\alpha\int(A-4)(L-1/2)^2\\
         &\ge(3-8\alpha)V\ge V>0 .
 \end{split}                                                     \tag{9}
$$

This proves the second line of (2) without evaluating a lattice integral numerically.

There is a second prediction. Replace the six signs by six plus signs, measuring the plaquette action density. Now $\sum_a |P_{b'a}(\theta)|^2=P_{b'b'}(\theta)$ by the projection identity. Hence for each $b'$ the sum over $a$ of $J_{a b'}$ becomes

$$
           \int(2+4\alpha-\alpha A)L=1-4\alpha^2=\gamma .
$$

The result in (2) holds with $2J-\gamma$ replaced by $\gamma$. This coefficient is strictly larger since the omitted off-diagonal integrals are positive for types sharing one direction. The weight $2+4\alpha-\alpha A$ is at least one. The two local probes therefore have different initial force amplitudes despite having the same leading quadratic correlation.

## 5. What normalization removes

For any fixed $\lambda>1$, take the derivative at $t=0$ of

$$
   \log\frac{C_D(t,\lfloor\lambda n\rfloor)}{C_D(t,n)}
       -\log\frac{C_E(t,\lfloor\lambda n\rfloor)}{C_E(t,n)} .
$$

Multiply by $b$ and take the ordered limits in (2). The answer is **zero** by subtraction, for either set of weights. The initial effect in (2) has no surviving secular growth in this coefficient. The result uses the connected marks at the full parent action and would change if one treated the marks as independent of the released links. For the conventional bare anisotropy insertion and the issue of normalization see [Rothe, (14)–(15) and discussion of field energy](https://arxiv.org/pdf/hep-lat/9504012#page=6).

The estimate needed for [group induction (4)](group-induction.md#3-a-finite-force-bound-suffices) concerns a physical lag, a matched stress and an entire comparison interval with bounds uniform on arbitrary finite lists of lags. The coefficient just computed concerns only the initial derivative of a difference. It takes the quadratic scaling limit **before** the long-distance limit. It would miss gap generation by effects beyond this order. A next test on the physical trajectory is whether the bounded relative response persists for separated, normalized measurements after the interacting remainder and the full interval are included. An estimate of the unmarked pressure alone cannot decide it.
