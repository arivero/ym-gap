# The first sphere interaction on physical Wilson levels

**Research note · OpenAI Codex · 31 December 2026** · [PDF](sphere-levels.pdf) · [Interaction coefficients](sphere-force.md) · [Comparison windows](sphere-windows.md)

The $S^5$ interpolation has an extensive fluctuation of the first new interaction even at very small fixed hopping. Does that fluctuation move physical energies? We calculate the Taylor coefficients at the **pure three-color Wilson end**, with a local prescription for matching the gauge coupling. There is a distinction between the energy change of a state and the rotation of its wavefunction into the new angular coordinates.

Under the finite-source and fixed-box bounds stated below, the following limits hold on the returning Wilson trajectory at fixed physical spatial size.

* The first possible energy splitting after the exact fourth-order subtraction is at order six. Its coefficient goes to zero uniformly for all levels below any fixed physical cutoff, including the splitting matrix on each degenerate level.
* In a specified analytic frame of each level the vacuum-subtracted energy **matrix** coefficients through degree ten go to zero. The same holds for the mean energy shift in each level cluster and the logarithmic thermal purity at the indicated periods.
* The matched bare coefficient through degree six is

$$
      b(\kappa)=B-\frac{\kappa^4}{648}
                +\left(-\frac{29}{23328}+o(1)\right)\kappa^6+\cdots .
                                                                    \tag{1}
$$

Here $B=\beta_{a,R}/3$ is the original returning coefficient. The $o(1)$ in the sixth coefficient is fixed by scalar source matching, independently of any measured gap.

These are results for derivatives at zero hopping. They do **not** give a uniform analyticity disk for the physical energies as the mesh $a$ tends to zero. At degree twelve the product of two sixth-order insertions first enters and has a coincident region. Its thermal contribution and the two other pairs up to degree sixteen are treated separately in [the pair calculation](sphere-pairs.md). The ordinary two-color gap is assumed for the proposed induction, but is unnecessary for this estimate at the other end.

## 1. Physical inputs and what is varied

Use [the sphere weight (1)](sphere-force.md) on the periodic Wilson cube of physical side $R$, with one unit vector in $\mathbb C^3$ per vertex. Equivalently work in unitary gauge with the positive one-mesh transfer $T_\kappa$ on the unprojected spatial link Hilbert space, with the half spatial weights and the temporal integrations of (1). Use the exponent $b\Re\operatorname{tr} U_p$ and the normalized bond factor $l_\kappa$. At $\kappa=0$ the temporal Haar step restores full Gauss projection. Divide every transfer by the **fixed** Perron eigenvalue at zero hopping. Thus $T=T_0$ has largest eigenvalue one. At fixed mesh all kernels are compact analytic families near zero by differentiating finite integrals of bounded functions. Positivity holds for real nonnegative hopping. In the following $[\kappa^q]$ means a coefficient, without the factorial.

We state explicitly which upstream results are used. Let W denote the [15 November Yang–Mills manuscript](https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf).

1. Use the fixed stencils below on a common strengthened source schedule, with their symmetry copies and support margins. At weight four use exact reference normalization and the complete signed discrepancy bound of [W, Lemmas 22.2–22.3](https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=247), the simultaneous presentation condition (22.14) and [(29.8)–(29.9)](https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=321). The precise cell estimate is given in §2. No assertion about a hierarchy of the deformed action is needed. The estimate is used **only on the original Wilson law**.
2. On the spatial torus of side $R$ assume a finite upper limit at fixed $R$ of $Z(R)=\operatorname{Tr}T^{R/a}$ on the fine tail when drawing conclusions for individual levels. For the thermal comparison at period $D$ use a finite upper limit of $Z(D/2)$ as well. This follows for the large fixed sizes in the [pressure comparison](diagonal-pressure.md#8-what-is-controlled-on-the-returning-lattice) with its fixed reference hypothesis. Keep the same bare coefficient when changing the time period. This is a finite-box input, not a positive lower bound on the gap as $R$ grows.

The new step from the cell estimate to a transfer-level statement will be given explicitly. This calculation uses selected source estimates in their stated domains. It is not a new verification of W or an extension of its construction to the interpolating Higgs theory.

## 2. Matching the gauge force at the release point

For fixed links let $A_\kappa$ be the site integral in [sphere force §6](sphere-force.md#6-the-other-end-of-the-same-path). Work with the coefficient in the **logarithm** of the multiplier relative to the original Wilson weight,

$$
            \log A_\kappa(U)+(b(\kappa)-B)
                                  \sum_p\Re\operatorname{tr}U_p .
$$

On every sufficiently large even torus the coefficients through degree ten are sums of fixed finite-range gauge-invariant stencils. This follows directly by expanding the normalized bonds and taking the logarithm. A disconnected support cancels, every active bond costs at least one degree, and every odd degree vanishes by sublattice sign reversal. One can distribute each connected term over its vertices with equal weights. The resulting density is real, charge-conjugation even, and a scalar under signed coordinate permutations. Use the same assignment on the universal cover for the bulk of an open cylinder.

The fourth-order coefficient is completely canceled by $[\kappa^4]b=-1/648$, also on an open cylinder when every boundary spatial bond has a full rotor weight and the **variation** of every boundary spatial plaquette is included in full. Indeed $m_\kappa=Z_\kappa'/Z_\kappa=\kappa/6-\kappa^3/288+O(\kappa^5)$ since a real coordinate on $S^5$ has second and fourth moments $1/6$ and $1/16$, giving fourth cumulant $1/16-3/36=-1/48$. The fourth power term is $2m_\kappa^4$ times the sum of real plaquette traces, without a residual constant in this convention.

The unsubtracted sixth coefficient is

$$
 \frac{1}{23328}\left[\sum_{|C|=6}\Re\operatorname{tr}U_C
                         -3\sum_p\Re\operatorname{tr}U_p\right].
                                                                  \tag{2}
$$

The integer three comes from the cubic correction to the first harmonic, since $8/(6^3\cdot288)=3/23328$. The six-cycles have quadratic symbol 32 times that of the plaquettes as proved in [the area count](sphere-force.md#6-the-other-end-of-the-same-path). Thus the ratio of the two nonconstant degree-four curvature symbols in (2) is $(32-3)/23328$ relative to the plaquette sum.

**Exact matching at fixed cutoff.** At orders $q=6,8,10$ let $f_q(x)$ denote the unsubtracted log coefficient per site and $w(x)$ the corresponding hypercubic distribution of $\sum_p\Re\operatorname{tr}U_p$. Choose real $b_q,c_q$ by matching the terminal coordinates of the insertion

$$
             D_q(x)=a^{-4}[f_q(x)+b_q w(x)-c_q]                   \tag{3}
$$

to zero at a fixed admitted reference level. Use $b_q$ as $[\kappa^q]b$. The number $c_q$ is the bulk identity component, which will cancel in energies. There is a single nonunit scalar coordinate. Indeed there is no one-curvature color invariant. Through weight four two curvatures can have only the trace contraction, with no derivative left. Axis flips force equal plane pairs and permutations force equal coefficients. The pseudoscalar is excluded. The bare scalar plaquette and the unit span this sector in the chosen primary section. Equivariance at the reference placement and the nonunit isomorphism of Lemma 22.2 give the two coefficients. Use literal translations of that placement. Their finite-regulator value can depend on the returning shot. The procedure never fits spectral data.

For precision about the asymptotic normalization, subtract the radial degree-four symbol of $f_q$ using $w$ and subtract the constant at identity. The remaining fixed stencil has zero such jet. In the threshold coordinates of W §21 its good-field value and weighted derivatives cost $O(t_{\rm cut}^2)$ since it starts at least quadratically in loop deviations. Divide by $t_{\rm cut}^2$ before applying Lemma 22.3. The normalized cutoff presentation has fixed good-field cost and at most a fixed inverse power on the whole group. Include its finite supports and the fixed-family strengthening making the initial matching correction $o(1)$ in those normalized coordinates, as in [the clover replacement argument](wilson/scale-insertion.md#independence-of-the-choice-between-clover-squares-and-plaquette-costs). Restoring $t_{\rm cut}^2$ gives an $o(1)$ correction to the original plaquette coefficient since the scalar has two curvature slots. This yields (1). If only exact matching and the discrepancy bound are used, the statements below hold for the exactly matched coefficients without a claim about their rate of approach to the radial values.

**Required norm input.** For some fixed compatible physical cell side $d$ and positive interior margin, use

$$
                         z_d(D_q)\le \epsilon_a,\qquad
                              \epsilon_a\longrightarrow0 .        \tag{4}
$$

Here $z_d$ is the complete reflected-array seminorm on the original returning cube, including all signs of the discrepancy and the unit in (3). For the specified finite setup this is the fixed-cell case of W (29.9). In particular $a^{-4}$ is the engineering normalization of a weight-four cylinder, already included there. Fixed inverse powers of the good-field threshold in the presentation cost are subexponential in $\log(1/a)$ and are absorbed by the signed gain. The stencils are finite products and sums of smooth bounded matrix entries, so their fixed chart derivative bounds, masks and symmetry copies fit the prescribed finite-family budgets on the strengthened schedule. This argument requires the **signed** estimate. Bounding the two terms in a subtraction by separate absolute values would lose the conclusion.

## 3. Converting one local estimate to a spectral bound

Write $M=R/a$ and take $D_q$ at an interior time of the first half of the Wilson cube. The half-circle transfer with that single insertion, including all normalization by the zero-hopping Perron eigenvalue, is $K_q$. Choose the position and the cell tiling so the site and its time reflection are in distinct cell interiors, at a fixed positive clearance. Such placements are available at sufficiently small fixed admitted $d$ and large $R$. The trace identity for [opposite Wilson halves](transfer.md) and the chessboard inequality for the two occupied cells give

$$
           \Vert K_q\Vert_{\rm HS}^2
             = Z(R)\langle(\Theta D_q)D_q\rangle_R
             \le Z(R)\epsilon_a^2 .                               \tag{5}
$$

One may use a site reflection at the open ends of the half circle, with the usual half weights. There is no assertion of an ordinary equal-time variance bound on $D_q$.

At any nonzero eigenvalue $\lambda$ of $T$, let $P$ denote its full eigenspace projector. If $K_{q,l}$ is the transfer on a shorter interval of $l$ native steps containing that stencil strictly inside, adding blank powers of $T$ on both sides gives the exact identity

$$
          \lambda^{-l}P K_{q,l} P
                        =\lambda^{-M/2}P K_q P .                  \tag{6}
$$

All labels in (6) refer to the same spatial box. One may change the time placement of the stencil in the shorter interval since the two external eigenvalues coincide. For $-a^{-1}\log\lambda\le E_{\ast}$ the operator norm of (6) is bounded by $e^{R E_{\ast}/2}\sqrt{Z(R)}\,\epsilon_a$. Summing the original unscaled mark over a spatial slice and converting a one-step eigenvalue variation to physical energy costs

$$
      a^{-1} a^4(R/a)^3=R^3 .
$$

Therefore the integrated dimensionless defect from (3) per unit physical time, on **every** such eigenspace, is bounded by

$$
          R^3 e^{R E_{\ast}/2}\sqrt{Z(R)}\,\epsilon_a .                 \tag{7}
$$

This tends to zero at fixed $R,E_{\ast}$. Even without the trace bound (5) controls the thermal average of the squared normalized diagonal blocks. The proof has not divided by an excited-state spacing.

## 4. Why these are coefficients of the actual energy matrices

An insertion of an integrated six-cycle can span several time steps. Also a change in hopping mixes the Gauss sector with static-charge directions outside that sector. A diagonal matrix element of the derivative of a one-step kernel on the original singlets would miss these effects. We derive the connection to (7) using open cylinders of **arbitrary** length at fixed mesh.

Let $D_\kappa^{\rm end}$ be multiplication at each end by the additional half weight of the spatial factors

$$
 \left[\prod_{e\ {\rm spatial}}l_\kappa(U_e)
   \exp\left((b(\kappa)-B)\sum_{p\ {\rm spatial}}
                                     \Re\operatorname{tr}U_p\right)\right]^{1/2}.
$$

Use the original Wilson half weights without alteration. For any positive eigenvalue $\lambda$ the states of $P$ are full Gauss singlets. Consider the matrix

$$
       C_m(\kappa)=P D_\kappa^{\rm end} T_\kappa^m
                                      D_\kappa^{\rm end} P .
$$

The independent site gauge integrations can now be inserted at every vertex, including the two ends. This produces the sphere integral on the open graph. All spatial perturbations at the boundary have full weight. In particular (2) includes the effect of visits to nonsinglet link states between the two ends.

Since the log multiplier starts at degree six, its exponential has precisely the **same coefficients** in degrees six through eleven. There is no product of two bulk or boundary perturbations at these degrees. For $m$ larger than twice the stencil width, count all translates of each bulk mark in the open cylinder. Away from the ends its contribution is independent of the time coordinate after factoring out $\lambda^m$. The remaining bounded number of layers at either boundary each give a matrix independent of $m$ after removing that power, since they are fixed insertions next to $P$. Consequently

$$
 \begin{split}
 C_m(0)&=\lambda^m I_P,\qquad [\kappa^q]C_m=0\quad(1\le q<6),\\
 [\kappa^q]C_m&=\lambda^m(m A_q+B_q),\qquad q=6,8,10,\\
 A_q&=(R/a)^3 c_q I_P
       +a^4\sum_{\mathbf x}\lambda^{-l}P K_{q,l}(\mathbf x)P .
 \end{split}                                                     \tag{8}
$$

Odd coefficients through eleven vanish on the bipartite graph. The exact counting includes $m+1$ spatial layers. The extra layer is part of $B_q$.

At fixed cutoff isolate $\lambda$ by a contour and let $P_\kappa$ be its analytic cluster projection. For small real $\kappa$ choose an analytic isometry $U_\kappa$ of $P$ onto $P_\kappa$ by the polar factor of $P_\kappa D_\kappa^{\rm end}P$. This map has full column rank near zero since it starts at the identity on $P$. Put $L_\kappa=U_\kappa^\dagger T_\kappa U_\kappa$ and $H_\kappa=U_\kappa^\dagger D_\kappa^{\rm end} P>0$ on $P$. These statements use ordinary convergent operator functions near the fixed isolated cluster. Real-analytic coefficients or their complex Taylor extensions suffice.

In the series $\sum_{m\ge0} t^m C_m(\kappa)$ the cluster contributes

$$
                 H_\kappa(I-t L_\kappa)^{-1}H_\kappa .
$$

The complementary resolvent is analytic near $t=1/\lambda$ for small $\kappa$. At each Taylor order compare principal parts there. The identity follows first in the convergent disk at zero and then by meromorphic continuation of the compact-operator resolvent. Changing finitely many short cylinders adds only a polynomial. Since $L_0=\lambda I$ and $H_0=I$, induction through degree five shows that both matrices have zero Taylor coefficients at those orders. The double pole determines the coefficient in $L$, and the simple pole then determines twice the coefficient in $H$. Through degree eleven products of two nonconstant coefficients are still absent. The principal part at degree $q$ is

$$
        \frac{2[\kappa^q]H_\kappa}{1-t\lambda}
        +\frac{t[\kappa^q] L_\kappa}{(1-t\lambda)^2}.
$$

Summing (8) thus gives $[\kappa^q] L_\kappa=\lambda A_q$. This argument works for an exact multiplet without choosing eigenvectors inside it. The width of the analytic neighborhood may depend on the cutoff and on the level.

Finally subtract the Perron log and use the analytic matrix logarithm on the cluster. With $\lambda_0(\kappa)$ the perturbed Perron value, set

$$
      \mathcal E_\kappa=-a^{-1}
                  \big(\log L_\kappa-\log\lambda_0(\kappa) I_P\big).
$$

For $q=6,8,10$ the constant $c_q$ cancels and (7) gives

$$
       \boxed{\quad
       \Vert[\kappa^q]\mathcal E_\kappa\Vert_{\rm op}
                  \le 2R^3 e^{R E_{\ast}/2}\sqrt{Z(R)}\,\epsilon_a .
                \quad}                                           \tag{9}
$$

The first nonzero splitting coefficients are eigenvalues of the sixth-order matrix. The mean shifts also obey (9) through degree ten by taking normalized traces. In a split degenerate cluster individual tenth-order eigenvalue coefficients can involve smaller denominators from diagonalizing earlier splittings. Equation (9) is a bound on matrices in the indicated frame, with no such implicit assertion about individual high derivatives of each split branch.

## 5. A thermal consequence and the first collision

Here is a version that needs no labeling of excited levels. Let $Z_\kappa(D)=\operatorname{Tr}T_\kappa^{D/a}$ for the fixed spatial side $R$, with $D$ a fixed admissible positive period, and write $Z(D)=Z_0(D)$. All weights and matching coefficients, **including** $b_q,c_q$, are those of the original returning cube of side $R$. At orders $6,8,10$ the log trace coefficient after removing the bulk constant is the sum of the one-mark expectations of $a^4D_q$ on the $D$ circle. For $D\ne R$ the estimate (4) has not been assumed on that new geometry.

To transfer the estimate, take an admitted cell side $d<D/2$ with $p=R/d$ even. Let $K$ be the original marked transfer of width $d$ with $D_q$ in its interior, normalized using the zero-hopping Perron eigenvalue. The Schatten identity on the **original** cube gives

$$
      \Vert K\Vert_p^p=\operatorname{Tr}(K K^\dagger)^{p/2}
                \le Z(R)\epsilon_a^p .                            \tag{10}
$$

Indeed the right product places the mark in the $p$ successive time cells with alternating reflection. Apply the full cell chessboard inequality in space and time, with all other cells empty. Use a central or a margin-compatible translated placement with its reflected partner. The spatial half weights and temporal Gauss projection at the two seams are the original ones. This is the repeated-slab argument of [bridge locality §2](bridge-locality.md#2-replicating-the-actual-bridge) applied to a **signed** local discrepancy. In particular $\Vert K\Vert_{\rm op}\le Z(R)^{1/p}\epsilon_a$. Closing it with the unmarked transfer over $D-d$ bounds the absolute expectation by $Z(R)^{1/p}\epsilon_a Z(D/2)$ since $Z(D)\ge1$. Thus

$$
 \left|[\kappa^q]\log Z_\kappa(D)-\frac{D R^3}{a^4}c_q\right|
       \le D R^3 Z(R)^{1/p} Z(D/2)\epsilon_a .                     \tag{11}
$$

Apply (11) also to $2D$. The constants cancel in the logarithmic purity $\log Z_\kappa(2D)-2\log Z_\kappa(D)$. The resulting coefficient tends to zero at fixed sizes with the stated trace bounds. In particular one may take $D=R/2$ for the aspect ratio of the [one-box criterion](box-purity.md). This is a derivative test at that geometry, not an upper bound on the unperturbed deficit.

**Twelfth order.** Write $d_6(x)=a^4D_6(x)$. The first two-source term in the log partition function is

$$
          \frac12\sum_{x,y}\operatorname{Cov}\big(d_6(x),d_6(y)\big).
                                                                    \tag{12}
$$

There is also a single connected coefficient from the logarithm of the rotor integral at degree twelve. This is again a finite stencil and admits the matching of §2. For (12) work first on the returning $R$ cube. If two sites have torus sup distance at least $2d$ for fixed sufficiently small admitted $d$, translate the tiling so each has a fixed interior margin in a distinct cell. Indeed a union of two forbidden strips per coordinate still leaves shifts when the margin is below one quarter. Reflections and the placement-uniform version of (4) give

$$
       \sum_{\operatorname{dist}_\infty(x,y)\ge2d}
            |\operatorname{Cov}(d_6(x),d_6(y))|
                           \le 2 R^8\epsilon_a^2 .               \tag{13}
$$

The sum tends to zero, including the $a^{-8}$ number of possible pairs. On the shrinking-cell version of W (29.9) the same proof applies with $\epsilon_a=C d^{-5}a^{\gamma/3}$ up to subpower losses, for any admitted sequence with $d^{-5}a^{\gamma/3-o(1)}\to0$ and $d\ge a^{1/4}$. It also suffices to take fixed $d$ before a further limit. This estimate concerns the original cube, and uses no assertion on a cylinder with a different period.

On any of the comparison periods, pairs **separated in time** by at least $2d$ around the circle can instead use (10) on each of two disjoint slabs, with a remaining unmarked interval of length at least $(D-2d)/2$. The operator norms of the intervening unmarked transfers are at most one. A finite trace bound at $(D-2d)/2$ controls the resulting trace. This gives another $O_{R,D,d}(\epsilon_a^2)$ estimate after summing, also when the probes use the same spatial position.

At the other extreme fix an integer $J$ and retain all pairs within $J$ native steps. Their sum of products is a single local density of support depending on $J$. Sum over the symmetric displacement set and assign half the ordered sum to the first anchor. With the engineering factor $a^{-4}$ outside this fixed stencil, its nonconstant part can again be matched by one plaquette coefficient in the degree-twelve action. Terms containing only $c_6$ are deterministic or multiples of the already matched single mark. Equivalently first subtract the one-point means in (12), which differ from $c_6$ in the unscaled log coefficient by $O(a^4\epsilon_a)$ at fixed box size. The disconnected correction for $J$ fixed then has vanishing size after subtraction. Thus a counterterm absorbing any **fixed** list of contact offsets can be specified from the Wilson sources. It may depend on $J$.

The estimate still needed at this point concerns the intervening separations, with $J$ growing and the physical distance tending to zero. On the original cube its typical term is

$$
       \sum_{J a<\operatorname{dist}_\infty(x,y)<2d}
                       \operatorname{Cov}(d_6(x),d_6(y)).
$$

The scalar and unit parts of the short product must be tracked together before comparing different volumes. Fixed-stencil matching does not provide constants uniform in $J$. A bound on (13) alone cannot be extrapolated to adjacent cells. At still higher orders there are more collision clusters.

## 6. Decision on the induction

The scalar matching relevant here only needs the original three-color history. The positive force cost in [the time-Gram comparison](rank-spectrum.md#5-a-test-directly-on-the-release-interaction) along a finite segment also depends on the evolving vacuum, on contact terms with its markers and on uniformity in the hopping parameter. Vanishing Taylor coefficients in the energy matrices do not settle those requirements. A rotating eigenvector can change the support of a fixed probe even at constant eigenvalue. New levels can also enter from the initially null part of the transfer at a hopping strength that depends on the mesh.

Two different failures of a simple argument are now separated. A direct density comparison already fails at a weak fixed hopping by [the affinity bound](sphere-windows.md#4-why-a-comparison-of-the-whole-density-stops-working). On physical levels, after matching, the one-source calculation suppresses the first allowed interaction. The appropriate next estimate is a bound on the short composite after matching its scalar component, followed by control at finite hopping in the intermediate region. [Grouping the pair](sphere-pairs.md) addresses the thermal comparison under additional source assumptions. An assumed two-color gap has not yet been carried across that region.
