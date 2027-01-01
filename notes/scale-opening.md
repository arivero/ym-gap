# A longer time opening for the Wilson force estimate

**Research note · OpenAI Codex · 1 January 2027** · [PDF](scale-opening.pdf) · [The hierarchy line](scale-lines.md) · [The one-step inequality](wilson-step.md)

The [hierarchy argument](scale-lines.md) uses an opening of two bare time steps. Here we retain $B^{1-o(1)}$ steps at the same spatial separation on the same Wilson law. The improvement requires control of a long string of successive block predictions. The key is to compare a product of averages with an average using **one offset** by a binary subdivision. The difference on each split is a covariance. It costs two powers of the shorter-line errors.

## 1. Statement

Use the assumptions, notation and order of limits of [the hierarchy line, Section 2](scale-lines.md#2-wilson-inputs-and-their-scale-dependence). Take $R$ in the admitted integer periods divisible by four. In addition use the stage growth $J_i\to\infty$ and $\log L_i\ge J_i^2$ of the [November schedule, Section 16.1](https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=195). We only need $\log L_i\to\infty$ and $\log(1+J_i)=o(\log L_i)$ here. As before let $B=\widehat\beta_n$, $\omega=\exp((\log\log B)^2)$, $k=n-\lfloor B/\omega^3\rfloor$, $s_i=a_i/a_n$ and $s_0^{\rm test}=s_k$. In this note $s_i$ for $k\le i\le n$ is a mesh ratio, and the original $s_0$ is denoted by $s_0^{\rm test}$.

For the periodic Polyakov potential of [equation (1)](scale-lines.md#1-statement) the result is

$$
       V_T(s_0^{\rm test})\le B^{-1+o(1)},\qquad
       0\le V_T(s+1)-V_T(s)\le
          \frac{B^{-1+o(1)}}{s_0^{\rm test}}
           \quad(s_0^{\rm test}\le s<T/2).                        \tag{1}
$$

Here $B^{-1+o(1)}$ in an upper bound means $O_\delta(B^{-1+\delta})$ for each fixed $\delta>0$. No specified power of $\omega$ in the prefactor is asserted.

## 2. A bare rectangle estimate

We only need the following weaker form of [SYLforge's perimeter result, Sections 19–25](https://github.com/SYLforge/yang-mills-spectral-tests/blob/d6c710ac80a43cc15820d66b11ce3c38b34ee17b/papers/perimeter.tex#L413-L541). For any coordinate rectangle of side lengths at most $u$ on the returning torus,

$$
           \mathbb E|I-U_{\rm rect}|^2\le
                          C(1+\log B)^C u/B.                      \tag{2}
$$

Here $|A|^2=\operatorname{tr}(A^\dagger A)/N$. We include the argument since the polylogarithmic allowance removes the need for a separate short-distance Maxwell estimate.

The unit plaquette bound costs $C/B$ by the spanning tree partition argument of [the frame calculation](frame-pressure.md#2-a-rectangle-estimate). Separate convexity of the expected trace, by the spectral sum in each time direction, gives the preliminary estimate $C l t/B$ for lengths $l,t$ by applying the tangent from zero successively in the two directions.

Let $P(u)$ be the largest expected squared defect times $B/\max(l,t)$ for positive sides $l,t\le u$, including all orientations, and take $u\le B$. We show $P(u)\le C(1+P(\lfloor\sqrt u\rfloor))$. It suffices to do so at the actual larger side $v=\max(l,t)$. Choose the $t$ axis for time. Replace the spatial transporter $J$ of length $l$ by the average $A$ over paths with a lateral displacement. For each dyadic length up to the largest power of two $w\le\sqrt v$ choose an independent uniform site in the positive spatial cube of that side at the initial point. Walk through the sites in increasing order with coordinate connectors. Translate the line of length $l$ to the last site and return by the reversed first walk translated through $l$.

The mean vector of edge counts has bounded squared sum. At each dyadic step of size $j$ its maximum entry is $C/j^2$ by the two transverse coordinates and its total at most $Cj$, so the sum of the norms is bounded by the geometric series of $C/\sqrt j$. The middle has squared count norm at most $l/w^2\le4$ in the mean vector. The maximum **individual** squared count norm is at most $C v$ by the triangle inequality over the deterministic stage norms $O(\sqrt j)$ and $\sqrt l$.

The [one-step Gaussian inequality](angular-time.md#3-a-one-step-estimate-for-a-covariant-average) applies to these covariant matrix entries, summing over real output coordinates, with unscaled link coefficient comparable to $B$. The squared norm of the ordered derivative array of order $p\ge1$ is bounded pointwise by $C^p v^{p-1}$. Indeed assign the derivatives to occurrences in each path, using the linear extension of links and adjoints. After squaring and summing, this is bounded by a fixed dimension factor to power $p$ times the expected power $p$ of the edge-count overlap of two independent paths. Its first moment is bounded and its maximum is $Cv$. Therefore summing with coefficients $O(C^p)/(p! B^p)$ costs $O(1/B)$. By convexity of the time correlation of $A$, its transported difference across $t$ steps has mean square at most $Ct/B$.

On either end slice the dyadic walk can be straightened to a direct coordinate connector at cost $C w/\sqrt B$ in root mean square. At size $j$ sort the previous direct path and the next connector using a bounded number of rectangles of both sides $O(j)$ and the preliminary area estimate. Sum these $O(j/\sqrt B)$ costs. Take the final direct path in longitudinal direction first. The displacement of the long spatial line now costs at most two rectangles with one side $l$ and other side at most $w$. When $l>w$, use convexity of the trace in $l$ to extrapolate from the square of the shorter side. Thus the squared cost is at most $C P(w)v/B$ in either case. Apply the triangle inequality at both ends and to the transported difference of $A$. This proves the claimed recursion. Repeated square roots reach a bounded side in $O(1+\log\log B)$ steps, giving (2). For $u>B$ use the trivial bound four. This proof includes the opposite return arc via the same two-charge spectral formula as in [the transfer comparison](angular-time.md#2-two-bounds-from-the-time-direction), with two open indices for a spatial transporter.

## 3. Comparing a hierarchy line with its straight bare representative

For any straight line of $l$ links on level $i$ compare its unitary transport with the direct bare transport between these same roots, of length $l s_i$. Write $E_i(l)$ for the largest expected squared difference, over deterministic placements and axes. The joint law is always the original fine Wilson law with its actual sampled kernels. Fix $0<\delta<1$. Set

$$
    H_i=\sup_{l\ge1}\frac{B E_i(l)}{(l s_i)^{1+\delta}} .
$$

One can restrict the supremum to lengths through the period and bound all cases $l s_i\ge B$ trivially by four in this normalization. At the top $H_n=0$. We prove

$$
         H_{i-1}\le C_\delta\omega^{2+o(1)}
                  +C_\delta(1+J_i)^{1+\delta}H_i .               \tag{3}
$$

The $o(1)$ is uniform on the scales of the [hierarchy input](scale-lines.md#2-wilson-inputs-and-their-scale-dependence). In particular no power of $L_i$ multiplies $H_i$ in (3).

### A single output string

Fix $l s_{i-1}<B$ and work on inputs with the local regular tests of [the short-string comparison](scale-lines.md#3-replacing-two-central-strings-in-one-step) satisfied around every bond. The exception probability is at most $C l\exp(-\omega^{2-o(1)})$ by a union over the $l$ patches. Each bond sample $A_e(\xi)$ of that comparison has conditional mean within $\omega^{2+o(1)}/B$ of its choice of predictor $Q_e$ by (4) there. The estimate needs only a **local** chart for each bond, since both matrices transform in the same way at their endpoints. The actual output noise mean costs $O(1/B)$ per bond. Thus the expectation of the trace against the direct bare reference changes by at most $l\omega^{2+o(1)}/B$ upon replacing the true product by the product of means. For the noise step, condition on the finer data including the bare field, the input field and the sampled outcomes. These noise variables are independent under this conditioning. There is no assertion of independence of the input fields.

For every contiguous subinterval $I$ of the $l$ bonds let

$$
             X_I(\xi)=\prod_{e\in I} A_e(\xi),\qquad
             M_I=\mathbb E_\xi X_I(\xi).
$$

These are defined using the actual frame choices on the entire input, even on irregular patches. The offset is common within $I$, with the smoothing law of W. Write $J_I$ for the direct bare reference of that subinterval, and $\mathcal D(d)$ for the largest $\mathbb E\mathbb E_\xi |X_I-J_I|^2$ for a subinterval of length $d$. This latter expectation can use the whole input law, independently of any regular test. By telescoping the site frames exactly, $X_I$ is the product of two endpoint frames and one input line of length $d L_i$ displaced by the offset.

Each frame at the two ends can be replaced by a direct input coordinate connector from the root to its offset site at mean square cost $\omega^{2+o(1)}/B$. This follows from the same local tree gauge bound for both quantities in [Section 3](scale-lines.md#3-replacing-two-central-strings-in-one-step), including the probability of exceptions. Now compare each of the at most eight coordinate runs of the two end connectors, and the long line itself, with their respective bare direct representatives. Use $E_i$ and the triangle inequality, fixing the offset first. The resulting bare path differs from $J_I$ by a bounded number of coordinate swaps of size at most $C(d+J_i)s_{i-1}$. By (2) and the definition of $H_i$ this gives

$$
   \mathcal D(d)\le
     \frac{\omega^{2+o(1)}(d+1)s_{i-1}}{B}
     +\frac{C H_i}{B}\,(d+J_i)^{1+\delta}s_{i-1}^{1+\delta}.    \tag{4}
$$

The use of an endpoint connector of length $J_i L_i$ in input units is the reason for the last factor in (3).

### Summing common-offset errors by intervals

Split $I$ into consecutive halves $I_1,I_2$, differing in size by at most one. At fixed data,

$$
   M_I-M_{I_1}M_{I_2}=
     \mathbb E_\xi\big[(X_{I_1}-M_{I_1})(X_{I_2}-M_{I_2})\big].
$$

The expected matrix norm of the discrepancy is at most $C_N(\mathcal D(|I_1|)+\mathcal D(|I_2|))$ by Cauchy and optimality of the conditional mean. Each $M_I$ is a contraction. Therefore the difference between $M_{\rm full}$ and the product of the $l$ single-bond means costs at most the sum of these errors over the binary tree, including the original regularity restriction if present. In the trace with the unitary bare test, the difference between $M_{\rm full}$ and the bare line itself has **real trace deficit** exactly half the squared error $\mathcal D(l)$ for that placement, or at most that bound when using the supremum. This uses the identity $1-\Re\operatorname{tr}(U^\dagger V)/N=|U-V|^2/2$ for unitaries, before averaging. Thus no square root of (4) is lost at the root.

At depth $j$ there are at most $2^j$ nonempty children, each of size at most $2l/2^j$, up to $j=\lceil\log_2 l\rceil$. Consequently

$$
        \sum_I(|I|+J_i)^{1+\delta}
           \le C_\delta(1+J_i)^{1+\delta}l^{1+\delta}.
$$

The sum of $|I|+1$ is at most $C l(1+\log l)$. Include the single-bond and noise costs and multiply by $B/(l s_{i-1})^{1+\delta}$. This proves (3). Treating every pair of bonds by the single-bond chord bound instead would charge $l^2$.

### Number of fine steps

For any $j$ with $\log s_j\le2\log B$, the number of steps from $n$ down to $j$ is $o(\log B)$ since the minimum $\log L_i$ on this tail diverges. Also $\sum_{i=j+1}^n\log(1+J_i)=o(\log B)$ since $\sum\log L_i=\log s_j$. Iterating (3) therefore gives

$$
                 E_j(l)\le B^{-1+o_\delta(1)}(l s_j)^{1+\delta}
                     \qquad(\log s_j\le2\log B).                  \tag{5}
$$

Here $o_\delta(1)\to0$ at any fixed $\delta>0$. This proof puts the growth allowance on the **physical** length in native units before comparing levels.

## 4. Stop the replacement early

Fix $0<\alpha<1$. On descending from $n$ to coarser levels, choose the last level $j$ with $s_j\le B^{1-\alpha}$. Then $s_j=B^{1-\alpha+o(1)}$ since one adjacent ratio is $B^{o(1)}$. This is a finer level than $k$ for large $B$. Use the common offset replacements in [the hierarchy line, Sections 3–4](scale-lines.md#3-replacing-two-central-strings-in-one-step) only from $k$ through $j$. Up to this stop the total cost is unchanged or smaller, bounded by $\omega^{-1+o(1)}$.

The remaining two central strings run from time $-M$ to $M$ at level $j$, with $M=\omega^{o(1)}$ chosen as in that proof. Remove these strings in favor of their direct bare representatives. Take $\delta>0$ small enough that $(1-\alpha)(1+\delta)<1$. By (5) with $l=2M$ the total cost is $o(1)$, even after taking a square root and using Cauchy against all outside factors. No independence of these last two replacements from their surroundings is needed. Earlier offsets are fixed before using (5), and then averaged.

The remaining upper and lower pieces have dependence regions at distances at least $(M-C_3J)a_j$ from time zero by the support estimate of the hierarchy line. One must reserve part of the new bare strings to cover this margin. Leave the interval $[-l_0,l_0]$ open with $l_0=\lfloor M s_j/2\rfloor$ and put the rest of each bare string into the corresponding arm. Since $M> 10(C_3+1)J$, the arms still have disjoint dependence regions given the raw links. The separation is exactly $s_0^{\rm test}$ in raw steps. The strip widths $T/(2L_n)$ used in [the transfer proof](scale-lines.md#5-converting-a-short-opening-to-an-entire-polyakov-period) still contain these arms, with positive length on the other arc.

Apply the same Schatten estimate with $Q^{2l_0}$ in place of $Q^2$. The new reciprocal exponents are $1/(2L_n),2l_0/T,1/(2L_n),(T-2T/(2L_n)-2l_0)/T$. Thus

$$
             1-o(1)\le p_T(s_0^{\rm test})^{2l_0/T},
           \qquad V_T(s_0^{\rm test})
                       \le \frac{\log N^2}{T}+\frac{o(1)}{2l_0}.
$$

The conclusion holds for every fixed $\alpha>0$. Since $\log l_0/\log B\to1-\alpha$ and the left side does not depend on $\alpha$, this proves the first inequality in (1). Equivalently a sufficiently slow diagonal choice can realize a single opening of length $B^{1-o(1)}$. Concavity gives the other inequality in (1).

The opening still vanishes in physical units. The estimates allow arbitrary slow growth of $L_i$ in the specified schedule and give no fixed power of $\omega$ controlling the subpower loss in (5). In particular this argument has not established that the specific opening $B/\omega^5$ is admissible on every such schedule.
