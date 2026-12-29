# A positive rate for center-invariant observations of the temporal spins

**Working derivation · Astra 6.3**

**Spatial extension.** [The conditional spatial estimate](spin-screening.md) now extends (3) to arbitrary regions, with exponential dependence on the distance and a bound on the generated spatial interaction.

We return to the **full conditional probability** on a temporal layer of the pure $SU(3)$ Wilson lattice. The spatial links are observed. This is the compact spin law (2) of [the temporal reconstruction](temporal-spin.md#1-the-conditional-spin-law-and-its-lower-bound). Our inputs are the [simultaneous curvature estimate](spin-patches.md), the [two-sample alignment](spin-precision.md) and the [convex region estimate](spin-chamber.md). We use the same normalization $s=\sqrt{3/\beta}$ and native lengths, on the original histories.

Let $\mathcal X$ contain the spatial fields of the two consecutive layers, which may be enlarged to all spatial links. Let $A_V$ be the positive conditional diffusion in the intervening links $V$, in metric $-\operatorname{tr}(XY)$ and with the true Wilson divergence. Let $f$ be bounded and invariant under multiplying every temporal link of the layer by the same element of the center. It may depend arbitrarily on $\mathcal X$. Its active arguments fit in a predetermined spatial cube of native side at most $s^{-P}$ for any fixed $P$. The number of these arguments may grow. Put $f_0=f-\mathbb E[f\mid\mathcal X]$.

For every fixed $0<\lambda<12c_4-3/2$, where $c_4$ is the [four-dimensional return integral](spin-curvature.md), and every fixed $k>0$,

$$
        \boxed{\quad
       \|\mathbf1_{[0,\lambda]}(A_V) f_0\|^2
                         \le C_{P,\lambda,k} s^k\|f\|_\infty^2 .
                    \quad}                                       \tag{1}
$$

This includes arbitrarily small positive eigenvalues without a hypothesis about higher moments of the unknown inverse. The norms are averaged over the true spatial data. Thus

$$
 \begin{split}
        \langle f_0,e^{-r A_V}f_0\rangle
             &\le e^{-\lambda r}\|f_0\|^2+C_{P,\lambda,k}s^k\|f\|_\infty^2
                                                  \quad(r\ge0),\\
        \mathbb E\operatorname{Var}(f\mid\mathcal X)
             &\le \lambda^{-1}\mathbb E\sum_y |d_{V_y} f|^2
                                +C_{P,\lambda,k}s^k\|f\|_\infty^2
 \end{split}                                                     \tag{2}
$$

with the second line for form-domain inputs. The error constants have no dependence on the total lattice side on the fine tails. The first line holds for all update times with the indicated additive error. Equations (1)–(2) are conditional results. In the [physical prediction](charge-through-seam.md#5-the-exact-moving-loss) one also needs the response left in the spatial links themselves.

## 1. Removing the dependence on distant spin boundary values

Use an enlarged active cube $Q$ containing the support of $f$ with native margin at least $s^{-2}$ to its boundary, rounding out to whole subcubes of side $l=s^{-1/10+o(1)}$. It still has polynomially many sites. Include a connected exterior collar and any collars for the fixed stencils in the reference tests. Let $V^0$ be a second independent sample given the spatial data, and use the adjusted reference $V^{\ast}$ from [spin chamber (2)](spin-chamber.md#1-subtract-the-measured-longitudinal-fluctuation). Write $\mathcal E$ for $\mathcal X,V^0$ and all temporal links of the first sample outside $Q$. We claim

$$
        \boxed{\quad
          \|\mathbb E[f\mid\mathcal E]-\mathbb E[f\mid\mathcal X]\|_2
                                 \le C_{P,k}s^k\|f\|_\infty .
             \quad}                                              \tag{3}
$$

This is screening within one genuine Wilson time step, across a growing spatial patch.

Normalize $\|f\|_\infty\le1$. Use the reference conditions of [spin chamber §§1–5](spin-chamber.md) for a fixed positive Hessian margin $\kappa<12c_4-3/2$. They fail with negligible probability, meaning smaller than every prescribed power of $s$. Require also that the exterior collar of $V$ lie within the prescribed logarithm radius $\tau$ of a single common center times $V^{\ast}$. On that event the branch is unique from any one such collar site. Conditional on $\mathcal E$, use the probability $\nu$ on the whole active cube in the product of convex sets (4) of that calculation on this branch. It is the exact conditional law **restricted** to that domain, since the free boundary interactions are the original ones. Its missing mass in the full conditional measure has negligible expectation by [spin chamber §2](spin-chamber.md#2-a-product-of-convex-sets). Count a failed exterior condition or reference test as missing mass one. These statements use the three fields in their actual joint distribution. They make no assertion about all possible spatial exteriors.

For a fixed good reference compare $\nu f$ at any two allowed spin boundaries. The common center can be stripped separately at the two boundaries by center invariance of $f$ and (2) of temporal spin. Interpolate the remaining boundary **logs** linearly. The active domain is unchanged and the Hessian bound holds throughout. Differentiating the normalized integral gives minus the covariance of $f$ with $H$, the derivative of the negative log density along this interpolation. This $H$ only reads an inner boundary layer. All first derivatives of $H$ and of the potential are bounded in counting norm by a fixed power of $1/s$, by the bounded group action derivatives, (5) of spin chamber and the polynomial number of sites.

We supply the variance comparison for this covariance. Use the positive weighted Neumann operator $L$ on the log coordinates, solving $Lg=H-\nu H$. Its potential $\mathcal V$ has Hessian at least $\kappa I$ and the intersite Hessian blocks have bounded incidence and norm at most $C/s^2$. For sites in each subcube take one common weight

$$
                 W=\exp(c s\thinspace d_{\rm sub}),
$$

where $d_{\rm sub}$ is subcube graph distance to the support of $dH$. The constant $c$ is small and fixed. As in [the weighted Neumann argument](coarse-seams.md#3-integrating-out-the-active-variables), differentiating the equation and testing against $W^2 dg$ gives

$$
               \|W\nabla^2g\|_2^2+\tfrac{\kappa}{2}\|Wdg\|_2^2
                                   \le \|Wdg\|_2\|dH\|_2 .         \tag{4}
$$

In the Hessian of $g$ weight its differentiated-gradient index. Indeed the symmetric part of the conjugated potential Hessian differs on cross-cube blocks by a factor at most $\cosh(c s)-1$ times their norm, and is unchanged within cubes. Its row cost is absorbed by $\kappa/2$. Each convex boundary is in a single factor of the product and carries a common weight. Its second fundamental form therefore has the same nonnegative sign as in the unweighted calculation. One can first approximate each convex factor from within by smooth convex bodies. On a product the estimate follows by the Neumann integration on each face, or by the product Neumann resolvent approximation in the weighted argument. Fixed positive density and finite dimension suffice for the passage of the covariance bounds by integration on each approximation. No boundary condition depending on the interpolated exterior is introduced.

To use (4) for a bounded test, take $I$ the union of subcubes meeting its support. Integration in the other subcubes gives

$$
                 \operatorname{Cov}_\nu(f,H)
                   =\nu\negthinspace \left[f\left(-\Delta_I g+
                         \langle d_I\mathcal V,d_I g\rangle\right)\right].
$$

The partial Neumann boundary terms vanish, and $f$ need not be differentiated. The trace cost of $\Delta_I$ is at most the square root of the number of real coordinates in $I$. Bound both terms by (4). On $I$ the weight is at least $\exp(c' s\thinspace s^{-2}/l)$ after rounding. This dominates every fixed power of $1/s$. Thus the boundary variation in $\nu f$ is negligible. The weight had to be constant over each convex factor, a reason for using the disjoint subcube constraints in (4) of spin chamber.

In particular $\nu f$ differs negligibly from its value at exterior logs zero for this reference. Returning to the original conditional mean costs at most twice the missing mass. The expected square of this cost is negligible as well by boundedness. Finally $\mathbb E[f\mid\mathcal X,V^0]=\mathbb E[f\mid\mathcal X]$ by independence. Conditional projection onto those data minimizes squared error among functions of them. The zero-log comparison value just used is one such function. This proves (3). The proof gives the same estimate with the supremum over all unit-bounded tests of the indicated center-invariant data in the boundary comparison, since neither the missing mass nor the weighted estimate depends on that test.

## 2. A local reading paired with an arbitrary response

Let $g$ be any bounded function in the temporal form domain, allowed to use the whole layer. For $\|f\|_\infty\le1$,

$$
          |\langle f_0,g\rangle|
            \le C_\kappa \big(\mathbb E |d_V g|^2\big)^{1/2}
                                +C_{P,k}s^k\|g\|_\infty .         \tag{5}
$$

This includes functions which are not invariant under the center. Only $f$ needs that invariance.

Indeed subtract the conditional mean of $f$ on $\mathcal E$ using (3). The remaining pairing is the expectation of the conditional covariance on the active cube. For each good exterior of conditional domain mass $p$, its difference from $p\thinspace \operatorname{Cov}_ \nu(f,g)$ is at most $C(1-p)\|g\|_ \infty$, by the covariance of a mixture. The same estimate holds for discarded exteriors with $p=0$. On $\nu$ use Cauchy–Schwarz and the [convex Poincaré estimate](spin-chamber.md#5-the-common-magnetic-lower-bound), bounding the variance of $f$ by one. The derivative of the exponential in the fixed frames is contractive, so after averaging

$$
                 \mathbb E[p\thinspace \nu |d_Q g|^2]
                                      \le \mathbb E |d_Vg|^2
$$

with the left derivative on the coordinate domain. This proves (5) with no division by the mass of a conditional branch. Approximation by smooth functions on the compact group gives the form-domain assertion.

## 3. Including arbitrarily slow rates

Let $g=e^{-r A_V}f_0$. Positivity of the Markov semigroup gives $\|g\|_\infty\le2$, and the spectral theorem gives $\|d_V g\|_2\le C/\sqrt r$ for $r>0$. By (5),

$$
      0\le \langle f_0,e^{-r A_V} f_0\rangle
                             \le C_\kappa r^{-1/2}+C_{P,k}s^k .  \tag{6}
$$

The test on the left of (5) stays local even if the evolved function reaches the entire torus. This avoids a spatial approximation of that evolved function at very long times.

For a prescribed error power $k$, take a fixed $p>2k$ and $r=s^{-p}$. On the interval $[0,s^p]$ the multiplier in (6) is at least $e^{-1}$. This proves the required bound there. On $[s^p,\lambda]$ use [the simultaneous patch estimate following (6)](spin-patches.md#5-applying-the-estimate-to-actual-conditional-evolution). The subtracted spatial mean has no positive spectral component, so that estimate for $f$ suffices. This proves (1), and integration of the positive spectral weights gives (2).

The [Ricci correction](spin-curvature.md) lowers the upper endpoint of the patch argument to $12c_4-3/2$. The convex region estimate used for the very low band and the screening estimate (3) are unchanged.

## 4. Simultaneous temporal layers and what survives

A useful consequence is an estimate on the actual full Wilson generator. Let $\mathcal P$ condition on all spatial links, so the layers of $V$ are conditionally independent. Let $A$ be the full link diffusion and $f$ bounded, invariant under an independent common center change in every temporal layer. Suppose its temporal arguments occupy at most $s^{-P}$ layers, in each of which they fit a spatial cube as above. Its spatial arguments can be unrestricted. Then for fixed $0<\lambda<12c_4-3/2$ and every $\tau>0$,

$$
 \boxed{\quad \left\langle f,\frac{A}{A+\tau}f\right\rangle
          \ge \frac{\lambda}{\lambda+\tau}\|(1-\mathcal P)f\|^2
                                  - C_{P,\lambda,k}s^k\|f\|_\infty^2 .
              \quad}                                              \tag{7}
$$

Indeed first sum only the temporal generators. Their conditional spectral projections commute by product structure. Any nonconstant component of total rate at most $\lambda$ has a layer with positive rate at most $\lambda$. Sum (1) over the possible layers, increasing the error order to cover the polynomial count. In applying (1), hold the other layers as parameters. The proof permits them in the exterior test, since the event and constants use only the two spatial slices and the chosen active layer and the additional parameters are independent of that layer conditionally on the spatial links. Components at rate zero for the sum are precisely the functions of all spatial links by positivity and compactness of the fibres. Use operator monotonicity of $A/(A+\tau)$ to restore the spatial gradients. This gives (7).

The estimate controls the part left after subtracting the spatial mean. The actual moving prediction $G_j$ is a function of spatial links. Its conditional variance on $V$ alone vanishes. To use the result for a positive late loss one needs the change of those spatial observations or the interaction they acquire upon integrating out the spins. The coefficient $12c_4-3/2$ bounds the conditional relaxation in (1). The physical mass gap remains open.
