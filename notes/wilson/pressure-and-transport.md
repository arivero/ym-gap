# Actual isotropic Wilson pressure and the missing mass gap estimate

*Analytical working note · OpenAI Codex · December 2026 · [Scope and dependencies](README.md)*

This derivation is provisional. The physical Yang–Mills gap remains open.

## Source boundary

Use the positive Haar Wilson law and the original $\beta_{a,R}$ on all rectangles at one cutoff. Here $\beta$ multiplies $1-\mathrm{ReTr}(U_p)/3$ once per plaquette. On the adopted trajectory $\beta_{a,R}=(33/(4\pi^2)+o(1))\log(1/a)$, with the construction's $-\mathrm{tr}(XY)/3$ norm. The normalization is important in a derivative with respect to the action coefficient. An independent proof of existence is not attempted. The source is the [November manuscript](https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf).

* Definition 4.1 and §16.1, pp.194–196. The coarse end $\beta_0=\bar\beta$ must already be large enough for the first plateau. The L choices precede the required inverse-coupling thresholds. The reset uses $b\log L_m\le \widehat\beta_{m-1}$, with further large-coupling requirements. There is no overlap with the convergence disk of the strong-gauge-coupling expansion supplied by varying this endpoint within the same proof.
* Theorem 19.1, pp.210–217, gives the normalized representations at each fixed period, explicitly excluding a field-independent scalar. §34 gives coupling holomorphy for the calibrated map, but the disk for division at the final stop can depend on the period (p.344). No uniform zero-free domain across all sizes is asserted.
* Theorem 29.2 (29.6), (29.7), p.321, and chessboard (23.10). For a finite family of weights up to d and fixed coordinate derivative order h on a strengthened schedule, translated strict-margin cells have replication seminorm $z_B\le C_{d,h,\eta}B^{-(d+h+1)}$ for $B=a_m\in[a_N^{1/4},1]$ with the required grid and seam conditions. Sup norms may diverge as $C_h a_N^{-C_F-h}$. No uniformity in h. Lemma 33.1 (33.1), pp.336–340, gives bounded translated replacements for fixed separated word polynomials on a fixed grid, with product error $C_F\eta_k$ at large separations uniform on the late mesh and period tails. Sup norm $C_{O,k}$ can diverge as the replacement is sharpened. Fixed finite placements need the full mixed cell argument.
* Lemma 42.1 (42.4), p.378, bounds a separated n-insertion slab as $C^n(n/r)^{Kn}$ on the reflection space, including arbitrarily remote exterior vectors. Mutual and two boundary spacings are at least $0<r\le1$ and the label family is fixed. It gives no decay with the width of the slab. Theorem 46.1 (46.4)–(46.5), pp.390–391, gives $\nu_A(0,u]\le C(A)u^2$ and vacuum-subtracted heat $\le C(A)s^{-2}$ uniformly over selected characters for each fixed compactly smeared boundary word. It subtracts the full zero projection before phase selection. Lemma 46.3 and §46.6 give clustering in each character phase with their specified tests flat at coincidences. Later graded results concern matter.
* YM-gap notes/finite-period §§2–4 and cube-pressure §§1–3 are additional comparisons under common cover labels, support reserves, simultaneous calibration and slow delays. The two-cube scalar mismatch at a sufficiently fine fixed stop m is bounded by $CU^4\exp(-a_m^{-1/8}/4)$. Local rooted lists agree on short injective patches. Their equality is not a summability statement for the logarithm of the remaining interacting integral, including the forced gas and predicates. The Perron-normalized traces on an original growing R-section satisfy $\log Z(R_0)\le C R^3$ for fixed admissible positive $R_0$ under far-information (1). At each fixed physical section the stopped-purity (6) bound can be much larger than the needed small constant. Neither estimate controls the lowest nontrivial gap uniformly in R.
* YM-gap notes/long-time-box §1 extends the local comparison with the same larger cube data to sufficiently wide tori, on the stated support conditions. The notes/nonlinear-screening (1)–(2) exponential rate with length $a_m\lceil\widehat\beta_{m+1}^{32}\rceil$ holds for the residual conditional on one fixed stop field, with a polynomial nearer-region cover factor and no exterior cardinality factor. The tube-array (1) estimate allows arbitrarily many separated tubes, with per-tube fixed width and count bound q and sufficiently large fixed separation, conditioning on the complementary links. Applying tube-rate to the whole cross-section costs at least a factor as bad as $\exp[-C_m(1+S^3)]$ in the guaranteed rate, spatial-torus §6. The reduced constants for a fixed cross-section can be used after the mesh limit on that section. The estimate does not close under growth in that cross-section.

## Numerical target and order of limits

For $n=T/a$ even at one fixed admitted physical size T and fixed spatial sides $2n$, use

$$
 D_{a,R}(T)=2\log Z(n,2n,2n,2n)-\log Z(2n,2n,2n,2n).
$$

A common extraction with $\liminf_{R\to\infty}\liminf_{a\downarrow0}D_{a,R}(T)\le\log(20/19)$ suffices for $\Delta_\alpha\ge1/(5T)$ under the separated-word transfer hypotheses of box-purity §§2–3. One may use the Pfaffian sum if the neutral-flux recovery hypotheses are retained. The ordinary endpoint pressure is the stronger thermal requirement since a finite multiplicity of near-vacuum states can obstruct it. Existing finite lattice data and the two opposite fixed-lattice coupling regimes give no uniform upper bound here.

## Equicontinuity around the running endpoint without differentiating a state

Here is a UV observation that excludes a pressure jump squeezed into an arbitrarily thin bare interval remaining within bounded distance of the selected trajectory. It works under the strengthened unmarked schedule of notes/finite-period §§2–4 and the complex disk estimates of §19 of the November source. Retain the disks and component reserves on both comparison cubes with the same lifted histories. Fix H finite, U admissible, and write $b=\beta_{N,R}+z$, $|z|\le H$ real, R large. For the cubic comparison $Q(U;b)=16\log\mathfrak Z(U^4;b)-\log\mathfrak Z((2U)^4;b)$, the unmarked argument gives, for fixed k,

$$
      |\partial_b^k Q(U;b)|\le C_{H,U,k}
$$

independently of R,N on their high tails. The constants obtained in this argument need not have acceptable growth in U. No global moment of an unnormalized derivative or analytic continuation of an infinite-volume state is used.

**Disk propagation.** Use $B_i=\widehat\beta_i$, $r_i=c_* B_i^{1-\epsilon}$ and $h_i=B_i^{-1/10+\nu}$ in the notation of pp.217,341–342, with $\epsilon+\nu<1/10$. For each of the two comparison cubes the unperturbed input reaches a high stop m by the proof of finite-period (4). The real couplings there are strictly in the prescribed bands on the whole high tail. Enlarge m until $r_m\ge64(H+2)$ and $\sum_{i\ge m} h_i/r_i<10^{-3}$, keeping all other fixed admission demands. The reference profile rises at least linearly, so this is possible.

Perturb the *top* coupling by any complex z of modulus at most H+2. In (3) of finite-period write $x_i$ for the represented normalized interaction. If all the coupling displacements down to i are at most $2|z|$, the displaced interaction inputs remain in the quarter balls and the change of $x_i$ is at most $2|z|/r_i$. This follows by downward induction from the startup map of p.341, (34.1), and the interaction Lipschitz factors $1/3,1/(4(7/8)r_i)$ on each step. The smaller radius is never lost since $r_{i+1}\ge r_i$. The kinetic-error displacement is at most $6|z|h_i/r_i$ by pp.341–342. In the triangular coupling equation the leading $\alpha_i$ is unchanged, so the next displacement is at most $|z|(1+6\sum_{j\ge i} h_j/r_j)<2|z|$. This closes the induction. In particular analytic control at a fixed stop does not require the perturbed trajectory to land at the old reference coupling. The box sizes stay fixed while taking these limits.

**Scalar.** The per-site increments $p_i$ of the unnormalized logarithm are analytic on these disks with absolute bounds $\exp(o(d_{i-1}))$, $d_i=\exp(s_i/8)$. This uses the field-independent Gaussian normalization at identity, the fixed flat determinant, and the same absolute logarithm bounds from §19 and finite-period §3 before any jet conversion. A large additive choice of a constant log branch can instead be removed by subtracting the value at z zero. On the real interval $|z|\le H+1$ the two-cube comparison (4) applies uniformly to the shifted trials: no lower-end calibration enters the comparison of the lifted short-step lists. Thus $|\Delta p_i|\le C e^{-d_{i-1}/2}$ there. For k=1 a symmetric difference at step $e^{-d_{i-1}/4}$ and a Cauchy bound for the second derivative on the larger disk give $|\partial_z\Delta p_i|\le C e^{-d_{i-1}/5}$. For any fixed k use a kth forward difference at $e^{-d_{i-1}/(2k+2)}$ and bound the next derivative, obtaining $C_k\exp[-d_{i-1}/(3k+3)]$. This argument avoids assuming any complex two-cube comparison. The scalar derivative error in $Q$ after truncating at m is bounded by

$$
          C_k U^4\sum_{i\ge m}e^{4s_i-d_i/(3k+3)} .
$$

At a fixed m the stopped unnormalized integral with the scalar removed is holomorphic and bounded above in modulus by $e^{C_m(2U)^4}$ by the absolute per-site hit bounds (as on p.344). On the real diameter it is positive and bounded below by $e^{-C_m(2U)^4}$ by the all-small-ball restriction and the real estimates at the end of §16.1. Thus a possibly tiny but fixed complex neighborhood of each point on $[-H,H]$ suffices for the log derivatives of the stopped integral. The previous display gives uniform control of the rest. The Cauchy disk for the **final integral** may be exponentially small in the physical four-volume. None of the high-scale bounds yields a universal correlation length in U.

The same calculation applies to a rectangular pressure using the common rectangle lifts and the analytic bounds retained in the unmarked rectangular extension. To avoid a claim of unverified complex rectangular matching, one can also use monotonicity of the bare pressure in each length and $0\le D_{a,R}(T;b)\le Q(T;b)$ for every real b. This suffices to transport a cubic upper bound with strict slack, not derivatives of the rectangle.

## Bare action and opposite smeared insertions

For an m-step circle on fixed spatial side $2T$ at fixed cutoff use the symmetric Wilson transfer K and a prime for the common bare derivative. Let $A$ be multiplication by the spatial plaquette action on one layer. Write $K'=-\tfrac12(AK+KA)-B$ where B inserts the temporal plaquette action across the step. The operator inserting at a site layer the complete spatial sum of the orientation-averaged scalar Wilson stencil $S_W$ of [scale-insertion](scale-insertion.md) is

$$
                 V=KAK+\tfrac12(BK+KB)
$$

over two time steps. In an energy basis $V_{ii}=-\lambda_i K'_{ii}$ exactly. This uses all four clover placements with weight $1/4$ per plane, counting temporal plaquettes at each of the two adjacent layers with weight $1/2$. Symmetrizing the temporal action on slices does not require a statement that a plaquette equals the transfer Hamiltonian.

At separated times $l\ge2$ and $m-l\ge2$, reflection and the energy expansion give

$$
 \operatorname{Cov}(S_{W,0}^{\rm slice},S_{W,l}^{\rm slice})=
 Z_m^{-1}\sum_{ij}\lambda_i^{l-2}\lambda_j^{m-l-2}|V_{ij}|^2-
   \langle S_W^{\rm slice}\rangle^2
 \ge \operatorname{Var}_{p(m)}(K'_{ii}/\lambda_i).
$$

Any nonnegative temporal windows f,g with disjoint intervals and at least this clearance give the same bound after dividing the window covariance by $(\sum f)(\sum g)$. Thus the Fisher bound on the Perron probability in hotter-box §2 needs only two smooth separated scalar insertions, not a sharp-slice limit. For smooth fixed physical windows of total weights comparable to m, a uniform physical smeared covariance bound controls $m^2\operatorname{Var}_{p(m)}(K'_{ii}/\lambda_i)$. Using the upstream expert's $S_W\to-\Theta/(2b_0)$ identification in this statement requires the marked comparison through the fixed stop on the rectangle and every tested bare shift. The unmarked calculation above by itself does not give that identification. A constant bound on the separated response over bounded bare windows excludes concentration, but does not suppress the total length over a window growing as $\log(1/a)$.

## A direct transport of the actual replication seminorm, with no rectangular marked-source assumption

An arbitrary smaller rectangular comparison box with sufficiently large sides admits the same separated source bounds as the original returning cube up to a cost tending to one **per inserted cell** with increasing minimum side. This removes a marked comparison in the action response. It uses only the established ordinary unmarked pressure upper bound and the original site chessboard estimates.

Use physical lengths $L_i$ at the same coupling and spacing as the returning R-cube. Let h be an allowed fixed physical grid length with $R/h$ and $L_i/(2h)$ even integers, all $2R_0\le L_i\le R$ for a fixed sufficiently large admitted comparison length $R_0$. Use site seams. Initially use cells of side $2h$, and put the whole test F in an inner h-cell at one corner with its own strict margins. No bound independent of the cutoff on its supremum is needed. Write $z_{s,L}(F)$ for the replication root of (23.9) on side lengths L with possibly rectangular cell lengths s. Proof of (23.10) by reflection in each axis separately applies verbatim to these cells. Then

$$
 z_{(2h)^4,L}(F)
 \le \exp\left(16 C h^4 \sum_i L_i^{-1}\right)z_{h^4,R^4}(F)
$$

where C is from the fixed-period trace bound below. A translated test just needs to fit the new inner cell in the designated orientation. The original replication bound permits the corresponding reflected and conjugate tests.

**One-axis move.** Other sides at this step have lengths $L_j$ (some may already equal R) and cell lengths $s_j\in\{h,2h\}$. Write $L=L_i$, $M=\prod_{j\ne i} L_j/s_j$, $V_\perp=\prod_{j\ne i}L_j$, $p=L/(2h)$, $q=R/h$, and $1/r=1/p-1/q$. Define $W$ to be the inserted transfer of the M simultaneous transverse copies of F with their appropriate transverse orientations inside a strip of width h. The reflected strip has kernel $W^*$, with the half-weights at meeting surfaces. Use the same Perron-normalized transfer $K_t$ on the current transverse section. The strip of width $2h$ has insertion $W K_h$ with the empty h clearance on one side. Because p and q are even, exact replication, with complex conjugation at each reflection, gives

$$
 z_{s,L}^{M}=\frac{\|W K_h\|_{S_p}}{Z(L)^{1/p}},\qquad
 z_{s',L'}^{M}=\frac{\|W\|_{S_q}}{Z(R)^{1/q}} .
$$

Here $s'_i=h,L'_i=R$, with other components unchanged; $S_p$ denotes the Schatten norm. The two sides use exactly the same W before any inequality. Hölder gives

$$
 \log z_{s,L}-\log z_{s',L'}\le
 \frac1M\left(\frac{g(hr)}r+\frac{g(R)}q-\frac{g(L)}p\right),\qquad
                   g(t)=\log Z(t).
$$

A zero singular-value norm is immediate without logarithms. Fractional powers occur only in this inequality. No noninteger Wilson law is needed. The cost in parentheses is nonnegative by trace log convexity since $1/p=1/q+1/r$ and $L/p=R/q+h$. Moreover $hr=LR/(2R-L)\ge L/2$. By monotonicity of g,

$$
 0\le g(hr),g(R)\le g(R_0)\le
 2R_0 V_\perp\,[p_{\rm vol}(R_0^4)-p_{\rm vol}(R^4)]\le C V_\perp .
$$

This is the proof of far-information (1) using pressure monotonicity along all four axes. Its only nontrivial analysis input is the unmarked two-cube comparison, not any source or mass estimate on a rectangle. Consequently the cost per cell is at most $C\prod_{j\ne i}s_j/p\le16 C h^4/L$. Iterate all four axes; once extended, a direction is never changed again. The final array is exactly a returning-cube array.

When $R$ is large against all original $L_i$, the same argument gives the alternative upper bound $C' h^4[p_{\rm vol}((L_{\min}/2)^4)-p_{\rm vol}(R^4)]$ on the log cost, with a dimensional constant. Use $g(L/2)\le L V_\perp[p_{\rm vol}((L_{\min}/2)^4)-p_{\rm vol}(R^4)]$, with both compared periods within the maximum. The power-bound version above is stronger when the smaller cube pressure has very slow convergence. Neither upper bound presumes a positive temporal spectral edge.

**Applications to actual action insertions.** In the horizon-four scalar stencil argument, let $X_N=a_N^{-4} S_W-c_{N,R}$ with the same subtraction on all rectangles, taken from the returning cube. If its per-cell norms are bounded $z_{h^4,R^4}(X_N)\le A_h$ on fixed-margin placements in the original history, the comparison just proved gives the corresponding bound $A_h e^{C_h/T}$ on each rectangle with minimum length T. Apply the rectangular chessboard inequality to separated products with one insertion in each fitting cell. Two distant time slices fit regardless of the two spatial positions. Choose a common outer tiling so each point stencil has distance at least h/8 from its cell boundary in each coordinate. This is possible by a union bound over the two stencils independently in each coordinate, with rounding slack. Each **individual** replication root in the chessboard bound may then use its own h subcell inside the outer cell, placed with fixed margins and replicated with that particular test. Different roots need not use the same subcell positions. In particular at the endpoint $|\partial_b D(T;b)|\le C_h T^4$ and $m^2\operatorname{Var}_{p(m)}(K'_{ii}/\lambda_i)\le C_h T^8$ for sufficiently large m-step geometries of aspect bounded by four. The derivative estimate is a difference of **one-point** means and removes $c_{N,R}$ exactly. The variance estimate is the separated-window bound above, with the space and time site counts balanced by the factors $a_N^4$. Neither conclusion asserts smallness of this angle at long distances.

For a general h-subcell placement, the strip in the proof is $K_d W K_{h-d}$, $0\le d\le h$. Hölder gives the identical result by assigning those empty powers Schatten orders $hr/d$ and $hr/(h-d)$, with the absent factor of order infinity. The reflected copies have precisely the reversed order of these factors. This proves the claimed freedom in the choice of subcell for each separate root.

## A uniform estimate in a drifting bare window

The first exponential power of a size-dependent pressure effect can be bounded along the actual bare path without tuning the comparison box back to its own reference value. The statement below uses the finite-order real UV step estimates, common-vacuum cover reserves, fixed-horizon four source estimates and reflection-cell delays above. No uniformity of infinite-volume analytic continuations or matching of a stress on a cylinder is needed.

Write $\kappa=33/(4\pi^2)$ and let $n=T/a_N$ with T a fixed even positive integer (or on a compatible grid with the divisibilities below) and R a returning side, $R\ge 2T$. Take any real $b\to\infty$ with $b\le\beta_{N,R}$, not necessarily a shot value. The same native Wilson coupling b is used in each comparison throughout. On the original short and doubled boxes with spatial sides $2n$, put

$$
 D_n(b)=2\log\mathfrak Z(n,2n,2n,2n;b)
                  -\log\mathfrak Z(2n,2n,2n,2n;b).
$$

Then the real estimates give

$$
 0\le \frac{D_n(b)}{n^4}\le e^{-4b/\kappa+o(b)},\qquad
 \frac{|D'_n(b)|}{n^4}\le e^{-4b/\kappa+o(b)}.                    \tag{P}
$$

With $K_b$ now denoting the one-step transfer at coefficient b and $p_i=\lambda_i^n/Z_n$, also

$$
         \frac{1}{n^3}\sqrt{\operatorname{Var}_{p}
                 ((\partial_b K_b)_{ii}/\lambda_i)}
                         \le e^{-4b/\kappa+o(b)}.                 \tag{F}
$$

The little-oh means that an arbitrary fixed exponential loss $\epsilon b$ suffices uniformly on the high tails. The diagonal is taken in a transfer eigenbasis. The bound also holds if the compressed derivative in every degenerate eigenspace is diagonalized. The same statements hold with a comparable temporal size and spatial sizes, fixed aspect and the indicated grid clearances. Only the small family of boxes needed for the unprojected heat test is used here.

**Reindex the unmodified action.** Choose the first $j\le N$ with $\widehat\beta_j\ge b$, or set $j=N$ if none. Then $s_j=b/\kappa+o(b)$ because $\log L_j=o(s_{j-1})$ and the endpoint has the prescribed asymptotic. Regard the *same* finite lattice as a top cutoff at j with spacing $a_j$. The physical lengths for this calculation are now multiplied by the odd integer $a_j/a_N$ and the original grid and reflection divisibilities remain. No transfer or continuum limit at these enlarged physical lengths is asserted. Only the finite step inequalities are applied on this prefix.

Choose $m\to\infty$ with $s_m=o(s_j)$ and

$$
 |b-\widehat\beta_j|+\sum_{i\le j}(1+c_\beta(J_i))=o(s_m).
$$

This is possible since (16.6) and weighted Cesàro give a sum $o(s_j)$ and the relative spacing of large $s_i$ tends to zero. For instance take the first index above the square root of $s_j$ times the entire left side plus one inside the product. Apply the real startup and step bounds (16.8) down to m. Inductively each discrepancy $|\beta_i-\widehat\beta_i|$ is at most that left side. Thus no exit from the prescribed bands can occur. This does not use a converse to the continuum calibration. The prescribed schedule through j is merely a valid exact integration rule for the chosen coefficient b on the finite lattice.

On two comparison cubes at these lengths all scalar mismatches are bounded as in finite-period §3 down to m. That argument uses the bands and support reserves and does not use the low shooting value. At the stop the scalar-free partition and its reciprocal are at most $\exp[C_m |\Lambda_m|]$ with $C_m=C_{J_m,L_m}(1+\log\widehat\beta_m)=o(s_m)$ by the delays on p.263. The common per-physical-volume scalar error is bounded by $\sum_{i>m} e^{4s_{i-1}-d_{i-1}/2}$. Consequently, for any of the compared cubes with side between a fixed minimum and the top return, the per-volume pressure difference is at most $C C_m a_m^{-4}$ in the reindexed units. The same holds for any intermediate rectangle by separate pressure monotonicity on the *fine* lattice. Converting to per-native-site units multiplies by $a_j^4$ and proves the size estimate in (P). If reindexing has changed the allowed period list, the only uses of periods are the finite root-lift and reflection estimates. Choose the larger comparison cube among the allowed multiples of four with the same bare input, or increase the auxiliary cube by an integer factor if needed. No subsequence convergence on that auxiliary cube is required.

**Rooted marker and the unit.** Let $S_W(o)$ denote the sum of the six incident averages of $1-\mathrm{ReTr}(U_p)/3$ at a site. In particular $\sum_o S_W(o)$ is the full plaquette action without its coefficient. On the largest reindexed cube there exists a position-independent constant c, allowed to depend on the cube, j and b, such that in a physical cell side $h=a_m$ with fixed relative margin,

$$
                     z_h(S_W-c)\le e^{-4s_j+o(s_j)}.             \tag{R}
$$

Here no physical identification of the limiting scalar is required. To prove this start the $D_*=4$ representation with the observable $a_j^{-4}S_W$. Its encoded top cylinder is simply $S_W$. It is a fixed local stencil with the required smooth bounds on good fields and bounded full-group supremum. The exact initialization on pp.253–254 allows such a noncanonical presentation by extracting the canonical polynomial and keeping the remainder and its forced partners. Its initial nonunit-plus-remainder budget is $e^{o(s_j)}$ by the prescribed stencil and threshold powers. One can instead include the averaged action as the scalar representative of its fixed jet. It satisfies (21.3) by value and first derivative vanishing at the identity, the good-field bounds and the fixed stencil.

On the SU(3) invariant jets through weight four the only weight below four is the constant: a single Lie-algebra curvature or derivative cannot furnish a color scalar. Thus (21.8) has **no power of L on the nonunit quotient**. Write $v_i$ for nonunit coordinates plus the singleton remainder norm. Theorem 21.2 gives $v_{i-1}\le C'_{J_i}v_i$ with pre-block constants and the delayed errors, since $q_D$ is small and the error in the readout depends only on nonunit input and remainder. By the logarithmic margin of (22.1), $\sum_{i\le j}\log C'_{J_i}=o(s_j)$. The entire propagation above m therefore has a common envelope $e^{o(s_j)}$. The exact unit is multiplied by $L_i^4$ with an additive forcing bounded by the same nonunit envelope. At the origin choose the initial constant so the unit at the eventual joint-source stop is zero. Solving this triangular recursion **backwards** from the stop divides by $L_i^4\ge81$ at each step. The unit stays within the common envelope up to a constant. It does not feed into the nonunit or remainder. The subtraction is identical at all aligned replicated origins up to the exact symmetries.

To justify (R) for off-center tests, first choose the smaller grid $h'=a_{m'}$ as in the final paragraph of Lemma 23.2, and use (23.11) to bracket by compatible translates on that grid. Then bound the larger-cell seminorm by the centered smaller-cell one using the sparse chessboard array with identities elsewhere. Take $\ell$ to be the **least** level with $h'/a_\ell\ge c_1 M_\ell^2$ in (23.13). Then $s_\ell=s_m+o(s_m)$ by the same argument as pp.262–263, so $\ell<j$ and all finer levels have separation. Choose the unit cancellation above at this $\ell$. The common envelope suffices for (22.9) with ratio one, and (22.14) absorbs the fixed stencil costs. Estimate (22.15) per centered copy for $a_j^{-4}(S_W-c)$ gives

$$
 z_{h'}\le a_\ell^{-4}\exp[o(s_j)+C_\ell(h'/a_\ell)^4]
                      =e^{o(s_j)}
$$

by the post-L delay before (23.12). Restoring $a_j^4$ proves (R). This argument never asserts a uniform bound on the physical probability second moment of a bare sharp field.

**Comparing rectangles.** To transport (R), one may use the alternative cost in the preceding section, bounded by $C h^4 C_m a_m^{-4}=C C_m=o(s_j)$. If a side is already as long as that of the large cube, use just $g(hr)\le g(L/2)$ and $g(L/2)\le L V_\perp[p_{\rm vol}((L_{\min}/2)^4)-p_{\rm vol}(R^4)]$, with the letters standing for the reindexed physical lengths here. Thus the same c and the same exponential order hold in every needed rectangle. The derivative of D involves the difference of the mean plaquette sums with exactly equal total counts. The constant c cancels identically. This proves the derivative bound in (P). For (F) take the spatial sums of the separate clover readings at opposite layers. Distinct cells are available even if the spatial positions coincide. Every connected term costs at most twice the squared bound (R), uniformly over positions, by two separate replication roots. There are $O(n^6)$ pairs. The two-step diagonal inequality above proves (F).

The first bound in (P) is sharp in its exponential order. At the selected endpoint on a fixed physical box, if $\liminf D_{a,R}(T)$ vanished, the variable threshold of box-purity (5) with $w_0\downarrow0$ would force an arbitrarily high gap, contradicting nonzero finite-energy support of the given construction. Hence on those tails $D_n(\beta_*)/n^4$ has exponential order $e^{-4\beta_*/\kappa+o(\beta_*)}$. A putative uniform per-site upper bound with a strictly larger exponential coefficient, even on the ordinary cubes at fixed physical U, is therefore impossible under these hypotheses. There is no contradiction for a derivative estimate alone. At a drifting bare point b with $D_n$ changing by a fixed amount within a bounded interval, (P) forces an absolute crossing width at least $n^{-4} e^{4b/\kappa-o(b)}$. In particular no bounded-coefficient first-order jump on the scale $n^{-4}$ can persist at diverging bare b. This singles out the remaining problem: the dimension-four site cost and the physical four-volume compensate exactly. The estimates leave the order-one residual and longer drifts uncontrolled.

## Removing the scale loss at fixed perturbative order

This strengthens the first bound of (P) under the power-of-three and fixed-order hypotheses used in §§52, 59–65, 71 and 79. It is an independent use of the November source. The key distinction is between comparing two *formal* cutoff supplies in the same position prescription and summing *numerical* errors in the real step rule. Only two finite coefficients of the reset are used. The remainder on the real trajectory is supplied separately by §63, not by formal perturbation theory.

Write $B_i$ for the actual scalar inverse coupling at level i with top N. Write $\kappa=11 C_A/(24\pi^2)$ and define $\kappa_2$ as the coefficient of $1/B$ in the derivative of the formal position scheme $B=g^{-2}$ toward larger inverse length. Equivalently $\beta_X(g)=-\kappa g^3/2-\kappa_2 g^5/2+\cdots$ with the odd convention of §79. No numerical value of $\kappa_2$ is needed. Put

$$
     \Phi(B)=B/\kappa-(\kappa_2/\kappa^2)\log B .
$$

I obtain on the strengthened trajectory

$$
                        \Phi(\beta_{N,R})=s_N+O(1) .                \tag{S}
$$

This bounded-error conclusion requires more than the displayed first-order drift in Definition 4.1.

**Two additive formal coefficients.** Denote the order-two and order-four kinetic coefficients of (59.7) by $a_i^N,c_i^N$ for the step $i\to i-1$. Do not confuse these a's with the mesh lengths. In inverse-coupling notation the formal map is $B\mapsto B+a_i^N+c_i^N/B+O(B^{-2})$. The parity statement immediately after (59.7), pp.486–487, is essential here. Both coefficients **add** under composition of such maps. Write $A_{j,N},C_{j,N}$ for their respective sums for $j<i\le N$. With $\Lambda_i=2+\log\widehat\beta_i$ the individual coefficients cost at most fixed powers of $\Lambda_i$ by (52.2), (59.1), Lemma 59.1 with the reporting index chosen at i.

Fix a high first comparison level m. The formal cumulative sums satisfy

$$
 \begin{split}
 A_{m,N}&=-\kappa(s_N-s_m)+O_m(1),\\
 C_{m,N}&=-\kappa_2(s_N-s_m)+O_m(1).                         \tag{S1}
 \end{split}
$$

Here is the cancellation needed to avoid adding a bounded scheme correction at every step. Compare *successive top cutoffs* N and $N+1$ at the **same lower reporting index k**, chosen so $s_N-s_k=\Lambda_k^{3/2}(1+o(1))$. The slow schedule makes the same statement true for $N+1$, since the step logs are $O(\log\Lambda_i)$ on this tail. Both tops therefore meet the window in §61.4, pp.506–508. Fix the finite orders through coupling degree five and the position tests used to read the scalar coupling. Use the same one large constant factor $L=3^d$ from §§60 and 79 for comparison. The power-of-three divisibility in §61.4 ensures the two spacings $a_N/a_k$, $a_{N+1}/a_k$ are inverse integral powers of this L.

In the common-regulator position comparison, the coupling read on the A-filter at k in its **local** variable is $f_{X,k}$, independent of the finite top up to flat coefficient errors. It has polynomial-$\Lambda_k$ costs. For clarity, this independence is precisely the application of Proposition 59.2 to the position diagnostics, including the pivots and Gram inversion of §58, with UV lengths as in §61.4. The finite-top errors are $O(\Lambda_k^{C}\exp[-c\Lambda_k^{3/2}])$ on those diagnostics and position solve, hence smaller than $\widehat\beta_k^{-Q}$ for each fixed Q. The comparison in the paragraph immediately before (61.12) uses the **same bare variable** for the A and C computations. Therefore on expressing the coupling in that bare variable $g_*$ the result for each top is the constant-chain position calibration through the stated degree, to flat errors. In §79, step (4) on p.662 defines this latter calibration as the polynomial part $p(u,g_*)$ of $f_L(v_{u/\log L}(g_*))$ with exponentially small coefficient errors, and (79.7) gives $p(u,g_*)=\psi_{\exp(-u)}(\gamma(g_*))$, $u=s_N-s_k$ or $s_{N+1}-s_k$. The inversion regulator only serves this coefficient calculation. Nothing here compares the actual normalized finite-volume Wilson state to one on the inversion quotient.

For an odd tangent-one change of g, passing to inverse-coupling coefficients gives two additive constants. Thus the local conversion at k cancels on subtraction, as does the bare conversion $\gamma$. The inverse-coupling coefficients of $\psi_{\exp(-u)}$ are exactly $-\kappa u,-\kappa_2 u$. If the linear tangent is only one up to flat errors at finite k, normalize it first, at a flat cost against these polynomial factors. It follows that

$$
 (A_{k,N+1},C_{k,N+1})-(A_{k,N},C_{k,N})
      =-(\kappa,\kappa_2)\log L_{N+1}+O_Q(\widehat\beta_k^{-Q}).
$$

For $m<i\le k$, the difference from moving the top one step costs a summable flat error in total by (59.4): it is bounded by the sum of $C(1+\Lambda_i)^C\exp[-c(s_N-s_i)]$ in that range. Since $\widehat\beta_i$ grows at least linearly and k differs by only a polylogarithmic age from N, summing over N proves (S1). Merely summing the errors in Theorem 9.1 could not give this precision.

**Numerical step.** The extra vacuum orders in §63, p.529, give

$$
 B_{i-1}=B_i+a_i^N+c_i^N/B_i+O_\epsilon(B_i^{-3/2+\epsilon})
$$

uniformly on the admitted real tail, by taking the order at least four and using parity. The error is absolutely summable for $\epsilon<1/2$. Taylor expansion yields

$$
 \Phi(B_{i-1})-\Phi(B_i)
    =a_i^N/\kappa+
        \frac{c_i^N-(\kappa_2/\kappa)a_i^N}{\kappa B_i}
        +O_\epsilon(B_i^{-3/2+\epsilon}) .
$$

In the second term the partial sums of the numerators through step j are $O_m(1+\Lambda_j^C)$, uniformly for $N\ge j$. Indeed the corresponding sum at top j is bounded by (S1), and the difference from top N satisfies (59.4) summed with its exponential in $s_j-s_i$. Summation by parts now bounds the entire second term by a constant: use $|B_i^{-1}-B_{i+1}^{-1}|\le C(1+\Lambda_i)^C/\widehat\beta_i^2$ and the high-band comparison. The remaining endpoint $B_m$ ranges in a fixed bounded interval away from zero. Summing proves (S).

## The pressure consequence of bounded-error calibration

For the unmarked trace one can use a different *integration* of the very same finite Wilson integral. Use a single sufficiently large fixed L, a power of three, and a single sufficiently high fixed smoothing index J. Here the only requirements are finitely many fixed orders in §§16,19,59,63, no infinite family of orders or a construction of continuum fields in this auxiliary prescription. Take all stage constants and support exponents first, L after those, and then a provisional reference value $B_0$ large enough for these finite requirements. The high-plateau constants are independent of the number of steps before changing index; equivalently each such finite run is the beginning of a schedule with its first plateau prolonged. The finite-width real estimates hold as long as all intermediate couplings stay within the bands $[\widehat B_i/2,2\widehat B_i]$, $\widehat B_i=B_0+\kappa i\log L$. No interpolation of the Wilson action itself has been made.

At the stationary constant ratio the limits of the two reset coefficients are exactly $-\kappa\log L,-\kappa_2\log L$. Indeed §60 gives $\psi_L(f_L(v'))=f_L(v)$ for the stationary formal reset; conjugation by an odd tangent-one map cancels in both additive coefficients. Lemma 59.1 controls the finite-supply deviations by $C_L e^{-c_L(j-i)}$ with j the top. Using the numerical remainder of §63 now gives, on any real run that has not exited,

$$
 \Phi(B_i)=\Phi(b)-(j-i)\log L+O_L(1)
$$

uniformly through the first attempted exit. The constant may be chosen independently of $B_0$ once it is sufficiently high with L,J fixed. This is because the finite-top deviations sum geometrically, the Taylor terms in the coefficient $1/B_i$ cancel at stationarity, and the remaining real errors cost $\sum_{i\ge1}C_L(B_0+\kappa i\log L)^{-3/2+\epsilon}$.

For $b\le\beta_*$ sufficiently large take $j=\lfloor (\Phi(b)-\Phi(B_0))/\log L\rfloor$. The last estimate implies $B_i=\widehat B_i+O_L(1+\log(1+i/B_0))$ by inversion of $\Phi$ at large B. Therefore no exit occurs after increasing $B_0$ once. The native side n of the actual comparison torus is divisible by $L^j$ by the powers-of-three schedule and (S). In the new counting units

$$
      U'=n/L^j\asymp_{L,B_0} n e^{-\Phi(b)} .
$$

For $b\le\beta_*$, (S) and the large reference choice make $U'$ above the fixed geometric minimum for the constant run. At the final finite-dimensional pressure comparison the fixed minimum grows as a fixed multiple of the logarithmic chart width $r_i a_i$ at the largest relevant value, hence at most polynomially in $B_0$ by the uniform plateau choice. The factor $e^{\Phi(B_0)}$ exceeds this cost. The new comparison lengths are used only inside this finite estimate.

At a fixed admissible positive time $t_0$ in these units the two-cube comparison and separate pressure monotonicity bound the Perron log trace by $C_{L,B_0}(U')^3$. For example take $t_0$ a fixed large multiple of four with $2t_0\le U'$; the two-cube comparison in these units may use a still smaller fixed side. The trace at $U'$ is no larger. Thus uniformly along the entire high bare segment,

$$
  D_n(b)\le C [n e^{-\Phi(b)}]^3
          \le C' T^3 e^{3(\beta_*-b)/\kappa}
                         (b/\beta_*)^{3\kappa_2/\kappa^2}.       \tag{P+}
$$

This improves (P) by one whole power of the changing effective size and avoids a loss growing with $s_N$ near the running endpoint. At $b=\beta_*$ this recovers the older constant-time trace bound, as it must. For bounded b in the complement one can increase C in the first estimate: the one-step trace and its largest eigenvalue cost at most an exponential in the fixed spatial volume with uniformly bounded log cost per site by the elementary Wilson kernel bounds. No extension of $\Phi$ to zero is needed.

This argument uses that the constants for the finite-order real re-expression in §63 are available for an arbitrarily prolonged single plateau. If a reader grants the formal fixed-L comparison but not this finite-order uniform real input, (S) and the simpler (P) remain separate claims. No control of a renormalized infinite-volume flow by analytic continuation of a formal series has been assumed.

## The mixed-time entropy calculation

Use the positive Perron Markov kernel $p_t$ relative to its stationary probability $\pi$. Let $Z(t)=\operatorname{Tr}P_t$ in Perron normalization. On the finite circle of physical length D set $f_D(t)=\mathbb E_D\log p_t(X_0,X_t)$. This uses the convention of stopped-purity §2 and the antecedent by Magicalliuning credited there. For positive grid lengths $s,t,h$ with $s+t+h\le D$ the exact identity, including a coincident outer endpoint by the bridge convention, is

$$
 I(X_s;X_{s+t}\mid X_0,X_{s+t+h})
          = f_D(t)-f_D(t+s)-f_D(t+h)+f_D(t+s+h).                 \tag{M1}
$$

Under the endpoint conditioning the inner density is proportional to the three kernels on consecutive intervals divided by the combined kernel. Dividing by the product of the two marginals leaves the ratio $p_t p_{s+t+h}/(p_{s+t}p_{t+h})$. The same identity holds for the two end path pieces including their fine temporal links, by Markov conditioning. In general it is not the second difference of the unconditional mutual information on the circle, because the complementary arc would then be counted also.

Let $s=h$ fixed and consider grid multiples $jh$ in $[D/4,D/2]$. Convexity, monotonicity and $f_D(D/8)-f_D(D)\le\log Z(D/8)$ with inward rounding give

$$
 \sum_j I(X_h;X_{h+jh}\mid X_0,X_{2h+jh})
                \le C(h/D)\log Z(D/8).
$$

A finer single box comparison at fixed spatial width is available, but at $D\asymp R$ even the $CR^3$ trace bound gives mean conditional cost $O(h^2 R)$ over these placements. This is a spacetime total, not a local estimate conditional on extensive side information.

**What this controls.** On $D=2L$ consider the two arcs from $X_0$ to $X_L$, conditionally independent and identically distributed. Let A and B be bounded insertions near the initial and final endpoints of an arc, inside widths h. Denote by subscripts $+$ and $-$ the arc used, with time reversal in the negative copy. Then

$$
 \tfrac12\mathbb E_D[(A_+-A_-)(B_+-B_-)]
    =\mathbb E_D\operatorname{Cov}(A_+,B_+\mid X_0,X_L).
$$

Its absolute value is at most $\|A\|_\infty\|B\|_\infty\sqrt{2 I(X_h;X_{L-h}\mid X_0,X_L)}$ by Pinsker. For a common real slice function F at the two interior ends, in an orthonormal eigenbasis of the transfer this equals

$$
 \frac1{2 Z(2L)}\sum_{i,j}
      e^{-(L-2h)(E_i+E_j)}
      (e^{-2h E_i}-e^{-2h E_j})^2 |F_{ij}|^2 .
$$

Here B is located at $L-h$ on the positive arc. In fact the two terms in the difference are the correlations at $L-2h$ and L. The exponent in this identity counts both thermal legs; the factor vanishes for equal energies. A rare excitation can have a large thermal weight but very small pairing with every bounded slice observable of this kind.

**An obstruction to using (M1) as an upper bound on the pressure curvature.** The problem already occurs with two positive levels. On two states of stationary weights $\varepsilon,1-\varepsilon$ let $f$ be the real centered unit vector and $p_t(x,y)=1+e^{-tE}f(x)f(y)$. The kernel is strictly positive and the symmetrized matrix has eigenvalues $1,e^{-tE}$. At $D=2t$ put $x=e^{-tE}$. The exact antipodal second derivative is

$$
 f_{2t}''(t)=\frac{2 E^2 x\varepsilon(1-\varepsilon)}{1+x^2}
      \log\frac{[1+x(1-\varepsilon)/\varepsilon]
                   [1+x\varepsilon/(1-\varepsilon)]}{(1-x)^2},
$$

where D is held fixed during differentiation. To check this write $f_D(s)=\int p_s p_{D-s}\log p_s\,d\pi d\pi /Z(D)$. At symmetry, the first derivative of the product vanishes, and the term from the second derivative of the logarithm integrates to zero by $\int p_s p_s''=\int(p_s')^2$. The remaining term gives the displayed formula. Thus the conditional information curvature can vanish at fixed spectral contrast while $\partial_D^2\log Z(D)=E^2 x^2/(1+x^2)^2$ is unchanged. For fixed mesh increments the same vanishing follows directly since $f_D(s)$ differs, up to $O(\varepsilon |\log\varepsilon|)$ uniformly on compact interior s, from a function affine in s. The small stationary weight does not suppress the thermally occupied column, but conditioning on nearby rows reveals its identity. This is a check on the inference, not a proposed alternative microscopic model.

**Exact L² reconstruction in the stationary law.** Independently sample $(X,X')$ and $(Y,Y')$ with common law $\pi(dx)P_{2h}(x,dx')$. Then

$$
 \tfrac14\mathbb E|p_t(X,Y)-p_t(X',Y)-p_t(X,Y')+p_t(X',Y')|^2
               =Z(2t)-2Z(2t+2h)+Z(2t+4h).
$$

Expand in transfer eigenfunctions or use the semigroup law. Equivalently generate $X,X'$ independently at distance h from one stationary input and likewise $Y,Y'$ from another. The left side is the conditional squared norm of the component of $p_t$ orthogonal to the two additive marginals. Summing these costs at $t+jh$ with weights $j+1$ gives $Z(2t)-1$ at each finite regulator by Perron simplicity. The rare-state example shows why replacing the squared kernel cost by unweighted bridge information is unsafe. The likelihood factors here need control even on rare rows.

## Recovering the pressure by changing the target of an ordinary Wilson bridge

The previous obstruction arises because only the ordinary conditional information was kept. There is an exact positive change of law avoiding the need to bound a global likelihood ratio, even on rare columns. The full answer comes from a path martingale. This is different from revealing a prefix of the opposite wall in count-walls §5, though the latter's conditional oscillation argument applies to the single-coordinate costs below.

Take the physical circle $D=2L=T$, $m(x)=p_D(x,x)/Z(D)$, $q_x(y)=p_L(x,y)^2/p_D(x,x)$, all relative to $\pi$. Let x and $x'$ have independent law m. Use as reference $Q_x$ the first half of a Wilson bridge $x\to x$ in time D. For $0\le s\le L$ the observations through time s have the martingale

$$
 W_s=\mathbb E_{Q_x}\left[\sqrt{q_{x'}(X_L)/q_x(X_L)}\mid\mathcal F_s\right]
    =\sqrt{m(x)/m(x')}\,\frac{p_{D-s}(X_s,x')}{p_{D-s}(X_s,x)} .      \tag{M2}
$$

This follows by integrating the last half-arc, or by cancelling one factor at the opposite slice. At time zero it is the Hellinger affinity of $q_x$ with $q_{x'}$. At time L its squared mean-square norm is one. Consequently the **entire** desired exchange deficit is

$$
 d=1-Z(2D)/Z(D)^2
    =\mathbb E_{x,x'}\sum_j\mathbb E_{Q_x}(W_{j+1}-W_j)^2.           \tag{M3}
$$

The sum works for any refinement of the reveal, including observing one actual Wilson link at a time. In that case $W_j$ means the conditional projection of the terminal value. The normalized martingale $W_j/W_0$ is precisely the likelihood of observations under the D-bridge from x to $x'$ relative to the D-bridge from x to x. At each step let P, R denote the next-observation laws given the same observed past under those two respective bridges. Everything is a finite-dimensional Wilson conditional law.

For $c=\chi^2(R\Vert P)=\int (dR/dP)^2dP-1$, conditional variance of the increment is $W_j^2 c$ and the conditional second moment of $W_{j+1}$ equals $W_j^2(1+c)$. Thus for $\eta_j=c/(1+c)$,

$$
 d=\sum_j\mathbb E W_{j+1}^2\eta_j
   \le\sum_j\mathbb E W_L^2\eta_j
   =\sum_j\mathbb E_{\rm ind}\eta_j .                             \tag{M4}
$$

The inequality uses conditional Jensen and predictability of $\eta_j$. The law denoted by ind has a concrete description. Draw $x,y$ **independently** from m, draw $x'$ with density $q_y$, and run an ordinary L-bridge $x\to y$ to reveal the observations. Indeed $W_L^2$ replaces the terminal conditional law $q_x$ by $q_{x'}$ without changing the first half conditional on its extremities. Reversibility gives this equivalent sampling order. In (M4) there is no maximization over all endpoints and no unbounded change-of-law cost in the estimate. The two compared bridges for P and R still have time D, regardless of the half-arc used to reveal the past.

The exact weight multiplying $\eta_j$ under ind in the equality of (M4) can be retained. It is $W_j^2(1+c)/\mathbb E_{Q_x}(W_L^2\mid\mathcal F_j)$ in $[0,1]$. Also $\eta_j\le\tanh^2(\operatorname{osc}\log(dR/dP)/2)$. This follows by the sharp comparison of the first and second moments of a positive variable of bounded range, or integrating $(u-X)(X-v)\ge0$ for $v\le X\le u$. For a single revealed link the log-ratio derivative with respect to the link is a difference of conditional expected incident staple scores, with the remaining links integrated. A pointwise bound on a one-link energy is uniform in the total volume, but gives no decrease with D. At a spatially integrated reveal through time s, the compared future targets lie at physical distance at least L from the reveal, even when s approaches L.

The key distinction is the use of independently prepared endpoints in the estimate. With the two-level check above the thermal marginal of the rare row tends to $w=e^{-D E}/(1+e^{-D E})$. The ind path joins different rows with probability $2w(1-w)$, precisely the pressure deficit, even as the ordinary thermal path changes row with vanishing probability. One cannot replace the ind ensemble by the usual thermal path in (M4) and keep the result. A local upper estimate must therefore address an actual forced bridge or first quantitatively exclude this concentration of the thermal measure.

## Exact reduction to a local response between equally pinned layers

There is a stronger way to avoid forced endpoints. Only one ordinary Wilson circle, of twice the tested length, has to carry the local response. Preserve the notation D for the tested length. Set

$$
 v_y=p_{D/2}(y,\cdot)/\sqrt{p_D(y,y)},\qquad
 B_y=|v_y\rangle\langle v_y| .
$$

Each $B_y$ is a positive rank-one projector on $L^2(\pi)$. Under $y\sim m$ we have $\mathbb E B_y=P_D/Z(D)$, $\|\mathbb E B_y\|_{HS}=\sqrt{1-d}$. For any prefix z of observations of y write $B_z=\mathbb E[B_y\mid z]$, $r_z=\|B_z\|_{HS}\le1$. Use an observation that terminates in the whole y, for example successive original spatial links. Randomized channels are also allowed using independent replicas of the observation randomness. The Hilbert-Schmidt scalar product of two projectors is the square of the amplitude inner product, hence

$$
 m(y)m(y')\operatorname{Tr}(B_y B_{y'})
                 =p_D(y,y')^2/Z(D)^2 .
$$

This gives an exact law on the ordinary doubled circle. Place already revealed labels z at *both* times $0,D$. In that circle let $\mu_z(u,v)$ be the conditional law of the two next labels and let $\mu_z(u)$ also denote the common marginal. If $p_z(u)$ is instead the next-label law given z on the tested circle, then

$$
 \mu_z(u,v)=p_z(u)p_z(v)\frac{\langle B_{z,u},B_{z,v}\rangle}{r_z^2},
 \quad
 \mu_z(u)=p_z(u)\frac{\langle B_{z,u},B_z\rangle}{r_z^2}.
$$

For link labels choose the smooth densities given by the Wilson integrals, including on the diagonal. The expression $C_z(u,v)=\mu_z(u,v)/(\mu_z(u)\mu_z(v))-1$ is a positive semidefinite kernel by orthogonal projection away from $B_z$. Its integral operator on $L^2(\mu_z)$ is the conditional next-reading correlation minus the constants. Since $p_z(u)r_{z,u}=r_z\sqrt{\mu_z(u,u)}$, summing the norm gains gives

$$
 1-\sqrt{1-d}
  =\sum_j \mathbb E_{z\sim m}r_z
       \int \big(\sqrt{1+C_z(u,u)}-1\big)d\mu_z(u)
  \le\frac12\sum_j \mathbb E_{z\sim m} r_z\operatorname{Tr} C_z .   \tag{M5}
$$

This calculation inserts **only the identical already exposed prefix** at the two antipodes. It does not impose a complete boundary from an independent sample. The next reading is free, and the rank-one preparation comparison eliminates any penalty from the change of its marginal between the two circles. A spanning tree of links can again be read first with zero cost. Conditional covariance of a single gauge variant link vanishes if it can be rotated freely at one endpoint using gauges stabilizing the prefix.

### Continuous reveal and the exact local Wilson score

For any finite family of real readings $F(y)$ observe $z=sF(y)+W_s$ for independent standard Brownian motion. This parameter is the precision of a classical meter and does not change the transfer. With $L_z(y)=\exp[z\cdot F(y)-s\|F(y)\|^2/2]$, set $A=\mathbb E_m B_y L_z(y)$, $r=\|A\|_{HS}$ and $a(s)=\mathbb E_{z\sim N(0,sI)}r$. The quantities are finite for bounded readings at each cutoff. For a separating family such as the real and imaginary parts of the links, $a(0)=\sqrt{1-d}$ and $a(\infty)=1$ by posterior martingale convergence. Write $\langle\cdot\rangle_z$ for the doubled circle with positive weights $L_z(y)L_z(y')$ at its antipodes, and $d\nu_s=r\,dN(0,sI)/a(s)$. The heat operator $\partial_s+\tfrac12\Delta_z$ annihilates each matrix entry A. Applied to its norm it leaves the tangent-square term. Using the doubled circle as above yields

$$
 2(\log a)'(s)=\mathbb E_{\nu_s}\sum_i
      \operatorname{Cov}_{z}\left(F_i(y),F_i(y')\right),
 \qquad
 -\log(1-d)=\int_0^\infty
 \mathbb E_{\nu_s}\operatorname{tr} C_s\,ds,                         \tag{M6}
$$

where $(C_s)_{ij}=\operatorname{Cov}_z(F_i(y),F_j(y'))$ is positive semidefinite. The derivative formulas follow first in finite-rank projections, or directly in the Hilbert space of Hilbert-Schmidt operators since the initial projected family is bounded and the norm is strictly positive. Gaussian exponential bounds justify fixed-precision differentiation. For the raw links $\|F\|^2$ is constant and each site simply sees the same linear external matrix source on both layers, without a change to any intervening Wilson plaquette. On the right hand side of the estimate for the actual Wilson history one needs the integral before the ordered limits, and the numerical threshold is $\log(20/19)$.

The first derivative does not supply an upper bound at all strengths. For example let $g=\langle F(y)\rangle_z$, $V=\langle(F(y)-g)(F(y)-g)^t\rangle_z$ and $H=(F(y)-g)\cdot(F(y')-g)$. One obtains

$$
 2a''(s)=\mathbb E_{N(0,sI)} r\left[
          \operatorname{Var}_z H-\|V+C_s\|_{HS}^2
                      +\tfrac12(\operatorname{tr} C_s)^2\right].
$$

In fact the drift $\partial_s+\tfrac12\Delta+g\cdot\nabla$ acts on $\langle X\rangle_z$ by $\operatorname{Cov}_z(X,H)$ for a fixed random variable X independent of the meter. In differentiating the centered covariance one must subtract the product of first derivatives of g, which is the indicated squared norm. Even for a gauge invariant input the centered quadratic overlaps can activate new terms. A compact charge alone does not ensure concavity.

### A check on removal of the number of transverse sites

If a mark $D_{i,k}$ on spatial cell i and time k has Bessel bound A simultaneously over all i and $0\le k<M$, put $F_{i,k}=\mathbb E[D_{i,k}\mid Y_k]$ where $Y_k$ is the measured seam. Last-noise marks with zero conditional integral on independent disjoint cells have this property. For any square-integrable translated Hilbert-valued $G_k$ of $Y_k$, time stationarity gives

$$
 \sum_i\|\mathbb E G_0 F_{i,0}\|^2
 \le\frac{2A}{M}\|G_0\|_2^2+
       \frac{2A}{M}\sum_k \|G_k-G_0\|_2^2 .                        \tag{M7}
$$

Use Bessel on the common part over all $(i,k)$, then separately over i on each error. For the density-matrix martingale in (M5) a serious distinction arises. Centering $D_{i,k}$ by division by its latent local kernel gives its projection onto the **whole** observed seam with denominator $p(Y_{i,k}\mid Y_{-i,k})$. The corresponding projections onto successive prefixes have denominator $p(Y_{i,k}\mid Y_{<i,k})$ instead. For the latter, the test against the unprojected mark must be the projected martingale difference at i, not the common $G_k$. A stable full test can have unstable prefix differences. In the example of a common unbiased sign observed with error probability $p\in(0,1/2)$ independently on all sites and times, a full layer estimates the sign with vanishing error as the width grows, whereas the first prefix estimate tends to $(1-2p)Y_{1,k}$. Its variance of the difference from a second layer stays $8p(1-p)(1-2p)^2$. This identifies a precise limitation on the Bessel argument, without introducing such a sign into the Wilson family.

## Whole-section estimate on the actual isotropic Wilson action

This section uses the complete action. It identifies the collective observable in which any surviving pressure must reside and gives its rate-one single-link form bound with **no power of the section cardinality** in the principal term. It does not exclude that observable.

### A Gaussian transfer factor and temporal continuity

Use the usual action $\beta\sum_p(1-\Re\operatorname{Tr}U_p/3)$ and let $b=\beta/3$. Regard a complex matrix as a real vector in 18 dimensions, and use $U\cdot V=\Re\operatorname{Tr}(U^\dagger V)$. For one kinetic bond

$$
 e^{b U\cdot V}=\int
 e^{\sqrt b z\cdot U-b\|U\|^2/2}
 e^{\sqrt b z\cdot V-b\|V\|^2/2}\,d\gamma(z)
$$

with standard Gaussian $\gamma$. The scalar $e^{-\beta}$ for the plaquette is carried separately. As in count-walls (1)–(2), include the spatial half-weights and average site gauges separately at the two ends of the resulting factor. This is equivalent to the original temporal-link integration by simultaneous gauge invariance of the Gaussian inner product. The transfer K is $FF^*$ and the new Gaussian transfer is $F^*F$, with the same nonzero spectrum including multiplicities. Write $Y_j$ for successive Gaussian walls in the corresponding periodic Markov representation. Equivalently sample the actual Wilson history first. For each cut use the common initial frame with the second spatial slice transported through the cut by the time links. Apply an independent common Haar site gauge to both ends. In these frames draw, independently over links and cuts,

$$
                   Y_{j,e}\sim N(\mu_{j,e},I),\qquad
                   \mu_{j,e}=\sqrt b\,(U_e+V_e).
$$

This is also seen directly by completing the square. A gauge in the common frame acts by orthogonal transformations on the Gaussian links. All the amplitude projectors below are invariant under these wall rotations. The common frame can therefore be fixed when studying the projector or its average. At each finite cutoff the Gaussian kernels are strictly positive with absolute log growth at most linear in the Gaussian arguments up to fixed constants after endpoint normalization. The entropy identities thus follow by integration or by truncating the Gaussian tails.

Write $P_t$ for the Perron transfer in these wall coordinates, $m(y)=p_D(y,y)/Z(D)$, and $B_y$ for the rank-one projector above. On the D-circle,

$$
 \mathbb E B_{Y_0}=P_D/Z(D),\qquad
 \mathbb E\|B_{Y_0}-\mathbb E B_{Y_0}\|_{HS}^2=d.
$$

For grid shifts h through $D/4$, with even h in mesh units if needed for half-powers,

$$
 \mathbb E\|B_{Y_0}-B_{Y_h}\|_{HS}^2
  \le C\log\frac{Z(D-h)}{Z(D)}
  \le C\frac hD\log Z(D/2).                                       \tag{W1}
$$

Indeed, let $v_{l,y}=P_{l/2}(y,\cdot)/\sqrt{p_l(y,y)}$ and take $l=D-h$. On the D-circle the expectation of the negative log overlap of $v_{l,Y_0}$ and $v_{l,Y_h}$ is $\mathbb E\log p_l(Y_0,Y_0)-f_D(l)$ by the complementary arc. By monotonicity of $f_D$, this is at most $\mathbb E\log[p_l(Y_0,Y_0)/p_D(Y_0,Y_0)]\le\log[Z(l)/Z(D)]$. Also $v_{D,y}$ is obtained by applying the positive contraction $P_{h/2}$ to $v_{l,y}$ and normalizing. The original and normalized vectors have inner product at least the norm before normalization, $\sqrt{p_D(y,y)/p_l(y,y)}$. Apply $1-x\le-\log x$, the squared triangle inequality and the elementary continuity of the rank-one projector. The last inequality uses convexity of $\log Z$.

Let $H(\mu)=\int B_{\mu+z}\,d\gamma(z)$ and use the exact predictors of one chosen cut. Conditional on the original raw fields and frame choices, the current Gaussian wall is independent of the wall two steps away. The latter is a permissible comparison predictor after that other wall is also given, with no change to the best mean of the current projector. Therefore (W1) gives

$$
 \mathbb E\|B_Y-H(\mu)\|_{HS}^2\le C\frac aD\log Z(D/2),\qquad
 \mathbb E\sum_i\|\partial_{\mu_i}H(\mu)\|_{HS}^2
               \le C\frac aD\log Z(D/2).                           \tag{W2}
$$

The second claim uses Bessel on the centered Gaussian coordinates, conditionally, for the Hilbert-valued variable in the first. Indeed the derivative equals its inner product with that centered noise. The first claim already bounds **all** nonconstant orthogonal Gaussian components in aggregate. For one raw spatial link the derivative of its mean has norm $\le\sqrt b$ in the matrix metric. A temporal link changes at most six such means with the same individual bound. Each mean uses only four raw links. Cauchy and counting, now with bounded local multiplicity, give for the whole raw-link gradient

$$
 \mathbb E\sum_e\|\nabla_e H\|^2
                      \le C\beta\frac aD\log Z(D/2).               \tag{W3}
$$

An independent rotation of the Gaussian frame leaves $B_Y$ unchanged because its transfer factors are site-gauge averaged. Thus H is a gauge invariant function of the Wilson links alone on the cut, its two spatial sections and the temporal links between them. The estimates use the unmodified action.

For bounded f use the one-link estimate (2) of [full-link-comparison](../full-link-comparison.md), with exceptional cost $C_\varepsilon e^{-(7.20-\varepsilon)\beta}\|f\|_\infty^2$, in place of (W5)–(W6); the stationary-point analysis is [rare-staples §1](../rare-staples.md).

### Consequence for the complete rate-one bath

Let $\mathscr E(f)=\sum_e\mathbb E\operatorname{Var}_e f$ on the actual four-dimensional Wilson box. The operator-valued H of (W2) has norm at most one and uses $O((D/a)^3)$ links. Equations (W3), (W5), (W6) prove on the tested geometry

$$
 \mathscr E(H)\le C\frac aD\log Z(D/2)
     + C(D/a)^3\exp[-5.2\beta+C(1+\log\beta)] .                   \tag{W7}
$$

The last term is $o_D(a)$ in the mesh limit on the stated returning coupling. In particular a nonzero exchange deficit at fixed D survives in a gauge invariant function of these two sections with total one-link cost $O_D(a)$, regardless of the growing section size.

For $0<r\le D/4$ fixed, average H over $M\asymp r/a$ disjoint even translates of its cut inside width r. Call the result $H_r$. By (W1)–(W2)

$$
 \|H_r-B_{Y_0}\|_2^2\le C(r/D)\log Z(D/2),\qquad
 \mathscr E(H_r)\le C\frac{a^2}{rD}\log Z(D/2)+o_{r,D}(a^2).       \tag{W8}
$$

The last claim uses disjointness of the touched raw links, hence a single varying summand in each conditional variance. At fixed D the known fixed-positive-period comparison bounds $\log Z(D/2)$ uniformly under the common-geometry assumptions. Any fixed positive lower bound on d thus produces, on that extraction, a centered trial family of nonvanishing variance at cost $O_D(a^2)$ by taking r sufficiently small and fixed. A scalar trial with no greater Rayleigh quotient exists by summing components. These are **upper** estimates on the physical predictor's auxiliary cost. They do not prove a positive lower bound for heat-bath movement, nor do they license substituting this auxiliary gap for the Wilson energy gap. Their use is to separate the coherent part of any obstruction to the physical purity bound from the many fresh noises of one section.

On a fixed physical torus, outside probability o(1) every one-link conditional law has Poincaré constant at most C/β ([rare-staples](../rare-staples.md), first estimate, exponent 4.99590>4.84). This does not tensorize over adjacent links and volume growth cannot be taken first. (W1)–(W3) and (W7)–(W8) do not depend on these constants. Auxiliary motion at the bare squared-mesh rate can fail ([clock-obstruction §6](../clock-obstruction.md)).

## A uniform lower estimate on the adjoint covariant gradient

Take the actual fundamental SU(3) Wilson measure on an admissible periodic four-box of fixed physical sides and use the native mesh. For any choice of $d\in\{2,3,4\}$ coordinate axes let

$$
 D_\nu\xi(x)=\operatorname{Ad}_{U_{x,\nu}}\xi(x+\hat\nu)-\xi(x)
$$

on the associated d-dimensional layers. For any fixed M, except for probability $O_M(a^M)$,

$$
        \sum_{x,\nu=1}^d |D_\nu\xi(x)|^2
                      \ge \frac{c_M}{\beta}\sum_x |\xi(x)|^2,      \tag{C1}
$$

simultaneously on every such layer, for **all** adjoint site vectors, including vectors chosen after seeing the entire field. Norms on $\mathfrak{su}(3)$ are from $-\operatorname{tr}$. This estimate is about the gauged scalar Laplacian. It does not transfer by operator ordering to the magnetic Hessian or the physical Hamiltonian.

### A finite conditional anchor

For an arbitrary one-link Wilson conditional $p(U)\propto e^{\beta f(U)}$ the first two derivatives of f are uniformly bounded. Integration by parts gives $\int p|\nabla\log p|^2=-\beta\int p\Delta f\le C\beta$. Thus the set of baselines with $|\nabla\log p|\le C_0\sqrt\beta$ has mass at least one half. For any such baseline, every point at distance $\le t=\beta^{-1/2}$ has density at least a constant times the baseline density, by the Hessian bound. It follows that p dominates, with a fixed factor independent of the exterior, the distribution obtained by drawing a baseline under p restricted and normalized to this set and then multiplying on the right by $\exp(tZ)$ for Z uniform in the unit algebra ball. Indeed the small-ball density is $\le Ct^{-8}$ and all baselines producing a given point lie in a ball of Haar measure $\le Ct^8$. Both conclusions persist under any fixed left and right translations or inversion.

Fix $k>8$, for instance 12. At an anchor x take k plaquette loops in the first two axes, with stems from x along the first axis to $x+3j\hat 1$, $1\le j\le k$. Use the far first-axis edge of each square (offset $\hat 2$ from the stem) as the fresh link. These k edges appear in no common plaquette pairwise and do not occur on the stems. Conditioned on all other links, their laws are independent. The based holonomies $H_i$ are independent translates of those links or their inverses. With a fixed strictly positive conditional probability they can be sampled as $G_i\exp(t Z_i)$ for arbitrary fixed baselines $G_i$ and fresh independent unit-ball draws. Uniformly in the baselines, with probability at least one half on this branch,

$$
             \sum_{i=1}^k |(\operatorname{Ad}_{H_i}-I)u|^2
                                  \ge c t^2 |u|^2
                       \quad(u\in\mathfrak{su}(3)).                \tag{C2}
$$

For details write $A_i=\operatorname{Ad}_{H_i}-I$, $A_i^0=\operatorname{Ad}_{G_i}-I$. For a fixed unit vector u there is a unit X with $|[X,u]|\ge c_0>0$ uniformly by compactness and trivial Lie algebra center. The component of $A_i u$ in the unit direction of $\operatorname{Ad}_{G_i}[X,u]$ has derivative in the X-coordinate of $Z_i$ at least $c_0 t/2$ uniformly for small t. Slicing the unit ball gives $\Pr(|A_i u|\le 2\epsilon t)\le C\epsilon$. A naive t-dependent net is unnecessary. Put

$$
                N(v)^2=|v|^2+t^{-2}\sum_i|A_i^0 v|^2 .
$$

A unit vector violating (C2) at $c=\epsilon^2$ has $N(v)\le C_k$ by $\|A_i-A_i^0\|\le Ct$. The deterministic set of unit vectors with this bound has an $\epsilon/C'_k$ net in the N-norm of size at most $(C''_k/\epsilon)^8$ by Euclidean packing in that norm. The map $v\mapsto(A_i v)_i$ has norm $\le C'_k t$ from this norm. A violation implies that a net point meets all k of the indicated small-ball events. Their union costs at most $C_k\epsilon^{k-8}$, below one half for a fixed sufficiently small $\epsilon$. This proves (C2). The full conditional success probability at an anchor is therefore bounded below by a fixed $p_0>0$.

### Covering the actual full torus

Select regularly spaced anchors with disjoint fixed neighborhoods and all fresh edges pairwise free of common plaquettes. In a native box of side l there are at least $c l^d$ such anchors with stems inside for l large. Condition on all other links. The success events use disjoint fresh lists and are conditionally independent, so with probability at least $1-\exp(-c' l^d)$ a fixed fraction succeed. This exponential estimate follows immediately from the product bound on the moment of minus the count. Tile every layer by boxes of side between $l$ and $2l$ for $l=\lceil(A_M\beta)^{1/d}\rceil$. At most $C_D a^{-4}$ boxes are used over all orientations and layers. Taking $A_M$ large, the simultaneous failure probability is $O_M(a^M)$ by the actual asymptotic $\beta/\log(1/a)\to\kappa$. No volume limit is taken before the mesh estimate.

On each successful anchor, parallel transporting along the stems and loops gives by (C2) and Cauchy

$$
             |\xi(x)|^2\le C\beta
                 \sum_{e\text{ in its paths}} |D_e\xi|^2.
$$

The anchors have disjoint neighborhoods. On each box Q, the ordinary scalar Poincaré inequality on $|\xi|$, with $||\xi_y|-|\xi_x||\le |D_e\xi|$, yields

$$
        \sum_Q |\xi|^2 \le C\sum_{x\text{ successful in }Q}|\xi(x)|^2
                              + C l^2\sum_{e\subset Q}|D_e\xi|^2 .
$$

Indeed expand about the mean of $|\xi|$ and bound its square via the positive density of successful anchors. The usual $Cl^2$ bound follows by coordinate paths and Cauchy or tensorization. Since $l^2\le C_M\beta$ in all stated dimensions, summation proves (C1). The argument is uniform over the remaining frozen links when working in a single plane. No statement about a derivative of a conditional normalization has entered.

## The normalized physical predictor itself forces cancellation

This result does not assume a thermal trace bound, use a soft phase indicator, or appeal to an auxiliary rate as a physical excitation. It works on the returning Wilson cube and directly on the measured stress increment of directional (1). In particular it survives removal of the zero eigenspace from a diffusion restricted to the next physical interior.

Use the open interior $I=(-jh-h,R/2+jh+h)$ with the boundary spatial links fixed in its exterior. Let $A_I$ be the nonnegative Wilson diffusion on all links of this interior, including the incident temporal links as in directional. For $0\le u\le h$ let $G(u)$ be the conditional mean of the same original $D_\star$ given the exterior at depth $jh+u$. Write

$$
 L_u=\|G(0)\|^2-\|G(u)\|^2,\qquad
             g=G(0)-G(h),\qquad \|g\|^2=L_h.
$$

The literal test is inside every cut on the fine tails by slices §1. All estimates at finite cutoff require only square integrability. The possibly divergent unsmeared norm will not enter.

Interleave the raw spatial slices and the Gaussian transfer cuts of (W1). This gives a Markov specification at half-steps with the original Wilson marginal. In more detail one can keep the intermediate gauge frames giving the separately averaged factors F. At a cut exposing only the Gaussian wall the auxiliary frame variables on the two sides are integrated **separately**; the temporal link of the cut is their relative gauge. At a cut on an ordinary spatial slice all frame variables in the integrated interval can be discarded to recover the ordinary Wilson interval. This gives nested exteriors including the complete ordinary layers when they lie outside, and only the appropriate half-layer at an intermediate cut. The off-cut data of $D_\star$ can use the original temporal links. The exterior means at raw cuts are unchanged and the exterior mean $G((m+1/2)a)$ at a Gaussian cut is a function of its two Gaussian walls. Positivity or smooth-density approximation allows this argument for square-integrable readings.

Use the expectation $H_m$ of that half-step mean given the **entire original raw field**. It is the independent Gaussian average as in (W2) applied to the two walls together, with no remaining gauge-frame dependence. The squared prediction error of this Gaussian average is at most

$$
  \mathbb E\operatorname{Var}(G((m+1/2)a)\mid\text{raw})
       \le\|G(ma)-G((m+1/2)a)\|^2\le L_{(m+1)a}-L_{ma}.
$$

The first bound tests with the original raw mean. Conditional Bessel and the Jacobian of the two means now give

$$
              \mathscr E_{\rm diff}(H_m)
                      \le14 b (L_{(m+1)a}-L_{ma}),\qquad b=\beta/3.
$$

Indeed, the mean derivative at a link is the sum of its two spatial contributions times $\sqrt b$ and its temporal endpoint difference times $\sqrt b$. The spatial part has operator norm at most $\sqrt{2b}$; the temporal part at most $\sqrt{12b}$ by counting six spatial incidences and the two terms in a difference. Their input variables are disjoint. The cut pair is well separated for the fixed depths in question. No derivative of the raw test or conditional density on the rest of the cylinder is taken.

For $r=Ma\le h$ average $H_m$ over $0\le m<M$ to get $H_r^{\rm av}$. Each raw link appears in at most two cuts. By nesting and contraction onto the raw field,

$$
 \|H_r^{\rm av}-G(0)\|^2\le L_r,\qquad
 \mathscr E_{\rm diff}(H_r^{\rm av})
                          \le 28 b L_r/M^2 .                       \tag{P1}
$$

This has no external period price. At each finite cutoff the kernel of $A_I$ is precisely the exterior functions, by positivity of the finite conditional density and connectedness of the product group. The projection of $G(0)$ there is $G(h)$. Thus for $P_\tau=\mathbf1_{(0,\tau]}(A_I)$,

$$
 \|(1-P_\tau)g\|\le
             \sqrt{L_r}\left(1+\sqrt{28b/(M^2\tau)}\right).         \tag{P2}
$$

Use the complement above $\tau$ on $G(0)$ for the proof, and approximate it by (P1). Excluding zero is essential.

For any fixed physical grid displacement $0<r\le h$, charge-through-seam §§4–5 gives the ordered limit

$$
 \frac{L_r}{L_h}\longrightarrow
 \frac{\int e^{-2jhE}(1-e^{-2rE})d\pi_h(E)}
      {\int e^{-2jhE}(1-e^{-2hE})d\pi_h(E)} .
$$

Here translating the endpoint replaces both positive spectator placements by their shifts by r and moves the far antipode by the corresponding fixed displacement. This is the same use of the arbitrary grid placements in §4 and the displacement statement after (9). The denominator is positive at every fixed depth. The last ratio decreases in j, by tilting the increasing function $(1-e^{-2rE})/(1-e^{-2hE})$ to lower energies. Its supremum over j thus tends to zero as $r\downarrow0$, by dominated convergence at $j=0$. In particular, for every $\epsilon>0$ one may take r on the fixed grid union so small that

$$
 \sup_{j\ge0}\mathcal U\,
 \frac{\|(1-P_{28b(a/r)^2})g\|^2}{\|g\|^2}\le\epsilon .             \tag{P3}
$$

Each ordered limit precedes the supremum. The point is spectral tightness with **the same clock multiplier at each depth**, directly for the nonzero directional loss. A rate much smaller than this clock is compatible with (P3). Under the extra hypotheses in clock-obstruction one already expects collapse at this clock for the full matched means.

### Horizontal derivative and the coefficient of the curvature term

Let f lie in this nonzero spectral window, for instance $P_\tau g$. Work only on the active links I, extending the vector $v_e=d_e f$ by zero elsewhere. Here $d_e$ is the orthonormal Lie gradient for the variation $e^{uX}U_e$. Product Haar and conditional elliptic regularity justify the following identities, or first take smooth finite spectral combinations on each fibre and pass by graph approximation. Gauge invariance holds for $P_\tau g$ since the generator commutes with site gauge transformations. At every vertex strictly inside I, $D^*v=0$ by gauge invariance under variation of the incident active links. At either frozen boundary a separate qualification is necessary, given below.

The weighted Bochner formula is

$$
 \|A_I f\|_2^2 = \mathcal W + b\,\mathbb E\sum_p Q_p(v),\qquad
 \mathcal W=\mathbb E\sum_{e,a,e'} |X_{e,a}v_{e'}|^2
       =\|\nabla_I^2 f\|_2^2+\tfrac32\|v\|_2^2 ,                   \tag{C3}
$$

where $X_{e,a}$ are the invariant orthonormal coordinate fields, both derivative indices in I. The antisymmetric frame torsion square on a gradient is the Ricci contribution $C_{\rm adj}/4=6/4$ in this metric. This follows by splitting the frame second derivatives into symmetric and antisymmetric parts, using $[X_a,X_b]=-X_{[a,b]}$ for left multiplication on the link and $\sum_a|[t_a,u]|^2=6|u|^2$. The potential is $b\sum_p(3-\Re\operatorname{Tr}U_p)$.

For an oriented face with axes i,j at x write $P=U_p$, $a_0=v_i(x)$, $b_0=T_i v_j(x)$, $c_0=T_j v_i(x)$, $d_0=v_j(x)$ in the common frame, $C=a_0+b_0-c_0-d_0=D_i v_j-D_j v_i$, $\Phi=(P-P^\dagger)/2$. The symbols $a_0,b_0$ here denote tangent entries, not the mesh or running coefficient. The exact action Hessian is

$$
 Q_p=-\Re\operatorname{Tr}P C^2+
   \langle\Phi,[a_0,b_0]+[c_0,d_0]-[c_0+d_0,a_0+b_0]\rangle .      \tag{C4}
$$

Indeed the varied holonomy is $e^{ta_0} e^{tb_0}P e^{-tc_0}e^{-td_0}$. Move P first in the trace and expand the remaining four exponentials twice in their cyclic order. Pairing with a commutator automatically drops the trace part of $\Phi$.

The exact lattice identity of spatial-spectrum §1, here with all four directions, gives

$$
 \sum_p |C|^2=\sum_{i,j,x}|D_i v_j|^2-\|D^*v\|^2+
               2\sum_p\langle b_0,(\operatorname{Ad}P-I)c_0\rangle .
$$

For each unordered pair use $T_iT_j=\operatorname{Ad}P\,T_jT_i$ to evaluate $\langle v_j,[T_j,T_i^*]v_i\rangle$. Hence for

$$
 R_p=Q_p-|C|^2+2\langle b_0,(\operatorname{Ad}P-I)c_0\rangle
$$

we have the full signed equality

$$
 \|A_I f\|^2 =
 \mathcal W + b\,\mathbb E\|Dv\|^2+
       b\,\mathbb E\left(\sum_p R_p-\|D^*v\|^2\right).             \tag{C5}
$$

At $b_0=d_0$, $c_0=a_0$ the linear curvature contribution in (C4) is $2\langle\Phi,[a_0,d_0]\rangle$, and the commutator adds the same, hence the factor **four per unordered face**. In general the error from this leading expression is bounded by

$$
 C'\left( |P-I| (|D_i v_j|+|D_j v_i|)\sum_{e\subset p}|v_e|
                  +|P-I|^2 \sum_{e\subset p}|v_e|^2\right).
$$

It is unjustified to drop this error on the scale of the signed residual. In (C5), $D$ acts covariantly on each component of the vector. The divergence term can live on the two boundary slices because only the interior links are differentiated. It cannot be set to zero solely by invariance of f under the simultaneous action on the frozen boundary variables.

For $\tau=28b(a/r)^2$, (P3) gives a family of gradients carrying arbitrarily nearly the entire measured loss, with zero conditional constants removed, such that

$$
   0\le 1+
 \frac{b\,\mathbb E(\sum_p R_p-\|D^*v\|^2)}
      {\mathcal W+b\,\mathbb E\|Dv\|^2}
       =\frac{\|A_I f\|^2}{\mathcal W+b\,\mathbb E\|Dv\|^2}
       \le\frac23\tau .                                             \tag{C6}
$$

This isolates the cancellation for the restricted variations. For full-torus variations there is an exact version with no boundary term, as described next.

### The full gradient carries the actual cancellation without a boundary term

Apply (P1) separately to $G_j$ and $G_{j+1}$, now with the **full** Wilson generator A. For $g=G_j-G_{j+1}$ the scalar mean is zero, so projection onto $(0,\tau]$ drops no constant. The squared error is bounded by

$$
 \|(1-\mathbf1_{(0,\tau]}(A))g\|^2
     \le\left(1+\sqrt{28b/(M^2\tau)}\right)^2
                  \left(\sqrt{L_{j,r}}+\sqrt{L_{j+1,r}}\right)^2.
$$

The second loss is no larger in the ordered limit by the same spectral tilt. Thus (P3) holds on taking the ratio target four times smaller. In (C5)–(C6) use $f=\mathbf1_{(0,\tau]}(A)g$. Now $D^*v=0$ everywhere, since gauge invariance is an identity of the complete function and all incident variables are active. In particular

$$
   0\le1+\frac{b\,\mathbb E\sum_p R_p}
              {\|Xv\|_2^2+b\,\mathbb E\|Dv\|^2}
                   \le\frac23\tau .                                \tag{C7}
$$

This holds on the original physical loss class after an arbitrarily accurate spectral projection in the sense just stated. It is not necessary to assume a zero auxiliary-clock limit or to construct special upper-tail columns. The ratio for the exact signed remainder is forced by the Ward-connected physical class itself. The test thus rules out a uniform fractional absorption of that remainder, even after restricting to these gauge-invariant gradients. A still smaller residual, or a mechanism at a collective spatial scale, would require a different estimate.

### No exception probability is necessary for the adaptive adjoint bound

For any smooth adjoint-valued collection $J_{x,\mu}$ on the full Wilson histories there is an integrated estimate

$$
 \mathbb E\|J\|^2\le C_\delta\beta\,\mathbb E\|D J\|^2
                   +\delta\beta^{-1}\,\mathbb E\|XJ\|^2,            \tag{C8}
$$

with any fixed $\delta>0$ for large $\beta$. This works at every volume with room for the fixed stencils. It includes fully adaptive fields with no bound on their maximum or on their density relative to the ambient law. It also works in a single spatial plane or layer, with derivatives on its selected links and the full physical measure.

At each site x use the k fresh links of (C2) and freeze all other variables. In **every** ball of radius $t=\beta^{-1/2}$ in their product group, the set where their anchored holonomies have lower singular bound below $\eta t$ has Haar fraction $\le C_k\eta^{k-8}$. This follows from the translated unit-ball proof of (C2), using a containing product of balls and the uniform bounded volume ratio at fixed k. For a component $J_x$ of J take $q=J_x\sqrt p$ in these coordinates, where p is the conditional density. The local scaled Sobolev inequality in dimension $m=8k$ and Hölder give on a radius-t ball B

$$
 \int_{B\cap\mathrm{bad}} |q|^2
   \le C\eta^{2(k-8)/m}\left(\int_B |q|^2+t^2\int_B|Xq|^2\right).
$$

Use a bounded-overlap cover and

$$
 \int|Xq|^2\le\int |XJ_x|^2 p+C_k\beta\int |J_x|^2p .
$$

The latter follows by transforming the positive weighted energy as in the one-link estimate, since the total second derivative of the Wilson action on these k links is bounded by $C_k\beta$. Choose $\eta$ small so the terms containing the unweighted norm cost less than half and the derivative terms fit the prescribed $\delta$. On the good set transport around the k loops starting at x as in (C2). The bound there is $C_\eta\beta$ times the squared covariant differences along the fixed paths. Sum over x with their finite overlap to give (C8). Thus the positive derivative cost in (C7) really is present. The cancellation cannot be attributed to an unproved bound on the probability law tilted by the gradient.

### A contribution from gauge directions to the Hessian norm

For a gauge-invariant full-torus gradient v, the covariant Hessian applied to the vertical vector $V_\omega(x,i)=\omega_x-T_i\omega_{x+i}$ is the field

$$
          (\nabla_{V_\omega} v)_{x,i}
                =\tfrac12[\omega_x+T_i\omega_{x+i},v_{x,i}].
$$

Here $T_i\omega_{x+i}$ denotes transport to x in this formula. Differentiate equivariance to get the frame derivative $[\omega_x,v_{x,i}]$, then subtract half the commutator with $V_\omega$. For the value on edge e choose $\omega$ equal to an orthonormal basis vector at x and its transported copy at the other endpoint, and zero elsewhere. The vertical input norm squared is 14 in four dimensions, since the link itself has zero variation and the other fourteen incident edges see just one unit endpoint. At a fixed e these eight inputs are mutually orthogonal. Bessel on the rows giving the Hessian output at e, then summation, yields

$$
                   \|\nabla^2 f\|_2^2\ge\frac{6}{14}\|v\|_2^2 .
$$

The inputs may vary with the output edge because the Hilbert-Schmidt norm sums the squared norms of individual rows. Hence $\mathcal W\ge(27/14)\|v\|^2$ in (C7), improving its last factor from $2/3$ to $14/27$. The metric and the Lie-gradient orientation enter both coefficients. This positive gauge-frame term does not escape the signed cancellation.

In the static-surface section read “the one in (C13)” as the four-dimensional link-diffusion coefficient $9/(8\pi^2)$ per unit logarithm, that is $9/22$ of $b/\log(1/a)$. The derivations (C9)–(C13), (V1)–(V3) and (H1)–(H8), on the normalized gradient of a slow link-diffusion vector, close a route: on flat roots with $W+K$ bounded, (C7) needs a signed cancellation of at least $48g_4$, and the scalar-predictor Jacobian terms allow the sign opposite to frame averaging, so no rate bound follows ([calculation](https://github.com/arivero/ym-gap/blob/c449cd97ba747698896aa2d083cde789a889be26/notes/wilson/pressure-and-transport.md?plain=1#L868-L1349)).

## The physical translation direction in Wilson variables

Use $b=\beta/3$, $S=\sum(3-\Re\operatorname{tr}P)$, and the metric $-\operatorname{tr}$ throughout. The following identities are finite-cutoff identities. Only the subsequent identification of a *separated* physical charge uses the hierarchy.

Cut at time zero with central spatial slice X. Write $W(X)=\sum_{p\text{ spatial}}(3-\Re\operatorname{tr}P)$ and $A_e=(XW)_e$ for its link gradient in the left-variation frame. In this section X inside a derivative denotes the invariant derivative, as distinguished from the slice variable by its argument. Let $\Phi(P)$ be the traceless skew-Hermitian part of P. Transport both neighboring slices into the central frame with the temporal links. For a spatial bond e with central value U and transported past and future values $U_-,U_+$ set

$$
          E_+=\Phi(U_+ U^\dagger),\quad
          E_-=\Phi(U U_-^\dagger),\quad V_e=(E_++E_-)/2 .
$$

Thus the future transfer leg has central logarithmic derivative $b(E_+-A_e/2)$ and the past leg $b(-E_--A_e/2)$ before integrating the temporal links. This uses precisely the Wilson activity split into the two equal spatial parts. The temporal links are included in each conditional average below.

### A calibrated commutator with a diagonal counterterm

Write $s(P)=1-\Re\operatorname{tr}P/3$, $C_F=8/3$, and set

$$
       \phi(P)=-\frac b2|\Phi(P)|^2+\frac{C_F}2\Re\operatorname{tr}P.
$$

For a real spatial test c let $c_e$ be the average at the two ends of e and $c_p$ the average at the four spatial corners of p. Consider the following self-adjoint slice insertion on smooth functions:

$$
 \mathcal H_c=
   \sum_{e\text{ spatial}}c_e
       \left(-\frac{\Delta_e}{2b}-\frac b8|A_e|^2\right)
       +\sum_{p\text{ spatial}} c_p[-\phi(P)-\kappa s(P)] .          \tag{T1}
$$

The Laplacian here is nonpositive Haar Laplacian. This operator is not by definition the logarithm of the transfer. With the future wavefunction as bra and the past wavefunction as ket, its commutator with an ordinary smooth multiplication f is represented exactly by

$$
                    \sum_e c_e\langle X_e f,V_e\rangle .            \tag{T2}
$$

Indeed the matrix element of the kinetic commutator is the integral of $df$ paired with the future derivative times the past wavefunction minus the past derivative times the future one, divided by $2b$. The magnetic drifts cancel at each e. This is valid for exterior spectator insertions on either side outside the incident transfer steps, or with any fixed additional cut data. The diagonal terms in (T1) drop out.

As an insertion **alone** between the same two legs, (T1) equals

$$
      \sum_e\frac{c_e}2\left[\phi(U_+U^\dagger)+\phi(U U_-^\dagger)\right]
              +\sum_{p\text{ spatial}}c_p[-\phi(P)-\kappa s(P)] .   \tag{T3}
$$

To check the coefficient, average the Haar kinetic differentiation at either leg. The derivatives of $\pm E_\pm$ in their contracted components equal $-C_F\Re\operatorname{tr}P_\pm$ by the fundamental Casimir. Beyond the first term of (T3), before the diagonal subtraction the result per link is

$$
       \frac14\Delta_e W-\frac b8 |A_e|^2+
                        \frac b4\langle E_+-E_-,A_e\rangle.
$$

Integrating by parts in the central U gives
$\mathbb E\langle E_+-E_-,A_e\rangle=\mathbb E[|A_e|^2-\Delta_e W/b]$
against any such exterior tests. This leaves $b|A_e|^2/8$, canceled by (T1). The integration is separate for each e, so no derivatives of c are incurred. One must not use this substitution inside a product with another central multiplication without including its derivative. Equation (T2) retains precisely that contact.

After collecting c at each vertex, the resulting density is the difference of the spatial and temporal incident averages of $-\phi$, minus $\kappa$ times the spatial average of s. In the first difference the scalar and constant channels cancel by the hypercubic representation. The leading nonunit coefficient of $-\phi$ is $(\beta+3C_F/2)s$ with a discrepancy of order $b\|P-I\|^4$ near the identity. Under the high-order section and signed-discrepancy assumptions in [scale-insertion](scale-insertion.md), the traceless stencil therefore has the same limit as the corresponding one with $\beta s$: equivalently use the smooth class function $|\Phi|^2/6$ in the horizon-four section, which has the identical radial symbol. The residual $O(1)$ coefficient has vanishing traceless limit. The spatial term $-\kappa s$ contributes half the all-plane scalar, because the traceless part has coefficient $O(1/\beta)$ of its calibrated normalization. With $a^{-4}\sum s\to-\Theta/(2\kappa)$ this supplies $\Theta/4$. Thus $a^{-1}\mathcal H_c$ at separated placements represents the same spatially smeared $T^E_{44}$ in the ordered limits, modulo constants. This conclusion needs the common field coordinates, hierarchy and displacement estimates of that source calculation. The passage to a full-space charge requires the independent spatial-cutoff control of charge-through-seam. In particular it would be invalid to invoke separated support to give a value to an arbitrary coincident commutator.

### Signed magnetic error and transfer telescope

For the unweighted cut write $\mathcal H=-\Delta/(2b)+U_0(X)$, and now write U and Y for successive slices put in a common frame. Their spatial gradients are A and $A'$. With $E=\Phi(YU^\dagger)$ componentwise, define

$$
 \mathcal R(U,Y)=\tfrac12\langle E,A+A'\rangle-W(Y)+W(U),\qquad
 C(X)=U_0(X)+\tfrac14\Delta W(X)-\tfrac b8\|XW(X)\|^2-bW(X).
$$

A direct differentiation of the two ends of the one-step transfer gives its commutator kernel

$$
                [\mathcal H,K](U,Y)=
       [b\mathcal R(U,Y)+C(U)-C(Y)]K(U,Y).                       \tag{T4}
$$

The product on the right is interpreted before the temporal-link integration and then averaged. On the compact group $\mathcal R$ is odd in the step, and bounded by a fixed constant times the sum of the cubed link chords of the step. On small links this follows by the trapezoid rule along the product geodesic, since $\Phi(e^Z)=Z+O(|Z|^3)$; extend by boundedness on the remaining fixed plaquette stencils. The signed sum has more information than this absolute bound. In fact $\sum_{n\in I}K^n[\mathcal H,K]K^{m-1-n}$ telescopes to the two end insertions for every contiguous range I, including every magnetic correction. On the complete periodic path the ordinary product Haar divergence of V vanishes by a temporal telescope and $\langle XS,V\rangle=\sum\mathcal R$ by telescoping the electric squares and the magnetic potential differences. Thus for any test F the exact Ward identity is $\mathbb E V(F)=b\mathbb E F\sum\mathcal R$, with no absolute values on the cubic remainder.

### A two-arm identity that needs no equal-time product assumption

Take two cuts X and Y and one arc with kernel $B(X,Y)$ going from X to Y. Suppose the opposite arc can also carry a reflected copy of the bounded insertion D. In the equal-length case let the two insertions be $D_+,D_-$ and $G(X,Y)=\mathbb E[D_+\mid X,Y]=\mathbb E[D_-\mid X,Y]$. They avoid a fixed physical collar of X. By differentiating either arc's conditional mean and using conditional independence,

$$
  \mathbb E[(D_+-D_-)V_e\mid X,Y]=b^{-1}X_e G(X,Y).               \tag{T5}
$$

The derivative only sees the incident end score, and the two terms in the score difference have opposite signs in the left frame. For unequal lengths the same formula holds with G replaced by the mean of the two conditional predictors. If just the forward arc carries D then $\mathbb E[(D-G)V_e\mid X,Y]=(2b)^{-1}X_e G$, also for unequal lengths. This latter version uses the cut function G in the centering and must be treated accordingly in any subsequent derivative.

The ground-state transform of the two-arm kernel $B G$ gives additionally

$$
 \mathbb E[D_+\mathcal H_{c,X} D_-]
    =\mathbb E\left[G^2\frac{\mathcal H_{c,X} B}{B}\right]
              +\frac1{2b}\mathbb E\sum_e c_e |X_e G|^2 .          \tag{T6}
$$

Use the measure proportional to $B^2dX\,dY$ on the right and insert the operator between the two kernels on the left. The conditional energy in the first term is a true function of the two ends. It is not justified to set it equal to a constant by a ground-state limit on a fixed spatial torus. This term is a possible coherent contribution.

### Exact decomposition into a skew divergence and the signed local remainder

Here use all four directions and write $T_i=\operatorname{Ad}(U_i)\tau_i$, $D_i=T_i-I$. Use d in this subsection for the forward alternating lattice differential in this background. In particular $(dv)_{ij}=D_i v_j-D_j v_i$ and $d^*$ is the counting-measure adjoint. These are not exterior derivatives in configuration space. Put $L=\sum D_i^*D_i$ acting diagonally on component labels, $\Phi_{ij}=\Phi(P_{ij})$ for the oriented plaquette based at x and $G_{\rm act}=XS$. Direct first variation of (C4) gives

$$
     G_{\rm act}=d^*\Phi ,\quad
     \mathcal B=d\Phi ,\quad E_i=\Phi_{ti},\quad
     d^*E=-(G_{\rm act})_t,\quad dE=D_t\Phi-i_t\mathcal B .
$$

Here $i_t$ is contraction in one oriented time index. By the cube identity $\mathcal B$ is at least quadratic in nearby plaquette chords. One can expand the six oriented plaquettes transported to the base of a cube. Their ordered product is identity, with any different choices of the short transports differing by plaquette conjugations. The resulting linear terms sum to the alternating difference displayed. Bound the discrepancy by a fixed constant times the sum of squared chords and use compactness outside the near-identity neighborhood.

Write $\mathcal R_1=dd^*+d^*d-L$ on one-forms; its entries are the shift commutators as in (C5). With $M=(I+T_t^*)/2$, $K_t=M D_t=(T_t-T_t^*)/2$, the velocity in (T2) is $V=ME$ and $V_t=0$. Directly,

$$
 LV=K_t G_{\rm act} - d M (G_{\rm act})_t + Z,
$$

$$
 Z=M\{[d^*,D_t]\Phi-d^* i_t\mathcal B-\mathcal R_1 E\}
                +[L,M]E+[d,M](G_{\rm act})_t .                    \tag{T7}
$$

This includes the commutator incurred by centering the electric velocity in time. All terms in Z have at least two local curvature factors in the sense of a pointwise sum of products on fixed neighborhoods.

Take $N=\lceil\beta^3\rceil$, $R=16^{-1}\sum_{j=0}^{N-1}(I-L/16)^j$, $Q=I-RL$, and

$$
                     O=\tfrac12(RK_t+K_t R).
$$

The spectral interval of L lies in $[0,16]$, and $O^*=-O$. Without assuming an inverse, (T7) gives

$$
 V=O G_{\rm act}-d R M (G_{\rm act})_t +Z',
$$

$$
 Z'= QV+R Z+\tfrac12[R,K_t]G_{\rm act}
                                -[R,d]M(G_{\rm act})_t .            \tag{T8}
$$

The last two commutators are exact polynomials in shifts with at least one shift commutator and a first variation of S. Apart from $QV$ all these terms have no linear component about flat links. At fixed physical volume $QV$ is negligible in every fixed probability norm to arbitrary fixed powers of a: on the good event of (C1) the operator norm of Q is bounded by $\exp(-c_M N/\beta)$ and on its complement it is at most one. Both the volume factor and any fixed power loss can be paid by taking M large in (C1). The other terms must be kept with their actual signs.

To pass to configuration space, if O is any smooth skew array in link and color indices, put

$$
       (J_O)_C=\sum_A X_A O_{CA}-
               \tfrac12\sum_{A,B'} O_{B'A} c_{AB'}^{\phantom{A}C},
     \qquad \mathcal V_O=O G_{\rm act}-b^{-1}J_O .
$$

The structure constants are zero between distinct links. The sign follows from the invariant frame convention $[X_A,X_{B'}]=-c_{AB'}^{\phantom{A}C}X_C$. Integrating the configuration derivative by parts and pairing the skew array with $X_A X_{B'} f$ gives

$$
   \mathbb E D\langle df,\mathcal V_O\rangle
                     = b^{-1}\mathbb E\langle df,O\,dD\rangle.     \tag{T9}
$$

In this formula df and dD are ordinary configuration gradients. The derivative of the inverse polynomial in $J_O$ is necessary. It is the correction that makes the field on the left an exact weighted divergence.

Apply this to the two-cut experiment at X, Y, taking the skew array restricted to a time collar of X which contains its entire finite stencil, vanishes at Y and avoids both test supports. This is possible since $aN\to0$. Use the restricted array on both indices. In the rows at X it and its derivatives are unchanged. Since f is a function only of X and Y, (T9) gives zero pairing against the remote $D_+-D_-$. The remaining $d R M(G_{\rm act})_t$ in (T8) is an infinitesimal spatial gauge motion at X and drops out against every gauge-invariant cut f. In the equal-arm case we obtain the exact finite-cutoff formula

$$
  b^{-1}\mathbb E\langle d_X f,d_XG\rangle
    =\mathbb E (D_+-D_-)\left\langle d_X f,
                         Z'_X+b^{-1}(J_O)_X\right\rangle .         \tag{T10}
$$

Only spatial components on X are read, and the term $QV$ is retained for exactness. Taking $f=G$ makes the left side a nonnegative derivative measurement of a physical predictor. This derives the combined signed form without bounding each defect by an absolute value. Formula (T10) uses the **whole** cut. An extra spatial multiplier generally costs its commutator with O, or an added gauge derivative, and cannot be inserted silently.

There is also a pointwise projected version. Delete the X–X block from the skew array by putting $O'=O-\Pi_X O\Pi_X$, where $\Pi_X$ selects the spatial rows at X. The other X-row columns now vary only variables outside X and Y. Integration by parts in those variables gives zero conditionally on X and Y when multiplied by either remote test. This holds against arbitrary cut vector fields. Thus

$$
 b^{-1} d_XG=
   \Pi_{\rm hor,X}\mathbb E\left[(D_+-D_-)
   (Z'_X+(\Pi_X O\Pi_X G_{\rm act})_X+b^{-1}(J_{O'})_X)
                              \mid X,Y\right] .                    \tag{T11}
$$

Here the horizontal projection is for the independent spatial site gauges of X, and the left side is already horizontal. The same-time block vanishes at a flat connection on a nonwrapping patch by time antisymmetry of the flat convolution. Its derivative in (T11) cannot be restored without accounting for the directions on the cut. In (T10)–(T11) all local remainders and their dependence on the small mesh are explicit. An estimate of their collective pairing sufficient for the mass gap is not supplied by the adjoint Laplacian bound.

## Exact physical evolution through a Wilson time step

The Gaussian factor used in (W1) can be kept for *every internal time*, not just its midpoint. This gives a true evolution of the measured predictor. Its energy lives on the observed surfaces. It is not the auxiliary update of the entire space-time configuration.

The unnormalized kinetic factor on a pair of correspondingly transported bonds is

$$
      e^{-b\|U-V\|^2/2}=\mathrm{const}(b)\,p_1(U,V),\qquad
 p_s(U,Z)=\left(\frac b{2\pi s}\right)^9e^{-b\|Z-U\|^2/(2s)} .
$$

Here Z is in the real Euclidean 18-space of complex matrices. The group volume is used only at the two ends of the step, and the same factors of the spatial magnetic potential are kept as before. Conditional on the original endpoints and temporal links, put an ordinary Euclidean Brownian bridge on each factor in its common frame. Integrating out the intermediate Euclidean values returns exactly the original Wilson distribution. A common Haar rotation of the two ends produces the separate gauge projections as in (W1). They act by orthogonal transformations on Z.

Let the two surfaces of the original experiment move outward in a single mesh interval. The parameter s runs from zero to one with the two old cut slices at zero and the new cut slices at one. Use the same literal insertion on the inner arc, away from the interval. Integrate the inner unmarked arc including the two heat legs of duration s into $A_s(Z)$, and the marked arc into $C_s(Z)$; Z denotes the pair of simultaneous surface readings. The outer arc with legs of duration $1-s$ gives $B_s(Z)$. Separate spatial half weights are always included at *raw* vertices. Choose scalar constants independent of s in each of the three expressions. Then

$$
 \partial_s A_s=\Delta A_s/(2b),\quad
 \partial_s C_s=\Delta C_s/(2b),\quad
 \partial_s B_s=-\Delta B_s/(2b).
$$

All derivatives are in the ambient two-section Euclidean space with its ordinary real metric. The physical density and conditional predictor are

$$
          \rho_s=A_s B_s/\mathcal Z,\qquad G_s=C_s/A_s,
                     \qquad \mathcal Z=\int A_sB_s .
$$

At finite cutoff all factors come from compact endpoints convolved with Gaussian densities, so differentiation and integration by parts on interior subintervals are justified by Gaussian tails and polynomial bounds on the scores. At either raw endpoint the conditional means converge in L² to the corresponding ordinary raw-slice means. Indeed conditioned on the old interior endpoints the initial value is already the full inner prediction, and a continuously coupled bridge read converges to that endpoint as $s\downarrow0$. The inner unmarked kernel is strictly positive and the ratio at the raw endpoint is continuous at finite cutoff for the separated test. Alternatively approximate it in L² by continuous functions on the compact group and use conditional contraction. At $s\uparrow1$ the forward-convolved ratio is smooth up to duration one and restricted to the new raw endpoint. Site gauge rotations on either side give the same reading. There is no jump of the prediction when restoring the group endpoint.

### Positive cumulative identity

With $v_s=(\nabla\log B_s-\nabla\log A_s)/(2b)$ and $\mathcal A_s=-\rho_s^{-1}\operatorname{div}(\rho_s\nabla)$ one has

$$
 \partial_s\rho_s+\operatorname{div}(\rho_s v_s)=0,\qquad
 (\partial_s+v_s\cdot\nabla)G_s=-\mathcal A_s G_s/(2b).            \tag{T12}
$$

This is obtained by differentiating the quotient. In particular with $N_s=\mathbb E_s G_s^2$ and $I_s=\mathbb E_s|\nabla G_s|^2$,

$$
        -N_s'=I_s/b,\qquad
   -\log\frac{A_{j+1}^{\rm obs}}{A_j^{\rm obs}}
       =\frac1b\sum_{m=0}^{h/a-1}\int_0^1
                 \frac{I_{m,s}}{N_{m,s}}\,ds .                    \tag{T13}
$$

The second equality applies for nonzero norms, and the first also gives the additive loss without division. Every term is nonnegative. The sums are at a single cutoff before the physical limits. On a given fractional layer one also has

$$
              \nabla G_s=(b/s)\operatorname{Cov}
                             (D_\star,U_{\rm inner}\mid Z),
$$

where the inner endpoints are in the transported common frames. The complete gradients have vanishing component along each simultaneous infinitesimal spatial gauge orbit of Z by invariance of the kernels, including the independent root rotations. In (T13) the physical candidate clock on the **single pair of surfaces** is of order $a b$ for the mean normalized energy per moving step. The previous $a^2 b$ concerned a different operator acting on a full history. In particular the ambient formula cannot be obtained by merely rescaling that earlier test.

The ordinary entropy of the physical limits is not needed. For any fixed depth j the ordered limits of the left side are known by charge-through-seam (9), so (T13) carries the same limit. The quantity whose positive value remains open is the lower late-depth limit. This identity does not assert a uniform lower bound at any precision, and does not permit exchanging a pointwise limit with the integral.

### The signed curvature term and raw junction

Differentiating $I_s$ using (T12) and the symmetric part of the transport Jacobian gives

$$
 b I_s'= -\mathbb E_s(\mathcal A_s G_s)^2
            +\mathbb E_s\nabla^2\log(A_s/B_s)[\nabla G_s,\nabla G_s].
                                                                    \tag{T14}
$$

Equivalently the Euclidean Bochner formula writes the right side as
$-\mathbb E_s\|\nabla^2G_s\|^2+2\mathbb E_s\nabla^2\log A_s[\nabla G_s,\nabla G_s]$.
For the normalized Rayleigh quotient replace the first term after division by $N_s$ by minus the corresponding spectral variance. The second term cannot be dropped except when its action is controlled. At symmetric arms with equal Gaussian durations it vanishes exactly. The information matrix in the second representation is

$$
      \nabla^2\log A_s=-bI/s+(b/s)^2
                              \operatorname{Cov}(U_{\rm inner}\mid Z).
$$

The covariance here is the posterior of the whole correlated inner pair, without factorization over bonds.

At each fixed cutoff the normal derivative of the predictor at the end of a bridge is discarded at the next raw start. More precisely $I_{m+1,0+}$ is the squared norm of the tangent part of $\nabla G_{m,1}$ averaged on the raw group. This follows by the chain rule on restriction and the small-time Gaussian projection onto the compact group. In a tubular chart about the raw group the two convolved integrals defining the ratio have the same normal distance exponential. Recenter at the nearest point and rescale tangent coordinates by $\sqrt s$. Since the inner raw weight is strictly positive smooth at this cutoff, Taylor expansion in each such chart shows that the limiting ratio is the raw function at the nearest point and its limiting derivative is the tangent derivative there when $Z$ tends to the manifold. Finitely many charts suffice. Outside a fixed smaller tube the factor $s^{-1}$ in the covariance bound is absorbed by the Gaussian tail. This is a fixed-cutoff argument only. The junction therefore reduces I by the squared ambient normal component. It does not reduce N. These formulas distinguish a genuine loss of norm from the radial change in derivative coordinates.

For a separate exact check at fixed spatial size one may use the Perron transfer chain in infinite time. Take its positive Perron function $\psi$ and normalize a raw eigenfunction u of the ground-state transformed step with eigenvalue q in $L^2(\psi^2)$. Use $A_s=p_s*(e^{-bW/2}\psi)$, $C_s=p_s*(e^{-bW/2}\psi u)$ and $B_s=A_{1-s}$ with the gauge averages understood. Then $G_0=u$ and $G_1=qu$ on raw labels. Thus $-2\log q=b^{-1}\int I_s/N_s$ over the step and $N_{1/2}=q$ by the Gaussian factorization. This is a finite-volume transfer check. It is not a substitution for the returning-geometry conditional means.

### Bond-dependent positions and exact single-link conditioning

On a pair of opposed steps take a separate $0<s_e<1$ for each kinetic factor. Use the same common site frame throughout a step. Each Gaussian leg $p_{s_e}$ or $p_{1-s_e}$ can be differentiated separately and the joint factorization remains exact. For $N=\int \rho G^2$, abbreviating the corresponding inner and outer kernels as in (T12),

$$
      -b\partial_{s_e}N=\mathbb E|\nabla_e G|^2,\qquad
 b^2\partial_{s_f}\partial_{s_e}N=
       \mathbb E\|\nabla_f\nabla_eG\|^2-
       2\mathbb E[\nabla_eG\cdot(\nabla_e\nabla_f\log A)\nabla_fG].
$$

The second formula follows by differentiating the first norm and integrating the heat derivative in the f coordinate by parts. The exact local costs integrate independently of the order in which the bonds cross the layer. The mixed sign is not fixed by positivity alone. At a mixed raw surface some coordinates are from the old spatial slice and others from the new one. They must be read in their transported common frame. The old and new site gauges cannot be averaged independently on the two sublists after ignoring the temporal transport.

More explicitly, when just bond e moves while the other endpoint coordinates Z stay fixed, the joint law of its raw old and new positions x and y has conditional density proportional to

$$
                 A_0(x;Z)\,e^{b x\cdot y}\, B_1(y;Z).
$$

All unobserved gauge fields are integrated in these factors. If $G_0(x,Z)$ is the old prediction, the new one is its conditional expectation given $y,Z$. Its loss is exactly the expectation of the one-coordinate conditional variance. Conditioning in addition on the other original Wilson links gives a lower bound from the true single-link conditional variance on the old variables, in temporal gauge on this step. This works since the two time slices can be rotated into a common frame by the temporal links and the remaining integration is unchanged. For gauge invariant readings the raw link being redrawn is a single spatial bond under this rotation. Replacing the mixed-surface conditional by the full Wilson one as an equality, or assuming that its other five staples are deterministic, would generally remove the coherent part one is trying to bound.

### Norm of a conditional derivative through a collar

In the two equal arms of (T5), let h be a smooth vector field on X with coefficients depending on X,Y. Extend it to a smooth full configuration vector J supported near X, equal to h on X, separately using the two reflected arc collars in mirror positions. The other active coefficients of J on each arm use only its own collar and the end data. Let $W=d_\mu^*J$ be the full scalar divergence and $w=d_m^*h$ the divergence against the ordinary endpoint marginal m. Then $\mathbb E[W\mid X,Y]=w$ by integration by parts. Given the endpoints $W-w$ is the sum of independent, equal centered arm contributions. The interior divergences have zero mean on their arm. Since the remote D does not involve any varied link, integration by parts gives $\mathbb E DW=0$ and $\mathbb E Dw=\mathbb E\langle h,d_XG\rangle$. Only the same-arm contribution pairs with D. Therefore

$$
   |\mathbb E\langle h,d_XG\rangle|^2\le
     \tfrac12\,L_r^{\rm in}\big(\|W\|_2^2-\|w\|_2^2\big).
$$

Here $L_r^{\rm in}$ is the increase of squared prediction when the initial collar of width r on that arm is additionally observed at fixed endpoints. This explains the direction of the estimate. The optimal conditional variance on the right is the endpoint score cost after integrating out the interior of the collar. Indeed the conditional expectation of W given the endpoints and the outermost collar slices is independent of the interior extension, by the divergence identity. The leftover mean-zero part on each collar can be removed at finite cutoff by solving the scalar conditional Poisson equation inside it, leaving the outermost slice unvaried. The finite compact connected conditional product with smooth strictly positive Wilson density gives solvability on the complement of the constants. No uniform conditioning constant in the cutoff is implied.

## The static Wilson surface has the critical coefficient, unlike the four-dimensional auxiliary clock

The spatial surface in (T13) has a different ultraviolet covariance and a different logarithmic coefficient from the one in (C13). One can realize and bound the coefficient by an observable of the actual Wilson spatial slice, taking the cutoff limit first on every fixed native stencil. This does not assume that the full probability of the slice is Gaussian. The derivation uses the fixed-patch moment limit in local-wilson-limit (1) on its stated histories. Use the link metric $-\operatorname{tr}$ and $b=\beta/3$, so the color Casimir is six.

### A finite-resolution differential measurement

Consider a spatial, translation-covariant, finite-stencil smooth link map $\mathcal Q$ on the ordinary three-dimensional slice. It is covariant under the site gauges with the original endpoints, and takes the flat field to itself. For the calculation take local logarithms and write $B(A)=\log\mathcal Q(e^A)$. Its flat differential in link-midpoint Fourier phases is assumed to be

$$
       R(p)=P_\parallel+u(x)P,\quad
 x=\sum_{\mu=1}^3\widehat p_\mu^2,\quad
 \widehat p_\mu=2\sin(p_\mu/2),\quad
 P_\parallel=\widehat p\widehat p^t/x,\quad P=1-P_\parallel .
$$

Here $u(0)=1$. This section uses P for the transverse projector. Initially take the realized polynomials described below, so that all derivatives are of actual finite stencils.

In one local gauge take the derivative of the sum of output log links paired with a constant real color-valued spatial vector h of norm one, with respect to the three input log links at the origin. Only outputs whose stencil can read those three links enter this sum. Denote the resulting vector by $r_h(A)$. At the identity it equals h. The derivative here varies the local log coordinates **in the chosen representative**, without differentiating the gauge-fixing rule. The observable is $|r_h|^2$, averaged over a common conjugation of h, or over the orthonormal polarizations with the dimension divisor. This yields a gauge-invariant measurement when the representative is equivariant up to a common conjugation. One may use a bounded smooth extension of the log-coordinate expression outside a fixed small identity chart. At any fixed support this choice affects no coefficient below.

For clarity a suitable gauge choice uses only fixed finite stencils, with one additional approximation limit. Tree-fix a finite box about the complete test. For a finite polynomial $h_N(x)=[1-(1-x/12)^N]/x$, let $A_N=d^* h_N(\Delta)\Phi$ on the spatial links within the test, using the ordinary linear operators at identity and the spatial plaquette logs in the tree gauge (their skew projections also work). Include all paths in the initial tree-fixed box. Choose the vertex rotations to prescribe the tree-link linear variation to be $A_N$ there, by summing along the test tree and exponentiating. At linear order the remaining links differ from $A_N$ by the sums of $\Phi-d A_N$ along fixed cycles, using a fixed filling in the test. The compact lattice gauge domain permits the rule using the skew plaquette parts everywhere. Anchoring the tree leaves only a common gauge rotation. The local law of every retained log link is $O_p(b^{-1/2})$ in each fixed probability norm, by the finite tree-and-plaquette bounds and then this finite construction.

Take $b\to\infty$ at fixed maps, supports and N on the admitted fine histories. In the covariance of the limiting $\sqrt b\Phi$ on a spatial slice, the spatial curl kills the four-dimensional longitudinal term in local-wilson-limit (1). Thus the limiting covariance is the spatial curl applied to the three-component vector of covariance

$$
       C(p)=c(x)P,\qquad
       c(x)=\int_{-\pi}^{\pi}\frac{dp_4}{2\pi(x+4\sin^2(p_4/2))}
                               =\frac1{\sqrt{x(x+4)}} .             \tag{S2}
$$

This integral follows directly by the tangent half-angle substitution. Therefore the residual of the fixed cycle sums above vanishes in the subsequent $N\to\infty$ limit by dominated convergence. The resulting input logs in the test have covariance (S2) at leading order. Color invariance kills their mean exactly in a conjugation-covariant chart. No inverse at the constant Fourier mode was used.

### The affine response, including the contact

Let $H_h$ be the Hessian at zero of the sum of the output logs paired with h. It is a translation-invariant real symmetric operator; only its kernel near one site is needed. Write $T_\mu a=[a,h_\mu]$ and $K_\mu=iT_\mu$. The linear variation of $r_h$ is $H_h A$. The actual weak coefficient of the scalar measurement is

$$
 \lim_{N\to\infty}\lim_{b\to\infty} b(\mathbb E|r_h|^2-1)
   = \int\operatorname{Tr}(H_h C H_h-H_h\dot C)\frac{d^3p}{(2\pi)^3}
     +\frac16\sum_\mu\mathbb E_C
          \left(|[A_\mu,h_\mu]|^2-|[(RA)_\mu,h_\mu]|^2\right),
                                                                    \tag{S3}
$$

where $\dot C=\sum K_\mu\partial_{p_\mu}C$ and the final expectation is per site. The first limit is the mesh limit on the trajectory. The trace is over spatial and color indices. The last term stays bounded uniformly when $|u|\le1$, and is nonnegative in this case. With a fixed map this Taylor comparison uses only the first two moments and an absolute bound on the third-order error from higher fixed moments. In particular it is not an expansion of the normalized interacting density.

To derive the cubic contribution, act on the input by an infinitesimal affine gauge parameter $\omega_y=-y\cdot h$ on the cover, only on the finite patch. Its link log velocity is

$$
          h_\mu+(\Gamma A)_\mu+
             \tfrac1{12}[A_\mu,[A_\mu,h_\mu]]+O(A^3),\qquad
      (\Gamma A)_\mu(y)=[-(y+\hat\mu/2)\cdot h,A_\mu(y)] .
$$

This is the derivative of $\log(e^{t\omega_y}e^{A_\mu}e^{-t\omega_{y+\mu}})$. The output velocity is the same expression with A replaced by $B(A)$. At second order the input gives $\tfrac12 B'''(h,A,A)+B''(A,\Gamma A)+R[A,[A,h]]/12$. The output gives $\Gamma B''(A,A)/2+[RA,[RA,h]]/12$. The first output term has zero expectation. The two double brackets give exactly the final term of (S3), since R preserves constants. Translation invariance converts the directional derivative of a one-output mean into the mean of the sum over output derivatives at one input. Finally $\Gamma$ acts as $\sum K_\mu\partial_{p_\mu}$ and the symmetrization of $H_h(A,\Gamma A)$ acts on the covariance by $\Gamma C+C\Gamma^*=\dot C$. Equivalently multiply the kernel of C by the difference of the two link midpoints. There is no sum of absolute positions or boundary prescription on a finite periodic affine map. The midpoint phases take the corresponding signs on opposite Fourier faces. The origin costs no contact since $c(x)=O(1/|p|)$. This proves (S3).

For a general gauge parameter, first-order equivariance gives

$$
     B''(A,d\omega)=\Gamma_\omega(R-I)A
$$

after summing and pairing with the constant h, where $\Gamma_\omega$ is the commutator with the mean of the two endpoint parameters and $d=-i\widehat p$ in these phases. Hence the mixed block is fixed:

$$
       P_\parallel H_h P=\frac{(1-u)\widehat p}x
                       \left(\sum_\mu \cos(p_\mu/2) K_\mu P_{\mu\cdot}\right).
                                                                    \tag{S4}
$$

There is no purely longitudinal cost in the trace in (S3). The free transverse block occurs with positive square coefficient c. Completing this square gives its minimizing value

$$
       P H_{\rm opt}P=
                  \frac{c'(x)}{c(x)}\sum_\mu\sin p_\mu K_\mu P,
               \qquad \frac{c'}c=-\frac{x+2}{x(x+4)}.              \tag{S5}
$$

At very low frequencies the separate minimum need not be integrable without retaining the cutoff profile. Use the comparison on the annulus $1/t<|p|<c_0$ below. A lower bound on the whole coefficient for arbitrary free blocks would require an explicit low-frequency bound also. In particular (S5) alone is not a blanket lower bound over maps with unrestricted nonlocal coefficients.

### Realization on a Wilson slice

For each fixed $t>2$ choose the spatial covariant scalar Laplacian $L_U=\sum_{i=1}^3(1-T_i)^*(1-T_i)$ acting separately on the color of each based spatial two-form component. Set

$$
      \mathcal S_t=\tfrac12\sum_{i<j}
           \langle\Phi_{ij},(L_U+t^{-2})^{-1/2}\Phi_{ij}\rangle .
$$

For finite-stencil measurements first replace the multiplier by a positive polynomial approximation on $[0,12]$, converging with its derivative, for example by polynomial approximation of the derivative followed by integration. Use M small steps $U_e\mapsto\exp[-(t/M)\nabla_e\mathcal S_t]U_e$ of the resulting smooth gauge-equivariant gradient field. This is a finite-range translation-equivariant map for every fixed choice. For its flat jets let M tend to infinity and the polynomial approximation error to zero **after** the local weak limit. The flat symbols converge by the finite linear recursion for the first two derivatives. As an equivalent formulation, fix each approximation in advance with error less than one in the limiting coefficient (S3) at that t. The approximation radii may depend on t and must fit before taking the fine limit.

At identity the Hessian is $k(x)P$ with $k(x)=x/\sqrt{x+t^{-2}}$, so $u(x)=e^{-t k(x)}$. On a constant background $\exp(\alpha h)$ the curvature is $O(\alpha^2)$. To its first order the covariant shifts thus commute, and the Hessian is the same covariant transverse multiplier up to $O(\alpha^2)$. In detail, the first variation of $\Phi$ at this background is its covariant curl up to that order. Every term in the Hessian differentiating the Laplacian rather than one of the two curvatures keeps an undifferentiated curvature. The left frame conversion to normal log coordinates is an infinitesimal skew rotation. Its commutator with $kP$ has zero transverse-transverse block. Hence the transverse block of the cubic derivative in the constant direction is $2k'(x)\sum_\mu\sin p_\mu K_\mu P$. Integrate the quadratic variation of the gradient flow between its two free multipliers. The output test h is constant, so the propagator in the output slot leaves it unchanged. This gives

$$
       P H_{h,t}P=
             -\frac{k'(x)}{k(x)}
                    (1-e^{-2t k(x)})\sum_\mu\sin p_\mu K_\mu P .   \tag{S6}
$$

In exponential log coordinates the metric differs from the Euclidean one at second order, so its correction does not change this quadratic velocity. For the finite Euler steps the same quadratic recurrence gives the Riemann sum at fixed polynomial. Smooth bounds near zero at each t follow from $1-e^{-2t k}=O_t(x)$. These facts and (S4) justify passage of the fixed-t coefficient to (S6), with the pointwise integrable singularities of (S2) and its first derivatives.

For $1/t<r=|p|<c_0$ fixed small, the leading symbols are

$$
 C=P/(2r),\quad
 P_\parallel H_h P=n K_{\rm row}P/r,\quad
 P H_h P=-K_nP/(2r),\qquad n=p/r,\quad K_n=\sum n_\mu K_\mu.
$$

Here $K_{\rm row}$ is the row of color matrices. The trigonometric changes have relative errors $O(r^2)$ in symbol size. The profile errors have bounds $O((tr)^{-2}+e^{-c tr})$ in the same relative-size sense: $k'/k=1/x-1/[2(x+t^{-2})]$. Integrating each error against $dr/r$ costs O(1). Below $1/t$ the active mixed and transverse blocks are $O(t^2 r)$ by (S4), (S6), so the square and cross terms integrate to O(1). Above $c_0$ the symbols are uniformly bounded. This controls the excluded ends for the realized family, and also gives the annular lower cost up to an additive constant for any other family with the same first derivative and the same uniform low-frequency growth bound.

In the leading square term of (S3) the numerator over $2r^3$ is

$$
       \|K_{\rm row}P\|_{HS}^2+\tfrac14\|K_n P\|_{HS}^2 .
$$

In the affine cross term it is $2\|K_{\rm row}P\|_{HS}^2-\tfrac12\|K_nP\|_{HS}^2$. Both unweighted squared norms have angular mean $6\cdot2/3=4$. Thus the square costs five units, and the cross term six. In particular

$$
 \boxed{\quad
  \lim_{N\to\infty}\lim_{b\to\infty}
        b(\mathbb E|r_h|^2-1)
         =\frac{11}{4\pi^2}\log t+O(1) ,
       \quad t\to\infty .\quad}                                  \tag{S7}
$$

The choices of polynomial and Euler accuracy may be taken as above. The $N$ limit only supplies the transverse representative, and may also be taken with error at most one by a sufficiently large fixed auxiliary stencil for each t. The coefficient coincides with $b/\log(1/a)$ on the pure Wilson history. For a usual spatial Laplacian flow the coefficient of the transverse block instead has magnitude one in place of one half, giving twelve units. For a transverse block $-q K_nP/r$ the cost is $11+4(q-1/2)^2$ units. The affine cross term is necessary in deciding the sign.

This computation gives an actual small-fluctuation response of a chosen surface differential observable on the ordinary gauge law. It does not derive a finite-volume Wilson pressure or a decay rate. In particular the angular measure and covariance in (S2) are at a single unconstrained spatial layer. One cannot iterate the coefficient along a conditioned boundary law, or pair it with the normalized unknown predictor, by using the unweighted local Wilson limit alone. The conditional propagation needed to justify such an iteration is a remaining step. The earlier full-configuration $9/22$ comparison concerns a different covariance and a different operator.

## The perpendicular projection and the distinction between the two parities

In the two-coordinate torus fix the transverse links on all four intersections of the reflection-fixed t and x₁ planes. Denote these shared data by Z. Assign to each of the four intervening half-planes the remaining tangential links on it, using folded coordinates. An arm thus includes the corresponding portions on both parallel boundary components of the quadrants. Call the ordered pair of arms on the t-fixed planes X and the pair on the x₁-fixed planes Y. Conditional on Z their density relative to the product references is proportional to

$$
                       \prod_{i,j=1}^2 k_Z(X_i,Y_j).             \tag{Q1}
$$

This follows by integrating the four disjoint quadrant interiors separately, splitting plaquettes in a single face equally between the neighboring quadrants. Plaquettes entirely on an intersection use only Z. Reflections fixing the bounding planes and the overlap turn the four quadrant integrals into the same positive kernel. The conditional kernel is not generally symmetric between the two coordinate roles with Z fixed, since a diagonal reflection can permute the shared data.

In particular the X arms are iid given Y and Z, and conversely. The product of perpendicular projections is zero on the antisymmetric part under X-arm reversal. For a common-amplitude variable F in this sector there is an exact conditional orthogonal splitting,

$$
     F(x_1,x_2)=a_{Y,Z}(x_1)-a_{Y,Z}(x_2)+C_{Y,Z}(x_1,x_2),
$$

where a is the integral of F in its second argument and C integrates to zero in either argument against the conditional arm law. For the even-h slit wave of [low-mass-localization](low-mass-localization.md) §9 the tensor changes sign on x₁ reflection, so it is precisely the antisymmetric sector. The angular product alone therefore does not detect it. Orthogonality to each exterior half-cut separately does not imply $a_{Y,Z}=0$ since that would include conditioning on the entire perpendicular data.

**Closed route: a single-arm predictor from a reflection-positive four-cycle.** For planes of dimension $r$ in $\mathbb F_q^{2r}$, $r=2k+1$, with kernel $P^k$, opposite pairs share a sign up to $O(1/q)$ while one arm predicts at most $1/[r]^2$; $\operatorname{Tr}P^{4k}=q+O(1)$. Fixed $k$ only ([calculation](https://github.com/arivero/ym-gap/blob/c449cd97ba747698896aa2d083cde789a889be26/notes/wilson/pressure-and-transport.md?plain=1#L1793-L1818)).

### An estimate requiring control of the conditional row geometry

Here is a quantitative distinction for the kernel (Q1) at fixed Z. Put $v_x=k(x,\cdot)/\|k(x,\cdot)\|_2$, $w(dx)=\|k(x,\cdot)\|_2^2 dx/\|k\|_{HS}^2$, $s(x,x')=\langle v_x,v_{x'}\rangle$ and $p=\int s^2,dw,dw$. The arm pair has law $s^2 w\otimes w/p$. Let $|F|\le B_0$ and $\mathbb E|F(X)-G(Y)|^2\le\epsilon$. Suppose a subset of w-mass at least $1-\eta$ can be partitioned into sets of w-mass at least u whose v-images have diameter $\delta\le t^2/8$, $0<t<1$. Then F admits a first-arm approximation H with

$$
 \mathbb E|F-H(X_1)|^2\le
     \frac{32\epsilon}{t^4}\left(1+\frac{1}{u(1-\delta^2/2)^2}\right)
                       +\frac{4B_0^2(\eta+t^2)}p .
$$

Indeed at arms $(x,c)$ each other-side label has density $q_{xc}=v_xv_c/s(x,c)$. The affinity of $q_{xc}$ and $q_{xx}$ is at least $s(x,c)$ by Hölder applied to $\int v_x v_c$. If $x'$ is in the same partition cell as x, the squared-root norm difference of $q_{xx'}$ and $q_{xx}$ is at most $\sqrt{2\delta}$. Therefore when $s(x,c)\ge t$ the two product laws of Y given $(x,c)$ and $(x,x')$ have affinity at least $t^2/4$. Integrating the signed difference of the two constants F against the geometric mean and applying Cauchy gives its square bounded by $32/t^4$ times the sum of the two conditional squared errors with G. Average the second constant over $x'$ in its cell using w to obtain H. The comparison with the actual pair law costs at most $1/[u(1-\delta^2/2)^2]$ in the second error integral. The remaining exceptional probability is bounded by $(\eta+t^2)/p$. This estimate has no useful volume-uniform covering input on the Wilson trajectory so far. The parity obstruction is separate.

## One-sided realizability at finite Wilson cutoff

A genuine property of the non-Abelian Wilson kinetic kernel improves the purely abstract corner calculation. The observation region is a connected group of consecutive x₁ layers of the spatial torus, including the transverse links in each and the longitudinal links between them. Take at least two measured layers and at least two unmeasured layers for simplicity. The statement concerns the finite spatial torus and a Perron preparation, with the time direction open around the preparation. It is not a switch of limits in the slit construction.

**Result.** With arbitrary bounded gauge-invariant observations in the corresponding one-sided space-time history, of temporal length at most a constant times the native x₁ circumference, the span of their transfer states from the Perron vector is dense in the sector neutral under the center transformation winding x₁. Only the winding charge through the unmeasured region is omitted. In particular every nonzero neutral odd shear eigenvector has a nonzero such form factor at the same energy. The exact length statement below is a loose upper bound. It gives no lower bound on the overlap for a norm-one microscopic observation.

### Temporal gauge and a product-space lemma

At positive $b=\beta/3$ the temporal-gauge transfer without the site projection is $K=M B M$ on product Haar space, with $M=e^{-bW/2}$ and B the product over links of the kernel $e^{b\Re\operatorname{tr} UV^\dagger}$, up to positive scalars. Each convolution is strictly positive in every irreducible representation. Indeed its character expansion contains every irrep with positive coefficient by expanding the exponent in tensor powers of the defining representation and its dual; all products decompose with nonnegative integral multiplicities. It follows that B is self-adjoint positive and injective. M is bounded with bounded inverse at each finite cutoff. The gauge-invariant restriction is the ordinary Wilson transfer, since the omitted projection commutes with the other factors. The unique positive Perron vector $\Omega$ on the unprojected space is gauge invariant and invariant under the spatial center transformations.

Let $\mathcal A$ be multiplication by arbitrary bounded functions of the observed spatial links. Define $R_0=\overline{\mathcal A\Omega}$ and $R_{n+1}=\overline{\mathcal A K R_n}$, closures of the linear spans. One allows charged intermediate labels at observed vertices. They are physical observations after transporting the observed links at successive times to a common final frame using the observed temporal links and averaging the final vertex frames. This is the usual temporal-gauge change of variables on an open interval; the unobserved temporal links are integrated out. Equivalently, test the words against a gauge-invariant final vector and use gauge invariance of that vector and of $\Omega$ to perform the endpoint averages. Thus projection of the words at the last time gives admissible one-sided gauge-invariant observables in the original theory. At every step $R_n$ is invariant under gauge transformations of the observed vertices and is pointwise invariant under gauge transformations at unobserved vertices (the former act on the subspace and the latter fix each function).

Put $W_n=M^{-1}R_n$. Then $W_{n+1}=\overline{\mathcal A B M^2 W_n}$. Split off the observed links x, and denote the others Y. B is $B_x\otimes B_Y$, and the Y space is restricted to invariance at the unobserved vertices. For any closed subspace V invariant under $\mathcal A$,

$$
  \overline{\mathcal A B M^2 V}= L^2(dx)\otimes U,
\quad U=\overline{\mathrm{span}}
   \left\{B_Y\int c(x)M(x,\cdot)^2 v(x,\cdot)dx:
                            c\in L^\infty,\ v\in V\right\}.       \tag{Q2}
$$

In fact the two multipliers on either side of $B_x$ can produce any continuous kernel on the x coordinates to arbitrary precision by approximating the desired kernel divided by the strictly positive continuous kernel of $B_x$ with sums of separated products. Apply this to rank-one kernels. The converse follows by approximating $B_x$ by finite sums and closure. Compactness at this regulator is used; such division can be expensive in fine units.

For $n\ge1$ this gives $W_n=L^2(dx)\otimes U_n$. If $M^2=M_x^2 M_Y^2 D(x,Y)$ according to whether plaquettes lie on the two sides or cross the split, the recurrence becomes

$$
          U_{n+1}=\overline{ B_Y M_Y^2\,\mathcal D U_n},             \tag{Q3}
$$

where $\mathcal D$ stands for the linear span of the functions $D(x,\cdot)$ as x varies. In (Q2) this follows by Haar approximation of fixed x and absorption of $M_x^2$. The new $U_1$ contains a strictly positive function, by using the positive input and a positive integral. All subsequent subspaces retain this property. The subspaces inherit the boundary gauge actions from the old observed vertices and the center symmetry constraint inherited from the initial observation region.

### Peeling the two fronts

When the remaining unobserved slab has at least two layers, every straddling plaquette has one distinct old boundary tangential link x and three new links: the corresponding next tangential link $Y_e$ transported by the two incoming x₁ rungs to the old vertices. Consequently D is a product of the kernels $e^{b\Re\operatorname{tr} x_e^\dagger Y_e}$ in these frames. Varying x independently spans a dense set of continuous functions of the new tangential links. This follows by the nonzero Peter–Weyl coefficients of the single-link kernel and integration against every matrix element. With $L^2$ closure against a finite measure one may use all bounded Borel multipliers. There is no assumption of independence of the *fields* themselves.

Use unobserved-site gauge transformations to set the incoming rungs to identity. Haar invariance identifies the remaining space with the open slab having free boundary vertex frames and ordinary gauge invariance in its interior. In these coordinates $B_Y$ becomes the product of the remaining link convolutions and a convolution C of independent vertex rotations on its two boundaries with the same central kernels. To see it, start from representative incoming rungs equal to identity, integrate the outgoing rung matrices against the central kernels, and move those matrices onto the outgoing neighboring links by the gauge fixing. The actions of these rotations on the remaining variables are exactly the boundary gauges. Thus C commutes with $M_Y$, which now uses only internal plaquettes, and with the remaining link convolutions. It is self-adjoint, positive and injective, also on the boundary representation with arbitrary multiplicities. The old independent boundary rotations act as the free new boundary gauges after fixing the rungs. Each $U_n$ is therefore invariant under this compact group. The same holds for $\overline{\mathcal D U_n}$. C acts with dense range on this invariant subspace and can be dropped from (Q3) after closure.

Now start the smaller recurrence with $W'_0=\overline{\mathcal D U_1}$. Its observed algebra consists of the tangential links at both new fronts. It contains a strictly positive function, is closed under the observed multiplications and is invariant under the boundary actions. The same reasoning gives $W'_j=\overline{\mathcal D U_{j+1}}$ by (Q3). If this reaches the entire residual neutral space, then $U_{j+2}$ does also, by dense range of $B_Y M_Y^2$ on the neutral subspace. This costs at most two temporal steps per pair of removed layers. The induction moves a chosen center sheet away from the newly observed edges by an internal center gauge transformation when necessary. In the fixed incoming-rung gauges it is represented on a remaining x₁ edge layer alone.

For a single remaining layer beyond the two fronts, fix just the incoming rungs at one side, leaving the other set g. The cross data are all tangential links Y in the first frame and $g\cdot Y$ in the second. They determine g up to a common center element at almost every Y. Indeed the stabilizer of a generic link field on a connected transverse torus is the common centralizer of the based loops, transported along a tree. Two independent cycles in Haar coordinates give two independent group elements. Almost surely the first has simple eigenvalues and in its basis the second has no zero matrix entries, so the common centralizer is exactly $Z_3$. Thus the multiplication algebra generated by these cross data is the full neutral one. If instead the last two observed fronts are adjacent, only the joining rungs g remain. Vary one old tangential layer, keeping the other fixed at a generic value Y. This gives all functions of $g\cdot Y$, again all functions modulo the common center. In either terminal case a strictly positive starting function is cyclic for this multiplication algebra, by truncation, and the final $B_Y M_Y^2$ has dense range. This proves the claimed finite-cut result with for example $2N_1+4$ transfer steps. A center transformation on a sheet disjoint from the initial observations commutes with every permitted operation and accounts for the excluded charge.

This exact finite-size preparation does not imply a bound on the norms of the multiplying functions. The approximations in (Q2) use division by the kinetic kernel on a whole set of links, and the Peter–Weyl recovery uses inverse coefficients. The native time horizon can be proportional to the spatial period. None of these operations provides a uniform short physical collar with ordinary norm bounded as a soft energy window shrinks.

## The soft slit and a norm-one construction in the ordinary history space

Use the single-stress timelike shear of [low-mass-localization](low-mass-localization.md) §9 with its two-cut isometry and endpoint-shift assumptions. The two main limitations in the preceding finite-dimensional discussion were the use of a full inverse and a possibly unbounded ordinary cost as the physical mass window shrinks. For **translation data and forward prediction** one can avoid both. This construction is in the Hilbert completion of compact Wilson histories after the ordered limits. It does not assert a uniformly short realization on the raw time-zero slice.

### Reflection restriction on whole perpendicular slabs

Let F be the normalized odd slit vector with $L=\log(1/\mu_0)$, including its raw two-cut realization. Its spatial translation difference at displacement d has norm at most $C\sqrt{[1+\log(2+|d|)]/L}$, by inserting $\min(4,d^2q^2)$ in the shell integral. For any observation g in a perpendicular slab $|x_1|\le R$ the time histories and transverse coordinates may be unrestricted. Pair only against its odd part $g_-$ under $x_1$ reflection. Distinct translates of $g_-$ at spacings $d>2R$ have nonpositive scalar product by spatial reflection positivity about the midplane. Use admissible reflected grids, then the limits at a fixed finite list. Therefore

$$
      |\langle F,g\rangle|\le\|g\|
       \left(N^{-1/2}+C\sqrt{[1+\log(2+Nd)]/L}\right).             \tag{Q4}
$$

Average N translates to prove this. Thus a whole perpendicular slab with subexponential width in L is invisible in this limit, even with arbitrary available histories on the two other axes and time. The exact projection to the central perpendicular plane vanishes already by parity. A slit translated arbitrarily far beyond this scale need not obey the same smallness at the old location.

### Ordered-limit history space and forecasting

Let $\mathcal K$ be an ordinary Euclidean Wilson L² limit containing the translated raw two-cut predictors and compactly supported bounded gauge-invariant observations, including the bounded matching approximations. It suffices to choose a common extraction for a countable dense list of stress preparations and all rational grid translations used. Include the translations and reflected observations in their joint Gram lists. One can equivalently take a Hilbert ultralimit in the same mesh-then-period order, and restrict to the closed spans used here. If ordinary translations are only defined on the dense grid group, use their strongly continuous part in the spatial spectral argument below. All the intertwiners from the stress space land in this part by continuity. The closed space of compact histories may be taken to be the span of just a translation-closed list containing the required bounded matched observations. It need not exhaust every Euclidean random variable.

Write $W:\mathcal H\to\mathcal K$ for the physical isometry on the single-stress span, $S_t=e^{-tH}$ for the physical semigroup, U for Euclidean translations and $U_x$ also for the physical spatial translations when the meaning is clear. Let $P_-$ be orthogonal projection onto the closure of bounded observations in compact space-time regions strictly in negative time. Put

$$
                 V=P_-W,\qquad Q=V^*V.
$$

This space includes observations on arbitrarily long, but fixed, histories on any fixed finite sublist. It does not include an antipodal raw wall solely because its time has been identified modulo the returning period. The following is exact:

$$
          P_- U_{t,x} V= V S_t U_x\qquad(t\ge0).                    \tag{Q5}
$$

Indeed, test against a bounded negative-time observation h. Its translate $U_{-t,-x}h$ still belongs to the past space. Thus in the pairing one may remove $P_-$ from V. For a raw two-cut predictor W of a positive-time stress source, this pairing also removes the raw conditional projection because the translated h is in the exterior arc. Translate the source instead. It is still on the positive-time side with the required room, so the resulting pairing is precisely that of $W S_t U_x$ with h. Pass first through the bounded matching approximations or literal separated tests and their Gram limits, then to the closed spans. This proof never moves a period limit through arbitrarily long Euclidean propagation.

V is injective. For a fixed physical test vector in the dense separated stress span, take its reflected negative-time bounded approximations. Their pairings with W converge to the physical scalar products by removal of the raw projection and separated Gram matching. More explicitly the functional on any W vector arising from a given bounded matched negative test is represented by its projection into the stress space. The norm of that functional is bounded by the reflected preparation norm, by testing against normalized positive stress preparations and using the reflected Gram inequality. Thus the convergence to the literal functional holds in norm on the stress space as the matching error goes to zero. A vector killed by V is orthogonal to the whole dense list.

### Normalizing each compact subwindow without inverting the transfer

Use a positive mass annulus $[m,(1+\delta)m]$ with nonzero shear support, $0<\delta<1$, and a compact spatial momentum window with the desired polarization. Let $\Pi$ project onto these physical data. V intertwines all spatial translations. Consequently it decomposes over the same spatial momentum fibers as its input, with possibly larger output multiplicity. On the cyclic closure of the ranges the ordinary spatial spectral measure is absolutely continuous relative to the input one, so one may use the common spatial Lebesgue measure. In particular $\|V(p)\Pi(p)\|>0$ almost everywhere on the nonempty spectral support by injectivity. This needs no lower bound on that norm.

Choose a measurable unit vector $v(p)$ in the annular fiber with

$$
              c(p)=\|V(p)v(p)\|\ge\tfrac12\|V(p)\Pi(p)\| .
$$

For example use the first member of a countable dense family of normalized rational sections attaining the inequality. Define J on scalar momentum profiles by

$$
              (Jd)(p)=d(p)\, V(p)v(p)/c(p).
$$

It is an isometry to the ordinary past with the exact spatial translation law. It is in the stated closed span by cutting off $c(p)$ below and taking the norm limit. Write $\omega(p)=\sqrt{m^2+|p|^2}$. Then

$$
 \boxed{\quad
   \|P_-U_{t,x}Jd-J(e^{ip\cdot x-t\omega(p)}d)\|
           \le 2\delta\|t\omega(p)e^{-t\omega(p)}d\| ,
                    \quad t\ge0 .\quad}                            \tag{Q6}
$$

Indeed (Q5) on the truncated sections gives the fiber discrepancy
$V(p)(S_t-e^{-t\omega})v(p)/c(p)$. Its arguments remain in the same annular band. The factor $\|V(p)\Pi(p)\|/c(p)$ is at most two and $0\le E-\omega\le\delta\omega$ there. Thus the bound persists through the cutoff and is uniform in t. The same proof gives a relative error $2\delta$ for the forward generator applied to this family at the origin on compact momentum windows, using differentiation of the right-hand expression in (Q5). The compressed positive-time operators are indeed a contraction semigroup on the ordinary past: their adjoints there are the restrictions of the negative translations. The generator statement is on the continuous vectors or the closed span reached from V.

In particular the ordinary translation autocorrelation of $Jd$ differs from the physical translation/heat autocorrelation of any unit packet with the same spatial momentum density $|d(p)|^2$ in the same annulus by at most $3\delta/e$ at all displacements. Apply (Q6) to the left-hand pairing, and bound the spread in the original annulus in the same way. An annulus arbitrarily narrow in relative mass can be chosen wherever the positive shear mass measure has support. Select the slit profile there, truncate its rapidly decaying spatial momentum tails to the required precision and use its normalized spatial density for $|d|^2$. The new history realizes the same translation data to that precision without an amplitude assumption on the shell. Real preparations can use paired Fourier windows and the real symmetry, or take the corresponding two real components.

Finally approximate the norm-one ordinary history by a single finite linear combination of bounded local past observations to any prescribed L² error. Translating its entire compact union far enough in negative $x_1$ places it on one side, with the same norm and all the same autocorrelations. Its forward forecast differs by at most the ordinary approximation error in (Q6), comparing with the correspondingly translated target. The construction permits any fixed finite set of observations to be evaluated on the matched sequence with these limits. For each fixed packet this gives one-sided ordinary data with bounded norm and no full kinetic inverse. The temporal duration and required translation can depend arbitrarily on the packet. In particular this is **not** a contradiction to (L10)–(L12) at the original slit location.

### What normalization has not been recovered

The ordinary past prediction and the physical projection onto the raw cut are different. On the original W space the compression of V is Q. In the annular construction the size of the physical component can still depend on $c(p)$, which can be small. An inner product with a translated *overlapping history* need not be the same as the correlation of two spatially one-sided raw endpoint functions propagated by the physical transfer for that time. The construction does preserve the forward forecast against the entire local past. No controlled bound on how short that past can be is supplied. One cannot infer an angular gap or a physical energy gap from (Q6) alone.

### Duration and the precise Wold loss

Take a unit past vector v with $P_-U_t v=e^{-tE}v$ for $t\ge0$, $E>0$. Write $r=e^{-LE}$. The projection onto the past ending at $-L$ is $P_{-L}v=r U_{-L}v$. Hence the finite Wold sum is $z=v-rU_{-L}v$, with squared norm $1-r^2$ and error r. Its entire nonoverlap autocorrelation vanishes. Indeed for $t\ge0$,

$$
 \langle z,U_t z\rangle=e^{-tE}-r e^{-|t-L|E}.
$$

For $t\ge L$ this is zero. Equivalently $P_-U_t z=0$ there. Thus even a realization of all innovations in short time bins would not by itself give a nonoverlapping signal.

For any past approximation g the exact residual at the endpoint is

$$
      P_-U_L g = U_L P_{-L}g
                = r v-U_L P_{-L}(v-g).
$$

Only error in the distant-past component subtracts the endpoint signal. In particular for g supported on $[-L,0]$, its shifted history is in the future. With $A=P_-\theta|_{\rm past}$ the positive reflection contraction, $P_-U_L g=A\theta U_Lg$. The right side vanishes for a strip realization of z. For a useful positive bound, let B project onto that strip, take $g=Bv$, $\epsilon=\|(1-B)v\|$ and $t_0=\|BU_{-L}v\|$. Reflection about the strip midpoint gives $t_0=\|B\theta v\|\le\|Av\|$. Decomposition under B gives

$$
 r\le\sqrt{1-\epsilon^2}\,t_0+\epsilon\sqrt{1-t_0^2},
 \qquad
 \sqrt{\langle v,\theta v\rangle}\ge\|Av\|\ge
     (r\sqrt{1-\epsilon^2}-\epsilon\sqrt{1-r^2})_+ .
$$

This uses $0\le A\le I$ and the angle addition formula. Positivity requires $\epsilon<r$, with quantitative slack for a uniform bound. An estimate of $L=O(1/E)$ alone loses exactly this information. No adequate uniform strip error estimate was established.
