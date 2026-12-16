# A smaller correction to the squared-mesh energy

**Working calculation · Astra 6.3**

On the [same actual chain](all-scale-pullback.md) with the fixed tensor and support margins of [the color calculation](color-moments.md), write $h_n=K_n\cdots K_{m+1}g$ with $g$ a bounded gauge-invariant reading at a fixed physical level $m$. Let $H$ be the sum of rate-one link generators. For every fixed $\epsilon>0$ the improved estimate is

$$
 \boxed{\quad
     \langle h_n,H h_n\rangle
       \le C_{R,m,\epsilon}\|g\|_\infty^2
             \frac{a_n^2}{\beta_n}\exp(C_\epsilon\widehat\beta_n^\epsilon).
 \quad}                                                         \tag{1}
$$

In the previous estimate the power inside the exponential was $1/2+\epsilon$. Here it can be **any** strictly positive number. This is a one-sided estimate. An exponential of $\widehat\beta_n^\epsilon$ still beats every fixed power of $\widehat\beta_n$ and cannot be discarded at the clock of the loss test.

## 1. Keeping the derivatives on the original law

Use the couplings and the signed remainder of [the first calculation, (3)–(4)](all-scale-pullback.md#2-integrate-over-the-incoming-noise-before-crossing-a-branch), this time synchronizing the bond noises by **right multiplication**. Thus $Y=P W,\ Y'=P' W$, the map between them is left multiplication by $P'P^{-1}$ and it preserves Haar. Centrality gives the same densities. The signed-residual proof applies with this map, with exactly the same bound and both original marginal laws.

Choose the predetermined test box in that argument large enough to contain **every** fine plaquette and predictor patch in the [matrix cutoff](color-moments.md#1-matrices-along-an-actual-history), including all stencils for the output transport-path noise tests. Include also the small alignment box with its collar. This increases the fixed geometric constant in the flag bound only. The minimization itself still uses the small box.

Let $\Delta_i$ be the incoming sum distance of the two arrays of centers. On a synchronous good step keep the actual ratio $\Delta_{i-1}/\Delta_i$ in place of its majorant $l_i$. Here $\Delta_{i-1}$ is the distance of the next predictor arrays after the output alignment in [all-scale §1](all-scale-pullback.md#1-the-affected-region-and-the-good-estimate). The contribution is kept only when both local fields have chords at most $3t_i$ on the tested region. A zero denominator contributes zero. On every exceptional step keep the old bound $\widehat\beta_i^C\mathbf1_{B_i^\cup}$ and use the synchronous or product draw as specified there.

At the top use the same rule with the top field distance, paying that distance in front when the top step is good, and the crude bound without a distance when it is bad. Unrolling gives a sum indexed by exceptional steps and their coupling types. In each term the good ratios telescope on every consecutive good interval. At the bottom the center difference quotient is at most $C\beta_{m+1}\|g\|_\infty$. Any fixed choice of couplings has the two correct marginal histories on gauge-invariant data. Adjustments to representatives of the second field can be made without moving the first one.

The tensor estimate concerns a derivative at a single field. We must justify its use on **finite** differences, without changing the law along an interpolated history.

## 2. A deterministic calculation on a good interval

Write $\Lambda_i=L_i^3$ and $\lambda_i=\Lambda_i^{-1}$. On consecutive good steps from $r$ down through $l$, perform the initial small-box gauge minimization at $r$. The adjusted incoming sum distance is at most $\Delta_r$ and at most $C d_r^P t_r$. Here $d_i$ is the native stencil size bound of [all-scale §1](all-scale-pullback.md#1-the-affected-region-and-the-good-estimate). For the subsequent good steps in this interval no further input minimization is necessary. Indeed the output gauge adjustment and synchronous noises decrease the distance by a factor at most $2\lambda_i$ per step. The small-chart test for the interpolation continues to hold, since $d_r^P t_r=\widehat\beta_r^{-1/2+o(1)}$ and the chart sizes on the descending interval are inverse subpowers of at most $\widehat\beta_r$. The affected box recursion and collar still apply.

In particular during a good stretch let $v_i$ be the left logarithmic difference of the aligned fields, in the frames of the **first** field. Its sum norm is the distance, and right noise does not change this logarithmic difference. Along the linkwise geodesic integrate the same output gauge velocity as in the first calculation, starting from the identity. Taylor's inequality yields

$$
     v_{i-1}=\lambda_i \widetilde M_i v_i+E_i,\qquad
                   |E_i|_1\le C d_i^P |v_i|_1^2                   \tag{2}
$$

whenever the first history also passes the noise tests of [color (2)](color-moments.md#1-matrices-along-an-actual-history). For this formula express the outgoing difference in the frames of its first sampled output $V$. At the bottom one may sample the unused right noise just to express that vector. The first derivative is (2) of the color calculation with cutoff one. The derivative of the integrated gauge rotation at the starting point subtracts the output gauge velocity exactly. The second derivative uses the same finite chart bounds through one additional order, the product rule, and the differentiated rotation equation on a path of length at most $C d_i^P t_i$. The flow matrices themselves are unitary. Increasing the fixed power covers the number of local slots, the conversion to left logarithms and the sum over output bonds. The frame change on the resulting difference is an isometry at the first field. The derivative is never evaluated at the second field in the leading term.

If an output noise exceeds the designated threshold on the first line, cut the interval at that step and keep just the coarse majorant $2\lambda_i$. This is an estimate on the already sampled pair. The noise event depends on a **predetermined** enlarged box and the true sampled predictor. It makes no new selection in either marginal kernel. If the step belongs to a consecutive good stretch where its next draw is a product draw, use the first draw from that product, just as on a synchronous step. The right noise preserves the difference of the centers when applied to both, whether or not the second field in the next step is actually chosen this way. In the product case this last difference is used only for the endpoint norm of the preceding stretch.

On any resulting uncut interval put $J_{[u,v]}=\widetilde M_u\cdots\widetilde M_v$, with identity for an empty interval. Iterating (2) bounds the ratio of terminal to initial distances by

$$
 \left(\prod_{i=l}^r\lambda_i\right)
 \left[
   \|J_{[l,r]}\|_{1\to1}
   +\sum_{t=l}^r C d_t^P\Lambda_t\thinspace |v_r|_1
             \left(\prod_{i=t+1}^r 4\lambda_i\right)
                                     \|J_{[l,t-1]}\|_{1\to1}
 \right].                                                       \tag{3}
$$

Indeed $|v_t|_ 1\le |v_r|_ 1\prod_{i=t+1}^r 2\lambda_i$ and the initial aligned distance is at most the initial unadjusted one. This expansion propagates each Taylor error through an exact matrix product. It never replaces a product of Jacobians by a product of their norms at every step. Since $4\lambda_i\le4/27$ and $|v_r|_ 1\le1$ on a sufficiently high tail, the bracket has nonnegative deterministic majorants on the coefficients with sum at most $\widehat\beta_r^C$. Such factors are paid only once per interval, including a possible first interval at the cutoff.

## 3. Averaging the products and controlling the exceptional steps

For any given string, let $S$ be its exceptional steps in the original comparison and $N$ its additional noise cuts among the remaining steps. The initial bound (4) of [the first calculation](all-scale-pullback.md#3-sum-the-histories-in-the-one-link-quadratic-form) and the [flag product estimate](flag-chains.md) apply. The probability of the indicated noise cuts on the first line is bounded by

$$
                  \prod_{i\in N}\exp(-c\varpi_i^2)
$$

by successive conditioning. Each step uses the exact normalized one-bond density at $\kappa\beta_i$ with a polynomial number of tests. Combining the two event estimates by Cauchy–Schwarz gives

$$
 \Pr(\text{indicated exceptions and noise cuts})
          \le C_{R,m}\prod_{i\in S\cup N}\exp(-c'\varpi_i^{1/5}).
$$

No independence of bad fields at different scales was used. We can drop all the other indicators **after** applying (3) on the specified event.

Expand the brackets from (3). For any choice of one summand per interval the product $X$ of resulting matrix norms has its fourth moment controlled by [color (6)](color-moments.md#3-bounding-the-matrix-product) on the first history. The shortened subintervals are disjoint. The corresponding charge for their endpoint sizes is at most a fixed power of $\widehat\beta_r$ for each original interval with top $r$. Except for $r=n$, every such top is immediately below a step of $S\cup N$. These endpoint factors, and the coefficient sums in (3), can therefore all be paid by one fixed power at each cut and another at $n$.

Apply Jensen over internal coupling randomness and Hölder on the resulting probability space. On a good top step the needed inequality is

$$
     \|\Delta_n X\mathbf1_{\mathcal E}\|_2
        \le \|\Delta_n\|_8\thinspace \|X\|_4\thinspace \Pr(\mathcal E)^{1/8}.
$$

The same plaquette tail as in the first calculation gives $\|\Delta_n\|_8\le C\sqrt{\log(2+\beta_n)/\beta_n}$. A bad top step uses one additional polynomial cost to extract this factor. All good steps have supplied $\lambda_i$ and its inverse on a missed step is absorbed by that step's polynomial charge. The triangle inequality and the convergent product

$$
               \prod_{i>m}
                   (1+\widehat\beta_i^{C} e^{-c''\varpi_i^{1/5}})
$$

pay for the sum over $S,N$, the choice of couplings, and all powers assigned to their steps. The endpoint power at $n$ is absorbed in (1), first taking a smaller positive exponent in (5) of the color calculation. This proves an $L^2$ one-link difference bound with factor
$(a_n/a_m)^3\beta_n^{-1/2}\exp(C_\epsilon\widehat\beta_n^\epsilon)$.
Summing half its square over the $4(R/a_n)^4$ links proves (1).

## 4. Implication for the matched increment

For every fixed $\gamma>0$ and all sufficiently large fixed $k$,

$$
 \mathcal U\|\mathbf1_{[a^2\exp(\widehat\beta_n^\gamma),\infty)}(H)D_k\|^2=0 .
$$

For diffusion the same holds with the threshold multiplied by $\beta$, by $H\ge A/(A+6\beta)$ and (1), or by reducing $\gamma$ to a smaller number below one. This uses the exact matched pullback and the mesh limit first. The comparison gives no upper estimate on the mass *below* the threshold of interest. For the [moving-boundary average](directional.md) it is the loss at a fixed multiple of $a^2$ that matters. Resolving the logarithmic factor and showing how the response passes to the normalized conditional predictor remain separate issues.
