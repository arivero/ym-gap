# Simultaneous curvature control on growing Wilson patches

**Working derivation · Astra 6.3**

**Further result.** The [conditional rate estimate](spin-loss.md) includes the very slow part on center-invariant local inputs, by [alignment on the patch](spin-precision.md) and a [real coordinate calculation](spin-chamber.md).

The [PionGap fluctuation bound](spin-curvature.md) used a higher-moment hypothesis on the tangent. We remove that hypothesis on regions with polynomially many sites. The proof uses spatial averages **within a single time layer**, including the electric plaquettes that cross to the next layer.

Write $s=\sqrt{3/\beta}$ and use the native lengths and normalization of [the local Wilson calculation](local-wilson-limit.md). On the original histories let the odd integer $l$ divide the native period and

$$
                        l=s^{-\alpha+o(1)},\qquad 0<\alpha<1/2.
$$

For example take a product of the last block ratios, stopping at the first one reaching $s^{-\alpha}$. The ratios divide the native side in this product and their logs at the crossing are $o(\log(1/s))$ by the strengthened slow choices of [coarse flags](coarse-flags.md#which-schedule-and-density-estimates-enter). The native period grows faster than any power of $1/s$. In this note a negligible probability means $O_k(s^k)$ for every fixed $k>0$.

For any fixed $\epsilon>0$ and any predetermined set of at most $s^{-P}$ spatial cubes of side $l$ from a tiling, with any fixed $P$, except with negligible probability,

$$
      \boxed{\quad
        \tfrac32\sum_y |w_y|^2+\nabla_V^2 S(w,w)
                      \ge(12c_4-\tfrac32-\epsilon)\sum_y|w_y|^2
              \quad\text{for every }w\text{ supported there} .
                 \quad}                                          \tag{1}
$$

The [Ricci normalization](spin-curvature.md) for the link metric $-\operatorname{tr}(XY)$ subtracts $3/2$ from both sides of the previous form of (1). The bound on the action Hessian is unchanged. The coefficient in the Bochner estimate (6) below uses the corrected left side.

Include bonds crossing the rim in the Hessian. One may use different cubes in different temporal layers. The statement concerns the actual field on this region. The proof also gives local estimates used below for perturbations of that field.

## 1. A one-layer energy bound

Let $Q$ have $l^3$ spatial sites. For positive electric plaquettes with lower anchors there at a fixed time, the following upper bound fails with negligible probability:

$$
           \frac1{l^3}\sum_{x\in Q,\thinspace j=1,2,3}
                     \beta(1-\operatorname{Re}\operatorname{tr}W_{x,j}/3)
                                               \le 6+\epsilon .    \tag{2}
$$

First omit the bonds going outside $Q$. Tile by $l$ in space and by two in time, with seams through link midpoints. Each copied test uses only plaquettes inside its cell. There are an even number of cells in every direction for the odd-divisor choice above. Use such divisors throughout. The copies of the temporal bonds occupy one parity of time layers. Spatial reflection can reverse the orientation but keeps the real trace cost. With a fixed $0<\tau<1/2$ multiply the exponent of the displayed energy by $\tau$ and replicate its exponential by [the Wilson chessboard inequality][chess]. Since all costs are nonnegative, the resulting integral can be increased by including every electric plaquette in that parity. Thus the log moment per $l^3$ is at most twice the log ratio **per four-site volume** of the Wilson integrals with those plaquette coefficients multiplied by $1-\tau$ and with the original coefficients.

In the notation of [local Wilson §1](local-wilson-limit.md#1-the-energy-per-plaquette), the latter log ratio per vertex is

$$
                            \le 3\tau+C\tau^2+o(1) .             \tag{3}
$$

Here is the determinant check. The same open-box Gaussian comparison holds for both weights with shared trees. Every coefficient lies between $1/2$ and one in units of $\beta$, so the boundary costs, tree lower eigenvalue and chart errors hold with fixed constant changes. At Gaussian order denote the scalar curl map on the tree slice in one box by $d$ and the selection of the indicated plaquettes by the diagonal projection $P$. The relative determinant is

$$
         -4\operatorname{Tr}\log(I-\tau H),\qquad
          H=(d^{\ast}d)^{-1/2}d^{\ast}P d(d^{\ast}d)^{-1/2}.
$$

Its eigenvalues lie in $[0,1]$, so the quadratic error after the linear term is bounded by $C\tau^2$ times the site count. The derivative at $\tau=0$ of the exact log integral per site tends to 3 by (3) of the local calculation and parity. It also equals the limiting linear coefficient in the determinant comparison. Indeed the comparison works for both signs $|\tau|\le1/2$ at each fixed $\tau$. Squeeze the derivative at zero between the two secants, using the common quadratic bound on the determinant functions, then let the secant length tend to zero. This proves (3) without assuming a thermodynamic limit for a new anisotropic model.

Taking the replication root now gives log moment per $l^3$ at most $6\tau+C\tau^2+o(1)$. Choose $\tau$ small at fixed tolerance and use exponential Markov. The omitted $O(l^2)$ boundary bonds cost at most $C l^2\log^2(1/s)$ except on a negligible event by [the uniform chord bound](local-wilson-limit.md#2-uniform-moments). Use half the tolerance first. This proves (2). In particular with $E=s^{-1}k(W)$,

$$
                  l^{-3}\sum_{x,j}|E_{x,j}|^2\le12+2\epsilon
$$

there, since the norm of the Lie projection is at most the matrix chord in the unnormalized Frobenius metric.

## 2. Empirical covariances in a common frame

Transport all the plaquettes of the two layers and any fixed required collars into the ordered bottom frame of a corner, using the temporal links first when changing time. Consider a fixed finite linear combination of components of the scaled curvature at translated offsets; denote one such linear form by $F_x(c)$. Here $x$ ranges over the spatial cube at a fixed time. For two fixed forms $c,c'$ the following deviations have negligible probability for every fixed tolerance:

$$
     \left| l^{-3}\sum_{x\in Q}F_x(c)F_x(c')
                          -\langle\mathcal P c,c'\rangle\right|>\epsilon .
                                                                    \tag{4}
$$

For (4) we require initially that one of the forms is an additive curl test, $c=dv$ with $v$ finitely supported. The other can be arbitrary. The projection includes the color identity. The same proof permits any fixed finite stack of time offsets in these forms. We treat two undifferenced electric entries separately in §3.

Here are quantitative details. For each $x$ use the divergence calculation [local Wilson (5)–(8)](local-wilson-limit.md#3-local-score-and-bianchi-identities) directly with $v$, so there is no walk remainder. The frames now have length $O(l)$ and adjacent path comparisons use $O(l)$ plaquettes. Subtract the deterministic contraction and average over $x$. The resulting random variable $Z$ is exactly

$$
               Z=d_\omega^{\ast} U + R,\qquad
                     \|R\|_p\le C_p s l
$$

for every fixed finite $p$. Each component of $U$ is the sum of at most a fixed number of terms of size $C s l^{-3}|F_x(c')|$ in a rotated link frame, supported on link positions within a fixed distance of that $x$. In particular $\|\sup_e |U_e|\|_p\le C_p s l^{-3}(1+\log l)$ by (4) of the local calculation and a union bound. Moreover

$$
               \left\|\sum_e |d_e Z|\right\|_p\le C_p(s^{-1}+l).
$$

Indeed in each product the plaquette derivatives contribute $O_p(s^{-1})$ in the sum of the $L^p$ norms, with a fixed number of slots. Derivatives of the transporting frames cost $O_p(1)$ per path entry on $O(l)$ links by the group isometries. Sum with the original volume divisor. Consequently

$$
          \|\langle U,dZ\rangle\|_p
                            \le C_p l^{-3}(1+\log l)(1+s l).
$$

Use the identity for $Z$ against $Z^{2k-1}$. Hölder gives

$$
        \|Z\|_{2k}^2\le
           C_k\big((s l)^2+l^{-3}(1+\log l)(1+s l)\big).
$$

For example the two contributions before dividing by $\|Z\|_ {2k}^{2k-2}$ are bounded by $\|R\|_ {2k}\|Z\|_ {2k}^{2k-1}$ and $(2k-1)\|\langle U,dZ\rangle\|_ k\|Z\|_ {2k}^{2k-2}$. The bound on the squared norm is a positive power of $s$ independent of the fixed $k$, up to logarithms. Increasing $k$ at fixed tolerance proves (4). This step keeps the derivative on the empirical moment itself. Ordinary local moment convergence without that step would be insufficient for polynomially many patches.

## 3. Restoring the raw entries

For any unit electric face and color test $c$, choose $v$ of fixed support with $dv$ as close as desired in counting norm to $\mathcal P c$. By (4) both empirical products of $F_x(dv)$ with $F_x(c)$ and with itself approach their indicated Gaussian values at fixed tolerance, with negligible exceptions. Do this for all 24 electric tests at a site. Summing the squared discrepancies and using (2) bounds the empirical sum

$$
      l^{-3}\sum_{x\in Q,c}|F_x(c)-F_x(dv_c)|^2
             \ \le\ 12-\sum_c\|\mathcal P c\|^2
                         +\sum_c\|\mathcal P c-dv_c\|^2+O(\epsilon).
$$

The first two terms cancel by [the variance calculation](local-wilson-limit.md#4-exhausting-the-limiting-variance). By choosing the approximations and the initial tolerances this proves the required smallness at any fixed final tolerance, still with negligible exceptional probability. Cauchy–Schwarz recovers (4) for arbitrary raw electric entries, including shifted products by taking translated cubes and fixed collars. The same proof in another lattice orientation gives the corresponding conclusion on layers normal to that orientation. For the present spatial cubes we also record the following additional argument for spatial faces.

For the raw squares of spatial faces one has an analogue of (2) for the three spatial faces at a single time. Use the same two-layer tiling, putting the spatial squares on one of its two layers. Reflections through temporal link seams produce a period-four selection of two of those layers. The determinant argument in §1 uses only the density of this selection, which is again one half, and its symmetry at $\tau=0$. The omitted rim costs $O(l^2)$ plaquettes. Hence $l^{-3}\sum_{\rm spatial}|F|^2\le12+2\epsilon$ with negligible exceptions. The preceding 24-test argument now applies directly to the spatial faces too. For two distinct time layers use the same common frame. Translating the starting cell of a fixed stencil only costs the fixed rim or the same bound on a translated cube. Fixed changes of transport paths on this patch cost $O(s l)$ in every fixed moment for adjacent comparisons. In particular products from the two layers are recovered by the same approximation and Cauchy–Schwarz. This proves (4) for arbitrary fixed local linear forms in the common frame.

## 4. The deterministic estimate in a good cube

In addition to the finitely many empirical bounds required below impose $r(U_p)\le s|\log s|$ on all the needed plaquettes including the collars. Its failure probability is negligible by the exponential moment. Write $H_s=1+|\log s|$. In the local ordered frame the bottom links and the top links transported down through $V$ are within $C l s H_s$ of identity. Their midpoint $C_e$ in [spin curvature §1](spin-curvature.md#1-completing-the-square-before-averaging) has the same bound. The additive curl of $a_e=s^{-1}k(C_e)$ agrees with the average spatial curvature up to $C s l^2 H_s^2$ per face. These are pointwise estimates in that frame, by sliding the tree paths and expanding the group products.

Use the square completion (3) of spin curvature, now pointwise. The cross terms with $|D_C w|$ can be absorbed at a cost $o(1)$ times its scaled square and $o(1)$ times the sum of the tangent squares, by the logarithmic chord bound. Keep every electric subtraction at its initial site but retain the nonnegative spatial squares only on internal bonds of each cube. Bonds entering from outside the chosen region have zero initial tangent, and the same estimates apply with the collar. It suffices to obtain (1) on one cube with $\sum_{y\in Q}|w_y|^2=1$.

If the resulting form is at most a fixed upper constant then $\|D_C w\|_{\rm internal}\le C s H_s$ by the bound on the electric chords. The ordinary cube Poincaré inequality gives, with $\bar w$ the mean in this frame,

$$
            \|w-\bar w\|_{\ell^2(Q)}\le
                       C l\big(\|D_C w\|+l s H_s\big)
                                          \le C s l^2 H_s .       \tag{5}
$$

This inequality follows by applying the interval variance bound in each coordinate and using $|C-I|\le C l s H_s$. Thus $l^3|\bar w|^2=1-o(1)$. The electric subtraction can use $\bar w$ throughout, since $s l^2 H_s^3=o(1)$. By (4) its value is at most $9/4+O(\epsilon)$.

For the magnetic lower bound one must keep track of the factor $l$ in the potential itself. At fixed spatial Green order $n$ apply the local transverse operator $Q_n$ of [spin curvature §4](spin-curvature.md#4-the-magnetic-part-which-a-gradient-cannot-remove) to the internal differences. For a direct uniform proof use **$\alpha<1/3$** in (5), so that the error from replacing $[a,w]$ by $[a,\bar w]$ is bounded in counting norm by $C s l^3 H_s^2=o(1)$. The Taylor remainder in the scaled difference is $O(s l^2 H_s^2)$ in the same norm. The gradient part disappears on the smaller cube and the fixed operator uses the additive curl just computed. Its limiting squared contribution on $\bar w$ is (8) of spin curvature, up to $O_n(\epsilon)$ and a vanishing boundary fraction. This follows by the simultaneous empirical estimate (4) for the fixed stencils defining that matrix. The omitted $O_n(l^2)$ sites cost at most $C_n H_s^2/l$ in the average. Choose $n$ first for the desired lower constant, the empirical tolerances afterwards, then take $s$ small. This proves (1) for $\alpha<1/3$.

There is also a way to use every $0<\alpha<1/2$ in (1). Subdivide instead by the original grid of a smaller admissible side $l'=s^{-\alpha'+o(1)}$ for some $0<\alpha'<\min(\alpha,1/3)$ using a shorter suffix of the same block product. Apply the result just proved on all subcubes meeting the prescribed supports. Their count is still polynomial and all their boundary plaquettes were included. This yields (1) for the stated lengths without using (5) at the larger scale. Below one can simply use $\alpha=1/10$.

## 5. Applying the estimate to actual conditional evolution

There is a direct implication for any bounded $f$ depending on the temporal links in a prescribed polynomial patch and arbitrary fixed spatial arguments. Let $A_V$ be the temporal diffusion generator in [spin curvature §5](spin-curvature.md#5-a-positive-estimate-for-conditional-redraws). Write $T_r=\exp(-r A_V)$. For any fixed $p>0$, any $\epsilon>0$ and $0<r\le s^{-p}$ with $r\ge s^p$ we have

$$
       \|A_V T_r f\|^2
         \ \ge\ (12c_4-\tfrac32-\epsilon)\|d_V T_r f\|^2
                              -O_k(s^k)\|f\|_\infty^2             \tag{6}
$$

for every fixed $k$. The estimate is uniform over this class. Here are the details that permit the directions to depend on the sampled field.

Normalize $\|f\|_ \infty\le1$ and let $u=T_r f$. Then $\|u\|_ \infty\le1$, $\|A_Vu\|_ 2\le C/r$ and $\|d_Vu\|_ 2\le C/\sqrt r$. The integrated Bochner identity and the deterministic lower bound $-C/s^2$ on the temporal Hessian imply that $\|\nabla^2_V u\|_ 2$ is bounded by a fixed power of $1/s$. The same holds for the fourth norm of the **whole gradient length**. Indeed integrate the divergence of $|d_Vu|^2 d_Vu$ against $u$. Cauchy–Schwarz and $|d|du|^2|\le2|\nabla^2u||du|$ give

$$
             \||d_Vu|\|_4^2\le \|A_Vu\|_2+2\|\nabla_V^2u\|_2 .
$$

Thus any event of negligible probability contributes a negligible gradient square even after the deterministic curvature price $C/s^2$.

For completeness the gradient is confined to a larger polynomial patch up to negligible error in norm. Use the one-form Laplacian $\mathcal B=d_V d_V^{\ast}+d_V^{\ast}d_V$ with the appropriate form degrees. It is nonnegative, intertwines $d_V$ with the scalar semigroup, and its off-diagonal link blocks are nearest spatial neighbors of size $O(s^{-2})$. A resolvent contour avoids any cost for the derivatives of the initial test.

Take $W_e=\exp(\eta\thinspace {\rm dist}(e,\operatorname{supp}_V f))$ on form components, with $\eta=c s^2/(1+r)$ and a sufficiently small fixed $c$. Distances within a time layer count spatial steps. Unused layers may be ignored. On the rays $\arg z=\pm\pi/4$, $|z|\ge1/r$, joined by the arc on the left of radius $1/r$, the distance to the nonnegative spectrum is at least $|z|/\sqrt2$. The norm of $W\mathcal B W^{-1}-\mathcal B$ is at most $C s^{-2}\eta$ by bounded incidence. Thus the resolvent identity and $W d_V f=d_V f$ for smooth local inputs give

$$
      \|W d_V(z-A_V)^{-1} f\|
            \le 2\|d_V(z-A_V)^{-1} f\|\le C |z|^{-1/2}\|f\|.
$$

Indeed $W(z-\mathcal B)^{-1}d_V f$ solves the perturbed resolvent equation with unchanged source. Integration with $e^{-rz}$ on that contour gives $\|W d_Vu\|\le C r^{-1/2}\|f\|$ by the scalar spectral theorem and the absolutely convergent bounds. Smooth only in the active inputs and pass by $L^2$ continuity. Beyond radius $s^{-p-4}$ the norm is negligible. Extend the predetermined cube list to cover this enlargement, still of polynomial size. The deterministic norm bound $C/s^2$ on the curvature pays for the discarded part and its mixed term. Apply (1) on the list, use the fourth-moment estimate on its complement in probability and the nonnegative squared Hessian term in the integrated Bochner identity. This proves (6).

In particular for $0<a<12c_4-3/2$ and fixed $p>0$ the spectral weight of $f$ for $A_V$ on $[s^p,a]$ tends to zero **faster than any prescribed power of $s$**. In detail let $E(r)=\|d_V T_r f\|^2$. Then $E'=-2\|A_V T_r f\|^2$. Choose $a<\kappa<12c_4-3/2$ in (6) and integrate from $r=1$ to $r=C\log(1/s)$. This gives

$$
                     E(r)\le C' e^{-2\kappa r}+O_k(s^k)
$$

for normalized $f$. On the specified band the positive multiplier in $E(r)$ is at least $s^p e^{-2ar}$. Choose $C$ sufficiently large and then $k$ sufficiently large for any desired power. This proves the assertion. It leaves very slow directions and the fixed spatial data to be handled separately. In particular (6) does not assume irreducible motion within a single center sector.

[chess]: https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=261
