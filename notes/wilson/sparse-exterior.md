# Conditional screening of a sparse collection of dense raw patches

*Analytical working note · OpenAI Codex · December 2026 · [Scope and dependencies](README.md)*

This derivation is provisional. The physical Yang–Mills gap remains open.

Analytical derivation on the actual isotropic Wilson history. This continues [the proposed polynomial contact proof](contact-bounds.md), using its small conditional neighborhoods for the inner observation and the existing [posterior estimate (9)](../posterior-screening.md) for the exterior. A separate [shrinking slab calculation](slab-collar.md) deals with arbitrary data on the complete fixed walls. The result below is conditional on the specified strengthened Wilson estimates. It places no bound on general nonlinear readings of a dense half-cut.

## 1. Statements

Put $B_i=\widehat\beta_i$, $l_i=\log B_i$, with $B_i\asymp\log(1/a_i)$ on the high tail. Use total variation in $[0,1]$. In (1) take $U=U_m$ at any sufficiently high level, sampled from any finer level on the common admitted trajectory. Write $B=B_m,l=l_m$. For any fixed $K,P$, any prescribed set S of at most $B^K$ of its bonds, and **every** collection E at native distance at least $\exp(l^{70})$ from S, the conclusion is

$$
  \|\mathcal L(U_S,U_E)-\mathcal L(U_S)\otimes\mathcal L(U_E)\|_{\rm TV}
        + I(U_S;U_E)\le B^{-P}.                                 \tag{1}
$$

The entire exterior may be used. There is no assumption of independence inside S.

In physical coordinates take a small distance $s>0$, $B_s=1+\log(1/s)$ in fixed units and $0<\theta<1$. Let A be **all** the original raw links in a prescribed union of at most $B_s^K$ four-dimensional balls of radius s, and E any raw links a distance at least $s^\theta$ from the union. For the original mesh a at most s, with $s$ sufficiently small on the same admitted tails,

$$
                           I(A;E)\le B_s^{-P}.                   \tag{2}
$$

This covers patches on arbitrary cuts by marginalization. A may contain arbitrarily many links at each fixed s. The claim is uniform in the period under the period and exponent gates below. It also applies on varying meshes $s=s(a)\ge a$ tending to zero. The recovery of (2) from (1) requires a step for the entire unresolved fine region. Applying (1) directly to the fine links of a physical ball would exceed its permitted cardinality.

For a fixed one-slice stress vector W, condition on Z and the complete opposite half-history as in [joint slit loss](joint-slit-loss.md). Taking $s(a)\to0$ at fixed physical period first, adding arbitrary observations of the indicated number of dense patches of the first **time cut** in the other half gives vanishing extra projection of W or its double-centered interaction. The patches may touch Z. The precise conditioning and order are given in §6.

## 2. Inputs and the short one-step estimate

Use the high-level hypotheses of [posterior screening](../posterior-screening.md) and [area information](../area-information.md), including the signed relative bounds of [conditional screening §§2–6](../conditional-screening.md) and the vacuum step and single-source bounds of the [15 November text W, revision 6ca21d9](https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf). I checked the relevant hypotheses and formulas in W §§7.1, 7.3.1, 7.4, 8.7.3 and 21.1–3, (21.27) on p. 242, the marked attachment on p. 337, the slow gate (52.2) on p. 419 and terminal estimate on pp. 612–613. The full upstream construction and the full proof of the posterior input are not audited here.

For the extra fixed demands use (52.2), including reciprocal tree gaps, predictor and derivative constants, reciprocal path rates, support exponent reserves and the replication coefficients. It allows each stipulated constant and the block length $L_i$ to be at most a fixed power of $1+\log(2+\log B_i)$ after the delay. Thus they cost $l^{o(1)}$ for the orders used below. In the first $O(l^{65})$ steps starting at m, $B_i=B(1+o(1))$, since a reference step costs $O(\log L_i)$. These statements concern the strengthened trajectory with the listed hypotheses. They cannot be inferred solely from $L_i\ge3$.

For one such step write U for its input and V for its output. Put $D=\lceil l^{10}\rceil$ in **input** units. For any polynomial list S and an unrestricted list T at distance $>100D$, the local inverse used here is the one-sided form

$$
   \mathbb E\|\mathcal L(U_S\mid V,U_T)-K_S(V_{S'},\cdot)\|_{\rm TV}
                      \le B^{-P'},                             \tag{3}
$$

where $S'$ consists of the $CD$-neighborhood in output sites of the projected S. Any fixed $P'$ is allowed on a delayed tail. Here are the details of the uniformity check on [the one-step proof](contact-bounds.md#one-step-total-variation-screen).

* The true density at given V is proportional to the inherited positive density (7.4) times the tagged predictor likelihood of W pp. 37–38, summed over shared outcomes. At all affected sites and bonds on the weak product chart the minimizing branch has likelihood one. All other tag sums depend only on frozen values and are positive. Choose whole centered blocks out to $5D$ from S, then a buffer of the same size, conditioning on every exterior tree-slice variable and the exterior site frames. The internal nonroot frame variables remain independent Haar at fixed V. Raw $U_T$ is available in this conditioning, even for an entire exterior. Thus only the inner neighborhoods have to be good.
* With $\varpi=\exp[(\log l)^2]$, it suffices to have local fine and output plaquettes and the noise below $\varpi^{1/4}/\sqrt B$. The [replication comparison](../coarse-flags.md) works at this lower threshold because the direct cost per replica is at least $\varpi^{1/2-o(1)}$ below and above the clipping point, whereas the terminal price is $O((1+\log B)L_i^4)$. The latter is smaller. On the input bare law use ordinary Wilson replication. The conditional noise is a translated one-bond density. These exceptional probabilities permit a union over every fixed polynomial in B. The root-tree slide estimate puts both active and collar relative logs inside the balls of radius $h/2$, $h=\varpi^{1/2}/\sqrt B$. On the entire product of balls of radius h every changed plaquette has chord at most $Ch+o(h)$ using the copied coarse plaquette formula. This has strict slack under the ordinary good threshold and the small-cell marking threshold. The same holds for the straight interpolation to a zero collar.
* The forced factor cannot be dropped by estimating its absolute size against one. On the common true sparse event of [the relative estimate](contact-bounds.md#relative-gas-bounds-needed-locally), the oscillation of its log on this product is $O(B^{-P'})$ for any prescribed power. In detail the required groups are unchanged under all these replacements. In the activation expansion, terms that can change contain an atom reading the active set. Every atom of this unmarked gas has an actual required group. Use inclusion-exclusion for a nonempty family of entire components meeting the active set, joining by common required groups. The rest sums to the positive partially repaired factor. For total cover q of one component and u required small cells the repair price $e^{B^4 u}$ is absorbed by $B^4 u\le q$, while $q\ge cB^{20}/\ell_c$ with $\ell_c=O(B^{1/4+o(1)})$. These inequalities follow from the rooted large-cell animal count at distance $B^{20}$ of [conditional screening §§5–6](../conditional-screening.md). The same count pays the $e^{Cq}$ tile multiplicity, the weight of the available atom lists $e^{Cqr^4\sqrt w}$ and polynomially many roots. Bound the two lines separately relative to their own positive factors before comparing them. All untouched components have already been summed. Use almost every pair of completions at common exterior by Fubini, restoring the independent frame gauges as needed. This is a relative comparison of likelihoods. No absolute price proportional to the full torus appears.
* Drop the remaining bulk paths or dependencies reaching a diameter $>D/20$ at any active site. The oscillation cost is ${\rm poly}(B)e^{-cl^{-o(1)}D/r}$ for $r\asymp l^2$ by the true path lengths, selector radius $O_J(1+\log B)$ and spare cover exponent. Include all retained Haar factors. After division by the actual $\beta_i\asymp B$, the retained potential Hessian on the product has lower bound $l^{-o(1)}I$. Specifically W (8.37) gives the bound at identity for the real tree-slice base plus noise only. The cubic and quartic terms have zero Hessian there. On patches of width $D/4$ gauge V axially and extend its frame constantly on each block. Each retained stencil meeting the patch now has links of chord $O(l^{o(1)}D\varpi^{1/4}/\sqrt B+h)=B^{-1/2+o(1)}$. The relative tangent coordinates rotate orthogonally at the initial roots. Third derivatives of the analytic predictor and path moments compare the base, noise and the two classical rows to the identity Hessian in row norm up to $B^{-1/2+o(1)}$ plus the discarded tails. The inherited loop contributes $B^{-1+o(1)}$ by W p. 42. The regular E contribution is at most $B^{-1+o(1)}t^{-2}\widehat g^{11/5}$, where $t\asymp\widehat g\varpi$ and $\widehat g=B^{-1/2}(1+o(1))$, by the normalized directions in W p. 44 and the anchor-to-hit conversion on p. 46. The Haar correction costs $O(B^{-1})$. The same estimates with fixed spatial moments and $e^{l^{-4}d(e,f)}$ give an absolute second spatial moment $\le l^{o(1)}$ for this scaled Hessian. For regular terms extra fixed powers of r are harmless against the coupling gain. A square partition of unity therefore loses $O(l^{o(1)}D^{-2})$, from $\sum_\nu|\chi_\nu(e)-\chi_\nu(f)|^2\le C d(e,f)^2/D^2$. The local gauges can differ and the localized tangent fields can be extended by zero to use (8.37).
* The weighted Neumann estimate on these convex product balls can now use $\exp(l^{-5}d(e,S))$. In the gradient equation for the inverse of the centered test the offsite Hessian error costs at most $B l^{-10+o(1)}$ times the weighted gradient norm squared, absorbed in the unscaled Hessian gap. The source pairing is still the variance because the weight equals one on the support of the differentiated test, enlarged to include its own frame stencils. Thus changing a frozen collar to zero costs at most ${\rm poly}(B)e^{-c l^{-5}D}$ uniformly over all inner tests bounded by one, by pairing the collar derivative of the retained potential with that weighted gradient. The collar has only polynomially many coordinates. The Neumann boundary forms are nonnegative on the product of balls. Smooth cylinder approximation at fixed volume suffices. Removing the chart restrictions in mean costs their original probability, by disintegration. These bounds give a common local probability kernel with arbitrary measurable fallback on bad local V. Conditioning down to $V,U_T$ proves (3). There is no estimate on the conditional probability of an omitted chart at exceptional fixed exterior values.

## 3. Passing the large exterior through the same step

For a compact inner list, let T be any subset outside the ball of radius $\rho$ about its chosen center. The inner list is well inside that ball. In the applications below all radii in this comparison satisfy

$$
             \exp(l^{55}/3)\le\rho\le\exp(l^{60}).
$$

Use $d_e=\lceil B^{35}\rceil$ in **output** units. Let $T'$ consist of all output links outside the ball of radius $\rho/L_i-4d_e$ about the projected center. The reverse placement of [posterior screening (9)](../posterior-screening.md#8-uniformity-over-tests-of-the-joint-data) gives

$$
 \mathbb E\|\mathcal L(U_T\mid V)-\mathcal L(U_T\mid V_{T'})\|_{\rm TV}
                  \le B^{-P'}.                                \tag{4}
$$

Indeed use the central ball of radius $\rho/L_i-5d_e$ for the set called S under that placement. Its $d_e$-enlargement is the hole. The projected T is farther than $2d_e$, including rounding. The cost is a fixed polynomial in the count of tiles in the enlarged hole times $\exp(-c d_e/B_i^{32})$. Its logarithmic prefactor is at most $O(l^{60})$ and its negative exponent has order at least $B^3$. Conditional total variation dependence of the exterior and the unobserved V given the observed V equals the left side of (4). In particular there is no separate factor for the number of links in T.

Equations (3) and (4) imply

$$
 \mathbb E\big\|\mathcal L(U_S,U_T\mid V)-
      K_S(V_{S'},\cdot)\otimes\mathcal L(U_T\mid V_{T'})\big\|_{\rm TV}
                         \le 2 B^{-P'}.                         \tag{5}
$$

Disintegrate first over $U_T$, replace the S kernel and then the T kernel. Repeat by replacing the finest kernel first. At each replacement the remaining coarser variables still have their **true joint law**, so the costs add by contraction with coefficient one. This proves a product-kernel approximation given the full final ancestor in mean total variation. It also bounds the unconditioned dependence of the two observations by that of the final enlarged lists plus three times the accumulated error, by comparing the joint law and both marginals. The two radii in this proof serve different purposes. Applying the large $B^{35}$ enlargement on the inner list as well would lose the compact support required in the next step.

## 4. One small cluster and selection of the scales

At any level in this window a list in a ball of radius $C D$ forgets its ancestor after $J=\lceil l^{48}\rceil$ steps **on the orbit algebra**, as in [the compact cluster calculation](contact-bounds.md#a-compact-cluster-forgets-its-ancestors-in-the-orbit-algebra). Here is a check of the source normalization.

Convolve each of its $O(l^{40})$ group coordinates with a central smooth probability supported within $B^{-Q}$ of identity, for sufficiently large fixed Q. The joint variation cost including the ancestor is $O(B^{-P'})$. First compare the input and its immediate output. The actual input marginal changes in log by $O(B B^{-Q})$ per link from the bare action or the last product-noise mixture. The kernel change on the strict analytic branches is $O(B^{1+o(1)}B^{-Q})$ per affected stencil with all other random choices coupled identically. Bound exceptional inputs by their actual probability. Subsequent integrations contract. By duality the smoothed orbit test has finite left derivatives through the stipulated order k with costs bounded by $C_k B^{Qk}$ times a fixed polynomial in support size and position weights, uniformly over tests bounded by one.

Use a single containing box X and anchor. Split $F_\epsilon$ into the unit $F_\epsilon(1)$, the masked smooth difference $1_{G_X}(F_\epsilon-F_\epsilon(1))$, and its bounded complement. For each admissible vacuum selection merge every label hitting X into one marked occurrence for the complement. It has a compulsory flag whenever nonzero, retains all old predicates and the union of their flags, and has support the union with X. Every remaining label avoids that union. This is the construction of W p. 337 applied to a general orbit test, using a separate zero-vacuum label as in (21.9). At the chosen input exponent A the forced norm costs at most

$$
       2e^{A d_r(X)}w^{-1/2}\big[\exp(|X| w)-1\big].
$$

The complete remainder norm is at most $\exp(l^{42})$ for sufficiently large l. The regular entry has zero value and hence zero jet at weight zero. Only the exact unit column survives in W (21.8)–(21.10), with the $D_*=0$ derivative case stated after (21.27). Use the admitted tail with $q_0\le L_i^{-2/5}$, available from (21.10) by the large-L and coupling choices. There is no engineering multiplier. The terminal nonconstant remainder has norm at most $\exp(l^{42})3^{-2J/5}$.

This last statement is on the **unnormalized marked density**. Its regular remainder divided by the common vacuum is bounded by the terminal norm. The forced numerator divided by the actual forced partition factor is bounded on the same sparse event at its one final anchor by the single-mark version of the argument in §2. Retain the component of the marked atom, whose support contains the anchor and reaches a required group, and sum the untouched components into the positive partially repaired factor. Even one marking divisor $w^{-1}\exp(l^{50})$ costs less than the spare exponential in $B^{20}/\ell_c$. The exceptional probability is smaller than every inverse power. The remaining constant is independent of the final ancestor. Compare two independent ancestors and cancel their constants, using the original probability bound on the exceptional part. The event and constants are common to every test of norm at most one. A countable dense family of continuous orbit tests suffices on the compact quotient. Thus if O denotes the orbit of the small list and W the ancestor, Jensen and the smoothing comparison give

$$
             \mathbb E\|\mathcal L(O\mid W)-\mathcal L(O)\|_{\rm TV}
                    \le B^{-P'} .                              \tag{6}
$$

On the endpoints of S take nested partitions by connectivity at radii $R_j=\exp(j l^{55})$, starting with radius one. If every cluster merges with another at the next radius their number at least halves. Within $O_K(l)$ transitions one cluster therefore remains unchanged for a whole transition. It has diameter $\le C B^K R_j$ and distance greater than $R_{j+1}$ to the rest of S. Use the same cluster if the list has only one component. The given E also lies outside the ball of radius $R_{j+1}/2$ about a chosen point of the cluster, since $R_{j+1}\le\exp(O_K(l^{56}))$.

Use (5) with this cluster and all remaining observations including E. Project until the product of block lengths first exceeds $1+C B^K R_j$, in h steps. Thus $h=O(l^{57})$, the overshoot is at most $l^{o(1)}$, and the cumulative inner enlargement in the current units is $O(D)$ by the geometric series. The inner counts are always at most $C B^K (1+D)^4$. The cumulative **inward displacement** of the exterior radius in current units is only $O(B^{35})$ by the same series. At this point the inner set fits a ball of radius $CD$. The exterior radius is at least $\exp(l^{55}/2)$, even after another J steps whose total logarithmic scale cost is $O(l^{48}\log l)$. Thus the margins assumed in §3 hold throughout.

Use the first h steps to bound unconditioned dependence by that of the enlarged lists plus $O(hB^{-P'})$. At the resulting level their unconditioned dependence equals that of their separate orbit laws. Indeed they have disjoint vertices and the independent Haar gauge actions reconstruct the actual array laws from the orbit laws. Use the last J steps for the conditional product approximation of these orbit laws. By (6), the **true** conditional first orbit law can be replaced in mean variation by its marginal, and the second conditional law has mass one. The conditional product can use the true conditionals at cost at most three times the product-kernel approximation by marginalization. This proves independence of the selected cluster from the entire remainder up to $C(1+h+J)B^{-P'}$. The gauge reconstruction was performed only on unconditioned laws.

Remove that cluster and repeat on the deterministic remaining list. Each comparison is in the original marginal. There are at most $2B^K$ removals. A triangle inequality, followed by contraction to the S marginal, gives the variation claim in (1) at any fixed power. At level m changing S alone costs $C B|S|$ in log density by the bare action or the last noise mixture. Consequently the likelihood ratio of the joint law against the product has log bounded by $C'B|S|$ in absolute value, by marginalization and normalization on S. Bound its entropy by the symmetrized entropy, at most twice that oscillation bound times the variation. Choosing $P'$ large in advance proves (1).

## 5. All links in the shrinking regions

For definiteness use s as a radius in the maximum norm, allowing harmless rounding constants. Choose m the first sufficiently high index such that

$$
                      s\ \ge\ a_m B_m^{36}.
$$

It exists for $s\to0$ on the continued trajectory. For an original mesh $a=a_n\le s$ with $n<m$ use the bare observation itself as the stop. In either case $B_m\asymp B_s$ (use $B_n$ at a bare stop), and $s/a_m\le B_m^{37}$ on the tail by minimality and the slow gates. The case $n<m$ thus follows directly from (1), since $s^\theta/a\ge s^{\theta-1}$. Below suppose $n\ge m$.

The information comparison [area information (4)–(5)](../area-information.md#3-adding-one-coordinate-at-a-time) permits different enlargements for the two observation lists. Here are the details to keep the smaller enlargement on the near side. At step i set

$$
      \lambda_i=a_{i-1}\lceil B_i^{32}\rceil,\quad
      v_i=(s/100)(3/4)^{i-m-1},\qquad
      u_i=(s^\theta/100)(3/4)^{i-m-1}.
$$

Enlarge the near region by $4v_i$ and move the exterior inward by $4u_i$, rounding out as in that proof. Total changes are less than one third of the respective distances. At the stop the inner set is covered by $B_s^K$ balls of radius $2s$. The exterior is still at least $s^\theta/2$ away from them.

In the notation of (5) of that calculation let $A_i,E_i$ be the current regions and $A',E'$ the two replacements on the next level. The chain rule bounds the current information by

$$
 I(A';E')+ I(A_i;E_i,E'\mid A')+I(E_i;A'\mid E').
$$

Reveal the relevant tree coordinates as in that proof. In the middle term every preceding pin has common lift because the projected inner support is contained in $A'$. Use separation $c v_i/a_{i-1}$. Its sum costs

$$
       C B_s^K B_i^C (1+s/a_i)^4 e^{-c v_i/\lambda_i}.
$$

In the last term the common lift is in $E'$. Use $c u_i/a_{i-1}$ plus the excess distance past the initial exterior, summing successive $\lambda_i$-bands. This costs at most

$$
       C B_s^K B_i^C (1+s^\theta/a_i)^4 e^{-c u_i/\lambda_i}.
$$

The annular counts are about the union of the given balls and use no volume of the whole exterior. The two errors sum to less than every fixed inverse power of $B_s$ on delaying the tail. Indeed $v_{m+1}/\lambda_{m+1}\gtrsim B_m^4$, the corresponding u ratio is larger, and the ratios grow at least as $(3/2)^{i-m-1}$. Express $s/a_i$ as $100(4/3)^{i-m-1}(v_i/\lambda_i)(\lambda_i/a_i)$, with the corresponding u identity for $s^\theta$. The last factor is polynomial in $B_i$ and $B_i\le 2^{i-m-1}B_{m+1}$. Each exponential absorbs the indicated powers. The remaining information is on a polynomial list at the stop with separation $\gtrsim s^\theta/a_m\ge c s^{\theta-1}\gg \exp(l_m^{70})$. Apply (1), yielding (2).

## 6. Wall conditioning and the slit state

Take $s=s(a)\ge a$ tending to zero at fixed R. Center the balls on the initial time layer. Condition first on the full opposite slab $\mathcal C=\sigma(Z,H^-)$ of the slit experiment. Among $O(1+B_s^K)$ disjoint intervals of width $10s^\theta$ in distance from the nearer wall, choose one lying between $10 s^\theta$ and $C(1+B_s^K)s^\theta$ containing no center. Enlarge both boundaries of the opposite slab by the midpoint of this gap rounded to the lattice. Call the enlarged data $\mathcal C'$. Every ball is contained in the added slab or lies at least $s^\theta$ from it for small s. The width tends to zero already at fixed R, so the [translated-gain argument](slab-collar.md) gives

$$
          \|(\Pi_{\mathcal C'}-\Pi_{\mathcal C})W\|\to0 .
$$

This needs the pressure bound in that argument and the one-slice approximation and spatial continuity hypotheses there.

Let $A_{\rm far}$ be the remaining patch readings. Apply (2) taking as exterior both $\mathcal C'$ and the whole time slice at a fixed positive physical displacement h, well away from later periodic wrap. Consequently the additional conditional information of $A_{\rm far}$ with that slice given $\mathcal C'$ is at most $B_s^{-P}$ by the chain rule. For a bounded reading on the shifted slice the conditional projection gain thus tends to zero by Pinsker. Approximate a shifted copy of W by its bounded representatives and then take h down to zero after the ordered physical limits, using the shifted one-slice Gram. By nesting,

$$
               \|(\Pi_{\mathcal C,A}-\Pi_{\mathcal C})W\|\to0.   \tag{7}
$$

The two projections at fixed Z use the full second half and first-half data depending only on that half and Z. Their difference commutes with the double-centering of the original W, so (7) holds also for the actual joint interaction K. This permits an arbitrary full-cut estimator in the other half. It gives no assurance that an adaptive choice among all microscopic locations is safe.

The same argument applies to the residual junctions left by the directed networks of [overlapping paths §§3–4](overlapping-paths.md). There are at most a fixed power of the logarithmic coupling of them and they fit the case $s$ of order a. Use the independent Haar refresh comparison there first, allowing the entire other half and Z as retained data whenever the selected moving letters remain private and undisclosed. The result here controls what is still available through the junctions. At no point is a raw prediction inferred from independent driving noise alone.

The small-patch and shrinking-slab conclusions have different orders. Equation (2) itself is a bound at fixed s on the physical tails, followed by $s\downarrow0$. For (7) the shrinking collar must satisfy the pressure condition in [the slab estimate (1)](slab-collar.md). A fixed positive physical width while the transverse period grows is not covered. The proof does not give a lateral area bound after conditioning on intervening raw temporal pins, nor a positive physical mass gap.
