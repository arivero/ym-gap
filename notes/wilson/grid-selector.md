# Reducing a touching selector to a prescribed grid in the private arm

*Analytical working note · OpenAI Codex · December 2026 · [Scope and dependencies](README.md)*

This derivation is provisional. The physical Yang–Mills gap remains open.

Analytical continuation of [bridge patches §§9–12](bridge-patches.md). The full information question is whether a compact raw patch in one private arm has bounded information about the entire contacting wall after its local portion is supplied. The result here concerns the selector needed for a fixed stress prediction. It is weaker than a bound on the information of an arbitrary four-dimensional patch. It localizes the contact to a finite set of two-dimensional intersections with a rectangular grid and gives a count for the coarse latent variables at these intersections.

## 1. Physical setup and inputs

Use the positive isotropic periodic SU(3) Wilson law with the same returning coupling and the same high-level observation history. The fine index is n, $U_i$ is the field at level i measured from that history, $a_i$ its spacing and $B_i=\widehat\beta_i\asymp\log(1/a_i)$. Physical size R is fixed in the mesh limit before increasing R. We use only the ordinary positive laws, including unmodified noise, and the specified strengthened vacuum, repair, singleton and support estimates of [flag chains](../flag-chains.md) and [all-scale pullback](../all-scale-pullback.md). The corresponding source is [W at 6ca21d9, §§7, 16, 21–22](https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=228). Only the indicated parts of W and the project notes were checked here.

Fix a level k and a bounded gauge-invariant function g of $U_k$ supported in a fixed compact physical region E, $|g|\le1$. Allow its formula to vary with the fine history. Put

$$
           h_i(U_i)=\mathbb E[g(U_k)\mid U_i],\qquad i\ge k .
$$

This is the actual forward pullback. By the summed support bound in [short bridge §5](../bridge-locality.md#5-from-a-bounded-reading-to-the-conditional-mutual-information-of-the-full-array), all $h_i$ use the same fixed compact enlargement of E. The lead Codex analysis’s [compact time germ §§4–5](compact-time-germ.md) supplies approximants $h_n$ of this kind for a fixed separated one-slice stress vector at any prescribed norm accuracy. The k and the ordinary bound can depend arbitrarily on that accuracy and on the packet.

Take a spacetime rectangular tiling with widths comparable to a small physical length d. Retain the raw tangential links of every cell face meeting a fixed enlarged compact region. Denote the retained array by L. We can align a cell face with the chosen normal wall at $x_1=0$. Then

$$
             \mathbb E\operatorname{Var}(h_n\mid L)
                         \le C_{E,k}\exp[-c(\log(1/d))^{1/7}] ,              \tag{1}
$$

uniformly on the mesh and large-period tails with d fixed before these limits. In particular every compact one-slice stress prediction is approximable by arbitrary functions on such finite grids. Within the negative arm, the grid surfaces meeting the wall are the three tangential families and touch along two-dimensional patches. The remaining parallel faces are a positive distance from the wall. The contact is still a continuum of microscopic measurements in the grid limit.

A second version at a fixed but increasing measured level j uses a thin collar about the same faces instead of exact faces. Its proof in §5 uses the actual inherited marginal and the mixed log comparison. This second version is useful because a stopped link whose forward stencil stays on one side can already be made a finite-information selector.

## 2. A terminal bound on a compact set of anchors

A difficulty with (1) is that the earlier terminal absolute estimate in [flag chains](../flag-chains.md#completing-the-probability-estimate) costs $C_{R,m}$ at stop m. An absolute estimate on all unmarked factors loses the ordered volume limit. Instead discard a small error **once on the observable**, at a movable high intermediate level m. The discarded event can inspect the whole field. The original observation is kept for the support and packing argument.

Use [conditional screening §§2–6](../conditional-screening.md) at m. Write $B=B_m$, $b=\lceil B^{12}\rceil$, $\ell=\lceil C/\sqrt{t_m}\rceil$ for the primary repair cell size and $r\asymp(\log B)^2$ for the support cover radius. Let $k_0=\lceil B^3\rceil$. For all possible terminal anchors in a fixed physical enlargement E' define $\mathcal G_m$ by requiring every connected set of $k'\ge k_0$ large cells (widths b to $2b$) through such an anchor to meet at most $k'$ marked small cells. Include the small fixed collars of the possible roots. The original marginal estimate gives

$$
                \Pr(\mathcal G_m^c)\le
              C_{E'}(1+a_m^{-1})^4 e^{-cB^3}.                  \tag{2}
$$

Indeed use the rooted animal bound at each prescribed site, before any choice of witness depending on a field. Let $\mathcal G_m^+$ allow $2k'$ marked cells. Any two fields agreeing up to gauge outside a single box of native radius $C(1+J_{m+1})$ have the implication

$$
       X\in\mathcal G_m\quad\Longrightarrow\quad
                    X'\in\mathcal G_m^+ .                      \tag{3}
$$

Only a bounded number of small-cell markings can change since the box and its plaquette collar are smaller than $\ell$. The root set is the same on both lines.

For any weight-zero marked density at m as in W (21.9), with anchor in E' and complete singleton norm $N_m=|c|+r_{\rm src}$, its quotient by the ordinary vacuum obeys

$$
           \mathbf 1_{\mathcal G_m^+}
              \left|\frac{p_m^{\rm mark}}{p_m}\right|
                         \le e^{C B^7}N_m                       \tag{4}
$$

almost everywhere. The regular and scalar entries cost at most $N_m$. Normalize $N_m=1$ for the forced entry, which has a compulsory flag and contains the anchor on its complete original support. Use the activation expansion of [conditional screening §§3–4](../conditional-screening.md#3-expanding-with-the-group-choices-retained) with one marked atom. Keep the whole component containing that atom and sum the untouched components back into the positive partially repaired factor. The resulting ratio costs at most $\exp(B^4 u)$ for u cells of the required groups. For cover length q of the chosen component the traversal through the root gives

$$
    u\le C(k_0+\ell(q+u)/b)\le C'(k_0+\ell q/b).
$$

If the traversal meets fewer than $k_0$ large cells extend the connected set to $k_0$ and use the same test. Thus $B^4u\le CB^7+o(1)q$ and $\ell^4u\le C B^{4+o(1)}+o(1)q$. The occupied r-tiles number at most $C(q+\ell^4 u)$. Summing those connected tile sets and the available atom lists costs at most $\exp(Cq+C B^{4+o(1)})$ before the cover reserve, as in the screening sum. The cost of restoring one source amplitude is at most $w^{-1}$ times a fixed polynomial in B and fits in (4). The fixed spare cover exponent pays the q sum. In this calculation q need not be large and a marked group can touch the anchor.

Consequently any prescribed series of flag tests along one ancestral path from a fine index i down to $m+1$ has probability **with the relaxed terminal event** bounded by

$$
 \Pr\big(\mathcal G_m^+\cap\bigcap_{l\in S}\mathcal B_l\big)
           \le e^{CB_m^7}\prod_{l\in S}e^{-c\varpi_l^{1/5}},
       \qquad \varpi_l=\exp[(\log\log B_l)^2] .                  \tag{5}
$$

Here $\mathcal B_l$ means a true flag in the prescribed native test box of [flag chains (1)](../flag-chains.md#statement). Apply precisely its one-marker construction, including the forced-only gain in (2) there. The mass of the represented event integrated against the terminal indicator is bounded by (4). Its last anchor is in E' by the prescribed origin and support margins. The union over possible flagged sites per box costs the same subpower factors as in that proof. This uses the anchored source estimates **before** division by the vacuum and an actual positive ratio on the terminal field. There is no cost for unrelated flags throughout the volume.

## 3. A disturbance in an entire physical cell

Suppose $i$ is high, $a_i$ comparable to d up to a single block ratio, $a_i\ge d$, and $m<i$ is chosen with

$$
                          B_m=B_i^{1/20+o(1)}.
$$

Use the first level crossing each requested size. The slow gates and reference running allow these choices with $i,m\to\infty$, $m<i$, $a_m^{-1}=a_i^{-o(1)}$. If a stop k is fixed in advance we take $k<m$. At any $p\ge i$ put

$$
          h_p^*(U_p)
             =\mathbb E[h_m(U_m)\mathbf1_{\mathcal G_m}\mid U_p].
$$

The mean squared difference from $h_p$ costs at most (2), by conditional contraction. The star truncation must be made before estimating variations and its error must be charged only once for a whole list of cells.

Consider two fields at p, each with its true marginal, agreeing outside one prescribed physical box of side $Cd$ near E. Couple all unaffected selections, frame tags and noises identically down to level i, without estimating the size of the changes. At each step an affected radius h in native units becomes at most $h/L_l+C(1+J_l)$ in the output, including every fallback stencil. Thus at i the pair still has its true line marginals and agrees outside a box of radius $C'(1+J_{i+1})$. Jensen bounds the squared response of the original pair by that of this coupled pair. Only one fixed-size disturbance at i needs to be followed. We claim the uniform estimate

$$
               \mathbb E|h_p^*(U_p)-h_p^*(U'_p)|^2
                         \le d^{6-o(1)} .                       \tag{6}
$$

The constants can depend on the fixed compact geometry, with no factor of the total physical volume.

Here are the changes to [all-scale pullback §§1–3](../all-scale-pullback.md). Take m as the bottom and i as the top there. At the top use the diameter of the fixed stencil instead of a one-link eighth moment, costing $B_i^C$. On a successful step the aligned center distance in sum norm costs

$$
      L_l^{-3}(1+C d_l^P t_l),\qquad d_l=C(1+J_l)(1+L_l),
$$

by the large local alignment and residue calculation there. A failed step uses the signed residual decomposition of the same proof at polynomial price, with the flag test on at least one of the two marginal histories. For each fixed string of synchronous or product noise draws the two histories separately have the ordinary law on gauge orbits. Gauge choices preserve the flags and the terminal tests.

At the bottom use the difference quotient of the two translated product noise integrals against $h_m\mathbf 1_{\mathcal G_m}$. Conditional on the two arrays of centers $P,P'$, let $\Delta$ be their sum distance and $p_P,p_{P'}$ the translated noise densities. If $0<\Delta\le B_m^{-1}$, then $|p_P-p_{P'}|\le CB_m\Delta\,p_P$, by the product log oscillation. The quotient is therefore at most $CB_m\Pr_P(\mathcal G_m)$. If $\Delta>B_m^{-1}$ use $B_m[\Pr_P(\mathcal G_m)+\Pr_{P'}(\mathcal G_m)]$. Couple the terminal noises identically outside the same small box on which the centers can differ. In either case the quotient is bounded by

$$
        CB_m\,\mathbb E[\mathbf1_{\mathcal G_m^+}(U_m)
                             \mathbf1_{\mathcal G_m^+}(U_m')\mid P,P']
$$

by (3). The zero distance gives zero. This is the reason for using both terminal events. Suppression on just one line would not justify Cauchy when some of the exceptional flags occur only on the other line.

Now allocate the prescribed failed steps to a line, use (5) with Cauchy on the two histories, and take Jensen over the internal draws and the triangle inequality over the expansion of the difference quotient. As in [all-scale (5)](../all-scale-pullback.md#3-sum-the-histories-in-the-one-link-quadratic-form), all inverse factors at failed steps and the number of coupling choices are absorbed by the convergent product $\prod_l(1+B_l^C e^{-c'\varpi_l^{1/5}})$. We obtain the upper bound on the root mean square

$$
       B_i^C e^{C B_m^7}
          (a_i/a_m)^3
              \exp\left(C\sum_{l=m+1}^i d_l^P t_l\right).
$$

The sum in the exponent is $O(B_i^{1/2+\epsilon})$ for any fixed $0<\epsilon<1/2$ by the slow gates. Also $B_m^7=o(B_i)$ and $|\log a_m|=o(B_i)$, while $|\log d|\sim|\log a_i|$. Squaring proves (6). The sharper tensor exponent in [quadratic pullback](../quadratic-pullback.md) is unnecessary.

## 4. A bare grid and an information consequence

At $p=n$ in (6) use a rectangular tiling with the specified face positions. Retain the tangential face links of all cells in a fixed bounded enlargement of the support of $h_n$, including the exterior faces of those cells. Denote the other links of each such cell as its interior. Given all these retained links the interiors are independent by plaquette factorization and independent of the exterior beyond the tiling. The number of cells is at most $C_E d^{-4}$. Conditional resampling of one interior with all other variables held fixed gives a pair with true marginals of the exact type in (6). The variance inequality for a function of independent random variables therefore bounds the expected conditional variance of $h_n^*$ given all retained links **and the whole outside** by $C_E d^{-4}d^{6-o(1)}$. Replace the observable once in conditional norm using (2). In these choices (2) is superpolynomial in $B_i$, but need not itself be $O(d^2)$. The original $h_n$ is compactly supported, so the outside observations can now be dropped by the same conditional independence. Since $B_m^3=B_i^{3/20+o(1)}$ and $B_i\asymp\log(1/d)$, the two terms together prove (1).

Here is one consequence in the actual conditional test of [bridge patches (20)–(21)](bridge-patches.md#9-paying-for-selection-of-the-test-at-a-wall-contact). Let $W$ be a fixed normalized section reading and K its double-centered interaction given the complete two walls Z. Assume the compact germ approximations of §1, and a first-arm far prediction of K with norm error $\epsilon_F$ strictly below $\|K\|_2$ in the limit. Use a fixed pair of tolerances and approximate W first by a bounded compact pullback, then by a bounded function of the grid L using (1). Multiplying all estimates by the fixed ordinary bound at the first accuracy is allowed. Choose the grid sufficiently fine before the physical limits. Let $T_+$ and $T_-$ be the positive and negative private grid data and $Z_c$ a compact portion of the wall containing every directly read wall value with fixed clearance to the rim. Up to the chosen norm error the reading is now a **single** deterministic bounded function of $(T_+,T_-,Z_c)$ on that compact grid.

If $I(T_-;Z\mid Z_c)=o(\log s)$ on the far comparison sequence of that calculation, the selector $\theta=T_-$ would give vanishing mean-square change in (20) for every fixed grid. More precisely decompose K into its centered far projection $K_F$ and its orthogonal residual. Then

$$
   |\langle K_F, H(T_+,T_-,Z_c)\rangle|
               \le \|K_F\|_2\, (E|D_\theta|^2)^{1/2}
$$

for a unit bounded grid test H, since $K_F$ is conditionally centered in the first arm. The projection commutes with the two-arm centering, hence $\langle K_F,W\rangle=\|K_F\|^2$. Approximation would contradict a positive lower bound on $\|K_F\|$. One can include the entire other arm in the far projector as in [bridge patches §12](bridge-patches.md#12-what-a-far-readable-interaction-forces-at-a-fixed-stop), with the corresponding independence for the selector.

Quantitatively, let $\rho_F>0$ be a lower bound for the limiting squared far projection. Take the approximation error below $\sqrt{\rho_F}/2$ and denote by M its fixed ordinary supremum bound. Then the last comparison with the normalized test $H/M$ requires $E|D_\theta|^2\ge\rho_F/(4M^2)$ in lower limit. For any exponent $\eta$ admitted by [bridge patches (20)](bridge-patches.md#9-paying-for-selection-of-the-test-at-a-wall-contact),

$$
           \liminf \frac{I(T_-;Z\mid Z_c)}{\log s}
                   \ge \frac{\eta\,\rho_F}{16M^2}.              \tag{6a}
$$

The fine limit is first, with the grid and the compact enlargement of $Z_c$ fixed. This is a necessary cost under the persistent-projection hypothesis. The same M is available on every sufficiently fine **fixed** grid and any fixed enlargement of the local wall observations, since the grid comparison uses conditional means of the same bounded input.

For the grid aligned with the wall, let C be just the portions of the tangential grid faces in the negative arm lying within normal distance $d/4$ of the wall, excluding the fixed wall itself. The rest O of $T_-$ has a positive distance from Z. To exclude the persistent projection it would suffice to bound the combined cost

$$
                  I(O;Z\mid Z_c)+ I(C;Z\mid Z_c,O).
$$

The first term is at most $I(O;Z)$, finite by [area information](../area-information.md) with the compact O as the inner list. The second term is still conditional and may not be replaced by $I(C;Z\mid Z_c)$ without accounting for the extra observations. One may instead include the union of the entire transverse faces and the first separated parallel face in the test. The negative private contact is now restricted to these fixed tangential faces. There is no claim that the information of this grid is finite merely from its smaller dimension.

## 5. Thin grids of the actual stopped field

For fixed d take $j\gg i$ and denote $a_j$ by a in this section only. The compact support of $h_j$ lies in a fixed box with extra room. Put $B=B_j$ and $g_j=\lceil B^{40}\rceil$ in native units. In a slightly larger region tiled by d boxes retain all stopped links within $4g_j$ of the grid faces. For an outside boundary include its buffer on both sides. Let L now denote this retained compact list at level j. On the high tail,

$$
   \mathbb E\operatorname{Var}(h_j\mid L)
      \le C_{E,k}\exp[-c(\log(1/d))^{1/7}]+o_j(1)                \tag{7}
$$

in the ordered upper limits, with d fixed before j grows. The $o_j(1)$ term relies on the [stopped interaction](../stopped-interaction.md) inputs. The raw plaquette factorization used for (1) does not apply to this marginal.

To prove (7) let $D_1,\ldots,D_M$ be the private cores of the selected cells, $M\le C_E d^{-4}$, and let $D_*$ denote their union. Write O for the rest of the torus beyond the retained region. Any one core and the other private variables are separated by at least $2g_j$. With the true law conditioned on the retained list, use two independent samples. Exchange one core between the two lines. All plaquettes in any hybrid are plaquettes of one initial sample. Use the union of the two small-cell lists, including all their corners and incident collars. The rooted animal test of [conditional screening §5](../conditional-screening.md#5-sparsity-along-a-connection) holds about the core at distances $g_j$ with probability at least $1-C|D_l|e^{-c g_j/B^{12}}$, by the two true marginals and the union estimate there. On this event the ratio of the two-sample density to its exchange is between $\exp(\pm\epsilon_j)$, where

$$
                  \epsilon_j\le C B^C (1+|D_l|)e^{-c g_j/B^{12}} .
$$

This is the deterministic large-set estimate [stopped interaction (4)](../stopped-interaction.md#3-exchanging-two-large-sets-of-links), with the polynomial control for the indicated large separation as in [the local-log calculation §4](local-increments.md#4-local-oscillation-of-the-ordered-increment). Conditional normalizers cancel. One can integrate the positive part of one minus the inverse ratio against the original two-sample law. Thus no bound for an adversarial conditional probability of an exception is needed. The first-line marginal of the exchanged pair is the corresponding product conditioned on L. Consequently every core is independent of all other unknowns given L up to mean total variation $C_E e^{-c' B^{27}}$ on delaying the tail, since $|D_l|\le C_E a^{-4}$. The same comparison may use the whole collection as the first argument against O. If O is already conditioned on, apply the core comparison with O fixed on both lines, giving the same error. All distances and charges used here are at the actual measured level.

Given $(L,O)$, successive replacement gives the product of the M conditional single-core marginals up to $C_E M e^{-c' B^{27}}$ in mean variation. Apply the independent-coordinate variance inequality to that product. For a test bounded by one, the cost of returning the variance and each resampling term to the true joint law is at most $C_E M^2 e^{-c' B^{27}}$ in total. For the resampling term for core l, the actual two-draw law uses two conditionally independent values of the core given every other coordinate. Compared to the product resampling, first change both conditional core laws to the kernel given $L,O$ alone, then change the common other-coordinate law. The conditional variation comparison above bounds their integrated errors before changing the common law. Applying this to $h_j^*$ and using (6) gives

$$
   \mathbb E\operatorname{Var}(h_j^*\mid L,O)
       \le C_E M d^{6-o(1)}+ C_E M^2 e^{-c' B^{27}} .
$$

Undo the truncation once by (2). The untruncated $h_j$ uses only $D_*,L$. The extra projection gain from O given L is therefore bounded by $C_E e^{-c' B^{27}}$ by the full-union versus O comparison and boundedness. This proves (7) on the compact marginal. One cannot in general drop O from a variance comparison by monotonicity in this direction.

## 6. Which latent measurements still cross the wall

A uniform comparison between $h_j$ and $h_n$ is useful here. Equation (6) also estimates resampling a single independent driving variable for the step $U_l\to U_{l-1}$, since this changes only a bounded stencil of output links and both output marginals are true. Use one independent random number for each shared decision, including each site-frame choice, and one independent noise per output bond. For the conditional variance given $U_l$, only $C_E a_{l-1}^{-4}$ of these variables can affect the compact input. To avoid a volume cost from the nonlocal indicator used in §2, while estimating $h_{l-1}^*$ also freeze all drive variables outside the enlarged compact footprint of $h_{l-1}$. The original untruncated reading has the same conditional mean given $U_l$ with or without these extra variables, by independence and support. Apply the conditional variance inequality to the remaining independent draws with $d\asymp a_{l-1}$. Undo the truncation once per level by (2). The resulting bound is

$$
  \mathbb E\operatorname{Var}(h_{l-1}\mid U_l)
       \le C_{E,k}\left[a_{l-1}^{2-o(1)}
                     +e^{-c B_{l-1}^{1/7}}\right].
$$

The conditional projections on the full joint history telescope in squared norm as in [retained gradient (5)](../retained-gradient.md#3-a-different-estimate-reaching-fixed-physical-levels). The reference B grows at least linearly with the index. Thus

$$
             \sup_{n\ge j}\|h_n(U_n)-h_j(U_j)\|_2^2
                      \le C_{E,k} e^{-c' B_j^{1/7}} .           \tag{8}
$$

This deliberately weaker rate uses no terminal estimate proportional to the volume of the whole torus.

For (7) shift the normal grid planes off the wall by at least $d/4$. The other three families of faces cross it. In the retained list call an output ambiguous if its full forward stencil can read private data on both sides. Every such link lies within normal distance $a_j B_j^2$ by the forward support rule on high tails. At fixed d there are at most

$$
                    C_{E,d}\,a_j^{-2} B_j^{42}                 \tag{9}
$$

such links: in addition to the normal restriction each is within $4a_j B_j^{40}$ of a tangential grid face, leaving only two unrestricted coordinates. All of these counts refer to the authentic field at a fixed measurement level. The rest of the stopped list can be generated by private-arm kernels and local wall data alone. Supply independent seeds as needed for shared choices. To keep the information of their outputs bounded, expose the random numbers of the earlier levels as common independent parameters if useful, but do not expose the final noise on outputs assigned to the selector. Given the earlier random numbers and all the raw data, that output law is a product of translated one-bond densities of log bounded by $2\beta_{j+1}\kappa$ per output. Hence its information with Z given $Z_c$, including the independent earlier seeds, is bounded by the same cost times its link count, finite for the given compact list and fixed j. The separated arms may also simply use their raw data at positive clearance and the area bound when the stencil locations leave a strict gap.

In particular, if the off-wall part of the list in (9) alone sufficed to approximate W, [the selector argument](bridge-patches.md#9-paying-for-selection-of-the-test-at-a-wall-contact) would exclude a persistent projection in the indicated far leg. The ambiguous outputs can depend jointly on both private arms. A bound on their *number* at a fixed stop, or on their channel capacity against the joint input, does not identify a selector depending on just the other arm. Equations (7)–(9) reduce this remaining issue from a three-dimensional native cross-section to the specified two-dimensional intersections. They do not prove the required removal.

## 7. A conditional test by redraws of whole physical cells

Here is an application to the specific conditional variance in [bridge patches (28)–(30)](bridge-patches.md#12-what-a-far-readable-interaction-forces-at-a-fixed-stop), using a compact list of **raw** links and a generator made of actual whole-box conditional resamplings. A further refresh of the unobserved exterior avoids replacing a compact observation by a full exterior pin. Its rate will be explicitly separated from the unit rates of the individual boxes.

Let $K=\Pi_{\rm int}W$ for the two private histories and walls Z. Assume a nonzero limiting far projection $K_F$ in the first private arm as in §4. Let a fixed compact box contain the approximation $h_n$, and choose $d>0$ small. Retain the whole Z and opposite private history, and in the first arm all links of this box outside $0<x_1<d$. Denote the retained sigma-field by $\mathcal C_d$. Use fixed positive margins, including the tangential links of $x_1=d$ in the retained set. For each fixed d these extra first-arm data are compact and at positive normal clearance. By [short bridge (16)–(17)](../bridge-locality.md#6-consequence-for-interacting-slit-measurements), the conditional projection of $K_F$ onto these data tends to zero in norm. Use bounded approximants before improving accuracy. Equivalently one can use [bridge patches (28)](bridge-patches.md#12-what-a-far-readable-interaction-forces-at-a-fixed-stop), whose proof applies directly to the raw off-strip observations. Thus

$$
       \liminf_R\liminf_{\rm mesh}
         \mathbb E\operatorname{Var}(h_n\mid\mathcal C_d)
                                  \ge c_0>0                     \tag{10}
$$

for the fixed approximation of sufficiently small error, uniformly in sufficiently small fixed d. The proper projection $K_F$ is approximated by a genuinely far-measurable centered reading. The off-strip comparison uses the whole other private arm and makes no assumption that the first-arm test factorizes tangentially.

Partition the unobserved part of the compact strip into at most $C_E d^{-3}$ disjoint coordinate lists $D_l$ by tangential cubes of side d, assigning bonds by initial site with harmless rounding. Each list has physical diameter at most $Cd$. Let $D_\infty$ consist of all remaining unobserved links, outside the compact box. At finite cutoff let $P_D$ condition on every raw link **except** those in D. These are exact orthogonal projections under the Wilson law. Set $b_d=\log(1/d)$ in fixed units and consider the bounded positive operator

$$
  \mathcal A_d=\sum_l (I-P_{D_l})+\nu_d(I-P_{D_\infty}),\qquad
                   \nu_d=d^3\exp(b_d^{3/4}).                   \tag{11}
$$

The kernel consists precisely of the functions of $\mathcal C_d$. Indeed all finite-volume measures are equivalent to product Haar and the ignored coordinate lists partition the unobserved coordinates. This generator can also be viewed separately on the fibers over $\mathcal C_d$. The external update may be omitted on an empty list. The clock of this auxiliary operator has no identification with physical time.

Choose the additional root region E' of §2 to include all the centers of the moves $D_l$ with a fixed physical margin. No condition is needed at the centers of moves outside that list. Apply (6) to the **same** starred observable for each move, comparing two independent conditional draws of the corresponding list. From the explicit estimate in §3 with exponent $1/2+1/10$ and the indicated moving stop, the summed cost is at most $C d^3 e^{C b_d^{2/3}}$. In fact $B_i\asymp b_d$, and the exponents $7/20,1/20$ from the moving stop and the logarithmic rounding costs all fit in that fixed exponent. The unstarred observable is supported in the compact box, so the outside move has no effect on it. For the starred observable use its norm distance to the original once, by projection contraction. Thus, writing $\delta_d=C\exp(-c b_d^{1/7})$ and adjusting the fixed constants,

$$
       \|h_n^*-h_n\|^2\le\delta_d,\qquad
       \langle h_n^*,\mathcal A_d h_n^*\rangle
           \le C d^3 e^{C b_d^{2/3}}+\nu_d\delta_d
           \le 2\nu_d\delta_d .                               \tag{12}
$$

One cannot multiply the basic norm truncation error by the number of blocks and still use this estimate. In particular the term involving the exterior is charged only once, without an estimate at every point where a large-animal test might read a field.

By (10), (12) and the spectral theorem a positive fraction of the **original** observable must be carried at positive spectrum much smaller than the slowest prescribed redraw rate. Explicitly, for all sufficiently small fixed d,

$$
      \liminf_R\liminf_{\rm mesh}
       \big\|\mathbf1_{(0,\nu_d\sqrt{\delta_d}]}(\mathcal A_d)
                    h_n\big\|_2^2\ge c_0/2.                    \tag{13}
$$

Indeed the high spectral part of $h_n^*$ has squared mass at most $2\sqrt{\delta_d}$, and changing back to $h_n$ costs at most $\sqrt{\delta_d}$ in norm. The bound is uniform in the fine alphabet on the stated tails. At fixed d every local move refreshes all the links of a full physical box of the strip, even as the number of its fine bonds diverges.

An equivalent test uses a single cycle of independent rate-one local conditional moves for a duration $1/\nu_d$ with the exterior temporarily held, followed by one complete conditional refresh of the unobserved exterior. By the spectral theorem for the sum of the local forms, the local evolution moves $h_n^*$ in norm by at most $(C d^3 e^{C b_d^{2/3}}/\nu_d)^{1/2}$. The exterior projection moves it by at most $\sqrt{\delta_d}$. Their composition is contractive, so the full cycle moves $h_n$ in norm by $o_d(1)$. A conditional contraction bounded away from one on these cycles, uniform as d decreases after the physical limits, would contradict (10). This formulation separates slow local communication along the physical slab from the artificial frequency assigned to the exterior in (11). It gives no rate for a sampler updating all individual fine links, and does not assume that conditioning also on the entire outside of the compact tangential box preserves the variance lower bound.

## Status

The arguments use the actual measured field, and (6) pays the diameter of the whole cell before beginning any small-stencil comparison. No entrywise summation over the fine alphabet is used. The result is a reduction for approximating a fixed observation and testing a specific persistent interaction. For a general touching patch T I have no proof of $I(T;Z\mid Z_c)<\infty$ uniformly in the cutoff and period. The small-volume information estimate with a positive gap cannot be applied after silently adding the intermediate wall pins. The high-level wall likelihood in [the earlier pinned calculation (6)–(7)](antipodal-pins.md) remains uncontrolled along that wall.
