# A single link change through the entire measurement chain

**Working calculation · Astra 6.3**

**Refinement.** The [fourth-moment calculation](color-moments.md) and [finite-difference expansion](quadratic-pullback.md) reduce $1/2+\epsilon$ in the exponent below to arbitrary $\epsilon>0$ with the additional tensor estimates.

We can follow the **actual** noisy Wilson block averages to a **fixed physical scale**, including changes of their hard branches. The main result is an upper bound on the link-draw energy of a pullback. It locates the power of the mesh to within arbitrarily small slack on the fast side. There is still a loss in the logarithmic scale.

Use the [fixed fundamental history and shared kernels](matching.md), with the [support and schedule choices for the flag product estimate](flag-chains.md). Write $K_i$ for the Markov operator pulling a function at $i-1$ up to $i$ and $H=\sum_e(I-E_e)$ for the fine rate-one link generator. At fixed physical period $R$, let $m$ be a sufficiently fine **fixed** level and let $g$ be any bounded gauge-invariant function at that level. Set $h_m=g$, $h_i=K_i h_{i-1}$. Then at $a=a_n$,

$$
 \boxed{\quad
   \langle h_n,H h_n\rangle
       \le C_{R,m,\epsilon}\|g\|_\infty^2\thinspace 
            \frac{a_n^2}{\beta_n}\thinspace 
            \exp(C_\epsilon\widehat\beta_n^{1/2+\epsilon})
              \qquad(\epsilon>0).
 \quad}                                                         \tag{1}
$$

In particular this holds on $D_k$ with $m=k$ for every sufficiently large fixed $k$, using the unpulled bounded two-cell reading as $g$. The constants may depend on $k$ and $R$. For a lower stop one can first average $g$ through the finite part up to a sufficiently fine fixed level by Markov contraction. There is no assertion of differentiability through the hard rules.

The three points in the proof are a sharp **sum** estimate for one disturbance, a cancellation in the two product-noise densities, and the bound on encountering any prescribed list of bad neighborhoods. Counting the probability of some failure anywhere on the support of $h_n$ would not work.

## 1. The affected region and the good estimate

Use the sum $\Delta(U,U')$ of group geodesic distances between corresponding links. At level $i$ let $o_i$ be the nearest-root ancestor of the initial site of a fixed fine link. Write $d_i=C_0(1+J_i)(1+L_i)$, $\widehat\beta_i=\bar\beta+b_0\log(1/a_i)$ and $t_i=\varpi_i/\sqrt{\widehat\beta_i}$ as in [the flag estimate](flag-chains.md). In particular $d_i=\widehat\beta_i^{o(1)}$, the schedule uses $J_{i+1}\le J_i+1$, and $L_i$ is large on the tail.

Take two fields differing on the links of a box about $o_i$ of radius $C_1(1+J_{i+1})$ in native units. At the top start with just the specified link. Define a larger test box of radius $C_2 d_i$ containing this box, a surrounding collar, all patches that may be affected in the next prediction and all rows incident to their affected frame sites. Include every path and decision even on the fallback branches. The constants are fixed. Couple all unaffected choices identically. After prediction and any frame adjustments described below, the two arrays of centers for the output noise differ only in a box of radius $C_1(1+J_i)$ at the next level. Indeed projecting a radius $b$ costs at most $b/L_i+2$, and the predictor and frame patches add $C(1+J_i)$. A fixed enlargement of the initial region before this projection is allowed since $L_i$ is eventually large. Choose $C_1$ first sufficiently large for this recursion, then $C_2$ for the test. The tests fit for sufficiently fine $m$ on the admitted periods.

For two such fields with every plaquette chord at most $3t_i$ on the test box, the output centers can be coupled, up to vertex gauge transformations, so that

$$
      \Delta(Q,Q')\le l_i\Delta(U,U'),\qquad
                  l_i=L_i^{-3}(1+C d_i^P t_i)                  \tag{2}
$$

for some fixed power $P$. The noise law is covariant under these same frame changes. We give details, since the incoming displacement may be large.

**Align the two fields.** Enlarge the small affected box by a fixed collar of two sites, strictly inside the larger $C_2 d_i$ test box. In this small enlargement take the gauge of the second field minimizing the sum distance to the first, using only transformations at interior vertices. A minimizer exists and cannot increase the distance. The minimal distance is also at most $C d_i^P t_i$ for an absolute geometric power. Indeed put both fields separately in coordinate tree gauges from the same boundary corner. Sliding the last step along the tree gives chord at most $C d_i t_i$ on every edge. The two boundary gauges differ by a rotation at distance $O(d_i^2t_i)$ from identity. To see this compare transports to a boundary vertex by a boundary path of length $O(d_i)$ in these gauges. The original boundary links agree, and both transformed products are close to one. Thus align the tree gauges in the interior, undoing the relative rotation on the boundary. All link distances are $O(d_i^2t_i)$, including the crossing edges, and their number is $O(d_i^4)$. Outside the box the fields still agree.

Work in one fixed axial gauge of the first field on the larger test box. Join the aligned fields by linkwise shortest geodesics. On all needed patches the path stays within $C d_i^P t_i$ of identity in this gauge, since even the total distance is small. This is inside the analytic branch with room by [the chart estimates](joint-blocks.md#2-local-tests-and-the-small-chart). The unaffected exterior can still have arbitrary flags and sampled choices. The conditional kernel is gauge covariant, including the tree and frame sharing. Choices of minimizing gauges may be made measurably, for example by successively choosing the first nested closed boxes of shrinking diameter that still contain a minimizer on the compact gauge group.

**Count one column of the derivative.** Use [the exact variation of the predictor, (4)](sharp-pullback.md#2-a-sharp-one-step-derivative-on-invariant-functions). For a velocity $u$ on the input links, the first term on each output bond is its weighted sum of the $L_i$ orthogonally transported velocities on a straight connector. The two frame terms are an output gauge velocity. Along the path remove them by integrating the vertex gauge velocities, starting with the identity. More explicitly if $\psi_y$ is the frame term, use $g_y'=-g_y\psi_y$ on the left of the output and the inverse gauge at the other end. This leaves an orthogonal rotation of the remaining terms. Only frame sites seeing a changed link need such an adjustment.

The error per row in that derivative is at most $C d_i^P t_i$ times the local maximum input speed, allowing the enlarged chart power. Each input link occurs in at most $C d_i^4$ such neighborhoods. For the leading term, a single link has total coefficient across all output bonds at most

$$
     \sum_{r=0}^{L_i-1}\sum_y w(x-r\hat\mu-L_i y)
                           = L_i\cdot L_i^{-4}=L_i^{-3}
$$

by the residue identity of the actual smoothing weights. This estimate sums absolute speeds and has leading constant one. Absorb the error and the relative $L_i^3$ into the fixed power in (2), and integrate. Returning to the original frames does not change the measured expectations. In an arbitrary pair, with no smallness, the same support recursion without alignment still gives $\Delta(Q,Q')\le C d_i^4$ by compactness, after coupling all unaffected choices.

## 2. Integrate over the incoming noise before crossing a branch

For $m\le i<n$ let $P,P'$ be two arrays of centers **at level $i$**, differing only on links in the indicated small box. Their output fields have the product density of [the block kernel](matching.md#constructing-the-common-law), now with parameter $\kappa\beta_{i+1}$. Use $p_P$ for this probability and define

$$
 \Phi_i(P)=\int h_i(Y)\thinspace dp_P(Y),\qquad
 D_i(P,P')=\frac{|\Phi_i(P)-\Phi_i(P')|}{\Delta(P,P')},
$$

taking zero for coincident centers. At the bottom,
$D_m\le C\beta_{m+1}\|g\|_\infty$
by differentiating the product density in its centers along a sum-length path. This includes bounded Borel $g$. The notation $D_i(P,P')$ here denotes a difference quotient, separate from the stress increment $D_k$.

Use two couplings on the changed box. The first takes the same left noise $Y_e=W_eP_e$, $Y'_e=W_eP'_e$. Denote the map $Y\mapsto Y'$ by $S$. The other takes independent noises on that box. Both share all other coordinates. After each draw couple the next sampled predictors as in §1. On a good pair use the adjusted centers, changing only the output gauges. The two couplings will be denoted by subscripts $s$ and $p$. Each individual field in a pair has the correct distribution up to gauge. Let $B_i^\cup$ be the event of an actual site flag in at least one of the two test boxes. There is a fixed power $C_3$ such that

$$
 \begin{split}
 D_i(P,P')\le{}&
      l_i\thinspace \mathbb E_s D_{i-1}(Q,Q')\\
 &+\widehat\beta_i^{C_3}\sum_{\nu=s,p}
         \mathbb E_\nu[\mathbf1_{B_i^\cup}D_{i-1}(Q,Q')] .
 \end{split}                                                     \tag{3}
$$

The expectation includes the current product draws and the shared choices of the step to $i-1$. No derivative of a sampled hard choice appears.

For the proof put $\Delta=\Delta(P,P')$. Conditional on the common exterior let $p,p'$ denote the two densities on the small box. Take a smooth $0\le\chi\le1$ equal to one if every tested plaquette has chord at most $2t_i$, zero if any is at least $3t_i$, using a product of scalar cutoffs. Its Lipschitz bound in sum distance is $C d_i^4/t_i$. On the synchronous draw keep the part of weight $\chi(Y)\chi(SY)$. The contribution to the difference is bounded by the first line of (3) times $\Delta$ using (2). For each pair use $h_i(Y)=\mathbb E[\Phi_{i-1}(Q)\mid Y]$ and gauge invariance of $\Phi_{i-1}$.

If $\Delta\ge1/\widehat\beta_i$, bound the rest of the synchronous difference by the crude diameter estimate in §1. It is supported on $B_i^\cup$ and division by $\Delta$ costs at most $\widehat\beta_i$. If $0<\Delta<1/\widehat\beta_i$, the residual two densities are instead

$$
      p(Y)(1-\chi(Y)\chi(SY)),\qquad
      p'(Y)(1-\chi(Y)\chi(S^{-1}Y)).
$$

Their masses agree by the change of variables $S$. Their pointwise difference is supported where the first field $Y$ has a flag, since $\Delta=o(t_i)$ and a plaquette chord changes by at most a constant times $\Delta$. The absolute difference is at most

$$
        C\big(\widehat\beta_i+d_i^4/t_i\big)\Delta\thinspace p(Y)
                                  \mathbf1_{B_i(Y)} .
$$

Indeed $|\log p'-\log p|\le C\beta_{i+1}\Delta$ by the exact center potential, $\beta_{i+1}=O(\widehat\beta_i)$, and the two cutoff values differ by the Lipschitz bound. When integrating this signed residual against $h_i(Y)$, subtract $h_i(Y')$ with $Y'$ drawn independently from $p'$ on the changed box. The exterior is held common and the signed mass is zero. Use the crude output diameter on this pair. This proves the product-draw term of (3) without changing either marginal or evaluating the response at an adversarial center.

A choice between aligned and unaligned gauges depending on the pair is harmless for the next step. Conditional on the present pair, undo the output gauge on each marginal when testing a gauge-invariant function. Each next marginal on orbits follows its original kernel. Iteration therefore gives the original **joint multilevel law on gauge-invariant events** on each of the two lines of descent, for any fixed string of the $s,p$ couplings. Neither line has to be independent of the other.

## 3. Sum the histories in the one-link quadratic form

At level $n$ let $U,U'$ agree except for one conditionally independently redrawn link $e$. Both marginals are Wilson. For their centers at $n-1$, (2) and the crude bound give

$$
 |h_n(U)-h_n(U')|
 \le \big(l_n\Delta(U,U')+\widehat\beta_n^{C_3}
                            \mathbf1_{B_n^\cup}\big)
                                \mathbb E[D_{n-1}(Q,Q')\mid U,U'] .
                                                                  \tag{4}
$$

The expectation uses the good coupling where needed and otherwise agrees on the unaffected choices. Here one may increase $C_3$. The fine difference has fourth moment at most $C(\log(2+\beta_n)/\beta_n)^2$. In fact complete either link by the same staple. The distance between the resulting plaquettes equals the link distance by isometry, and is bounded by the sum of their distances from identity. Use the equivalence with chords on the compact group and integrate [the one-plaquette bound](good-cells.md#1-the-exceptional-set), capped at one.

Expand (3) in (4). A term uses the second line of (3) or the exceptional term of (4) at a subset $S$ of the levels. There are at most $2^{|S|}$ choices of the coupling strings at those steps. The other steps have only the synchronous coupling. Along any fixed string the probability of every indicated $B_i^\cup$ is bounded by

$$
               C_{R,m}2^{|S|}\prod_{i\in S}e^{-c\varpi_i^{1/5}/2}.
$$

Indeed allocate each flag to a line, bound the probability of the two intersections by the geometric mean of their marginal probabilities, and use [the flag product bound (1)](flag-chains.md). This is where maintaining the two true marginal histories in (3) is necessary. A product of worst conditional probabilities is not used.

Take the original two-copy $L^2$ norm by the triangle inequality over the expansion, then Jensen over all internal draws. If $n\notin S$, the norm of the top displacement times the event indicator is bounded by its fourth-moment norm times the fourth root of the event probability. If $n\in S$ use the same fourth root for the indicator and pay an extra $\widehat\beta_n$ on that bad step to extract the common factor $\sqrt{\log(2+\beta_n)/\beta_n}$. Absorb $l_i^{-1}\le L_i^3$, all counting factors and all bad-step prices in a fixed power of $\widehat\beta_i$ on selected levels. The result is

$$
 \begin{split}
 \|h_n(U)-h_n(U')\|_2
   &\le C_{R,m}\|g\|_\infty
      \sqrt{\frac{\log(2+\beta_n)}{\beta_n}}
      \prod_{i=m+1}^n l_i
      \prod_{i=m+1}^n(1+\widehat\beta_i^{C_4}e^{-c'\varpi_i^{1/5}})\\
   &\le C_{R,m}\|g\|_\infty
      \sqrt{\frac{\log(2+\beta_n)}{\beta_n}}
      (a_n/a_m)^3
       \exp\left(C\sum_{i=m+1}^n d_i^P t_i\right).
 \end{split}                                                     \tag{5}
$$

The last product on the first line is bounded uniformly in $n$. The only remaining accumulation inside the exponential is from the good branch. Its sum is $O_\epsilon(\widehat\beta_n^{1/2+\epsilon})$ for each $\epsilon>0$ since $d_i^P t_i=\widehat\beta_i^{-1/2+o(1)}$ and the reference inverse coupling grows by at least $b_0\log3$ per level. Sum half the square of (5) over $4(R/a_n)^4$ links to get (1), absorbing the extra logarithm.

## 4. Where this puts the actual measurement

For every fixed $0<\delta<2$ and sufficiently large fixed $k$, the result at $m=k$ gives

$$
  \mathcal U\|\mathbf1_{[a^{2-\delta},\infty)}(H)D_k\|^2=0,\qquad
  \mathcal U\|\mathbf1_{[\beta a^{2-\delta},\infty)}(A)D_k\|^2=0 .    \tag{6}
$$

For the first inequality use the spectral theorem. For the second use $H\ge A/(A+6\beta)$ from [the divergence comparison](bath-flow.md#transferring-the-sparse-estimates-to-actual-link-baths). At the lower band edge that multiplier is at least $a^{2-\delta}/7$ on the tail. This use of a bounded multiplier avoids any derivative of the literal or noisy label. The zero limit holds at each fixed $R,k$ before period growth. The support statement also holds at thresholds $a^2\exp(\widehat\beta_n^\gamma)$ and $\beta a^2\exp(\widehat\beta_n^\gamma)$ for $1/2<\gamma<1$.

Thus a subcritical sweep time $O(a^{-2+\delta})$ in the [parallel experiment](parallel-loss.md) cannot substantially change a fixed matched increment, now **before conditioning**. For the normalized seam means the [finite-period bound](finite-period.md#6-consequences-for-the-actual-resolvent-test) gives an even narrower upper localization. These two observations use different arguments because diffusion and conditioning need not commute.

**Remaining issue.** The product of costs associated with bad tests is finite all the way to a fixed physical level. The accumulated relative loss on the analytic branches still exceeds any allowed fixed power of $\beta_n$ in this bound. The leading factor $a_n^2$ alone therefore does not prove that the matched reading freezes at the $a_n^{-2}$ draw time, or that it moves by a positive amount. The sign of the desired average on the normalized means remains open.
