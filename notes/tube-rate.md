# A positive rate along a corridor of unrestricted length

**Working derivation · Astra 6.3**

**Extension.** The [array calculation](tube-array.md) now permits arbitrarily many parallel tubes at sufficiently large fixed separation, with a common conditional rate.

The [corridor estimate](corridor-screening.md) removed large interiors behind gaps between them. Here we permit an **uninterrupted active region** along the entire time direction. Its cross section may be arbitrarily large but must be fixed in the two physical limits. No hypothesis that successive time sections are weakly coupled is needed.

Work at one sufficiently high fixed Wilson stop $m$ on the unmodified trajectory. Let $\mathcal T$ be the set of stopped links allowed to vary. Assume at most $q$ such links start in any one native time layer, $q\ge1$. The shape can change with time and the set can wrap around the time circle. Keep all other links, denoting them by $\mathcal E$. If $F,G$ are bounded functions of active links at circular time distances at most $r_0$ and at least $r_0+d$ from time zero respectively, each also allowed arbitrary common dependence on $\mathcal E$, then

$$
     \boxed{\quad
       \mathbb E|\operatorname{Cov}(F,G\mid\mathcal E)|
                      \le C_{m,q}\|F\|_\infty\|G\|_\infty
                                                e^{-c_{m,q} d} ,
                           \qquad c_{m,q}>0 .\quad}                \tag{1}
$$

Distances here are native. The constants are independent of $r_0$, the period and the original cutoff. We can take $c_{m,q}\ge \exp[-C_m(1+q)^2]$ after increasing $C_m$. We also get the analogous bound in conditional total variation. In particular the interaction transmitted inside a tube with fixed physical transverse volume at this stop has a positive rate in physical time.

The law used in (1) is the true marginal, with its infinitely many possible support and flag terms. We prove (1) by counting the places where the assignment of two copies can change. A positive probability of one such change suffices in this geometry, even if it is small. We will not require a bound on the number of changes elsewhere on the torus.

## 1. Making the sign problem one-dimensional

Use two independent conditional copies of the stopped field with the exterior $\mathcal E$ common. Group the native time layers by **distance** from zero. Divide this linear array of distances into consecutive intervals of lengths between $L$ and $2L$, with

$$
                   L=\lceil C_m^{\ast}(1+q)\rceil .
$$

Here $C_m^{\ast}$ is sufficiently large, to be fixed before taking either limit. If the period is too short for this division, (1) follows by increasing its prefactor. One sign at each interval decides whether to exchange the two copies of all its active links, including both time orientations. Thus a sign changes at most $4qL$ links, and two intervals with index distance $l\ge2$ have native separation at least $(l-1)L$. Folding the time circle this way prevents a second short path around the periodic seam.

As in [the exact sign average](corridor-screening.md#2-exchange-signs-of-a-conditional-pair) the sign weight on a fixed pair is

$$
                  W(\xi)=p(X^\xi)p((X')^\xi)
$$

for the actual positive marginal density $p$. It is invariant under reversal of all signs. It suffices to bound the mean dependence of the initial and final sign intervals. Indeed the conditional covariance is one half the expectation of the product of the two differences, and each difference is odd under reversal of the signs on which it depends. The same calculation with a joint test gives total variation as in [posterior screening §8](posterior-screening.md#8-uniformity-over-tests-of-the-joint-data).

For each pair of indices $i<j$ let $\Delta_{ij}$ be the supremum of the absolute mixed change of $\log W$ on flipping them, over all sign assignments. On every pair of fields

$$
                         \Delta_{ij}\le C_m qL .                  \tag{2}
$$

This follows by changing the links of just the first interval, using the last-noise oscillation bound [repair (2)](patch-repair.md#2-a-lower-bound-for-one-isolated-cluster). The second interval may be large. We shall use (2) for the adjacent intervals. For nonadjacent ones there is a much stronger bound apart from a sparse set of exceptional intervals.

## 2. A common marking for arbitrary sign assignments

Use the union of the two small-cell lists from [conditional screening §2](conditional-screening.md#2-repairing-a-prescribed-subset). Add **deterministically** all small cells containing a plaquette that can read more than one variable interval. These plaquettes occur only at the two interfaces of a distance cut, within a fixed number of native layers. There are at most $Cq$ newly included small cells per cut, since each corresponding plaquette uses an active link in those layers and has bounded incidence. This common list contains every marked small cell in every hybrid, including when a hybrid has a large mismatch right at a cut. Within one interval each plaquette uses the original common exterior and at most one assignment. All permutations preserve the joint reference null sets.

Use the large cells of side between $b=\lceil\widehat\beta_m^{12}\rceil$ and $2b$ of the screening proof. A connected set of $k$ such cells can meet at most

$$
                         C q(1+k b/L)
$$

deterministically added small cells, since its time projection has diameter $O(kb)$ and consecutive cuts in the folded coordinate are at least $L$ apart. By choosing $C_m^{\ast}$ sufficiently large this is at most $k/2$ whenever $k\ge L/(C_0 b)$, with any fixed geometric $C_0$ demanded by [stopped interaction (4)](stopped-interaction.md#3-exchanging-two-large-sets-of-links). In particular a violation of the sparsity condition at separation at least $L$ needs at least $k$ random markings on these connected sets.

For index $i$ let $k_i$ be the largest size of a connected set of $k\ge L/(C_0 b)$ large cells touching its active links or their fixed collar and meeting at least $k$ of the random marked small cells. Take zero when none exists. When positive, draw the index interval of radius

$$
                    R_i=A(1+\lceil k_i b/L\rceil)
$$

around $i$, with $A$ sufficiently large. It contains the folded projections of the witnesses with a collar and every interval $[i,j]$ on which a mixed estimate from $i$ can fail for this reason. Indeed a failure at $l=j-i\ge2$ requires $k_i\ge(l-1)L/(C_0 b)$. Enlarge $C_0,A$ together to allow roundings.

For any prescribed list of **disjoint** drawn intervals with radii $R_i$ their joint probability is at most

$$
                             e^{-K\sum_i R_i}                     \tag{3}
$$

for $K$ as large as required. The radius can be counted before truncating to the available line. The proof uses a single application of [screening (6)](conditional-screening.md#5-sparsity-along-a-connection). Each witness starts in at most $C_m qL$ possible large cells. The count of connected sets and their choices of $k$ small cells is bounded by $(C b^4)^{C k}$. The chosen small-cell lists are disjoint by the projected collars. Thus the original marginal estimate on their union, with the two lines handled together, leaves the exponential $e^{-c\varpi_m k}$ after this count. Also $k_i\ge c L R_i/b$. Sum the estimates over all possible sizes, increasing $C_m^{\ast}$ to absorb the polynomial costs uniformly in $q$. This proves (3). There is no sum over a volume of possible starting positions away from the tube.

If $j-i\ge2$ and $[i,j]$ is not contained in the drawn interval at $i$, the common marking satisfies the sparsity requirement for all four fields in every mixed difference at those indices. Apply the large-set bound to the two signs with all other signs fixed arbitrarily. Therefore

$$
              \Delta_{ij}\le C_m q L e^{-c (j-i-1)L/b}
                               \le e^{-K(j-i)} .                  \tag{4}
$$

Take the constant $C_m^{\ast}$ large enough for both the smallness requirement of that bound and the last inequality. A fixed sufficiently large $K$ suffices throughout. Empty sign sites create no dependence.

## 3. Positive interval expansion of the sign law

The remaining argument uses only (2)–(4) and simultaneous reversal symmetry. Write $H=\log W$ on the sign line $1,\ldots,n$ and let $H_{ij}$ be this same function with only the signs of $[i,j]$ left variable, all others set to $+$. Use $H_\emptyset=H(+,\ldots,+)$ for empty intervals. There is an exact expansion into a constant, singletons $H_{ii}-H_\emptyset$ and

$$
               \Phi_{ij}=H_{ij}-H_{i+1,j}-H_{i,j-1}+H_{i+1,j-1}
                                           \quad(i<j).
$$

Indeed adding these terms telescopes separately in the endpoints. Each interval term vanishes unless both extremes are negative, and its supremum is at most $\Delta_{ij}$. Average all the terms with their global sign reverses. This keeps the identity and the bounds, makes each interval interaction even under reversal of all its variables, and turns the singleton terms into constants.

For each even interval term, still denoted by $\Phi_{ij}$, use

$$
     e^{\Phi_{ij}}= e^{-\Delta_{ij}}
                            [1+(e^{\Phi_{ij}+\Delta_{ij}}-1)] .
$$

The second option in brackets is **nonnegative** and declares the interval open. Conditional on the signs these choices are independent, with open probabilities bounded by $1-e^{-2\Delta_{ij}}$. Thus they are dominated by independent interval choices with these upper probabilities for the given pair. Conditional on the chosen open intervals the sign weights factor over their connected components, joining all vertices of each open interval. Reversing any one component preserves its weight. An odd difference at the near end and an odd difference at the far end have zero product expectation whenever there is a cut between the two supports crossed by no open interval. For a test depending on both ends, switching all components on the far side of the cut gives the same cancellation in the two-copy difference.

## 4. Finding a cut with a positive rate

Fix $n_0$ consecutive cuts between the supports. Ignore rounding when $n_0$ is bounded, enlarging the prefactor. There are three costs.

* With probability at least $1-C e^{-c n_0}$ over the original fields, the drawn exceptional intervals cover fewer than $n_0/4$ of these cuts. To check this, choose a disjoint sublist of those meeting the segment, in decreasing radius, whose triples cover the union. Covering $n_0/4$ would require sum of radii at least $c n_0$. For fixed total radius $p$ there are at most $C_1^{n_0+p}$ choices. All centers lie in an interval of length $n_0+2p+2$, and the radii in order form a composition of $p$. Sum (3), taking $K$ sufficiently large.
* For every remaining nonadjacent pair use the independent upper probabilities $2 e^{-K(j-i)}$ from (4). The probability of covering at least $n_0/4$ cuts by them is bounded by $C e^{-c n_0}$. Indeed the exponential moment at parameter one of the sum of lengths of open intervals meeting the segment is bounded by

$$
               \exp\left[\sum_{l\ge2}2(n_0+2l+2)e^{-(K-1)l}\right].
$$

Use exponential Markov and the same large $K$ choice. We may include extra independent intervals in this upper estimate.
* On the remaining at least $n_0/2$ cuts, the only way to avoid a break is for **each** corresponding adjacent interval to be open. Its conditional probability is at most $1-e^{-C_m qL}$ by (2). The independent domination therefore gives a cost at most $\exp[-n_0 e^{-C_m qL}/2]$.

Since $n_0\ge d/(2L)-O(1)$ in the folded geometry, these estimates prove (1) and the stated rate in $q$. All three counts were made on the segment or with anchored extensions from it. Neither the number of other time layers nor the number of other spatial links enters the constant.

## 5. Conditioning in the infinite stopped field

Here is a limit argument that avoids conditioning on infinitely much data before taking a weak limit. First keep the two test supports finite in the stopped lattice. At a fixed, large native distance $R_1$ from the time origin, fold all the farther layers into one final sign. Also give that sign all the free links **outside** a finite observation region. More precisely keep as common observations the links outside the tube in a large finite box which contains the time-truncated tube with a spatial collar wider than $2R_1+2L$. Enlarge it to include any finite common arguments of the two tests. Use only tests on the available near and far data as in (1). Take the period much larger than this finite box. The remaining links at absolute time less than $R_1$ **inside** this box are just the active tube links. Round $R_1$ to the end of one folded interval.

For any ordinary interval and the last sign the smaller changed set still has at most $4 qL$ links. The native distance to the extra far links is at least the separation used in (4), by the spatial collar and the time truncation. New plaquettes requiring deterministic marking are only those at a cut meeting a tube link, since all the additional free links move together. Thus (2)–(4) hold unchanged, including the adjacent bound involving the last sign. The same cut estimate now applies to the two finite tests conditional on this **finite** observed set, with constants independent of $R_1$.

All finite-coordinate marginal densities have positive lower bounds and uniform derivative bounds at fixed stop and fixed list by the last product noise. Consequently along any weak limiting extraction these densities converge uniformly by compactness, with strictly positive limits. The finite-observation conditional comparisons therefore pass to the limit, including any bounded Borel test on fixed support. Increase $R_1$ and the finite boxes to exhaust the true exterior. The usual increasing conditional projections converge in $L^2$, proving (1) on the infinite field. Approximation by finite-support functions gives the statement also for arbitrary bounded observations of the indicated regions. This argument uses no assertion about triviality of a tail sigma algebra.

## 6. Application to the stopped stress

Take a tube containing two fixed patches at distinct times with centers on the same spatial column. The bound applies to the actual functions of the observed patches even when the transverse positions of the other active links vary with time. For the exponentially localized field of [fixed stress §1](fixed-stress.md#1-local-norms-of-the-conditional-stress) we can apply (1) to the **full** conditional covariance given the tube exterior. The two readings may depend on every fixed exterior variable. Localize each in time to within a quarter of the separation, using the stronger box approximation at that radius. The cost in norm is exponentially small. Use the bounded fourth moments to truncate each at height given by an increasing exponential with sufficiently small exponent compared with $c_{m,q}$. Then (1) bounds the truncated conditional covariance exponentially, and the truncation errors retain a positive rate by Cauchy–Schwarz. This gives

$$
    \big|C_j-\mathbb E[
          \mathbb E[\Theta\tau_{ju}d\mid\mathcal E]\thinspace 
          \mathbb E[d\mid\mathcal E]]\big|
                     \le C_{m,q,h} e^{-\eta_{m,q} j u},
                      \qquad \eta_{m,q}>0 .
$$

Here $d$ is the stopped stress difference of [fixed stress (1)](fixed-stress.md), and $C_j$ is its reflected correlation. One can first use the formula at finite volume. If using the infinite stopped field, the conditional comparison follows by finite observations of its exterior as detailed below.

The positive rate is for transmission **inside** a tube of fixed cross section. In applications to the full spatial volume the covariance of the two exterior means must still be controlled.

## 7. A strict variance decrease on the actual source

Here one can prove a positive **fraction** of the remaining signal variance is removed at every finite transverse width large enough to hold a fixed test cube. For the stopped $d=f_h-f_{3h}$ choose $\mathcal T$ containing the two test cubes of [stress response §1](stress-response.md#1-two-local-fields-with-different-readings). They fit a single spatial column of fixed cross section at the chosen $m$. Let $P_{\rm out}$ denote the conditional mean given $\mathcal E$. By [the simultaneous redraw estimate](stress-response.md#4-a-direct-loss-in-conditional-prediction), dropping the two cubes costs at least a fraction $c_{m,h}>0$. Dropping the whole tube can only increase the conditional variance. Thus

$$
     \boxed{\quad \|P_{\rm out}d\|^2
                         \le(1-c_{m,h})\|d\|^2 .\quad}             \tag{5}
$$

This holds on the limiting law. The same constant works for arbitrary finite spacetime sums of the translated increments when the corresponding cubes are included. For a time column it suffices to keep the transverse centers within the column with room for those cubes. Neither the number of placements in time nor the length of the tube enters (5).

For a time-independent spatial cross section and a tube invariant under reflection, $P_{\rm out}$ commutes with the time shifts and reflection. In this case the covariance left in §6 is the reflected correlation of the **one** new function $P_{\rm out}d$. This supplies a simultaneous estimate on its transmission error and on its ordinary norm. To iterate a fixed fractional decrease one would need a further estimate on the new conditional function as the transverse support changes.

## 8. The original prediction and the projected source

The exponential conclusion can be stated for the two moving time boundaries themselves. On the finite joint law retain the exterior $\mathcal E$ of a stopped tube with at most $q$ active links per native time. Use $d=\mathbb E[D_\star\mid X]$ and $G_j=\mathbb E[D_\star\mid\mathcal F_j]$ with the original fine exterior. For each fixed $m,q$ there is $\gamma_{m,q}>0$ such that

$$
     \boxed{\quad
       \mathcal U\left\|G_j-
              \mathbb E[P_{\rm out} d\mid\mathcal F_j]\right\|_2
                        \le C_{m,q,h} e^{-\gamma_{m,q} jh}.
       \quad}                                                     \tag{6}
$$

This estimate and (5) use different norms. In (6) the new source is projected back to the original experiment. It need not be a function just of the two fine slices.

We give the conditional comparison on which (6) relies. On the original joint chain take a bounded inner test $F$ at level $k>m$ supported in a fixed physical neighborhood of the source and $G$ any bounded function of the far fine exterior $\mathcal F_j$. For $r=jh$ sufficiently large,

$$
       \mathbb E|\operatorname{Cov}(F,G\mid\mathcal E)|
                   \le C_{m,q,h}\|F\|_\infty\|G\|_\infty
                                                e^{-c_{m,q}' r}.  \tag{7}
$$

First condition on all $X$ and use [the full nonlinear comparison](nonlinear-screening.md#5-total-variation-for-the-two-regions), starting the inner kernel at $k$ as in [annulus §1](annulus-prediction.md#1-conditional-screening-with-observations-only-in-the-annulus). This gives an exponentially small term and leaves the conditional covariance on $\mathcal E$ of the two means given $X$. Localize the inner mean to a box within physical time radius $r/4$ of the source midpoint by [nonlinear screening (2)](nonlinear-screening.md#1-statement). The other mean may read the entire spatial volume. To localize it **away from the active part only**, take as hole centers the positions of all active tube links with time distance at most $r/2$ from the midpoint. They number at most $C q(1+r/a_m)$. Use the exterior version of that same estimate with these centers and separation $r/4$. The fine exterior is indeed beyond this distance. Its localized mean can depend on all fixed exterior variables, but its active links have time distance greater than $r/2$. This works even if the spatial positions in the tube change with time. The polynomial price of the hole is absorbed by the available exponential at fixed $m,q$. Apply (1) to the localized pair and absorb the $L^2$ localization errors by conditional contraction. This proves (7) for a positive $c_{m,q}'$ independent of $k$ and the fine cutoff on the tails.

Finally take $F=Y_{k,n}$ of [annulus (4)](annulus-prediction.md#2-passing-to-the-literal-source) and

$$
               G=\mathbb E[F-P_{\rm out}\mathbb E[F\mid X]
                                              \mid\mathcal F_j].
$$

The expectation of their conditional covariance given $\mathcal E$ is exactly $\|G\|^2$, by the two projection identities and $\mathcal E\subseteq\sigma(X)$. Use $\|G\|_ \infty\le 2\|F\|_ \infty$ in (7). With $s_k$ just above a sufficiently small fixed multiple of $jh$ the two supremum costs $e^{8s_k+o(s_k)}$ still leave a positive exponential. The two $L^2$ errors for the actual literal reading in annulus (4), followed by contraction, are exponentially small as well. This proves (6) with $k$ always fixed at each physical delay through the two limiting operations.
