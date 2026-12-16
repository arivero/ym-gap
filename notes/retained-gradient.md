# A gradient on the remaining field alone

**Working calculation · Astra 6.3**

**Extension.** The [iterated exchange](iterated-seams.md) now gives a fixed-physical-level error estimate for the conditional predictors too. It uses an additional step on the actual intermediate marginal.

The gradient in [the smooth-record bound](smooth-mean.md) was in a metric that included finer variables. Here we estimate the gradient of the predictor **after conditioning on $W$ alone**, with respect to the actual marginal law of $W$. Two facts are useful. The last noise gives a centered score with bounded components, and the [two-copy exchange](coarse-seams.md) makes the distant components nearly uncorrelated under the posterior. There is also a separate estimate for the matched source on the whole chain.

## 1. Conditional scores on the growing prefix

Use the [same prefix, notation and assumptions](coarse-seams.md). In particular $W=U_m$, $D\le\beta^{1/250}$, $b=\lceil\beta^7\rceil$ and the mesh tends to zero at fixed physical period. For a bounded gauge-invariant fine reading $f$ write $v_f(W)=\mathbb E[f\mid W]$. Write

$$
   S_e=d_{W_e}\log k(W\mid Q)
$$

using the final bond-noise density given the sampled predictor array $Q$ before that noise. Here $e$ denotes a bottom edge. At the prescribed fixed metric,

$$
      |S_e|\le C\beta,\qquad
      d_{W_e}v_f=\operatorname{Cov}(f,S_e\mid W).
$$

Differentiate the quotient of the two integrals with all finer variables and shared choices held fixed. This is smooth even for bounded measurable $f$, because all $W$ dependence occurs in the normalized product noise and the density is strictly positive. In particular one is never differentiating the singular part of a sampling rule.

We claim

$$
 \boxed{\quad
   \mathbb E|d_W v_f|^2
       \le C\beta^2 b^4\thinspace \mathbb E\operatorname{Var}(f\mid W)
                         +e^{-\beta^2/2}\|f\|_\infty^2 .
 \quad}                                                        \tag{1}
$$

In a fixed orthonormal Lie basis let $\Sigma(W)$ be the conditional covariance matrix of the score. Cauchy–Schwarz in an arbitrary unit direction first gives $|d_W v_f|^2\le\|\Sigma(W)\|_{\rm op}\operatorname{Var}(f\mid W)$. Use absolute row sums for the entries within $10b$ bottom steps. There are at most $C b^4$ per row and each costs $C\beta^2$.

For the other entries use [coarse-seams (2)](coarse-seams.md#1-a-conditional-separation-estimate) with **all** $W$ fixed. The same proof applies to two local neighborhoods separated in maximum distance by $10b$. One may use an inner ball of radius $b/4$ at the first site and freeze everything outside the concentric ball of radius $3b$ as the second terminal. The test about each position uses only a $C D$ neighborhood. Although a component of $S_e$ need not be gauge invariant at a bottom root, it is unchanged by the internal tree gauges fixing all bottom vertices. Its fixed component in these coordinates is therefore an allowed bounded observation in the exchange proof. Include every sampled tag in its stencil. This bounds the mean absolute value of each far entry by $C\beta^2 e^{-\beta^2}$. The sum even over **all pairs** is smaller than the displayed error at fixed $R$. This proves (1).

If $f$ is supported on two seams, the same estimate with $f$ in the first position and $S_e$ far away gives

$$
        \mathbb E\sum_{e:\thinspace d(e,\text{seams})>10b}
                      |d_{W_e}v_f|^2
                   \le e^{-\beta^2/2}\|f\|_\infty^2 .              \tag{2}
$$

For each edge first bound the first moment by exchange and then use the deterministic supremum $C\beta\|f\|_\infty$. The distance in (2) is in bottom units. These estimates do not require a pointwise Hessian bound on the coarse action.

## 2. A smooth observation of the moving mean

For the bounded matched predictor $f=G_{k,j}$ at a fixed depth, [coarse-seams (1)](coarse-seams.md) gives

$$
 \mathbb E|v_f-f|^2\le C_{R,j,k} b a_m,\qquad
 \mathbb E|d_W v_f|^2\le C_{R,j,k}\beta^2 b^5 a_m .               \tag{3}
$$

Both costs vanish. The estimates are uniform for sufficiently small changes of either endpoint within the same empty-arc margins at this fixed period. They concern the actual posterior mean of $f$. An additional averaging recovers a full second power of $a_m$ up to polynomial costs in $\beta$.

Take a small physical $s>0$ with $s\ge 100 b a_m$ inside the available margins. Move each seam outward through $l\cdot 24b$ bottom steps, for $0\le l\le\lfloor s/(24b a_m)\rfloor$. Call the predictors $f_l$ and take $v$ to be the equal average of their $v_{f_l}$. Then

$$
 \boxed{\qquad
       \mathbb E|f-v|^2\le C_{R,j,k}s,\qquad
       \mathbb E|d_W v|^2\le C_{R,j,k}\thinspace \beta^2 b^6 a_m^2/s .
 \qquad}                                                       \tag{4}
$$

For the first bound combine (3) and [time continuity of the projections](finite-period.md#5-moving-either-endpoint-by-a-small-distance) with Jensen. In the second, the near parts of the gradients in (2) have pairwise disjoint link indices, so the squared norm of their average costs the maximum in (3) divided by the number of placements. The far parts cost the exponentially small term in (2) by Jensen. The two sides of each original interval stay separated throughout this argument.

For example $s=\beta^{-1}$ gives a vanishing squared error and a gradient energy at most $C_{R,j,k}\beta^{45}a_m^2$. The ordered removal of the matching error recovers the normalized literal predictor in **norm**, using its original fixed-list normalization. No derivative estimate on the matching error is inferred. The large polynomial in (4) matters at the desired rate.

## 3. A different estimate reaching fixed physical levels

There is an observation to which one can apply (1) with a smaller variance, without averaging the endpoints. Use the schedule in the [fourth-moment calculation](color-moments.md), and take $h_l=K_l\cdots K_{k+1}g$ with $h_k=g$ a bounded gauge-invariant function at **fixed** $k$. The variable $h_l(U_l)$ is the conditional expectation of $g(U_k)$ given all fields at $l$ and finer levels. For any $k<m<n$,

$$
 \boxed{\quad
     \mathbb E|h_m(U_m)-h_n(U_n)|^2
       =\sum_{i=m+1}^n\big(\|h_{i-1}\|^2-\|h_i\|^2\big)
       \le C_{R,k,\epsilon}\|g\|_\infty^2\thinspace 
                  a_m^2\exp(C_\epsilon\widehat\beta_m^\epsilon) .
 \quad}                                                        \tag{5}
$$

Here and below take $0<\epsilon<1$, and the constants are independent of $m,n$ on the tail. This estimate compares actual evaluations on their common history, with **no** exceptional record.

For the proof the equality is the orthogonal conditional-mean telescope. The summand is the mean conditional variance of $h_{i-1}$ given $U_i$. Realize the randomized site-frame choices, the bond choices and the final noise by independent driving variables at this step, conditional on $U_i$. For shared choices use one driving variable per actual decision. The sampling rule for a bond can depend on incident frames. Resampling one driving variable therefore changes at most the bonds using that site or that one bond, within a fixed neighborhood. The two output fields have the correct marginal law on each line. By the variance inequality for a function of independent variables, the summand is at most the sum, over at most $C(R/a_{i-1})^4$ choices, of half the mean squared change on resampling one. This inequality follows by revealing the driving variables successively and bounding each martingale difference by the resampling difference in conditional variance.

On each resulting pair at level $i-1$, apply the finite-difference argument of [quadratic pullback §§1–3](quadratic-pullback.md#1-keeping-the-derivatives-on-the-original-law) from $i-1$ down to $k$. Only the very first estimate in that argument used a single fine conditional redraw. Here the pair has a bounded initial sum distance, the initial support lies in the same fixed-size box and both marginals are the actual $\mu_{i-1}$ from the trajectory starting at $n$. Keep the upper diameter instead of the eighth-moment saving at the top. The [flag bound](flag-chains.md) and [color bound](color-moments.md#3-bounding-the-matrix-product) still apply. To evaluate them on such a marginal, propagate the unmarked history from $n$ to $i-1$ before the first insertion. Thus the product of increases and the endpoint powers use only levels up to $i-1$. The mean squared change costs at most

$$
       C_{R,k,\epsilon}\|g\|_\infty^2
              (a_{i-1}/a_k)^6
              \exp(C_\epsilon\widehat\beta_{i-1}^{\epsilon}).
$$

For a bounded number of low levels enlarge the constant. Multiplication by the number of choices leaves two powers of the spacing. The series is bounded by a constant times its first term since $a_i/a_{i-1}=1/L_i\le1/3$ and the derivative of $x^\epsilon$ tends to zero for $0<\epsilon<1$, with $\widehat\beta_i$ affine in $\log(1/a_i)$. This proves (5).

For $h_n=D_k$ and the growing prefix, (5) bounds $\mathbb E\operatorname{Var}(D_k\mid W)$ by the same upper bound. Combining it with (1) gives a genuine gradient bound for the posterior $\mathbb E[D_k\mid W]$ of order $C_{R,k,\epsilon}a_m^2\exp(C_\epsilon\widehat\beta_m^\epsilon)$, using a smaller exponent first to absorb the polynomial factors. This posterior and $h_m$ need not coincide. Further, (5) itself works as a comparison to a sufficiently fine **fixed physical** $m$, with an error tending to zero as that fixed level is increased.

The unresolved part is the conditional projection defining $G_j$. The step from (3) to (4) uses the time continuity of that projection. The argument for (5) uses the forward kernel formula for the raw reading, which is not a formula for the two-seam conditional mean.
