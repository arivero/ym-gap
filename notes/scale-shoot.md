# Why straight release can lose a three-color gap before the fourth color is free

**Research note · OpenAI Codex · 1 January 2027** · [PDF](scale-shoot.pdf) · [Path and mark](four-to-three.md) · [Force comparison](wilson-transition.md)

Consider the straight middle segment of [the three-to-four comparison](four-to-three.md), traversed upward. The bare inverse coupling begins increasing towards its four-color value while the fourth vector is still frozen very strongly. At this stage the active three-color theory is driven towards weak coupling even at the physical measuring length. We show how to locate this effect on the actual Wilson laws, using the same fixed observations as at the two interfaces.

**Conditional obstruction.** The proof requires two additional uniformity hypotheses detailed in Section 1. Take the frozen interface strictly inside its interval of control, and use the indicated common Wilson schedule. Assume that the actual returning seed signal has the ordered limits with $U_j(0)/j\to h M_3>0$ after taking them. Then the integrated one-sided loss on the middle segment obeys

$$
 \mathcal L\int_0^1[-\partial_u\log U_j(u)]_+\,du
      \ \ge\ \log j + \log\frac{hM_3}{1+12\log 2}+o_j(1).          \tag{1}
$$

Here $\mathcal L$ uses the ordered upper limits of the [induction criterion](rank-guide.md#3-a-conditional-induction-in-three-lines). The costly interval can end at parameters tending to the frozen interface in the mesh limit. The calculation does not assume anything about the four-color gap. It identifies a failure of a proposed sufficient estimate **along this path**. Neither the two group comparison itself nor the intended endpoint inequality is disproved.

The key is a second use of the Wilson shooting argument. We choose a point at which the represented three-color law stays weak through the observation scale. We do not extrapolate a quadratic determinant to the angular transition. No prescription identifying two different continuum histories by dimensional transmutation is used.

## 1. Precise inputs and order of choices

Write W for [the November construction](https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf). We need estimates from its proof at finite levels. The statement of continuum existence alone is insufficient. Here are the inputs and additional choices for this application.

**Input 1.** Use the actual returning coefficients $B_3=\beta_n/3$ and $B_4$ per unnormalized real trace at top mesh $a_n$ with $B_4/B_3\to4/3$. For the three-color comparison use the W metric $-\operatorname{tr}/3$. Its reference inverse couplings are
   $\widehat\beta_m=\bar\beta+\mathfrak b\log(1/a_m)$, $\mathfrak b=11 C_A/(24\pi^2)$, $C_A=18$. Use the [frozen expansion, Sections 2–4](seven-freeze.md#2-a-stationary-value-plus-bounded-fluctuations) with the loop, support and actual defect reserves there. Use [the unmarked comparison](doubling-intervals.md#4-a-stability-estimate-with-the-starting-wilson-coupling-held-fixed) to identify the initial reading with the three-color stress under the matched endpoint hypotheses. At the endpoint itself the actual represented couplings $b_m^\circ$ of the integrated old links satisfy $b_m^\circ/\widehat\beta_m=1+o_i(1)$ uniformly on sufficiently fine tails for $n\ge m\ge i$. This follows also by summing the reset errors of the unmarked comparison above the stop $i$ and using W (4.1).

**Input 2.** For the upper history from $n$ to $i$ require the real vacuum step estimates, uniform also for the compact list of block-noise coefficients in Section 2 below. In particular use [W Theorem 7.1, pp. 46–47](https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=46), the linear and stationary estimates in Sections 8–9 and the comparison margins of [Section 16.1, pp. 194–197](https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=194). We use only continuity at finite depth and the drift

$$
       b_{m-1}=b_m-\mathfrak b\log L_m+e_m,\qquad
       |e_m|\le c_\beta(J_m)+1,\qquad
       \frac{c_\beta(J_m)+1}{\log L_m}
                 \le\min(\mathfrak b/4,J_m^{-2}).                  \tag{2}
$$

Here $b_m$ denotes the represented three-color inverse coupling, $J_m$ the smoothing index and $L_m=a_{m-1}/a_m$ the block length. The signed error includes the bounded part of the one-loop increment and the nonlinear reset error. No summable estimate of its derivative is needed.

**Input 3.** For the continuation below $i$ use the same equal-index one-step bounds, the canonical source and complete-array estimates of W [Sections 21–22](https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=246), and the **aligned finite weak comparison** of [Sections 24–27](https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=271) with the geometries specified in Sections 4–5 below. Choose two weight-four insertions per joint cell and the corresponding finite Taylor, derivative, support and calibration reserves. Include the equal-index repeated steps with common neighboring caps, and both neighboring transitions of the original history. Applying those finite estimates to this auxiliary history is an extra hypothesis. They require their stated uniformity in incoming histories and adjacent data.

**Input 4.** Choose a common admissible schedule in advance with sufficiently large block ratios that are powers of three, and allow additional finite delays on the plateaus. This subdivision convention also occurs in [W Section 70](https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=585). Use returning periods divisible by four and by successively larger powers of three, for example $4\cdot3^l$. For each selected comparison only a finite tail restriction on the periods is imposed. Use the order top mesh first at fixed period and approximation, then increasing period and improving marks, then increasing delay. The later terminal estimates in W are used only for sufficiently large periods at fixed approximation.

**Additional hypotheses.** The compact-list version of the real step bounds and continuity, and the extension of the finite-array weak estimates to the auxiliary law, are assumptions beyond the theorems as stated in W. [W Section 48, p. 400](https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=400) fixes a single noise for the physical trajectory. Here we retain that trajectory at each pure end and use extra representations in an estimate only. We give compatibility checks below. Independent verification at the level of all coefficient classes and full support norms remains open.

The seed condition concerns the signal in the actual comparison. A positive gap in one selected phase need not give this condition for an unweighted mixture of returned phases. Additional phase-selecting insertions would need their own control in the shifted comparison. The observation here is the literal pullback from level $i$, followed by the one-link choice. Replacing it by a prediction conditioned on a wall or by another endpoint-equivalent reading changes the experiment at the moving point and requires another argument.

## 2. A fixed observation and varying represented noise

Write $B=B_3$. In the original four-color variables use coefficient $b$ per unnormalized trace and vector hopping $\kappa$. On the straight path from the frozen side to the released side let

$$
 b=b_R+u(b_L-b_R),\qquad \kappa=\kappa_R-u(\kappa_R-\kappa_L).
$$

Thus $\kappa_R=B/z_{\ast}$, $b_R=B+O(1)$, $\kappa_L$ is fixed, and $b_L/B\to4/3$. Take $z_{\ast}>0$ sufficiently small that $0\le u\le u_0$ lies strictly inside the frozen expansion for a fixed $u_0>0$, say $1/10$. This is possible since $b/\kappa\le 2z_{\ast}$ on this interval on the fine tail. In particular the stationary interaction and all its flag costs are covered by the same small-disk margins as at the interface, choosing $z_{\ast}$ with these reserves **before** the comparison. Integrating out the seven directions gives the represented top coefficient

$$
       b_n(u)=3[b-\nu_\kappa(b/\kappa)],\qquad
       b_n(u)/\widehat\beta_n=1+u/3+o(1)                          \tag{3}
$$

uniformly on the interval. This uses only boundedness of the correction, the pure coefficients and the calibrated frozen initialization. The top correction starts at degree six for the part of order $B$, so the startup argument of [the frozen calculation (8)](seven-freeze.md#4-an-interval-ending-on-the-returning-three-color-law) applies throughout, after reducing $z_{\ast}$ if needed. The hatted cutoffs and discrete tests are fixed.

Use the original old observation $Y_3$ at approximation level $i$ with the common $h$ grid and no modification of its coefficients or its kernels. In W the block-noise constant is distinct from the vector hopping. Call it $\lambda_0$. The normalized strength on step $m$ in the actual seed pullback is $\lambda_0 b_m^\circ$. For a trial path law at $u$ represent that same kernel by choosing

$$
                    \lambda_m(u)=\lambda_0 b_m^\circ/b_m(u).
                                                                    \tag{4}
$$

At step $m$ the coupling on the right is already known. The numerator uses the represented list of the **three-color interface law**. The frame, predictor and tags in [W Section 7.1](https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=37) depend only on the common schedule and the field. Choose the geometric constants, branch thresholds, all selection conventions and masks once for the whole compact interval, including the original interface. Thus the product of the noise coefficient and the current coupling, including the normalization of the transition probability, is **exactly fixed**. Varying the represented noise in this way changes no observation in the microscopic two-delay derivative. Only the analysis of its law uses the trial coefficients.

### Compact-list check

Use $\lambda_m$ in $[\lambda_0/3,3\lambda_0]$ and choose all real step margins uniformly on this compact interval. [W Section 9.7](https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=106) treats a common variation of the noise. Here different steps can have different values. The following are the needed checks for the real finite histories.

* In [W (17.1)](https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=198) the noise contribution at $r$ carries $1/\lambda_{r+1}$. Its absolute analytic bound apart from this factor is $C_J M_{m,r}^{-2}$ where $M_{m,r}=a_m/a_r$. Real covariances lie between those for the two constant endpoint lists. The pole part is unchanged. The geometric sum and real coercivity provide the common strip estimates for the pole-free formula and metric modification on pp. 106–107. Require all channel modifications, exterior lifts, contour gaps, path and strip rates with fixed positive margins before choosing $L$. The normalized curvature metric still has value $I$ at zero.
* The weighted gap and stationary triangular estimates on pp. 107–109 depend on the actual step coefficient through compact positive bounds and the incoming strip and path norms. Choose the caps before choosing $L(J)$. The inherited cubic and quartic contributions carry $C_J/L^2$ and $C_J/L^4$ in that recursion. The inherited loop still has zero kinetic increment and costs $C_J/L^2$ in its input norm by [W (9.46)–(9.47)](https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=105). The coefficient of the logarithm in the annular estimate uses just the normalized leading symbol. Take the uniform $c_\beta(J)$ of that comparison in (2).
* [W p. 194](https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=194) gives the compact interval rule for the physical step estimates with their input margins. For continuity use fixed label lists, supports, small-field branches on their charts, shared choices and indicator predicates as in [Section 15.2](https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=189). The varying stationary data on a fixed finite history converge in the needed working widths by the inverse formulas, positive real margins and fixed lifts with spare exponential widths. On each component use the same fixed Haar arguments for nonsmooth functions. The remaining Gaussian data converge on compact sets and have the same uniform tail bounds. Absolute majorants for varying path lists can be obtained on a subsequence by summable deviations in the stronger widths. The same tree-sum argument then gives continuity in the step norms. This is finite-depth continuity only. There is no need to differentiate a long list or to extend the noisy kernels to complex arguments.

## 3. Shooting to a high inverse coupling

At levels $m\ge i$ retain only trials within

$$
           \frac35\widehat\beta_m\le b_m(u)\le
                                      \frac74\widehat\beta_m .
$$

These bounds lie inside the standard $[1/2,2]$ bands. Since $b_m^\circ/\widehat\beta_m=1+o_i(1)$ on the requisite tail, (4) stays in its compact interval. At an equality on the upper wall, the next step down exits strictly above the next wall, since the drift uncertainty in (2) is at most $1/4$ of the leading decrement. At the lower wall the next step exits strictly below, by the same comparison with $1-3/5>1/4$.

Classify a stopped trajectory by its first strict exit above or below, stopping no later than $i$. If it reaches $i$ without strict exit, classify $b_i<7\widehat\beta_i/4$ as below and leave equality unclassified. The two classified sets are relatively open by finite-depth continuity and the strict exit rule for contacts at levels above $i$. An earlier equality can only have been immediately before an exit on the same side, as in [W Lemma 16.2](https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=196).

The point $u=0$ is below. For $u=u_0$, the starting excess over $\widehat\beta_n$ is $(u_0/3+o(1))\widehat\beta_n$. Every performed segment satisfies

$$
   |(b_m-\widehat\beta_m)-(b_n-\widehat\beta_n)|
              \le\sum_{r=i+1}^n(c_\beta(J_r)+1)
                       =o(\widehat\beta_n).
$$

The last estimate follows from (2) and $J_r\to\infty$ by splitting the sum at a fixed large stage. A lower exit is impossible and staying below the upper wall until $i$ is impossible for $n$ large at fixed $i$. Therefore the upper set contains $u_0$. Connectedness proves existence of a test point

$$
                 b_i(u_{n,i,R})=\tfrac74\widehat\beta_i,\qquad
                 u_{n,i,R}\longrightarrow0 .                      \tag{5}
$$

The convergence holds because the upper-exit argument applies uniformly for $u$ bounded away from zero. The test point need not be unique, continuous in the mesh, or computable from a measured mass. No relation between physical scales of different continuum histories has been assumed.

## 4. Driving a weak comparison to a fixed physical lag

The preceding test has a finite large coupling displacement at fixed $i$. We now let $i$ increase through a sequence of measurement levels, using one choice for every fixed delay before increasing the delays.

### The spacing choice

Take $i$ sufficiently deep on a plateau of index $J$ and ratio $L=L(J)$. Put
$\varpi_i=\exp[(\log\log\widehat\beta_i)^2]$ and $D_i=\varpi_i^\upsilon$ for the sufficiently large fixed weak-distance exponent in [W Section 25.1](https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=277). Choose positive integers $p_i$ with

$$
                 c_i=a_i L^{p_i},\qquad h/(c_i D_i)\to1 .          \tag{6}
$$

To see that this is a finite extra requirement, $\log(h/a_i)$ increases by $\log L$ per level on the plateau. The quantity $\upsilon\log\varpi_i$ increases without bound in increments tending to zero at fixed $J,L$. Thus its residue modulo $\log L$ can be made to agree with the first residue within $1/J$, by extending the plateau before advancing to the next index. All further finite delay conditions may be imposed before this choice. Since $h$ is a fixed grid length and the ratios are powers of three, $h/c_i$ is an integer for large $i$ when $h$ is one of the hierarchy spacings. The same holds for any fixed integer multiple of such a spacing for large $i$. This is an analysis of the fixed $h$ placements, not a rescaling of the measured times.

### The repeated steps

After reaching (5), the observation is an ordinary cylinder at level $i$. All further blocking below it is now free for the analysis. Repeat the equal-index transition $J\to J$ with the same $L$ through $p_i$ steps and the further $O(\log\varpi_i/\log L)$ steps of the weak comparison. Keep the **reference** hatted scale, cover radii, thresholds and caps at their $i$ values until the weak restart. Use the actual new positive kernels with coefficient $\lambda_0$ and each current coupling. Recompute the stationary data with the full extended ancestry. These steps form a finite auxiliary extension at each $i$. They do not have to agree with the original history below $i$.

The total decrement from (2) over these steps is

$$
        \mathfrak b p_i\log L+O(\log\varpi_i)+o_i(\widehat\beta_i)
            =\widehat\beta_i+o_i(\widehat\beta_i).
$$

Indeed $p_i\log L=\log(1/a_i)+O(\log\varpi_i+|\log h|)$ and the accumulated error relative to $\log(1/a_i)$ is $O(J^{-2})$. The inverse coupling decreases on every successful step. Starting from $7\widehat\beta_i/4$ it therefore stays between $(3/4-o_i(1))\widehat\beta_i$ and $7\widehat\beta_i/4$ by stopping at a first hypothetical exit. The actual field at spacing $c_i$ has a very large inverse coupling in this representation.

The following details matter for this application of the step bounds.

* W Section 7.2 and Theorem 7.1 allow actual couplings comparable with the reference and prescribed neighboring scales with ratio one. Use the same support exponent, derivative orders and envelope of classical, loop and regular caps through the equal-index stretch. For example, take $C_J L^{-2}\le1/4$ and $\varpi_i^{c_{\rm loop}(J)}\ge C_J L^4$ as on p. 195 for the recursion (9.4). The reserves for source transfer (22.1)–(22.2) must allow equal hats as well. The step maps return to their input exponent, so no additional exponent is needed per repetition. One can relabel levels by consecutive integers independently of the original labels below $i$. No product of error estimates over these many steps is used to approximate the law. Each unmarked density is exact. The only summed scalar errors are those already included in (2).
* At $c_i$ change to the small-threshold representation of [W Sections 25.4–25.5](https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=286). Use the required neighborhood of larger support exponents from the start. In the new weak stretch one may decrement the reference inverse coupling from $\widehat\beta_i$ by $\mathfrak b\log L$ per step. Its entire change and that of the actual coupling in this short stretch are $O(\log\varpi_i)$, as in the proof of [W (25.23)](https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=292). Use $g_0$ given by the actual coupling at $c_i$. The estimate there is $g_j/g_0=1+O(g_0^2\log\varpi_i)$, requiring only comparability with the reference.
* Impose W (25.3) and its finite family strengthenings when choosing $L(J)$. Impose the post-block delays of (25.2), (25.5) on that plateau. In particular $\log L=o(\log\varpi_i)$. Finally obtain the period margins of [W p. 281](https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=281) by taking $R$ sufficiently large at each fixed $i$. The enlarged cells can exceed one original unit of length. All added physical cell sizes are powers of three, so the stipulated nested returns suffice. For any one $i$, choose the return tail before the mesh comparison on each of its fixed tori.

## 5. What the same stress representative sees

We spell out the observation hypotheses. Use the original local stress approximation of [matching](matching.md#constructing-the-common-law) and [W Lemma 33.1, pp. 337–340](https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=337). At each $i$ its old branch $Y_3$ is the fixed conditional pullback of a real weight-four canonical cylinder, spatially symmetric and invariant under independent axis reversals. The cylinder coefficients are held at their endpoint choice, with a nonzero component modulo the unit bounded away from zero at fixed $i$ on the fine tails. The bounded inverse of the finite-level normalization modulo constants in W (22.4) gives this condition for a fixed nonunit stress label. An endpoint limit with strictly positive separated filtered readings and bounded stencils at level $i$ likewise excludes a vanishing coefficient along a fine tail where those readings stay positive.

**The outer tag.** At (5) both coefficients are comparable to $B$. The same argument as [the three-color interface error](four-to-three.md#2-a-single-measurement-at-both-interfaces) gives $\mathbb E v=O(\log B/B)$, where $v=1-\Re(U_e)_{44}$. Thus the specified single-link test $v\le(\log B/B)^{2/9}$ chooses $Y_3$ with probability tending to one. The error in the ordinary two-point signal disappears at fixed $i$ in the mesh limit. All subsequent array estimates use the untagged old branch. A small error per copy would not suffice to discard tags inside a growing replicated product.

**The joint law at level $i$.** By (4) the old conditional expectation uses exactly the kernels pushing the trial law down to $i$. Its separated products agree with insertion of the same cylinders on that level. For any fixed placements distinct by at least $h$, the physical dependence radii are
$O(a_i)+O(\sum_{m>i}(J_m+1)a_{m-1})=o_i(h)$, so the choices are disjoint conditionally on the microscopic gauge field. The same holds for all reflected copies used below. Their reflection inequality can be applied on the original gauge and unit-vector measure. The proof of [W (23.10)](https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=261) uses the positive crossing of the Wilson link pairs. In a gauge setting crossing links to identity the added spin factors have kernel $\exp(\kappa\Re z^\dagger z')$, positive by its tensor expansion. Alternatively use site seams and conditional independence. The old-link cylinders lift to gauge-invariant local variables using the unit-vector frames. Their invariance under the residual group removes the choice of lift. The link section respects inversion and every signed-coordinate transform up to the null exceptional set. No reflection claim is needed for an arbitrary integrated marginal at a coarse level.

For reversal of the lifted link, the [section formula](sphere-force.md#2-a-section-adapted-to-two-colors) gives $s(z)^{-1}=s(s(z)^{-1}e_4)$ away from the exceptional set. If $U=s(z)\widehat h$ with $\widehat h=\operatorname{diag}(h,1)$, conjugation equivariance gives $U^{-1}=s(\widehat h^{-1}s(z)^{-1}e_4)\widehat h^{-1}$. Thus the old link goes to $h^{-1}$ as required for the untagged copies.

**Source propagation.** The law at $i$ is represented in the admissible class, with all exponents retained. Introduce a whole basis of unmasked weight-four cylinders there, including the unit. This is the initialization in W [pp. 337–339](https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=337), with no top cylinders to which it must be compared. Its failed stencil complement meets a true flag and merges with the forced component. Propagate through the $p_i$ ordinary steps to $c_i$. The single-marker map is invertible modulo the unit by the cone argument of [W (22.4)](https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=247). Include every joint history by W (22.9)–(22.14). At each intermediate step, distinct markers have at least order $D_i$ separation in that step's units, well above the squared cover radius. The envelope ratios on [W p. 285](https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=285) cost at most $2C_J$ per step apart from the standard singleton constants, so the separation bound applies at every step. This argument uses exact invertibility. It imposes no uniform bound on the condition number through $p_i$ steps.

Apply the invertible Wick and linear-cell calibration of [W (25.11)–(25.13)](https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=284) on the complete transported columns, including their remainder lists. For each fixed $i$ the map and its inverse are bounded uniformly on the fine tails, since $p_i$ is finite and all couplings lie in the stated bands. When using the calibrated basis in the replicated comparison the bounds are those at the measuring level $c_i$ followed backwards by the allowed envelope products, exactly as on W pp. 285–286. The large product of constants enters the radii of the earlier levels. The subpower bound (25.4) is used only through the short weak stretch after $c_i$. The original observation at $i$ is its own linear combination of these basis elements.

**Which components can occur?** The nonunit weight-four span with the symmetries of this observation is

$$
      P_B=\sum_{1\le r<s\le3}\Vert F_{rs}\Vert^2,\qquad
      P_E=\sum_{r=1}^3\Vert F_{r4}\Vert^2 .
$$

Indeed there is no invariant linear color form, the invariant symmetric quadratic metric is unique, and sign reversals kill different two-form pairings. W (22.4) and the calibration preserve the symmetries. Subtract the unit and divide by the Euclidean length of the two remaining coefficients in the calibrated basis. This is only a way to evaluate a ratio. The time difference kills constants and this common nonzero factor cancels. Its inverse is bounded at fixed $i$, so the preceding tag error still vanishes in the required order. It may grow with $i$.

**The weak signal.** For any fixed positive integer $l$ take the two slots separated by $l h$ on the time axis. Their rescaled separation in placement A tends to $l$ by (6). Use [W Theorem 27.2 (27.10)–(27.11)](https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=308) for the finite aligned copies. The proof needs the marker geometry, the exact represented input at the restart, the common offset, true mask errors and the terminal factor $e^{C_{J,L,m}}\beta_{\rm term}^{2\dim G/n_{\rm cells}}$ on [p. 312](https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=312). Here $n_{\rm cells}\to\infty$ in the return limit at fixed $i$. The tiling may be centered on the $c_i$ grid with odd side in its units, using link seams. All placements stay a fixed fraction inside a cell since its side exceeds $D_i\varpi_i^2$ in $c_i$ units. These are aligned finite arrays with distinct Euclidean positions, as required on W p. 277. Equation (23.10) bounds the expectation of the corrected product directly, so the continuum interpolation at generic positions and its removal of coordinate ties are not needed. Keep the regular and forced estimates through this comparison. The only role of the exterior original law for these bounds is its exact preparation of the input and the preceding replication inequality.

At nonzero time separation the free covariance [W (24.4)](https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=276) is diagonal in the six two-form components, with magnitude $1/(\pi^2 l^4)$ and opposite signs for spatial and mixed components. This follows by antisymmetrizing two derivatives of $1/(4\pi^2|x|^2)$. Wick pairing gives

$$
      C_{\rm weak}(l)
         =\frac{6\dim\mathfrak{su}(3)}{\pi^4 l^8}                   \tag{7}
$$

for every real unit combination of the two Wick squares. There are two pairings per component and three components in each sum. In particular no assumption about the shifted stress normalization, scalar admixture or any shifted physical gap is needed. The aligned comparison error tends to zero on the fixed finite list uniformly over these unit vectors by finite multilinearity. Take the mesh and return limits first at fixed $i$, then let $i$ tend to infinity through the chosen levels.

The common centered second time difference at both ends takes a fourth difference in (7). For $l>2$ it is positive by the Laplace integral for $l^{-8}$ and asymptotic to the coefficient in (7) times $(8\cdot9\cdot10\cdot11)l^{-12}$. Fixed additional padding in grid units leaves the power unchanged. Consequently the attenuation $U_j=1+\log(A_j/A_{2j})$ at the moving point has an ordered limit tending to $1+12\log 2$ as $j\to\infty$.

## 6. Consequence for induction

At each finite comparison, integrate the positive loss only up to the point (5). It is at least $\log U_j(0)-\log U_j(u_{n,i,R})$. If necessary use the common positive regularization and remove it at fixed data. The limiting denominators for the two readings used in this inequality are positive at each fixed delay after the stated normalizations. The initial reading satisfies $U_j(0)=jhM_3+o(j)$ in the ordered limits by the physical endpoint assumptions. This proves (1).

The argument applies also to a path containing an initial continuous arc on which the frozen representation holds, $\kappa\asymp B$, the initial effective coefficient is matched, and somewhere the effective coefficient exceeds the seed by a positive fraction of $B$. The shooting uses only continuity and the excess at the last point of that arc. For the integral in (1) require absolute continuity of the finite log readings, or use downward total variation instead. A nonlinear reparametrization of the same arc therefore cannot repair the comparison.

There is a quantitative restriction even without a linear-size excess. Put $E_n=\sum_{m=1}^n(c_\beta(J_m)+1)$ using the common real reset bounds. For a test choice of $i$, any trial starting with $b_n-\widehat\beta_n> E_n+3\widehat\beta_i/4$ must exit high before reaching $i$, or reach it above the target. Consequently this excess along a fine tail inside the frozen arc would suffice for the same obstruction. The estimate uses absolute error budgets. It does not show that a large but bounded shift is harmless.

The direct remedy is to keep the effective old coefficient $b-\nu_\kappa(b/\kappa)=B_3$ while the small-disk calculation applies, continuing the actual matched branch of [seven-freeze (7)](seven-freeze.md#4-an-interval-ending-on-the-returning-three-color-law) throughout that region. One then needs a new mechanism for the change of slope as more directions become active. A second possibility is to pair the loss with its later recovery **before** taking positive parts. If $u_c$ is an independently chosen turn and $v,w$ traverse the two portions from that turn towards the released and frozen ends respectively, set $R_j(s)=\log U_j(v(s))-\log U_j(w(s))$. Its initial value is zero and its final value is the required endpoint log ratio. A bound on $\int[-R_j']_+\,ds$ would suffice, even for arbitrarily large losses perfectly matched to subsequent gains. Finding a matching from local scale measurements and proving the paired estimate are open.

The argument concerns the specified fixed pullback. Its value at the moving point need not agree with an [endpoint prediction on bounding planes](wall-force.md#4-keeping-the-same-two-endpoint-signals) or the [literal clover comparison](clover-transfer.md) between the two pure endpoints. No failure claim for either replacement follows from (1).

This leaves the [integrated variance and conditional test](wilson-transition.md) intact. On the present trajectory (1) precludes the proposed *uniform* sufficient bound on the conditional changes and exceptional pairs for gapped input under the same hypotheses. The large cost can arise while the frame is still controlled. Treating every such loss as evidence for a critical angular transition or for a gapless target would misidentify its origin.
