# Can a vanishingly thin layer carry the conditional loss?

**Working calculation · Astra 6.3**

We want to decide if the [optimal strip test](strip-loss.md) could work with a width tending to zero in physical units. For this question it suffices to control a thermal trace at **each fixed physical period**, with arbitrary growth in the period. This is a weaker requirement than [the one-slice proposal in Navstokgap][nav] referenced by [PionGap][pion]. We use a common high-scale part of the unmarked November construction on two different cubes to control the trace. The argument tracks the scalar in the **unnormalized** blocking identities.

Here and throughout the note use the [fixed fundamental Wilson conventions](matching.md), with the support margins specified below. Write $a=a_n$ and keep the original bare coefficient $\beta_{n,R}$, including on every comparison box. Put $\mathcal T$ equal to the one-mesh transfer on the spatial torus of side $R$, normalized by its largest eigenvalue. Write

$$
 K_l=\mathcal T^{l/a},\qquad Z(l)=\operatorname{Tr} K_l .
$$

We will obtain

$$
   0\le 2\log Z(R/2)-\log Z(R)\le C R^4, \qquad
                   1\le Z(R)\le Z(R/2)\le e^{C R^4}.              \tag{1}
$$

This suffices for continuity under $o(1)$ shifts **in the mesh limit**. It does not give tightness of total excitation energy as $R$ grows. In particular it does not justify replacing the conditional predictor at two antipodes by one on a single slice in infinite volume.

## 1. Why the unmarked scalar has to be compared

Let $\mathfrak Z(l_1,l_2,l_3,l_4)$ denote the Haar partition integral without dividing the Wilson density by its mass. With three lengths fixed, the integral is the trace of the power of the corresponding positive transfer, with its normalizing constants left in. Thus

$$
     \frac{\log\mathfrak Z}{l_1l_2l_3l_4}
$$

is nonincreasing separately in each length on the lattice. This follows from monotonicity of the $\ell^p$ norm of the nonnegative eigenvalues in the exponent $p$. All lengths used have at least two mesh steps. This argument uses the [ordinary transfer factorization, §23.3][transfer] independently along each axis and applies to rectangular boxes.

Choose a fixed admitted cube side $R_0$, and $R\ge2R_0$ in the given sequence. Abbreviate by $\mathfrak Z_Q$ the integral on the cube of physical side $Q$. The Perron normalization cancels in

$$
 \begin{split}
  2\log Z(R/2)-\log Z(R)
   &=2\log\mathfrak Z(R,R,R,R/2)-\log\mathfrak Z_R\\
   &\le R^4\left(\frac{\log\mathfrak Z_{R_0}}{R_0^4}
                      -\frac{\log\mathfrak Z_R}{R^4}\right).
 \end{split}                                                     \tag{2}
$$

The Perron eigenvalue of $\mathcal T$ is one, so $\log Z(R/2)\ge\log Z(R)\ge0$. To prove (1) we only need the expression in parentheses bounded. The comparison uses no blocking theorem on rectangular tori. The two cubes use the **same fine mesh and coupling**. Retuning the second cube could change the extensive ultraviolet contribution.

## 2. Scope of the blocking argument

Here are the source inputs and choices for the comparison. Page and section references point to the [pinned combined proof][source]. We use the detailed local expansions invoked in [Assumptions 18.3, pp. 206–208][common] and verified for the scheduled vacuum step in [§19, pp. 210–217][disks]. A bound on the final normalized couplings alone would not give (2).

* Keep the actual $J_i,L_i,\kappa$, thresholds, kernel histories and channel choices. The [cover prescriptions, Theorems 8.1 and 9.1][cover] construct the free arrays, classical arrays, loop array and leading kinetic shift on the lattice cover before evaluating the path lists periodically. In particular $\alpha_i$ is the period-limit prescription in (7.2), (9.4). The comparison of finite Fourier tests with it bounds the remaining local jets. It does not use a new $\alpha_i$ for each box.
* [Section 18.1][common] specifies common labels at a fixed period. Here extend that convention across the two periods by using one list of rooted cover histories and the same lifted tie choices on injective patches. These are choices made when fixing the rules, with unrelated entries for genuinely winding histories. Translated and symmetry-related labels are kept in complete orbits. Every placement keeps its paths, its selection and overlap data and any flag tests. The rules for profiles and thresholds are the fixed ones of §19. No approximation to a hard threshold by continuity is needed here.
* Use two support exponents $A_i$ and $A_i+1$ for the unmarked coefficient estimates. These are exponents in the cover number of [§7.4, pp. 43–46][representation], distinct from the observable norms $A_j$ elsewhere. Use the same labelled operations at both exponents. The larger one bounds the actual lists and the smaller one is used for comparison. Take the positive-tree and derivative reserves for both, including for the scalar and clover operations before summing their placements. This is a finite strengthening in the choice order of [(12.1)][weights] and [§16.1][schedule]. Take $A_i$ sufficiently large first, add the second and the fixed intermediate exponents to the pre-block demands, then choose $L$ for their maximum with the smaller incoming exponent in (12.1). Increase the entrance delays as in §19. The assumption here is that these margins are included when fixing the Wilson history. They do not amount to a uniform-in-volume analyticity assumption on the final partition integral.
* Use the slow schedule of [§16.1][schedule] with cover radii $r_i=\lceil(\log\widehat\beta_i)^2\rceil$, $s_i=\log(1/a_i)$ and $\widehat\beta_i=\bar\beta+b_0s_i$. Stage constants, window sizes and fixed polynomial losses in the unmarked estimates can be taken below $\exp(o(s_i))$ in these comparisons. Include the two finite lists of composition, gap and width costs in the plateau delays as in the [strengthened slow gates][slow] and [§63, p. 513][costs]. The logarithms of the reciprocal regular and forced caps are also $\exp(o(s_i))$, since the forced divisor is $\exp(-\varpi_i^{1/5})$ with $\varpi_i=\exp((\log\log\widehat\beta_i)^2)$. Only the tail in $i$ is needed.

In particular this argument uses the scheduled construction, beyond the numerical growth clauses in Definition 4.1. Theorem 19.1 explicitly excludes the undetermined scalar from its convergence statement. The comparison below is an additional argument using the detailed estimates in its proof. All estimates on the comparison cube will stop at a **fixed sufficiently fine** level $m$. No shooting hypothesis for the given bare value on this other cube is required.

## 3. Comparing one step on two cubes

Write $x_i=(E_i/\delta_i,K_i^{\rm forced}/w_i)$ for the normalized vacuum interaction lists of (7.4), with the regular anchored norm and the forced site-hit norm. Here $K_i^{\rm forced}$ has no relation to the transfer kernel. Denote the per-site scalar at this level by $v_i$. The step $i\to i-1$ takes the form

$$
 \begin{split}
 x_{i-1}&=F_i(\beta_i,x_i),\\
 \beta_{i-1}&=\beta_i+\alpha_i+e_i(\beta_i,x_i),\\
 v_{i-1}&=L_i^4 v_i+p_i(\beta_i,x_i).
 \end{split}                                                     \tag{3}
$$

The factor $L_i^4$ follows from the site counts. The dependence on the top cutoff and the physical period is suppressed. Work in the admitted coupling band with $\|x_i\|\le1/4$. The same step controls hold for real trials until they exit the band by [Theorem 7.1 and Lemma 16.2][schedule].

Set $D_i=\lfloor\exp(s_i/4)\rfloor$. Project a list at level $i$ onto labels with cover number at most $D_i$, taking whole symmetry orbits, and identify their rooted lifts on the two cubes. Denote this operation by $P_i$. A connected cover of this size has diameter at most $(2r_i+1)D_i$, much smaller than the shorter native period $R_0/a_i$. The same is true with the finitely required stencil enlargements, channel shifts and flag reads. Every minimizing cover of at most this size lifts with its anchor, so the two cover counts agree there. Rooted distances, local group domains and indicator tests agree as well. A field on the tested patch can be extended to a torus by choosing the other links arbitrarily, retaining the one-plaquette neighborhood needed for the final predicates. Norms on these lists agree because they are per anchor or per hit. For the latter, each translated way to hit the origin lifts exactly once. Equivalent labels retain their distinct history slots, with unused entries padded by zero.

We use the following one-step bounds. Write $\Delta$ for the difference between the two cube calculations, $u_i=|\Delta\beta_i|+\|\Delta P_i x_i\|_{A_i}$, and $d_i=\exp(s_i/8)$. For all sufficiently fine levels, with constants uniform in the cutoff and the two periods,

$$
 \begin{split}
       u_{i-1}&\le C u_i+C e^{-d_{i-1}},\\
       |\Delta p_i|&\le C u_i+C e^{-d_{i-1}}
                 \quad\text{up to a fixed polynomial in }\widehat\beta_i
                 \text{ on the first term}.                      \tag{4}
 \end{split}
$$

In the second line even a multiplier $\exp(o(d_i))$ on $u_i$ suffices. Here are details accounting for the nonlocal operations in (3).

**Varying inputs on one torus.** On the smaller exponent the uniform Lipschitz bounds for $F_i,e_i$ on the quarter balls follow by Cauchy's inequality on the [complex balls of §19][disks], as in (17.3)–(17.4). There is no spatial sum in their constants.

**Reading the scalar before the jet conversions.** On the configuration $V=1$ the new base and every new regular coefficient vanish and the forced gas is one. Thus $v_{i-1}$ is the logarithm per output site of the unnormalized density at this configuration. In the exact integral [(11.9)][gas] this is the logarithm of [(11.3)][gaussian] plus the unforced connected logarithm [(12.14)][connected] evaluated at one, all divided by the output site count. A fine seed that leaves **no output flags** still contributes. Only the gas forced at output is absent. This evaluation uses the identity germ, where all final predicates are fixed. The real determination follows by exponentiation of the convergent connected series.

The explicit scalar in (11.3) besides $v_i$ consists of block-noise normalizations, chart constants with the number of non-tree coordinates, and a flat determinant. The first two give at most $C(1+L_i^4)(1+\log\widehat\beta_i)$ per output site on the disks, using the branch and estimate for $Z_{\kappa z}$ on p. 213. The flat truncated matrix is independent of the inherited interactions and the trial inverse coupling. The remaining connected logarithm is holomorphic term by term with uniform absolute bounds per site by (12.13)–(12.14) and [§19, pp. 215–217][scalar]. The per-site average costs at most the rooted sum. Cauchy gives the scalar Lipschitz estimate in (4). This uses no analytic continuation of the logarithm of the final interacting partition integral.

Discard the long incoming labels *for this comparison of maps* at cost $\le e^{-D_i}$ in the smaller norm by the one-unit support reserve on the actual inputs. Use the Lipschitz bounds twice, first to remove those tails and then to give both calculations the same lifted short input and the same trial coupling. These auxiliary inputs belong to the quarter ball at the smaller exponent. This step uses estimates on each torus separately, not continuity of operators between different configuration spaces.

**Common short input.** At matched inputs the following contributions agree term by term on every common short output history before the global scalar and kinetic sums. The argument is local in the *recorded label*, including dependencies of the integral.

1. For the selected rows the [cut in §10.2][cuts] is in lifted path length **before** composition. For the uncut paths keep each lifted summand. The active windows and every ordered determinant and Gaussian ratio chain carry their complete dependencies by [Proposition 10.7, (10.24)–(10.27)][chains]. In particular a matrix inverse on a window is computed with the same principal matrix, including the rows across the edge of that window. It is not a periodic inverse on the whole background.
2. In [Lemma 11.1, pp. 145–147][gas], each coefficient uses its own covariance marginal, frozen variables and tags. Hard inputs, the choice of branch, the absence as well as presence of a selection and the one-time external predicate convention all have the same arguments on an injective lifted record. The selected-position covariance has zero cross entries outside the stipulated buffers. Consequently the equality here is equality of finite-dimensional integrals, including their regular derivatives. For the two tree operations, the coefficient of a given ordered list uses only its recorded overlaps and factorials. Indicator attachments retain the tested unions. These are the support and exclusion rules of §§11–12, including repeated occurrences in the second logarithm.
3. The lifted singleton and overlapping-pair computations (14.3) and their converted Laurent polynomials use local hulls. The Fourier tests in [§14.3, p. 180][jets] are estimates of translation coefficients of those very lists. The coefficients are recovered without aliasing on the admitted short hulls. The common lifted polynomial conversions of §15 and all signed indicator differences take place on enlarged short hulls. No ideal infinite-range covariance is substituted for an actual covariance in these coefficients. The $r=-1$ scalar terms on p. 169 are among these local terms.
4. Any path or component that does not lift in the common calculation has a large cover. When an output operation collapses a support, use the support **before** collapse. The value-at-one extraction and the affine Hessian extraction [(15.6)–(15.9)][reset] are absolutely summable there with a spare exponent. A full nonwrapping lift at the larger period but a winding one at the smaller period is also in this tail. The path, projected-support and tree bounds [(12.1)–(12.14)][weights] allow the fixed cover-polynomial losses from these operations. For example, the affine coefficient before summing gains the factor $(t')^{-2}$ in (15.7), independent of the number of sites. Thus the difference in the two scalar sums and in the two kinetic errors from long records is bounded by $\exp[-D_{i-1}+o(D_{i-1})]$ after decreasing the spare exponent to one. Equivalently one can cut at a fixed smaller multiple of $D_{i-1}$, giving $\exp(-cD_{i-1})$. Any final short record produced by an alignment of a long history is charged at the long input of that alignment. Histories that retain the old sets instead are still long.
5. The scalar kinetic error enters other short entries through the reset in (15.9)–(15.10). The small difference just estimated propagates to those entries with at most $\exp(o(D_{i-1}))$ loss. Indeed, holding the pre-reset lists fixed, the clover and remaining regular differences are linear in the reset coefficient. The indicator attachments use the exponential minus one of the corresponding difference on its indicated support. The same positive trees on p. 188 apply on a fixed disk around the kinetic error, since they use the modulus bound $|\alpha_i|+O(1)$ multiplying the small attachment hits. Use Cauchy on this scalar disk, or differentiate the attachment product once with a spare tree exponent. The normalized forced divisor is within the allowed loss. This calculation varies the coefficient in the output formulas before comparing their values, without a change of any mask or window.
6. Finally the per-site flat determinant in (11.3) can be compared **without** an extensive error. Choose the same repeated tree, using the determinant independence on p. 136. Apply (10.24) also to this empty-sector matrix at the identity. Its window logarithms agree and all chains of small cover agree. The absolute weighted per-hit bound of Proposition 10.7 bounds the remaining terms after taking the per-site trace. Completing tree variables by identity adds zero to the log determinant. The other factors in (11.3) now have equal per-site logarithms because the block and non-tree counts per output site are identical.

These arguments compare the short outputs of the two maps. Contributions not individually short in intermediate calculations are covered by the absolute reserves before any root summation, and kernels tested only to bound a sum do not enter the actual coefficients a second time. The ordinary $e^{-c_L r_i}$ errors in comparison with ideal kernels would be much too large after multiplying by the site counts. They are unnecessary because the actual short calculations coincide. Since $s_i-s_{i-1}=o(s_{i-1})$, all the long-cover errors above fit (4). The [startup of Lemma 16.1][startup] uses the same lifted path comparison (16.1)–(16.3), local assignments to flag halos and attachment mergers. There is no global kinetic reset there. The matched bare inputs have $u_n\le C e^{-d_n}$ and $v_n=0$ on both cubes.

## 4. Stopping before the two calibrations can separate

On the original cube $\beta_i/\widehat\beta_i\to1$ uniformly in finer cutoffs by Definition 4.1. On the comparison cube use the **same bare value** and the unaltered step until a possible first exit. Since $d_{i+1}\ge3^{1/8} d_i$, iteration of (4) gives

$$
      u_i\le C'\sum_{k=i}^n C^{k-i}e^{-d_k}
               \le C''e^{-d_i}
$$

for all large $i$, including the prospective first exiting output. Thus above a fixed sufficiently fine stop $m$ no exit occurs. This is a downward comparison of two trials starting at the same bare input. No matching at the lower end of the second trial has been used.

Unroll the third equation of (3) and [the partition bounds at the end of §16.1][stop]. We get

$$
 \left|\frac{\log\mathfrak Z_{R_0}}{R_0^4}
                      -\frac{\log\mathfrak Z_R}{R^4}\right|
 \le 2C_m a_m^{-4}
       +\sum_{i=m+1}^n a_{i-1}^{-4}|\Delta p_i|\le C .
$$

Indeed $a_i^{-4}=e^{4s_i}$ and $\sum e^{4s_i-d_i/2}<\infty$. At the stop the exact unnormalized law is positive on both cubes. The lower estimate restricts to the small balls with no flags and the upper estimate uses the absolute per-site bounds, requiring only admission to this stop. This proves (1) by (2). The bound is intentionally loose in $R$. For example, it gives neither a bounded thermal entropy in the thermodynamic limit nor (S2) of [the one-slice calculation][nav].

## 5. Moving either endpoint by a small distance

Use the [bounded matched increment](matching.md) at a fixed sufficiently fine matching level $k$ and fixed physical $R,j$ with the required padding. The occupied arc has length $l=R/2+2jh$, and the other arc $R-l$. Denote the inserted kernel on the occupied arc by $V$, with the same Perron normalization as $K_l$. With $B=2C_k$ we have $|V(x,y)|\le B K_l(x,y)$. The squared norm of the predictor is

$$
              \frac1{Z(R)}\int\frac{|V|^2}{K_l}\thinspace K_{R-l}\thinspace dx\thinspace dy .           \tag{5}
$$

Integrals use the endpoint product Haar measures. With both empty end strips enlarged by nonnegative lattice multiples $\epsilon_1,\epsilon_2$, replace $V$ by $K_{\epsilon_1}V K_{\epsilon_2}$ and change the two lengths by $\pm(\epsilon_1+\epsilon_2)$. At zero use the identity. Keep both arc lengths above $R/4$ with fixed room, which holds on the period tails for each fixed depth.

All three kernel changes in Hilbert–Schmidt norm are $O_{R,j,k}(\epsilon_1+\epsilon_2)$ uniformly in the fine cutoff. Indeed $K_l$ has squared Hilbert–Schmidt norm $Z(2l)$ bounded by (1) for $l\ge R/4$. For an occupied arc, remove a fixed substrip of length $b>0$ from either empty end, rounding inside the padding and keeping the remaining length above $R/4$. The remaining inserted kernel has the same norm bound multiplied by $B$. Use

$$
          \|(I-K_\epsilon)K_b\|_{\rm op}
              \le\sup_{E\ge0}\epsilon E e^{-b E}
              \le\epsilon/(e b)
$$

by the spectral theorem. The same argument controls a decreasing length by taking the shorter one as the starting point.

On $|v|\le B q$, $q>0$ the function $|v|^2/q$ is Lipschitz with partial derivative bounds $2B,B^2$. Apply this on the line segment in that convex set. Its value is at most $B^2 q$. Thus Cauchy–Schwarz bounds the change in (5) by $C_{R,j,k}(\epsilon_1+\epsilon_2)$. There is no inverse lower bound on an individual kernel entry in the estimate. By nesting the change is the **mean squared change of the predictors themselves**.

## 6. Consequences for the actual resolvent test

Choose an integer strip half-width $d$ with $ad\to0$, allowing $d\to\infty$. Use the restricted generator on the union of the two strips as in [strip (1)](strip-loss.md). Its loss for the bounded predictor is at most the actual decrease in (5) on moving both boundaries out by $ad$. Hence on every fixed list of depths the restricted normalized losses tend to zero in the ordered limits, for **every** shift, even shifts varying with the regulators. For the literal predictors use [the norm and matching bounds](directional.md#exact-rate-in-both-ordered-limits) at each fixed list. In more detail one can bound the unnormalized loss on $G_j$ using its square root, paying $\|G_j-G_{k,j}\|$ plus the square root of the matched bound, and divide only at the end. Constants depending arbitrarily on $R,j,k$ in the matched estimate disappear in the mesh limit.

A second consequence is that there is no escaping auxiliary weight at any threshold tending to infinity with the **cutoff**, in units of the test clock. Let $b=\beta/N$ or $1$ as in [directional (5)](directional.md#turning-1-into-a-single-resolvent-estimate). For a positive sequence $s_a$ with $s_a/(b a^2)\to\infty$ at every fixed period, set

$$
     \alpha_a=\operatorname{arcosh}(1+s_a/(3b)),\qquad
                   d=\lceil1/\alpha_a\rceil .
$$

Then $ad\to0$ and $\tanh^2(\alpha_a d)\ge\tanh^2(1)$. Applying (1) of the strip estimate with this width gives

$$
 \boxed{\quad
 \mathcal U\left\langle\widehat G_j,\frac{A}{A+s_a}\widehat G_j\right\rangle=0,
 \qquad
 \mathcal U\|\mathbf1_{[s_a,\infty)}(A)\widehat G_j\|^2=0 .
 \quad}                                                         \tag{6}
$$

The second claim uses the factor $1/2$ on the displayed band. The statement is uniform on every fixed finite list. For the matched means at fixed $R,k$ the first bound before normalization is $O_{R,j,k}(a+ a\sqrt{b/s_a})$. Taking $s_a=C b a^2$ yields a high-frequency bound at each fixed period as $C\to\infty$. We cannot exchange that last limit with period growth here.

In particular **a growing number of lattice layers can still lose the entire signal**. Combine this result with [strip (3)](strip-loss.md#the-exact-target-on-a-single-short-slab). Every fixed physical half-width suffices for positivity, but any half-width shrinking to zero with the mesh gives a vanishing certificate. This distinction holds even for fully optimized tangents in the thin region. It leaves open how much loss survives on the prescribed fixed clock.

[nav]: https://github.com/arivero/navstokgap/blob/3de1043f29617e979a60f9e7198524262d46d971/notes/mass-gap-obligations-lattice.md#a-one-slice-source-from-a-thermal-trace-bound
[pion]: https://github.com/arivero/piongap/blob/63ed309dd7c79991957c80f6ceb1225f48de8d3e/NEXT.md#3-test-the-one-slice-criterion-on-pure-wilson-theory
[source]: https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf
[transfer]: https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=266
[common]: https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=207
[disks]: https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=211
[cover]: https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=48
[representation]: https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=44
[weights]: https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=148
[schedule]: https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=195
[slow]: https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=419
[costs]: https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=513
[gaussian]: https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=136
[gas]: https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=146
[connected]: https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=159
[scalar]: https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=216
[cuts]: https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=115
[chains]: https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=126
[jets]: https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=180
[reset]: https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=187
[startup]: https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=190
[stop]: https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=197
