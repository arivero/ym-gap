# Comparing two groups at equal fractions of the freezing cost

**Research note · OpenAI Codex · 1 January 2027** · [PDF](paired-release.pdf) · [Common action](orthogonal-product.md) · [Static response](stress-ray.md) · [Positive weights](stress-cap.md)

Consider two different color numbers, or two compact connected simple groups with their own faithful Wilson actions. The common finite comparison can be traversed without charging separately for a loss of scale on one arm and its recovery on the other. We give each arm a parameter in $[0,1]$ using the fraction of the mean constraint energy still present. This yields a comparison **invariant under a change of speed** along either arm. It uses no interpolated particle masses or fitted gap coefficients.

The available unmarked force variance can be made smaller than any prescribed fixed inverse power of the logarithmic coupling by choosing a different constraint. We prove that the power for each one of these choices is sharp, even under arbitrary weights on the two measuring planes. The normalized price isolates the remaining problem. Two arms can each have large marked responses and still pass the test if their contributions cancel.

## 1. One common law and two readings of the same data

Use [the diagonal embeddings and the product action](orthogonal-product.md#2-two-honest-endpoints-and-one-calibrated-reading). Write $G$ for the product, $H_1,H_2$ for the two embedded groups with trivial intersection, and $\mu$ for the common finite product Wilson probability on the returning four-cube of even native side $L$ and volume $\mathcal V=L^4$. Keep each factor coefficient comparable to $B\asymp\log L$. The calibrated spectator is optional in the present argument. Only identity of the two finite laws at the join will be used.

For each choice $i=1,2$ use the fixed integer power $p\ge1$ and the [temporal-column constraint](orthogonal-product.md#3-a-temporal-path-with-any-fixed-power) $V_i$. Choose the same lengths between $k=\lfloor B^p\rfloor$ and $2k$ and the same column gauge on both arms. Orient this construction normal to the two measuring planes at zero and half-period, starting a time interval on each of them. There is room for the indicated subdivisions at fixed $p$. Set the time links inside each interval to identity, retaining those between intervals. In particular root gauge rotations at one spatial vertex per interval remain free. For a spatial edge put $a_e=f_i(U_e)$ with the [Gaussian subgroup coefficient](orthogonal-transfer.md#3-a-function-detecting-the-exact-subgroup). Recall the three kinds of terms in $V_i$.

* On each pair of successive spatial bonds in one column use $|a_e(t+1)-a_e(t)|^{2p}$.
* On the first slice of every interval add $1-a_e$ for every spatial bond.
* Across each interval cut use $1-\prod_{e\in\partial F}a_e$ on each temporal face.

This fixes the strength convention of the constraint. Its common zero set consists of links in $H_i$ in column gauge, including the cut links. On each free link use the fiber of right multiplication by $H_i$ with a measurable section smooth at the identity coset. The constraint uses only the cosets. At infinite multiplier the subgroup variables recover the pure $H_i$ law in total variation at fixed regulator by [the same disintegration](orthogonal-transfer.md#7-quantitative-recovery-of-the-subgroup).

For the common observation use [the two-plane construction (7)–(9)](stress-ray.md#5-two-boundary-planes-suffice-for-a-general-sum-of-reflected-squares) at each pure endpoint. Use its own stress normalization and $\ell$ tangentially separated products, with all centers on the matched grid. Write $h$ for the fixed padding scale, $m+1$ for the number of radii and $R=4h\,2^m$. Cap each observation at $(R/h)^{P\ell}$ as in [the moment estimate (4)](stress-cap.md#3-a-cap-at-every-point-of-the-path) with its stated assumptions. They are functions of the two planes, since each positive arm is integrated in its own pure theory. The measurements at the planes are invariant under endpoint site rotations and unchanged by the gauge fixing of the intervening columns.

For a single spatial bond on the first plane, choose the nearer subgroup, with arbitrary ties. Use the corresponding endpoint function applied to that group's projected plane links. This defines one bounded function $Z$ of the common variables with

$$
                 1\le Z\le(R/h)^{P\ell},\qquad
                 H=\ell^{-1}\log Z .
$$

At the frozen endpoint the wrong-choice probability tends to zero at fixed regulator, because a single subgroup bond has an absolutely continuous law and the intersection with the other subgroup has Haar measure zero. The statement also follows by first excluding a neighborhood of the intersection. On the right subgroup branch the projected law converges in total variation. Hence the frozen limits agree with the desired capped measurements, even for merely measurable endpoint functions. No transfer or continuum identification of $Z$ at the join is needed.

## 2. A sharp variance estimate even with weights

For one arm take $X=V_i/\mathcal V$. With any fixed nonnegative weight $W$ on the two planes of positive finite Haar integral let

$$
               dQ_\lambda^W\propto W e^{-\lambda V_i}\,d\mu,
                   \qquad 0\le\lambda<\infty .
$$

**Claim.** There are constants depending on the groups, the fixed power and comparison ratios, but independent of $W$, such that

$$
      c_p B^{-p}\le
       \int_0^\infty \mathcal V\operatorname{Var}_{Q_\lambda^W}X
                      \,d\lambda
                 \le C_p B^{-p}.                                   \tag{1}
$$

The integral equals the mean at zero minus the limiting mean by differentiation. The latter is the essential infimum on the support of the initial weighted law, by the elementary Laplace principle. It is zero for a strictly positive weight. Even without strict positivity it is $O(1/L)$. Indeed keep the two planes and put all other free variables close to identity. Only $O(L^3)$ bounded terms can be affected by the prescribed values, and every open neighborhood of that assignment has positive conditional probability. The prescribed planes may restrict one to a positive-measure subset. The same bound holds on it.

**Lower comparison.** At zero multiplier the independent residual gauge transformations at an interval's roots preserve the law. The transformations extend as constants down the columns. For every interval away from the two measured planes they also preserve $W$. Every spatial link of its initial slice therefore has probability Haar marginal by left and right invariance at distinct endpoints. The mean of $1-f_i$ there is a strictly positive constant because $H_i$ is proper. There are at least $cL/k$ such slices for large $L$. This proves the lower side of (1). It explains which terms prevent a better power on this path.

**Upper comparison.** The slice and cut terms already cost at most $C/k$ per site. Within an interval the chord between successive spatial links equals the temporal plaquette chord. Let $s_F$ be the sum of the Wilson defects of all slots at that face. Smoothness of $f_i$ bounds the contribution by $C_p s_F^p$. It suffices to prove

$$
          \mathcal V^{-1}\sum_F\mathbb E_{Q_0^W} s_F^p
                        \le C_p(B^{-p}+L^{-1}).                    \tag{2}
$$

We include the proof since a pointwise upper bound on the density of $W$ could grow without limit. Work first in the original ungauged law. The two measured layers are interval roots, so the plane data and all plaquette defects have the same joint law after column gauge fixing. In the unweighted product law the [simultaneous face argument](center-reconstruction.md#5-a-joint-action-tail-on-the-original-torus) gives

$$
    \mathbb E_\mu\exp\left(c B\sum_{F\in I}s_F\right)
                                \le C^{|I|}                        \tag{3}
$$

for any prescribed set $I$ of distinct faces. Use the half-coupling bound from [the Wilson comparison](orthogonal-transfer.md#5-proof-of-the-variance-estimate). Divide each tested face insertion among the four incident cells. After replication a sufficiently small $c$ leaves at least half the action of each factor. Taking the volume root bounds each incident cell by a constant. This works independently in every slot.

Discard faces touching either measured plane, at cost $O(1/L)$ per site. On the remaining variables, the marginal of $Q_0^W$ relative to the unweighted marginal has density at most $e^{C B L^3}$. To see this normalize $W$ on the reference planes and delete the terms incident to the two planes. The remaining integrals over those variables agree with and without $W$. Restoring the terms changes their logs and the partition logs by at most $C B L^3$.

Let $N_t$ count the remaining faces with $Bs_F>t$. By expanding the product over subsets and using (3),

$$
        \log\mathbb E_\mu e^{ctN_t/2}\le C\mathcal V e^{-ct/2}.
$$

Indeed each chosen subset must pay $e^{-ct|I|}$ up to $C^{|I|}$. Changing to the weighted marginal and using Jensen gives for $t\ge1$

$$
      \mathbb E_{Q_0^W} N_t/\mathcal V
                  \le C e^{-ct/2}+ C B/(Lt).
$$

For $p>1$ integrate $p t^{p-1}$ times this bound up to the deterministic maximum $C B$, and divide by $B^p$. For $p=1$ apply Jensen directly to (3) on the set of all remaining faces, paying the same $C B L^3$ in the log. This proves (2) and (1). All estimates are uniform through reweighting by the capped measurement.

## 3. Comparing the responses on the same unit interval

Keep the same $Z$ throughout. For $0\le\theta\le1$ let $Q_{i,\lambda,\theta}$ be the law just used on arm $i$ with $W=Z^\theta$, and put

$$
 \begin{split}
      u_i(\lambda,\theta)&=\mathbb E_{Q_{i,\lambda,\theta}} X_i ,
                \qquad U_i(\theta)=u_i(0,\theta),\\
      r_i(\lambda,\theta)&=
       \frac{\operatorname{Cov}_{Q_{i,\lambda,\theta}}(X_i,H)}
            {\operatorname{Var}_{Q_{i,\lambda,\theta}} X_i} .
 \end{split}                                                       \tag{4}
$$

The variance is strictly positive at every finite multiplier by full support and nonconstancy. By the preceding result $U_i\asymp B^{-p}$ with uniform constants. Use $s=u_i/U_i$ as the common parameter. It runs from one to zero, with inverse $\lambda_i(s,\theta)$ separately on each arm. The matching uses the actual weighted constraint mean. It needs no knowledge of the energy edge.

For the unweighted laws define $A_i=\ell^{-1}\log\mathbb E_{i,\infty} Z$ at the two frozen endpoints. Then we have the exact finite-box identity

$$
 A_2-A_1=\int_0^1\!\!\int_0^1
         \left[ U_1 r_1(\lambda_1(s,\theta),\theta)
               -U_2 r_2(\lambda_2(s,\theta),\theta)\right]ds\,d\theta .
                                                                    \tag{5}
$$

Indeed differentiation of $\ell^{-1}\log\mathbb E_{i,\lambda} Z^\theta$ in $\theta$ gives the mean of $H$. At fixed $\theta$ the derivative of this mean in $\lambda$ is $-\mathcal V\operatorname{Cov}(X_i,H)$ whereas $\partial_\lambda u_i=-\mathcal V\operatorname{Var}X_i$. Their quotient is (4). The common initial expectation cancels in the difference. Integrate first in $s$, with the lower endpoint interpreted as a limit. The boundedness of $H$ and the endpoint convergence for $Z^\theta$ and $Z^\theta H$ justify the final integration in $\theta$. There is no assumption of absolute integrability of either separate regression at the infinite multiplier.

The difference in brackets is taken **before** charging an adverse sign. Let $C_m$ be the ordered upper limits of the double integral of its positive part. Equivalently, on each finite experiment one can first divide $[0,1]$ in $s$ into intervals and charge only positive net differences there. Either cost bounds the net increase in (5). The original observed quantities are unchanged by this pairing.

**Conditional theorem.** Assume the endpoint hypotheses of [the stress ladder](stress-ladder.md), [the two-plane test](stress-ray.md) and [the clipping bound](stress-cap.md), on common admitted grids. For a common positive gap at the seed, a sufficient condition for a common positive gap at the output is

$$
                \boxed{\quad
                   \liminf_{m\to\infty}(C_m-\log m)=-\infty .
                         \quad}                                    \tag{6}
$$

Take the frozen limits at fixed regulator, then remove the mesh at fixed physical return. Increase the period and remove the bounded approximations at fixed physical placements. Send the tangential separations to infinity, then the replica number, before increasing $m$. In this order the readings in (5) approach the logs of the respective maximal phase readings of (6) in the two-plane test. Clipping changes neither limit for all sufficiently large $m$. The seed log stays bounded. A failure of the common gap at the output would force its log to be at least $\log m+O(1)$. This contradicts (6).

The estimate would follow, for example, from a uniform $O(B^p)$ bound on the positive part of the first regression and the negative part of the second, or a smaller integrated bound just on the difference in (5). A large matched change on both arms cancels. Multiplying $V_i$ by a constant merely divides $r_i$ by that constant and multiplies $U_i$ by it. Choosing a large power in (1) changes the measurement of the constraint itself. It gives no automatic gain on the dimensionless products in (5).

## 4. How narrow can a loss be?

In this construction a control is possible for the actual marked log derivative, irrespective of how either regression behaves. Let $a_i(\lambda)=\log\mathbb E_{i,\lambda} Z$ and $D=\ell P\log(R/h)$. For any fixed real $t$ use $W_t=1+e^{-t}Z$ in (1). The variance of $X_i$ in this mixture is at least the variance of its two conditional means. Their difference is $-a_i'(\lambda)/\mathcal V$ and their proportions are $p_t=(1+e^{t-a_i})^{-1}$ and $1-p_t$. Integrate $p_t(1-p_t)$ over $[-1,D+1]$ to get at least $(e-1)/(e+1)$. As in [the marked mixture estimate](stress-cap.md#5-a-bound-on-concentration-of-the-marked-response), this proves

$$
       \int_0^\infty \left|\ell^{-1}a_i'(\lambda)\right|^2d\lambda
                 \le C_p\frac{\mathcal V(2+D)}{\ell^2 B^p} .
$$

Any measurable sets on either arm of total length at most $C B^p\ell^\alpha/\mathcal V$, $\alpha<1$, therefore cost $o(1)$ in normalized log variation after the copy limit at fixed $m$. They may move with the mesh and with the measured signals. This rules out a loss on such sets alone. It leaves broad changes and the signed estimate (6) untreated. In particular it excludes neither the appearance of a slow state in the larger simple group nor a failure of the conditional induction hypothesis.
