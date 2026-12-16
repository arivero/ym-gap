# Changing the measuring kernel by a weighted divergence

**Working calculation · Astra 6.3**

Here the probability on the original fine links, the literal stress tensor and the conditional predictors $G_j$ are unchanged. We construct auxiliary observations for the [tail clock criterion](tail-clock.md). Their higher-order responses can differ from those of the standard observations. The change is made **inside the Markov kernels** on the high part of the hierarchy. We do not change the fine coupling or use independent tuning for a second theory.

We give the unmarked argument in detail. It uses the real local expansions of [the November construction, §63][comparison], including its support and derivative estimates. The modified step is an additional calculation. Its conclusions are restricted to schedules with the stated simultaneous margins.

## 1. Choices, grades and the local map

Fix an even order $p\ge10$. Write $g_i=\beta_i^{-1/2}$ at the input of a step, $B_i=\widehat\beta_i$ for the original reference scale, $t_i=\varpi_i/\sqrt{B_i}$, $M_i=\lceil(\log B_i)^2\rceil$ and $z_i=1+\log\log B_i$. In a local identity chart count a log-link field as one power of $g_i$. Thus $g_i^{-2}$ times a quadratic has grade zero. Use the same linear data and formal trajectory through the fixed order, including their covariant completions in [§§59, 63.2–63.4][supply]. All charges in the step use the construction metric $-\operatorname{tr}/3$. We take constants for the degrees, the finite color spaces and the support reserves before choosing $L_i$, and delay the stage after $L_i$ for every new fixed $L_i$ constant below, as in [§§16.1, 52 and 63][slow]. The following size conditions suffice.

* Fixed-order path and analytic coefficient costs and reciprocal widths needed below can be taken polynomial in $z_i$. Products with fixed powers of $M_i,\varpi_i$ cost $B_i^{o(1)}$. Fixed polynomial losses multiplying $\exp(-c_L M_i)$ or the reserved seed exponential still leave errors smaller than any fixed inverse power of $B_i$. Here and below $c_L$ is a fixed-stage positive number and its reciprocal is included in the delay.
* Extra stencils of any **fixed** radius after $J_i,L_i$ have been chosen must fit inside $M_i/10^6$ on the tail. For the exponentially decreasing infinite path lists cut individual paths at $c_{\ast}M_i$ in fine units, with $c_{\ast}>0$ sufficiently small for the finite compositions through order $p$. Keep complete cover labels and all paths on the torus. Include the finite derivative orders for the adjoint, Taylor coefficients, masks and one marked tensor, and the extra support exponents of [the flag calculation](flag-chains.md). Allow only the finite number of smaller strip widths needed for these uses.
* After stripping the explicit coupling powers, take the complete analytic stencils on the complex chart of (11.8) with radius $c_L(1+M_i+\Upsilon_i)^{-C}$ through the fixed orders, for the current loop cap $\Upsilon_i$. This follows for the [finite skew construction](transverse-change.md) by the absolute path moments, polynomial inverses and analytic frame estimates on the smaller chart. Every derivative and finite composition only increases the fixed power. The steps below use no change of the preassigned free kernels when varying the inverse coupling. The leading wave estimates with constants fixed **before** $L_i$ will be specified separately. A polynomial in $z_i$ is sufficient for the higher-order errors here. It cannot replace those sharper leading estimates.

Suppress the scale index. On the cover take the analytic vacuum action $S^{[p]}$ at this level, expressed in the current $g$ with the base, classical, loop and higher packets through grade $p$. Ignore constants. For the operation below use the **unmasked** gauge-invariant packet expressions, truncating complete paths as above. Write $S_{\rm cl}$ for its classical action, the coefficient of $g^{-2}$. The finite Lie polynomials are in transported curvature coordinates, not arbitrary truncations in link logarithms.

Let $\Xi$ be a real analytic two-form on the link products near the flat configuration, in left coordinates identified with an antisymmetric array. Require full gauge covariance, signed-coordinate covariance including reversal of links and periodicity under translations by blocks. Its constant at the flat field is zero. Assume its local chart jets and their absolute path sums through all fixed orders used have fixed-stage bounds as above. It can use the prescribed kernels at this step. No variation of the field arguments inside a hard predicate enters it. The finite construction can use truncations agreeing to any chosen fixed order in coupling with the desired cover calculations. In particular any omitted tails used as negligible errors must have the exponential estimates above.

Use the intrinsic Haar codifferential to set

$$
          V=g^2 d_{S^{[p]}}^{\ast}\Xi,\qquad
          d_{S}^{\ast}=e^S d_{\rm Haar}^{\ast}e^{-S}.
$$

Choose either overall sign by changing $\Xi$. The vector has grade at least two. The classical contribution is a product of the linear-or-higher differential of $S_{\rm cl}$ and the zero-constant two-form. The divergence has the factor $g^2$, and its value at identity vanishes by simultaneous conjugation. Keep its linear term times $g^2$ in differentiated responses. This term can contribute at grade two of a derivative.

For a real group-valued argument let $\mathcal T$ be the following local approximation to the time-one flow of $V$. At each link take the Taylor polynomial through at least order $p+2$ in the flow time of
$\log((\Phi_s U)_e U_e^{-1})$ at $s=0$, evaluate it at one, exponentiate and multiply on the left. Only the finite derivatives of the vector field at the indicated $U$ are used. This is a genuine group element. Each application of $V$ times differentiation increases grade by at least one, so this gives the flow to more than the required order. Positions in every iterated derivative belong to a finite composition of the indicated path stencils. The logarithm prescription transforms correctly also under reversal, by conjugation of the negated increment by $U_e^{-1}$.

At each positive output bond, let $\chi_b$ be a smooth product of radial plaquette cutoffs on a box containing every required stencil for that bond. Use one up to $4t$ and zero from $6t$, with $t=t_i$. Use the actual predictor rules and shared choices of [§7.1][original]. On the support of the new cutoff the frame and bond predictors involved are deterministic on the minimizing branch. In fact in a local axial gauge all the required fields are $O(C_L M_i^C t)$ from identity. The change of each fine link is at most $g^{2-o(1)}$ there and keeps the needed predictors inside their charts. Set

$$
   Q_b^\sharp(U)=
     \exp\left[\chi_b\log\big(Q_b(\mathcal T U)\thinspace Q_b(U)^{-1}\big)\right] Q_b(U)
                                                                  \tag{1}
$$

where the correction is defined to be zero off the cutoff support. Take the inverse on reversal and symmetric stencil tests. Apply the **same normalized product noise** at the shifted centers. This is a positive, unit-mass step. On the plateau it uses the one common transformed field. Outside, every original random choice is still shared, and there is no applied change of variables on the original Wilson measure.

## 2. Why the unmarked formal step agrees

On the compact link products the differential identity

$$
                 d_S^{\ast} V=g^2(d_S^{\ast})^2\Xi=0                         \tag{2}
$$

is local wherever the formula is smooth. Thus the exact flow preserves the weighted volume form to every formal order at the flat field. This holds also on the actual tree slice. To see it use coordinates consisting of the non-tree fields and the gauge variables equal to one on the coarse roots. Haar is the product of those two Haar factors, and $S$ depends only on the slice fields. The vector descends by equivariance. At fixed slice its vertical component is invariant under the translating group on the gauge fibre, so has zero Haar divergence. The remaining equation is precisely weighted divergence zero for the induced slice density, including the exponential-coordinate Haar factors.

It follows that in the **unmasked formal conditional integral at fixed output** one can replace $Q(U)$ by $Q(\mathcal T U)$ without changing the unmarked output through the specified order. One proof differentiates the flow parameter. The derivative of the transformed test is its Lie derivative along $V$ since the flow commutes with its generator. Its weighted integral is zero by (2). In the formal calculation this is Gaussian integration by parts on the tree slice. At fixed output log $O(g)$ the joint quadratic is positive on the integrated variables. Expanding the identity through fixed grade leaves integrals of polynomial derivatives against that Gaussian, with every term of the relative Haar determinant retained. No use is made of an unconditioned massless Gaussian normalizer. The finite Taylor approximation changes none of these coefficients, since the variation of the noise exponent can lose at most one grade from a perturbation of its center. The argument works before averaging the tree tags on every finite period, then in the period-limit kernels by the same exponential contractions as the unmarked calculation.

Here the action in (2) must contain all the intended vacuum terms to the working order. Replacing it by a bare action at a lower level could change the calculated coefficients. Neither (2) nor its formal consequence is a statement that the two **actual** output laws agree.

## 3. Controlling the change on the real sectors

For this check use the **original** decomposition from [§§10–12][sectors], including its noise seeds, selected precision, windows and actual reference likelihoods. Multiply by the exact likelihood ratio of the two product noises. On the indicated branch, before the sign of the log is chosen, an extra term is

$$
  R_b=\kappa g^{-2}
      \{s(Y_b Q_b(U)^{-1})-s(Y_b Q_b^\sharp(U)^{-1})\}.
$$

It is evaluated in the original group variables $U,Y$ and vanishes off the smooth support of the change. The normalizing one-link integral is unchanged. For $n_b=r(Y_b Q_b^{-1})$, Taylor's formula for the squared chord gives

$$
                   |R_b|\le g^{-o(1)}(n_b+g^{2-o(1)}).            \tag{3}
$$

Every fixed number of normalized derivatives of the center displacement costs $g^{2-o(1)}$ on its support. In a local gauge the paths are in the analytic chart. The cutoff derivatives lose powers of $t$ only against directions of size $t$ times the stipulated position powers, and derivatives of a squared chord at the switch gain one power of its chord. The corresponding bounds hold for $Y$ derivatives of the likelihood, with a derivative hitting the mismatch paying a normalized direction. On arbitrary fields in an integrated sector one uses the held-variable rule for all hard arguments.

The [component bounds for the added labels](component-weights.md) give the support lists, the derivative and tag rules, the two hit estimates and the marker radii used in this argument. Here are the changes for the vacuum.

1. Within the compulsory seed neighborhoods put all the new log terms in the **unscaled required product**, keeping their full halos and queries. The supplies in [Lemma 10.3, especially (10.14) and its absorption][seed] leave a fixed fraction of $\sum_{b\in S_n}\beta n_b^2$ for the noise seeds, besides the seed count after reducing the constants. Indeed the large inputs use only the stated fractions of $n_b^2$, and a listed noise seed has $n_b\ge W_0 t$. By (3) the relative cost on those seeds is $g^{1-o(1)}$. Every other such bond has $n_b\le2W_0 t$ and costs $g^{1-o(1)}$ absolutely. There are at most $C_L(1+M_i)^C$ of these per seed. Hold all possible hard $U$ arguments in the set of (12.6) with the full chart protections. The same slack pays fixed derivative powers. Thus the [required product bound (11.5)][required] survives, with smaller positive constants. Choose the stencil truncations small enough that the factors added at the $200r$ anchors stay in the $300r$ protected neighborhood, in the notation of §11.
2. Elsewhere the extra cutoff equals one on the intact sector, including on all needed fine plaquettes. Keep a single protected exponent per added likelihood with its grades inside, with the full numerical hull within the $20r$ margin. Use the analytic formula with the same outer guard as for the other short exponents **before** expanding defaults. Retain the complete supports. On these profiles the relative logs, $Y$ and the fine links in the common axial frame are within $C_L(1+M_i)^C t$ of the identity. The likelihood exponent starts at grade one, since the center displacement starts at grade two and the squared distance has zero linear term. Its value, fixed normalized derivatives and absolute hit after the support and position counts are $g^{1-o(1)}$. The original zero-support extensions are used only where their guards guarantee agreement. We do not Taylor expand a moving cutoff in the field.
3. No new quadratic precision enters the integrated Gaussian. The first tree and the repeated-occurrence logarithm of [§12.2][trees] use the same summable weights, with an additional short grade-one entry and a reduced seed reserve. There is only a fixed number of new entries per bond. All marker calculations retain these entries in the vacuum part. In particular the isolated smooth term (21.15) still uses precisely the same leading Gaussian. An extra occurrence with a marker pays the extra small vacuum weight, as in the proof of (21.14).
4. For the low-grade agreement use [Lemma 63.1, pp. 519–529][comparison] with the new short entries. Give the analytic terms their grades before the exponential is expanded. The same finite Taylor bound and the same two positive trees on the grade disk apply. Required components remain unscaled inside, using the reserved exponential as on p. 523. The short Taylor coefficients are connected Gaussian and tag cumulants with the new entries. They have the same finite-arity support, derivative and one-tag sums, charging every position in the finite Taylor formula of (1). For paths in an analytic packet use their exponential moments. For an additional stencil fixed after $L$, its count and finite Fourier cost are fixed-stage costs. The cut and ideal comparison on pp. 524–527 uses the **same** new short entries on both sides. A discrepancy still has an original window or path error, or one of the tails from the cuts defining the new drift. Finite products of these estimates cost only $B_i^{o(1)}$. Thus, to the required grade, the resulting potential jets are the ones in §2. The signed path and mask re-expression, including failed-mask partners, applies to the actual differences after this equality of the lifted jets. It is not necessary to bound the absolute values of the new lower-order terms by their final small sum before the local cancellations.

Consequently the unmarked formal output packets are unchanged through order $p$. The unknown old regular error has exactly the same leading contraction as in (63.1). Terms involving both that error and an extra likelihood vertex pay the extra small factor by the non-isolated estimate of §13. The small-support linear term in that section uses no added vertex. The resulting affine-null remainder and the forced terms satisfy the same inequalities after the indicated fixed increases of constants. These are uses of the detailed absolute estimates of the construction. Equality of formal series without the real-sector bounds would not suffice.

## 4. Following the real trajectory

At every modified step take the **extracted** kinetic coefficient as the input for the next step. Use the actual reset, keeping the scalar and every forced correction. Start at the original $\beta_{n,R}$. The [iteration in §63.4][iterate] now applies down to the stop without a second calibration. More explicitly the non-prescribed regular error of grade past $p$ satisfies the contraction

$$
       \|e_{i-1}\|\le L_i^{-\gamma}\|e_i\|
                             + C_\eta g_i^{p+1-\eta}
$$

for a fixed $\gamma>0$ with arbitrary small slack in grade, by the extraction and $(t')^{-2}$ loss in that argument. The same estimates hold on the original trajectory with the negligible calibration there. Each kinetic reset differs from the common finite-order formula at its own incoming coupling by $O(g_i^{p-1-o(1)})$ in inverse-coupling units. In this formula the free history is fixed. The grade-two coefficient is independent of the current coupling and the next possible kinetic increment has an extra $g_i^2$ by the even grades in [the formal recursion (59.7)][formal]. The derivative of the inverse-coupling update is consequently $1+O(B_i^{-2+o(1)})$, uniformly on the comparison band. Each remaining differentiated term has this or smaller order by the fixed-order packet bounds.

Thus on the high suffix starting at the same top value,

$$
             |\beta_i^\sharp-\beta_i|\le C B_i^{-(p-3)/2+o(1)} .
$$

Sum the error from above, using the bounded product of the derivatives and $B_{i+1}-B_i\ge b_0\log3$. The original values are $(1+o(1))B_i$ uniformly. As in the [two-cube comparison](finite-period.md#4-stopping-before-the-two-calibrations-can-separate), this estimate at a possible first exiting step excludes the exit above a sufficiently high fixed level. The auxiliary chain need only be used there. One can switch to the unmodified kernels below a moving stop for the remaining high steps through a fixed level. Both choices have the same formal unmarked step for this argument. No TV comparison of the entire extensive marginals follows from a small change of their couplings.

## 5. Retaining the prediction and handling the flags

The modified prediction has the same leading flat derivative. Its extra unscaled first derivative costs $O(g^{1-o(1)})$ and its second derivative costs $g^{-o(1)}$, also across the $4t$ to $6t$ switch since the two inverse thresholds there multiply a $g^{2-o(1)}$ displacement. In the [two-copy argument](iterated-seams.md), add the likelihood (3) on the rows where the old noise was used. For a row meeting an active variable the whole new stencil is inside the good collar, and $n_b=O(B_i^{o(1)}t_i)$ also along the small frozen interpolations. In this chart the extra Hessian row cost is $B_i^{1/2+o(1)}$, smaller than the $B_i^{1-o(1)}$ coercivity. All new required smooth stencils are covered by the same collars. The positivity bound (2) of [patch repair](patch-repair.md#2-a-lower-bound-for-one-isolated-cluster) is unchanged because the last noise is still a translated product. The output law is gauge and signed-coordinate covariant, including at the copy seams.

For the larger stencils one adjustment to (3) of the iterated proof matters. Take a coarser divisor $a_l$ with $a_l/a_i\ge C M_i^2$, using the first crossing of that length or a larger fixed polynomial in $M_i$ if needed. The cumulative dependence radius from level $i$ to the fine field is at most $C M_i a_i$ after the stated delays, by summing the shrinking physical patch sizes. The ratio $a_l/a_i$ is $\varpi_i^{o(1)}$ by the schedule. The copies fit with disjoint choices and the tiling preserves the roots. In the chessboard estimate replace the $L_i^4$ terminal price and residue count by $(a_l/a_i)^4$. Both are harmless compared with the $\varpi_i^{2-o(1)}$ suppression. Choose the local chart threshold in the exchange proof to be $t_i$ divided by a sufficiently large fixed power of the enlarged stencil sizes. Those sizes are $\varpi_i^{o(1)}$. The analytic smallness implications and the lower probability exponent used there survive this change.

The [flag-chain transfer](flag-chains.md) uses the same $O(1)$ cover allowances, with test tubes of radius $O(M_i)$ instead of the smaller original geometry. A previous selected site still projects within $O(M_i)$ of the next. The extra analytic likelihood vertices are vacuum vertices and retain all the single-insertion bounds by §3. Hence the observation and exceptional-event requirements at the [moving stop](tail-clock.md) still hold. The remaining requirement concerns the **derivative matrices**, which can change even when the unmarked perturbative calculation agrees.

[comparison]: https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=519
[supply]: https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=516
[slow]: https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=419
[original]: https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=37
[sectors]: https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=115
[seed]: https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=118
[required]: https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=139
[trees]: https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=159
[iterate]: https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=529
[formal]: https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=486
