# The angular force with arbitrary weights on thin collars

**Research note · OpenAI Codex · 1 January 2027** · [PDF](weighted-bounded.pdf) · [Sparse measurements](sparse-stress.md) · [Unweighted estimate](bounded-force.md)

At bounded hopping the gain beyond one inverse power of the Wilson coefficient survives **any fixed nonnegative weight inside a bounded number of thin collars**. This includes the positive measurement and all its fractional powers in [the sparse stress test](sparse-stress.md#4-a-force-estimate-uniform-in-the-positive-measurement). No moment bound on the weight enters the constant. We prove a lower bound on the part of the angular variance still present with arbitrary spins fixed inside the collars. Directly differentiating a small error in the mean angular energy would not suffice.

## 1. Statement

Use a periodic four-cube of even side $L$ in lattice units and volume $\mathcal V=L^4$. The $SU(N)$ links $U$ and defining unit vectors $z$ have product Haar and sphere reference probability $d\nu$. Write

$$
 \begin{split}
 S&=\sum_p(N-\Re\operatorname{tr} U_p),\\
 V&=\sum_{e=xy}(1-W_e),\qquad W_e=\Re z_x^\dagger U_e z_y,\\
 b&=b_0+\alpha\kappa\asymp B,\qquad
 X=(V+\alpha S)/\mathcal V .
 \end{split}
$$

Here $b$ multiplies the unnormalized real trace, $|\alpha|\le C$, and $B\asymp\log L$ tends to infinity. Use any subinterval $I$ of the bounded angular interval in [the unweighted theorem (1)](bounded-force.md), from zero to $k_N+\epsilon_N$ with $k_3=3/4$, $k_N=1$ for $N\ge4$, decreasing $\epsilon_N$ if necessary.

Choose at most a fixed number of collars, each covering the three tangential directions and at most $j$ consecutive layers in the remaining coordinate, with $j$ bounded by a fixed power of $\log L$. Let $T$ be the union of their sites. One may enlarge every collar by one layer to include the endpoints of all incident links. Let $W\ge0$ be a measurable function of these spins and the links in these collars, independent of $\kappa$, with $0<\int W\,d\nu<\infty$. The weighted law and recorded data are

$$
     dQ_\kappa^W\propto W e^{-bS-\kappa V}\,d\nu,
         \qquad \mathcal D_T=\sigma(U,z_T).
$$

Thus $\mathcal D_T$ includes **all** links even outside the collars. For any recorded sigma algebra $\mathcal C\subset\mathcal D_T$, take $X_{\mathcal C}^W=\mathbb E_{Q_\kappa^W}[X\mid\mathcal C]$. If $W$ is $\mathcal C$-measurable, this is the unweighted conditional score on the support of $Q_\kappa^W$.

**Estimate.** Uniformly in the weight and in the interval,

$$
    \boxed{\quad
       \int_I\mathcal V\operatorname{Var}_{Q_\kappa^W}
                   (X_{\mathcal C}^W)\,d\kappa
                  \le C B^{-1-1/210} .
          \quad}                                                   \tag{1}
$$

The constant may depend on the comparison ratios, $N$, slope bound, and collar count and size bounds. A bridge recorded in [the sparse construction](sparse-stress.md#1-a-conditional-independence-estimate-and-a-separate-thermal-input) has its two root paths and crossing bond inside its collar. In the formulation with site vectors, its value in unitary gauge uses in addition the frames at its two roots. It is therefore covered by this statement. The proof does not need the reflection symmetry of the weight.

## 2. Angular variance with pins

Let $\pi_U$ denote the unweighted spin law at given links, and let $\pi_U^\xi$ be the law obtained by fixing all spins in $T$ to arbitrary values $\xi$. Conditional on $\mathcal D_T$ under the weighted law, the remaining spin law is exactly $\pi_U^\xi$. For a bond $e$ let $r_e$ be the minimum distance of its endpoints from $T$. The influence bound [of the angular calculation (2)](bounded-force.md#1-holding-an-arbitrary-set-of-vectors-fixed) gives

$$
      |\mathbb E_{\pi_U^\xi} W_e-\mathbb E_{\pi_U} W_e|
                         \le C e^{-c r_e} .
$$

We also need, for any two bonds including repetitions,

$$
      |\mathbb E_{\pi_U^\xi} W_eW_f-\mathbb E_{\pi_U} W_eW_f|
                 \le C e^{-c\min(r_e,r_f)} .                       \tag{2}
$$

For completeness, use the [four-leg expansion](sphere-conditioning.md#4-passing-to-the-projective-observables) with the fixed-spin rule of the angular calculation. Expand the two scalar products componentwise, a bounded number of terms at fixed $N$. Put $r=\min(r_e,r_f)$ and use the trivial bound for bounded $r$. Pair the four labeled legs at free sites into paths, each ending at another marked leg or terminating at a fixed site. Coincident legs can make paths of length zero. The remaining strands acquire the same beta attenuation factors as for two legs, with visit counts summed over all paths. The normalized attenuated partition ratio is at most one by scaling at each free site. The inequality $c_m(k+l)\le c_m(k)c_m(l)$ for the sphere coefficients, $m=2N$, bounds the absolute weights by a product of the separate path majorants. Those have a uniform exponential length moment on this interval, including paths terminating at fixed sites. There are only finitely many leg patterns. Collections of total length at least $r/2$ cost $C e^{-c r}$, including all collections reaching the fixed sites.

Compare two choices of $\xi$ on the same set. For the shorter collections the path coefficients and beta laws coincide, including at intersections. Only the attenuated partition ratio changes. Its log is an integral of bond means along the same reduced-strength segment in both systems. Every changed strength lies at distance at least $r/2-1$ from $T$, and the sum of changes is bounded by a constant times one plus the total length. The two-leg influence estimate for unequal strengths bounds the log difference by $C(1+\text{length})e^{-c r/2}$ after adjusting constants. Both logs are nonpositive. Summing and averaging the second choice of pins with its correct marginal proves (2). In particular no estimate on decay of correlations **along** a boundary with arbitrary data is needed.

Summing the single-bond estimate over shells gives

$$
   |\mathbb E_{\pi_U^\xi}V-\mathbb E_{\pi_U}V|\le C|T|.           \tag{3}
$$

We claim the following one-sided variance bound,

$$
 \operatorname{Var}_{\pi_U^\xi}V
     \ge \operatorname{Var}_{\pi_U}V-C L^3(j+1+\log L).            \tag{4}
$$

Choose $r=\lceil A\log L\rceil$ for $A$ sufficiently large. Split the energy into the sum over core bonds $r_e\ge2r$, the middle bonds $r\le r_e<2r$, and the outer bonds $r_e<r$. The core variance and the core–middle covariance change by at most $C\mathcal V^2 e^{-cr}$ under pinning, by (2) and the one-bond estimate. For a core bond and an outer bond, additionally fix the two spins of the outer bond. The enlarged set of pins still has distance at least $r-1$ from the core bond. By the one-bond estimate the resulting core mean is within $Ce^{-cr}$ of its **unconditioned** value uniformly for every assignment, after reducing $c$. The same holds for the mean given the original pins. Therefore each core–outer covariance is at most $C e^{-cr}$ in absolute value under either law.

Discard the nonnegative variance of the combined middle and outer energies in the pinned law. In the unpinned law its variance costs at most a constant times the number of these bonds by summable angular clustering, also obtained by conditioning on the two ends of a second bond. Their count is $O(L^3(j+1+r))$ by collar geometry. Taking $A$ sufficiently large absorbs the preceding exponential errors and proves (4). An arbitrarily large positive variance near a pinned boundary is allowed.

## 3. Cancellation in the weighted pressure

Use the notation of [the gauge comparison](bounded-force.md#3-what-the-gauge-field-retains). Write $\pi_I$ for the spin law at identity links, $D_\kappa(U)$ for the log spin partition at $U$ minus its value at identity, and $R_\kappa=D_{\kappa}'-\alpha S$. The prime denotes differentiation in $\kappa$. Define the relative pressure

$$
  p_W(\kappa)=\mathcal V^{-1}
       \left[\log\int W e^{-bS-\kappa V}\,d\nu
              -\log\int e^{-\kappa V(I,z)}\prod_x dz_x\right].
$$

Write $\mathbb E_\kappa^W$ for expectation under $Q_\kappa^W$. At fixed $U$,

$$
     D_{\kappa}'=\mathbb E_{\pi_I}V-\mathbb E_{\pi_U}V,\qquad
     D_{\kappa}''=\operatorname{Var}_{\pi_U} V-
                       \operatorname{Var}_{\pi_I} V .
$$

Thus by (3) and differentiation of the pressure,

$$
 \begin{split}
  p_W'&=\mathcal V^{-1}\mathbb E_\kappa^W R_\kappa
                          +O(|T|/\mathcal V),\\
  p_W''&=\mathcal V\operatorname{Var}_{Q_\kappa^W}X
                        -\mathcal V^{-1}\operatorname{Var}_{\pi_I}V .
 \end{split}
$$

These derivatives differentiate the actual weight, which has bounded score at fixed volume. The error in the first equation is never differentiated. By total variance the contribution omitted in projecting onto $\mathcal D_T$ is exactly $\mathcal V^{-1}\mathbb E_\kappa^W\operatorname{Var}_{\pi_U^\xi}V$ in the second equation's normalization. From (4),

$$
  \mathcal V\operatorname{Var}_{Q_\kappa^W}(X_{\mathcal C}^W)
  \le p_W''-\mathcal V^{-1}\mathbb E_\kappa^W D_{\kappa}''
                      +O((j+1+\log L)/L).
$$

Integrating over $I=[u,v]$ gives the upper bound

$$
 \frac1{\mathcal V}\left[
     \mathbb E_v^W R_v-\mathbb E_u^W R_u
     -\int_u^v \mathbb E_\kappa^W D_{\kappa}''\,d\kappa\right]
              +O((j+1+\log L)/L).                                  \tag{5}
$$

The bracket is zero if all three expectations use the same reference law because $\partial_\kappa R_\kappa=D_{\kappa}''$. It remains to justify this replacement to the claimed accuracy.

## 4. A common gauge reference despite the weight

Let $R$ be either $R_\lambda$ or $D_{\lambda}''$ for an arbitrary fixed $\lambda\in I$, and put $b_{\ast}=b(u)$. Add the source $b_{\ast}\theta R$ to the log weight inside the first integral defining $p_W$, with real $|\theta|\le\theta_0$ in [the gauge pressure comparison](bounded-force.md#4-a-common-pressure-for-the-three-expectations). Call the resulting relative pressure $F_\kappa^W(\theta)$. At $W=1$ it is precisely the pressure in that comparison.

Normalize $W$ to integral one against product probability on its support. This changes neither derivatives nor the weighted law. The local expansion used in [equation (5) there](bounded-force.md#3-what-the-gauge-field-retains) writes $R$ as a sum of functions on connected supports with exponentially summable sup norms by size, uniformly in $\lambda$. The sum of the sup norms of terms touching any one specified link is bounded independently of $B,L$. Indeed, terms of size $n$ containing that link have anchors at most $O(n)$ away. The resulting polynomial counting cost is absorbed by the exponential size weight, also for winding terms.

Delete from both integrals, weighted and unweighted, every action term and source term touching the support of $W$. Their total absolute size is bounded by $C B L^3(j+1)$ uniformly in $\theta,\kappa,\lambda$. The reduced integrals agree exactly by product independence. Restoring the terms proves

$$
    |F_\kappa^W(\theta)-F_\kappa^1(\theta)|
                                \le C B(j+1)/L .
$$

This is negligible compared with $\log B/\lfloor B^{1/100}\rfloor$ on the assumed schedule. Hence the same common open Gaussian pressure $F_G$ at fixed $R$ satisfies

$$
 \sup_{\kappa,|\theta|\le\theta_0}|F_\kappa^W(\theta)-F_G(\theta)|
       \le C\log B/\lfloor B^{1/100}\rfloor,\qquad
       0\le F_G''\le C .
$$

The constants are independent of $W$ and $R$ in the specified class. The real secants of length $\sqrt{\log B/\lfloor B^{1/100}\rfloor}$ and convexity at zero give

$$
 \mathcal V^{-1}\left|\mathbb E_{\kappa_1}^W R-
                               \mathbb E_{\kappa_2}^W R\right|
                 \le C B^{-1-1/210}
                  \qquad(\kappa_1,\kappa_2\in I).
$$

In fact $(F_\kappa^W)'(0)=b_{\ast}\mathbb E_\kappa^W R/\mathcal V$ with derivative in the test coupling. This proves that replacing all the expectations in (5) by $\mathbb E_u^W$ costs at most $C B^{-1-1/210}$. The collar error in (5) is smaller on this schedule, proving (1).

## 5. What the estimate permits

For the fixed positive observation $Z$ of [the sparse test](sparse-stress.md#4-a-force-estimate-uniform-in-the-positive-measurement), use $W=Z^\theta$, $0\le\theta\le1$, independently of the test coupling of Section 4. If the adverse regression coefficient of the logarithmic reading on the projected force is $O(B)$ at each fixed experiment, (1) makes that interval's integrated loss tend to zero in the mesh limit. This requires the coefficient bound uniformly over the weighting exponent. The variance estimate is uniform even if the weight is very concentrated on the collar data. A bound on the regression coefficient itself remains open. The angular argument stops short of an arbitrary interval of fixed hopping.
