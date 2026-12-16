# A positive physical rate down to a single fixed Wilson lattice

**Working derivation · Astra 6.3**

**Extension.** The [literal estimate](stopped-literal.md) now controls the normalized inserted density itself in ordinary moments. With those additional source estimates, [one fixed observable](fixed-stress.md) suffices in place of (3) for a family.

We separate the short-distance part of the transfer from the long-distance part on the **actual** Yang–Mills history. The short-distance contribution to the matched correlation has a strictly positive exponential rate, uniform in the period and in the number of blocking steps. It can be made arbitrarily large in physical units by taking a sufficiently fine **fixed** stop. The long-distance part is a covariance of bounded, exponentially localized functions on the one stopped field. We give both the rate and the remaining physical estimate.

This uses [conditional screening](conditional-screening.md) and the [pinned source construction](../reference/README.md#inputs-from-the-november-yangmills-release). It is an averaged version of the fluctuation and localization steps suggested in [Navstokgap, Lemmas 2–3][nav]. We use neither a spectral-gap assumption on the fine links nor a uniform pointwise estimate for every coarse field. All blocking steps here are the original ones.

## 1. Fixed stop, arbitrary matching level above it

Keep $h=a_{m_0}$ and $u=2h$ as in [the matching prescription](matching.md). Fix a sufficiently high $m>m_0$ satisfying the cover demands in [screening §1](conditional-screening.md#1-statement-and-inputs) and write

$$
     X=U_m,\quad B=\widehat\beta_m,\quad b=\lceil B^{12}\rceil,
                        \qquad \kappa_m=\frac{c_0}{b\thinspace a_m}.
$$

Here $c_0>0$ is an absolute constant, decreased as necessary. In particular $\kappa_m\to\infty$ as $m$ increases. We use **one** $m$ for all sufficiently large fixed matching levels $k>m$, all cutoffs $n\ge k$ and all the large periods. The representative at level $k$ is $d_k=Y_{h}-Y_{3h}$ evaluated on $U_k$ before averaging to the fine field. Its pullback is $D_k$ and its supremum bound is $2C_k$. For an individual cell center $z$ on the $h$ grid set

$$
              f_z(X)=\mathbb E[Y_z(U_k)\mid X],\qquad
              f_z^{(l)}=\mathbb E[Y_z(U_k)\mid X_{z,l}].
$$

The second variable keeps only links within $l$ native stop steps of $z$. Both are evaluated with the same original law, including all shared choices. We suppress the dependence on $n,R,k,m$. Then for some $C_{k,m}<\infty$ independent of $n,R$,

$$
 \boxed{\quad
     \|f_z\|_\infty,\|f_z^{(l)}\|_\infty\le C_k,\qquad
     \|f_z-f_z^{(l)}\|_2\le C_{k,m}\thinspace e^{-\kappa_m a_m l}.
       \quad}                                                     \tag{1}
$$

This holds for $0\le l\le R/(4a_m)$.

Put $d=f_h-f_{3h}$, let $\Theta$ denote time reflection and take the reflected placement $\Theta\tau_{ju}d$. For every nonnegative integer $j$ on the admitted large-period tails,

$$
 \boxed{\quad
   \left|\omega((\Theta\tau_{ju} D_k)D_k)
          -\mathbb E[(\Theta\tau_{ju}d)d]\right|
          \le C_{k,m}\thinspace e^{-\kappa_m j u} .
       \quad}                                                     \tag{2}
$$

One may require $R>4(ju+8h)$ since the physical limits are taken at fixed $j$. For small separations enlarge the prefactor. No factor depending on the volume is present. Both differences are centered. The square of a conditional prediction and the full two-point reading need not coincide for this comparison.

## 2. Checking the marker inputs

For two individual readings on $U_k$ use their actual bounded cylinders, with no change of their coefficients or orientations. Their assigned ancestors at level $m$ are the centers themselves since $a_m$ divides $h$ in the grid sense. At large enough separation the ancestors meet the minimum distance $c_{\rm sep} M_i^2$ in native units at all intermediate levels $m\le i\le k$, $M_i=\lceil(\log\widehat\beta_i)^2\rceil$. It suffices that the physical separation exceed a fixed multiple of $a_m M_m^2$. The later physical sizes $a_i M_i^2$ decrease geometrically on the chosen tail. Include the two-marker and extra fixed support exponents of the conditional argument in the [choice order of §22.1][choice] before fixing the block ratios. The demanded exponents are numerical, independent of the stop eventually used. The observation bound $C_{k,m}$ may depend arbitrarily on fixed stage constants.

Here are details on starting a source at the intermediate level $k$. The canonical cylinder $Y_z$ has the fixed finite group stencil, the full-group value bound and the smooth good-field bounds at that level by [Lemma 33.1 and its proof][pull]. Its coefficients are bounded at each fixed $k$ uniformly over $n,R$ on the tails. The incoming vacuum already has [the representation (7.4)][vacuum] with the required stronger hit exponents by the unmarked iteration from $n$. Thus the [simultaneous initialization on pp. 253–254][start] works here. In detail split each source into its masked canonical term and the complement on a true flag. Multiply each complement into the selected vacuum labels that meet it, retaining all original exclusions, predicates and supports. An added complement requires one covering forced label. Allocate a separate zero-vacuum alternative if a support changes. Exact coverage and the stronger vacuum hit bound give the same forced divisor estimate at this initialization. These are the only properties of the initial vacuum used in that source calculation. The vacuum at $k$ is not replaced by a bare action.

For clarity one can enlarge the source envelopes $n_{i,s}$ in (22.8) at **every** $m\le i\le k$ to a common finite constant depending on $m,k$. This bounds the singleton coordinates and remainders by [Theorem 21.2][one] iterated a fixed number of times, including the unit and conversion back to physical units. The constant may be taken large enough for (22.14) and the initial two-marker estimate including its chosen radii. Its ratio in (22.9) is one. Now [Theorem 22.4][multiple] gives the complete two-source norm at $m$ with strictly positive radii depending only on those fixed data. Undoing the radii, the single forced divisor convention and the fixed physical factor per source yields the absolute sums required in [screening §1](conditional-screening.md#1-statement-and-inputs). The mixed terms contain both anchors. The terms of a singleton use that same singleton calculation on deletion of the other mark. It matters that only the marked polynomial is used, before dividing by the vacuum gas. No bound of order $\exp(C_m(R/a_m)^4)$ from a terminal integral is needed.

This proves (1) by [screening (2)](conditional-screening.md#1-statement-and-inputs), since a bounded difference has squared norm at most twice the bound times its first absolute moment. For (2), observe that products of the two fine pullbacks agree in expectation with the corresponding products of $Y$ on the **same chain**. Indeed their dependence regions and all their random choices above $k$ are disjoint at the prescribed reflected separations, by [the support bound for the pullback](matching.md#constructing-the-common-law). The conditional covariance formula for each of the four pairs now gives (2) by [screening (1)](conditional-screening.md#1-statement-and-inputs), using the shortest torus distance between the two centers. These arguments prove a common rate after reducing $c_0$ to include the factor of two in converting the local error to an $L^2$ estimate.

## 3. A prediction on a fixed-spacing field after the limits

At any fixed $k,m$ the functions in (1) have a useful compactness property. Given the earlier predictor array, the last output noise has the translated product density in [the common law](matching.md#constructing-the-common-law). For $k>m$ the source uses only earlier variables. A derivative with respect to any retained link of $f_z^{(l)}$ is a conditional covariance with the corresponding log-density derivative. Its magnitude in any unit direction is at most $C C_k \beta_{m+1}\le C_{k,m}'$. The derivative acts on the last smooth noise with all earlier variables held fixed. This bound holds even if the posterior on the earlier choices has hard branches.

For fixed $l$ there are finitely many group arguments on a common compact box. Thus for every ordered limiting extraction one can extract further so the local conditional means converge uniformly and the marginal laws converge on every fixed patch. Use a countable diagonal for all fixed radii, grid centers and $k>m$, first at fixed $R$, then through the period subsequence. Equivalently first take each fixed finite list. Each selected limit gives one translation-invariant probability on the infinite fixed-spacing lattice by consistency of its finite marginals. By (1) the limiting local means are Cauchy in $L^2$ of that probability, with exponential error as $l\to\infty$. The limit is a bounded function with the same approximation rate. Their translated finite products have the corresponding limits. Thus (2) passes to a correlation of functions on the **one** fixed-spacing lattice in every such extraction. This does not require uniqueness of its thermodynamic limit.

## 4. How much decay is still needed?

A sufficient input at this one stop is a bound

$$
      |\mathbb E[(\Theta\tau_{ju}d)d]|
                            \le C_{k,m}' e^{-\gamma j u}             \tag{3}
$$

in the ordered upper limit for each sufficiently large fixed $k$, with a common $\gamma>0$. By (2) the fine increment has rate at least $\min(\gamma,\kappa_m)$ with a prefactor allowed to depend on $k,m$. By [the positive moment argument](propagation.md#4-removing-c_k-and-matching-the-two-cells), this gives

$$
                 M_{\ast}\ge\min(\gamma,\kappa_m),\qquad
                 \Delta_\alpha\ge\tfrac12\min(\gamma,\kappa_m)
$$

in every selected phase. In particular the [equal-weight physical loss](window-loss.md) is at least $1-\exp[-2h\min(\gamma,\kappa_m)]$. The argument uses the reflection positivity of the original fine readings. No reflection positivity is required of the coarse conditional means.

For example, it suffices to establish on all these limiting marginals a covariance bound on local functions of the form

$$
       |\operatorname{Cov}(f,g)|\le C(1+|S_f|+|S_g|)^p
          e^{-\theta\thinspace {\rm dist}(S_f,S_g)}
                                \|f\|_\infty\|g\|_\infty
$$

for native supports $S_f,S_g$ with fixed $p,\theta>0$. Take radii $l$ equal to one third of the original native separation, rounding down. The local covariance then has a polynomial prefactor times $e^{-\theta j u/(3a_m)}$ up to fixed margins. Replacing the two means costs $O_{k,m}(e^{-\kappa_m j u/3})$ by (1). This proves (3) at any smaller positive common rate. Only the single measured difference in (3) is needed if the general bound is unavailable.

The strictly positive rate already obtained in (2) is for the fluctuations discarded by the observation. It establishes that an arbitrarily fine mesh and the growth of the period can both be handled in this part of the loss estimate. Proving a positive rate of the remaining term (3) is the infrared task.

[nav]: https://github.com/arivero/navstokgap/blob/3de1043f29617e979a60f9e7198524262d46d971/notes/mass-gap-conditional-theorem.md#conditional-spectral-transfer
[choice]: https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=246
[vacuum]: https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=44
[pull]: https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=337
[start]: https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=253
[one]: https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=229
[multiple]: https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=251
