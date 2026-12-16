# Testing transmission in one physical box

**Working derivation · Astra 6.3**

**A second test.** [The conditional variance calculation](box-variance.md) integrates over the central values before optimizing, and can also integrate over the first exterior shell. The variance proof uses a different threshold from the direct probability of a failed match.

The [charge argument](charge-through-seam.md#5-the-exact-moving-loss) leaves a single question about ordinary Wilson probability. Does the fraction lost at late steps stay positive? Here is a sufficient estimate involving **one fixed physical box** at the original coupling. It has no stress insertions, no spectral cutoff and no growing list of steps. It allows failure at some boundary fields. We obtain a rate in terms of an average of a nonnegative function of the Wilson links on the block boundaries.

We use the original positive Wilson measure with its nearest-plaquette action. This calculation is separate from the [joint sweep](joint-sweep.md) and from the signed effective action of the stopped field. It needs no assumption on a diffusion time. For comparison, [PionGap's Wilson estimate][pion] uses propagation for conditional link updates. We propagate actual changes of conditional **distributions** from the exterior by sampling one block at a time.

## 1. What to compute

Fix a physical length $b>0$. Use cells of side $b_a$ in lattice multiples with $b_a\to b$, grouping all four positively oriented links by the cell of their initial site. For example take $\lceil b/a\rceil$ fine sites along each axis. Index cells locally by $\mathbb Z^4$ with maximum distance. Each plaquette touches only cells at pairwise distance at most one. A finite patch of this grid fits on the large-period tails, with all remaining links considered exterior. The grid need not tile the periodic lattice exactly.

Use a center cell $C$, its 80 neighboring cells $N$ and the box $B=C\cup N$ of side $3b_a$. For any subset $M\subseteq N$, pin the links in these cells to their observed values $z_M$. Let $w$ be the exterior links entering plaquettes of the box. Write $k_M(u\mid z_M,w)$ for the conditional density of the center links at $u$ relative to their product Haar probability. Integrate every unpinned neighbor link. Thus, with $y$ the free neighbor variables and $S$ the sum of the incident plaquette actions including $\beta_{n,R}$, use

$$
      D_M(u,z_M,w)=\int e^{-S(u,y,z_M,w)}\thinspace dy,\qquad
      k_M(u\mid z_M,w)=
       \frac{D_M(u,z_M,w)}{\int D_M(v,z_M,w)\thinspace dv}.
$$

Terms constant in the integrated box with the given pins can be dropped. Use the same physical cell and the same cutoff and coupling throughout. The finite-cutoff densities are continuous and strictly positive on compact spaces.

Define a function of one actual box:

$$
 \begin{split}
     r(u,z)&=\max_{M\subseteq N}
        \left(1-\frac{\min_w k_M(u\mid z_M,w)}
                        {\max_w k_M(u\mid z_M,w)}\right),\\
     p_{a,R}(b)&=\sup_{w_0}\mathbb E_{B}^{w_0} r(X_C,X_N) .
 \end{split}                                                     \tag{1}
$$

In the last line sample all 81 cells from their exact Wilson conditional law with the outside fixed at $w_0$. The variable $r$ is in $[0,1)$ at each cutoff. The supremum over $w_0$ is on the **average**, so the central values and observed pin values can be arbitrarily bad on rare configurations. Inside the ratio the worst exterior completions are still used. The different masks matter because some of the neighbors may already have been revealed when reaching this cell.

Only links belonging to a plaquette meeting more than one cell, including the exterior, need occur as arguments of $r$. Indeed the entire center-only action cancels in the ratio of densities at $u$, and pin-only terms cancel in the conditional normalization. All dependence on a center or pin link in the remaining factors uses a plaquette touching another cell. The same applies to the actual arguments of integration after first integrating cell interiors for the outer average. The observed fraction of links in this prescription is $O(a/b_a)$. **The interior integrals remain essential.**

A sufficient test on the chosen history is

$$
           \boxed{\quad p_{\ast}=\mathcal U p_{a,R}(b)<1/5658
                              \quad\text{for one fixed } b .\quad} \tag{2}
$$

More generally one may replace $p_{a,R}(b)$ by any common upper bound on the geometric means in (4) below. This allows other methods for estimating simultaneous boundary probabilities. A number $p$ strictly between $p_{\ast}$ and $1/5658$ gives

$$
        \gamma=\frac{1}{4b}\log\frac1{5658p},\qquad
        M_{\ast}\ge\gamma,\quad \Delta_\alpha\ge\gamma/2,\quad
        \lim_{J\to\infty}\mathcal L\frac1J\sum_{j<J}\ell_j
                                    \ge 1-e^{-2h\gamma}.           \tag{3}
$$

Here $\ell_j$ is the actual moving fraction. The last conclusion uses the seam and charge estimates. The spectral conclusions use the original [positive moment and charge inputs](propagation.md#4-removing-c_k-and-matching-the-two-cells) alone in addition to the box estimate. The constant 5658 counts possible connections in the proof. Inequality (2) on the interacting trajectory remains to be established.

## 2. Coupling with a single stationary sample

Take one whole original field $X$ and independent uniform variables $U_i$ on $[0,1]$ for all cells $i$ inside a large finite patch. Write $r_i(X)$ for (1) at that cell. For the argument we can enlarge the grid by the needed collar, wholly inside the torus. Declare a cell open if $U_i\le r_i(X)$. For any list $i_1,\ldots,i_k$ of centers of mutual distance at least three, the corresponding 81-cell boxes are disjoint, and

$$
      \Pr(\text{all listed cells open})
          =\mathbb E_\omega\prod_{\alpha=1}^k r_{i_\alpha}(X)
                       \le p_{a,R}(b)^k .                         \tag{4}
$$

Condition outside the first box. The remaining factors are measurable there, and the conditional expectation of the first factor is bounded by (1). Repeat. The boxes can touch across plaquettes. They need no independence as Wilson subfields.

We show why these open cells can be used even though the order and set of observed cells may depend on the previously exposed field. Let $V$ be the exterior of a finite cube of cells near a target cell $i_0$. Use the given $X$ restricted to $V$ and a second exterior drawn independently from its true marginal. Keep both fixed and plan to couple the remaining conditional laws. The second sample is called $Y$. Initially mark the whole exterior as disagreeing, with distances to it measured in the grid, using the first exterior layer. During exploration mark as agreeing those additional exposed cells on which $X,Y$ are identical and as disagreeing the other exposed cells.

As long as the target is at distance greater than one from the disagreeing set and remains connected to it through unexposed cells, choose an unexposed cell $i$ at distance **exactly two** from that set. Such a cell lies on an available path to the target, since distance changes by at most one per step. If the target itself is already exposed and agreeing, or disconnected by agreeing cells, stop successfully. In the disconnected case the unexposed component of the target has identical conditional laws given the two revealed configurations, so it may be completed identically. This uses the plaquette range including the temporal links. Count reaching distance at most one of the target as possible failure, even if a better coupling would still work.

At a chosen cell all previously revealed neighbors have common values. Write $M$ for their positions. Conditional on the history the two laws of the next cell have densities $f,g$. Both are mixtures of $k_M(\cdot\mid X_M,w)$ over the unknown exterior of the local box, with any already exposed exterior links fixed in each line. This follows by conditioning on the whole exterior of that box and then forgetting the unexposed part. Therefore

$$
                 \big(1-g(u)/f(u)\big)_+\le r_i(u,X_N).
$$

The inequality holds for every completion of the unobserved neighbors. Read $u=X_i$. Put $Y_i=u$ unless $U_i\le(1-g(u)/f(u))_ +$. In that case draw $Y_i$ independently with density $(g-f)_ +/\int (g-f)_ +$. The zero denominator case has zero chance of reaching this draw. The mass copied at $u$ is $\min(f(u),g(u))$, so the second conditional marginal is exactly $g$.

Only the already exposed entries, the fresh value of $X_i$ and fresh randomness are used. In particular **do not look at the open cells when choosing the next site**. Conditional on the joint exploration history, the unexposed first line has its original conditional law given its exposed entries. This holds inductively since the decision for $Y_i$ uses no unexposed first-line data. The conditional kernel for the next second-line entries is the original one with the exposed second-line entries fixed. To verify the latter marginal with adaptive choices, evaluate the conditional expectation of any terminal test on the second line under its original law given the exposed second-line data. At each step its conditional average over the new entry of density $g$ equals its current value by the tower property. Complete the remaining cells with their true conditional distributions at termination. This also proves that the second target has the correct marginal conditional on **both starting exteriors**. The preassigned uniforms remain independent of the entire original first sample in (4).

Every new disagreement is thus an open cell, and can be joined to an older disagreement by a step of maximum length two. On failure there is a path of such open cells from distance at most one of the target to distance at most two of $V$. This statement is needed only for a pair of random exteriors averaged under their actual marginal law. It does not impose a probability estimate conditional on the path or its discovery order.

## 3. Counting independent uniforms along an adaptive path

Let $D$ be the target's distance in cells from $V$, with $D$ larger than a fixed constant. Order the failure path from the target outwards. Keep the first cell. From the retained cell take the **last** path point within maximum distance two of it. If this is the end, stop. Otherwise retain the next point and repeat. Every later retained point has distance at least three from each earlier one. Each new step has length three or four, and the final retained site lies within distance four of $V$. Thus if $k$ sites remain, $D\le 1+4(k-1)+4$.

One can already use the 5936 possible steps of lengths three and four in four dimensions. For the slightly better count in (2) retain the exclusion at distance two from the next-to-last site. Put

$$
     \mathcal S=\{v\in\mathbb Z^4:3\le |v|_\infty\le4\},\qquad
       M_{vw}=\mathbf1_{\{|v+w|_\infty\ge3\}}\quad(v,w\in\mathcal S).
$$

The path count with $k\ge2$ sites is at most $81\thinspace \mathbf1^\top M^{k-2}\mathbf1$. Reduce by the orbits of signed permutations to the sorted nonnegative absolute coordinates. Write $T_{ab}$ for the sum in a row of class $a$ over columns of class $b$. With $h_0=T^2\mathbf1$ on the 55 classes, the integer test

$$
                    h_0>0,\qquad T h_0\le5658\thinspace h_0
$$

holds by [the exact count](../controls/box_transmission.py). Hence the number of paths is at most $C\thinspace 5658^k$. This finite bound uses no estimated spectral radius.

Multiply by (4) and sum at $k\ge(D-1)/4$. When $5658p<1$ and $p_{a,R}(b)\le p$, the failure probability is at most

$$
                         C_p(5658p)^{D/4}.                        \tag{5}
$$

In (4) we require only the retained sites, so no binomial factor for assigning other sites to this path arises. In particular (2) is a test of the **first power** of the probability in (1). The independent uniforms and the actual sample used to determine the open cells are what permit that power.

## 4. The physical prediction and spectrum

The law of the pair consisting of the first target and its exterior differs in total variation from the product of those two laws by at most (5). Indeed compare this pair with the second target and the first exterior, using the coupling in §2. The latter components are independent. In particular the covariance of any two bounded observations, one in the target cell and the other anywhere in $V$, costs at most twice (5) times their suprema.

For the bounded matched stress $P_k$ at fixed sufficiently large $k$, each single reading fits inside one cell of side $b_a$ by [the actual support bound](matching.md#constructing-the-common-law). Center the patch on one reading. The other reading at physical separation $t$ in time with bounded offsets is outside a cube with $D\ge t/b_a-O_{b,h}(1)$ on the period tails. At fixed $t$ that whole cube and collar fit as $R$ grows. Use the covariance bound separately on each term of the reflected increment. Translation cancels the products of expectations. With $u=2h$ and the original order of limits this proves

$$
      \mathcal U|\omega((\Theta\tau_{ju}D_k)D_k)|
                                    \le C_{k,b,h,p} e^{-\gamma j u}.
$$

The rate is independent of the arbitrarily large fixed matching level. The [positive moment argument](propagation.md#4-removing-c_k-and-matching-the-two-cells) passes this rate to the physical stress before the approximation level is removed. In particular there is no need to minimize a sum of the exponentially growing supremum price and the matching error as $j$ varies. The [PionGap charge comparison](charge.md#2-a-local-generator-sees-the-full-threshold-within-a-factor-two) gives the asserted phase bound. The [exact moving fraction](charge-through-seam.md#5-the-exact-moving-loss) gives the last part of (3).

## 5. Scope of the test

The test (1) can be posed on a box of 81 cells plus the plaquette collar at each given bare coupling, regardless of the period that determined that coupling. It is independent of the unknown continuum normalization coefficients of the stress. The box is fixed in **physical** units. Its number of fine links grows, and the needed estimate must survive refinement. This differs from a test of one finite cutoff. The maximization over subsets cannot be omitted by using an unconditional two-block correlation. Those subsets index common observations created by the coupling itself.

For a prescribed mask, evaluating $r$ uses ordinary positive integrals. A uniform bound $D$ on the oscillation of $\log k_M(u\mid z_M,w)$ in $w$ at the sampled $u$ gives a failure bound $1-e^{-D}$ there. It suffices to integrate an upper envelope of these bounds for all masks. A useful next calculation is an estimate on this **normalized boundary response** with all unobserved neighbors integrated. The bare coupling does not have to be in the region of a one-link curvature test.

[pion]: https://github.com/arivero/piongap/blob/63ed309dd7c79991957c80f6ceb1225f48de8d3e/papers/ym-gap/paper.md#9-exact-conditional-updates-on-links-and-overlapping-blocks
