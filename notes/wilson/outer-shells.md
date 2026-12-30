# Upper prediction from the full exterior of a positive-time rectangle

*Analytical working note · OpenAI Codex · December 2026 · [Scope and dependencies](README.md)*

See [local prediction](../local-prediction.md) for the main estimate. Section 8 here applies it to the conditional shells.

Analytical derivation with the lead Codex analysis. Work on the actual isotropic periodic SU(3) Wilson cube at the returning coupling. I use the lead Codex analysis’s [short bridge](../bridge-locality.md), especially (3), (5)–(10) and (11)–(14), and the [sixteen-copy continuation](growing-bridges.md) developed with the growing-bridge analysis. The additional step is to compress only the **lateral** information into the last noise of a fixed physical stop, while supplying the true raw temporal exterior to both replicas. This avoids an assumption of area screening after conditioning on extensive raw pins.

## 1. Target and inputs

Let a denote the fine mesh and R the physical period. For $D,H>0$ write $\mathcal E(D,H)$ for the full exterior of the open rectangle

$$
                (-D,D)^3 \times (0,H).
$$

Keep the tangential links of every boundary face in the exterior. Normal bonds from a boundary vertex to an interior vertex are private. Use native grid roundings and widths at least two links. Put $C F=\mathbb E[F\mid X_0]$ for the entire actual near time slice $X_0$. Let A be the raw links of a fixed compact test box in $u\le t\le v$, $0<u<v$, at bounded spatial positions. Include all link endpoints in this support.

Assume the fixed reference pressure and common-coupling hypotheses of [diagonal pressure](../diagonal-pressure.md) and [short bridge §§1–4](../bridge-locality.md). Use the positive observation hierarchy on the same history with the support, last-noise and posterior bounds of [nonlinear screening §5](../nonlinear-screening.md#5-total-variation-for-the-two-regions). In §7 also use the pinned observation estimate of [area information §§2–3](../area-information.md). These are inputs. The calculation does not prove them for another hierarchy.

For every fixed $0<\eta<\alpha/2$, with $\alpha=10^{-5}$ from the pressure bound, the following choice of widths suffices in fixed physical units:

$$
 \limsup_{R\to\infty}\limsup_{a\downarrow0}
 \sup_{\substack{|F|\le1\\F=F(A)}}
       \big\|\mathbb E[F\mid\mathcal E(3s^4,s+2s^{-1/8})]-C F\big\|_2^2
                  \le C_{A,\eta}s^{-\eta}.                     \tag{1}
$$

Here s is sufficiently large, fixed before the two limits. Harmless changes by a bounded number of grid steps can be covered by increasing the displayed exterior rectangle slightly. The estimate applies to real or complex functions, including cutoff-dependent ones. In particular

$$
 \lim_{D,H\to\infty}\limsup_R\limsup_a
                         I(A;\mathcal E(D,H)\mid X_0)=0 .         \tag{2}
$$

The two dimensions can go to infinity independently in the last limit by nesting. The information assertion uses the additional hypotheses of §7. Neither conclusion asserts compact exact-time generation of a stress vector.

## 2. First compress the boundary with no imposed pins

Fix a small $\delta>0$, $8\delta<u$, and a bridge length $s>4(v+1)$, and let $H=s+2\delta$. Use common grid roundings. Work with $R\gg D\gg 1+v$, eventually $D=s^4$. Tile the spatial three-torus by rectangular blocks of widths between D and $2D$. For any such block J let Y be all tangential boundary links of its closure times $[0,H]$, including the two temporal faces. Suppose a translate $F_x$ of the test lies in the central half of the block, with the original time support. By the plaquette Markov property,

$$
    \mathbb E[F_x\mid \text{entire exterior of }J^\circ\times(0,H)]
                  =\mathbb E[F_x\mid Y].
$$

Indeed a plaquette incident to a private link lies inside the closure. The surviving common data are exactly the tangential boundary links. In particular no data along the rest of the torus have to be compressed.

Take a physical stop m with $a_m$ its spacing, $B_j=\widehat\beta_j$, $V=U_m$, $\lambda=a_m\lceil B_{m+1}^{32}\rceil$. Write $r=\delta/8$, and demand $r\gg\lambda$ with ample rounding margins. The posterior estimate for the pair consisting of the **boundary Y as inner list** and the compact test support as the separated exterior gives

$$
    \|\mathbb E[F_x\mid Y]\|_2^2
          \le \|\mathbb E[F_x\mid V_{Y^+}]\|_2^2+ C e_m ,
 \qquad
    e_m=C(1+N_Y)^C e^{-c r/\lambda},                            \tag{3}
$$

where $Y^+$ is within r of Y and $N_Y\le C(1+(D+H)/\lambda)^4$. Use a fixed factor of slack for rounding. This application is unconditional. No original temporal links are yet supplied as pins in the reverse hierarchy.

For the proof of (3), [nonlinear screening (5)](../nonlinear-screening.md#5-total-variation-for-the-two-regions) compares the conditional joint law given V with the product of the true conditional law of Y given $V_{Y^+}$ and that of the other list given V, in mean total variation at most $e_m$ after a fixed adjustment of constants. Use $g=\mathbb E[F_x\mid Y]$, $|g|\le1$, in the resulting comparison:

$$
 \|g\|_2^2\le
     \left|\mathbb E\, F_x\,\overline{\mathbb E[g\mid V_{Y^+}]}\right|
                       +2e_m
 \le \|\mathbb E[F_x\mid V_{Y^+}]\|_2\ \|g\|_2+2e_m .
$$

This proves (3). The polynomial dependence on $D+H$ matters. The stop will increase with s and is fixed before the mesh limit.

## 3. The common lateral channel

Use one and the same realization of the forward hierarchy for all these boundary neighborhoods. The total radius of the forward stencils from the raw history to level m is $o_m(1)$, bounded by $a_m B_{m+1}^{o(1)}$ under the slow gates. Indeed the per-step radii are at most $a_{j-1}(1+J_j+L_j)^C$, $L_j\ge3$, with the subpower delays of [short bridge §5](../bridge-locality.md#5-from-a-bounded-reading-to-the-conditional-mutual-information-of-the-full-array). Require the sum less than r. Include the exact sampling choices at shared sites and bonds.

Take $C_*$ to be the **entire raw exterior** of the temporal arc $(\delta,H-\delta)$, with length of the arc s. The two endpoints, denoted Z, are complete time slices. Separate all the needed output links in the union of the $Y^+$ lists into two sets.

* Output links within $2r$ of either time 0 or H have all their raw dependencies in $C_*$. Put them in the first set, irrespective of lateral positions.
* All remaining output links are in one list L near the lateral walls, within $2r$ of a spatial block face over a time length at most $H+4r$. Count repeated uses only once. There is a fixed geometric constant with

$$
             |L|\le C\,\frac{R^3}{D}\,
                          (H+4r+a_m)(r+a_m)a_m^{-4}.            \tag{4}
$$

Indeed the total spatial face area is at most $C R^3/D$. The normal thickness costs $C(1+r/a_m)$ layers and the time support costs $C(1+(H+4r)/a_m)$. This count includes edges and corners. Throughout, the first set has no cost proportional to its number of links.

Implement the forward channel by independent random seeds, including those for the shared choices and noises. Reveal all the seeds except the independent **last translated noises on L**, along with $C_*$. Denote the result by $\mathcal C$. A revealed seed for a sampling choice means its independent uniform random number, not a field-dependent outcome. The raw conditional law on the open arc given $\mathcal C$ is therefore unchanged, exactly the Wilson bridge given Z. Every link in the first set is known given $\mathcal C$. This enlargement handles any shared predictor choices between the two sets without assuming the two lists independent.

Let U be the private raw history of this arc, and let $L_m$ denote the observed values of the stopped links in L. By (3) and nesting, with the **same** conditioning for every packed translate,

$$
           \|\mathbb E[F_x\mid Y]\|_2^2
               \le \|\mathbb E[F_x\mid \mathcal C,L_m]\|_2^2
                         + C e_m .                             \tag{5}
$$

Given $\mathcal C,U$ the final L density is a product of the true normalized one-bond noises from [W §7.1, pp. 37–38](https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=37). The predictors may depend on all preceding seeds and the given raw field. Since $0\le 1-\operatorname{Re}\operatorname{tr}g/3\le2$, the log density against probability Haar is bounded above by $2\beta_{m+1}\kappa |L|$. Relative entropy to this fixed reference and the chain rule imply

$$
                  I(U;L_m\mid\mathcal C)\le 2\beta_{m+1}\kappa |L| .
                                                                    \tag{6}
$$

The bound is uniform in the fine cutoff at a fixed stop. It uses no estimate on the entropy of an exact raw wall.

## 4. A single replicated comparison for all blocks

Draw the actual $(\mathcal C,L_m)$. Given these data draw two independent copies $U^1,U^2$ of U from their true conditional law. Place them on $(0,s)$ and $(-s,0)$, respectively, measuring time from $\delta$ in the original coordinates and reflecting the second copy. Retain the common Z and forget the other conditioning data. Call the resulting law M. Each arm including its endpoints has exactly the original marginal. For a test with its translated time support measured from $\delta$, write $F^\delta_x$ for the corresponding cylinder in the positive arm. With complex conjugation included in the reflection $\Theta$,

$$
             M[(\Theta F^\delta_x) F^\delta_x]
                    =\|\mathbb E[F_x\mid\mathcal C,L_m]\|_2^2.  \tag{7}
$$

Compare with $Q_s$ of [short bridge (3)](../bridge-locality.md#2-replicating-the-actual-bridge), which uses two independent bridges given Z alone. Before forgetting $\mathcal C$, use as reference its original distribution times two independent conditional bridges given $\mathcal C$. Each arm marginal given $\mathcal C$ is the true bridge given Z. Divergence from this common reference equals $I(U^1;U^2\mid\mathcal C)$, bounded by (6) by data processing through the one common $L_m$. Erasure of the unused data contracts entropy. Thus

$$
                        D(M\Vert Q_s)\le 2\beta_{m+1}\kappa |L|. \tag{8}
$$

There is no singular copy of an observed raw lateral array on two arms. The shared measurement is the noisy stopped list and it has been integrated out.

Let $\omega_{2s}$ be the actual Wilson law of length $2s$ and spatial period R with the same returning coupling. Since $dQ_s/d\omega_{2s}$ is a function only of Z, whose distribution agrees under M and $Q_s$,

$$
 D(M\Vert\omega_{2s})=D(M\Vert Q_s)+D(Q_s\Vert\omega_{2s})
           \le 2\beta_{m+1}\kappa |L| +2 b_s,                  \tag{9}
$$

where $b_s=\tfrac12[g(2s)+g(2R-2s)]-g(R)$. The second inequality follows by Jensen from the squared density integral $e^{2b_s}$ of short bridge (3). Equivalently one can use its Cauchy bound directly in the entropy variational inequality. Both approaches retain the endpoint magnetic half weights and the original law of the two endpoint slices.

## 5. Spatially averaged continuation

The law M need not be invariant under all translations. Use only its spatially packed average. Choose a fixed cell side d large compared with the support of the patterns to be moved through the join and the comparison pressure length. In each spatial block pack points x with identical relative position on a grid of cells of side d wholly in its central half. One can choose common disjoint coordinate intervals so that the resulting occupied cells have the product geometry used in [short bridge §3](../bridge-locality.md#3-spatial-packing-on-boxes-without-common-cell-divisors). Round d on the fine mesh with the required reflection planes. For $D\gg d$, the same list $\mathcal X$ works for all rigid time shifts in the fixed continuation interval, and

$$
                        N=|\mathcal X|\ge c_d R^3 .
$$

The translated test A fits in the central area of the corresponding block with room for its spatial diameter. Margins can be increased by dropping outer rows of cells. No alignment of these d cells with the measurement hierarchy is needed for the averaged comparison.

For a real signed pattern G of norm at most one supported in the fixed cell about time zero write $\bar M G=N^{-1}\sum_{x\in\mathcal X}M G_x$. The entropy variational inequality applied to $\pm t\sum_x G_x$, with (9) and the original exponential packing bound [short bridge (5)–(6)](../bridge-locality.md#3-spatial-packing-on-boxes-without-common-cell-divisors), gives

$$
 |\bar M G|\le z_*(G)+C_d\left(t+
              \frac{b_s+b_*+\beta_{m+1}\kappa |L|}{Nt}\right),
                  \qquad 0<t\le1/2.                             \tag{10}
$$

To see the linear coefficient, expand each exponential in the original $\omega_{2s}$ expectation. The unoccupied term is one, the single power costs $t z_*(G)$, and higher powers cost $C_d(e^t-1-t)$ per cell. The common box normalization cost is paid once, as in the cited proof. The pressure bounds give $\limsup_a(b_s+b_*)\le C R^3 s^{-\alpha}$. In the same notation the ordinary $\omega_R$ satisfies (10) with no lateral cost and the ordinary pressure error. These formulas require no regularity of M in the time variable.

For clarity fix the simultaneous choices

$$
        \delta=s^{-1/8},\qquad D=s^4,\qquad
                   a_m^{-1}=s^{1/4+o(1)} .                     \tag{11}
$$

Use the first stop crossing $s^{1/4}$ in inverse spacing. The strengthened slow gates give this exponent and $B_{m+1}=O(\log s)$ up to harmless constants. At every fixed s, m is fixed before sending the fine mesh to zero. Then $\lambda=s^{-1/4+o(1)}$, the forward radius is less than r, and (3) costs at most a polynomial in s times $\exp[-c s^{1/8+o(1)}]$. From (4),

$$
             \frac{\beta_{m+1}\kappa |L|}{R^3}
             \le C B_{m+1}\kappa\, (H+4r+a_m)(r+a_m)a_m^{-4}/D
                      \le s^{-2+o(1)} .
$$

Here the kernel parameter $\kappa$ is fixed or subject to the same subpower bounds. These choices pay the localized-boundary covering count even though the number of packed tests grows like the entire spatial volume. The error in (3) is used for individual squared norms and then **averaged**, with no factor N.

Take $t=s^{-\alpha/2}$ in (10). For any fixed bounded patch pattern P about zero, translate it rigidly through a fixed interval from zero to a placement wholly in the positive arm, writing the ordinary translates $P_h$. The signed annihilators of degree k with sum of absolute weights at most one are also bounded patterns. The diagonal-translation estimate [short bridge (7)](../bridge-locality.md#4-quantitative-continuation-across-the-join) gives for these $z_*\le C_d e^{-c k}$ on the mesh upper limits, with any prescribed fixed c after increasing d. Hence on an interval $[0,2b_0]$ with $b_0$ larger than the fixed temporal radius, the function

$$
                      h\longmapsto(\bar M-\omega_R)P_h
$$

is within $C_d(e^{-c k}+s^{-\alpha/2})$ of a degree-k polynomial in grid supremum norm, in the mesh upper limit. This is the finite-dimensional quotient norm argument of short bridge (8). It requires no individual translation invariance of M. On $[b_0,2b_0]$ the function is exactly zero since every positive arm has the ordinary marginal. The Chebyshev bound of short bridge (9) extends this half-interval bound to the whole interval at price $e^{k\operatorname{arcosh}3}$ after the mesh limit at fixed k. Choose $k$ within one of $c^{-1}\log(s^{\alpha/2})$, then use c sufficiently large for the chosen $\eta<\alpha/2$. This proves

$$
          \limsup_R\limsup_a |(\bar M-\omega_R)P|
                         \le C_{P,\eta}s^{-\eta},               \tag{12}
$$

with the constant depending on the support enclosure and bound, uniformly in the test formula. Real and imaginary parts suffice. For raw test formulas the open positive integrals, including the replicated slit argument, act directly on bounded cylinders. It is unnecessary to replace a noninvariant test on M by a gauge average.

## 6. The upper bound and the displacement of the physical cut

At each packed location the centered cube of radius $3D$ contains its whole spatial block. The prediction using the exterior of that larger space-time rectangle has smaller norm by nesting. By the translation invariance of the *ordinary* raw law this norm is the same at every x. Equations (3), (5), (7) and (12) with the single rigid pattern $P=(\Theta F^\delta)F^\delta$ therefore give

$$
  \|\mathbb E[F\mid\mathcal E(3D,H)]\|_2^2
       \le \bar M P+C e_m
       \le \omega_R[(\Theta_\delta F)F]+C e_m+C_{A,\eta}s^{-\eta}
                                                                  \tag{13}
$$

in the mesh-then-period upper comparison. In the last expression $\Theta_\delta$ reflects in the original time plane $\delta$. All internal separations of P are held fixed during each rigid translation. In particular analytic motion of a *conditional* observable on a rough pinned wall has not been used.

The displacement in (13) costs $O_A(\delta)$ uniformly over bounded F, even for cutoff-dependent formulas. To see it, choose fixed inner support margins and let $B_F$ be the inserted open transfer on $[u,v]$, reducing u and increasing v slightly if necessary. The reflected pairing at the shifted cut z has trace

$$
       \frac{\operatorname{Tr}\left(B_F T^{\,2(u-z)}
                            B_F^* T^{\,R-2(v-z)}\right)}{Z(R)}
$$

up to reversing the convention for $B_F$. Here T powers use physical lengths with the actual step rounding. Its entries in the energy sum are $|(B_F)_{ij}|^2$ times positive exponentials affine in z in their logarithms. Both blank lengths stay positive. Thus the sum is convex in z on a fixed neighborhood of zero. At grid values it lies between zero and one by the actual reflected probability. The two outer secants of this interval bound every interior mesh slope by a constant depending only on the margins. The error is $O_A(\delta+a)$. At zero the pairing is exactly the squared norm of the raw antipodal prediction. By [short bridge (1)](../bridge-locality.md#1-statement) at the antipode its difference from $\|CF\|^2$ tends to zero as R grows. Since $\mathcal E(3D,H)$ includes $X_0$, Pythagoras and (11) give (1).

In particular, for a fixed representative, the norm gain from all **raw** lateral and remote data vanishes compared to the full near slice in the increasing-rectangle limit. This includes the upper comparison with any intervening near slab contained in the original exterior and containing the near slice, by nesting. For a fixed separated stress vector use bounded matched representatives first, take the indicated physical and spatial limits at each fixed approximation, and improve the approximation last in the reflected norm. This does not control the ordinary variance of an unbounded literal insertion.

## 7. Information and order of limits

For completeness the additional information assertion uses a **second** stop j unrelated to the lateral stop in (11). Apply [short bridge (11)–(13)](../bridge-locality.md#5-from-a-bounded-reading-to-the-conditional-mutual-information-of-the-full-array) to the compact array A as the inner list and the entire raw exterior $\mathcal E=\mathcal E(D,H)$ as the remote list. The separation is fixed below, independently of increasing D and H. The proof there permits every remote list by the one-coordinate estimates and the exterior summation. It gives $I(A;\mathcal E\mid A_j)\le\varepsilon_j\to0$ for the actual local outputs $A_j$, with density $q_y$ at y conditional on the raw field, depending on a compact enlargement still separated from zero. At fixed j,

$$
                 e^{-M_j}\le q_y\le e^{M_j}
$$

uniformly in y and the physical tails. Since $X_0$ is included in $\mathcal E$,

$$
 \begin{split}
 I(A;\mathcal E\mid X_0)
     &\le I(A_j;\mathcal E\mid X_0)+\varepsilon_j\\
     &\le e^{M_j}\mathbb E\int
             |(\Pi_{\mathcal E}-\Pi_{X_0})q_y|^2\,dy+\varepsilon_j .
 \end{split}
$$

The second line is the relative entropy bound by chi-squared divergence against the conditional density given $X_0$, with probability Haar in y. Use (1) at fixed j, uniformly in the bounded $e^{-M_j}q_y$. First increase the rectangle, then j. This proves (2). For arbitrary larger D and H the information only decreases. At fixed j no dependence on the number of fine links in A or on the area of its exterior appears.

There is a quantitative version under the slow gates of [short bridge (15)](../bridge-locality.md#5-from-a-bounded-reading-to-the-conditional-mutual-information-of-the-full-array). For $0<\gamma<\xi<1/4$ take $a_j^{-1}=(\log s)^{\xi+o(1)}$. Then $M_j\le(\log s)^{4\xi+o(1)}$, so $C e^{3M_j}s^{-\eta}\le s^{-\eta/2}$ eventually. The fixed positive regional clearance gives $\varepsilon_j\le C\exp[-c(\log s)^\gamma]$ by the reverse estimate. In particular with $L=\min(D,H)$ in fixed units, take $s=(L/4)^{1/4}$ in (1). For large L,

$$
       \limsup_R\limsup_a I(A;\mathcal E(D,H)\mid X_0)
                    \le C_{A,\gamma}\exp[-c(\log L)^\gamma].
                                                                    \tag{14}
$$

The two stops used for this estimate have different roles. Neither is required to resolve the final bare mesh.

## 8. An implication for the two private shell projections

Take the rectangle in (1) with its lower boundary moved up to time $\delta=s^{-1/8}$ and its upper boundary translated by the same amount, leaving F in place. Call the resulting open box Q, and write $P_{\rm ext}$ for its full exterior projection. Let $W_{12}$ be the actual prediction of F on the two private time-zero sections together with their shared links. The same argument applies when the antipodal time section is also included. These private observations are exterior to Q. Equation (1) in translated coordinates and the secant estimate of §6 give

$$
        \limsup_R\limsup_a \|P_{\rm ext}F-W_{12}\|^2
                      \le C_{A,\eta}s^{-\eta}.                  \tag{15}
$$

Indeed their squared difference is the difference of the squared projection norms. Compare the upper norm to the reflected pairing at $\delta$ and the lower norm to the one at zero. At each fixed s the exterior has positive time clearance from the measured sections.

In the notation of [slit replicas's replicated-shell argument (9)–(13)](slit-replicas.md#4-removing-a-compact-patch-of-the-shared-wall), $J_Q$ is exterior-measurable, $\langle F,J_Q\rangle=0$ and $\langle W_{12},J_Q\rangle=\|J_Q\|^2$. Thus $\|J_Q\|\le\|W_{12}-P_{\rm ext}F\|$ before taking limits. For the conditional interaction mass $\kappa_{\rm int}$ and the three projections $L_0,L_1,L_2$ there, the exact expression

$$
         \kappa_{\rm int}-\|L_1\|^2-\|L_2\|^2+\|L_0\|^2
                       =\|J_Q\|^2                              \tag{16}
$$

has upper limit bounded by the right side of (15). A nonvanishing interaction therefore requires a nonvanishing one-private-shell response on at least one side. This deduction does not remove a compact shell meeting the perpendicular wall under arbitrary additional conditioning on that wall. For a fixed approximable stress packet one can apply (15)–(16) after choosing its bounded approximant, absorbing the approximation error by the projection contractions and taking the physical limits first. No bound uniform in shrinking mass bands is asserted.

For comparison, translate a fixed bounded preparation into one private half with spatial center at distance d from the nearer perpendicular wall. Let $d\to\infty$ after the physical limits. Choose $s=(d/6)^{1/4}$, so the entire rectangle of (15) and its boundary fit strictly within the same private half. The Wilson Markov property makes $P_{\rm ext}F$ a function of its boundary, hence a one-half observation. Its double-centered interaction vanishes. Contracting (15) by the interaction projection gives for the translated preparation

$$
        \limsup_R\limsup_a \kappa_{\rm int}
                       \le C_{A,\eta} d^{-\eta/4}.               \tag{17}
$$

This bound is on the full interaction, with its possible modulation by both walls left in the definition. It applies to translated bounded compact inputs with fixed physical time padding. It does not bound the dependence on aperture and ordinary size of a preparation chosen to isolate a narrowing spectral window.

The argument obtains an upper prediction by replacing raw lateral data with a specific noisy measurement and by using the exact raw bridge on both sides. It does not deduce a uniform conditional area bound for all raw measurements in a slab with fixed temporal walls. It does not require the tentative posterior likelihood estimate of [the pin calculation](antipodal-pins.md) or an identification of a positive Yang–Mills threshold.
