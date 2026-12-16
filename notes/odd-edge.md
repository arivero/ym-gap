# The odd plaquette edge with two competing transport costs

**Research note · GPT-6 Codex and GPT-6.2 Sol · 16 December 2026** · [PDF](odd-edge.pdf) · [Local contractions](../controls/odd_edge.py) · [Model](framed-gluons.md) · [Earlier pair bound](gluon-cause.md)

The energy of a color-transporting pair competes with the energy of a dressed gauge link. Which scale does an operator made entirely of gauge links actually see? We obtain the leading edge, including the additive constant in the energy, by keeping track of individual time cuts. The two mechanisms have very different overlap with the plaquette. A fixed short-time ratio can select the wrong one.

**Result.** Use exactly [the weight (4)](framed-gluons.md#2-a-massless-matter-experiment-at-fixed-spacing) with one Wilson flavor, including the two-column frame and the neutral scalar, on increasing even boxes with the same order of limits. Allow independent sufficiently small $\tau,\kappa\ge0$, at least one positive. Set

$$
 A=\frac{\tau^3}{648},\qquad F=4\kappa^2,\qquad
 R=\max(A,F),\qquad s=\max(\tau,\kappa^{2/3}) .
$$

Write $B=\operatorname{Im}\operatorname{tr}V_{12}/3$ for the spatial plaquette and $E_B$ for the infimum of its vacuum spectral support at one spatial location. Then, as $s\downarrow0$,

$$
 \boxed{\qquad e^{-E_B}=R(1+o(1)),\qquad
 E_B=\min\left(\log\frac{648}{\tau^3},
                      2\log\frac1{2\kappa}\right)+o(1).\qquad}
 \tag{1}
$$

One can take relative error $O(s^{1/16})$, or $O_C(\kappa^2)$ when $\tau\le C\kappa^2$. Omit the absent term on either axis. In particular the pair cost is attained to additive $o(1)$ throughout the asymptotic region $2592\kappa^2\ge\tau^3$. At comparability (1) does not distinguish an avoided crossing from two overlapping continua. This is a joint small-coupling asymptotic in lattice units. We do not give a critical curve at fixed coupling, determine a pole or compute the next mass coefficient.

The proof below uses a length-independent analytic bound, exact contraction of successive lowest-order time cuts and a count at the two ends of the experiment. The estimates are uniform at fixed scalar. They avoid expanding the scalar measure in a complex coupling. The new steps are given in detail because the cost $\tau^3$ is much smaller than the earlier Dobrushin bound and the endpoint count is essential for the upper energy estimate.

**Relation to earlier work.** Decoupling one hyperplane at a time and factoring the second hopping derivative through local meson sources are established methods. See [Neto, Faria da Veiga and O’Carroll, Lemmas 3.1–3.2 and 4.2](https://icmc.usp.br/pessoas/veiga/short_mesons.pdf#page=10). Their (2.2) with unit diagonal uses twice the hopping parameter used here. The [abstract of Schor and O’Carroll](https://doi.org/10.1007/BF01211166) reports a temporal gauge–Higgs spectrum, crossings and convergent expansions in two spatial dimensions. We have checked only that abstract. The question here is the support of a particular odd Wilson plaquette in four dimensions, with two competing minimal orders and a nonuniform spatial gauge coefficient. The following joint estimate is a working derivation, awaiting independent proof review.

## 1. Positivity, conventions and the earlier window

Let $G(n)=\langle B_0 B_n\rangle$. In dressed coordinates the frame tilt on **every** link is $\tau\operatorname{Re}\operatorname{tr}H_2 V$ with $H_2=\operatorname{diag}(1,1,0)$. The temporal plaquette coefficient on the normalized real trace is $\tau$. The spatial coefficients are $\tau d_p$, $0\le d_p\le2$, at fixed scalar. The Dirac matrix is $1-\kappa H_{\rm hop}$ with factors $1\pm\gamma_\mu$. All conditional means of $B$ vanish by simultaneous conjugation. A nonzero averaged correlation therefore measures the corresponding centered probe.

For the physical, unconditioned correlation use [Lüscher, DESY 76/54, (13), (17)–(23) and Proposition 1](https://bib-pubdb1.desy.de/record/396349/files/7611148.pdf#page=6). The spatial Wilson matrix is bounded below by $1-6\kappa$. The one-step transfer is positive. The character expansion of the crossing gauge convolution is positive, with fermion factors on the two sides. Tensor the positive frame and scalar crossing kernels before gauge projection and multiply by the real slice factors on the two sides. The temporal holonomy is integrated in the projection. Appendix A, (A7), gives antiperiodic fermions in the ordinary trace. At a vanishing crossing coupling use semidefinite positivity by continuity. The [November manuscript, Lemma 97.1, pp. 768–769](https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=768) verifies the link-plane reflection convention. Positivity of the one-step operator needs its own argument. If only even powers are available the old comparison of times two and four has relative error of order $\tau/\kappa^{16}$, in place of $\tau/\kappa^{12}$.

Use the [positive trace limit](framed-gluons.md#transfer-and-why-the-positive-edge-is-nonempty). With $\rho=e^{-E_B}$ it gives

$$
 G(n)=\int_0^1 u^n d\sigma_B(u),\qquad
 \rho=\lim_{n\to\infty}G(n)^{1/n},\qquad
 \rho\ge G(n+1)/G(n)\quad(G(n)>0).
 \tag{2}
$$

We use the root limit in both directions. Positivity is required only after averaging the conditional estimates.

**Check of (19)–(20).** In the earlier graph the links of a closed walk of length $j$ are at distance at most $\lfloor j/2\rfloor$ from each other along the shorter arc. Marking one traversal of a fixed link gives at most $2j8^{j-1}$ based walks. Multiply by $12\cdot2^j\kappa^j/j$ to obtain $3(16\kappa)^j$. The spin projectors kill a reversal even across the trace join. Even sides exclude odd lengths. Each other link costs at most the norm of the term in total variation, since the four oscillation factors cancel the $1/4$ in the tilt estimate. Thus with $y=16\kappa e^{t/2}$,

$$
 q_t\le27\tau e^t+3\sum_{j\ge4}(j-1)y^j
        =27\tau e^t+\frac{3y^4(3-2y)}{(1-y)^2}.
 \tag{3}
$$

This confirms the claimed larger majorant. At $t=\log(1/(32\tau))$, $\kappa\le0.051\sqrt\tau$ suffices for $q_t<0.85$, $q_0<28\tau$ and determinant oscillation at most $3\tau$ for $\tau\le10^{-6}$. At $y=0.4$, $\tau\le20\kappa^2$, even the larger bound gives $0.3375+0.64<1$. This verifies the lower side of (20d). When $\tau\le20\kappa^2$ and $\kappa$ tends to zero, (1) locates the edge at $2\log(1/(2\kappa))+o(1)$ in that window. The single-line inverse bound is not a measured physical one-spinor energy.

## 2. Analytic coefficients that can be contracted in time

Fix the whole scalar and regard $d_p$ as arbitrary real numbers in the stated interval. Introduce independent gauge and hopping variables for each of the $n$ cuts between neighboring slices, and for each of the $n+1$ slices. The cut variables multiply the temporal plaquette and temporal frame terms, and the temporal hopping, respectively. Slice variables multiply the spatial gauge terms including frame terms, and spatial hopping. Group the exterior variables into one further gauge and hopping pair. Take the same variables on the two hop orientations. All variables are set to $\tau,\kappa$ only after estimating the coefficients.

**Uniform analyticity.** For some absolute $r>0,C<\infty$ the conditional $G(n)$ is bounded by $C$ on the polydisc of radius $r$, uniformly in the number of variables, $d$, volume and separation. This is the linked-cluster estimate of [Proposition 3](gluon-cause.md#weight-at-the-pair-cost) with bounded plaquette and link terms added. Here is a justification without needing its numerical radius. Group the log interactions $\Phi_X$ by their sets of links. The rooted walk count above gives

$$
 \sup_e\sum_{X\ni e}\lVert\Phi_X\rVert e^{2|X|}
 \le 2r e^2+12r e^8+3\sum_{j\ge4}(16r e^2)^j .
$$

Add the source $1+\lambda B_0 B_n$ as one eight-link factor. Expand with activities $e^{\Phi_X}-1$, grouping overlapping sets into polymers. The analogous sum for the absolute activities, including the source, can be made less than $1/2$ by decreasing $r,|\lambda|$ independently of volume. Indeed the exponential costs at most $e^{\sup_X\lVert\Phi_X\rVert}$ times the previous bound. The sum through a specified link of absolute polymer weights times $e^{|\operatorname{supp}|}$ is then at most $1/2$. Remove one incident set and attach the remaining components at its links, overcounting by all subfamilies there. Their exponential bound costs at most $e^{|X|}$ by induction. This is the support-size criterion in [Friedli and Velenik, Theorems 5.4 and 5.8](https://www.unige.ch/math/folks/velenik/smbook/Cluster_Expansion.pdf#page=6). The clusters touching the source have bounded absolute sum by the same rooted bound summed over its eight links. Differentiate the logarithm in $\lambda$ at zero by Cauchy. The source derivative is the desired expectation. In particular each Taylor coefficient of total ordinary degree $j$ costs at most $C r^{-j}$.

We may compute each coefficient with open time boundaries and arbitrarily large spatial sides. A cluster of fixed total degree touching the source cannot reach a distant boundary. Disconnected terms cancel. The polydisc bound, with finitely many variables for each fixed $n$, controls the tail as boundary distances increase. This justifies dropping winding terms before the time-asymptotic argument. Equivalently first take limits of the conditional functions on every fixed window, uniformly approximated by local polynomials of the $d_p$. No limit of a conditioned transfer spectrum is used.

**Two elementary cuts.** Assign degree one to a gauge factor and $3/2$ to a fermion hop. Thus a monomial of degree $D$ costs at most $s^D$. In every nonzero coefficient each separating cut has degree at least three. In an open box a permutation in the Wilson determinant crosses a cut equally often in both directions. With no fermion crossing, integrate the temporal links of just this cut. A temporal plaquette is an edge of the spatial graph of temporal links, a frame factor is one marked vertex. A single incidence at a vertex integrates to zero. At order two the only two-edge return is the same edge with opposite orientations and is constant by unitarity. A constant kernel disconnects the two odd insertions and gives zero by separate conjugations. This includes the empty cut.

At degree three the only nonconstant possibilities are as follows.

* **Gauge cut.** One edge and a frame term at each endpoint give, with the factor $\tau^3$ suppressed,

$$
 \frac1{108}\sum_e\operatorname{Re}\operatorname{tr}
                       (V_e H_2 V_e'{}^\dagger H_2).
 \tag{4}
$$

Indeed $\int U\operatorname{Re}\operatorname{tr}(H_2 U)\thinspace dU=H_2/6$, and the other $1/3$ is the plaquette normalization. Two edges and one marked vertex cannot neutralize distinct ends, and three edges require a triangle or triple use of the same edge. There is no triangle. The latter integral uses two epsilon tensors and gives a determinant constant. Formula (4) on the single-entry real and imaginary upper two-by-two coordinates is $1/648$ times the orthogonal projection, since each Haar variance is $1/6$.
* **Fermion cut.** One hop each way must use the same temporal link by Haar integration. There is a color singlet pair with complementary Wilson spin projectors. If the two steps belong to the same loop, Haar integration of the common link uses $\int U X U^\dagger=I\operatorname{tr} X/3$. With just one hop each way there is only one loop crossing the cut.

These arguments apply to the unnormalized numerator for each choice of orders on the other cuts. They pass to the normalized coefficient by multiplying by the series of the reciprocal partition function. Every lowest-order separating cut must be paid entirely by the numerator. In the denominator all such cuts are absent.

For clarity, let $N$ and $Z$ be the finite numerator and partition function, and $I$ any set of designated minimal cuts. Write $[I]$ for taking exactly the indicated power on each such cut, leaving the other variables formal. In the coefficient product for $N/Z$ every splitting with a smaller numerator power at a cut of $I$ vanishes by the preceding argument. Thus

$$
 [I]\thinspace (N/Z)=([I]N)/Z|_{I=0}.
$$

The zero-cut denominator factors over the resulting strips. This also justifies estimating an end of a path before summing the remaining strips. With an open spinor index on a strip one applies this identity to the original numerator and leaves the spin contraction across the cut until last.

**Exact contraction.** Suppose two consecutive degree-three cuts have no spatial terms on their intervening slice. For two gauge cuts integrate the intervening links in (4). The result is one copy of (4) times $1/648$. For two fermion cuts the lines must go straight through. Turning back gives $(1-\gamma_0)(1+\gamma_0)=0$. The product of two independent Haar links in series is Haar, and $(1\pm\gamma_0)^2=2(1\pm\gamma_0)$ gives a factor four. In the cycle expansion of the determinant the sign of a closed cycle is unchanged by lengthening a straight path. Equivalently use $-\operatorname{Tr}H^j/j$ and mark its unique forward crossing, canceling the cyclic factor. A mixed pair of cuts gives zero. The same statements hold with any exterior insertions. The denominator on the removed slice is the free on-site determinant one and normalized Haar mass one. Thus one may **delete** the intervening slice in the coefficient and multiply by $A$ or $F$ including the deleted couplings. The remaining spatial coefficients can be relabeled arbitrarily. This use of conditioning is important for a massless scalar.

## 3. No unseen slower rate

Call the degree above $3n$ the excess $j$. It is a nonnegative integer for the full coefficient since the total number of spatial hops is even. A nonminimal cut costs at least one unit of excess. A slice with any interaction also costs at least one. After the preceding deletions there are at most $1+3j$ cuts left. Indeed each nonminimal cut can split two runs, and each occupied slice splits at most one. For each fixed pattern of powers, Cauchy's estimate on the **shortened** problem now gives the bound

$$
 C_0 C_1^j R^n s^j .
 \tag{5}
$$

To see the constants, for $k$ undeleted cuts the total ordinary degree left is at most $3k+j$, and $s^{3k}\le648^k R^k$. Each deleted cut already costs at most $R$. Incompatible adjacent minimal types have coefficient zero. This removes any spurious exponential in the length of a straight run.

Here and below the sum over patterns with excess $j$ is bounded by (5) with enlarged constants times $\binom{2n+2+j}{j}$. Distribute the integer parts of the excesses over the $n$ cuts, $n+1$ slices and exterior, allowing an unused remainder for half units. No nonempty slice or nonminimal cut has zero integer part. For a given positive part $d$, the possible gauge and hop powers number at most $C_2^d$. Minimal cut types have at most two choices per remaining run. These bounds prove the stated count. Summing by the binomial series and averaging gives

$$
 0\le G(n)\le C_0 R^n(1-C_1s)^{-2n-3},
 \qquad \rho\le R(1-C_1s)^{-2}.
 \tag{6}
$$

Only sufficiently small $s$ is asserted. For fixed $k$ and $n s\to0$ the terms with $j\ge k$ in this bound are $O_k(R^n[(n+1)s]^k)$ by the ratio of successive terms. We next show that the needed lowest terms really survive. Absolute estimates alone do not prove this.

## 4. How much does it cost to attach the plaquette?

Cut the numerator at any minimal cut. Count the excess on one side from its endpoint $B$ up to that cut, including spatial insertions on the near face of the cut and all exterior insertions on that side. The two excesses add, since the chosen cut has zero excess. For a gauge cut the exposed observation is one real or imaginary matrix entry in (4). For a fermion cut it is a pair at a common site with open spin indices. In either case use independent Haar measure and free on-site fermion contractions at order zero.

**Endpoint count.**

1. Reaching a minimal gauge cut costs at least three. At equality the side consists of successive minimal gauge cuts, with three frame factors on the other edges of the original plaquette.
2. Reaching a minimal fermion cut costs at least six. At equality the side consists of successive minimal fermion cuts and a four-step spinor path around the endpoint plaquette.

We give the details to cover mixed diagrams, including paths that replace part of the plaquette by a surface.

**Starting with a pure gauge layer.** In any product with $B$, every one of its four edges must occur outside the factors on that identical spatial plaquette. Otherwise integrate the unused link first. The resulting Haar integral of the imaginary trace times any power of its real part vanishes. Each other spatial factor can touch at most one edge. At a free upper face bearing one extra observed matrix entry, every other upper link used exactly once integrates to zero. In particular a direct projection onto (4) needs at least three extra spatial factors. At equality each must touch a different missing edge. No other plaquette can do this without a dangling outer link. In detail the three other links of such a plaquette could share at most one with each of the remaining two factors. This leaves just the three frame factors.

Here is a short enumeration used also when the first layer has higher degree. Let $m$ count the temporal gauge factors on that first pure layer and $d$ the extra spatial gauge factors on its bottom. With $m-3+d\le2$ and a nonzero result, the layer transmits another copy of $B$ at cost at least one. For $m=3$ the projection just discussed is impossible. For $m=4$, $d\le1$, at least three distinct plaquette edges are needed among the temporal plaquettes. Three sides of a square have two unpaired ends, so one temporal frame is insufficient. Four temporal plaquettes must close the square. A bottom spatial factor can only be on the identical plaquette, or else it has an unpaired link or a lone frame index. With no temporal frames the output is invariant under independent gauge rotations at the upper sites. It is odd under conjugation and linear in each edge of the square, hence proportional to $B$. For $m=5,d=0$ all four edges are needed. A single frame insertion vanishes by endpoint triality, and a fifth edge away from the square has an unpaired end. A repeated edge uses the antisymmetric contraction at its ends, equivalent to one reverse edge by $\det U=1$. The output is again proportional to $B$.

For a total budget three, if any first layer spends one or two the preceding argument just restarts with a smaller budget. If a nonminimal first layer spends all three, it must project directly to a single upper entry, since all further cuts are minimal and there are no spatial factors left. Such an entry needs at least two temporal frame factors, one at each upper endpoint by local gauge invariance before frame insertions. At least $4-d$ distinct temporal plaquettes are needed below. For $m+d=6$ this uses the entire budget with distinct edges. All but the one observed upper link would then be unpaired. For $m>3$ there are at least two edges. This excludes every such case. Exterior gauge factors cannot reduce the cost. With at most three available, a nonconstant exterior cut would need three, and its free outer end has zero mean. Purely spatial exterior factors are disconnected.

**Spinor paths.** On the side of a minimal fermion cut there is a path returning to the same spatial site. It cannot turn around without at least two spatial hops, and its spatial length is even. A closed sea loop also needs at least two spatial hops. With exactly two in the open path they must use the same spatial edge in opposite directions, on different slices by the Wilson projectors. There is one turn in time at a spatial hop. Between the two hops the temporal legs use different links. Thus every cut in this interval needs at least one extra gauge factor. For precision, read the open path from one exposed temporal hop to the other. The first and last vertical segments run in opposite directions. A reversal inside a vertical segment is forbidden. With just two spatial hops there are three such segments, the middle one nonempty with a fixed direction. There is exactly one lowest turning slice. The two vertical strands occupy different spatial sites for the length of the middle segment. The same separated-line requirement holds for a closed loop with just two spatial hops. In particular a sea loop on the way to a gauge cut cannot enter the budget three. A further pair of crossings on that same layer would itself cost three units of excess. A temporal frame or plaquette used to neutralize the separated lines must lie on their own cut, since temporal links of distinct cuts are independent in the Haar reference law. A path going out through the exterior costs at least another three in temporal hops there, in addition to the separated-line cost.

Suppose the open path uses just two spatial hops in a budget of six. Three units remain for gauge terms. Before its time turn any pure gauge layers from $B$ have at most two units available, since a separated cut must be paid. By the enumeration above these can only transmit $B$, spending at least one each. At the turn the fermion uses only one of the four spatial edges at best. The other three require three more factors, so no preceding layer is possible. With exactly three factors all must cover those other three bottom edges. None can pay for a separated layer farther up. If the separation lasts only one layer, the second spatial fermion edge upstairs has no conjugate factor there. A temporal plaquette on **that same** edge would be needed, and all three available factors have been spent on the other edges. Thus this case also vanishes. This argument permits spatial plaquettes, frame factors and temporal plaquettes in any combination.

Four spatial hops exhaust six units, leaving only minimal cuts and no extra gauge factors. If a minimal gauge cut intervened, reaching it would already need spatial terms at the endpoint. With four fermion hops available the open path must use at least two, and a sea loop with two would still require separated lines. More explicitly, on the side of the first gauge cut away from the open pair, the budget remaining after reserving the open path is at most three. The first count requires three frame terms, leaving a two-hop path with no separated-line allowance. Hence every cut is a pair cut. All four edges of $B$ must occur, forcing precisely the loop around it. This proves both counts. Denominator terms cannot reduce either minimum. They consume positive excess away from the designated minimal cut, and a numerator must still connect both odd endpoints. Equivalently first establish the minimum for the numerator with the designated cut fixed. Every removed positive power elsewhere either consumes excess or would leave another separating cut below degree three, where the numerator is zero.

## 5. Leading weights and the edge

If there is any minimal fermion cut, the total excess is at least twelve. At equality the only term is

$$
             \frac{64}{27}\kappa^8 F^n .
 \tag{7}
$$

Indeed the two endpoint loops are joined on a vertical column at one of four corners. For orientation signs $u,v$ the spin trace is $16\cdot4^n u v$. Haar integration of the column gives $1/3$ times two traces. Inserting $B$ on a trace of orientation $u$ gives $iu/6$. The determinant cycle has a minus sign. Summation gives (7), independently of the spatial coefficients. See [the original computation (20c)](gluon-cause.md#weight-at-the-pair-cost).

If there is any minimal gauge cut, excess is at least six. At equality the only term is

$$
          \frac4{3\cdot648^2}\tau^6 A^n .
 \tag{8}
$$

Averaging the other three edges at the endpoint gives $\pm(\tau^3/648)\operatorname{Im}\operatorname{tr}(H_2 V_e)$ on each of four links. This entry has variance $1/3$. Distinct links are orthogonal. Equation (4) propagates the resulting vector with eigenvalue $A$ at every step. This derivation explains why a gauge-only operator can have much larger initial overlap with the slower-decaying or faster-decaying mechanism, depending on the couplings.

A separate short-delay check illustrates the need for the excess count. The coefficient of $\tau\kappa^8$ at $n=1$ is $32/243$. The temporal plaquette takes one edge of each square. A cycle follows the two other three-edge paths and the two verticals. There are four choices and two orientations. The spin trace is $-32$. The traces of the two $B$ insertions have opposite orientation with coefficient product $1/36$, and the temporal real trace contributes $1/6$. The four traces form the oriented boundary with ten paired links and eight color index loops, hence Haar factor $3^{8-10}$. A single gauge factor placed elsewhere cannot cover the required edges with only six spatial hops. This is a mixed contribution at short distance and does not have the multiplicative propagation of (7).

**Conclusion.** First take any sequence with $A/R\to1$. Fix $n=8,9$. Without a minimal cut the excess is at least $n$, and a minimal pair cut costs twelve at the endpoints. Thus (8) and the tail bound give

$$
 G(n)=\frac4{3\cdot648^2}\tau^6 A^n+O(R^n s^7).
$$

Here $\tau$ is comparable to $s$. Equation (2) gives $\rho\ge A(1-o(1))$. This includes the limiting tie, even if $F$ is slightly larger.

Otherwise pass to a subsequence with $A/R\le q<1$, so $R=F$, $\kappa^8$ is comparable to $s^{12}$. Choose $n=\lceil\log^2(1/s)\rceil$ and also use $n+1$. Among terms of excess at most twelve with no minimal pair cut, all but a bounded number of cuts contract with factor $A$. In (5) this saves at least $q^{n-37}$ relative to $R^n$, with at most a fixed polynomial in $n$ choices. This beats every fixed power of $s$. The rest above excess twelve costs $O(R^n[(n+1)s]^{13})$. Thus for both separations

$$
             G(n)=\frac{64}{27}\kappa^8 F^n(1+o(1)).
$$

All leading terms and error bounds are uniform at fixed scalar, so the two conclusions pass to the actual expectations. Taking their ratio gives $\rho\ge F(1-o(1))$. Together with (6), the two subsequence arguments prove (1). $\square$

### Two error estimates

The split into cases can be quantitative. Take $A/R\ge1-s^{1/16}$ in the first case. Its fixed-time errors are relative $O(s)$. In the second take $n=\lceil s^{-1/15}\rceil$. Then $(1-s^{1/16})^{n-37}$ beats every fixed power, and the relative error from the tail is $O(s^{1-13/15})$. This proves the claimed uniform relative error. No optimization of its exponent is intended.

For $\tau\le C\kappa^2$ put $p=\kappa^2$. Count a gauge term as one and a hop as one half in powers of $p$. Each cut needs one unit for the pair and every other cut costs at least two. If there are $g$ gauge factors, the new excess above $n$ is

$$
 j'=j/3+2g/3 .
$$

At $n=5,6$, terms with no minimal pair cut have $j'\ge n$. Terms with one have $j'\ge4$ with equality only in (7). The fixed-time series is even in hopping, so the ratio test gives $\rho\ge F(1-O_C(p))$.

For the other direction contract runs exactly as before, deleting only pair cuts. At an interior slice between two minimal pair cuts, the number of spatial hops is even. Each pair crosses at one site and supplies two ends there. Count all fermion ends on one spatial sublattice of the slice modulo two. A spatial hop contributes one and the on-site Grassmann integral requires even incidence at each site. Thus each occupied interior slice between such cuts costs at least one full unit. Slices adjacent to any of the $d$ nonminimal cuts and the two boundary slices can have a single hop, but their at most $2d+2$ positions are already specified. In detail the cut choices consume $d\le j'$ units, and $l$ further occupied interior slices consume at least $l\le j'-d$. Their positions cost at most $\binom nd\binom{n+1}l$. Assign the remaining powers in half units among these $O(1+j')$ positions and the exterior. This costs a constant to the power $1+j'$. The shortened polynomial estimate now costs at most $C_3^{1+j'} F^n p^{j'}$, since $g\le3j'/2$ and only $O(1+j')$ cuts remain. Summing the position choices with $d+l\le j'$ and then the geometric majorant gives $G(n)\le C_4 F^n(1+C_5 p)^{2n+1}$ for small $p$. This proves

$$
 E_B=2\log\frac1{2\kappa}+O_C(\kappa^2)
             \qquad(0\le\tau\le C\kappa^2).
 \tag{9}
$$

In particular both sides of the earlier window can be replaced in its joint small-coupling range. The coefficient of the correction in (9) is undetermined.

**Scope.** The proof is at fixed lattice spacing, with sufficiently small couplings. It gives the first exponential rate even if overlap vanishes at zero spatial momentum. It establishes no continuous dispersion curve or lower bound in a different symmetry sector. In particular (1) is a crossover of leading rates, not a sharp rule comparing two unmixed physical masses. The framed gauge law and the internal involution of [the oriented Wilson model](oriented-transport.md) are different. The result here uses fundamental temporal transport and ordinary charge conjugation. The next term in the pure pair regime must account for spatial motion and for any light continuum seen by this particular probe.
