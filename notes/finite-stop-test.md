# A finite spatial response test on one fixed lattice

**Working derivation · Astra 6.3**

**Simplification.** [The single-field version in §5](#5-one-positive-density-with-isolated-marks-integrated) uses only one positive density on a finite patch and integrates isolated large plaquettes. The full record in §§1–4 explains the mechanism.

Here the number of links in the proposed integral test stays **fixed** even as the fine cutoff is removed. One tests the response of the central cell after integrating its neighbors. The model in that integral includes the interactions induced by the finer Wilson fields. The [localization of a pair](paired-localization.md) supplies the law and controls the terms omitted in this finite test. This is a sufficient criterion. Its numerical inequality on the actual local functions remains open.

The earlier [Wilson box comparison](box-transmission.md) has simple nearest-plaquette weights but needs estimates at every fine spacing. The change here is to use compact sets at one physical spacing for both the integral and all boundary arguments. We state explicitly which coefficient functions of the Wilson history are needed.

## 1. Data of the integral

Choose $m$ and the macro length $L$ in the order of [paired localization §§5–6](paired-localization.md#5-a-positive-expansion-of-the-remaining-terms). The separation price in (9) there must have the reserve specified in §3 below. Write $d_0$ for (7) there and choose $L$ large enough for the collars. One macro cell has side $L a_m$ in physical units. Use the actual positive stop law of $X,X'$ independent, conditioned first on the union of marked small cells and then on the openings in (8) there. Call this combined record $W$ and the pair variable $Z=(X,X')$.

Use a center cell $i$ and its 80 neighbors, with all four link directions assigned by initial site. Call this box $D_i$. Call the center ordinary if the whole box with a collar of at least two macro cells misses every exceptional ball, including a fixed enlargement for all changed supports. At such a center, keep the following conditional weight on the box, with the outside and any subset $M$ of the neighboring cell pairs fixed.

1. Impose the given local record of marked and unmarked small cells on the two fields. On an unmarked cell both satisfy the chord test. On a marked cell at least one fails it. Retain every predicate meeting a variable in the integral.
2. On each line include the exponential of the sum of the **short** terms of the unmarked log weight $V$ evaluated on the fully repaired field and averaged over the repair choices as in [paired localization (4)](paired-localization.md#3-telescope-the-real-log-density). The average is of the log terms. Use all terms of original diameter at most $d_0$ whose enlarged dependencies meet the free variables.
3. On each line add to the exponent the local restoration coefficients $a_C^{[d_0]}$ of [§4 there](paired-localization.md#4-a-finite-local-formula-for-the-first-term-of-5) at all relevant roots. These use the actual values of $P_{d_0}$ in (6) there, and the indicated local order and repair rule.

These are precisely the factors in the conditional density involving the free coordinates. Closed correction factors are constants at fixed $W$. Every open factor and every large-group term is away from this box. The remaining factors have diameter less than a macro side after including their repair reads. For sets meeting $D_i$ all needed inputs are available in the box plus a fixed collar. For example take index radius four about the center and keep all small cells meeting it. Use the true local pattern and the group order on this patch. One may maximize over all patterns in which the groups relevant to the calculation fit in their stated neighborhoods. A pattern incompatible with any actual pair has no role.

Write $q$ for an upper bound on the following total variation distance. For a common pattern, a common choice of $M$ and common values on those pins, integrate all other neighbors in $D_i$ and normalize the central density. Vary the exterior values in the collar, keeping the local record the same. Take the largest distance between two such central distributions, only where both normalizations are positive. Take the supremum also over the allowed masks, pin values, local patterns and tiling offsets. This tests the **pair** of center fields as one variable. For a density ratio test a uniform log cross ratio $D$ between central values and exterior values gives $q\le\tanh(D/4)$ on common support by [box variance §2](box-variance.md#a-sufficient-bound-from-an-unnormalized-integral). Total variation itself allows different supports.

The finite input functions besides the prescriptions are the short unmarked log terms on clear configurations, summed by their finite anchored supports, and the function (6) of paired localization. One may use their uniform limits on **one simultaneous ordered extraction** of this history. For each fixed $m,L$ they have these extractions by [the compactness argument there](paired-localization.md#4-a-finite-local-formula-for-the-first-term-of-5). The number of terms after summing by support, admissible masks, sites, relative tiling positions and variable arguments is finite. Uniform convergence of the log functions gives a uniform perturbation tending to zero in the exponent on this fixed box. Indeed at each possible group the two log evaluations and the repair average cost at most twice the uniform error. The predicates are fixed tests, independent of the functions being approximated. After normalization a log error $\epsilon$ changes a density by a ratio in $[e^{-2\epsilon},e^{2\epsilon}]$ on its support, regardless of how small the normalizing integral is. Thus a test with strict slack on those functions applies on the extracting tails. This does not supply their values or certify a rate of convergence to them.

## 2. Coupling at a fixed record

Put an edge between different neighboring macro cells in maximum distance. Join touching exceptional balls with a fixed collar and add all edges between cells of each connected exceptional region. By [paired localization §6](paired-localization.md#6-the-spatial-price-of-the-exceptions), each conditional factor at $W$ is supported on a clique of this graph. All statements below use conditional laws for almost every observed value. Hard local constraints are allowed.

In this graph compare the conditional laws from two exteriors of a large region $\Omega$. The two samples being coupled are now two possible values of the **pair variable** $Z$ at the same $W$. Designate the outside as disagreeing. Use the [exploration from box transmission §2](box-transmission.md#2-coupling-with-a-single-stationary-sample), now measuring distance in the enlarged graph. As long as an unexposed path connects the target to a disagreement and it is not already within distance one, expose an unexamined vertex at distance two from the disagreements. If there are several targets use a path to any connected one. One can complete disconnected components identically by conditional factorization. The argument is finite and only tests fixed exterior data for which the conditional laws exist.

At an ordinary center the observed neighbors are common. The next central laws are mixtures of the conditional laws in §1 over possible unobserved exterior data. Convexity bounds their distance by $q$. Use a maximal coupling with a fresh independent uniform number at that site, so disagreement requires this number to be at most $q$. For instance first choose between the common density and the two normalized remainders with their exact masses. Elsewhere allow disagreement with probability one. Conditional on $W$ these uniforms may be given independently in advance, without being read during site selection. Adaptive exposure preserves the two prescribed laws by the same conditional expectation argument used for (4) of the box comparison.

If the procedure cannot couple the targets, some target is linked to the exterior by disagreements at graph steps of length at most two, allowing the initial contact at distance one. In the original macro grid this implies a connection by steps of maximum length at most two using the following objects:

* distinct ordinary cells with uniform number at most $q$,
* the exceptional balls with a fixed enlargement, allowing free travel across each such ball.

To check the implication, replace a graph edge within a clique by travel through its connected exceptional region. An ordinary edge at the end of a two-edge step that uses such a clique fits a fixed extra collar. Every nonordinary failed exposure already lies in the enlarged exceptional set. Only an initial and final bounded gap to the targets and exterior need be paid. No independence of exceptional balls has been invoked.

## 3. Paying for the connection

Here is a quantitative sufficient choice. Pick $q_0<1/624$ and $\alpha>0$ with $624 q_0 e^{2\alpha}<1$. In (9) of paired localization take $K_0$ sufficiently large in terms of this slack, before fixing $m,L$. If

$$
                     \boxed{\quad q<q_0\quad}                     \tag{1}
$$

in §1, the connection probability averaged over the original pair and choices is at most

$$
                       C |S| e^{-\alpha D} ,                      \tag{2}
$$

where $S$ denotes the target cells and $D$ their minimum macro-grid distance from the exterior. One may decrease $\alpha$ to absorb a fixed change of metric for irregular tiles outside the test region. We use regular local tiles through the full test distance.

For the proof select disjoint original exceptional balls greedily in decreasing radius. Their triples, up to a fixed enlargement, cover all the earlier balls. Treat the enlarged selected balls and the ordinary failed sites as objects and take a simple path of objects visiting this covering, starting near a target and ending near the exterior. An ordinary object has one position and a ball of radius $R$ permits travel through at most $C_1 R$ in the original metric. For a step between ordinary sites there are at most $5^4-1=624$ choices. For a step between balls of radii $R,R'$ there are at most $C_2 R^4 (R')^4$ locations of the second, by polynomial volume growth. With just one ball incident, only its fourth power is required. The same count holds for the first object from a fixed target, allowing a fixed factor. Hence all steps involving balls can be charged by $C_3 R^8$ per ball. A list of $n$ ordinary objects and balls of radii $R_\nu$ has spanning distance at most

$$
                        2n+C_4\sum_\nu R_\nu+C_4 .
$$

For each prescribed path the ordinary uniforms cost $q_0^n$ on the tails conditioned on $W$. The original selected balls are disjoint, so (9) there gives the further factor $e^{-K_0\sum R_\nu}$. Do not condition that probability estimate on having found a path.

Multiply by $e^{\alpha D}$ and use the distance bound. Summing over the ordered objects is then bounded by a constant per starting cell times the geometric sum with ratio

$$
              624 q_0 e^{2\alpha}
                       +\sum_{R\ge1} C_3 R^8 e^{-(K_0-C_4\alpha)R}.
$$

The second term can be made smaller than the fixed remaining slack. This proves (2). In particular only the numerical counting margin has to be chosen before the high-stop delays. The test can use any sufficiently large **fixed** $L$ satisfying (7) of paired localization. The proof does not require the macro cells to be free of marks.

## 4. No covariance of exterior means

In (2) of paired localization take $F$ supported in $S$ and $G$ on exterior variables. Both differences are odd under simultaneous exchange of the original lines. At fixed $W$ that exchange preserves the conditional density, including all the local tests and every opened term. Thus both conditional means are zero. Bound the covariance by comparing the conditional mean of the first difference given the exterior to its mean with an independent exterior at the same $W$. The coupling in §2 bounds the absolute difference by $4\|F\|_ \infty$ times the connection probability. The other difference costs at most $2\|G\|_ \infty$. Now average and use (2), obtaining

$$
             |\operatorname{Cov}_{\mu_m}(F,G)|
                 \le C |S| e^{-\alpha D}\|F\|_\infty\|G\|_\infty . \tag{3}
$$

This is a statement on the **unconditioned** stopped probability. The conditioning was only a device on a symmetric pair. For a single fixed copy, specifying its own exceptional cells could leave a second covariance term of unknown range.

Use (3) for the localized conditional readings of [coarse rate (1)–(2)](coarse-rate.md). The approximation costs and the higher-scale covariance already have a fixed common positive exponential rate. Localize the two bounded matched readings to a quarter of their separation on the stopped lattice and use (3) on the remainder, absorbing the polynomial target size in a smaller rate. Thus [coarse rate §4](coarse-rate.md#4-how-much-decay-is-still-needed) gives $M_{\ast}>0$ and a common gap in every phase. This implication also works on the one simultaneous extraction in §1. All the original separated continuum pairings on the selected history have unique values in the ordered limits, and one can include every fixed matching level and delay in the extraction before applying the positive moment argument. Finally [the exact moving loss](charge-through-seam.md#5-the-exact-moving-loss) gives a positive ordinary average.

The unresolved estimate in this approach is (1). The functions needed to evaluate it are finite-dimensional and the local chamber integration is positive. The known general bounds on the stopped action do not give a small value of that variation by themselves.

## 5. One positive density with isolated marks integrated

Using [the shorter record](paired-localization.md#7-recording-only-dense-collections), we can replace the three data lists of §1 by a **single function on a finite product of groups** and local plaquette counts. In the region tested there is no prescribed list of individual marks. Take $m$ sufficiently high, then $L$ sufficiently large as in that calculation and enlarge the fixed collars of the exceptional balls to include the patches below. Choose these constants with the slack in (1) reserved.

Use the actual density at the fixed stop to define

$$
      P_{8L}(U)=\log p(U\text{ in the patch of radius }8L,
                                1\text{ elsewhere})-\log p(1).
$$

Allow a one-link rounding collar. This is a finite-dimensional function with uniform subsequential limits by [paired localization §4](paired-localization.md#4-a-finite-local-formula-for-the-first-term-of-5). Use one such simultaneous limit on the original sequence. In fact the finite-cutoff input is the difference of two logs of ordinary positive averages of products of the final translated noise densities. In (6) of that calculation the subtraction of the scalar is exact.

Here is the integral test on **one field**. For cell $i$, pin any chosen neighbors $M$ in the 81-cell box $D_i$. Supply the other fixed fields $w$ in the patch. Integrate with density

$$
                   e^{P_{8L}(U)}
                      \prod_{z\ {\rm tested}}\mathbf1_{D_z(U)=0}
                                                                    \tag{4}
$$

relative to product Haar on the free links of $D_i$, then normalize the marginal of the central cell. Here $D_z(U)$ denotes the **dense-collection indicator** of paired localization §7 on the single field, with large-cell index $z$, distinct from the notation $D_i$ for the integration box. Test all such counts whose read sets meet the box, with their full stencils. The range is below $d_0$. The observed arguments include the pinned values. All isolated marks allowed by the counts are integrated in (4).

Take the maximal total variation between these central distributions as $w$ varies with the pins fixed, then over masks, feasible pins and local tiling offsets, using positive normalizers. It suffices that this one-field number be **strictly below $1/624$**, with the slack and order of choices as in (1). It is enough also to take only the completed exteriors described below. An unrestricted maximum provides a stronger sufficient test. There are finitely many link variables at fixed $m,L$. The function $P_{8L}$ still has to be obtained and the inequality verified.

### Comparison with the ordinary conditional density

We detail the two errors in using (4), first at finite cutoff. Fix a regular center, the exterior and the pins in the joint calculation. Consider two admissible interior values $u,v$ on one line. The record in §7 is unchanged since all the local tests in (4) are negative. Only the one-line factors involving the free coordinates remain, since every opened correction or exceptional factor is away from this box. The log ratio of those leading terms differs from the true $\log p(X^u)-\log p(X^v)$ by at most

$$
                         \eta_L=C_m(1+L)^4 e^{-c d_0/b}.          \tag{5}
$$

In this expression $b=\lceil B^{12}\rceil$ is the native large-cell scale of paired localization. To see the bound, restore each small log correction of the exact one-line formula, prior to the choice (8) there. A projection difference at scale $d$ that can read the box has its root within $C d$ of it, so there are at most $C(1+L+d)^4$ candidates at each dyadic scale. The bound at that scale is $C_m e^{-c d/b}$, starting at $d_0$ up to fixed factors. The large leading terms and the short bulk terms with exceptional repair dependencies do not meet the box. In a long bulk term a repair reaching this box must come from a group of diameter below $d_0$ or the center would be exceptional. Thus the original support of any such term reaches the $O(d_0)$ collar, and its own per-hit tail bound gives the same estimate. Sum these bounds, reducing $c$ once. A correction absent in the conditional weight is a constant there, so it is precisely the original log correction that must be charged for this comparison.

Next use an exterior completion to put the entire comparison on the finite patch. In maximum distance from the center of the test cell retain the given links through radius $3L$ and set all links beyond $7L$ to identity. A completion independent of the free arguments can be made as follows. Keep the unmarked small cells through radius $4L$ in the one-line marking convention, with identity prescribed beyond radius $6L$. Use the filling rule of [paired localization §4](paired-localization.md#4-a-finite-local-formula-for-the-first-term-of-5) in between and on the remaining marked cells. Restore the original values in all groups reaching the radius $3L$ patch. Groups reaching that patch are small and surrounded by the retained cells before radius $4L$, because a large group would have an exceptional ball there. Restoring those groups preserves their neighbors. Equivalently, perform the filling only on components that reach the outer annulus and on the unretained groups there. All these components and their prescribed boundary values lie away from the integration box, which fits within radius $2L$. Thus the added values can be held fixed as $u,v$ vary. For a common exterior, marks and groups near the completion collar are fixed. The remaining links in the inner region, including all free ones, are unchanged. Outside the retained data the new plaquette chords are below $1/(4\ell^2)$, with $\ell$ the baseline small length. Only strict completion bounds on the **baseline** scale are needed beyond the tested region.

Compare the four assignments before and after this completion at $u$ and $v$. The changes in the two slots are separated by at least $L$ up to a fixed factor. For the first slot use all free links of the test box. At every such starting position the sparsity conclusion of [paired localization (10)](paired-localization.md#7-recording-only-dense-collections) holds since there is no exceptional ball there. For both original assignments every connected set of large cells of size at least $cL/b$ from the box has the required marking bound. Baseline marks of the two completed assignments are contained in the old lists with the fixed enlargement. Hence [the mixed log estimate](stopped-interaction.md#3-exchanging-two-large-sets-of-links) bounds the difference in the two log ratios by

$$
                          C_m(1+L)^4 e^{-c L/b}.
$$

The strict slack off the allowed marked cells permits the comparison at identity links by continuity. The completed ratio uses precisely $P_{8L}$. This argument works for almost every compatible data set, which suffices for the coupling. The test can include every such filling of each admissible exterior, with the additional inequalities or full maximization specified above.

Choose (7) of paired localization and the size threshold for $L$ so both errors fit the reserved slack. An oscillation $\eta$ between two log weights bounds the total variation of the normalized densities by $e^\eta-1$. Uniform limits of $P_{8L}$ with the mask fixed have the same continuity property as in §1. Thus the one-line local condition transfers to the actual ordinary region with an arbitrarily small preset loss in the threshold.

### Why there is no factor two in the threshold

Use two layers of the macro grid, with one vertex per **individual** cell of each field. In the ordinary region each indicator of nonoccurrence in §7 of paired localization is a product of the two one-line indicators. The short unmarked and local restoration terms use their own field only. Join neighbors in the same layer, and use both layers in every exceptional clique. A factor touching two lines belongs to such a clique. In the coupling proof apply the one-field bound from (4) at ordinary vertices. An ordinary step still has 624 possible positions and cannot change layer. Steps entering or leaving a ball may now choose a layer, which costs a fixed factor per ball, covered in $C_3$ of §3. Start with both copies of every target. The aggregate record and openings remain symmetric under global exchange, so §4 still proves the decay of the unconditioned covariance. This verifies the stated single-field threshold with the reserved margins.
