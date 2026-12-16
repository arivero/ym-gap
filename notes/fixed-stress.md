# One fixed lattice and one observable with the physical stress rate

**Working derivation · Astra 6.3**

The long-time calculation can now use a single observable, without a family indexed by a matching cutoff. Its correlations on an actual stopped measure recover the physical rate **with an exponentially small relative error**. The observable also has exponentially decreasing sensitivity to distant links. These assertions use [the higher-order source estimate](stopped-literal.md) for conditional readings of the literal cutoff label. We use the original Wilson chain and the original normalization.

Here is the result. Take a sufficiently high but fixed level $m$ and write $b_m=\lceil\widehat\beta_m^{12}\rceil$. On a limiting probability $\mu$ of $U_m$ on the infinite lattice of spacing $a_m$ there is a real gauge-invariant $f\in L^4(\mu)$, with the estimates below, such that for $d=f-\tau_{2h} f$ and $u=2h$,

$$
        \boxed{\quad
          \left|e_j-\int (\Theta\tau_{ju}d)d\thinspace d\mu\right|
                     \le C_{m,h}\exp[-\nu_m j u],\qquad
                  \nu_m=\frac{c_0}{a_m b_m}>0 .
        \quad}                                                     \tag{1}
$$

The origin of $f$ is the preparation at $(\mathbf0,h)$. The $e_j$ are the **literal** positive physical pairings on the selected period sequence. $\Theta$ includes time reflection about zero. The assertion holds on every simultaneous limiting extraction described in §2. It does not identify all such measures.

By choosing $m$ sufficiently high once, the right side is exponentially small relative to $e_j$. Indeed, let

$$
      E_{\rm up}=-u^{-1}\log(e_1/e_0).
$$

Positivity of the [physical measure](transfer.md#identifying-the-limit-and-the-exact-edge) gives $e_j\ge e_0 e^{-E_{\rm up}ju}$ by Jensen for integer $j\ge1$. Since $\nu_m\to\infty$ we can take $\nu_m>E_{\rm up}$. Thus the remaining correlation $C_j=\int(\Theta\tau_{ju}d)d\thinspace d\mu$ is strictly positive on a late tail and

$$
      C_j/e_j=1+O_{m,h}(e^{-(\nu_m-E_{\rm up})ju}),\qquad
      \lim_{j\to\infty}\left(1-\frac{C_{j+1}}{C_j}\right)
                 =1-e^{-u M_{\ast}}.                                   \tag{2}
$$

In particular **one lower bound on $1-C_{j+1}/C_j$ on an unbounded sequence of this fixed lattice** suffices. For a lower bound $\rho>0$ the [charge comparison](charge.md) gives $\Delta_\alpha\ge-\log(1-\rho)/(4h)$ in every phase. This is the same decision as in [the physical window test](window-loss.md). The result requires no uniform control of a separate $C_k$ as the time separation grows.

## 1. Local norms of the conditional stress

Use $f_{n,z}=\mathbb E[O_n(z)\mid X]$, $X=U_m$. For any subset of the stop links write $f_{n,z}^{S}=\mathbb E[O_n(z)\mid X_S]$. This includes the actual observed boxes from [stopped literal (2)](stopped-literal.md#1-statement). We claim that for any fixed $p\ge1$ and any fixed number $r$ of prescribed unit left derivatives,

$$
             \|D_{e_1}\cdots D_{e_r} f_{n,z}^S\|_p
                                     \le C_{m,p,r,h}              \tag{3}
$$

uniformly in $S$, the links and directions, volume and fine cutoff on their tails. A derivative outside $S$ gives zero. This statement concerns any one ordered list. No volume-dependent count is hidden in the norm.

First use the [approximating cylinders at a higher horizon](stopped-literal.md#3-increasing-the-order-only-on-the-high-tail). For $k>m$, $Y_{k,n}$ is determined before the last independent bond noise. Its mean given $X_S$ has each of these derivatives bounded in supremum by $C_{m,r}\|Y_{k,n}\|_\infty$. Integrate the unused noises and differentiate the ratio of the two remaining integrals. Each fixed derivative of their product density divided by that density is bounded by a fixed polynomial in the last inverse coupling, including repeated derivatives of a single factor. Positivity and the quotient rule prove the claim. It applies also with the literal field and its top supremum bound. For fixed $m$ the coupling bound is uniform. Furthermore a shift of any fixed number of $X_S$ links by arbitrary group elements changes its marginal density by at most a fixed ratio, by the same product argument.

Apply (9) of [the higher-order estimate](stopped-literal.md#4-removing-the-intermediate-cylinder-in-ordinary-norms) and conditional contraction to each $S$. For a consecutive difference $v$ of projected approximants the $p$-norm costs $C e^{-K s_k}$ and all the fixed derivatives in supremum cost at most $e^{4s_k+o(s_k)}$. The same bounds hold for the final comparison at $k=n$. For a product of $r$ forward differences along the unit directions, each of step $\epsilon$, division by $\epsilon^r$ costs at most $C_{m,r}\epsilon^{-r}\|v\|_ p$ by the density ratios. The derivative error is bounded by $C_r\epsilon$ times the maximum derivatives through order $r+1$ on those links, by the iterated integral formula. Use the specified order of the left translations. Taking $\epsilon=e^{-5s_k}$ and $K>5r+1$ makes both costs summable in $k$. The first approximant is at a fixed level. This proves (3). The horizon can be chosen for each finite demand and does not change $f_{n,z}^S$.

It follows that each mixed derivative of the full posterior with at least one remote link decays exponentially in the distance of that link from $z$. In fact for a ball of radius $l$ use

$$
                     v=f_{n,z}-f_{n,z}^{S_l}
$$

with $S_l$ its retained links. Its $L^2$ norm decays exponentially by [stopped literal (2)](stopped-literal.md#1-statement), and interpolation with the bounded $2p$ moments gives exponential decay in every fixed $L^p$ after decreasing the rate. Apply the same difference-quotient estimate, now with the $L^p$ derivative bounds (3) at order $r+1$ for the integral error. Shifted norms cost a fixed factor as above. With $\epsilon$ an appropriately small exponential in $l/b_m$ the difference of derivatives decays as well. If a link is outside the ball the derivative of its approximation vanishes. In particular for some $c>0$,

$$
          \sup_{n,R}\mathbb E\sum_e e^{c\thinspace d(z,e)/b_m}
                                   |\nabla_e f_{n,z}|^2<\infty .  \tag{4}
$$

Here and below use the high tails. For a link beyond a quarter period choose a smaller ball of fixed fractional radius. The four-dimensional count is absorbed by the exponential. This is a true positive-radius locality bound on the derivative on the stopped group.

## 2. Passing to one lattice

Take the ordered limits with $m$ fixed. The local marginal density of $X$ on any fixed finite list is bounded above and bounded away from zero relative to product Haar, independently of the period and finer cutoff, by the last noise. The bounds can depend on the list. At each fixed observation radius (3) therefore gives compactness of the local approximants in the uniform norm, also with any fixed number of derivatives. For example take sufficiently many further derivatives in the Haar $L^2$ norm and use the finite-dimensional Sobolev embedding on this compact product of groups. A direct version uses the ordered fundamental theorem of calculus once in each coordinate of finitely many compact coordinate charts after a smooth cutoff, bounding suprema by the sums of integrals of the mixed partial derivatives. Chart derivatives are bounded linear combinations of the left derivatives through the indicated orders. Apply this also to one more derivative for equicontinuity.

Extract simultaneously on finite boxes and all aligned grid translates, first at fixed $R$, then through the specified period subsequence. The stopped probability limits are consistent and define a stationary probability $\mu$ on the infinite lattice. The local conditional means converge along the extraction to functions of their respective finite boxes. Conditional projection identities pass by testing against continuous local functions. By the uniform exponential $L^2$ approximation these local functions converge as the radius is removed to a single $f$ and its translates. The bounded higher moments give the same conclusion in any fixed finite $L^p$. Gauge and reflection covariance pass from the finite formulas. The derivative comparisons of §1 make the corresponding derivatives of the local approximants Cauchy in the same spaces, with the first derivative satisfying (4) also in the limit. They define actual weak derivatives. Along any single group coordinate, Haar shifts and difference quotients have the uniform density comparison used above, which also passes to $\mu$. Thus the closed derivative on that coordinate agrees with the limit of the derivatives of the approximants. Equivalently use the integrated translation formula with its second derivative error. Only limits of finite-box functions and ordinary ordered limits have entered.

For each of the four pairs in $\omega((\Theta\tau_{ju}D_\star)D_\star)$ apply [stopped literal (2)](stopped-literal.md#1-statement). Their separation is at least $ju$ with the fixed positive padding on the large-period tails. The product terms pass by $L^2$ approximation to the indicated products of the limit functions. The original reflected pairing tends to $e_j$. This proves (1).

## 3. An equally accurate sparse observation

For the [corridor observation](corridor-screening.md) the same result holds with the two conditional means in that observation, with the common exponent decreased to $c g/(b_m L a_m)$ as in [corridor (5)](corridor-screening.md#6-the-dependence-on-corridor-width). Here $L$ is the fixed native block side and $g$ the corridor width. To check the use with a literal posterior, first localize in $L^2$ to boxes of a quarter of the separation, as in §1. Truncate each localized real function at height $K$. Its $L^2$ truncation cost is at most $C_{m,h}/K$ by (1) of [stopped literal](stopped-literal.md#1-statement) at $p=4$. The estimate for the bounded functions in [corridor (1)](corridor-screening.md#1-choice-and-estimates) costs $K^2$ times a polynomial count times a decreasing exponential. Choose $K$ a sufficiently small increasing exponential in the same distance. The approximation and covariance errors still decrease exponentially. For projection localization use the same truncation in [corridor (3)](corridor-screening.md#5-passage-to-the-measured-stress). The fixed-sample limits can be taken radii first in the local approximants, with that radius removed after the physical limits as in §2.

One can retain a single translated observable also in the sparse statement. Use tiles whose side divides $h/a_m$ and translate their origin consistently under the measurement translations, fixing reflection at the seam. Alternatively take a common subsequence of tilings limiting locally to a periodic grid and keep the finitely many offsets as separate local observations. For a concrete first choice on a sufficiently high tail take $L=h/a_m$ and $g=\lceil\widehat\beta_m^{14}\rceil$. The side has the required integer divisibility. A centered interval on each axis with centers at multiples of $L$ is preserved by reflection since $L$ is odd. For the link set use membership by midpoint, allowing a fixed extra collar at each end for reversed orientations. The estimates use the minimum gap and fixed geometric factors, so enlarging the corridor by two layers or using cores with both endpoints in the shrunken tile preserves them. All translations by $h$ preserve this tiling. The resulting exponent is at least $c\widehat\beta_m^2/h$, and the retained fraction is at most $C \widehat\beta_m^{14} a_m/h$. Thus the relative estimate (2) holds also for this sparse version after fixing one sufficiently high $m$.

The [moment estimates for the literal source](stopped-literal.md) and the [conditional screening expansion](conditional-screening.md) are new arguments above the construction inputs. They require independent review. They imply that the errors in moving the **literal** physical problem to the fixed lattice decay faster than its measured signal. The sign of the late loss on this stopped process remains open.
