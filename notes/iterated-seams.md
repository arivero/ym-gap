# Recovering the moving prediction through all sufficiently fine levels

**Working calculation · Astra 6.3**

**Extension.** The [posterior screening proof](posterior-screening.md) gives exponential decay with the actual separation in (2), even as the period grows, using a local price for the nearer region. The [sum over levels](nonlinear-screening.md) includes a total variation estimate.

The [initial exchange argument](coarse-seams.md) started at the bare Wilson measure. Its prefix could grow with refinement, but its final spacing still had to vanish with the cutoff. Here we start a new single step on the **actual marginal**, using the [relative estimate for the signed gas](patch-repair.md). Iteration takes us to a **fixed physical spacing**. This compares the measurements in norm. The dynamics in the loss test remain those of the original fine links.

Use the [matched increment and actual kernels](matching.md), the [slow flag schedule](coarse-flags.md#which-schedule-and-density-estimates-enter), and the [support margins for the fixed-period comparison](finite-period.md#2-scope-of-the-blocking-argument). Use the same choices before taking the limits. Write $\mu_i$ for the actual law of $U_i$ descended from the fine cutoff $n$. In particular no $\mu_i$ for $i<n$ is replaced by a bare Wilson action. Let $B_i=\widehat\beta_i$ and put

$$
          b_i=\lceil B_i^{40}\rceil,\qquad
          \sigma_i=b_i a_{i-1},\qquad S_m=\sum_{i>m}\sigma_i .
$$

Thus $S_m\le C b_{m+1} a_m\to0$, since $\log L_i=o(\log(1/a_{i-1}))$, the reference couplings have ratio tending to one and $L_i\ge3$. The large powers are for the scale separation in this proof only.

For fixed period $R$, depth $j$ and sufficiently fine fixed matching level $k$ write $f=G_{k,j}$ with the [original conditioning](directional.md#the-nested-experiment). For all sufficiently fine $m$ and **every** $n>m$ there is a bounded function $f_m$ of $U_m$ in bands of time width at most $C S_m$ about the two original seams such that

$$
        \boxed{\quad
        \|f-f_m(U_m)\|_{\rm joint}^2\le C_{R,j,k} S_m,\qquad
                    \|f_m\|_\infty\le 2C_k .
        \quad}                                                    \tag{1}
$$

This uses only the noisy field, with no record of exceptions. The constant may grow with the physical period. We spell out the limit order and the implications for the first resolvent at the end.

## 1. One step on the effective measure

Fix $i$ and use $X=U_i$, $W=U_{i-1}$, $B=B_i$, $b=b_i$, $d=C_0(1+J_i)(1+L_i)$. Use bottom lattice distances. If $F$ is a bounded gauge-invariant function of $X$ on a set $A$, let $\mathcal W$ keep $W$ out to distance $2b$ from the projected set. It may keep **all** $W$ instead. For $G$ on $X$ at projected distance at least $3b$, or any function of $W$ when using the first choice, we claim

$$
           \mathbb E|\operatorname{Cov}(F,G\mid\mathcal W)|
                    \le C e^{-B^2}\|F\|_\infty\|G\|_\infty .        \tag{2}
$$

The second option for $G$ is allowed because only unconditioned $W$ varies between the copies, and all such variables belong to the outer terminal. One may add finitely many local reads or tags in each region and include the shared data as parameters. For $X$ observations it suffices to be unchanged by the internal tree gauges. The estimate is uniform in $n\ge i$ on the fixed $R$ tail. Below, all potential tag positions use product reference measures and their actual local likelihoods.

The [paired exchange](coarse-seams.md#1-a-conditional-separation-estimate) will apply once we check four properties on this marginal.

### The two copies have small separated groups of failures

Use the single-step tree gauge, with non-tree links represented by $X_e=Z_e(\mathscr L W)_e$ as in [joint blocks §1](joint-blocks.md#1-independent-integration-coordinates-on-the-joint-law). In either copy mark the bottom location of any relative link outside the log ball of radius $\delta=t_i/d^{30}$, or any bottom plaquette of chord above $\delta$. Here $t_i=\varpi_i/\sqrt B$ with $\varpi_i=\exp((\log\log B)^2)$. Keep the **union** of the two test failures per location and variable, as before. On the slow schedule $d=\varpi_i^{o(1)}$. Include the inverse direct and clipped coefficients and the inverse path decay rates in the finite slow gates. We need these quantities to be $\varpi_i^{o(1)}$ for the probability calculation and $B^{o(1)}$ for the Hessian bounds. These are simultaneous pre-block constants with the delays of [§16.1 and (52.2)][slow].

A failed test in one copy requires either an $X$ plaquette or a realized bond noise of chord above $t_i/d^{C}$ in a prescribed enlarged stencil, for a sufficiently large fixed $C$. Indeed otherwise slide paths on a local axial tree, use the analytic predictors there, then set the internal tree links to one as in [joint blocks §4](joint-blocks.md#4-how-often-the-buffer-is-needed). This costs a fixed power of $d$ for one step. The tests are gauge invariant after the rooted change, since the relative links are conjugated by the root rotations.

Here are the simultaneous probability details. For a prescribed $X$ plaquette at threshold $v\le t_i$, its actual marginal probability is at most

$$
 \exp\left[-\beta_i\min(c_{d,i}/2,b_{{\rm clip},i})v^2+
                C(1+\log B)L_i^4\right].                         \tag{3}
$$

Use the [replication in the fine law](coarse-flags.md#replicate-in-the-fine-law), with that plaquette rather than the incident flag. Below $t_i$ its direct cost is $c_{d,i}r_p^2/2$, and above $t_i$ it is $b_{{\rm clip},i}t_i r_p$. Retain the plaquette in the density estimate for every reflected orientation. The same product bound holds on a list in distinct cells centered on base sites of the same residue modulo $L_i$. The whole root grid can be translated by a level $i$ step. Even if the specified orientations do not match between cells, place the appropriately reflected test in each factor of (23.10). The pulled-back probabilities have disjoint choice regions by the halo estimate there. For $i=n$ one can use the bare bound directly. At $v=t_i/d^C$ the negative exponent in (3) dominates and has size $\varpi_i^{2-o(1)}$. The noise factors have the same or a stronger estimate from their normalized product law.

For any $s$ distinct prescribed bottom positions, pass to a separated subfamily losing at most a fixed power of $d$, so the possible witness lists are disjoint. Choose witnesses, and for bare-field witnesses at level $i$ retain the most frequent of the $L_i^4$ residues. The realized noise variables of this step are independent of $X$. Allocate failures to the two copies and apply Cauchy–Schwarz to their marginal events. This gives

$$
            \Pr\{\text{all }s\text{ positions fail in the union}\}
                       \le \exp(-s\varpi_i^{2-o(1)}).
$$

All fixed powers of $d$ and the witness counts are allowed here. The argument does not use independence after conditioning on $W$.

Join failed positions within distance $4B^{32}$. Except with probability at most $e^{-2B^2}$ each connected group has at most $B^4$ positions. Indeed the graph has degree at most $C B^{128}$, so enumeration by a traversal of a spanning tree bounds the number of connected $s$-sets by $(R/a_{i-1})^4(C B^{128})^{2s}$. Test $s=\lfloor B^4\rfloor+1$ and use $\log(R/a_{i-1})=O_R(B)$. In particular the diameter of each group is at most $4B^{36}$.

### Every true flag lies in a frozen group

Freeze the relative variables within distance $B^{15}$ of a paired failure, the inner terminal near $A$ and the outer terminal, including every unconditioned $W$, with collars of thickness $B^{15}$ at both terminals. For the inner terminal take the $b/4$ neighborhood of the projected set and for the outer terminal start at $2b$. Include all needed discrete choices, as in [the prefix exchange](coarse-seams.md). Freeze any tag on which an observation depends. Stencils of the actual step are much smaller than the collars.

An $X$ plaquette whose projected vicinity has no such failure has chord at most $C\delta$. This follows by comparing its four links to the lift of $W$. A lifted plaquette is the identity or a bottom plaquette up to orientation and conjugation. Thus $C\delta<1/l^2$ for the repair size $l=\lceil C_{\ast}/\sqrt{t_i}\rceil$ on the tail. This fact holds for **all** values of the active log variables in their balls. It also holds while varying the small frozen arguments in contact with an active potential between the two copies. In particular every marked cell of [the repair construction](patch-repair.md#1-filling-a-marked-region) is close to a failed position. Its status and all its actual flag data are determined by the frozen variables. A single projected position accounts for at most $C(1+L_i+l)^4\le B^{1+o(1)}$ fine sites in this estimate, and for at most $C(1+L_i/l)^4$ marked cells by the tile geometry. Thus the group size in marked **cells** is at most $B^5$. Distinct groups have separation at least $B^{20}$ in the fine lattice. Use these same groups for both copies, allowing a group with no true flags in one copy.

By [repair (5)](patch-repair.md#3-relative-factorization) the complete gas can now be replaced with relative error at most $e^{-B^{10}}$ by a product of positive local factors. Each reads only frozen data at distance less than $B^{15}$ from its group. The almost-everywhere assertions hold also in the tree coordinates. For a fixed admissible grouping the exceptional null set can be chosen gauge invariant, since the density and the gas comparison are invariant. Haar splits into tree Haar and remaining Haar. There are finitely many groupings at fixed lattice size, and the swap preserves reference null sets.

In the rest of the exponent drop regular terms and curvature terms with cover greater than $B^{12}$, and truncate the transported square-root row kernels at true length $B^{12}$. The error in the whole exponent is at most $e^{-B^9}$ by the positive cover and path reserves, the bound $\log|\Lambda_i|=O_R(B)$ and the fixed hit conversions of [§7.4][rep]. Keep the row squares and their selectors in the truncated version. The selectors already have shorter radius by their logarithmic test. Every retained numerical and mask stencil has diameter below $B^{14}$ in bottom sites. In particular, on rows touching an active variable, all relevant plaquettes are small throughout the active domain. No retained hard rule changes there.

### Uniform convexity of the active integral

Use the resulting positive integrand only on the indicated patterns. The remaining factors with active arguments on one copy have negative log $\mathcal V$. On the active product of balls, for large $i$,

$$
       \nabla^2\mathcal V\ge B^{1-o(1)} I,\qquad
       \sup_e\sum_f |(\nabla^2\mathcal V)_{ef}|\le B^{1+o(1)} .     \tag{4}
$$

We give the estimates because a generic effective density need not have this property.

1. Keep the **direct** quadratic plaquette term, coefficient $\beta_i c_{d,i}$, and the actual centered bond-noise penalties, coefficient $\kappa\beta_i$. On the active domain all their relevant small-branch checks hold, including for rows with one frozen argument. In the local axial gauge of [joint blocks §§2–3](joint-blocks.md#3-coercivity-from-the-fine-curls-and-the-measured-discrepancies), the same linear curl and rooted discrepancy bound applies with $D=d$, $\delta\le d^{-80}$ on the tail. The lower bound from these terms is at least $c\beta_i\min(1,c_{d,i}) d^{-30}$ after adjustment of fixed constants. Equivalently, in joint (5) multiply the positive curl contribution by $c_{d,i}$ before absorbing the $O(\beta_i d^{16}\delta)$ errors. All negative errors are smaller because $d$ and $1/c_{d,i}$ are $B^{o(1)}$. The Haar log Jacobians on the active balls contribute nonnegative curvature.
2. On the remaining active rows a transported curvature entry has magnitude $O(t_i)$. A path matrix itself is unitary even on a long support. Its first two derivatives cost at most fixed powers of its true length in the sum of absolute slot coefficients, by the product rule and isometry. The Hessian of a kept row square has a nonnegative derivative square and a remainder with at least one undifferentiated small curvature. Sum the latter by the [absolute path moments of §§8–9][paths], giving block row sums at most $B^{1+o(1)}t_i$. The same bound holds for the cubic and quartic corrections since two derivatives leave at least one small curvature. The degree-two loop has no bare $\beta_i$ factor and costs $B^{o(1)}$. This argument does not require placing an entire long path in one small gauge chart.
3. For each regular coefficient use its normalized derivative bounds through order two on its good domain. Undoing the direction weights costs at most $C t_i^{-2}$ in any two slots, including the left-coordinate conversion from the relative log chart. The number of slots is at most a fixed polynomial in $r_i$ and its cover size. Convert the anchored sum to a row sum with the spare cover reserve. The result is at most $B^{o(1)} t_i^{-2} B^{-11/10}$. No operator bound on a logarithm of signed terms is taken. Their local factors from the previous step are already frozen.

The upper row bound follows from the same estimates including the positive squares. For terms involving both an active variable and a small frozen argument, the row and mixed bounds continue to hold along the interpolation, by the collar margins. This proves (4).

### Exchanging the inner terminal

Use each paired failure group and its collar as an indivisible frozen set. Group the frozen sets and the two terminals by distance at most $B^{32}$. On the stated size event no chain joins the terminals, since distinct failure groups are farther apart and each diameter with collar is $o(b)$. Exchange the frozen data connected to the inner terminal between the two copies. The paired pattern is preserved. In particular the same groups are available after exchange and each true short gas factor moves entirely with its group. The conditioned $W$ variables stay fixed. All terms without active arguments are unchanged in the product. The reciprocal common marginal density in the two-copy formula is also unchanged.

For the active integrals apply the [weighted Neumann calculation](coarse-seams.md#3-integrating-out-the-active-variables) with weight exponent $B^{-16}$. The range $B^{14}$ times the weight exponent tends to zero, so the perturbation of the Hessian is at most $B^{1+o(1)}O(B^{-4})$, absorbed by (4). The weighted covariance between the two boundary variations gains $\exp[-B^{-16}(B^{32}-O(B^{14}))]$. The total number of variables and the derivative losses are at most $\exp(C_R B)$. Integration on the interpolation square bounds the change in the log of the two active partition factors by $e^{-B^9}$. The gas and regular truncations cost at most a fixed multiple of the same relative error, including on the swapped configurations. The calculation compares the two products after integrating the active variables. No assumption on the probabilities of individual frozen configurations is needed.

Now $(F_1-F_2)(G_1-G_2)$ changes sign and its magnitude is bounded. Multiply by a unit-bounded function of the common observations and use the small probability of the excluded patterns. This proves (2). The proof applies to a whole pair of inner time bands with $A$ extended to include all their projected sites. Only the distance from the prescribed set and the finite volume entered the counting.

## 2. Iterating without a loss at every step

We separate two different errors. Localizing the *posterior mean* to a band costs the small error of (2). The error from discarding the finer variables uses the time continuity of the fine measurement. This separation avoids multiplying the second error by a factor at every step.

Allow the original two boundaries to move together a small physical distance $v\ge0$ farther out, in fine lattice multiples. Write $f(v)$ for the corresponding bounded matched predictor and

$$
      H_i(v)=\mathbb E[f(v)\mid U_i],\qquad
           H_n(v)=f(v).
$$

All shifts below fit inside a fixed margin on the period tails for a fixed $j$. For any $i$ we first construct $\phi_i(v)$ supported within $C S_i$ of the two indicated seams at level $i$ with

$$
      \|\phi_i(v)\|_\infty\le 2C_k,\qquad
      \|H_i(v)-\phi_i(v)\|_2\le C_k'\sum_{p>i}e^{-B_p^2/2}.          \tag{5}
$$

Start with $\phi_n=f$. In the step $i\to i-1$ let $A$ cover the support of $\phi_i$ and put $\phi_{i-1}=\mathbb E[\phi_i\mid\mathcal W]$ on the $2b_i$ enlargement of that set. Averaging the full conditional covariance in (2) with $F=\phi_i$, $G=\mathbb E[\phi_i\mid W]$ gives

$$
       \|\mathbb E[\phi_i\mid W]-\phi_{i-1}\|^2
                       \le C_k' e^{-B_i^2}.
$$

Indeed the mean conditional covariance is this squared norm by orthogonality. Projection to $W$ of $H_i-\phi_i$ is contractive, and the Markov property gives $\mathbb E[H_i\mid W]=H_{i-1}$. These prove (5). The physical support increases by at most $C b_i a_{i-1}$ at a step including the projection to the nearest root. Gauge-invariant versions of all conditional means exist by covariance. No uniformity of a pointwise conditional density ratio in the band data is used.

For the other error choose $v_i$ a sufficiently large fixed multiple of $\sigma_i$, rounded up to a fine multiple. Then the supports of $\phi_i(0)$ and $\phi_i(v_i)$ have projected separation at least $3b_i$. Indeed $S_i/\sigma_i$ stays bounded by the geometric schedule. The [fixed-period estimate](finite-period.md#5-moving-either-endpoint-by-a-small-distance) gives

$$
      \|H_i(0)-H_i(v_i)\|^2
            \le\|f(0)-f(v_i)\|^2\le C_{R,j,k}\sigma_i .
$$

Apply (2) now with **all** $W$ fixed, using the two localized $\phi_i$ and the elementary conditional variance inequality in [coarse seams §4](coarse-seams.md#4-exchanging-the-interior-and-applying-the-result). By (5) and contraction, this gives

$$
       \mathbb E\operatorname{Var}(H_i(0)\mid U_{i-1})
                          \le C_{R,j,k}\sigma_i .                 \tag{6}
$$

The discarded exponentials in (5) are smaller than every fixed power of the spacing at this stage. All constants in the continuity estimate refer to the **original** fixed matched input and the original physical period, uniformly over fine cutoffs and the small shifts.

Finally the differences $H_i(0)-H_{i-1}(0)$ are orthogonal over the joint law. Equivalently condition $f$ on all fields through level $i$ starting at the coarse end. By the Markov property the answer is $H_i(0)$, so these are the successive conditional-mean increments. Sum (6) and use (5) at $m$. This proves (1) with $f_m=\phi_m(0)$.

## 3. What can be tested at a fixed physical level?

Let $K_{n:m}$ be the original kernel product and $\iota$ the inclusion into the joint law. Write $P_m$ for conditioning on the indicated time bands of $U_m$. By (1),

$$
       \|f-K_{n:m} f_m\|_2
          \le C_{R,j,k}^{1/2}\sqrt{S_m},\qquad
       \|(1-P_m)\iota f\|_2
          \le C_{R,j,k}^{1/2}\sqrt{S_m}.                          \tag{7}
$$

Indeed the first follows by conditioning back on $U_n$. In particular the first estimate approximates the predictor by an ordinary pullback to the fine links, while the second controls its joint squared error. The approximation may depend on $n$. The functions on the fixed physical level are bounded by the same $2C_k$.

To apply this to the normalized literal measurement $g=\widehat G_j$, the limit order matters. We obtain

$$
 \limsup_R\limsup_{m\to\infty}\limsup_{n\to\infty}
                \|(1-P_m)\iota g\|_2=0                            \tag{8}
$$

at fixed $j$. At each fixed $R,k$ use (7) for sufficiently fine fixed $m$ and the $n$ tail. Remove $m$ at fixed $R$. The [bounded matching error](directional.md#the-nested-experiment) then costs at most $2\eta_k$ before normalization. Use the fixed-depth lower bound on the ordered tails and remove $k$ after period growth. We do not interchange the $m$ and $R$ limits. A finite list can use the union of its bands.

For the single normalized resolvent at each depth, (8) gives vanishing error for the conditional compression in [coarse seams](coarse-seams.md#consequence-for-the-loss-itself). In particular suppose at every sufficiently large fixed $m$ **all** bounded gauge-invariant pullbacks $K_{n:m}u$ with $\|u\|_\infty\le1$ have vanishing $H/(H+\lambda)$ quadratic form uniformly in $u$ as $n\to\infty$ at fixed $R$, where $H$ is the rate-one link generator and $\lambda=3\pi^2a_n^2/(8h^2)$. Then (7), contraction and the same normalization argument would imply $\rho_H=\rho_D=0$. No such conclusion follows from [the current growth bound](quadratic-pullback.md) because it still loses a factor in the logarithmic scale. A positive result must show movement of the approximants relevant to the normalized readings, or of the readings directly. No coarse Wilson dynamics is substituted in (7) or (8).

In fact pointwise convergence to zero on any sup-norm dense set of continuous invariant tests at each fixed $R,m$ suffices for this implication. At the final step $\phi_m$ is the conditional mean of a function bounded by $2C_k$ given only an output band. Integrate the unused bond noises first. Each derivative in a retained bond is a covariance with its center-noise log derivative, bounded by $C C_k B_{m+1}$ uniformly in $n$. Thus at fixed $R,j,k,m$ these functions are equicontinuous, including after padding by unused coordinates. The family has a finite sup-norm net at every tolerance by compactness, and both the Markov pullback and the square root of the tested multiplier are contractions in the needed norms. For a countable dense list take polynomials in real and imaginary link entries with rational coefficients and average over the vertex gauges. Uniform density follows from separation of points before averaging and contractivity of gauge averaging.

[slow]: https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=419
[rep]: https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=45
[paths]: https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=76
