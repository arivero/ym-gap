# The literal stress at a fixed physical resolution

**Working derivation · Astra 6.3**

The [fixed-lattice consequence](fixed-stress.md) includes the surviving observable, its derivative bounds and the exponentially small relative error in the original time correlation.

The [fixed-stop estimate](coarse-rate.md) first used bounded matched representatives and allowed a prefactor depending on their matching level. Here we can use **the literal cutoff stress directly**. The resulting limit involves one observable on the chosen stopped lattice. There is no matching-level parameter in that observable or in the rate estimate.

Two facts enter. The [connected expansion](conditional-screening.md) gives a small positive moment for the ratio of a signed inserted density to the vacuum density. We increase that moment using the high-order **source** estimates of the November construction. The engineering weight of the stress is four. At a much finer intermediate level we can pay for a higher-order match by the factor $a_k^{D-4}$ in its encoding. The physical supremum price of the new cylinder still has exponent four. This separation is what permits a fixed, possibly very small, ratio moment to suffice.

## 1. Statement

Use the original aligned Wilson history on the common schedule of [§48, pp. 400–402][choice] with the following fixed-order demands included in its exhaustion. Keep the two-marker and support margins of [conditional screening §1](conditional-screening.md#1-statement-and-inputs) at a sufficiently fine fixed level $m$ and above. For each fixed integer $D>8$, admit the weight-four columns also with the stronger differentiation orders, position powers and support reserves for a change to horizon $D$ and back on the sufficiently high tail. Include the two-source version with the indicator attachments and the fixed physical grid margins of [Lemma 33.1][match]. At a given stage only finitely many of these demands need be active. A higher horizon can begin arbitrarily far **above** the stop. We do not require a fixed level to admit unboundedly many derivatives.

Write $X=U_m$. Let $O_n(z)$ be the literal cutoff representative of $T^E_{44}$ including its prescribed normalization, and set

$$
              f_z(X)=\mathbb E[O_n(z)\mid X],\qquad
              f_{zy}(X)=\mathbb E[O_n(z)O_n(y)\mid X].
$$

The expectation includes the actual high fields. The centers belong to the fixed [physical $h$ grid](matching.md), with $m$ sufficiently high that $h/a_i\gg M_i^2$ for every $i\ge m$, $M_i=\lceil(\log\widehat\beta_i)^2\rceil$. Use distinct centers in the product. For every fixed $p<\infty$, $p\ge1$,

$$
             \boxed{\quad
               \|f_z\|_p+\|f_{zy}\|_p\le C_{p,m,h} .
             \quad}                                               \tag{1}
$$

This bound is uniform on the cutoff and period tails, including all such separated placements. The constants for each $p$ may require a later start. The $L^p$ spaces throughout use the actual probability law of $X$. Equation (1) controls the conditional readings. It needs no ordinary coincidence estimate on $O_n$.

In the notation $b=\lceil\widehat\beta_m^{12}\rceil$ and native stop distances, we obtain

$$
 \begin{split}
 \mathbb E|f_{zy}-f_z f_y|&\le C_{m,h} e^{-c\thinspace d(z,y)/b},\\
 \|f_z-\mathbb E[O_n(z)\mid X_{z,l}]\|_2
                    &\le C_{m,h}e^{-c l/b}.
 \end{split}                                                     \tag{2}
$$

Here $X_{z,l}$ keeps the stop links in the radius-$l$ box, $l\le R/(4a_m)$. The positive constant $c$ may be decreased from that of the earlier estimate. The four readings of an increment pairing therefore have a positive rate of conditional screening at **one fixed physical spacing**.

## 2. A small moment for general marked densities

At the fixed stop use the exact source representation [(22.7)][multi]. For each of at most two markers take positive numbers $D_i$ so that every marked family on a nonempty subset $T$ has absolute weighted sum at most $\prod_{i\in T} D_i$. Include the units and full supports as in [screening §1](conditional-screening.md#1-statement-and-inputs). This convention allows one marker to be very small and the other large. Write $q_T(X)$ for the coefficient of their product divided by the unmarked density, in **physical** units. Then there are $\alpha_m\in(0,1)$ and $C_m<\infty$, independent of the $D_i$, with

$$
                   \mathbb E|q_T(X)|^{\alpha_m}
                           \le C_m\prod_{i\in T} D_i^{\alpha_m}.   \tag{3}
$$

The statement allows signed inputs, including differences of two presentations in the common marker algebra.

Here are details. Divide the marker amplitudes by the indicated $D_i$, so it suffices to take them equal to one. For each fixed anchor consider the event that **all** connected sets of $k\ge N$ large cells through its cell meet at most $2k$ marked small cells in [screening §5](conditional-screening.md#5-sparsity-along-a-connection). Its complement has probability at most $C e^{-c N}$ for $N\ge1$, uniformly in the torus size. Use this event at each marker.

For one marker expand the numerator and keep the component through the marker in the activation graph. Sum every other atom back to the unmarked density on the remaining groups exactly as in [screening §4](conditional-screening.md#4-cancellation-between-the-two-copies). For two markers use the connected difference of the normalized pair and the product of its normalized singletons, then add the product back. Thus we need at most two connected-component bounds. No distance lower bound on their lengths is required here.

For a component of total atom length $q$ visiting $u$ marked small cells, its filled support meets a connected set of $k\le C(1+l_0(q+u)/b)$ large cells containing the anchor. Here $l_0$ is the **small** cell length called $l$ in the screening proof. If $k\ge N$, sparsity gives $u\le C(1+l_0 q/b)$. If $k<N$, use $u\le C b^4 N$. In all cases

$$
                    u\le C b^4 N+C l_0 q/b .
$$

The repair ratio therefore costs at most $\exp(C_m N+q)$ on the high tail. The sum over connected supports uses at most $C_1 q+C_m' N$ tiles of side comparable to $r=M_m$, by $l_0^5/b\ll1$ and the same covering count. Apply [screening (5) and §6](conditional-screening.md#6-summing-the-connected-terms), absorbing the numerical multiple of $q$ in the originally chosen exponent. This bounds the entire normalized expression by $\exp(C_m'' N)$ after increasing constants for the marker amplitudes and the product of singletons. The probability estimate now proves (3) by summing a geometric series at any sufficiently small positive $\alpha_m$. Neither $C_m''$ nor the exponent depends on the later horizon used to supply the input.

## 3. Increasing the order only on the high tail

Write $s_k=\log(1/a_k)$. Fix $D>8$ and choose $i_0>m$ beyond the finite requirements for this $D$. For $n\ge k\ge i_0$ there is an actual canonical cylinder $Y_{k,n}(U_k;z)$ with

$$
           \|Y_{k,n}\|_\infty\le e^{4s_k+o(s_k)} .               \tag{4}
$$

For each of the two differences

$$
 \begin{split}
        &O_n(z)-Y_{k,n}(U_k;z),\\
        &O_n(z)O_n(y)-Y_{k,n}(U_k;z)Y_{k,n}(U_k;y)
 \end{split}
$$

the conditional expectations on $X$ have the following bounds:

$$
 \begin{split}
    \mathbb E|\mathbb E[O_n(z)-Y_{k,n}(z)\mid X]|^{\alpha_m}
             &\le C_{m,D}\exp[-\alpha_m(D-4)s_k+o(s_k)],\\
    \mathbb E|\mathbb E[O_n(z)O_n(y)-Y_{k,n}(z)Y_{k,n}(y)\mid X]|^{\alpha_m}
             &\le C_{m,D}\exp[-\alpha_m(D-8)s_k+o(s_k)] .
 \end{split}                                                     \tag{5}
$$

The products are evaluated on a single joint history. The constants and subexponential terms below may depend on the fixed family, grid and horizon. They are uniform in $n\ge k$ and the period on their tails.

### Encoding at the higher horizon

At level $k$ use the complete weight-four representation of the literal sources arriving from $n$. In the $a_k^4$ encoding its singleton bounds including the unit are $e^{o(s_k)}$ by [(22.4) and its coordinate transport bound][cone]. At the stronger orders needed here **the same representation** has those bounds. The choice of orders is part of the strengthened version of (22.4), whose proof uses the same labelled decomposition across norm tests. Mixed terms for two separated marks have the same subexponential bound by [(22.8)–(22.10)][multi], undoing their marker radii. One can use the envelopes of the weight-four columns on the tail, or enlarge them by fixed powers of the stage costs to meet the ratio condition of (22.9). This is the original-source input used before (33.3).

Re-encode the insertion on this field by $a_k^D$ for each marker. This first multiplies each nonempty marker coefficient, **including mixed terms**, by

$$
                      (a_k^{D-4})^{|T|}.
$$

Apply the [canonical extraction (21.21)][jet] at horizon $D$ to its singletons. We explain why the full norm after this operation costs at most

$$
                    H_k^{\thinspace |T|},\qquad
                    H_k=\exp[-(D-4)s_k+o(s_k)] .                  \tag{6}
$$

For a regular term on its mask, take its full readout through $D$ at identity. On a wrapping support take only the value. The projection and representative bounds (21.2)–(21.3) at these orders apply to the larger input derivative and direction norms, with the reserved cover exponent absorbing the fixed polynomial losses. Old canonical terms are regular terms on their own masks and use the same procedure. Change to the prescribed stencil, keep the exact two failed-mask terms and the unit correction in (21.21), and merge those into the selected forced labels with their old predicates. The mixed regular terms need no canonical projection. All merges of marked coefficients multiply disjoint marker sets, hence preserve exactly the displayed power of $a_k^{D-4}$. The strong hit estimate for a covering vacuum label pays the forced divisor in every new attachment, or a previous forced marker already has that divisor gain. The [source tree and indicator estimates of §§21.4–21.5][jet] apply with two marks and the extra finite support reserves. Equivalently first divide out $a_k^{D-4}$ per marker, shrink the two marker radii by subexponential factors to meet the rooted bounds and restore them at the end. At fixed $D$ all stencil, threshold, conversion and fixed-order costs are $e^{o(s_k)}$ as in [§48][choice]. This proves (6). No assertion that a weight-four polynomial is itself a canonical polynomial at the larger horizon is needed.

### Matching at the intermediate level

For each singleton choose the actual canonical cylinder at $k$ whose complete representation agrees in coordinates through $D$, including the unit, with the just re-encoded source after transfer to $i_0$. The needed invertibility on the current marginal is exactly the [intermediate construction of Lemma 33.1, p. 337][match] applied to the $D$-stencil. Crucially, use also the **initial coordinate** estimate of [Lemma 22.3][discrepancy] on the two complete representations. It gives an initial coordinate norm at most a fixed multiple of the budget $H_k$ and a matched discrepancy bounded by

$$
                    e^{o(s_k)}H_k e^{-\zeta(s_k-s_i)}
                    \qquad(i_0\le i\le k)
$$

in the level-$i$ high-horizon encoding for a fixed sufficiently small $\zeta>0$. The unit is included in this estimate. The actual cylinder is the canonical coefficient list times its threshold factors and $a_k^{-D}$. Since the threshold factors and full-group stencil costs are subexponential, its supremum is bounded by $a_k^{-D} H_k e^{o(s_k)}$, proving (4). A bound by the full inverse coordinate map without the initial estimate would lose this conclusion.

### Simultaneous control of the two positions

Introduce the cylinder as an alternative marker at its own position in the complete representation at $k$, as in [(33.3), pp. 338–340][join]. A mark and its own alternative cannot occur together. The original and alternative markers at different positions can occur together. Their complete joint initialization has the bound (6) at each marker after a subexponential enlargement. To check this, divide the encodings by $H_k$ first. The normalized original representation has the singleton and mixed costs already estimated. The normalized cylinder on $U_k$ has a subexponential full-group and regular budget by (4) and its canonical formula. The split into the good term and the flagged complement, and the overlap merger on pp. 338–339, use the incoming vacuum hit bounds and the retained one-source divisors. Reducing the input radii by a fixed power of the admitted local costs times the finite input budgets meets the two tree tests. The overlap count and the inverse of the small radius at the end cost $e^{o(s_k)}$. The canonical singleton maps are the same upon restriction. Recovering the divided factors restores one $H_k$ per marker. These operations take place on the density, before any division by the gas sum.

Use the identity $A B-A'B'=(A-A')B+A'(B-B')$ on the coefficient of the two markers. On each term one singleton is a matched discrepancy. Its coordinates are combined on the common basis, keeping both complete remainders as in the signed substitution on p. 339. On $[i_0,k]$ take the following upper envelopes in (22.8) for the discrepancy and the other mark respectively, allowing the same additional $e^{o(s_k)}$ factor throughout:

$$
                 H_k,\qquad H_k e^{D(s_k-s_i)} .
$$

The first follows from the discrepancy estimate with its decay dropped. For the other, (21.10) gives at most $C_{J_i} L_i^D$ per step on the full singleton size. The product of those finite pre-block constants is $e^{o(s_k)}$ by the choice order of (22.1). Equivalently use (22.4) for a canonical cylinder and add the discrepancy for the original one. Enlarge the common initial envelope to cover the mixed initialization at $k$. The ratios in the direction of (22.9) are at most one with these envelopes. The separation margin holds throughout. By Theorem 22.4 the mixed norm at $i_0$, **including** forced terms and after restoring the radii, is at most

$$
           C_D H_k^2 e^{D(s_k-s_{i_0})+o(s_k)}
                         \le C_D e^{-(D-8)s_k+o(s_k)} .           \tag{7}
$$

If the estimates are used with envelopes at least one, first rescale both markers by the inverse of their common $k$ budget. All operations are homogeneous in each allowed marker.

Finally return to physical units at $i_0$, costing only fixed factors. Re-express the two singletons by (21.21) at weight zero there. This uses only value extraction with the same indicator rule, then the remaining fixed derivative orders of the lower tail. Through the **fixed finite** number of steps to $m$ use the original weight-zero source bounds with the second mark retained. One can use the same constant upper envelopes at every step after enlarging each by a fixed factor for this finite range. In the norms before division by the final vacuum, each singleton carries its own factor and a mixed term carries the product. Thus the bounds at $m$ have first factor $C_{m,D}e^{-(D-4)s_k+o(s_k)}$, other factor at most $C_{m,D}e^{4s_k+o(s_k)}$ and the product bound (7), in the convention of §2. Applying (3) to each term, using $|a+b|^{\alpha_m}\le |a|^{\alpha_m}+|b|^{\alpha_m}$, gives (5). This explains why $D$ need only be admitted at $i_0$, **not** at $m$.

## 4. Removing the intermediate cylinder in ordinary norms

Treat one or two separated sources at once, with $l=1$ or $2$. Denote their projected product at $m$ by $f_\star$, and the corresponding projected product of the new cylinders by $f_k$. Keep the original fine cutoff $n$ fixed in this telescope. Use (5) twice to bound the small moment of $f_{k+1}-f_k$ by

$$
            C_{m,D} e^{-\alpha_m(D-4l)s_k+o(s_k)}.
$$

The supremum of this difference is at most $e^{4l s_k+o(s_k)}$ by (4) and $s_{k+1}/s_k\to1$. Use $|a|^p\le\|a\|_\infty^{p-\alpha_m}|a|^{\alpha_m}$. Thus

$$
       \|f_{k+1}-f_k\|_p^p
                        \le C_{m,D}e^{(4lp-\alpha_m D)s_k+o(s_k)} . \tag{8}
$$

For the last difference $f_\star-f_n$ use (5) directly and the same supremum estimate for the actual literal cylinder at the top from (22.3)–(22.4). This avoids any supremum estimate on the literal source at cutoff $n$ in a comparison with a much coarser $k$.

Choose $D>8p/\alpha_m$ with strict slack, then $i_0$ and the first comparison level $k_0$ large enough. This order of choice uses only the fixed stop and the countable higher-order tail. Since $s_k$ grows at least linearly, the $p$-norms are summable. The first $f_{k_0}$ has a fixed supremum bound. This proves (1), uniformly in the period and fine cutoff. In fact for any prescribed $K>0$ the same argument with a sufficiently high $D$ gives

$$
                          \|f_\star-f_k\|_p\le C e^{-K s_k}        \tag{9}
$$

on the admitted tails. This is a norm estimate for these **higher-order** auxiliary matches after projection to the fixed field. It is not a new convergence rate for the original weight-four match.

For (2) use the original weight-four source norms at $m$, bounded at that stop by (22.4) and Theorem 22.4. The connected estimates on the sparse events of [screening §§4–6](conditional-screening.md#4-cancellation-between-the-two-copies) already apply with these constants. On the complements of probability $C e^{-c d/b}$ or $C e^{-c l/b}$ use (1) at $p=4$, Cauchy–Schwarz on the pair and Hölder on the product of two singletons. For localization apply the fourth moment to the difference of the two conditional copies to estimate its mean square. This proves (2) with the reduced common rate. No assumption on the bulk covariance of $X$ was made.

[choice]: https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=401
[multi]: https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=250
[cone]: https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=247
[match]: https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=337
[jet]: https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=238
[discrepancy]: https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=249
[join]: https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=338
