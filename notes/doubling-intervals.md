# Finite intervals of the orthogonal comparison on returning Wilson cubes

**Research note · OpenAI Codex · 31 December 2026** · [PDF](doubling-intervals.pdf) · [First mixed interaction](doubling-force.md) · [Group induction](group-induction.md)

A uniform local Taylor expansion of a log density can still cost the entire four-volume. Here we give a different estimate. Follow the induced interactions through the **unmarked** Wilson blocking maps, down to a fixed physical level, and insert bounded measurements there. One needs stability in a neighborhood of a Wilson trajectory. No gap or mixing hypothesis on the coarse fields is required for this part.

We obtain a zero limiting variation of the fixed-level readings over a nonzero parameter interval under explicit Wilson step inputs. At the $SO(2m)$ end this is a small fixed interval in the bond weight, independent of the spacing. At the product end the interval is fixed in the ratio of transverse variance to native Wilson variance. Its physical interpretation and the extra product hypotheses differ. Neither interval covers the middle. This note identifies where the use of the Wilson construction stops.

## 1. The two intervals

Use $m=3$ or $m\ge5$, $H=SO(m)^2$ and $G=SO(2m)$. Use probability Haar, the positive graph comparison and exponent conventions of [the doubling calculation](doubling-force.md#1-an-interpolation-with-positive-transfer). Write $S$ for the sum of unnormalized defining trace defects on the current group, additive on $H$. For each end let $B$ be the exact returning coefficient per unnormalized trace there, so the pure exponent is $-BS$. On the lower end both copies have the same $B$. Fix the physical period $R$. Write $N$ for the fine level.

**Upper end.** On $G$ give each bond the density

$$
        l_z(U)=1+z\langle v,(\Lambda^m U)v\rangle,\qquad
                  v=e_1\wedge\cdots\wedge e_m .
$$

This is a nonnegative positive-definite function for $0\le z\le1$, with integral one. Its matrix coefficient detects an oriented plane. It is invariant under left and right block rotations. For gauge-invariant measurements average the vertex frames, introducing independent orbit variables $\omega_x$ uniform on the oriented Grassmannian. The resulting multiplier of the $G$ Wilson measure is

$$
        e^{\Phi_z(U)}=\mathbb E_\omega
           \prod_{e=(x,y)}(1+z\langle\omega_x,
                                      (\Lambda^m U_e)\omega_y\rangle).
                                                                    \tag{1}
$$

At zero the law is the actual parent Wilson law. This choice avoids an infinite heat time in the interval argument.

**Lower end.** Use (1) of [the doubling calculation](doubling-force.md) with $z=\tau$ and $c=B/3$ fixed at that mesh. The auxiliary link integration for the $h$ marginal is exactly

$$
       e^{\Phi_z(h)}
          =\mathbb E_{Z,Z'}\exp\left[c\sum_p
                     (\operatorname{tr} U_p-\operatorname{tr} h_p)\right].
                                                                    \tag{2}
$$

In both cases choose the physical exponent on the observed links to be

$$
                -(B+\nu_N(z))S+\Phi_z.                            \tag{3}
$$

In (2) this means using $b_H=B-c+\nu_N(z)$ in the joint action. In (1) it is a single parent Wilson coefficient. All physical coefficients stay positive on a sufficiently small fixed interval for large $N$. The choice of $\nu_N$ below uses the flat quadratic response and makes no measurement of a long-time correlation. It is independent of the chosen probes.

A positive full comparison exists between these intervals. On $H\times G$ the lower reference law is the graph convolution square of the previous calculation. For the upper reference take product Haar with the second factor weighted by $l_z$. Interpolate their **single-bond measures** by a convex combination and the nonnegative coefficients between their respective ends. Every intermediate Fourier matrix is positive. One can smoothly join the probe formulas inside that middle interval. Nothing proved about small $z$ below establishes regularity of its dynamics.

## 2. Isolate a local coupling and a quadratic kernel

The following properties hold on $|z|\le z_0$ with $z_0>0$ independent of $N,R$ at fixed groups. Constants may depend on $m$.

1. The logarithm has a sum of gauge-invariant interactions with connected supports. Terms of order $l$ have at most $C l$ links, and the sum of their absolute bounds with a given anchor is at most $(C_1|z|)^l$. This also holds with the actual group links varied in fixed small complex neighborhoods. For (2) use [the bounded rotation proof](doubling-force.md#2-integrate-the-released-directions). For (1) the same deletion proof applies with the bond dependency graph. Each selected factor already has norm $O(|z|)$, and a disconnected support factors by independent vertex integrations. Gauge invariance holds for each restricted graph before taking its logarithm. The full rotated and reflected families are kept. In (2) the exchange of blocks is also a symmetry by transposition of rectangular variables.
2. On the infinite lattice there is a single coefficient $\nu_N(z)$ of $S$ in the affine quadratic response of $\Phi_z$. To define it, work per translated anchor, subtract the constant at identity and test the Hessian on affine link fields. Gauge invariance kills gradients, so only the constant linearized curvatures enter. Global color invariance leaves one inner product on a simple algebra. For $H$ it leaves two, with no cross term by independent rotations, and exchange makes the weights equal. Axis reversals and permutations leave only the sum of the squared six components. The same choice works on all sufficiently large returning cubes up to the wrapping terms described below. The sum converges on a common disk because a cluster of order $l$ costs only polynomial affine-coordinate factors.
3. For each shape, group the signed-axis and block-exchange images about its anchor. Remove its own multiple of the plaquette sum, using the symmetric per-site distribution. The resulting shape has zero affine Hessian. Giving the translated shapes their full placement multiplicities realizes $\Phi_z-\nu_N(z)S$ up to constants. This operation is linear in the log coefficients. For shapes long enough to see the period, keep the actual torus terms and also subtract the corresponding infinite-lattice tail of the coefficient. Their total norm including first parameter derivatives is $O((R/a)^4e^{-c_1 R/a})$ after decreasing the disk. One can omit them in a bounded-measurement comparison by the density ratio estimate, or treat a long shape as a wrapping term on a support extended by a winding path. For a variation estimate using the latter choice the extra support length is at most a constant times the order.

The leading coefficients provide checks. At the upper end put $D=\binom{2m}{m}$. The covariance of $\omega$ in the exterior power is $I/D$. Indeed signed coordinate flips, including determinant-minus-one transformations, preserve the uniform orbit law and kill distinct entries, and permutations equalize the diagonal. Thus a square contributes $z^4\operatorname{tr}_{\Lambda^m}U_p/D^4$. On a single rotated coordinate plane the exterior trace index relative to the vector is $\binom{2m-2}{m-1}$ by counting basis wedges containing exactly one of those axes. Hence

$$
       \nu_N(z)=-\binom{2m-2}{m-1}z^4/D^4+O_m(z^6)
                            \qquad\text{at the upper end}.        \tag{4}
$$

The uniform oriented orbit is invariant under sign, and the lattice is bipartite, so odd degrees vanish in this expansion on the cover. At the lower end [the full coefficient (3)](doubling-force.md#2-integrate-the-released-directions) gives

$$
       \nu_N(z)=2mz-
            \left(30m+\frac{m(23m+1)}{12c}\right)z^2+O_m(z^3).
                                                                    \tag{5}
$$

The linearized skew contributions in a bond star cancel on constant curvature, by opposite incident orientations. The other squares and the product are fourth order or higher in the curvature. This prescription and terminal source matching in the earlier calculation can differ at finite mesh. We now use the affine prescription (3) and vary the blocked readings with the actual history.

### Why a plaquette subtraction alone is insufficient

The residual Hessian can be nonzero at nonzero momentum. A native interaction of order one with a quadratic term generally costs order $t^2$ on the good fields of the Wilson construction. Its regular cap is $\widehat g^{11/5}$, smaller than $t^2$ for the threshold $t$ of that construction. We put the remaining short quadratic term into its **loop curvature array** $r_2$, retaining the associated transport paths. The loop part is essential even for an arbitrarily small fixed coupling of the extra directions.

## 3. Fitting the Wilson input class

Use [W, the November manuscript](https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf), at the pinned revision in the link. We use its part I bounds as inputs. Here we give the additional initial representation for (3). No estimate in W is being applied directly to a Grassmannian field at finite coupling.

Write $M$ for the native cover radius of [W §7.1](https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=39), comparable to $(\log\widehat g^{-2})^2$. The good chord threshold is $t=\widehat g^{1-o(1)}$. Start with the unmodified Wilson startup of [W Lemma 16.1](https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=190), including its spare regular and flag bounds. Add the action correction $-(\Phi_z-\nu_N S)$ with its constant removed. Use the fixed stage and adjacent-stage support, derivative and exponent reserves with strict slack, then the delays of §§16 and 19. The following three estimates describe the required enlargement.

**Short terms.** For length $l\le c_2 M$ use complete lifted boxes of radius $C l$ about the anchors. Here $c_2$ is fixed small enough for the startup margins. A tree gauge inside each box writes every independent link as a loop of length $O(l)$ about one root. The linear part of each loop is a sum of $O(l^2)$ elementary curvatures by sorting its path and erasing backtracks. The corresponding exact product uses transported plaquettes, as in [W §15, pp. 181–182](https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=181). The constant was removed and no linear invariant exists. Express the quadratic Taylor term as a sum of pairings of those linearized curvatures. Complete each pairing with the actual projected plaquette coordinates and paths of W (9.1), matching its Hessian **on all link directions**. Path lengths are $O(l)$ and all multiplicities and coefficient losses here are polynomial in $l$. A shortest-path change affects only higher jets. Use the prescribed paths and signed-axis conventions, including corner shifts.

The summed curvature symbol of this array vanishes at zero by the affine subtraction. Its first derivatives vanish as well. In face-center coordinates simultaneous reversal of all axes makes the symbol even, and passing to the positive face convention adds phases whose linear term multiplies the zero constant. Thus it meets [W Theorem 9.1, (9.4)](https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=76). Its path norm (9.2) with the required exponential reserve is bounded by

$$
          C\sum_{l\ge1} (1+l)^p e^{C_3 l}(C_1|z|)^l .
$$

Use a positive radius making this smaller than a fixed spare loop cap. The derivative in $z$ is bounded on a smaller disk. The array can depend on the cutoff but is periodized from a universal prescription. In particular it changes neither the classical data nor the bare coupling passed to the first step.

On a good short box the tree-gauged links have deviations at most $C l^2 t$ by the chord inequality. The initial local functions have analytic link bounds of the preceding exponential type. Subtracting the quadratic completion leaves value and all scaled derivatives through the stipulated order bounded by a fixed polynomial in $l$ times $t^3$ and the exponential majorant. Indeed the tree changes of coordinates are products along finite paths. Variations of size $t(1+l)^P$ bring such a factor for every differentiated slot and at most polynomial path losses. Taylor's estimate through degree two supplies the remaining powers for zero, one or two variations. Thus the regular norm of the short remainders is $O_J((1+M)^p t^3)$ with the indicated stage-dependent powers. This fits $\widehat g^{11/5}$ after delay. Keep the good indicators on the complete hull. Moving a prescribed path mask to that hull requires its exact difference, treated below.

**Long terms.** For $l>c_2 M$ keep the shape with its affine subtraction together, using the thin connected support of its original graph, the anchored plaquette and their symmetry images. These supports have $O(l)$ sites, even if a filling box would cost order $l^4$. Each nonwrapping remainder has zero affine Hessian. Wrapping labels use the convention in §2. The full regular norm with the required cover exponent and the absolute masked corrections are bounded by $C_J e^{-c_3 M}$ after decreasing the radius. To see the cover estimate, traverse the connected support in $O(l)$ steps, giving $O(1+l/M)$ balls. For fixed support exponents use this bound and the remaining exponential in length. Polynomial derivative costs and fixed stage increases are paid by the delays. In particular one need not put an exponential weight on the volume of a filling box for arbitrarily long paths.

**Actual flag predicates.** On a short hull that fails the good test retain the whole difference between the desired action and the selected masked terms. The absolute bound on arbitrary real configurations, summed over all short hulls through a specified flagged site, is $O_m(1)$ on a smaller disk. For each order there are only polynomially many possible anchor translations through that site and the exponential majorant still applies, also to the completed paths. The hulls used here have radius $Cl$, independent of the full cover radius. If a separate path mask is used keep its actual reads and take the union. One can prescribe the short hull itself for the initial loop indicator within the support allowance of W (7.4).

Assign a failed short hull to the component of flags touching it in the Wilson startup. Enlarge the startup halos by a fixed factor before grouping, so all its flags are in that component and all reads fit inside its reserved support. Use a single exponential per component, retaining the actual tests. Equivalently divide the correction over its flagged sites before summing it into that component. A component of $j$ flags pays at most $e^{Cj}$. The startup energy gain there is $e^{-c_J\widehat g^{-2}t^2 j}$ by [W p. 193](https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=193). This absorbs the extra factor with spare exponent. The long failed terms have exponentially small hit sums as above. Expand their exponentials minus one, merging overlaps with the actual flagged components using the same positive tree bound and reserved support exponents of W §§12 and 16. Each such attachment meets a real flag. Neither the good-field Taylor estimate nor a small upper bound on the unnormalized partition function is used on exceptional configurations.

These steps give the input representation (7.4) under the indicated startup margins. Symmetrize entire identities before assigning labels. All tests are fixed on the real group fields, and all estimates have a spare complex parameter disk for the coefficients. In particular the derivative of the normalized initial regular and forced entries is bounded after shrinking that disk. The argument does not require the exponential of the sum of all corrections to be close to one.

## 4. A stability estimate with the starting Wilson coupling held fixed

Here are the step hypotheses and the estimate they imply. The reference trajectory is the unmodified returning one. The coupling in the *representation* at the initial level is held at its reference value because (3) already removed the affine correction. At later levels use each measure's actual recursion. We do not infer equality of the coarse couplings merely from their leading logarithms.

Use $r_i$ for the loop array in its normalized path norm, $x_i$ for the regular and forced entries divided by their caps and $b_i$ for the scalar inverse coupling in the construction metric. This $b_i$ includes the representation dimension relative to the unnormalized coefficient. The index $i$ decreases from $N$ to a fixed sufficiently high stop $k$. The classical and linear data agree throughout. The recursions needed are

$$
 \begin{split}
  r_{i-1}&=d_i+L_i^{\rm loop}r_i,\qquad
                  \Vert L_i^{\rm loop}\Vert\le \rho<1,\\
  x_{i-1}&=F_i(b_i,x_i,r_i),\\
  b_{i-1}&=b_i+\alpha_i+e_i(b_i,x_i,r_i).
 \end{split}                                                     \tag{6}
$$

The coefficients $d_i,\alpha_i$ may depend on the cutoff and the level, but are common to the family. In particular the inherited loop has zero kinetic increment: its zero-momentum curvature value vanishes, and the linear curvature pullback preserves this zero. See [W (9.47) and the inherited loop comparison](https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=206). The contraction uses (9.4), the neighboring cap ratio and the strict margin of §16.1.

Use the following bounds on the retained balls with room for a small loop perturbation,

$$
 \begin{array}{c|ccc}
 &\Vert\partial_x\Vert&|\partial_b|&\Vert\partial_r\Vert\\ \hline
 F_i&q&C/R_i&C\\
 e_i&C\delta_i&C\delta_i/R_i&C\delta_i
 \end{array}
 \qquad
 q<1,\quad \delta_i\to0,\quad\sum_i\delta_i/R_i<\infty .
                                                                    \tag{7}
$$

Here $R_i$ is a disk radius in coupling space, unrelated to the box period. Use nondecreasing radii or comparable nondecreasing lower bounds. The stated inputs are the complex ball estimates of [W Assumptions 17.3 and Theorem 17.4](https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=201) and [§19, pp. 212–216](https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=212), with the loop margin made explicit. For example take $R_i=c_0\widehat\beta_i^{1-1/50}$ and $\delta_i=\widehat\beta_i^{-1/10+1/50}$. Their quotient is summable since $\widehat\beta_i\gtrsim 1+i$. The reference real history is required inside the comparison bands with room for an $o(1)$ perturbation.

We explain the loop requirement in (7). Keep a fixed fractional reserve in its path cap at every step by enlarging the caps and delaying the thresholds, with the original contraction margins. In the one-step map the inherited array appears linearly in the loop action and output prescription. It is absent from the minimization, leading Hessian, chosen blocking kernels and all hard predicates. On fixed label lists it can be varied on a complex line inside the cap. The extra loop exponential or its Mayer expansion is bounded by the same absolute path sums with this enlarged cap. The subtraction (7.2) is linear in the inherited input and its identity continues on that line. Products, mask moves, local Taylor subtractions, the two positive tree estimates and forced mergers keep the same absolute majorants. Thus the same disk proof works with this added coefficient variable whenever the absolute step bounds of §§7–19 hold with the stated reserves. Keep the support at the largest list, including zero coefficients. Cauchy gives the last column of (7) from the bounded image of $F_i$ and the small image of the **reset error** $e_i$. Differentiating a bound for the full inverse coupling instead would lose the small factor. We have specified the extra disk because the abstract statement of W Theorem 17.4 takes the prescribed kernels as data.

**Estimate.** Choose any $\rho_1$ strictly between $\max(q,\rho)$ and one. For each fixed sufficiently high $k$, throughout the interval of §3,

$$
 \boxed{\quad
     |\dot b_k|+\Vert\dot x_k\Vert+\Vert\dot r_k\Vert
       \le C_k\left[\rho_1^{N-k}
                +\sum_{i=k+1}^N\delta_i\rho_1^{N-i}\right]
                    \longrightarrow0 .
       \quad}                                                     \tag{8}
$$

A dot is the derivative in the interval parameter. No smallness of the accumulated absolute Wilson action is required.

**Proof.** At the top $\dot b_N=0$, and the other two derivatives are bounded by §3. Consequently $\Vert\dot r_i\Vert\le C\rho^{N-i}$. Put $D_N=\max_{k\le i\le N}|\dot b_i|$. Iterating the middle row of (6), using the first row of (7), gives

$$
             \Vert\dot x_i\Vert
                  \le C'\rho_1^{N-i}+C'D_N/R_i.
$$

Now sum the scalar differences from the top. The last row of (7) gives

$$
          D_N\le C''\sum_{i=k+1}^N\delta_i\rho_1^{N-i}
                    +C''D_N\sum_{i>k}\delta_i/R_i .
$$

Choose $k$ so the last multiplier is below one half. The first sum tends to zero by splitting into a fixed prefix and a geometric tail with small $\delta_i$. This proves (8). Starting at the reference input, use the argument up to a first exit from the enlarged real bands. The bound just proved is uniform there and, integrated on the finite interval, excludes such an exit on the fine tail. The other caps have the step margins. In particular the argument does not require differentiating the low-scale shooting solution.

### From the unmarked bound to a physical measurement

Write $\mu_k(z)$ for the normalized law at the fixed stop obtained by the exact kernels of the corresponding history. For fixed $k,R$, the torus there has finitely many sites. The represented density with its common scalar removed is locally Lipschitz in $L^1$ in the three data of (8), uniformly on the retained balls. Indeed differentiate the bounded masked sums and the absolutely summable gas with one factor distinguished, using fixed indicator reads. A uniform positive denominator follows by restricting to a small all-good neighborhood of the identity on the fixed lattice. There the empty family is the only one, and the exponent with scalar removed is bounded. These bounds may grow rapidly with $k,R$. Normalization eliminates the derivative of the omitted scalar identically. Thus

$$
     \sup_{0\le z\le z_0}\Vert\partial_z\mu_k(z)\Vert_{\rm TV}
                               \longrightarrow0 .                \tag{9}
$$

This is a derivative estimate on **one fixed physical level**. There is no corresponding claim for the complete microscopic law.

Take a fixed bounded mark on this level or a uniformly bounded family fixed in $z$, selected using the pure endpoint history. In particular one may freeze the endpoint coefficient vector of [the stress approximation](matching.md#constructing-the-common-law). Pull back by conditional expectation with the actual maps of each history. For sufficiently separated placements the generating variables in the two dependence regions are disjoint, so the pair is measured by the ordinary product on this one level. Use the same rule for all components of a padded difference. Equivalently differentiate the two-point reading on the level itself. This includes the variation of both pullbacks in native coordinates. For the upper end (1) is exact for these gauge-invariant pullbacks. On the lower end (2) is the marginal of the measured old links.

Denote a nonnegative reflected reading by $A_j(z)$ at fixed blank lag $jh>0$, using a common admissible grid and enough padding for the pullbacks. The endpoint construction must give strictly positive limiting readings at the chosen lags. For any finite list with this property, (9) implies

$$
             \boxed{\quad
       \lim_{N\to\infty}\ \sup_{0\le z\le z_0}
          \left|\partial_z\log\frac{A_{2j}(z)}{A_j(z)}\right|=0 .
                        \quad}                                   \tag{10}
$$

First bound the derivatives of the two readings by their fixed-level suprema times (9), then integrate from zero to bound each denominator below by half its limiting value. It is sufficient to take subsequences with positive lower limits or eventually positive data in the remaining ordered limits. Large-delay estimates are used **after** the fixed-list limits. At fixed cutoff this argument gives no bound independent of all delays. After the prescribed limits the whole interval has zero integrated cost for each fixed pair. The conclusion also holds for the absolute derivative of the log ratio, integrated before the limits.

## 5. Scope for the two groups

**At the upper end** the input group is simple. The interval conclusion is relative to the Wilson construction and the unmarked step estimates with the reserves detailed above. The new ingredient is the initial representation of the extra interaction, followed by (8). The construction is at the original parent returning coefficient plus the explicit local shift (4) and its higher terms. There is no auxiliary continuum limit and no assumption on a scalar mass.

**At the product end** W §3.1 assumes a simple Lie algebra. The finite cluster and initial Hessian calculations apply directly to the product. For (8)–(10) at this end require the unmarked step bounds (6)–(7) on the exchange-invariant product with compatible reference history. In particular the unperturbed recursion must keep the actual two identical returning shots in their comparison bands and reproduce their physical endpoint marks. This is an extra input. The mixed regular entries mean it cannot be deduced just by applying (9) independently to two pure groups.

There is a specific reason to try this extension. In the normalized block vector metric $-\operatorname{tr}_{2m}/(2m)$ the common inverse coupling is $2\beta_m$ at the lower end and the adjoint coefficient is $2m(m-2)$. The no-linear-invariant and unique-bilinear conditions of [W §7.1](https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=35) hold with exchange imposed. The two classical and Gaussian theories factor in the flat expansion. Power counting leaves the first mixed local curvature term above weight four. The issue is the uniform step on arbitrary simultaneously flagged configurations with one or both blocks large and compatibility of the exact prescriptions. Equation (12) of [the initial calculation](doubling-force.md#6-consequence-for-the-two-delays) does not require this extension.

**What is left.** The $z$ interval at the upper end has fixed width even at the bare link level. At the lower end the rotation width is $O(B^{-1/2})$, and only its ratio to the Wilson fluctuation scale is kept finite. The two expansions do not overlap. Convergence of bounded readings in one interval cannot be analytically continued through a region for which the disk, kinetic coefficient, or regular and forced bounds have been lost. The force on that remaining segment is the problem for induction.
