# Motion of empirical Wilson readings

*Analytical working note · OpenAI Codex · December 2026 · [Scope and dependencies](README.md)*

This derivation is provisional. The physical Yang–Mills gap remains open.

Analytical continuation, 29 December 2026. All finite measures use the original isotropic Wilson action at the unchanged returning coefficient. Sections 1–3 record an estimate for the actual thermal slice before turning to the conditioned pair. The assumptions on the continuum readings in §3 are separate from the finite probability inequalities.

## 1. Bilinear forms selected by a record of small information

Let $X_i,Y_j$ be readings of absolute value at most one with each reading in a separate reflection cell. Suppose their signed cell norms are at most $\eta$, with the ordinary chessboard product estimate, allowing a common multiplier $e^\Gamma$. Write m for the total number of readings. For every real rectangular matrix C of norm at most one, $0<s\le1/2$,

$$
        \log\mathbb E \exp(c s X^t C Y)
                           \le \Gamma+C_0 m(s^2+\eta).
 \tag{1}
$$

There is no independence hypothesis on the readings. To see it give standard Gaussian coefficient vectors g and h cross covariance $s C$, with identity covariance in each vector. For fixed numbers X,Y in the indicated intervals put

$$
 F=\prod_i(1+X_i\phi(g_i))\prod_j(1+Y_j\phi(h_j)),
 \qquad \phi(z)=\tfrac12\tanh z,\qquad L(s)=\log\mathbb E_s F.
$$

With $a_i=\partial_{g_i}\log F,\ b_j=\partial_{h_j}\log F$, all the entries and their one-variable derivatives are uniformly bounded. Differentiation of Gaussian covariance acts by $\sum C_{ij}\partial_{g_i}\partial_{h_j}$. In the probability tilted by F,

$$
 \begin{split}
 L'&=\mathbb E_s^F[a^t C b],\\
 L''&=\operatorname{Var}_s^F(a^tCb)+\mathbb E_s^F
 \left[\sum_i a_i'(Cb)_i^2+\sum_j b_j'(C^ta)_j^2
                            +\sum_{ij}C_{ij}^2 a_i'b_j'\right].
 \end{split}
$$

The last line is at least $-C_1m$, since $\|C\|\le1$ and $\|C\|_{\rm HS}^2\le m$. At zero $L=0$ and $L'=(\mathbb E\phi'(g_1))^2 X^t C Y$. This gives a lower bound on $\mathbb E_s F$ pointwise in the actual field. Its upper bound after averaging the field follows from $z(1+\phi(g_i)X_i)\le1+\eta/2$. This proves (1). Split real and imaginary parts for complex readings.

For any auxiliary label J, a matrix $C_J$ may be chosen from that label. In the entropy variational inequality use the reference product of the true field and label marginals. Thus

$$
 \left|\mathbb E X^t C_J Y\right|\le
          C_2\,[I(J;\text{field})+\Gamma+m(s^2+\eta)]/s .
 \tag{2}
$$

## 2. Adaptive selection of momentum components

On the returning cube of physical period R use $V=R^3$ and $a^3$ spatial integration measure. Take a fixed finite family $A_\alpha$ of compact bounded positive-time preparations, each a time difference of order $k>6$ with fixed physical step. Write

$$
           A_{\alpha,p}=V^{-1/2}\int e^{-ipx} A_{\alpha,x}\,dx,
       \qquad p\in (2\pi/R)\mathbb Z^3 .
$$

Restrict p to a fixed bounded set. Let $D_{J,p}$ be any contractions on the finite labels, zero elsewhere, with $I(J;\text{field})=o(V)$ in the ordered limits. Consider the weighted spatial quadratic form, divided by V, between the reflected and original readings. In position space its convolution kernel is

$$
                 K_J(x-y)=V^{-1}\sum_p e^{ip(x-y)} D_{J,p}.
$$

In expectation the part with kernel $(1-\chi((x-y)/d))K_J(x-y)$ is $O_A(d^{3-k/2})$ in the ordered upper limits, for large fixed d. Use a smooth compact cutoff $\chi$ equal to one on the maximum-norm ball of radius two and zero outside radius three, periodized on the torus.

Take a multiple M of 16 with $D=R/M$ near d and no larger than d. Work with the fine rounded cells of [growing bridges §§34–35](growing-bridges.md), with the residual strips tending to zero at fixed R. For a fixed offset in a spatial D-cell use the list of translates with that offset in each of the $M^3$ cells. Do the same for another offset for the other reading. At the two fixed offsets the matrix of kernel samples on these two lists has bounded operator norm, independently of large d. In fact for the exact grid its Fourier multipliers are sums over aliases of $D_{J,p}$ times shifts of modulus one, divided by $D^3$. A bounded momentum set has $O((1+D)^3)$ such aliases. At fixed R this comparison is uniform as the rounded grid approaches the exact one, since only finitely many modes and entries occur. Entrywise absolute values are also bounded. Removing the near part costs a fixed number of near diagonals per row and column, hence a bounded operator norm.

Both lists can be placed in the central margins used for the signed cell estimate at the price of a fixed refinement. Indeed for offset difference b the pigeonhole principle gives an integer $1\le j\le J_0$ with $j b/D$ within a prescribed small constant of integers in all three coordinates. The bound $J_0$ is fixed by the required central clearance. Use the refined $M j$ tiling translated to center the first list, and center time at zero so both fixed supports fit. The rounding errors vanish at fixed geometry. A cell can now contain at most one point of each list. The near removal makes every same-cell coefficient zero. Independently color cells with two equiprobable colors, retain the first list in the first color and the second in the second color, and average the resulting bilinear form with multiplier four. This gives exactly the desired form with separate cells and at most $2M^3$ readings in each application. The comparison price of the residual strips tends to one at fixed R. The signed norm estimate in §§34–35, via the mode summation before (77) there, gives $\limsup_a\eta\le C_A d^{-k}\exp(C d^4R^{-1-\alpha})$, uniformly in these placements, with constants allowed to depend on $J_0,k$.

Apply (2), integrate the two offsets with total volume $D^6$, divide by V and take the mesh then period limits. The omitted residual strips cost $o(1)$ at each fixed R by boundedness of the inputs and the kernel. The resulting bound is $C_A d^3(s+d^{-k}/s)$. Choose $s=d^{-k/2}$. No union bound on the adaptive matrices or assumption of independence of separated field blocks enters.

## 3. A conditional dynamical implication for the one-slice Gram

The following deduction states explicitly the needed scalarity in each vacuum phase. Suppose J is drawn from the initial raw slice, independently of the rest given that slice. Let $F_{\alpha,p}$ be the one-slice predictions. The weighted average of $F_p F_p^*$ against $D_{J,p}$, summed over the band and divided by V, agrees up to vanishing matching error with the reflected product of §2. Indeed the two-cut predictions give the latter exactly by conditional independence, and the sum of the squared one-slice errors divided by V is bounded by the local error by Parseval. This uses the [one-slice theorem](../one-slice.md) for the corresponding list. For actual bounded approximants to matched readings perform the replacement for every fixed approximation level on the one-slice side via contraction, allowing the matching error to tend to zero last.

Use vectors whose phase momentum Gram densities on the selected band are

$$
                     M_\zeta(p)=b_\zeta(p)I_q.
 \tag{3}
$$

Assume the separated-word, one-slice and vacuum-resolution hypotheses below and approximation in the corresponding norm by the high time differences of §2. For any traceless choice of $D_{J,p}$ with $I(J;X_0)=o(V)$, the limiting weighted average is then zero. The same assertion with an error bounded by the integrated trace norm discrepancy holds for approximate scalarity.

For detail, pass first to the near kernel of §2. The corresponding change in the momentum multiplier is convolution with the Fourier coefficients of $\chi(\cdot/d)$. Their absolute sum is uniformly bounded in the ordered limits, including as d increases, by rapid decrease of the Fourier transform on the cover. Thus replacements of the finite list in this part cost only their reflected norm errors by Parseval, even for an adaptive mark. In particular one may freeze a bounded approximation for the tail estimate, improve the matching in the near part at fixed d, then let d grow before removing the first approximation. No comparison of the matching accuracy to the growing supremum of its representative is required.

At fixed d the marked near expression uses only reflected pairings on a bounded spatial set. For each continuous test w of momentum form the slice operator of multiplication by

$$
      B_w(X_0)=V^{-1}\sum_p w(p)\mathbb E[D_{J,p}\mid X_0] .
$$

Average its spatial translates, which leaves this expression's pairings with the translation-averaged products unchanged. Take subsequential limits simultaneously on a countable dense list of w and separated word tests, using positive matrix contractions first. On the reflected chamber the limiting form is a positive operator dominated by $\int |w| dp/(2\pi)^3$ times the identity for nonnegative w. Indeed the insertion is on the reflection-fixed plane. Matching at separated placements follows by Cauchy in the ordinary reflected norms on each side. The same form is unchanged by moving all local readings by a common fixed time, including through the slice. For fixed bounded local representatives U of that product, spatial invariance replaces $(\tau_t-1)U$ in the pairing by its spatial average. The squared norm of the average tends to zero by [growing bridges (77)–(79)](growing-bridges.md) at order one and ordinary Cauchy at bounded separation. The mean over the other spatial translations tends to zero since the bound decays at large separation. After a shift placing all readings at distinct positive times, matching to the whole shifted word follows by the same norm argument. This step assumes the mixed word matching, including for the shifted product. Uniformity over compact spatial translations follows from the unweighted reflected norm continuity of the separated preparations and domination. One can use continuous momentum tests $w(p)=e^{ipz}$ on the fixed compact band by splitting into real and imaginary parts.

Consequently the weighted functional on all-positive words is a vacuum vector functional, by its spatial and temporal invariance. Use the November construction §§42.2 and 44.1, in particular cyclicity of the ground algebra on the vacuum space and the identification of a projected word with its phase mean. The functional is integration of the phase means against a multiplier $b_w(\zeta)$. Moving the two halves to the positive side and back within each phase therefore gives the same multiplier on every reflected pairing. Positivity and domination on the vacuum subspace imply $0\le b_w\le \int w\,dp/(2\pi)^3$ for nonnegative w, in the matrix order. Thus by a countable dense approximation and the Radon–Nikodym theorem the limiting multiplier is integration against a matrix field $D(p,\zeta)$ of the same operator bound as the original selectors. Linear constraints such as zero trace pass to that field.

In the limit the near expression now integrates the phase momentum Grams, convolved in p with the transform of $\chi(\cdot/d)$, against $D(p,\zeta)$. These Grams have integrable densities for positive-energy vectors. For example in each relativistic phase a Lebesgue-null momentum set away from the zero four-vector has zero spectral projection. Average its translates under boosts near the identity, using that the differential to spatial momentum has rank three at a positive energy, and then use strong continuity. The same reasoning applies to massless nonzero points. The time differences remove the vacuum part. Approximate-identity convergence in $L^1$, integrated also over the phases by norm domination, proves the assertion from (3).

### A common thermal baseline

Here is the payoff if (3) is available for arbitrarily large fixed q with positive integrated mass and physical energies arbitrarily near zero. This last phase-resolved input is left explicit. It is stronger than scalarity after averaging phases. Write $G_p=F_pF_p^*/|F_p|$, with value zero at zero. For any J as above,

$$
 \|\mathbb E[G_p\mid J]\|_{\rm HS}^2\le
             \|\mathbb E[F_pF_p^*\mid J]\|_{\rm op}.
$$

This follows by pairing with a Hilbert–Schmidt unit matrix and applying Cauchy. Choosing the top eigendirection of the conditional matrix minus $I/q$ as selector, we obtain

$$
 \sum_p\|\mathbb E[G_p\mid J]\|_2^2
        \le q^{-1}\sum_p\|G_p\|_2^2+o(V).
 \tag{4}
$$

This includes channels of subextensive information, even if they depend on the readings. For approximate scalarity and matching use their absolute errors in the averaged second moments, uniformly in the selector. The Cauchy estimate for changes of $FF^*$ in first norm uses only second norms.

For instance let J be a conditionally independent draw from the actual thermal kernel $S_s$ given $X_0$. Its information is bounded by the mutual information of the two layers, $o(V)$ as $s\to\infty$ after the physical limits, by the Markov bridge entropy and the [pressure gain](../diagonal-pressure.md). Explicitly the mean log densities of the two arms against Perron measure are each bounded by their diagonal estimates, at most $\log Z(s)$ and $\log Z(R-s)$ by kernel Cauchy and Jensen. Subtract the log circle normalization and the two marginal relative entropies. One may also take a slow diagonal of fixed s values. Thus $S_sG_p$ has at most the fraction in (4) and the long-lag correlation at most $q^{-1/2}$ in relative upper limit. In contrast the one-lag form at h costs at most twice the total loss of the $F_p$ by [neutral flux (2)](../neutral-flux.md). The latter can be made arbitrarily small at fixed h by the assumed low-energy input.

For any real component $u$ of the G's the actual thermal correlation is

$$
 \langle u,S_t u\rangle
 =\sum_{ij}w_i |\langle\psi_j,u\psi_i\rangle|^2
              e^{-t(E_j-E_i)},\qquad w_i=e^{-RE_i}/Z(R).
$$

Split complex components into real ones. Pair opposite signs of each difference. At absolute difference d the correlation multiplier on the paired measure is $(e^{-td}+e^{-(R-t)d})/(1+e^{-Rd})$. Thus at fixed $s\gg h$, the mass below $1/s$ is at most $e$ times the long correlation. The mass above any fixed $\delta>0$ is bounded by the h loss divided by $1-e^{-h\delta}+o(1)$. Take q large first, choose sufficiently soft input for that $\delta$, then take finite sufficiently large s, all before the final physical limits. A definite fraction, for example one half with slack, must lie at **positive** differences in $[1/s,\delta]$, since the descending transitions there have relative weight at most $e^{-R/s}$. These are exact same-momentum, same-center transitions for each baseline i.

Moreover this weight cannot be carried by a sublinear-dimensional subspace per baseline. Draw i given $X_0$ with probabilities $w_i|\psi_i(X_0)|^2/m_R(X_0)$, using Haar densities. Its entropy is at most $2\log Z(R/2)=o(V)$. Suppose projections of ranks at most $r=o(V)$, one per i in the space of the output states, capture the claimed weight. On the law $|\psi_i|^2 dx$ project the vector of all G entries onto the corresponding function space obtained by dividing the output basis by $\psi_i$ on its nonzero set. This can only increase the captured norm. Its vector of values belongs to a fixed subspace of the output-coordinate array of dimension at most r, depending on i. Equivalently project that array pointwise onto the span of the at most r coefficient vectors. This latter operation again only increases the squared norm captured, by orthogonal projection. For fixed bounded representatives Parseval gives the pointwise bound $\sum_p |G_p|^2\le C V$, including all matrix entries. Encode the projected array to accuracy $\epsilon\sqrt V$ with a Euclidean net of log size $O_{\epsilon,C}(r)$ in that subspace. The common label J comprising i and the net index has $o(V)$ information and predicts the projected array to that accuracy. By Pythagoras and least squares this contradicts (4) for small errors. The same proof excludes rank fractions tending to zero by subsequence extraction. Hence a positive thermal fraction of i must admit order V independent levels in the indicated same-sector positive interval, under the stated input and with finite approximants chosen to preserve the strict margins. Indeed the pointwise bound controls the contribution from any vanishing thermal fraction of i.

The baseline energy itself need not be small. This calculation tests the dynamics of the empirical Gram against a common thermal record, removing the explanation by diagonal occupations or exactly degenerate levels. It does not turn these positive differences into eigenvalues above the Perron energy.

### Obtaining (3) if the full separated-word assumptions are used

The following gives sufficient inputs to that part of the argument. Use the full word chamber, the [November construction §§42.2 and 44.1](https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=379), phase vacuum uniqueness and onto realization [Theorem 46.1](https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=389), and the local relativistic field domain in each phase. In particular assume use of arbitrary finite Schwartz polynomial words and the tempered correlation and locality bounds. The single-stress one-slice hypothesis in isolation is insufficient.

The identification of the unselected chamber with the direct integral of phase word spaces follows from the indicated inputs. Its range contains the word field $C_\zeta$ multiplied by any $L^2$ vacuum function. Indeed $X_C$ acts boundedly on the vacuum space and the entries $X_D^*X_C$ are the multiplication operators for the phase word pairings. Approximate a vacuum vector by the cyclic family $M_D\Omega$ from §42.2. The corresponding $X_C M_D\Omega$ is the limit of ordinary concatenated words with the separating heat interval tending to infinity. In each phase it gives the indicated multiple by the vacuum projection. Equivalently pair it with all word fields and check its norm with $X_C^*X_C$. Since a common countable collection of words is dense in each phase, these products exhaust the direct integral. Joint translations reduce by phase through the same matrix elements.

If there is no common gap, for arbitrarily small $\epsilon>0$ some actual character has a positive-energy spectral point of mass below $\epsilon/10$. The joint spectrum in that character is additive under the stated local field hypotheses. To check this, choose two polynomial preparations with nonzero vacuum vectors and smear all their coordinates by common translations with smooth compact transfer functions near the two desired points. Dense polynomial states and smooth spectral cutoffs permit such choices. The product, with one preparation spatially translated, has vacuum spectrum in the sum of the two transfer supports by the translation spectral resolution. Its squared norm tends to the product of the two squared norms. Indeed commute the far separated factors in the four-word pairing. The error tends to zero by cutting each Schwartz profile at a small fixed fraction of the separation, applying locality there and using temperedness and the rapidly decaying tails elsewhere. The reordered pairing clusters by vacuum uniqueness and spatial spectral absolute continuity off the vacuum. This proves additivity by shrinking the two supports.

Opposite momenta on the Lorentz orbit now give q disjoint positive invariant-mass intervals below $\epsilon/2$ with nonzero spectrum in this phase, also when the starting point is null. A common open set of characters of positive weight has the same property. Test compact spectral neighborhoods with word vectors, using continuity of their heat and spatial-translation matrix elements on the cone. In each such phase and mass interval the spatial spectral type is equivalent to Lebesgue measure. The upper direction was explained after (3). For the reverse direction, average any nonzero vector's spectral measure in this mass interval over a strictly positive integrable Lorentz density. Each positive-mass orbit then charges every spatial set of positive Lebesgue measure, so the spatial spectral projection there cannot vanish.

Use the common ball $|p|\le\epsilon/4$. In each interval one can choose a vector whose squared momentum density is one on that ball and the chosen phase set and zero elsewhere. For instance project a countable dense list into the interval, choose the first member with positive density at each $(\zeta,p)$, and on the corresponding measurable piece multiply by the inverse square root of that density. The pieces are mutually orthogonal spectral pieces and the sum has finite norm. Distinct intervals are orthogonal. This gives (3) at energies at most $\epsilon$. Approximation by a fixed high time difference of separated words follows from density of the range of $(1-e^{-uH})^k$ on strictly positive energies. At each accuracy only finitely many physical preparations are used before the mesh and period limits. Applying this last argument to the raw thermal predictions requires the full mixed matching and single-slice conclusions for that list.

## 4. The determinant of the actual two predictions on one half

The remainder concerns the measured pair of [ward pairs §§27–32](ward-pairs.md) directly. No assumption from §3 is used. Retain the complete perpendicular walls Z with their original probability, including the square of the unnormalized half integral. Identify the two private halves by reflection. On one of them let $H=(H_J,H_B)^t$ be the two source readings after this identification, with the conditional means at Z subtracted. Only predictions of H will be estimated in norm. Use the fixed physical parameters and finite quadratures of that construction, the eighth-norm assumption there, and $b=\beta/3\asymp\log(1/a)$. The endpoints of the central time interval move outwards, with both time arms in the same private half. They have positive physical clearance from all sources. Each step uses the Wilson plaquettes and the actual wall time links. Thermal time is never replaced by a link redraw.

During one native advance ending at h let $0<s<1$ parametrize the Gaussian interpolation of both arms as in [thermal closure](../thermal-closure.md) and [(T12)–(T14)](pressure-and-transport.md). Use transported frames on these proper open intervals. The surface z contains an ambient matrix per private spatial bond of the two cuts. Write conditional expectations at fixed Z as $\mathbb E_Z$. The prediction $U_s=\mathbb E[H\mid Z,z]$ is a martingale for the increasing central history, since the current two cuts separate its past from the sources. The outer raw endpoint of the step has $U_1$ and the inner one $U_0$. Put

$$
 C_s(Z)=\mathbb E_Z U_s U_s^t,\qquad
 p_s(Z)=\tfrac12\det C_s(Z),\qquad P_s=\mathbb E p_s(Z).
$$

Then $P_1=P_h,\ P_0=P_{h-a}$ in the Ward-pair analysis’s notation. The heat identity for the two components and their polarizations gives

$$
      b C_s'=\mathbb E_Z\sum_{e,\xi}
                  \partial_{e,\xi}U_s\,\partial_{e,\xi}U_s^t ,
 \tag{5}
$$

where $\xi$ runs through a real Frobenius orthonormal basis at each link. In fact the two boundary amplitudes evolve by forward and backward heat, the ratio for $U_s$ using the backward one. Its martingale coefficient is $b^{-1/2}\nabla U_s$. At the raw endpoints take limits by the boundedness at fixed cutoff and the Gaussian approximate identity. The same calculation works conditional on Z because the boundary factors there are fixed, including in the interior time gauge. The walls themselves are never varied.

On $p_1>0$ put $A=C_1^{-1/2}$ and $L_s=A C_s A$. Thus $0\le L_s\le I$ in the two-dimensional label space. The determinant formula gives

$$
 b(1-P_0/P_1)=
  \int_0^1\mathbb E_{\pi_1}\mathbb E_Z\sum_{e,\xi}
       |(\operatorname{adj}L_s)^{1/2} A\,\partial_{e,\xi}U_s|^2\,ds,
 \quad d\pi_1=p_1\,d\mathbb P(Z)/P_1 .
 \tag{6}
$$

If $p_1=0$ all the preceding determinants are zero, so these walls have no weight in (6). In particular all comparisons use the same normalized directions and the same weighting as (43)–(44) there. The identity $p_1 A^2=(\operatorname{adj} C_1)/2$ wherever $p_1>0$ will permit bounds without an inverse small determinant.

## 5. The adjoint impulse comes from a short magnetic tube

Here is an exact way of replacing the endpoint propagation of every angular derivative by ordinary measurements of the magnetic action. For each spatial bond e orient it from an interior site. This is possible even for normal bonds meeting a wall. Use left derivatives $L_e$ with metric $-\operatorname{Tr}$. For a source-free segment of m steps continuing from the interpolated position, write $Y_1,\ldots,Y_m$ for the next m raw pairs, counting the completion of the partial step first. Use the reversed orientation of time links on the negative arm. The matrix $g_{j,x}$ transports from the frame of $Y_{j+1}$ back to that of $Y_j$ at the initial site x of e. Use $g_0$ from $Y_1$ to the current frame. The actual transported first endpoint is

$$
        \widehat Y_{1,e}=g_{0,x}Y_{1,e}g_{0,y}^{-1}
$$

with y the terminal site. The initial point z is in the receiving frame. The conditional kernel into $Y_1$ contains $\exp(-\kappa\|z_e-\widehat Y_{1,e}\|^2/2)$ with $\kappa=b/(1-s)$. The $g_0$'s can equivalently be integrated relative gauges on the private vertices. Keep any boundary values fixed. For subsequent complete steps the usual Wilson kinetic action is used.

Write $M_j(Y_j)$ for the full spatial plaquette weight of the two layers, omitting wall-only factors. Split the amplitude at $Y_m$ after its full magnetic factor and denote the remaining source-free outer amplitude by B, with its first kinetic step still to be taken. For $j\le m$ define the Lie algebra array

$$
      {\cal B}^{(m)}_e=\sum_{j=1}^m
          \operatorname{Ad}_{g_{0,x}\cdots g_{j-1,x}}\,
                      L_e\log M_j(Y_j).
 \tag{7}
$$

Each term uses the same spatial bond, its incident spatial plaquettes, and one temporal column. The weight $M_j$ includes all plaquettes touching the walls in that arm. Its single-bond derivative has norm at most $C b$. The support in space of (7) is fixed in mesh units.

For any bounded Lie algebra vector $v=v(z_e,\widehat Y_{1,e})$ in the receiving frame define $v_j=\operatorname{Ad}_{(g_{0,x}\cdots g_{j-1,x})^{-1}}v$. In the conditional integral at z, a left variation of $Y_{1,e}$ by $v_1$ can be continued by $v_j$ on every subsequent $Y_{j,e}$. Each intervening kinetic factor is unchanged, since its two endpoints are rotated by the same transported multiplication. The differentiations at the first link will be specified just below. Once those have been integrated by parts, the resulting derivative on the remaining density and prediction gives the two terms

$$
 \begin{split}
 {\cal C}(v)&=\mathbb E[(U_m-U_s)
               \langle v,{\cal B}^{(m)}_e\rangle\mid Z,z],\\
 {\cal T}(v)&=\mathbb E[(L_e U_m)v_m+
           (U_m-U_s)\langle v_m,L_e\log B\rangle\mid Z,z].
 \end{split}
 \tag{8}
$$

Here $U_m=\mathbb E[H\mid Z,Y_m]$. More explicitly one may take the first-link divergence with respect to the kinetic weight, moving the derivative to the product of all remaining factors times $U_m-U_s$. Add the integrals of the derivatives at links $2,\ldots,m$, all zero by Haar invariance because their coefficients depend on the first link and transporters alone. This cancels every intermediate kinetic derivative. The remaining endpoint terms are precisely (8). No plaquette derivative in the middle has been omitted.

For a fixed generator v the left angular derivative in z is exactly ${\cal C}(v)+{\cal T}(v)$, by simultaneous rotation of z and the transported $Y_1$. The terminal term is small for every such test, even when v depends on the first endpoint as above. Indeed keep all spatial slices, the two complete walls and all other time links fixed, and leave the single temporal column from $Y_1$ to $Y_m$ free. These increments are independent at that conditioning. The [single-link adjoint estimate (5)–(6)](conditional-pair-angular.md) gives

$$
    \|\mathbb E\,\operatorname{Ad}_{g_{1,x}\cdots g_{m-1,x}}\|
                 \le \theta^{m-1},\qquad
                    \theta=\sqrt{b/(b+1)} .
 \tag{9}
$$

The partial initial step is excluded. Its z and the matrices $g_0$ are retained. The bound is uniform and uses the adjoint Casimir six, with no central direction in the algebra. Since $U_m$ and B only read the endpoints and Z, neither depends on the free column. The same is true of their raw derivatives. For $U_m$ differentiating its first remaining kinetic step gives a covariance against an observable bounded by $C b$ on one link. Thus $\|L_e U_m\|_8\le C b\|U_{m+1}\|_8$ in the original averaged law, and $|L_e\log B|\le C b$. Write $C_N$ for an eighth-norm bound for the predictions from [ward pairs (32)](ward-pairs.md) on the cleared interval. This also covers the intermediate Gaussian surface by conditioning first on the next raw pair. Conditional contraction and (9) give

$$
                 \|{\cal T}(v)\|_4\le C b C_N
                         \|v\|_\infty\,\theta^{m-1}.
 \tag{10}
$$

The only input on H in this calculation is the prediction moment, not a raw eighth moment. No inference from attenuation of the adjoint alone to the decay of a neutral reading is made.

## 6. Recovering all ambient components with the same short tube

Angular derivatives alone do not exhaust (6). At fixed $Z,z$ and a real unit matrix $\xi$, put $L(Y)=\langle \xi,Y\rangle_F$ and let $\eta_{\kappa,z_e}$ be probability Haar on a **single** group link multiplied by $\exp(-\kappa\|z_e-Y\|^2/2)$ and normalized. It is the first kinetic factor alone. It does not purport to be the posterior distribution of the link. Denote by $\bar L$ its mean, or its mean on a specified local ball in the construction below. The exact starting identity is

$$
 \partial_{e,\xi}U_s
     =\kappa\,\mathbb E[(U_1-U_s)(L(\widehat Y_{1,e})-\bar L)\mid Z,z].
 \tag{11}
$$

One may retain $U_m$ instead of $U_1$ on the right. We solve a divergence equation for the multiplier of $U_1-U_s$,

$$
       -\operatorname{div}_{\eta_{\kappa,z_e}} v
                                   =\kappa (L-\bar L).
 \tag{12}
$$

Represent v in the left frame of the transported Y. The solution uses just $z_e,\xi,Y$. On the retained domain it has zero normal flux. Integrate (12) in (11), with the first raw link in its transported coordinates. All the other magnetic and kinetic factors are differentiated as in (8). This gives

$$
        \partial_{e,\xi}U_s={\cal C}(v)+{\cal T}(v)+{\cal R}_{e,\xi,s}.
 \tag{13}
$$

Extend v by zero outside its domain. The exact remainder is (11) restricted to the omitted set, with the same constant $\bar L$. In particular the other factors in the conditional density are never replaced by one-link weights.

### A local bounded field and a direct exceptional term

There is a version with $\|v\|_\infty\le C$ at all large b if the explicit exceptional kinetic term is kept. When $z_e$ is sufficiently close to the group, take a small fixed ball in exponential coordinates at its nearest group element, and take $\bar L$ there. In this ball the negative log density including the coordinate Jacobian has Euclidean Hessian at least $c\kappa I$. Indeed at the identity and at the center of the unperturbed chart the Hessian of $\frac12\|I-\exp X\|_F^2$ is the identity for $-\operatorname{Tr}$. Use compactness, small fixed radii and a bounded Hessian of the log Haar Jacobian. Solve (12) with v the coordinate gradient of a Neumann potential on this ball, pushed forward to the group. The gradient of the right side is bounded by $C\kappa$. The differentiated elliptic equation gives $\|\nabla u\|_\infty\le C/c$ for the potential u. At an interior maximum of the squared gradient use the lower Hessian bound and discard the nonnegative square of the Hessian of u. A nonzero boundary maximum is excluded by the strictly negative normal derivative of that square for a Neumann function on a Euclidean ball with positive curvature. Existence follows by the mean-zero compatibility and Neumann ellipticity at each fixed parameter. The coordinate pushforward is uniformly bounded. Outside the near-group tubes set v zero and retain (11) itself. The omitted events need not be negligible at the order of the physical loss in this bounded version.

### Eliminating the exceptional term at any prescribed mesh power

For every fixed $D>0$ the following changes give

$$
        \sup_{0<s<1}\|{\cal R}_{e,\xi,s}\|_4\le C_N a^D ,
        \qquad \|v\|_\infty\le a^{-C_D}
 \tag{14}
$$

on the fine tails. The second version deliberately allows a polynomially growing coefficient.

* If $\kappa\ge K_D\log(1/a)$, use the local solution just described. Under the actual law conditional on the original endpoints, the difference $z_e-\widehat Y_{1,e}$ has mean of norm at most $2\sqrt3\,b/\kappa$ and Gaussian covariance $s/\kappa$ in each ambient component. Choose $K_D$ sufficiently large using the upper bound on $b/\log(1/a)$. Being outside the near-group tube or the coordinate ball then costs at most $C e^{-c\kappa}$ in probability. On applying conditional contraction in (11), the fourth norm of the omitted part is at most $C C_N\kappa e^{-c\kappa/8}$ by the eighth-norm bound, uniformly up to the open endpoint.
* Otherwise use the entire group and the full $\bar L$, except at $\|z_e\|_F>D_1$, where set v zero. Choose $D_1$ large with the lower bound on $b/\log(1/a)$ to make the omitted fourth norm at most $C_N a^D$ in the same way. On the retained group solve the ordinary Haar Poisson equation

$$
       -\Delta u=\kappa(L-\bar L)\,\frac{d\eta}{d{\rm Haar}},
            \qquad v=\frac{\nabla u}{d\eta/d{\rm Haar}} .
$$

The density and its reciprocal are bounded by $e^{C_{D_1}\kappa}$, and fixed derivatives of the density satisfy the same bound after increasing the constant. The fixed compact group Poisson estimate, for example by Sobolev embedding after applying the inverse on mean-zero functions, gives the second bound of (14).

Use

$$
     m=2+\lceil C'_D(1+b)\log(1/a)\rceil .
$$

Since $\theta^{m-1}\le\exp[-(m-1)/(2(1+b))]$, choose $C'_D$ after $C_D$. Equations (10) and (14) bound the fourth norm of the total error in (13) by $C_N' a^D$. The continuation length $am$ tends to zero, so the assumed positive clearance persists for every fixed source and quadrature. This calculation uses the non-Abelian attenuation only on an actual column of the original Wilson law.

## 7. A weighted response identity for the empirical two-plane

Let

$$
 {\cal D}_{e,\xi,s}=\langle
     v_{\kappa,z_e,\xi}(\widehat Y_{1,e}),\,{\cal B}^{(m)}_e\rangle,
 \qquad
 {\cal A}_{e,\xi,s}=\mathbb E[(U_m-U_s){\cal D}_{e,\xi,s}\mid Z,z].
$$

This makes ${\cal A}={\cal C}(v)$. For arbitrary fixed power K, choose the accuracy D and then m above. At fixed physical geometry and source parameters with a strictly positive lower bound on $P_1$,

$$
 \left|
 \sqrt{b(1-P_0/P_1)}
 -
 \left(\int_0^1\mathbb E_{\pi_1}\mathbb E_Z
          \sum_{e,\xi}|(\operatorname{adj}L_s)^{1/2}
                                 A{\cal A}_{e,\xi,s}|^2\,ds\right)^{1/2}
 \right|\le C_{N,R} a^K .
 \tag{15}
$$

Indeed $\operatorname{adj}L_s\le I$, and on the weighted law $p_1\|A\|^2\le\frac12\operatorname{tr} C_1$. This last trace has bounded second moment by (32) of the pair proof. Apply Cauchy with the fourth norm error in (13), sum the $O_R(a^{-3})$ bonds of both cuts, and use the triangle inequality for the resulting norm. This is valid for a step chosen on the mesh in the stated cleared window. At the chosen step of [ward pairs (44)](ward-pairs.md) the second norm in (15) is bounded by $C\sqrt{b\lambda a}+o_{N,R}(\sqrt a)$. The bounded-field variant of (15) is true with the explicit kinetic remainder from (13) added to ${\cal A}$.

One can first take the supremum of the pairing with a predictable square-integrable array of unit norm, using the same wall, surface and fractional measure as in (15). Thus the equality also tests simultaneous rotations, chosen adaptively from the whole current surface and the walls. The array of raw measurements ${\cal D}$ itself uses only the first transported bond, one temporal column and its spatial magnetic staples through $O((1+b)\log(1/a))$ layers. In particular direct color propagation from the distant insertion contributes less than any prescribed mesh power to this root of the determinant loss. The remaining term is a **conditional covariance**, still at the complete two surfaces. The identity does not assert that the optimal coefficients, or $U_m-U_s$, are local readings.

## 8. Curvature required by the two actual modes

The next identity avoids any singular normalization on a wall carrying little area. Let the Gaussian surface advance through a sequence of steps inside the clear interval, with t in **native** units and $s=t-\lfloor t\rfloor$. Write $A_t(z),B_t(z)$ for the central and outer amplitudes at a given Z, so the normalized density $\rho_t$ is proportional to $A_t B_t$. Here A is an amplitude, distinct from the whitener used only in (6) and (15). Put

$$
  J_t=\nabla U_t,\quad G_t=\mathbb E_Z[J_t^\top J_t],\quad
  W_t=\operatorname{adj}C_t,\qquad
  {\cal I}_t=\mathbb E_{\rm walls}\operatorname{tr}(W_t G_t).
$$

The two columns of J are ambient gradients. In particular ${\cal I}_t=2b P_t'$ inside a step. Denote by $\|T\|_{W}^2$ the sum of the label quadratic forms with weight W in any indicated derivative tensor.

With the same conditional laws as before, the exact identity is

$$
 \begin{split}
 b\,{\cal I}_t'
   &=\mathbb E\|\nabla^2 U_t\|_{W_t}^2
        +2\mathbb E_{\rm walls}\det G_t-2{\cal H}_t,\\
 {\cal H}_t&=\mathbb E\operatorname{tr}
     (W_t J_t^\top (\nabla^2\log B_t)J_t),\\
 \nabla^2\log B_t&=-\kappa I+
              \kappa^2\operatorname{Cov}(\widehat Y_1\mid Z,z) .
 \end{split}
 \tag{16}
$$

Expectation without a subscript includes the walls and the actual conditional surface. The conditional covariance uses the **whole** pair of transported next layers. For the proof write

$$
 \partial_t U_t=-\Delta U_t/(2b)-\nabla\log B_t\cdot\nabla U_t/b .
$$

The material derivative for the surface has drift $b^{-1}\nabla\log B_t$ and diffusion operator $\Delta/(2b)$. Applying it to the quadratic forms of the gradients gives the first and last terms of the first line of (16), as in the time reversal of [(T14)](pressure-and-transport.md). Since the adjugate on symmetric two-by-two matrices is linear, $bW_t'=\operatorname{adj}G_t$, giving exactly $2\det G_t$. The covariance identity follows by differentiating the outer convolution. At a raw junction the gradients just before reaching the group become tangent. The newly started ambient gradient restricts to that same tangential gradient on the group. Hence ${\cal I}$ jumps upwards by the nonnegative contribution of the new normal component. At each fixed mesh the endpoint statement follows in tubular coordinates by cancellation of the common normal Gaussian exponential, as in the raw-junction argument following (T14).

### A positive term for every component of the observed gradient

The independent gauges at the private interior vertices imply an exact lower bound on the first term of (16). For an interior site i, let $V_{i,a}(z)$ be the velocity of its gauge rotation by an orthonormal Lie generator $T_a$ in the metric $-\operatorname{Tr}$. This acts by left multiplication on outgoing ambient matrices and by the opposite right multiplication on incoming matrices. Both cut layers are included. Since $U_t$ is gauge invariant and gauge rotations are orthogonal,

$$
   \nabla^2 U_t[V_{i,a},\cdot]=dV_{i,a} J_t
$$

in column notation. Summing over the interior sites and generators gives

$$
   \sum_{i,a}\|dV_{i,a} J_t\|_{W_t}^2
       =\tfrac83\sum_e n_e\|J_{t,e}\|_{W_t}^2
       \ge\tfrac83\|J_t\|_{W_t}^2 ,
 \tag{17}
$$

where $n_e$ is the number of interior ends, at least one, and $\sum T_a^*T_a=(8/3)I_3$. On the event $\max_e\|z_e\|_F\le D_0$, the map $\alpha\mapsto\sum_{i,a}\alpha_{i,a}V_{i,a}$ has squared operator norm at most $12D_0^2$, by the two ends per edge and at most six edges per site. It follows that

$$
 \mathbb E\|\nabla^2 U_t\|_{W_t}^2
            \ge c_0 {\cal I}_t-O_{N,R}(a^K),\qquad
             c_0=\frac{2}{9D_0^2}.
 \tag{18}
$$

For any prescribed K take the fixed cutoff $D_0$ sufficiently large. To verify the error, a fourth-moment estimate on (11) gives a factor at most $C_N\kappa$ per derivative before discarding the tail. The probability of a large matrix anywhere is at most $C_R a^{-3}\exp[-c \kappa (D_0-\sqrt3)^2]$ by the bridge and the two compact endpoints. Use Hölder with the eighth moment of the next prediction and fourth moment of $W_t$, and sum the $O_R(a^{-3})$ links. Since $\kappa\ge b\gtrsim\log(1/a)$, increasing $D_0$ covers all polynomial factors even at the open endpoint. This is a fixed-parameter estimate in the required order of limits.

For comparison a purely angular lower bound uses the **adjoint** Casimir. For $L_{e,a}$ acting on $z_e$ by $T_a z_e$ the commutator gives on the same good event

$$
 6\sum_{e,a}|L_{e,a}U_t|_{W_t}^2
   =\sum_{e,a,b}|[L_{e,a},L_{e,b}]U_t|_{W_t}^2
   \le4 D_0^2\sum_{e,b}\|\nabla_e L_{e,b} U_t\|_{W_t}^2 .
 \tag{19}
$$

Indeed $\sum_{a}\big|\langle w,T_a z_e\rangle\big|^2 \le\|w\|^2\|z_e\|_F^2$. The six in (19) vanishes for a central generator. The fundamental representation term in (17) also tests normal directions and is geometrically distinct. Neither gives a positive net curvature by itself.

### Consequence on an interior window

Use a continuous positive time weight w, equal to one on a central physical subinterval, decreasing exponentially towards both outside ends with $|w'|\le c_0 w/(2b)$ in native units. Keep fixed positive clear lengths between the central subinterval and both ends. Endpoint terms are smaller than every prescribed mesh power by the bounds on (11) at step starts and the exponential factor. Integrating (16), using the nonnegative jumps and (18), gives

$$
 \boxed{\quad
 2\int w {\cal H}_t\,dt
    \ \ge\ \frac{c_0}{2}\int w{\cal I}_t\,dt
             +2\int w\,\mathbb E_{\rm walls}\det G_t\,dt
             -O_{N,R}(a^K).
       \quad}                                                     \tag{20}
$$

The accuracy in (18) is increased before summing the steps. Integrate first inside each open step, then approach the endpoints. The signed covariance in (16) is taken together, without separately integrating divergent terms. The finite-cutoff heat calculation or the identity itself gives the corresponding improper integrals. In particular a persisting response at any polynomial order calls for a **positive directional surplus over the Gaussian covariance** in the actual conditional law. The conclusion concerns the directions weighted by their squared interaction, including both moving cuts. It leaves open which spatial correlations supply the surplus and gives no absolute lower bound on ${\cal I}$. One cannot replace its covariance by a sum of independent single-link conditionals.

## 9. Where the positive non-Abelian stiffness goes

The direct magnetic second derivative under a simultaneous rotation has a **strictly positive extensive cost** in the number of layers rotated. However, the associated score increment is almost orthogonal to the measured two-plane. The following comparison proves both assertions in the same weighted law. It separates the new issue from a possible failure of angular stiffness itself.

Fix a surface and a unit angular array $v=(v_e)$, measurable from Z and z, with $\sum_e|v_e|^2=1$. This allows either of the two measured directions to choose the rotation, and allows a different choice at each wall. Use the same orientation of the private edges as in §5. For each layer j use the array $v_j$ with entries obtained by the adjoint transports of §5, now for all links simultaneously. Freeze v when taking a derivative. For a function f on that layer write $L_{v_j} f$ for the derivative under simultaneous multiplication by $\exp(\epsilon v_{j,e})$ and $L_{v_j}^2 f$ for the second derivative on that path. If $B_m$ is the remaining outer amplitude after the magnetic weight at layer m, define

$$
 \begin{split}
 Q_m(v)&=\sum_{j=1}^m L_{v_j}\log M_j+L_{v_m}\log B_m,\\
 K_m(v)&=\sum_{j=1}^m L_{v_j}^2\log M_j+L_{v_m}^2\log B_m .
 \end{split}
 \tag{21}
$$

Every time interval used here is shorter than the source clearance. The conditional law up to m at $(Z,z)$ retains all the spatial configurations and all temporal links used along that interval. When the current surface is rotated by v, change the integration variables Y by these same transported rotations. The Haar Jacobian at each fixed array of temporal links is one. All kinetic factors stay fixed, including between the simultaneously varied layers. Differentiating the resulting integral twice gives

$$
 L_v\log B_t=\mathbb E[Q_m\mid Z,z],\qquad
 L_v^2\log B_t=\mathbb E[K_m\mid Z,z]+\operatorname{Var}(Q_m\mid Z,z).
 \tag{22}
$$

The score $Q_m$ is also a martingale as the exposed length m increases, by the first identity on the remaining segment. Thus for $\ell<m$,

$$
 \mathbb E[(Q_m-Q_\ell)^2\mid Z,z]
          =\mathbb E[K_\ell-K_m\mid Z,z].
 \tag{23}
$$

The endpoint Hessian on the left of (22) has disappeared. Signed curvature at a fixed surface alone would not have justified separating the two terms in (22).

### Direct stiffness over a column

For definiteness let $\ell=\lceil C_D(1+b)\log(1/a)\rceil+2$ and $m=2\ell$. The constant may be increased for any prescribed error power D. Let $\widehat{\mathbb E}$ mean average at the actual surfaces at fixed Z followed by $d\pi_1$ from (6). In particular all later column laws are unmodified. At fixed physical parameters and the same positive lower bound on $P_1$,

$$
      c b(m-\ell)
       \ \le\ -\widehat{\mathbb E}\sum_{j=\ell+1}^m L_{v_j}^2\log M_j
       \ \le\ C b(m-\ell).
 \tag{24}
$$

The constants can be chosen absolute on the ordered fine tail. Here is the lower bound.

For a spatial plaquette p write $W_p=\dot U_p U_p^{-1}$ for its left velocity under $v_j$. Differentiating the four factors gives

$$
 -\partial_\epsilon^2\Re\operatorname{Tr}U_p
       \ge |W_p|^2-C\|U_p-I\|_F\sum_{e\in p}|v_{j,e}|^2 .
 \tag{25}
$$

Indeed $\ddot U_p=(W_p^2+\dot W_p)U_p$, $\dot W_p$ is traceless and both matrix norms are bounded by a fixed multiple of the indicated sum of squared velocities. The same calculation gives the upper bound in (24).

Use the plaquette choice of [conditional pair angular §4](conditional-pair-angular.md). For each oriented private edge starting at x, go along it, back in a positive tangential direction distinct from its axis, back along the parallel edge, then forward tangentially to x. The initial edge may point towards either wall. All other nonfixed bonds in that square start at vertices different from x, using positive tangential orientations. Conditional on the spatial data and all other temporal columns, the initial edge is the only term of $W_p$ using the column at x. Hold also the first partial step fixed. By the variance version of (9) the conditional expected square is at least $(1-\theta^{2(j-1)})|v_e|^2$. No projection on a centralizer is needed for this direct Hessian. A square is used at most four times. Consequently

$$
            \widehat{\mathbb E}\sum_p |W_p|^2
                            \ge(1-\theta^{2(j-1)})/4 .
$$

For the error in (25), fix a small constant $\epsilon>0$. On the ordinary Wilson cube the probability that a specified family of distinct plaquettes all have $\|U_p-I\|_F>\epsilon$ is at most $\exp(-c_\epsilon b\,|\mathcal P|)$ at sufficiently large b. To verify the bound use through-site reflection on unit cells of the even cube. Assign a positive-coordinate plaquette to the cell with its base as lower corner. Select one per occupied cell, losing at most a factor six. Reflection positivity on the closed cells allows factors on the reflecting boundary by conditioning on that boundary. In each fully replicated event at least a quarter of the cell count consists of distinct bad plaquettes, since a face belongs to at most four four-cubes. The unnormalized weight is bounded by the exponential of minus $b\epsilon^2/2$ per such plaquette. A Haar ball of radius $b^{-1/2}$ on every link gives a lower bound $\exp[-C|\Lambda|\log b]$ on the ordinary partition integral, where $|\Lambda|$ counts the sites. Taking the chessboard root proves the assertion. This argument uses the even, isotropic original cube only.

It follows that except on a set of probability smaller than any prescribed mesh power, every one of the tested link columns meets bad incident spatial plaquettes in at most a fixed small fraction $\eta$ of the layers $\ell+1,\ldots,m$. A union bound over the bounded number of incident choices per layer, the subsets of these layers and $O_R(a^{-4})$ possible starting placements is absorbed by $\exp[-c_\epsilon b\eta(m-\ell)]$. The change to $\pi_1$ preserves the conclusion by Cauchy and the fourth moments of the rows. Since $|v_{j,e}|=|v_e|$ throughout the transport, summing the last term of (25) over layers and faces costs at most $C(\epsilon+\eta)(m-\ell)$ off that exceptional set, even for an adaptive unit array. Take the two small constants sufficiently small. This proves (24) without putting the empirical gradient in an unweighted weak-field law.

### Endpoint terms and the invisible part

At either $k=\ell,m$ the averaged endpoint term obeys

$$
           |\widehat{\mathbb E}L_{v_k}^2\log B_k|\le C b^2 .
 \tag{26}
$$

Twice differentiating the first remaining kinetic step bounds each link-pair entry of the Hessian by $C(b+b^2)$. Pairs of edges with the same initial site give a bounded number of terms per edge, estimated directly. If their initial sites differ, hold all spatial configurations and the other columns fixed and average the adjoint transport in just one free column. Its mean brings the factor $\theta^{k-1}$, since both vectors at the current cut and the endpoint Hessian are independent of these temporal link variables in that conditioning. The other column may be adjacent but is held fixed. The crude price from summing absolute values is $O_R(a^{-3})\sum_e|v_e|^2$, absorbed by the choice of $\ell$. This argument does not assert independence of adjacent columns.

Together (23)–(26) give

$$
             c b\ell\le\widehat{\mathbb E}|Q_m-Q_\ell|^2
                              \le C b\ell .
 \tag{27}
$$

Here $b^2=o(b\ell)$. Now retain all walls, the current surface and its first step, every raw spatial configuration and all data outside the free temporal steps on this continuation. Call the resulting information $\mathscr S$. The pointwise conditional means of each transported component in (21) are at most $C b\theta^{j-1}|v_e|$ at layer j, by conditioning first on all other columns. Hence

$$
  \big\|\mathbb E[Q_m-Q_\ell\mid\mathscr S]\big\|_{L^2(\pi_1)}
       \le C_R a^{-3/2} b(1-\theta)^{-1}\theta^{\ell-1}
       =O_R(a^D)
 \tag{28}
$$

after increasing $C_D$. This is uniform in the chosen simultaneous rotation. The notation includes the actual history average given the weighted walls. No unprojected temporal holonomy has been fixed. The transported rotations are used only in differentiating the Wilson weights.

In particular $Q_m-Q_\ell$ has substantial variance in (27), but its pairing with **any unit reading of the measured private spatial data**, including the other time of the pair and arbitrary wall modulation, is bounded by (28). The energy in that term comes from temporal-link fluctuations which those readings do not see. For an explicit statement at the moving pair, $\partial_v U_s$ contains the conditional covariance of $U_m$ and $Q_m$, together with the terminal derivative in (8). The part $Q_m-Q_\ell$ can be removed at cost smaller than every prescribed power in the cofactor-weighted norm, by (28) in its pointwise form and the prediction moments. The same proof applies with the full other private history held fixed. Thus even a lower bound for the cost of a long simultaneous rotation, with positive magnetic stiffness on the actual contributing walls, cannot be charged in that amount to the determinant loss. The covariance of the shorter response in (15) is the remaining dynamical quantity.

## 10. Off-diagonal curvature as a two-tube covariance

The surplus required in (20) can be measured with the same short magnetic work variables, with a contact only when the two differentiated bonds occur on one spatial plaquette. Keep the two bonds distinct. The single-bond diagonal can already be read from its one-link conditional covariance in (16).

Use the fields v of (12) in directions $(e,\xi)$ and $(f,\eta)$, denoting their transported arrays by $v_{e,j}$, $v_{f,j}$. They are supported on the corresponding bond alone in each layer. For $e\ne f$, (7)–(14) give the identity to any fixed power K,

$$
 \begin{split}
 \partial_{e,\xi}\partial_{f,\eta}\log B_t
   ={}&\operatorname{Cov}({\cal D}^{(\ell)}_{e,\xi,s},
                   {\cal D}^{(2\ell)}_{f,\eta,s}\mid Z,z)\\
      &+\mathbb E\left[\left.
           \sum_{j=1}^\ell L_{v_{f,j}}L_{v_{e,j}}\log M_j
                                      \right|Z,z\right]
        +O_{L^4}(a^K).
 \end{split}
 \tag{29}
$$

The two superscripts give the numbers of layers in (7). The error is in the actual unweighted law, with constants allowed at the fixed physical parameters and uniform over the interior fractions. The asymmetric lengths leave a complete final stretch to average the second color column, even when both bonds start at one vertex. Either ordering is valid and they may be symmetrized. When the bonds lie on opposite moving surfaces the contact is absent.

For the proof put $S_e=\kappa(L(\widehat Y_{1,e})-\bar L)$ with the direction understood, $R_e$ its restriction to the omitted set of (12), and $T_e^{(m)}=L_{v_{e,m}}\log B_m$. Integration by parts as in (8) gives, with current conditioning implicit, for a test F up through layer m,

$$
 \mathbb E[S_e F]=\mathbb E[( {\cal D}_e^{(m)}+T_e^{(m)}+R_e)F]
                 +\mathbb E\sum_{j=1}^m L_{v_{e,j}}F .
 \tag{30}
$$

The derivative acts on every explicit argument of F in these layers. The vectors in the first layer have zero flux on the chart boundary when it is present. For later layers their coefficients are independent of the differentiated variables. Take $F=S_f$, $m=\ell$. The last term vanishes. In the term $\mathbb E[{\cal D}_e^{(\ell)} S_f]$ use (30) for f up through $2\ell$. The derivative gives precisely the contact in (29), since the first coefficient on e uses a different link. The remaining endpoint on f contributes an adjoint carried past the entire support of the first measurement. Its last $\ell-1$ full temporal links give the factor $\theta^{\ell-1}$.

For clarity, the first endpoint term $\mathbb E[T_e^{(\ell)}S_f]$ needs a bound even as $\kappa\to\infty$. Use (12) for f on $Y_1$ **only**, retaining all later layers. Its derivative on $T_e^{(\ell)}$ vanishes. The two derivatives of the density at $Y_1$ are the spatial magnetic force and the next kinetic force, bounded by $C b$. The remaining free column in the first endpoint term still has at least $\ell-2$ steps. No factor $\kappa$ is left except on an omitted event. For $R_e S_f$ use the bound $C\kappa^2$ on the omitted event. The other omitted products can cost the polynomial factors of the opposite v and the finite sum of magnetic forces. In the large-$\kappa$ regime of (14) both fields are uniformly bounded. In the moderate regime take $K_D$ first. The growth of the group solution at cutoff $D_1$ is at most $\exp[C(1+D_1)K_D\log(1/a)]$ times a fixed polynomial, whereas the exceptional probability has exponent at most $-c(D_1-\sqrt3)^2\log(1/a)$. Increasing $D_1$ therefore covers all these products. Then take the column length coefficient large enough for the remaining polynomial costs. These arguments also give the corresponding bounds on means in (30), so subtracting the product of means proves (29).

One can insert (29) into the weighted integral in (20). To see the needed uniformity, first apply (13)–(14) with one fixed accuracy to bound the unweighted fourth norm of each component of J by a polynomial in $1/a$, uniformly in s. Use a fresh, sufficiently high accuracy in (29), with Hölder exponents $4,2,4$ for the Hessian error, the product of gradients and $W_t$. The two link sums and native steps cost only further fixed powers at fixed R. This leaves an arbitrarily small mesh-power error in the integrated form.

This identifies the contribution of the actual interaction that is missing from any independent-link test. The off-diagonal conditional covariance of two short, generally separate, tubes can enter with all coherent spatial coefficients of the observed pair. Locality of each tube does not imply locality of that covariance after the rest of the Wilson history is integrated out.

## 11. Which simultaneous rotations can move the two empirical modes?

Take $\ell$ as in §9, and now take m as large as a fixed physical length divided by a, staying inside the source clearance. For example take $m=\lfloor T/a\rfloor$ with $0<T\le N/8$ in the window of [ward pairs (44)](ward-pairs.md). For any $\ell\ll m$ in this range, the following is a conditional, simultaneous estimate. It is not necessary to fix the two directions before observing the walls and the current surface.

At given Z and z let S be the symmetric angular Hessian of $\log B_t$ along simultaneous left rotations, so $\langle v,Sv\rangle=L_v^2\log B_t$. Let $C_m^{\rm all}$ and $C_m^{\rm obs}$ be the covariance matrices of the scores $Q_m$ and $\mathbb E[Q_m\mid\mathscr S]$, respectively, at the same conditioning. They are matrices on the real angular arrays, of dimension $d_{\rm ang}$ equal to eight times the number of private bonds on both cuts. At any fixed fraction, except on a set of weighted probability smaller than any prescribed mesh power, simultaneously

$$
 \begin{split}
 S&\succeq -C b I,\qquad
         (S+C b I)_{ii}\le C' b^2,\\
 C_m^{\rm all}&\succeq S+c b m I,\qquad
 C_m^{\rm obs}\preceq 2 S+C' b\ell I .
 \end{split}
 \tag{31}
$$

The constants are independent of the member of the measured two-plane. The exceptional set uses the product of $\pi_1$ and the true surface law given each Z. The bounds also hold with an integrated fractional exception.

For the first line rotate only $Y_1$ together with z, keeping $Y_2$ and all temporal links fixed while changing integration coordinates. The two remaining differentiated factors are the spatial magnetic weight and the next kinetic step. Their total log second derivative is bounded below by $-C b\|v\|^2$ by bounded plaquette incidence. The covariance of their scores is nonnegative, and each single coordinate score is bounded by $C b$. This proves the first line, including arbitrarily close to the raw junction, without a $1/(1-s)$ factor.

For the second line, (25) and the one-column calculation give

$$
      -\mathbb E[\textstyle\sum_{j=1}^m L_{v_j}^2\log M_j\mid Z,z]
                          \ge c' b m\|v\|^2.
$$

This follows exactly as for (24), allowing the first $\ell$ layers a cost of $C b\ell$. The conditional probability of the simultaneous bad-column event used there is small outside the stated exceptional set by Markov's inequality. That event covered **all** columns together. Its complement therefore gives the error estimate in (25) uniformly in v. The endpoint bound (26) works conditional on $Z,z$ by the same averaging of one column for each off-site pair, with the shared initial step held. Thus its $O(b^2)$ bound is absorbed in $c'bm$, proving the lower covariance inequality from (22). The same endpoint estimate at $\ell$ gives $\operatorname{Cov}(Q_\ell\mid Z,z)\preceq S+C b\ell I$. Equation (28) in its pointwise form also applies for the longer m, since the geometric series of transported means is summable. Conditional contraction and the squared triangle inequality give the upper covariance inequality.

For $\ell\le u\ll m$, let E be the spectral projection of S above $bu$. The positive matrix in the first line of (31) gives

$$
         \operatorname{rank}E\le C(b/u)d_{\rm ang},\qquad
                         E_{ii}\le C b/u .
 \tag{32}
$$

For any $v\perp\operatorname{ran}E$ and any scalar Y measurable in $\mathscr S$, including either normalized empirical mode at layer m and any linear combination chosen at the current conditioning,

$$
 \frac{|\operatorname{Cov}(Q_m(v),Y\mid Z,z)|^2}
      {\operatorname{Var}(Q_m(v)\mid Z,z)\operatorname{Var}(Y\mid Z,z)}
        \le C\frac{\ell+u}{m}.
 \tag{33}
$$

The fraction is zero if Y has zero variance. This is conditional least squares, (31), and the bound $-C b I\preceq S$. In fact (33) bounds the squared cosine with the **entire** space of such centered readings, regardless of its dimension.

There is a coordinate version with no spectral restriction. For any v with at most k nonzero angular coordinates the first line of (31) and Cauchy in the positive quadratic form give

$$
               \text{left side of (33)}
                      \ \le C(\ell+b k)/m .
 \tag{34}
$$

For fixed physical T and any $0<\epsilon<1$, one may take $u=a^{-1+\epsilon}$ in reference units. The fraction in (32) then tends to zero as $O(b a^{1-\epsilon})$, and the bound in (33) as $O(a^\epsilon/T)$. To have a squared correlation above a fixed positive number one must use at least order $T/(ab)$ coordinates in (34). More specifically a unit v with squared correlation at least $\eta>0$ must satisfy

$$
                     \langle v,Sv\rangle
                          \ge c\eta b m-C b\ell .
 \tag{35}
$$

All these tests keep the physical source and T fixed before the ordered limits.

For an exact interpretation on the given rows, vary z in the direction v in their conditional prediction. Since $U_m$ is then differentiated as well, the exact response is

$$
   L_v U_t=\operatorname{Cov}(U_m,Q_m(v)\mid Z,z)
                      +\mathbb E[L_{v_m}U_m\mid Z,z].
$$

The terminal term is negligible by (9)–(10), also after the fixed wall normalization by (6). Thus the directions tested in (33) are the ones entering the measured derivative. A large direct cost for an arbitrary rotation is compatible with a very small response in both empirical modes. In particular its extensive part in (27) cannot supply a positive lower bound on the determinant loss. Equations (15), (29) and (31) separate the part that is observable. A lower bound on the coherent conditional magnetic correlations in that part, or a mechanism ruling out the residual posterior curvature in (20), is still missing.

## 12. A sharper averaged restriction from Gaussian prediction

The exceptional dimension in (32) satisfies a better estimate on an interior fraction of the interpolation. For $0<\delta<1/2$, with u as in (32),

$$
        \int_\delta^{1-\delta}
           \mathbb E_{\pi_1}\mathbb E_Z
                \frac{\operatorname{rank}E}{d_{\rm ang}}\,ds
                              \le C_\delta u^{-2}+O_{N,R}(a^K)
 \tag{36}
$$

for any fixed error power. In particular, at a fixed nonzero squared-correlation threshold in (35), the fraction of directions required at physical time T is of order at most $a^2/T^2$, in the sense of the spectral projection and this averaged bound. A chosen vector can still follow one such exceptional direction.

Let Y denote the whole transported next pair $\widehat Y_1$, and X the inner starting pair of this step. Given $Z,X,Y$, the actual surface is a Brownian bridge from X to Y. Keeping $Z,X$ fixed, the sufficient observation

$$
           \frac{b}{1-s}\big(z-(1-s)X\big)
               =\tau Y+W_\tau,\qquad \tau=bs/(1-s),
$$

has Gaussian noise of covariance $\tau I$, independent of Y. As a process this is the usual time change of the bridge. Its endpoint posterior at each s is independent of X given $Z,z$, by factorization into the two heat legs. Denote the posterior covariance by $\Sigma_s$. In the additive observation the conditional mean of Y has stochastic differential $\Sigma_s$ times the innovation Brownian increment in $\tau$. Indeed the posterior weights are proportional to $\exp(Y\cdot y-\tau |Y|^2/2)$ at observation y against the initial conditional law. Differentiation gives the covariance as spatial derivative, and the mean is a martingale. The innovation has identity bracket with zero conditional drift. Itô isometry and the elementary estimator $y/\tau$ give

$$
    \int_{\tau_0}^{\tau_1}\mathbb E[\operatorname{tr}\Sigma_s^2\mid Z,X]\,d\tau
        \le \mathbb E[\operatorname{tr}\Sigma_{s_0}\mid Z,X]
        \le d_{\rm amb}/\tau_0 ,
 \tag{37}
$$

where $d_{\rm amb}$ is the ambient dimension, $18/8$ times $d_{\rm ang}$. No independence of the posterior links occurs in this calculation. The law $\pi_1$ is fixed across all fractions, so (37) can be integrated against precisely that wall weight and the original starting-slice distribution conditional on Z.

For $D_z v=(v_e z_e)_e$, differentiating the current Gaussian factor twice in a frozen angular direction gives

$$
   \langle v,Sv\rangle
      =\kappa^2\langle D_zv,\Sigma_s D_zv\rangle
           +\kappa\sum_e\langle\mathbb E[Y_e\mid Z,z],\,v_e^2 z_e\rangle_F .
$$

On $\max_e\|z_e\|\le D_0$ the last term has absolute value at most $C D_0\kappa\|v\|^2$ and $\|D_z\|\le D_0$. Since $\kappa\le b/\delta$ in the indicated window and $d\tau/ds\ge b$, (37) gives the averaged upper bound $C_\delta b^2d_{\rm ang}$ for $\operatorname{tr} S^2$ on this event. Outside it use the trivial dimension bound, the Gaussian tail and the same change to the actual wall weight as in (18). Dividing by $b^2 u^2 d_{\rm ang}$ proves (36).

There is a bound up to the raw junctions. With $M(\tau)=\mathbb E[\operatorname{tr}\Sigma_s\mid Z,X]$, the isometry behind (37) gives $-M'=\mathbb E[\operatorname{tr}\Sigma_s^2\mid Z,X]$. Since $\kappa=b+\tau$,

$$
 \int_\delta^{1-\delta}\kappa^4\mathbb E[\operatorname{tr}\Sigma_s^2\mid Z,X]\,ds
       =b\int_{\tau_0}^{\tau_1}(b+\tau)^2(-M')\,d\tau
                         \le C b^2d_{\rm amb}/\delta .
$$

Use integration by parts and $M(\tau)\le d_{\rm amb}/\tau$ at the endpoints corresponding to $\delta,1-\delta$ and inside. The integral of $\kappa^2$ there is at most $b^2/\delta$. Thus (36) has $C_\delta\le C/\delta$ before the separate tail error. On the excluded fractions use (32), whose trace estimate from the first line of (31) does not need a good surface. Taking $\delta=(bu)^{-1/2}$ gives

$$
       \int_0^1\mathbb E_{\pi_1}\mathbb E_Z
          \frac{\operatorname{rank}E}{d_{\rm ang}}\,ds
           \le C \frac{\sqrt b}{u^{3/2}}+O_{N,R}(a^K).
 \tag{38}
$$

In (35) take $u=c'\eta m$ with a sufficiently small fixed $c'>0$, for each fixed $\eta>0$. The spectral estimate uses only $u\ge\ell$, including this fixed fraction of m. In particular at physical T the averaged fraction is $O_\eta(\sqrt b(a/T)^{3/2})$ for the full step and $O_{\delta,\eta}((a/T)^2)$ on its fixed interior. The rank bound controls a whole family of simultaneous probes. It does not impose a lower bound on the loss of two directions chosen in that family.

## 13. Projection of the actual measured pair on all long rotation scores

There is a stronger estimate in **absolute normalized prediction variance** when one uses the specific pair on its observed slow window. Take the final h, physical T and $d\pi_h$ of [ward pairs (44)](ward-pairs.md), with h and $h-T$ on the grid, and take $A=C_h^{-1/2}$ on positive-weight walls, fixed through the window. Work at current native position t in the earlier half

$$
        I=[(h-T)/a,(h-T/2)/a],\qquad m=h/a-\lfloor t\rfloor .
$$

Here $U_m$ in the continuation means exactly the final prediction $U_h$, and every score in (21) ends on those same two final layers. At the current conditioning let $\Pi_Q$ be least-squares projection onto the span of **all** centered $Q_m(v)$, with v chosen from the walls and the current surface. Then

$$
 \frac1{|I|}\int_I \mathbb E_{\pi_h}\mathbb E_Z
       \big\|\Pi_Q(A U_h)\big\|_{L^2(\cdot\mid Z,z)}^2\,dt
 \le C\,\frac{a^2}{T^2}\left(1-\frac{P_{h-T}}{P_h}\right)
               +O_{N,R,T}(a^K)
 \le C'\frac{a^2\lambda}{T}+O_{N,R,T}(a^K).
 \tag{39}
$$

The norm sums both components. The same bound includes every choice of simultaneous angular probe in this score span.

Indeed (31) gives $C_m^{\rm all}\succeq c b m I$ on the good surfaces since $m\ge T/(2a)$. Its proof uses only a fixed exterior weight on the walls with bounded second moment and so applies to $\pi_h$. Conditional least squares bounds the squared projection by the squared Hilbert–Schmidt norm of the cross covariance divided by $c b m$. The final formula of §11 replaces that covariance by the angular gradient of $A U_t$ up to arbitrary mesh powers, including the sum over all coordinates by (10). On $\max_e\|z_e\|\le D_0$ the squared angular gradient is at most $D_0^2\|\nabla(AU_t)\|^2$. On exceptional surfaces use the second moment of $A U_h$ conditionally, then average the exceptional indicator using $p_h\|A\|^2\le\operatorname{tr}C_h/2$, the eighth moments and Hölder. The arbitrary mesh power remains available. Finally (5) gives on the full window

$$
 \int_{(h-T)/a}^{h/a}\mathbb E_{\pi_h}\mathbb E_Z
           \|\nabla(AU_t)\|^2\,dt
   = b\,\mathbb E_{\pi_h}\operatorname{tr}(I-A C_{h-T}A)
   \le 2 b(1-P_{h-T}/P_h).
$$

Use $1-x\le1-xy$ for $0\le x,y\le1$ on the two eigenvalues. Substituting $m\ge T/(2a)$ and $|I|=T/(2a)$ proves (39). This is a response of the two measured directions to the full unaveraged rotation scores. Conditioning the scores themselves on the spatial data before normalizing them removes the lower covariance $c b m I$. Such conditionally averaged magnetic tests constitute a separate problem.

## 14. After integrating out the temporal transports

The next calculation addresses that problem. It uses two more properties of the actual fine Wilson histories, [local Wilson limit (4)](../local-wilson-limit.md) and [temporal spin (1)](../temporal-spin.md). In particular require the stated divisible native side and the uniform fixed-order plaquette moments there. We do not assume Gaussianity of the law given the two walls. The conditional score comparison is in **trace per angular coordinate**. Exceptional directions may still include the physical modes.

Keep the window and endpoint weighting $\pi_h$ of §13. Write $d=d_{\rm ang}$, and use a hat on expectation to include the true conditional histories and this wall weighting. Keep Z and the current Gaussian surface z, the inner raw pair and all private spatial layers through $Y_m$, without supplying any of the private temporal links, even on the first partial step. Call this record $\mathcal R_m$. Let $C_m^{\rm sp}$ denote the covariance given $Z,z$ of $\mathbb E[Q_m\mid\mathcal R_m]$, with the score array indexed by initial angular coordinates. This is a further projection beyond §11.

For $k\le m$ the score martingale gives

$$
 C_m^{\rm sp}\succeq C_k^{\rm sp}= C_k^{\rm all}-D_k,\qquad
 D_k=\mathbb E[\operatorname{Cov}(Q_k\mid\mathcal R_k)\mid Z,z]\succeq0 .
 \tag{40}
$$

One conditions first on the complete segment through k, then on its spatial record. These are nested records at a fixed initial surface. For $1\ll k\ll b$ the following estimate is uniform in the allowed starting positions,

$$
              \frac{\widehat{\mathbb E}\operatorname{tr}D_k}{b k d}
                    \le C_N k(k/b)^{2/5}.
 \tag{41}
$$

To see this take a single column and set $R_j=\operatorname{Ad}_{g_{j,x}}$. As a trial measurement replace each $R_j$ by its predictor $\widehat R_j$ from the two neighboring full spatial layers. Under the original unweighted law, conditioning on all spatial layers makes the different temporal steps independent, so the product of those predictors predicts the whole adjoint column. This calculation ignores z for constructing a trial, also on the first step. For $j\le k$,

$$
 \mathbb E\|R_0\cdots R_{j-1}-\widehat R_0\cdots\widehat R_{j-1}\|_F^2
         \le \sum_{i<j}\mathbb E(8-\|\widehat R_i\|_F^2)
         \le C j/b .
 \tag{42}
$$

The first inequality follows by telescoping the loss of squared Frobenius norm of the product of contractions, the last by temporal spin (1). The reversed arm uses the transposes and reversed order. If the trial uses spatial coordinates of the other half, it can first be given that independent history at fixed Z. It adds no information about the free half, and conditional averaging removes it at no larger squared error. The averaging over z in (42) is permissible since the trial and the targeted columns ignore z. The wall weight is restored next.

Each component of $b^{-1/2}L_e\log M_j$ has bounded fixed moments by the plaquette estimate. The same holds for $b^{-1/2}L_e\log B_k$, a conditional expectation of a scaled electric plaquette derivative. The matrix error in (42) is bounded pointwise by a constant. Hölder with exponents $4,5/2,20/7$ on the weight $p_h/P_h$, the squared matrix error and the squared scaled force therefore bounds the weighted single-term mean squared error by $C_N b (j/b)^{2/5}$. The fourth moment of the weight uses exactly the eighth moment of the rows. Sum the at most $k+1$ terms per coordinate with Cauchy, then sum the coordinates to get (41). The estimate does not multiply the single-step error by the number of spatial sites after taking the normalized trace.

## 15. A lower form for the measured covariance

Let $\bar z$ be a nearest group representative at each current private ambient link, with the original inner wall links on the fixed boundaries. Ties can be resolved measurably. Let $\mathsf C_{\bar z}$ be the array of left plaquette velocities in the two spatial layers, varying the private bonds in their left frames and holding the walls fixed. We obtain

$$
 \frac{C_m^{\rm sp}}{b k}\succeq
      \mathsf C_{\bar z}^*\mathsf C_{\bar z}-E_k,\qquad
 E_k\succeq0,\qquad
 \frac1d\widehat{\mathbb E}\operatorname{tr} E_k
       \le C_N\left[\frac1k+\frac{k}{\sqrt b}
                                      +k(k/b)^{2/5}\right].
 \tag{43}
$$

This comparison holds at each fraction, in the actual conditional law. The error need not be small in operator norm.

First use (22) through k steps. The initial angular Hessian S has lower bound $-C b I$ by (31). The negative of the last Hessian of $\log B_k$ has the following lower bound. On differentiating the first remaining kinetic step the direct log second derivative has norm at most $C b$. Its score covariance is positive with **expected trace** at most $C_N b d$ by the same plaquette moment and wall weighting as in (41). Pulling back by adjoint transport preserves its trace. Thus the endpoints together cost at most $C_N/k$ in (43). This avoids the much larger worst-case endpoint estimate used for long columns.

For each intervening magnetic layer, conjugate all its links by their end transports into the initial frames. The transformed left velocities are exactly the original v. Spatial Wilson traces and their derivatives are unchanged under this simultaneous frame change, with the held wall links transported as well. Each resulting link differs from $\bar z_e$ in weighted mean chord by at most $C_N(j+1)/\sqrt b$. This follows by telescoping the j temporal plaquette chords and the first Gaussian bridge error. For the latter use the compact endpoints and the bound on the temporal plaquette chord, with the nearest group projection costing at most twice the error. All these estimates use Hölder against the same wall weight.

On each fixed plaquette, the negative second derivative divided by b differs from its squared left velocity at $\bar z$ by at most

$$
   C\left[\|I-\bar z_p\|+
         \sum_{e\in p}\|\widehat Y_{j,e}-\bar z_e\|\right]
                                \sum_{e\in p}|v_e|^2 .
$$

Here $\widehat Y_{j,e}$ denotes its full transport to the starting frame. This follows from (25) with an absolute error and the Lipschitz bound on the finite transport products. The first term has weighted mean $O_N(b^{-1/2})$ by the same comparison to the initial layer. Sum over the bounded plaquette incidences. The error is a positive diagonal majorant of normalized trace $O_N(k/\sqrt b)$ after averaging. Together with (40)–(41) this proves (43). This argument compares the physical magnetic response to the actual angular projection of the score measured by spatial configurations. It uses neither the bare unprojected score for the normalization nor an independent redrawing of the next layer.

### Transverse directions

Write $\mathsf D_{\bar z}$ for the infinitesimal spatial gauge gradient with zero boundary values on the walls. Use the transverse subspace
$\mathcal T=\ker\mathsf D_{\bar z}^*$. It is defined in the nearest group frames. At an interior Gaussian fraction we make no identification of this space with the whole tangent space of the ambient measurement.

For $0<\eta<1$ and a native side L with $1\ll L\ll R/a$, the expected fraction, divided by d, of eigenvalues below $\eta$ of
$\mathsf C_{\bar z}^*\mathsf C_{\bar z} +\mathsf D_{\bar z}\mathsf D_{\bar z}^*$
is at most

$$
        C\eta^{3/2}
           +C_N\left[L^{-1}+\frac{La}{R}
                         +\frac{L^2}{\eta\sqrt b}\right].
 \tag{44}
$$

Partition the private regions into cubes of side L and allow a residual strip of thickness $O(L)$. Discarding all crossing rows and columns, and replacing the operator by periodic ones on the cubes, changes its count by at most a rank fraction $C(L^{-1}+La/R)$. Inside each cube take a coordinate tree. Every edge differs from the identity in this frame by a chord bounded by a sum over $O(L^2)$ elementary face chords. One can commute steps on the tree paths, or use a rectangular filling of each of the tree loops. Thus the expected mean edge deviation is $O_N(L^2/\sqrt b)$. The finite stencil of the displayed operator differs from its flat version in normalized trace norm by at most a constant times this mean deviation, apart from the already counted boundary rows. This follows by summing the absolute entries of its bounded-size blocks. The flat operator is the scalar lattice Laplacian on each component, whose frequency count below $2\eta$ is at most $C(\sqrt\eta+L^{-1})^3$ per site. Eigenvalue perturbation by trace norm, divided by $\eta$, gives (44).

On $\mathcal T$ the extra gauge term is zero in quadratic form. Apply min-max to (43) and (44), adding the possible rank of eigenvalues of $E_k$ above $\eta$. With

$$
        k=\lfloor b^{1/5}\rfloor,\qquad
        L=\lfloor b^{1/10}\rfloor,\qquad \eta=b^{-1/25},
$$

one obtains a measurable subspace $\mathcal T_{\rm good}\subset\mathcal T$ with

$$
 \frac1d\widehat{\mathbb E}\big(\dim\mathcal T-\dim\mathcal T_{\rm good}\big)
            \le C_N b^{-3/50}+O(L a/R),\qquad
 \langle v,C_m^{\rm sp}v\rangle\ge c b^{1+4/25}\|v\|^2
                 \quad (v\in\mathcal T_{\rm good}).
 \tag{45}
$$

Use the spectral projection of the compressed observed covariance above $b k\eta$, with $2\eta$ in (44). The lower form holds for every $m\ge k$ in the source-free window, choosing the good subspace for the relevant observed covariance. Equivalently one can choose it already at k and use monotonicity (40) for all later m. Its complement may still include a concentrated low-frequency response.

## 16. The two measured rows against spatially observed rotations

Return to the earlier half I of the physical window in §13. At each position take the centered scores **after conditioning on the spatial record** $\mathcal R_m$, and use the good transverse subspace (45). Denote by $\Pi_{\rm good}^{\rm sp}$ conditional least squares onto their entire span at that position. Then

$$
 \boxed{\quad
 \int_I \mathbb E_{\pi_h}\mathbb E_Z
       \|\Pi_{\rm good}^{\rm sp}(A U_h)\|_{L^2(\cdot\mid Z,z)}^2\,dt
 \le C b^{-4/25}(1-P_{h-T}/P_h)+O_{N,R,T}(a^K) .
 \quad} \tag{46}
$$

Time t is in native units, with **no division by the number of layers**. The numerator in the conditional least-squares bound is unchanged by conditioning each score on the spatial record, because $U_h$ uses only the last spatial layers and Z. The denominator for the simultaneous span is now bounded below by $c b^{1+4/25}$ in (45). Apply the same angular derivative and martingale isometry as in (39). In particular the error surfaces with large Gaussian matrices are handled under the original determinant weight, without dividing a wall error by a small Gram eigenvalue. Equation (46) bounds the sum of the separate squared projections. It makes no claim about a jointly fitted space that reads all starting times simultaneously.

Thus a uniformly positive contribution to the empirical prediction explained by these averaged rotations cannot come from the bulk of the covariantly transverse angular space. What is left is the exceptional part in (45), longitudinal or ambient measurements not represented by these angular probes, and the possibility that the determinant loss itself is very small. A bound on the fraction of directions alone does not control its intersection with a selected two-plane.

### Joint use on successive disjoint intervals

For a version that allows joint fitting, take $\ell=\lceil C_K(1+b)\log(1/a)\rceil+2$ as in §9, and retain every deterministic start t in a list with successive separations $\ell$ in native units. Let the starting offset be uniform in $[0,\ell)$ from the left end of the full physical window. Keep only the complete blocks ending by h. Each score is now exposed only through $\ell$, including conditioning out the private temporal links as in (40). Use the good transverse subspace for this shorter exposure and center the score at its own starting surface. Allow its linear coefficients to be arbitrarily chosen from the **entire preceding central history**, including the initial surface and Z. Take the closed span ${\cal V}$ of all such sums in one half with the indicated wall weight. Then

$$
   \mathbb E_{\rm offset}
     \big\|\operatorname{Proj}_{\cal V}\,[A(U_h-U_{h-T})]\big\|_2^2
        \le \frac{C b^{-4/25}}{\ell}(1-P_{h-T}/P_h)
                                  +O_{N,R,T}(a^K).
 \tag{47}
$$

The two components are summed. To prove this, conditional on the starting surface the future is independent of the earlier history. In particular supplying the inner raw starting pair to the observation channel causes no further dependence on the past after that surface. The projected score is a function of the completed block, with conditional mean zero at its start. Hence the predictable spaces of the different blocks are mutually orthogonal. Their individual least-squares tests against $A U_h$ are the same as against the normalized prediction at their end, by the martingale property. The starting prediction $A U_{h-T}$ is orthogonal to them. Formula (45) and the covariance identity after (35) apply at each start, with the terminal derivative now suppressed by the $\ell-1$ full adjoint steps. The endpoint normalization A is still that of the final h, so the same cofactor bounds hold. Averaging the sum over offsets costs $1/\ell$ times the integral over admissible starts. The full-window isometry used in (39) gives (47). The Gaussian bridge randomness can be retained as part of the central filtration. This is a joint assertion for disjoint blocks, without a corresponding conclusion for arbitrary overlapping blocks.

Since $\|A(U_h-U_{h-T})\|_2^2\ge 1-P_{h-T}/P_h$, (47) also controls the fraction of the actual two-direction motion explained by these spatially observed coherent rotations whenever the loss is at least a fixed mesh power. Repeated use of a bulk transverse rotation held through each block does not account for that motion, even with adaptive coefficients. The remaining probes can vary within a block or follow the exceptional subspace.

## 17. The leading conditional force on a raw pair

There is a separate way to identify the first angular step of the actual motion. It gives the free propagation factor on the measured gradients with an error small in **normalized trace**, and therefore a precise restriction on any exceptional part of the transfer. It uses [local Wilson limit (1), (4)](../local-wilson-limit.md) on the unmodified cube. The matching of the two variational bounds below is related to [temporal spin §8](../temporal-spin.md), which instead conditions on two consecutive layers and estimates the uncertainty in a joining spin. Here the unknown is the force from the entire outer continuation of the private pair given its boundary and all the walls.

Let Y denote a raw pair in the cleared window. Write B for its outer amplitude starting with the next kinetic step and excluding the magnetic factors at Y. Let $k^+$ be the vector of left derivatives of the log of this next kinetic step with respect to Y divided by $\sqrt b$. Its sign is chosen so that a flat linearization in temporal frames is $A_{\rm next}-A_{\rm current}$. At the true conditional law set

$$
 m(Y)=\mathbb E[k^+\mid Z,Y]=b^{-1/2}L\log B,\qquad
 \Sigma(Y)=\operatorname{Cov}(k^+\mid Z,Y).
$$

Here L denotes the full left gradient. Write $\mathsf C_Y$ for the spatial curl of velocities, namely the left derivatives of plaquette holonomies in (43), and $F_Y$ for the array of $\sqrt b$ times the projected skew parts of those plaquettes, based at the same vertices. Use the actual orientations and fixed boundary conventions. Put

$$
 x=\sum_{\mu=1}^3 4\sin^2(p_\mu/2),\quad
 2\cosh\omega=2+x,\quad r(x)=e^{-\omega},\quad
 g(x)=1-r(x),\quad f(x)=x+g(x)=e^\omega-1 .
$$

Take nonnegative polynomials $q_j$ on a fixed interval containing the spectrum of all $\mathsf C_Y^*\mathsf C_Y$, such that $xq_j(x)\to g(x)$ uniformly. For example approximate $g(x)/(x+1/j)$ by squares of polynomials. On the true Wilson law,

$$
 \lim_{j\to\infty}\limsup_a \frac1d
       \widehat{\mathbb E}
       \big\|m(Y)+q_j(\mathsf C_Y^*\mathsf C_Y)\mathsf C_Y^*F_Y\big\|^2
                =0 .
 \tag{48}
$$

The fine-limit statement is made at fixed R, source and wall weighting, with the same uniform bounds on cleared placements. The limits in the polynomial order and the physical geometry must not be used to divide this error by a native step. The proof first treats the unweighted law.

### Upper bound by local regression

For each fixed polynomial the proposed prediction is a finite gauge-covariant function of Y. In a local tree frame every fixed transport can be replaced by its flat value in the leading moment, since all the resulting loop errors vanish in fixed norms. An asymptotically negligible fraction of bonds meet a wall or a fixed collar. The joint moment calculation on the remaining bonds uses exactly the unconditioned local covariance of the four-dimensional curl, with no transfer of this Gaussian assumption through the wall conditioning.

For detail let $P_T,P_L$ be the transverse and longitudinal spatial projections in link-midpoint phases. In the limiting covariance the equal-time transverse potential has covariance $c(x)P_T$ per color, $c(x)=1/\sqrt{x(x+4)}$, with one-step covariance $r(x)c(x)P_T$. This follows by Fourier inversion of $1/(x+4\sin^2(p_4/2))$ in the time direction. The spatial $d^*F$ equals x times that transverse potential. The transverse part of $k^+$ is its forward difference on the potential. The longitudinal part has covariance $P_L$, since the spatial longitudinal projection of the mixed curl has numerator $x+4\sin^2(p_4/2)$. It is uncorrelated with the spatial curl. Thus for each fixed j the squared regression residual per coordinate tends to

$$
 \frac13\int_{\mathbb T^3}
    \big[1+2r(x)+2c(x)(xq_j(x)-g(x))^2\big]\frac{d^3p}{(2\pi)^3}.
 \tag{49}
$$

Here $c(1-r^2)=r$, and the origin is integrable. The two cuts merely add their contributions to this trace. The limit as j increases is an upper bound on the unweighted expected normalized trace of $\Sigma$.

### Matching lower bound with the full outer law held

Fix a number n of available future layers and spatial cubes of fixed native side L with one or more blank collars, large enough to keep all differentiated plaquettes of different blocks disjoint. Ignore a fixed native strip by the walls. On each block tree-align the initial layer and transport its frames by the time links through $n+1$ steps. Conditional on $Y,Z$, all the temporal links and all untouched variables, vary spatial links in the first n future layers by left multiplication in these frames. The frames are constants under these variations, including on the last free layer. Use velocity W in these transported coordinates with zeros at time 0 and $n+1$ and on all exterior links.

Let $S_W$ be the first derivative of the future log weight and $D_W$ the corresponding derivative. Test nonnegativity of the conditional mean square of

$$
          \langle v,k^+-m\rangle + b^{-1/2} S_W
$$

for any real array v given $Z,Y$. Integrate by parts over the varied links, then release the extra pins. This gives

$$
 v^t\Sigma v\ \ge\
  2b^{-1/2}\mathbb E[\langle v,D_W k^+\rangle\mid Z,Y]
          - b^{-1}\mathbb E[-D_W^2\log {\rm weight}\mid Z,Y] .
 \tag{50}
$$

The conditional mean of the score is zero even before releasing the pins. At fixed n,L the first term on the right has flat coefficient $2\langle v,W_1\rangle$, the second subtracts

$$
        \sum_{j=0}^n\|W_{j+1}-W_j\|^2+
                  \sum_{j=1}^n\|d_{\rm sp} W_j\|^2 .
 \tag{51}
$$

In these expressions v also uses the initial tree frames. Every coefficient error on a fixed block tends to zero in mean by the fixed plaquette moments, since both the spatial tree comparison and the time transport enclose only finitely many faces. Conditional expectation in (50) contracts this mean. This is a fixed-dimensional matrix comparison on each such block, including cross terms between different sites of that block. It does not impose a chart restriction on the integration by parts. The quadratic form between different blocks is zero in the score variance by the mixed second derivative identity.

Choose the deterministic linear function of v maximizing the flat right side. The inverse in (51) exists since the temporal ends are fixed. The resulting lower matrix on the initial coordinates is the first diagonal block of that inverse. The trace error per coordinate vanishes at fixed n,L. To compute its limit first increase L. At fixed n the temporal lower bound and finite stencil allow periodic spatial comparison by a boundary rank error $O_n(1/L)$. The skipped edges have vanishing relative count. In the longitudinal spatial channel the first diagonal of the inverse is $n/(n+1)$, in the transverse channel it is $\sinh(n\omega)/\sinh((n+1)\omega)$. These follow by solving the scalar tridiagonal recurrence with diagonal $2+x$ and off-diagonal $-1$, setting $x=0$ for longitudinal directions. Each value is at most one. Taking n large gives exactly the limiting first two terms of (49). This proves the matching unweighted lower trace bound for the actual covariance, even given every wall coordinate.

The squared prediction error of $m$ against the proposed local estimator is precisely the difference between the squared residual and $\mathbb E\operatorname{tr}\Sigma$. This proves (48) without the wall weight. For the weighted version, the normalized sums of squared errors have uniformly bounded higher moments in the iterated limits. Indeed Jensen reduces this to single-coordinate moments, using conditional contraction for m, the raw plaquette moments for $k^+$, and at each fixed polynomial the Gaussian limit for the estimator. Those limiting Gaussian moments are bounded uniformly in j by (49) and the bounded $xq_j$. Hölder interpolation and $p_h/P_h$ bounded in second norm for each fixed source transfer the conclusion to the actual determinant weight.

## 18. The first angular transfer of the empirical gradients

Set $\rho=1-s$ at a fraction $0\le s<1$, including the raw starting surface. Use the same current reference $\bar z$ as in §15 and set

$$
        X=\mathsf C_{\bar z}^*\mathsf C_{\bar z},\qquad
        L=f(X),\qquad R_s=(I+\rho L)^{-1}.
$$

Throughout this section L is a matrix on angular coordinates. Let K denote the angular gradient in z of the logarithm of the first remaining kinetic factor, and Q the coordinate array for $Q_1$ in (21) in those same frames. Thus the whole posterior score obtained by rotating $Y_1$ along the transported vectors is $Q-K$. Use conditional covariances at fixed current Z and z, centering each factor in that law.

The leading response matrix is fixed by the following estimate:

$$
 \Xi_s=\frac1b\operatorname{Cov}(Q+\rho L K\mid Z,z),\qquad
          \limsup_a d^{-1}\widehat{\mathbb E}
                                  \operatorname{tr}\Xi_s=0 .
 \tag{52}
$$

The estimate holds uniformly over fractions. To prove it, the magnetic derivative at $Y_1$ divided by $\sqrt b$ is exactly $-\mathsf C_{Y_1}^*F_{Y_1}$ by the left derivative of the Wilson trace. By (48), $Q/\sqrt b$ is approximated, in the order of limits there, by the transported version of

$$
             -\big(I+q_j(\mathsf C_{Y_1}^*\mathsf C_{Y_1})\big)
                              \mathsf C_{Y_1}^*F_{Y_1}.
$$

After transport one may use $\widehat Y_1$ directly, including the wall frames. Boundary stencils have vanishing relative count. In the bulk, both $\widehat Y_1$ and $\bar z$ differ from each other by $O(b^{-1/2})$ in every fixed moment. If $\delta Y$ is the projected skew part of $\widehat Y_1\bar z^{-1}$ multiplied by $\sqrt b$, the local finite-stencil expansions give

$$
  \rho K/\sqrt b=\delta Y+o(1),\qquad
  F_{\widehat Y_1}=F_{\bar z}+\mathsf C_{\bar z}\delta Y+o(1).
 \tag{53}
$$

Errors are in mean squared norm per coordinate. In the first expansion the polar normal component of $z-\bar z$ is orthogonal to the left tangent, and the remaining product of the two deviations is of quadratic order. The second uses the differential of each holonomy and closeness of the plaquette to the identity. The same moment bounds justify replacing the other fixed polynomial coefficients by their versions at $\bar z$. One may work first inside a fixed tube, discarding the complement by higher moments. In particular no group chart of growing diameter is required. Since $X(1+q_j(X))\to f(X)$ in operator norm uniformly in X, the part depending on $\delta Y$ cancels against $\rho L K/\sqrt b$. What remains is a function of $Z,z$ alone up to the stated errors. This proves (52) by conditional least squares.

### Actual curvature and force covariance

For $s\le1-\delta$ let $o_1(1)$ denote a random matrix with vanishing expected trace norm divided by d, at each fixed $\delta>0$. Then

$$
 \begin{split}
 b^{-1}\operatorname{Cov}(K\mid Z,z)&=\rho^{-1}R_s+o_1(1),\\
 b^{-1} S&=-L R_s+o_1(1),\\
 b^{-1}\operatorname{Cov}(Q\mid Z,z)&=\rho L^2 R_s+o_1(1).
 \end{split}
 \tag{54}
$$

For the first line take the covariance of K with the posterior score $Q-K$. Conditional integration by parts on $Y_1$ makes that matrix minus the mean derivative of K in the transported directions. This derivative divided by b is $\rho^{-1}I+o_1(1)$, since the mixed kinetic derivative on one link at equal unitary endpoints is $\kappa I$ and the endpoints differ by the controlled deviations in (53). On the other hand $Q-K=(Q+\rho L K)-(I+\rho L)K$. The covariance with the first term divided by b is $o_1(1)$: the trace norm is bounded by the geometric mean of the two covariance traces, and $\widehat{\mathbb E}\|K\|^2/(b d)$ is bounded by (53) at fixed $\delta$. Right multiplication by $R_s$ proves the result. The direct angular Hessian of the first kinetic term divided by b is $-\rho^{-1}I+o_1(1)$ by the same link comparison. Adding the first covariance gives the second line. Expanding Q by (52) gives the third. The last line holds for the spatially projected score as well, since the argument of (41) at $k=1$ bounds the lost covariance in normalized trace. No analogous removal of the raw temporal link is implicit in the first line.

### Motion on the selected two-plane

Use the fixed final normalization $A=C_h^{-1/2}$ in §13. Write $J_s^{\rm ang}$ for the matrix of angular derivatives of $A U_t$ in the current frames and $J_1^{\rm ang}$ for the same matrix at the next raw endpoint. Denote by $\mathsf R$ the orthogonal transport of the latter angular coordinates back along $g_0$. The following equation is exact,

$$
 J_s^{\rm ang}
  = R_s\,\mathbb E[\mathsf R J_1^{\rm ang}\mid Z,z]+{\cal E}_s,
 \qquad
 {\cal E}_s=R_s\,\operatorname{Cov}(Q+\rho L K, A U_1\mid Z,z).
 \tag{55}
$$

Indeed differentiating only the initial kinetic weight gives $J_s^{\rm ang}=\operatorname{Cov}(K,A U_1\mid Z,z)$. Differentiating by simultaneous transport gives (8) with one step. Add $\rho L$ times the former to the latter. At $s=0$ the deterministic multiplier in the current field is exactly $e^{-\omega(X)}$. This is an equation for the genuine gradient in the observed conditional prediction, including the conditional transport expectation. It does not insert a free Hamiltonian for the Wilson step.

Let $P_s^\epsilon$ project off the eigenvectors of $R_s\Xi_s R_s$ with eigenvalue above $\epsilon$. Its expected discarded rank divided by d tends to zero for each fixed $\epsilon>0$. By conditional covariance Cauchy, testing an arbitrary unit linear combination in this good space separately against each normalized label gives

$$
    \|P_s^\epsilon{\cal E}_s\|_{\rm HS}^2
       \le b\epsilon\,
          \mathbb E[\|A(U_1-U_t)\|^2\mid Z,z].
 \tag{56}
$$

There is no factor equal to the spatial dimension on the right. For each fixed fractional position s, use the same position in every step of the measured slow window. Orthogonality of martingale increments gives

$$
  \sum_{\rm steps}\widehat{\mathbb E}
       \|P_s^\epsilon{\cal E}_s\|_{\rm HS}^2
       \le 2 b\epsilon(1-P_{h-T}/P_h).
 \tag{57}
$$

One may take $\epsilon\to0$ sufficiently slowly with the mesh. The residual is small in units of the actual determinant loss on this changing subspace, even for the raw start of every step. It can still align with the exceptional subspace. Moreover the multiplier tends to one at small covariant spatial frequency, so the bulk formula alone supplies no strictly positive physical loss.

## 19. A tapered variation localizes the determinant loss itself

The preceding estimates measured a projection onto a space of angular tests. Here the quantity being localized is the **full ambient gradient in (6)**. Fix an integer $k\ge2$ before the fine limit. Use k outward layers, the first completing the current fraction s, and fix $s\le1-\delta$ for the calculation. The restriction on s will be removed. The tangent at the kth raw layer is set to zero.

For a frozen simultaneous angular displacement $v_0$ at z, let $v_j$ in the initial frames be the minimizer of

$$
 \rho^{-1}\|v_1-v_0\|^2
 +\sum_{j=2}^{k}\|v_j-v_{j-1}\|^2
 +\sum_{j=1}^{k-1}\langle v_j,Xv_j\rangle,
                 \qquad v_k=0,\quad \rho=1-s .
 \tag{58}
$$

Transport each to its actual frame by the inverse adjoint columns, as in §9. These displacements are frozen in the change of integration variables even when they were chosen from $Z,z$. In the scalar channel x put

$$
 r_{k-1}(x)=\frac{\sinh((k-2)\omega)}{\sinh((k-1)\omega)},\qquad
 f_{k-1}(x)=x+1-r_{k-1}(x).
$$

Use the continuous extensions at zero. The first coefficient in (58) is $v_1=(I+\rho f_{k-1}(X))^{-1}v_0$, and the subsequent coefficients are the Dirichlet extension between $v_1$ and zero by the same hyperbolic sine recurrence as in (51). All maps from $v_0$ into an individual layer have norm at most one. The minimized form is $f_{k-1}(X)/(I+\rho f_{k-1}(X))$.

Let $\mathcal Q_{k,s}(v_0)$ be the derivative of the segment log weight under this motion, including variation of the initial kinetic term. All private spatial plaquettes in layers $1,\ldots,k-1$ and all kinetic legs up through k are used. The remaining endpoint is fixed. Exactly as in (22) the conditional covariance of this score is the initial Hessian S minus the mean log second derivative of the segment. Since $v_k=0$,

$$
 L_{v_0}U_t=\operatorname{Cov}(\mathcal Q_{k,s}(v_0),U_k\mid Z,z) .
 \tag{59}
$$

The terminal derivative has disappeared without any angular attenuation estimate. In normalized trace the negative second derivative divided by b agrees with (58) after the conditional average. For the kinetic part, each two-end second derivative differs from its flat squared velocity difference by at most a constant times the chord of that temporal plaquette times the sum of squared velocities. On the first leg use $\rho^{-1}$ and the chord of z from the transported endpoint, with the same bound after increasing the constant. These errors are positive diagonal majorants before composing with the contraction maps in (58) and have expected normalized trace $O_{k,\delta,N}(b^{-1/2})$. The magnetic comparison was proved in (43). Inserting the second line of (54) therefore gives

$$
 \begin{split}
 b^{-1}\operatorname{Cov}(\mathcal Q_{k,s}\mid Z,z)
      &= D_{k,s}(X)+o_1(1),\\
 D_{k,s}(x)
      &=\frac{r(x)-r_{k-1}(x)}
             {(1+\rho f_{k-1}(x))(1+\rho f(x))}
       \ \le\ \frac{2\sinh\omega}{e^{2(k-1)\omega}-1}.
 \end{split}
 \tag{60}
$$

The time taper has removed the large fluctuation from dragging a rigid color through the whole column. Here it is the leading **residual** conditional covariance that is small away from low spatial frequencies.

### Ambient coordinates and the longitudinal part

For an ambient direction $\xi=(\xi_e)$, let V be the orthogonal projection to the nearest group tangent in left frames, $V_e=\operatorname{proj}_{\mathfrak{su}(3)}(\xi_e\bar z_e^\dagger)$. Write $\mathsf D=\mathsf D_{\bar z}$. For a fixed $\epsilon>0$ set

$$
 \chi=(\mathsf D^*\mathsf D+\epsilon I)^{-1}\mathsf D^*V,\qquad
 v_0=V-\mathsf D\chi .
$$

For the part $\mathsf D\chi$ use the exact gauge velocity $\chi_i z_e-z_e\chi_j$ on the current surface, with pins zero. Its response is exactly zero. Define

$$
 w_e=\xi_e-v_{0,e}z_e-(\chi_i z_e-z_e\chi_j),\qquad
 {\cal Z}_{k,s}(\xi)=\mathcal Q_{k,s}(v_0)
                   +\kappa\sum_e\langle w_e,\widehat Y_{1,e}-z_e\rangle_F .
$$

Thus $\partial_\xi U_t=\operatorname{Cov}({\cal Z}_{k,s}(\xi),U_k\mid Z,z)$ exactly. No component is discarded. The covariance of the second term divided by b has vanishing normalized trace at fixed $\epsilon$. In detail the normal component $\xi_e-V_e\bar z_e$ is orthogonal to the group tangent at $\bar z_e$. After subtracting a deterministic function of z its scalar pairing is bounded by $C|\xi_e|\|\widehat Y_{1,e}-\bar z_e\|^2$, by the uniform second-order chord estimate on a compact smooth group. The terms converting z to $\bar z$ cost at most

$$
 C(|v_{0,e}|+|\chi_i|+|\chi_j|)\|\widehat Y_{1,e}-z_e\|^2 .
$$

Here the nearest group distance is at most that last chord. In taking the sum of squares over input coordinates use the bounded operator norms of $\xi\mapsto v_0$ and $\xi\mapsto\chi$ at fixed $\epsilon$ and the bounded edge incidence. The mean fourth power of the chord is $O_N(\rho^2/b^2)$ by the actual bridge and the temporal plaquette moments. Thus the extra squared score per coordinate is $O_{N,\epsilon}(1)$ before dividing by b. The mixed covariance is negligible by trace Cauchy and (60).

Write $\mathcal S_{k,s}=b^{-1}\operatorname{Cov}(\mathcal Z_{k,s}\mid Z,z)$ on the ambient space of dimension $d_{\rm amb}$. The reference in (60) after the indicated projections has an elementary normalized trace limit. For fixed $\epsilon$ let $P_\epsilon=I-\mathsf D(\mathsf D^*\mathsf D+\epsilon I)^{-1}\mathsf D^*$. The trace to compute is $\operatorname{tr}P_\epsilon D_{k,s}(X)P_\epsilon$, since the map to left tangents has orthonormal rows. Use polynomial approximation on the fixed bounded spectra. The normalized trace of any fixed stencil product converges in weighted mean to its flat value by the local plaque moments, finite tree comparison and negligible boundary fraction. This does not require the two operator factors X and $P_\epsilon$ to commute. In flat spatial Fourier coordinates the value per angular coordinate, with the two cuts counted in d, is

$$
 \frac13\int_{\mathbb T^3}
    \left[2D_{k,s}(x)+
           \left(\frac{\epsilon}{x+\epsilon}\right)^2 D_{k,s}(0)\right]
                       \frac{d^3p}{(2\pi)^3}.
$$

The second term vanishes by dominated convergence as $\epsilon\downarrow0$. The first is $O(k^{-4})$ uniformly in s, by (60), $\omega\asymp |p|$ near zero and an exponentially small contribution away from it. In particular for each fixed k choose a positive $\epsilon=\epsilon(k)$ small enough before the fine limit. With $\delta=k^{-3}$ one obtains

$$
   \limsup_a\sup_{s\le1-\delta}
           d_{\rm amb}^{-1}\widehat{\mathbb E}\operatorname{tr}
                                  \mathcal S_{k,s}\le C k^{-4}.
 \tag{61}
$$

All comparisons here are valid for large enough fixed R and a fixed chosen physical source with the specified prediction moments. The estimates need no Gaussian closure of the conditional Wilson propagation.

### Consequence on one of the slow steps

For $s\le1-k^{-3}$ let $E_s$ project to eigenvalues of $\mathcal S_{k,s}$ above $k^{-2}$. On the last fractional interval use the entire ambient space as $E_s$. Then

$$
     \limsup_a\int_0^1\widehat{\mathbb E}
       \frac{\operatorname{rank}E_s}{d_{\rm amb}}\,ds
                        \le C k^{-2}.
 \tag{62}
$$

This space is chosen from the current environment and unmarked transition law, independently of the two measured labels once the geometry is fixed. Use the final-step wall weight $\pi_h$ of (6). For each fixed k we can select a step ending at h in the Ward-pair analysis’s window with the bounds there and in addition

$$
   \log(P_{h+(k-1)a}/P_{h-a})\le C\lambda k a .
$$

Indeed restrict h to a middle subinterval of positive physical length with room to the ends, and average this third nonnegative log increment divided by $ka$ along with the two in [ward pairs §28](ward-pairs.md). Every one-step increment is counted at most k times. Use $ka$ sufficiently small, still before the mesh limit. The constant is independent of k.

For this step, let $A=C_h^{-1/2}$ as in (6) and use $J_s=\nabla(AU_s)$. Covariance Cauchy applied to (59) with its exact ambient correction gives

$$
 \begin{split}
 \frac1b\int_0^1\widehat{\mathbb E}\|(I-E_s)J_s\|_{\rm HS}^2\,ds
   &\le k^{-2}\int_0^1\widehat{\mathbb E}
                        \|A(U_k-U_s)\|^2\,ds\\
   &\le C\lambda a/k .
 \end{split}
 \tag{63}
$$

For the last step use the martingale difference and the two-by-two determinant. At each wall, $C_{h-a}\le C_s\le C_h\le C_{h+(k-1)a}$. For the part up to $C_h$, (39) bounds the normalized trace increase by twice the fractional determinant change. For the part above $C_h$ use
$\operatorname{tr}(A(C_{h+(k-1)a}-C_h)A)\le \det(C_{h+(k-1)a})/\det C_h-1$.
This holds by expanding $\det(I+M)$ for positive M. Average with $p_h/P_h$ and use the selected log increments, with $\lambda k a$ small. The factor $(\operatorname{adj} L_s)^{1/2}$ in (6) can be included by contraction.

Thus outside an averaged fraction $O(k^{-2})$ of the ambient directions the actual one-step determinant loss is $O(\lambda a/k)$. This holds for every fixed k selected before refinement. If the total one-step loss has a lower bound comparable to $\lambda a$, its fraction outside these directions is $O(1/k)$. Without that last lower bound (63) is an absolute estimate in the normalized units of (6). In particular the calculation leaves an obstruction from coherent low frequencies and from modes tracking the exceptional part of the conditional covariance. It does not show that the total loss vanishes or that it has a uniform positive physical rate.

## 20. Relative localization across a physical window

There is a stronger statement for a whole measured interval. Use the Ward-pair analysis’s original final h and T, with no change in their selection, and let $W=[(h-T)/a,h/a]$ in native units. Keep the final normalization A and $\pi_h$ fixed throughout. For every fixed $k\ge2$ take the k-layer variation above at every t in W up to the last k steps. Allow the last k steps and the fractions $1-s<k^{-4}$ to be entirely exceptional. Write $\Delta=1-P_{h-T}/P_h$, and $J_t=\nabla(AU_t)$. There are subspaces $E_t$, chosen without the two labels from the current conditional law and geometry, such that

$$
 \begin{split}
 \limsup_a \frac{1}{|W|}\int_W
            \widehat{\mathbb E}\,\frac{\operatorname{rank}E_t}{d_{\rm amb}}dt
        &\le C \frac{\log^3(2+k)}{k^3},\\
 \frac1b\int_W \widehat{\mathbb E}
       \big\|(I-E_t)J_t\big\|_{\rm HS}^2\,dt
        &\le 2\Delta/k .
 \end{split}
 \tag{64}
$$

The second bound holds directly at the finite regulator. In particular it holds also for the actual integrand of the determinant loss on inserting $(\operatorname{adj}(A C_t A))^{1/2}$ in the label slot. No lower bound on $\Delta$ is needed. The last k steps may carry large weight, so they are retained explicitly.

First use $E_t$ containing all ambient eigenvalues of $\mathcal S_{k,s}$ above $k^{-2}$ on the interior. Covariance Cauchy as in (63) bounds the integrated squared gradient in its complement by

$$
       b k^{-2}\int_{W\ {\rm interior}}
          \widehat{\mathbb E}
              \|A(U_{\lfloor t\rfloor+k}-U_t)\|^2\,dt .
$$

Every increment of the martingale's expected squared norm appears for a set of starting times of length at most k. The full increase of this norm is at most $2\Delta$ by (39). This proves the second bound.

To prove the sharper dimension count and locate the surviving directions, use the reference spatial Hodge operator

$$
      \mathsf H_{\bar z}=\mathsf C_{\bar z}^*\mathsf C_{\bar z}
                                      +\mathsf D_{\bar z}\mathsf D_{\bar z}^* .
$$

On each cut choose the lifted left tangent subspace with Hodge eigenvalues at most
$r_k^2=(C_1\log(2+k)/k)^2$. Its expected rank fraction is bounded by $C r_k^3$ in the fine upper limit by (44). Compress $\mathcal S_{k,s}$ to its orthogonal complement. We claim the expected fraction of eigenvalues above $k^{-2}$ **in this compression** tends to zero at fixed k. One can thus define $E_t$ as the sum of the low Hodge subspace and these extra eigenvectors of the compression. Its complement still has covariance at most $k^{-2}$ in form, which is all the preceding estimate required.

Indeed by (60) and its ambient extension the covariance is within $o_1(1)$ of the lift of $P_\epsilon D_{k,s}(X)P_\epsilon$. On the high Hodge subspace its trace moments are those of the corresponding compressed flat symbol in the fine limit. This follows by the same polynomial approximation as for (61). For the discontinuous Hodge projection approximate its threshold from either side by continuous functions, using the zero measure of the level set of the flat scalar symbol. There is no assumption that the actual matrices commute. On the flat transverse complement $x\ge r_k^2$, the bound in (60) is below $1/(4k^2)$ for a sufficiently large absolute $C_1$, by the exponential in $k\omega$. On the flat longitudinal complement the symbol is bounded by $D_{k,s}(0)(\epsilon/(r_k^2+\epsilon))^2$. Decrease $\epsilon(k)$ further if necessary so this too is below $1/(4k^2)$. The ambient normal symbol is zero. These comparisons are uniform in $s\le1-k^{-4}$. A continuous upper approximation to the spectral indicator above $1/(2k^2)$ now gives a vanishing fraction for the reference compression, and the trace norm error gives the asserted result. This proves (64) including the discarded time fractions and the end interval of relative size at most $ka/T$.

Thus the physical quadratic loss can be localized, in a relative sense, to low covariant spatial frequencies and a further vanishing-rank defect without a Gaussian hypothesis about the conditioned slow vectors. In particular high spatial frequency away from this defect and away from the end interval cannot supply a fixed share as k increases. Neither trace convergence nor the low Hodge count precludes concentration of the two gradients in the defect.
