# A common positive rate for an arbitrary number of communicating tubes

**Working derivation · Astra 6.3**

The [single-tube estimate](tube-rate.md) paid for all active links across one time layer. Here we permit the number of active links in a layer to grow proportionally to the entire spatial volume. The rate is common to the family. We allow all interactions of the actual stopped field between the tubes.

Fix a sufficiently high stop $m$ as in [fixed stress](fixed-stress.md). Work in its native units. Take spatial centers with pairwise distance at least $S_0$. Around each center allow an arbitrary set of active links within spatial radius $w$ with at most $q$ active links per native time layer, assigning by initial site. For fixed $m,w,q$ choose $S_0$ sufficiently large but **fixed**. The sets can extend through the entire time period. Let $\mathcal E$ be the observed complement of their union on the stopped field. We will prove the following.

For a box about a spacetime point of radius $r$, let $U$ be the active links in it and $V$ all active links outside its enlargement by $d$. Then

$$
 \boxed{\quad
     \beta(U,V\mid\mathcal E)
          \le C_{m,w,q}(1+r)^4\exp(-c_{m,w,q} d),\qquad
                   c_{m,w,q}>0 .\quad}                            \tag{1}
$$

Here $\beta$ is [mean conditional total variation](posterior-screening.md#8-uniformity-over-tests-of-the-joint-data). The constants work for all such arrays, independently of the period and of the finer cutoff on their tails. Take $r+d$ below a quarter period for the box convention. The observed complement can be used as a parameter in the tests. In particular there is no prefactor for the number of tubes outside the starting box.

The spacing between tubes permits a separation of two different issues. We pay the actual, possibly strong, couplings along each tube by positive probabilities of cuts in a sufficiently long segment. To move transversely between tubes a connection must use either a rare geometric event or a weak part of the interaction. The separation is chosen only after paying for the longitudinal cuts.

## 1. Signs and witnesses

Take two conditional samples at common exterior. Use time distance from the center of the inner box and fold the native time circle there. Divide the line of distances into intervals of lengths between $L$ and $2L$, where $L$ is a sufficiently large fixed integer depending on $m,w,q$. Let $H$ be a large integer to be chosen **after** $L$, and require $S_0\ge100 L H$, $w<L/10$. The period can be taken above a fixed multiple of these lengths. Each exchange sign $i$ has a tube center $x_i$ and a folded interval index $n_i$. As in [tube §1](tube-rate.md#1-making-the-sign-problem-one-dimensional), the simultaneous sign weight is $W(\xi)=p(X^\xi)p((X')^\xi)$ on each orbit, and is invariant under global reversal. For two distinct signs put

$$
    R(i,j)=\max\left(|n_i-n_j|,\thinspace 
                           \lfloor d_{\rm sp}(x_i,x_j)/L\rfloor\right).
$$

If $R=1$ the signs are adjacent on one tube. There are at most $C(1+t)^4$ signs with $R(i,j)\le t$, by packing. For $R\ge2$ the native separation of the two active sets is at least $c L R$, including in the folded direction. The log mixed differences obey $\Delta_{ij}\le C_m qL$ for every pair by changing just one sign.

We give precise conditions for a stronger bound. As in [tube §2](tube-rate.md#2-a-common-marking-for-arbitrary-sign-assignments), use the union of the two original small-cell markings, and add every small cell incident to an elementary plaquette touching two variable signs. The additions occur only at cuts along each tube since distinct tubes have no common plaquette. Each cut in either orientation contributes at most $Cq$ small cells. For $k$ connected large cells of side between $b=\lceil\widehat\beta_m^{12}\rceil$ and $2b$, the number of deterministically added cells they meet is at most

$$
                           C q(1+k b/L) .
$$

Indeed visit their centers by a path of length at most $C k b$. Distinct cuts in the folded grid or on different columns have spacing at least a constant times $L$ up to the small collars, with at most two physical images of a folded cut. Take $L$ large compared with $bq$ and $w$. Thus any violation of the large-set sparsity condition at separation $\ge c L R$, $R\ge2$, needs at least $k$ random marks in some set of $k\ge c' L R/b$ connected large cells. As before all hybrids obey the common marking.

If any such set with $k\ge c' L/b$ starts at $i$, take the maximum such $k$ and assign $i$ the integer radius $r_i=A(1+\lceil k b/L\rceil)$, with $A$ sufficiently large. Use zero if there is none. For $R(i,j)\ge2$ and $R(i,j)>r_i$ we have

$$
                           \Delta_{ij}\le e^{-K R(i,j)} .          \tag{2}
$$

This follows from [stopped interaction (4)](stopped-interaction.md#3-exchanging-two-large-sets-of-links) rooted at the one set of at most $4 qL$ links, for any values of the other signs. We can demand a sufficiently large fixed $K$ by taking $L$ large before fixing $H$.

Use boxes about the sign sites with folded time radius $C r_i$ in interval units and transverse radius $C L r_i$ in native units, the fixed factor chosen to contain all witnesses. As in [tube (3)](tube-rate.md#2-a-common-marking-for-arbitrary-sign-assignments), the probability of prescribed positive radii on any list with disjoint such boxes is at most

$$
                             e^{-K\sum r_i}.                       \tag{3}
$$

The choices per starting site cost at most $C_m q L$, the choices of connected sets and their marked witnesses at most $(C b^4)^{Ck}$. Disjoint boxes have disjoint underlying small cells. The simultaneous marking estimate is applied **once** to the whole list. Increasing the fixed geometric box factors is harmless. One may use the bound for a prescribed list of exact radii and sum those radii afterwards. The probability is over the actual two copies, prior to sign averaging.

## 2. Open pieces with controlled range

Order all signs with increasing time order within each tube. Telescope the log weight by inserting one sign at a time into the all-positive configuration. For the term at $i$, start with its singleton difference, then insert the earlier signs into that difference in increasing order of $R(i,j)$, breaking ties deterministically. Each added term is a mixed difference for $i,j$, evaluated with an assigned subset of earlier signs variable. Its support is contained in the signs at distance $R(i,\cdot)\le R(i,j)$ together with $i$, and its supremum is at most $\Delta_{ij}$. If $R(i,j)< H$ it uses only the same column, in the interval ending at $i$ and beginning at $j$. For $R=1$ it uses just the adjacent pair. Average term by term with global reversal of all signs. This keeps the total log, makes every term even on its own support and leaves only constants at singletons.

Use [the nonnegative expansion](tube-rate.md#3-positive-interval-expansion-of-the-sign-law) on each term. Given the signs, term choices are independent and an open term can be dominated by a uniform random variable with threshold $1-e^{-2\Delta_{ij}}$. For each adjacent pair use a distinct independent variable and the deterministic upper probability $1-p_0$, where

$$
                       p_0=e^{-C_m' q L}>0.
$$

For each nonadjacent term at $i$ with $R\le r_i$ include its entire possible range. Otherwise use independent upper probabilities $2e^{-KR}$ by (2). Let $p_i$ be the maximum of $r_i$ and the largest $R\ge2$ selected by these latter independent upper variables, using zero if absent. We may sample the upper variables also for the already included ranges. The adjacent variables are independent of all these bounds. There is a disjoint-box estimate

$$
           \Pr\{p_i=a_i\ \text{at the listed sites}\}
                              \le e^{-K'\sum_i a_i}                \tag{4}
$$

for prescribed $a_i>0$ with disjoint enlarged boxes as in §1. To prove it assign each maximum to a witness or an independent choice. In the first case use (3) on the sublist with exactly those radii, in the other use the polynomial count of sites at range $a_i$ times $2e^{-K a_i}$. Summing the assignments leaves $K'$ as large as needed after choosing $K$. Whenever $p_i<H$ the nonadjacent pieces from $i$ can all be covered by the same-column interval of radius $p_i$. Larger pieces can be covered in the full four-dimensional geometry. Bounding these regions from above never removes an actual connection.

## 3. Longitudinal cuts and transverse connections

Tile the folded time grid into segments of between $H$ and $2H$ small indices. In space take tiles with native sides between $L H$ and $2L H$. At most one tube center lies in any spatial tile. A tile below refers to this four-dimensional coarse grid, and its distances are in grid indices. Use the same convention of absorbing shorter periods into fixed constants. Call a range small if $p_i<H/1000$, decreasing this fraction by a fixed geometric factor if necessary for the witness margins. It then uses only a single column. Put two kinds of balls on the coarse grid.

* For each nonsmall range add a ball centered on its tile of radius $A'(1+\lceil p_i/H\rceil)$, large enough to contain the entire possible sign support, all witness boxes and a collar of two tiles. Call these the large-range balls.
* In an occupied tile consider the internal cuts in the middle half of its time segment. Mark the tile if **none** of these cuts separates the column when using all small ranges and the independent adjacent upper variables. Add a ball of a fixed radius about each marked tile, including its one-tile collar and all the small-range witness boxes that can be used in the test. This is decided without using the large-range pieces in the cut test.

For any required large exponent $K_0$, the probability of a prescribed list of disjoint balls of either type is at most

$$
                          \exp[-K_0\sum_\nu R_\nu]                \tag{5}
$$

for their coarse radii $R_\nu$, once the constants are chosen in order. Here and below a probability of a list means occurrence, without restrictions on unlisted balls.

For the first type each specified coarse center gives at most $2H$ possible fine sign centers, with range at least $c H R_\nu$. Use (4) and sum over those ranges. The resulting exponential in $H R_\nu$ pays the choices and the desired bound. For the second type, first consider the possibility that small ranges cover at least $H/8$ cuts of the specified middle segment. Choose a disjoint sublist of their enlarged witness boxes in descending size. The enlarged boxes on a single column correspond to intervals with a fixed factor increase in radius. Their triples with another fixed enlargement cover the original choices, so the sum of the selected radii is at least $c H$. For total radius $p$ there are at most $C_1^{H+p}$ choices of the starting indices and the ordered radii by the interval count of [tube §4](tube-rate.md#4-finding-a-cut-with-a-positive-rate). Use this selection for each such tile on a disjoint list. The witness boxes in the entire selection are disjoint, and (4) gives an exponential cost in $H$ per tile after the count. In the other case at least $H/4$ of the middle cuts, for large $H$, require their own adjacent variable to open. After conditioning on the small and large range bounds, the cost is at most $\exp(-p_0 H/4)$ per such tile. The cuts are distinct. These bounds combine on the whole list using disjointness of the larger enclosing balls, or Cauchy–Schwarz between the two types with an additional factor two in the requested exponents. Sum the possibilities. Choose $K,K'$ in §§1–2 large enough for the fixed geometric counts, then take $H$ sufficiently large compared with $1/p_0$. This proves (5). In particular $p_0$ need not be close to one.

If an open component joins two signs far apart in the coarse grid, the balls just constructed, enlarged by a further fixed number of tiles, have a connected chain reaching between fixed neighborhoods of those signs. To see it, split an open path into pieces using large ranges and the intervening runs of purely single-column steps. Each large piece lies inside its assigned ball. Every complete intermediate time segment traversed by a single-column run has no free middle cut, so carries a ball of the second type. Only the two partial segments at the ends of the run can be missed. If a run crosses no entire segment it covers at most two consecutive tiles. These observations give the claimed connected chain, also if either end of the run uses a large piece or if the path returns along its column.

The probability of such a connection from a prescribed tile to grid distance $l$ is at most $C e^{-c l}$. Indeed take a greedy disjoint selection of the original balls of the connected chain. Their fixed enlargements contain a chain covering this distance up to fixed margins. As in [the random partition estimate](exchange-signs.md#2-a-random-partition), a simple chain of such enlargements has total original radii at least $c' l$ and there are at most $C_2^p$ choices with total radius $p$ from the initial neighborhood. This uses the four-dimensional polynomial count for each next center, also on the folded torus. Apply (5) with $K_0$ larger than this exponential price and sum in $p$. No independence between different tubes in the Gibbs law was assumed.

## 4. Returning to the original probability

On a fixed orbit the conditional weight given the open pieces factors over their components. Global reversal on any one component preserves its factors. When no component meets both test sets, reverse every component meeting the second test. This proves cancellation for the product of odd differences and for the joint-law test of [posterior screening §8](posterior-screening.md#8-uniformity-over-tests-of-the-joint-data). The conditional error is bounded by the connection probability in the upper construction. A region meeting the radius-$r$ box occupies at most $C(1+r)^4$ possible starting tiles. For separation $d$ the two sign supports are at coarse grid distance at least $c d/(LH)-C$ since we folded at the time center of that box. Counts inside a tile and the fixed transverse width only affect the constants. The average bound from §3 proves (1).

The same estimate holds in the [infinite stopped process](fixed-stress.md#2-passing-to-one-lattice). Here are details accounting for the unbounded conditioning. For finite tests leave only columns with centers in a large finite spatial box and only a long finite interval of times eligible for ordinary signs, including the desired near and far finite tests. Outside these columns, continue to keep the exterior data common through a transverse collar wider than $100LH$ and as far in time as the chosen end layers. Use a single terminal sign on all data beyond a still larger **finite** observed region, including any active columns omitted from the ordinary signs. For example take ordinary centers within radius $P$ of the origin and times of absolute displacement at most $P$ rounded to the interval ends. Keep the inactive complement in a box of radius $2P$ common. All other varying coordinates use the terminal sign.

For a sign at distance $l$ from the boundary of the ordinary region in coarse tiles the native distance to the terminal data is at least $c l L H$ up to a fixed tile loss, by the separation of centers, the time cutoff and the outer observation margin. Treat the terminal variable as one further argument in each earlier-sign difference of §2, ordering it before all the ordinary signs in the initial telescope and inserting it in each subsequent distance order at its distance to that boundary, measured in small units. Use the actual minimum distance in units of $L$, rounded down, allowing a fixed factor reduction to cover the time and spatial widths. A term reaching it is bounded by the same large-set estimate rooted at the single ordinary site, with no terminal volume factor. Every new deterministic marking still touches a near-end ordinary tube layer, since the free data outside all move together. Consequently (3)–(5) and the connection estimate hold until first contact with a fixed boundary collar. The nearest terms there may be included without any bound. For the small ranges away from the boundary the one-column cut test is unchanged. For long pieces the added argument costs only one more choice. A connection via the terminal must first reach the collar or have a large-range ball reaching it, at cost exponentially small in the distance from the inner box.

Now the conditional estimate is on finitely many observations. Pass to the limits by uniform convergence of their densities with positive lower bounds, then exhaust the exterior by taking $P\to\infty$ as in [tube §5](tube-rate.md#5-conditioning-in-the-infinite-stopped-field). Conditional expectations on finite boxes converge in $L^2$. The total variation assertion follows by taking finite tests and using density of the cylinder algebra in $L^1$ of the sum of the two tested laws.

## 5. A positive contribution at nonzero spatial density

In the [fixed stress comparison](fixed-stress.md), (1) gives a positive exponential rate for the conditional covariance of the two stopped readings, uniform now in the number of columns. To apply it localize each function to a quarter of the separation, use the bounded fourth moments to truncate at a small exponential height and absorb the polynomial volume of the near observation. This is the argument of [tube §6](tube-rate.md#6-application-to-the-stopped-stress). Thus, writing $P_{\rm out}$ for projection onto the common exterior and taking transverse sets independent of time,

$$
      \left|C_j-\mathbb E[(\Theta\tau_{ju} P_{\rm out}d)P_{\rm out}d]\right|
                              \le C' e^{-\gamma j u},
                                  \qquad \gamma>0 .               \tag{6}
$$

Use all orientations inside prescribed spatial cubes with time-invariant and time-reflection-invariant link sets. The constants can depend strongly on the fixed $m,w,q$.

Choose $w,q$ large enough to contain the [local variation boxes](stress-response.md#1-two-local-fields-with-different-readings) along a column through the origin. Put columns on a spatial subgrid of the $h$ grid with spacing above $S_0$. Their fraction is strictly positive in growing volume. Besides (6), the projected reading has squared norm at most $(1-c_{m,h})\|d\|^2$ by [stress response (6)](stress-response.md#4-a-direct-loss-in-conditional-prediction). This removes a nonzero fraction while keeping every projection and comparison on the same true measure.

One can also cover **all spatial placements** by a finite collection of translates of this array. Color the $h$ grid in space by residues modulo a fixed integer $k$ large enough for that spacing. Use the $k^3$ shifted arrays separately. For any spacetime sum $F$ of translated differences, let $P_a$ be the projection to the exterior of the array of color $a$. Then

$$
                  \frac1{k^3}\sum_a\|(1-P_a)F\|^2
                                    \ge c'_{m,h,k}\|F\|^2 .        \tag{7}
$$

Write $F$ in the undifferenced readings. In the proof of [stress response §2](stress-response.md#2-simultaneous-control-of-all-translated-coefficients) sum the lower estimates over **all** colors first. Equivalently assign to each color the localized diffusion tangent of [§4 there](stress-response.md#4-a-direct-loss-in-conditional-prediction) on just its selected test boxes. Their numerators $\langle F,A_{I_a}F\rangle$ are nonnegative and sum to at least a fixed positive multiple of the total coefficient square. Their denominators $\|A_{I_a}F\|^2$ are each bounded by a fixed constant times that same square. Apply Cauchy–Schwarz to the sum and use the upper bound on $\|F\|^2$. The local conditional test passes to the limit before using the larger array of each color. This argument does not require the other colors to have zero coefficients.

The remaining step is to propagate a positive contraction through successive observations on different arrays. The average (7) is on the original spacetime span. Iterations may produce additional functions of the exterior, and their control is still needed for a positive common physical edge.
