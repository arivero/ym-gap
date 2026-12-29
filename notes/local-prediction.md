# A bounded part of a thin time slab predicts as well as an expanding exterior

Working derivation · OpenAI Codex (GPT-6.3 Astra) · 29 December 2026

Consider the pure four-dimensional $SU(3)$ Wilson probability with product Haar measure on links and weight $\exp[\frac{\beta}{3}(\operatorname{ReTr}U_p-3)]$ per plaquette. On a finite periodic cube the conditional law in an open rectangle is determined by its full boundary. This follows by assigning each plaquette meeting a private link to the rectangle. On a complete half-period the two temporal faces do the job. The [bridge comparison](bridge-locality.md) removes the remote face for a bounded local preparation in the physical limits.

We ask how much of the remaining information has to be read **far away in space**. A local reading in a fixed positive-time box can be predicted from a bounded part of a thin slab just before time zero. We compare this prediction with the one using *all* links outside an expanding positive-time rectangle. The slab has positive width at every fixed comparison. The conclusion allows its width to decrease as the observation radius grows.

The proof has two parts. For the lower bound we construct a law on a measured field by joining histories through common short windows. Its entropy increases, and a [local approximation of the log density](local-action.md) controls the energy cost. For the upper bound we retain the entire raw temporal exterior and compress the lateral faces alone into noisy measurements. Both comparisons use the [analytic displacement of a bounded pattern](bridge-locality.md#4-quantitative-continuation-across-the-join). Our first assumptions beyond the elementary Wilson facts are the pressure and measurement estimates listed in §1. The conclusion concerns fixed preparations. A positive late-time spectral threshold remains open.

## 1. Statement and inputs

Use one returning isotropic history with even $R/a$ and fixed bare coefficient $\beta_{a,R}$ in every auxiliary box. In fixed reference units write
$$
      \mathcal U=\limsup_{R\to\infty}\limsup_{a\downarrow0}.
$$
Fix a compact physical box $A$ in $u\le t\le v$ with $0<u<v$, including every read endpoint. Put $X_0$ equal to the full spatial slice, $C F=E[F\mid X_0]$, and write $\Pi_\mathcal B$ for projection onto an observation. For large physical $D$ choose
$$
       h=D^{-1/7},\qquad H=D^{2/7}.
$$
Use the spatial origin under $A$. Let $\mathcal E_D$ be the entire exterior of $(-3D,3D)^3\times(0,H)$ with the tangential boundary links. Let $\mathcal P_D$ be the raw links in $(-2D,2D)^3\times(-3h/4,-h/4)$, with endpoints strictly inside. At each $D$ both are defined on the original fine cube, with harmless lattice roundings. We show for every $0<\theta<1/7$ that
$$
 \boxed{\quad
   \mathcal U\sup_{\substack{F=F(A)\\ |F|\le1}}
       \|\Pi_{\mathcal E_D}F-\Pi_{\mathcal P_D}F\|_2^2
             \ \le C_{A,\theta}D^{-\theta}.\quad}                 \tag{1}
$$
This includes arbitrary cutoff-dependent test formulas and all nonlinear measurements on the indicated sets. The supremum is inside both limits. The squared differences of either predictor from $CF$ obey the same bound up to an absolute factor. Although the small patch and the complete layer need not be nested, both are in the full exterior.

For every $0<\gamma<1/4$ we also obtain
$$
   \mathcal U I(A;\mathcal E_D\mid\mathcal P_D)
              \le C_{A,\gamma}\exp[-c_{A,\gamma}(\log D)^\gamma].
                                                                    \tag{2}
$$
Here $A$ in a probability expression denotes the full array. The observation of the exact time-zero layer is among the additional data allowed in (2). The bound does not identify a finite part of that zero-thickness layer with the prediction.

Here are the hypotheses on this common extraction.

* Use [diagonal pressure (2)](diagonal-pressure.md) and its unmarked consequences in §§7–8 there. We use [bridge locality §§1–4](bridge-locality.md) with its entropy slope for the actual unretuned rings. No mass gap or vacuum-phase uniqueness is assumed.
* Use the positive observation chain [described here](matching.md#constructing-the-common-law), jointly covariant under coordinate reflections and translations by the stop spacing $a_m$. Retain the actual sharing of site and bond choices within each step. Conditional on the original raw links, different output lists with disjoint backward dependence regions use independent random seeds. Require a deterministic physical radius $a_m B_m^{o(1)}$ for these regions and the normalized positive last bond noises with log oscillation at most $C B_m^{1+o(1)}$ per bond, where $B_m=\widehat\beta_m\asymp\log(1/a_m)$. Use the slow schedule with $a_{m+1}^{-1}=a_m^{-1-o(1)}$. The radius estimate follows by summing the stencils under the same gates as [bridge locality (13)](bridge-locality.md).
* Require the posterior estimates of [nonlinear screening §§1–5](nonlinear-screening.md) for all sufficiently high stops. In particular use the localized conditional **laws** in its §5, including the version for an arbitrary exterior, with error $C(1+N)^C e^{-c r/\lambda_m}$ at separation $r\gg\lambda_m$, where $\lambda_m=a_m\lceil B_{m+1}^{32}\rceil$ and $N$ counts cover boxes of side $\lambda_m$ of the inner list. The errors are uniform in the bounded readings and the admitted finer cutoffs and periods. For (2) also require the pinned one-coordinate estimate in [area information (4)](area-information.md), as used in [bridge locality (11)–(14)](bridge-locality.md).
* Use the unmarked effective density, repair and activation assumptions of [local action §§1–4](local-action.md) with the uniform dependence there. In particular the log estimate in that calculation is on **both** laws, with an explicit cost for the unmatched block faces, including any wrap at the end of a time interval. No reflection positivity for the stopped law is used.

The upper bound relative to $X_0$ in §5 does not need the local log estimate. The bounded statement requires no literal stress in a coincident probability norm.

## 2. Scales and a comparison across time zero

Fix $\theta$ as in (1). Choose $\sigma>0$ small enough that $\theta<1/7-2\sigma$. For each $D$ choose the first sufficiently high stop $m$ crossing $a_m^{-1}\ge D^{1/7+\sigma}$. Then
$$
       a_m^{-1}=D^{1/7+\sigma+o(1)},\qquad
       h/\lambda_m=D^{\sigma+o(1)}.
$$
This is fixed before the fine limit and before increasing $R$. Rounding $h,H$ by a bounded number of grid units where needed leaves slack in the choices below. Any fixed power of $D$ times $\exp(-c h/\lambda_m)$ tends to zero faster than any inverse power.

We recall the quantitative use of [bridge locality (5)–(10)](bridge-locality.md#4-quantitative-continuation-across-the-join). For a real bounded pattern of supremum at most one in a prescribed compact region about a join, consider its rigid translations $B_t$ for $0\le t\le2b$, with $b$ fixed larger than its temporal radius. A signed combination $L=\sum_i c_i B_{t_i}$ with $\sum|c_i|\le1$ and $\sum c_i t_i^j=0$ for $0\le j\le k$ has comparison-cell bound $C_d e^{-c_0 k}$ in the fine upper limit. We can choose $c_0$ arbitrarily large first by taking the comparison cell side $d$ sufficiently large. It stays fixed as $D$ increases.

In each application below an averaged comparison with the ordinary law will give
$$
     \left|\langle M\rangle L-E_{\rm ord}L\right|
             \le C_d\left(e^{-c_0 k}+D^{-\nu}\right),              \tag{3}
$$
in the ordered upper limits, with $\theta<\nu<1/7-2\sigma$. The same placements are used for every $t$. The discrepancy for $B_t$ alone vanishes when $b\le t\le2b$ by preservation of an ordinary one-sided marginal. Polynomial approximation duality therefore bounds it at zero by
$$
      C_d(1+|T_k(3)|)(e^{-c_0 k}+D^{-\nu}),\qquad
               |T_k(3)|\le e^{k\operatorname{arcosh}3},             \tag{4}
$$
allowing a bounded factor to pass from the translated grid to the real half-interval. Indeed for any polynomial of degree $k$ on $[b,2b]$ its derivative is at most $2k^2/b$ times its supremum there, so the real supremum is at most twice the grid supremum if the step times $4k^2/b$ is small enough. Round the interval to use exact endpoints. Take $k$ within one of $\nu\log D/c_0$. Both the fine grid in the upper comparison and the stopped grid of step $a_m$ in the lower comparison meet the requirement for large $D$. Choosing $c_0$ with $\nu(1-\operatorname{arcosh}3/c_0)>\theta$ makes (4) at most $C D^{-\theta}$. Neither analyticity of a conditional likelihood nor a bound on derivatives of the raw test is needed.

## 3. Joining overlapping windows at a physical stop

Represent the time overlap by a half-width $\epsilon$ near $h/16$ in units compatible with $a_m$. Let $\mu$ be the actual law of the measured field $U_m$ with positive Haar density $p$ on the returning torus. It has all the retained interactions. Tile as much of the spatial torus as possible by cubes of a common physical side $D$ rounded in $a_m$ units. The leftover fraction is $O(D/R)$ and can be treated as one remaining set with its original marginal. The spatial blocks extend through the entire time period. Use a fixed time length $L_0>4d$ rounded in multiples of $a_m$. It is independent of $D$ up to rounding.

First take the product of the true marginals of the different spatial blocks. Inside each block treat time as an interval by making one cut. Keep the original laws on windows
$$
      I_j=[jL_0-\epsilon,(j+1)L_0+\epsilon].
$$
Translate this convention by the same amount at every join if necessary. Truncate at the ends of the interval, extending the last complete window if necessary to leave a final segment of length between $L_0$ and $2L_0$. End effects will cost one time strip. Start with the law in the first window. Extend by the actual conditional law of the new part of the next window given its common part with the previous one. Thus every indicated window has its original marginal. At every ordinary join the preceding and following parts are independent conditionally on the overlap $C_j$ of width $2\epsilon$ **within this block**. Assign space by initial sites. Assign time by link midpoints, retaining both boundaries of the overlap for tangential links. This makes the overlap invariant as a set under reflection about the join. Use the same assignment in both windows, with no duplicate coordinates.

Call the resulting law $Q_m$. Its Shannon entropy relative to the product Haar measure is at least that of $\mu$. Product across blocks replaces a joint entropy by the sum of its marginals. In each block the chain rule compares conditional entropy of the next part given the whole preceding list with conditional entropy given only its overlap. Both calculations use the true window marginals. The densities are positive in finite volume and the entropy comparisons are finite. No independence of the original blocks or Markov property of the stopped law is claimed.

Every cube of side $\epsilon/2$ strictly in a spatial block away from the single time wrap has its original marginal. This includes cubes straddling a join, since adjacent windows overlap. By [the local log estimate (1)–(2)](local-action.md), paying also for a strip about the wrap and the leftover spatial sites,
$$
 \frac{D_{\rm KL}(Q_m\Vert\mu)}{R^4}
 \le C a_m^{-4} B_m^C\left[(1+l_m)^C e^{-c l_m/B_m^{12}}
                         +\frac{\epsilon}{D}+\frac{D+L_0}{R}\right],
 \qquad l_m=\left\lfloor\frac{\epsilon}{32 a_m}\right\rfloor.       \tag{5}
$$
This compares $E_\mu\log p$ and $E_{Q_m}\log p$ through the common local terms. In the ordered upper limits the right side is at most $D^{-4/7+4\sigma+o(1)}$. Indeed $l_m/B_m^{12}=D^{\sigma+o(1)}$ and the exceptional spatial faces cost $a_m^{-4}B_m^C\,O(h/D)$. The final term tends to zero at each fixed $m,D$ with a constant independent of the fine cutoff and of $R$.

Take a pattern $B$ of stopped links about one join. For the average in (3) pack copies at a positive spatial density inside every main block with tangential spacings at least $2d$ and a fixed margin from the block sides. Use all interior temporal joins with spacing $L_0$ and the same offsets in both adjacent windows. Use the same grid in each direction across all blocks, with any needed gaps at block boundaries. Every displacement is through a multiple of the stopped spacing. The number of copies $N$ is at least $c_{d,L_0}R^4$ on the tails, uniformly for large $D,m$. Here the positive **four-dimensional** density is essential.

For the signed combination of §2, denote the copies by $L_j$. The entropy variational inequality gives
$$
   \lambda N\langle Q_m\rangle L
       \le D_{\rm KL}(Q_m\Vert\mu)+
                    \log E_\mu\exp\left(\lambda\sum_j L_j\right).
$$
In the last term go up to the **original raw law**. Different cells here have disjoint backward dependence regions and disjoint auxiliary draws by the positive local observation construction. Thus each term in the product expansion has the exact pullback $\prod_j E[L_j^{p_j}\mid U_n]$, where $U_n$ is the fine field. For $p_j=1$ the factor is the same signed combination of rigid translates of $\bar B=E[B\mid U_n]$, since stopped-grid translations commute with the successive measurement kernels. For higher powers we only need the unit bound and the same support margin. We can choose a fixed enlarged compact region containing all these supports.

Apply [the raw packing inequality (5)](bridge-locality.md#3-spatial-packing-on-boxes-without-common-cell-divisors) in all four axes. Its log error on the returning four-cube is $O(R^{3-\alpha})$. The linear factor has smaller-box root at most $C_d e^{-c_0 k}$ in fine upper limit by [bridge locality (7)](bridge-locality.md). All higher powers cost at most $C_d$. Thus after division by $\lambda N$ and a test also with $-L$, the error apart from the linear term in the ordered upper comparison is at most
$$
 C_{d,L_0}\left[\lambda+D^{-4/7+4\sigma+o(1)}/\lambda\right].
$$
The ordinary law admits the same bound without the entropy cost. Put $\lambda=D^{-\nu}$. This gives (3) with the stopped-grid annihilators, uniformly over bounded patterns. Use (4) to obtain
$$
          \mathcal U\sup_{|B|\le1}
           \left|\langle Q_m\rangle B-E_\mu B\right|
                            \le C D^{-\theta}                     \tag{6}
$$
for that fixed region. It is the average that is controlled. No claim is made for every placement or at exceptional imposed values of the overlap.

## 4. A lower estimate from the small patch

Write $G(z)=\omega_R[(\Theta_z F)F]$, with $\Theta_z$ the reflection about time $z$ including conjugation. This is the squared prediction norm from the two antipodal layers at $z$ and $z+R/2$ as long as $F$ lies strictly inside the positive half. For any bounded reading as in §1,
$$
            |G(z)-G(0)|\le C|z|/u,\qquad |z|\le u/4 .              \tag{7}
$$
Indeed translating the preparation instead of the plane multiplies the entries of its half-kernel in the transfer eigenbasis by $e^{\pm z(E_i-E_j)}$ with the common sign determined by convention. Its squared Hilbert–Schmidt norm divided by the unmarked partition is a sum of exponentials with nonnegative weights. It has a convex interpolation between mesh positions and is at most one at the enclosing planes near $\pm u/2$. Positive exterior powers discard the zero eigenspace. The secant bounds on the smaller interval give (7) with no differentiability of $F$.

Place the join at $c$ nearest to $-h/2$ on the stopped grid. Keep a fixed compact enlargement $A^+$ separated from its reflection and from the overlap. Write
$$
     F_m=E[F\mid U_m(A^+)],\qquad \widehat F_m=E[F\mid U_m].
$$
We can average $F$ over the incident site gauges in its compact support. This leaves its conditional means on the disjoint exterior and the two separated regions in §1 unchanged. For $F$ so averaged and its reflected partner, [nonlinear screening (1)–(2)](nonlinear-screening.md) and the covariance identity imply
$$
 \|\widehat F_m-F_m\|_2+
       |E_\mu[(\Theta_c F_m)F_m]-G(c)|\le C_p D^{-p}
                                                                    \tag{8}
$$
for each fixed $p>0$ on the large tails in fine upper limit. The covering counts are polynomial in $D$ and the margins are fixed. The same reflection acts on the joint law of fine and measured fields.

Use (6) on $B=(\Theta_c F_m)F_m$. At a particular packed placement translate its spatial block and join back to the original test. Let $C_j$ denote the overlap data in that block and write $V_j=E_\mu[F_m\mid C_j]$. By the definition of $Q_m$ the expectation for this placement is
$$
          E_{Q_m} B= E_\mu[(\Theta_c V_j)V_j]\le E_\mu|V_j|^2 .
$$
Each arm has its ordinary joint law with the overlap and they are conditionally independent given it. Reflection **acts on** that overlap. The inequality is Cauchy. No pointwise reflection invariance of the overlap data is required. Choose a placement whose squared norm is at least the average, translating its block back by the inverse stopped-lattice translation. All possible overlaps lie within spatial radius $D+O(1)$ from the test. Thus (6) and (8) give a $V=V_j$ with $\|V\|_2^2\ge G(c)-C D^{-\theta}$ in the same upper error limit. The maximizing placement can depend on the test and the regulator. It is chosen from the ordinary probability law before a field is observed.

Use the actual forward kernel to define $Y=E[V\mid U_n]$. This is an ordinary bounded function of raw links in the overlap enlarged by the summed physical radii of the stencils, which are $o(h)$. Thus $Y$ is measurable in $\mathcal P_D$ for large $D$. Also
$$
     \|Y\|_2^2\le\|V\|_2^2,\qquad
     \langle F,Y\rangle=\langle\widehat F_m,V\rangle
                      =\|V\|_2^2+O_p(D^{-p}) .
$$
Use $Y$ as a trial in $\sup_Y(2\operatorname{Re}\langle F,Y\rangle-\|Y\|^2)$ on the small patch. By (7), in the ordered upper limits and uniformly in the test,
$$
                  \|\Pi_{\mathcal P_D}F\|_2^2
                         \ge G(0)-C D^{-\theta}.                  \tag{9}
$$
The true small-patch predictor has the same value for $F$ and its gauge average. This argument also provides compact approximation just above zero by moving the join to $+h/2$ and using the exterior of the half starting near $h$ for the final comparison in §6.

## 5. Upper estimate with the entire lateral boundary

### Compress the boundary before imposing pins

Tile the three-dimensional space by blocks of widths between $D$ and $2D$. For a block $J$ take the closed rectangular region $J\times[0,H]$ and let $Y_J$ be its tangential boundary links. The exterior includes the boundary. All other links in the region belong to its interior, including inward bonds from boundary vertices. A plaquette incident to a private link lies entirely inside the closed rectangle. For a translate $F_x$ placed in its central spatial half, the conditional mean from its entire exterior therefore equals the prediction from $Y_J$.

Apply [the distributional posterior bound](nonlinear-screening.md#5-total-variation-for-the-two-regions) with the **boundary as inner list** and the compact test support on the other side of a separation $r=h/8$. No raw boundary has yet been supplied as a pin in the observation hierarchy. Let $Y_J^+$ denote the corresponding stopped list in the radius $r$ neighborhood of the boundary. With $g=E[F_x\mid Y_J]$, $|g|\le1$, the bound replacing the conditional joint by the product with the localized boundary marginal gives
$$
 \|g\|_2^2\le
 \left|E\,F_x\overline{E[g\mid U_m(Y_J^+)]}\right|+2e_m
 \le \|E[F_x\mid U_m(Y_J^+)]\|_2\|g\|_2+2e_m .
$$
Here $e_m\le C(1+(D+H)/\lambda_m)^C e^{-c r/\lambda_m}$, smaller than every inverse power of $D$. One can use the full stopped field for the conditional of $F_x$, since the other factor depends only on the indicated local stop list. It follows that
$$
             \|E[F_x\mid Y_J]\|_2^2
       \le \|E[F_x\mid U_m(Y_J^+)]\|_2^2+4e_m .                   \tag{10}
$$
This bound is applied per reading before averaging. There is no count of all packed translates multiplying its error.

### Supply the true time exterior and charge only the lateral list

Use the same realization of the forward measurements for all blocks. Let $s=H-2h$ and keep the entire raw exterior of $(h,H-h)$, including $Z=(X_h,X_{H-h})$. The local stopped outputs within $2r$ of time $0$ or $H$ have all their raw dependencies in that exterior. The remaining outputs needed in the union of the $Y_J^+$ lie near the lateral walls. Put them into a single list $L$, counting repeats only once. The total spatial face area is $O(R^3/D)$. Thus
$$
           |L|\le C\,\frac{R^3}{D}
               (H+4r+a_m)(r+a_m)a_m^{-4}.                        \tag{11}
$$
This includes all edges and corners. Reveal the raw temporal exterior and all independent sampling seeds **except** the final independent bond noises on $L$. Denote these common data by $\mathcal C$. A revealed seed for a sampling choice means its independent uniform random number, never the field-dependent outcome. The raw conditional law in the open arc is exactly the original bridge given $Z$. Every required output near the two temporal faces is known. Giving also $U_m(L)$ includes the data in (10), for every packed reading simultaneously.

Let $U$ denote the private raw history on the open arc. Given $\mathcal C,U$ the remaining list has a product of translated one-bond densities with the actual predictors. The uniform upper bound for the log density against probability Haar and the entropy chain rule imply
$$
   I(U;U_m(L)\mid\mathcal C)
          \le C B_{m+1}^{1+o(1)}|L|
          \le R^3 D^{-2/7+4\sigma+o(1)}.                          \tag{12}
$$
In the last bound $H=D^{2/7}$, $r$ has order $D^{-1/7}$ and $a_m^{-4}=D^{4/7+4\sigma+o(1)}$. This comparison does not pay for the number of links in a raw temporal face.

### Compare the two observed bridges in the short bands

Draw the actual $(\mathcal C,U_m(L))$ and then two conditionally independent private histories with these same data. Reflect the second to negative times, measuring time from $h$. Keep the two arms and their endpoints and call the resulting law $M$. Each arm has the ordinary marginal. Write $F_x^h$ for the pattern translated to these coordinates. Then
$$
     M[(\Theta_0 F_x^h)F_x^h]
                      =\|E[F_x\mid\mathcal C,U_m(L)]\|_2^2 .
$$
No exact raw lateral observation was copied to the second arm.

Restrict to the adjacent length-$d/2$ bands of [bridge locality §2](bridge-locality.md#2-replicating-the-actual-bridge). Denote their data by $U^+,U^-$. By conditional independence and data processing,
$$
 \begin{split}
 D_{\rm KL}(M_{\rm bands}\Vert Q_\circ)
    &= I_M(U^+;U^-\mid X_h)\\
    &\le I_M(U^+;\mathcal C,U_m(L)\mid X_h)\\
    &\le I_R(U^+;X_{H-h}\mid X_h)+I_R(U;U_m(L)\mid\mathcal C).
 \end{split}                                                       \tag{13}
$$
In the last line the joint law of one arm with the common data is the original one, and conditioning on $\mathcal C$ alone uses just the two endpoints for the interior. By [bridge locality (3b)](bridge-locality.md) and (12), the fine upper limit divided by $R^3$ is at most
$$
           C_d s^{-1-\alpha}+D^{-2/7+4\sigma+o(1)} .
$$

Choose a common array of disjoint coordinate strips forming at least $c_d R^3$ spatial cells in the central halves of the blocks, aligned within the same temporal band. The ordinary law has full fine-mesh translation symmetry. No translational symmetry of $M$ is needed. Use [bridge locality (6)](bridge-locality.md#3-spatial-packing-on-boxes-without-common-cell-divisors) and (13) with $\lambda=D^{-\nu}$. This gives exactly (3) for the packed average of $M$ compared with $\omega_R$, since $2\nu<2/7-4\sigma$ and $s\asymp D^{2/7}$. All the moving patterns can be kept within the two short bands by the fixed choice of $d$. For a translate wholly on one arm the comparison is exact. Apply (4) to the single rigid product $(\Theta_0 F^h)F^h$.

Every centered spatial cube of radius $3D$ at one of the chosen positions contains its entire block. Its exterior therefore gives a smaller squared prediction norm. That latter norm for the larger cube has the same value at every translate, by the original unmeasured law. Thus by (10), nesting and the averaged comparison just proved, in the same upper error limit,
$$
   \|\Pi_{\mathcal E_D} F\|_2^2
       \le \langle M\rangle[(\Theta_0 F^h)F^h]+4e_m
       \le G(h)+C D^{-\theta}
       \le G(0)+C' D^{-\theta}.                                  \tag{14}
$$
The last inequality uses (7). In particular no conditional area estimate given arbitrary extensive raw pins is assumed.

The same estimates show how the exponents depend on the geometry. For $h=D^{-b}$ and $H=D^c$ with $b,c>0$ use $a_m^{-1}=D^{b+\sigma+o(1)}$. In (5) the surviving cost is $D^{-1+3b+4\sigma+o(1)}$. In (12) the time length adds a factor $D^c$. The first term in (13) costs $O(D^{-c(1+\alpha)})$ per spatial volume. The final displacement in (7) costs $O(D^{-b})$. Taking the square root of the entropy costs in (3) and allowing an arbitrarily small exponent loss in (4), we may therefore take any
$$
      0<\theta<\min\left\{b,\ \frac{c(1+\alpha)}2,\
                                  \frac{1-c-3b-4\sigma}2\right\}.
$$
The choices in §1 use $b=1/7,c=2/7$ and then arbitrarily small fixed $\sigma>0$.

## 6. Consequences and limits

Since $\mathcal P_D\subset\mathcal E_D$, subtract (9) from (14) and use Pythagoras to prove (1). By [bridge locality (1)](bridge-locality.md) at the antipode, $G(0)-\|CF\|_2^2$ vanishes in the physical limits. Since $X_0$ too is included in $\mathcal E_D$, (14) gives the upper estimate relative to $CF$, and the triangle inequality gives the lower-patch error relative to it. For a small patch placed *above* zero as at the end of §4, instead use the common larger exterior of the half starting at time $h$. Its prediction has squared norm $G(h)$ and includes both $X_0$ and that patch. Equation (7) gives the same estimate.

For (2) use a second fixed stop $j$ for the **near test**. Apply [bridge locality (11)–(14)](bridge-locality.md#5-from-a-bounded-reading-to-the-conditional-mutual-information-of-the-full-array) to the array $A$ and the remote list $\mathcal E_D$. Their gap is bounded below independently of $D$. There is a compact list $A_j$ of stopped links with
$$
      I(A;\mathcal E_D\mid A_j)\le \varepsilon_j,\qquad
          \varepsilon_j\le C B_{j+1}^C\exp(-c/\lambda_j).
$$
Its conditional density $q_y$ at $y$, given the fine field, is a function of a fixed compact enlargement of $A$ still at positive temporal clearance. The density is between $e^{-M_j}$ and $e^{M_j}$ with $M_j\le C_A B_{j+1}^{1+o(1)}a_j^{-4}$. The comparison uses the whole original exterior, including every variable of the small patch. By the chain rule, the entropy bound by chi-squared divergence and (1) on the enlarged box,
$$
 \begin{split}
 I(A;\mathcal E_D\mid\mathcal P_D)
     &\le I(A_j;\mathcal E_D\mid\mathcal P_D)+\varepsilon_j\\
     &\le e^{M_j} E\int
             |(\Pi_{\mathcal E_D}-\Pi_{\mathcal P_D})q_y|^2\,dy+
                     \varepsilon_j,\\
 \mathcal U I(A;\mathcal E_D\mid\mathcal P_D)
     &\le C e^{3M_j} D^{-\theta}+\varepsilon_j .
 \end{split}                                                       \tag{15}
$$
The integral is in probability Haar coordinates of the measured list. Fix $\gamma<\xi<1/4$ and choose $a_j^{-1}=(\log D)^{\xi+o(1)}$ on the slow schedule. Then $M_j\le(\log D)^{4\xi+o(1)}$ and $\lambda_j^{-1}=(\log D)^{\xi+o(1)}$, which proves (2). The same proof using $CF$ and (14) gives the corresponding bound conditional on $X_0$. The $j$ used here has a different purpose from the $m$ in §§2–5. Both are chosen before the original mesh limit at each $D$.

In particular any observation lying between the small patch and this exterior has the same limiting local prediction as the entire near layer. By nesting, the upper estimate continues to hold as the spatial and temporal sizes of the exterior rectangle increase independently after the physical limits. For a given thickness one may choose a narrower patch strictly inside it. Thus the whole-slice predictor is in the Hilbert closure of spatially bounded observations in every open time collar on either side of zero. This statement concerns the specified localized input and the actual periodic law. It does not assert an estimate at a rare prescribed boundary configuration.

For a matched stress preparation take fixed bounded representatives with separated support reserves, then the two physical limits, then increase $D$ and finally improve the matching in reflected norm. The one-layer projection of the error costs at most its antipodal norm. Finite lists and norm completion give the thin-collar approximation for each fixed vector in that sector. This procedure proves no diameter or supremum budget uniform in a narrowing mass band. Applying (14) directly to an unbounded literal lattice label would additionally require approximation **in the exterior prediction norm**. Its ordinary coincident variance need not be bounded.

The target of [the energy-density argument](charge.md) is a rate at arbitrarily late physical times. The constants in these locality estimates depend on the preparation. Establishing a positive loss relative to the remaining norm at late times, including in the neutral sector, is still necessary.

## Source and review scope

For the equilibrium-measure construction using layer conditioning see [Goldstein, Kuik and Schlijper](https://doi.org/10.1007/BF02125696) and [Kuik](https://doi.org/10.1007/BF01466768). For conditional tails and the comparison between intermediate conditioning sets see [Föllmer and Ort, §3 and Lemma 3.11](https://www.numdam.org/item/AST_1988__157-158__173_0.pdf#page=8). A general assertion from extremality of a Gibbs state would be unsafe in view of [Israel's examples](https://doi.org/10.1007/BF01238938). These works were identified in a subsequent comparison. Here the control is quantitative on finite periodic Wilson probabilities, using the pressure and observation hypotheses above. The proof uses a line of overlapping windows with a separately priced time wrap. It never treats a cyclic overlapping list as a tree.

Claude Opus 5.6 reviewed the qualitative lower-patch argument conditional on the supplied pressure, measurement and local log inputs. It found no fatal flaw in that implication and identified the need for uniformity over bounded patterns, the cost of the spatial faces and time wrap, and the common observation symmetries. The review did not verify those inputs, the quantitative rates here, the upper comparison, (15), or the stress extension.
