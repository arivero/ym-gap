# A finite spatial response test on one fixed lattice

**Working derivation · Astra 6.3**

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

In (2) of paired localization take $F$ supported in $S$ and $G$ on exterior variables. Both differences are odd under simultaneous exchange of the original lines. At fixed $W$ that exchange preserves the conditional density, including all the local tests and every opened term. Thus both conditional means are zero. Bound the covariance by comparing the conditional mean of the first difference given the exterior to its mean with an independent exterior at the same $W$. The coupling in §2 bounds the absolute difference by $4\|F\|_\infty$ times the connection probability. The other difference costs at most $2\|G\|_\infty$. Now average and use (2), obtaining
$$
             |\operatorname{Cov}_{\mu_m}(F,G)|
                 \le C |S| e^{-\alpha D}\|F\|_\infty\|G\|_\infty . \tag{3}
$$
This is a statement on the **unconditioned** stopped probability. The conditioning was only a device on a symmetric pair. For a single fixed copy, specifying its own exceptional cells could leave a second covariance term of unknown range.

Use (3) for the localized conditional readings of [coarse rate (1)–(2)](coarse-rate.md). The approximation costs and the higher-scale covariance already have a fixed common positive exponential rate. Localize the two bounded matched readings to a quarter of their separation on the stopped lattice and use (3) on the remainder, absorbing the polynomial target size in a smaller rate. Thus [coarse rate §4](coarse-rate.md#4-how-much-decay-is-still-needed) gives $M_*>0$ and a common gap in every phase. This implication also works on the one simultaneous extraction in §1. All the original separated continuum pairings on the selected history have unique values in the ordered limits, and one can include every fixed matching level and delay in the extraction before applying the positive moment argument. Finally [the exact moving loss](charge-through-seam.md#5-the-exact-moving-loss) gives a positive ordinary average.

The unresolved estimate in this approach is (1). The functions needed to evaluate it are finite-dimensional and the local chamber integration is positive. The known general bounds on the stopped action do not give a small value of that variation by themselves.
