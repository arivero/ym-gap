# Screening arbitrary nonlinear observations in a Wilson step

**Working derivation · Astra 6.3**

We want to carry the boundary prediction through the high levels even when it depends nonlinearly on many links. The [source-polynomial estimate](conditional-screening.md) treats the marked field family. Here we prove a different estimate with the **supremum norm alone** on the two observations. The support prefactor counts positions and the rate is positive uniformly in the torus size. The input field at an intermediate step has the actual marginal, including the signed corrections.

## 1. Statement

Consider the step from level $i$ to $i-1$, writing $Y=U_i$, $W=U_{i-1}$, $B=\widehat\beta_i$ and $D=\lceil B^{32}\rceil$. Distances in this note are in **output** sites unless specified otherwise. Use the high-level choices of [iterated seams](iterated-seams.md), [conditional screening](conditional-screening.md) and [stopped interaction](stopped-interaction.md) at every sufficiently high level. All the demands are at fixed orders. There is no higher-order stress match in this one-step argument.

Let $F$ be any bounded gauge-invariant function of $Y$ with projected support $S$. We can also use a function invariant under just the tree gauges fixing the output roots. Let $s$ count tiles of side between $D$ and $2D$ meeting $S$, with a fixed tile collar. For an observation distance $d\ge C D$ keep $\mathcal A$ equal to all $W$, or to the $d$-neighborhood in $W$ of $S$. Let $G$ depend on $Y$ outside projected distance $2d$ with the same gauge convention, and on any $W$ values. Then

$$
     \boxed{\quad
       \mathbb E|\operatorname{Cov}(F,G\mid\mathcal A)|
            \le C (1+s)^C \|F\|_\infty\|G\|_\infty e^{-c d/D}.
       \quad}                                                     \tag{1}
$$

In the local conditioning version $G$ may use all the *unobserved* $W$. As usual we require room for the margins in the torus. Empty regions contribute nothing. In particular with $H(W)=\mathbb E[F\mid W]$,

$$
       \|H-\mathbb E[F\mid W\text{ within }d\text{ of }S]\|_2^2
                         \le C(1+s)^C\|F\|_\infty^2 e^{-c d/D} .    \tag{2}
$$

Use $G=H$ in (1). The mean conditional covariance is this squared norm by orthogonality. The constants are independent of $i$, the finer cutoff $n\ge i$ and the volume on the admitted high tails. Only the explicit length $D$ grows. The present statement strengthens the range of [iterated seams (2)](iterated-seams.md#1-one-step-on-the-effective-measure).

## 2. Failure pattern in two copies

Take two samples of $(Y,W)$ conditionally independent given $\mathcal A$. Use [the one-step tree gauge](joint-blocks.md#1-independent-integration-coordinates-on-the-joint-law) in each sample and write $Y_e=Z_e(\mathscr L W)_e$ on independent non-tree coordinates. Tree links are identity. The reference measures on the $Z_e$ are product Haar and the other free coordinates are the unconditioned $W$ links. The original marked functions are read on these coordinates. Sum over the frame and bond choices with their original shared outcomes.

Record failures in **either** copy, separately at each relative variable and plaquette, for a relative link outside the log ball of radius $\delta$ or a bottom plaquette of chord larger than $\delta$. Use $\delta=t_i/d_i^{30}$ with $d_i$ the enlarged one-step stencil bound of [iterated seams](iterated-seams.md#the-two-copies-have-small-separated-groups-of-failures), increasing the fixed power or the constant as needed there. In particular $\delta<d_i^{-80}$, $d_i=\varpi_i^{o(1)}$, and $C\delta$ is strictly smaller than the threshold $1/l_0^2$ of the small cells in [the repair](patch-repair.md#1-filling-a-marked-region). Here $l_0\le B^{1/4+o(1)}$ in **input** units. A fixed sufficiently large collar of any failed test is allowed. All the tests are invariant in the tree-fixed coordinates up to the residual root conjugations. The probability of simultaneous failures at $k$ distinct prescribed bottom positions costs at most $\exp[-k\varpi_i^{2-o(1)}]$ by the simultaneous witness proof of iterated seams. That estimate precedes its finite-volume union bound and is uniform in the period.

Make one list $\mathcal M$ of potentially marked **input** cells by including every small cell with a failed test in either copy within the fixed neighborhood needed for its plaquettes. More explicitly, include a cell if any relative variable in one of its plaquettes fails or any $W$ plaquette needed to test a lifted square there fails. Include the incident read neighborhoods. The probability that $k$ specified small cells belong to this list is at most

$$
                          \exp[-k\varpi_i^{2-o(1)}].              \tag{3}
$$

Indeed $L_i\ll l_0$ on the slow tail. Each witness position serves a bounded number of small cells and the number of possible witnesses per cell is polynomial in $B$. Pass to a separated fixed fraction of the cells and apply the preceding joint probability estimate.

Everywhere outside this list the plaquettes of $Y$ have chord at most $C\delta$ even if the relative coordinates passing the tests are varied independently within their balls. The product of lifted links around a plaquette is the identity or one bottom plaquette, up to orientation and conjugation. This proves the bound by the chord inequality and leaves strict slack. The same list works for exchanges of any of the frozen relative coordinates between the two lines, with all the unconditioned $W$ exchanged together. No good coordinate is exchanged with a failing coordinate from a different **position**. A bottom plaquette through a conditioned link and a free link always has one of the two original values because all free $W$ change together. These observations will keep the domain a product in the active variables.

## 3. Large cells, tiles and active variables

Use $b=\lceil B^{12}\rceil$ and the large cells of [screening §5](conditional-screening.md#5-sparsity-along-a-connection) in **input** units. Their connected sets are called dense when they meet more than twice their number in members of $\mathcal M$. Independently tile the output lattice by intervals of lengths between $D$ and $2D$ in each coordinate. Use grid distance in tile indices. A tile has preimage diameter at most $C L_i D$ in the input. All polynomial counts in this proof are allowed by (3).

Draw the following grid balls and form groups by joining adjacent or intersecting balls.

* At each tile containing any failure draw a ball of radius four.
* At any tile at which a dense set of $k\ge B^3/C_{\ast}$ large cells meets its input preimage or one-large-cell collar, take the largest such $k$ and draw a ball of radius $A(1+\lceil k b/(L_i D)\rceil)$. Here $C_{\ast},A$ are large fixed geometric constants. Keep the larger radius when both rules apply.

The balls satisfy the [disjoint witness estimate](exchange-signs.md#2-a-random-partition) for any sufficiently large fixed probability exponent on the high tail. Indeed the witnesses lie strictly inside the balls after the enlargement by $A$, which can be fixed independently of the level. Distinct disjoint balls can therefore use disjoint failure lists. The count of possible starting cells, failure sites or individual witnesses in one tile costs fixed powers of $B$. The count of dense sets of size $k$ through a starting position and their marked witnesses costs at most $(C b^4)^{Ck}$. A single large radius in the second rule requires $k$ at least a constant times that radius. For a list use (3) and its proof together with the prescribed direct failures from the first rule, on the one combined disjoint list. The event cost beats these counts and the position powers for every chosen exponent. This is the same counting as in [corridor §4](corridor-screening.md#4-paying-for-the-random-groups), with the smaller lower threshold $B^3/C_{\ast}$ in place of a prescribed corridor width. In particular the size of the *entire* lattice does not enter.

Freeze every relative coordinate projecting into the drawn balls. Also freeze a set of inner tiles covering the support of $F$ with a tile collar, and an outer terminal starting at distance about $d/2$ from $S$, including all unconditioned $W$ with a buffer of at least two tiles. Adjust the boundaries by whole tiles. We can require the two terminals to have index distance at least $c d/D$ by the margin in §1. The latter terminal includes all variables used by $G$ apart from common parameters. The **active** coordinates are the remaining unfailed relative log variables in their small balls. Their entire domains, in both copies, are products of these balls. A frozen coordinate next to an active row still satisfies the small bound in both copies, and all $W$ in these rows are common.

The pattern here is fixed by the paired failure data, not by the subsequent choice of a particular filling or sign. There are two deterministic consequences of the ball rules.

1. At every active site there is a clear neighborhood of radius at least $B^{15}$ in input units with the above small-plaquette bound. At that site all connected sets of large cells of size at least $B^3/C_{\ast}$ through the tile or its stated collar obey the sparsity bound. This suffices for all the [large-set estimates](stopped-interaction.md#3-exchanging-two-large-sets-of-links) rooted there at distances at least $B^{15}$. Fixed additional small cells at a remote test link are harmless, by using $3k$ in place of $2k$ and increasing the fixed constants. The large-set argument allows this change.
2. At two frozen tiles in different ball groups at index distance $l\ge2$, any connected set from the first large enough to violate the sparsity requirement at their input separation would have drawn a ball joining the two. The same holds for a frozen tile to the outer terminal unless its group reaches that terminal or its one-tile collar. Indeed the input separation for nonadjacent tiles is at least $c L_i D l$ and a connected set of $k$ large cells has diameter at most $C k b$. Choose $A$ sufficiently large. We shall merge the entire inner terminal as one group, including touching balls, and stop at groups touching the outer terminal. Thus weak steps between distinct nonterminal groups need this conclusion only at nonadjacent tiles.

## 4. The actual density on the active domain

Write $p_i(Y)$ for the true incoming density. It is smooth positive from the latest product noise or the bare action. Its partial log derivatives in any fixed list of link directions are bounded by a fixed polynomial in $B$ as in [stopped interaction §2](stopped-interaction.md#2-conditional-response-and-the-hessian). For an active input link $e$ and any remote link $f$ with native separation $d'\ge B^{15}$, the argument for the four-point ratio gives

$$
             |(\nabla^2\log p_i)_{ef}|\le C B^C e^{-c d'/b}         \tag{4}
$$

on the entire active domain. For an active direction and a change of **any frozen set** beyond that distance one also has

$$
       |\nabla_e\log p_i(Y')-\nabla_e\log p_i(Y)|
                                    \le C B^C e^{-c d'/b} .       \tag{5}
$$

In (5) $Y,Y'$ are hybrids differing by the indicated exchange, with common active coordinates. Apply [stopped interaction (4)](stopped-interaction.md#3-exchanging-two-large-sets-of-links) with $U$ consisting of $e$ alone and the other set the entire change. The common marking is valid for both. Take a small forward difference at $e$ and use the smooth total-density derivative bound for the error. For (4) do the same with a single remote link, allowing added marking there for the arbitrary small changes at that link. In both cases steps $e^{-c' d'/b}$ with a sufficiently reduced constant preserve the claimed exponential. The estimates are uniform on the good active domain with its slack. The use of almost-everywhere representations is justified by first taking the finite comparison on typical fields, using Fubini under the finite-coordinate changes and then smoothness in the active arguments. In tree coordinates one may restore independent internal gauges for this assertion. The link perturbations at the chosen directions have the same bounds after the fixed gauge changes. All bounds take suprema over their Lie directions.

For input links $f$ within $B^{15}$ of an active $e$ there is the following local Hessian calculation. Keep the unmarked regular and curvature terms through cover $B^{12}$, and the transported squares through path length $B^{12}$, retaining the selectors. Every such term at $e$ has range below $B^{14}$, hence is strictly on its good branch. The omitted bulk terms in one-link oscillation cost at most $e^{-c B^{10}}$ by the hit and path budgets. For the signed sum, the oscillation of its log on changing $e$ slightly with all these neighborhoods still good is at most $C e^{-c B^3}$. To see this compare two activation expansions at the same marking. In their difference every noncanceling term must have some component reading the change, possibly through a repair dependency. No group lies within $2B^{15}$ of the active site on these tails, since the four-tile failure collars have much larger radius. Every gas atom requires an actual flag group. Thus such a component must connect $e$ to that distance. Use the inclusion-exclusion and complement ratios of [stopped interaction §3](stopped-interaction.md#3-exchanging-two-large-sets-of-links) with one tag, selecting a nonempty family of components reading $e$. On deleting all such components the two expressions agree. The same proof works after a small variation at the nearby $f$ within the slack. This bound uses the sparse event at $e$ only and $B^{15}/b\asymp B^3$.

Now take a two-slot difference quotient at step $\exp(-B^2)$ including also repeated active directions when needed. The third derivatives of the total log and of the retained local formulas have fixed polynomial bounds. Thus the active Hessian of the true log differs from that of the retained terms by at most $e^{-c B^2}$ per nearby block. This argument never differentiates the hard masks or an individual forced term. No estimate on the total discarded exponent on the torus was used.

Sum the actual sampling likelihoods before computing the active potential. Where a predictor row sees an active coordinate it is in its deterministic analytic chart, with all possible nearby site frames on that branch. The surviving nondeterministic choices involve only frozen arguments. More explicitly, outside the one-step patches of failures the relative links and lifted field give the small-chart bounds of [joint blocks §2](joint-blocks.md#2-local-tests-and-the-small-chart). Any candidate for a nondeterministic frame or bond therefore lies in the prescribed failure collars. Sum the shared choices with their likelihoods there. Connected parts of this sum use just one ball group each, or the outer terminal and its touching group. Their weights are positive since the final noise is positive and the sampling laws have mass one. No variation of the active variables is present in those factors, and they have no mixed change between different nontouching groups. This grouping uses all **possible** nondeterministic locations, so it remains valid at every hybrid. It avoids treating zero tag probabilities as positive densities.

For the total active potential $\mathcal V$ in negative log convention include the Haar chart factors. At every allowed choice of the frozen data its Hessian on the product of active log balls satisfies

$$
          \mathcal V''\ge B^{1-o(1)} I,\qquad
             \sup_e\sum_f |(\mathcal V'')_{ef}|\le B^{1+o(1)} .     \tag{6}
$$

Indeed use [the local coercivity proof for the actual marginal](iterated-seams.md#uniform-convexity-of-the-active-integral) for the retained terms. The direct plaquette and measured discrepancy squares control the active variables in the tree gauge, the other derivative squares are nonnegative, and the terms with an undifferentiated small curvature and the nonquadratic remainders cost less than that coercivity. All relevant active rows stay in the same charts. The nearby Hessian error just proved remains exponentially small even after counting the $O(B^{60})$ nearby sites. Sum (4) for the distant part. This gives (6) on a torus of arbitrary volume. Change to log coordinates in (4)–(5) at an active link by the bounded coordinate differential. The diagonal conversion term for (6) is already included by taking the comparison differences in that chart.

## 5. Integrating out the active variables

Give one sign to each frozen tile outside the outer terminal and one sign $*$ to the entire outer terminal including all free $W$. A sign chooses whether the corresponding frozen coordinates are exchanged. The common conditioning, the union of failures per tested position, and the domains of the active integrals do not change under these permutations. In particular every failed-test pair stays at its own position, and the bottom tests either stay common or move with the one terminal. The weight of the signs at a fixed unordered pair of frozen data is the product of the two active partition integrals. It is strictly positive and invariant under reversing all signs. All frozen Haar factors can be taken with respect to the original product Haar measures. The sign averaging is justified by the same finite permutation of the integration coordinates as in [corridor §2](corridor-screening.md#2-exchange-signs-of-a-conditional-pair).

For two ordinary signs in different groups, or a nonterminal sign and $*$, use index distance $l\ge2$ as in §3. We show that the maximum mixed change of the **logarithm of the sign weight** is at most

$$
                             C e^{-c B^{16}l}.                    \tag{7}
$$

We give the argument for one of the two integrals. Use the full four logarithms of the positive integrands at fixed active variables. Interpolate the four potentials by their bilinear weights on the unit square. This is a convex combination of potentials, so (6) and the spatial Hessian bounds are preserved. For their log partition function the mixed derivative is minus the expectation of the mixed change in the potential plus the covariance of its two first changes. This identity differentiates finite sums of fixed potentials on one compact product domain. It requires no continuous path between rough frozen arguments.

The direct mixed change is small by [the large-set inequality](stopped-interaction.md#3-exchanging-two-large-sets-of-links) and §3. The first changed support is at most one tile of input links, hence has polynomial size in $B$. The terminal change can have unlimited size. A change of an unconditioned $W$ alters its copied crossings in the outer region only. The other parts of the potential have local range or are confined to the frozen groups just described.

Use the [weighted Neumann estimate](coarse-seams.md#3-integrating-out-the-active-variables) for the covariance with exponent $\theta=B^{-16}$ in bottom distance. The conjugated Hessian error on the near part has row sums at most $B^{1+o(1)} O(B^{-2})$, using range at most $B^{14}$, or $B^{1+o(1)} O(B^{-1})$ even if kept up to $B^{15}$. On the far part use (4) with the weight, still summable and exponentially small beyond $B^{15}$. The finite density of active sites per bottom position is $B^{o(1)}$. Thus the weighted change is absorbed by the Hessian lower bound. The product-ball boundary terms have the same nonnegative sign as in the Neumann proof.

Specifically let $U,V$ now denote the first and second changed spatial regions in bottom coordinates, enlarging by the fixed stencils. Their distance $d'$ is at least $c D l$. If $F_1,F_2$ are the two interpolated first changes, their active derivatives have polynomial bounds and decay as $C B^C e^{-c\thinspace {\rm dist}/b}$ beyond $B^{15}$ from their respective regions by (5) and the local likelihood terms. Take the weight $W_e=\exp(\theta\thinspace {\rm dist}(e,U))$. Then

$$
    \|W d F_1\|_2\le C B^C,\qquad
    \|W^{-1}d F_2\|_2\le C B^C e^{-\theta d'/2}.
$$

For the first sum use that $U$ is just one tile. For the second, $\operatorname{dist}(e,U)+\operatorname{dist}(e,V)\ge d'$ leaves at least half the weight available for summation about $U$, using the derivative decay away from $V$ and $\theta B^{15}\le1$. Thus there is no factor for the size of the terminal. The weighted Poisson identity bounds the covariance by the product of the displayed norms times twice the inverse coercivity. Integrate over the unit square. Since $\theta D\ge B^{16}$, decreasing the fixed exponent absorbs every polynomial and proves (7) for both integrals together.


## 6. The inner set and the sum over paths

Use the [exchange-sign estimate](exchange-signs.md). Its deterministic proof uses only the mixed log differences between different groups. Combine all inner tiles into one starting group, merging the components of any balls touching or adjacent to them. Other groups are the components of the remaining balls. Declare contact with the outer terminal or its one-tile collar terminal. An inner group already reaching that collar is treated as an immediate terminal. By construction any two frozen tiles in different groups are nonadjacent, except at the terminal where no estimate on the final contact is required. Hence (7) permits the weak-step weights there with a common sufficiently small coefficient and exponent one.

We record the change in [the counting argument for the random partition](exchange-signs.md#2-a-random-partition) for the possibly large initial set. Let $p$ be the greatest distance from a site of the starting group to the set of its $s$ prescribed tiles. The group has at most $C s(1+p)^4$ sites. To witness $p$ greater than a fixed constant take just one of the attached ball components reaching to that distance. The greedy disjoint-ball argument gives a chain of total radius at least $c p$ starting near one of the $s$ tiles. Thus the joint probability bound (4) there for the other distinct groups acquires at most a factor $C s e^{-c' p}$ for this requirement, with a large $c'$ available on the tail. The selected balls in this chain are disjoint from all later selected chains at other groups. There is no need to specify every ball touching the initial region. This remains true if the prescribed tiles are disconnected.

For the first exit, the squared group size and the number of choices of exit site together cost at most $C s^3(1+p)^{12}$. Use distance to the initial **set**, so traversing the group costs at most $p$ toward the required separation, regardless of its diameter. If the starting group reaches the terminal the same chain estimate applies without an exit. The exponential sums of [exchange signs §2](exchange-signs.md#2-a-random-partition) therefore give at most $C(1+s)^C e^{-c d/D}$ for the mean path bound. We use the joint probability of the witnesses under the two true marginal histories. No independence of signs or of the two conditional copies without their common data has entered the count.

Finally the two observations are functions of the frozen terminals. After the active integrals their product difference has the form used in [corridor §2](corridor-screening.md#2-exchange-signs-of-a-conditional-pair). Apply (2) of the sign estimate and average the absolute bound. This proves (1), and hence (2), for any bounded observations in §1. The proof uses large-field probabilities only under the true law. Even if an exceptional component occurs somewhere in a large torus, it is the cost of a path from the specified region that matters.

## 7. Localizing an exterior observation

We also need the reverse placement. Suppose $G$ is supported on $Y$ at projected distance at least $2d$ from $S$. Retain all $W$ outside the $d$-neighborhood of $S$, denoting these data by $\mathcal B$. Then

$$
      \|\mathbb E[G\mid W]-\mathbb E[G\mid\mathcal B]\|^2
               \le C(1+s')^C e^{-c d/D}\|G\|_\infty^2 ,            \tag{8}
$$

where $s'$ counts the tiles of the enlarged hole, including a fixed tile collar. The price is independent of the volume of the support of $G$.

Here is the change to the proof of (1). Bound the mean absolute covariance of $G$ with $H(W)=\mathbb E[G\mid W]$ given $\mathcal B$. Take the inner terminal to include the whole unconditioned $W$ region, and freeze its $Y$ variables through a collar of two tiles, so all active stencils still have common $W$. Start the outer terminal at distance about $3d/2$ from $S$. Give the unconditioned $W$ and the inner frozen region **one sign**, preserving the paired bottom plaquette tests. Every active argument and every other frozen tile is treated as before. In this application the first observation $H$ reads only the inner sign and the common data. The other reads only the outer terminal and common data.

Between this inner sign and a single nonadjacent frozen tile in a different group, root the mixed log estimate of §5 at the single tile. Its size, rather than the size of the inner region, enters the estimate. Use minimum distance to the inner region. Counting the sites at a given distance from it costs at most $s'$ times the corresponding single-tile count. The direct interaction with the outer terminal uses the inner set as the first region. It costs a further factor polynomial in $1+s'$ in both the direct mixed estimate and the two weighted gradient sums. In the latter calculation sum the exponential about each inner tile before adding. For the smallness condition in [stopped interaction (4)](stopped-interaction.md#3-exchanging-two-large-sets-of-links), one may first restrict to $1+s'\le \exp(c_2 d/D)$ with fixed sufficiently small $c_2$. Otherwise (8) follows immediately from contraction with the displayed polynomial prefactor enlarged. The weak direct term still has an exponential bound with a polynomial price **only at this first step**.

In the oscillation recursion telescope the changes in the first group using the one inner sign and the signs of its attached components. For the count use the number of tiles in that entire group, as in §6, including the $s'$ possible starting sites. Its removal also removes the special sign. All later steps use the ordinary bounds. This proves the covariance estimate with the stated polynomial and hence (8) by the same squared-error identity as in (2). The two localizations can now be [summed over the full high-scale chain](nonlinear-screening.md).

## 8. Uniformity over tests of the joint data

The estimate can be stated for distributions. For finite collections of the indicated link variables let

$$
      \beta(U,V\mid\mathcal A)=
       \mathbb E\|\mathcal L(U,V\mid\mathcal A)
            -\mathcal L(U\mid\mathcal A)\otimes\mathcal L(V\mid\mathcal A)
                                                         \|_{\rm TV}.
$$

Here $\mathcal L$ denotes a probability law, and total variation is in $[0,1]$. Take $U$ to be the inner input links and $V$ the outer input links together with the unconditioned $W$ links in §1. Then

$$
          \beta(U,V\mid\mathcal A)
                           \le C(1+s)^C e^{-c d/D}.                \tag{9}
$$

In the reverse placement of §7 the same assertion holds with $U$ the unconditioned $W$ in the hole, $V$ the outer input links and $s'$ in place of $s$.

Indeed test the difference with any measurable $0\le H\le1$ of both data sets and the common parameters. Before sign averaging the expression is the expectation of

$$
                       H(U_1,V_1)-H(U_1,V_2)
$$

on the two conditional copies. At each fixed pair of frozen data, the sign exchange makes this the terminal sign times a bounded function of the inner signs. It uses no intervening active coordinate. Hence the same path bound applies **uniformly** to the difference, without any sum over a basis of tests. Total variation of the joint laws including the common parameter is precisely the integral of the conditional total variations, by taking densities relative to their sum and the measurable positive part. This gives (9).

We may retain the raw links here. In the tree-coordinate change, keep also the independent Haar gauges fixing the roots. They do not enter the density or the active potential. The value of a link before tree fixing is recovered from its fixed value and the two corresponding vertex gauges. Freeze these extra independent variables in the observation regions and exchange them as part of the corresponding tiles or terminal. The fixed collar includes the endpoint locations. These permutations retain the product reference law and do not change the signs' conditional weights. If a link assignment in an intermediate comparison is on the tree slice, one can also undo the gauge with one common independent set of internal Haar variables for all four fields in the density comparison. Each full-link marginal then has a Haar density, link equality outside a changed set is preserved, and all plaquette and probability estimates are invariant. This justifies the full-measure comparison on the chosen slice.
