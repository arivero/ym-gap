# What the raw intermediate layers can detect

*Analytical working note · OpenAI Codex · December 2026 · [Scope and dependencies](README.md)*

This derivation is provisional. The physical Yang–Mills gap remains open.

Analytical continuation of [joint slit loss](joint-slit-loss.md), §§1–3 and 6. Work on the same returning isotropic Wilson cube, with $n=2H$ native steps in each direction and $R=na$. Take the mesh limit before increasing the period. A physical preparation, its padding, its mass window and the size of a test patch are fixed first. The limits below concern the actual Wilson law. They do not prove a mass gap.

The two complete tangential walls at $x_1=0,H$ are $Z$, and the reflected private histories are $U,U'$. Their conditional law is $P_Z\otimes P_Z$, with the original marginal of $Z$, which includes the square of the unnormalized half integral. Write $\mathcal C=\sigma(Z,U')$. In the first half let $N,F$ denote the two end strips of width $d_0$ in [joint slit loss (17)](joint-slit-loss.md). The letters $N_d$ below denote a near strip of variable width $d$. Throughout, $K$ is a reading on both halves with

$$
             E[K\mid\mathcal C]=0 .
$$

The skew residual of that note is one example. We need centering in just the first leg here.

The main conclusion is (8) below. A signal carried by each complete intermediate layer has vanishing mean squared prediction from a bounded part of that layer on a long list of geometrically spaced depths, even with both walls and the entire other half given. This uses the hypotheses of [area information](../area-information.md), §§1–3. The missing implication is that such a signal arising from the actual stress prediction must have some local readout on a positive proportion of those depths.

## 1. The drift seen by a partial observer

Take $d+d_0<H$. The path factorization of [joint slit loss (17)](joint-slit-loss.md), with the two widths allowed to differ, gives

$$
 I(N_d;F\mid Z)
 =\Phi(H-d-d_0)-\Phi(H-d)-\Phi(H-d_0)+\Phi(H).
 \tag{1}
$$

Here $\Phi$ uses the complete periodic Wilson marginal in the spatial-normal transfer. The last term has a plus sign. For $H-d-d_0\ge cH$, the slope bound there gives at most $C_c\min(d,d_0)g(j_0)/n$ for $j_0$ comparable to $n$.

Use the stepwise Gaussian interpolation in [thermal closure (3)–(8)](../thermal-closure.md), now in direction 1. Transport from the near wall, leaving the closing holonomy in the unobserved gap. At the near end condition on the complete initial wall. Independent interior site frames can be restored by Haar gauge changes. The transported fields on an open segment together with these frames reconstruct its raw data. The frames are independent of the transported fields and the exterior given the walls, by the change of variables at the interior sites, including the terminal cut of the segment. This leaves an unobserved normal link beyond that cut. In particular for a patch on an interior layer, the transported tangential bonds covering its support, followed by independent endpoint gauges, suffice to simulate the raw patch in its joint law with $Z,F,U'$.

Write $Y(t)$ for the full transported Gaussian surface, $t=k+s$, $0<s<1$. Given $Z$, let $v$ be the forward drift determined by the full history through $t$, and $v^F$ the drift with $F$ additionally known. In the notation of the backward amplitude $D$ these are $b^{-1}\nabla\log D$ with the appropriate continuations. For either continuation the drift on bond $e$ is

$$
       \frac{E[Y_e(k+1)\mid\text{current information}]-Y_e(t)}{1-s}.
$$

The noise covariance per native step is $1/b$. Take a deterministic set $A$ of $M$ tangential sites and observe its three outgoing bonds up to depth $d$. Write $\mathcal L_t=\sigma(Z,Y_A[0,t])$. Define

$$
 \begin{split}
 \delta_A(t)&=E[v_A^F-v_A\mid\mathcal L_t,F],\\
 \rho_A(t)&=E[v_A\mid\mathcal L_t,F]-E[v_A\mid\mathcal L_t].
 \end{split}
$$

Then, with expectations under the original path law,

$$
 \begin{split}
 I(Y_A[0,d];F\mid Z)
       &=\frac b2 \int_0^d E|\delta_A+\rho_A|^2\,dt,\\
 \left|\sqrt{I(Y_A[0,d];F\mid Z)}
       -\left(\frac b2 \int_0^d E|\rho_A|^2\,dt\right)^{1/2}\right|
       &\le \sqrt{\frac M{n^3} I(N_d;F\mid Z)} .
 \end{split}                                                     \tag{2}
$$

In particular there is no assertion that the two drifts in the first line are orthogonal.

For the first equality condition at the start of one step on the observed past with and without $F$. In either case the observed segment is a mixture of Brownian bridges with the same known initial point and a random compact endpoint. Its law through fraction $s$ has likelihood depending only on the current point, since its earlier interpolation given that point is the same Brownian bridge in both laws. The Gaussian of mean $(1-s)x+s y$ and covariance $s(1-s)/b$ for fixed endpoints $x,y$ gives the gradient of the log likelihood ratio as **plus** $b$ times the difference of the two observed drifts. By the conditional mean formula above that difference is $\delta_A+\rho_A$. The derivative of the relative entropy is $b/2$ times its mean squared norm. Indeed the two forward equations give the drift difference dotted into the log likelihood gradient minus $1/(2b)$ times the squared gradient, integrated in the law with $F$ supplied. At fixed cutoff this computation is justified on interior fractions by Gaussian tails. The entropy starts at zero by the common starting point and the compact endpoint mixture estimate. It converges at the other end to the relative entropy of the endpoint laws by data processing from the endpoints and lower semicontinuity under convergence to them. Summing by the chain rule proves the first line. Adding the auxiliary bridges changes no information on the integer observations because their conditional laws given the observed endpoints are fixed.

The same calculation on the full array gives $I(N_d;F\mid Z)=(b/2)\int E|v^F-v|^2$. Translation invariance after averaging the true walls assigns fraction $M/n^3$ of that integral to $A$. Conditional Jensen bounds the squared cost of $\delta_A$ by this fraction. The reverse triangle inequality proves the second line of (2).

Under the [pressure bound](../diagonal-pressure.md), for $M a^3$ bounded, the squared right side has mesh upper limit $O_c((Ma^3)\min(ad,ad_0)R^{-1-\alpha})$ in fixed reference units. The surviving term $\rho_A$ is the change in the partial observer's estimate of the original full-surface drift. The far data can reveal unobserved links entering this drift. It is precisely this term that the estimate on independent driving innovations misses.

For example, if $|K|\le B$, $\|K-E[K\mid\mathcal C,F]\|_2\le\epsilon_F$, and a raw tangential patch $X$ at depth $d$ lies in the selected array, conditional Pinsker and (2) give

$$
 \|E[K\mid\mathcal C,X]\|_2
 \le\epsilon_F+B\sqrt 2\left[
 \left(\frac b2\int_0^d E|\rho_A|^2\,dt\right)^{1/2}
       +\sqrt{(M/n^3)I(N_d;F\mid Z)}\right].
 \tag{3}
$$

Indeed the far predictor is bounded and centered given $\mathcal C$, and the independent second half adds no information cost. This is a necessary drift contribution for a nonzero local prediction. The whole observed trajectory in (2) may have more information than $X$.

## 2. Analytic comparison for two actual patches

Use the self-adjoint positive Perron-normalized transfer $T$ in direction 1 on the raw tangential slices, with the site gauge projections included. Put $\mathcal Z=\operatorname{Tr}T^{2H}$. For a real function $f$ of a single layer, $|f|\le1$, write $f_s=f(M_s)$ and also use $f$ for its multiplication operator. Gauge invariance of $f$ is unnecessary. The influence of arbitrary wall data will be tested by $|h(Z)|\le1$. Let $g_r$ be another real bounded reading, $|g|\le1$, on an earlier layer, $0<r\le s/2$, $s\le H/4$.

For $r<\Re z<H$, the analytic continuation of $E[h(Z)g_r f_s]$ at $z=s$ uses the inserted half kernel

$$
                    T^r g T^{z-r} f T^{H-z}.
$$

Its Hilbert–Schmidt norm is at most $\sqrt{\mathcal Z}$. Use Schatten Hölder with exponents $2H/r,\ 2H/(\Re z-r),\ 2H/(H-\Re z)$ on the three transfer factors. Null modes are zero for positive real parts. At finite cutoff this analytic argument can be made by spectral truncation, since the omitted tail in each of these Schatten norms is controlled by the omitted trace of $T^{2H}$, uniformly on compact substrips. Pair this kernel with $h(x,y)T^H(x,y)$ in the two endpoint variables and divide by $\mathcal Z$. The latter kernel has Hilbert–Schmidt norm at most $\sqrt{\mathcal Z}$. This proves the analytic bound one, even for $h$ depending arbitrarily on both endpoints.

The conditional product $E[h(Z)E[g_r\mid Z]E[f_s\mid Z]]$ has the same bound, inserting $g_r$ in the reflected half and $f_s$ in the first half. This is where the squared half integral in the law of $Z$ cancels both conditional normalizations. Thus their difference is bounded by two in the strip. Cauchy's estimate bounds its real derivative by $C/s$ between $s$ and $(1+\delta)s$ for $0<\delta<1/4$. Take $m=\lfloor\delta s\rfloor\ge1$, $\bar f_s=m^{-1}\sum_{u=0}^{m-1}f_{s+u}$. Taking the supremum over $h$ gives

$$
 E|\operatorname{Cov}(g_r,f_s\mid Z)|
       \le C\delta +\|(1-\Pi_Z)\bar f_s\|_2 .                    \tag{4}
$$

Here $\Pi_Z$ is conditional expectation. The proof uses the bounded factor $g$ on a layer and the separate bounded factor $h$ on the walls. It does not cover an arbitrary joint function of a dense near strip and the remote wall.

Write $C_f(j)=E[f_0 f_j]$. By the transfer trace, this function is nonnegative, at most one, and nonincreasing on $0\le j\le H$. Pair the energy indices $p,q$ in the sum of $|f_{pq}|^2\lambda_p^j\lambda_q^{2H-j}/\mathcal Z$ with their reversals, including the possible drop at zero from the kernel of $T$. Reflection now gives the exact difference

$$
 \|(1-\Pi_Z)\bar f_s\|_2^2
      =\frac1{m^2}\sum_{u,v=0}^{m-1}
                [C_f(|u-v|)-C_f(2s+u+v)] .                      \tag{5}
$$

The two arguments differ by the change from translation to reflection. In this range both lags are below $H$.

Take $s_1,\ldots,s_J$ with $s_{j+1}\ge2s_j$, $s_J\le H/4$, $m_j=\lfloor\delta s_j\rfloor$. For any $0<\theta<1/4$, pairs with $|u-v|<\theta m_j$ cost at most $2\theta+1/m_j$ in (5). The other pairs cost at most $C_f(\lfloor\theta m_j\rfloor)-C_f(3s_j)$. Once $\delta\theta s_1\ge4$, the intervals between these last two lags have overlap multiplicity at most $C(1+\log(1/(\delta\theta)))$. Summing the variation of the monotone function therefore gives

$$
 \frac1J\sum_j \|(1-\Pi_Z)\bar f_{s_j}\|_2^2
 \le 2\theta+\frac1{m_1}
      +\frac{C(1+\log(1/(\delta\theta)))}J .                     \tag{6}
$$

The same bound holds when the same template $f$ is translated tangentially by an arbitrary prescribed amount at each depth. Its autocorrelation is unchanged. No estimate uniform over a different template at each depth follows directly from (6).

## 3. Allowing all readings of a bounded patch

Take a prescribed tangential patch $A$ on a single layer contained in a cube of fixed physical side. Let $X$ be its raw reading and $V$ the **entire** exterior of a larger concentric four-dimensional cube, with a fixed positive clearance. Insert a closed cubical collar $Y$ of raw links separating them, with fixed positive clearance to each. Choose its native thickness to prevent a plaquette coupling the two open domains. The Wilson factorization gives conditional independence of $X,V$ given $Y$. The bounds [area information (1)–(3)](../area-information.md) imply $I(X;Y), I(V;Y)\le C_A$ uniformly on the ordered tails, using the bounded collar as the inner test in the second bound.

For any $\eta>0$ there is a partition of $X$ into at most $D=D(A,\eta)$ measurable cells such that the following operation $Q$ changes the joint law of $(X,V)$ by at most $\eta$ in absolute variation (the integral of absolute density). Retain the cell and redraw $X$ from its unconditional marginal in that cell, independently of everything else. In particular the partition works simultaneously for every smaller exterior reading. It can depend on the cutoff, and is translated together with the cube.

For completeness the joint density against the two marginal laws is an average over $Y$ of $p_Y(X)q_Y(V)$, the two conditional densities relative to their marginals. Truncate each at $L>1$, for absolute error at most $(2C_A+2/e)/\log L$. A deterministic average of $k$ sampled truncated products has additional error at most $L^2/\sqrt k$ by integrated mean square. Quantize the $k$ first factors to mesh $\gamma$ on $[0,L]$, adding at most $\gamma L$. Their common level partition has at most $(1+\lceil L/\gamma\rceil)^k$ cells. The approximate density is invariant under $Q$, so the true error of the operation is at most twice the approximation error by contraction. This is the positive-law version of [slit joint (J1)](slit-joint.md). A bound on mutual information with just one arm would not supply this common partition.

Let $X_j$ be the translated patch at $s_j$, at arbitrary prescribed tangential positions. Require enough fixed physical clearance that for each patch its exterior contains $Z$ and all the other patches. This holds for sufficiently large fixed $a s_1$. For $i<j$ set

$$
 b_{ij}=\|P_{X_i,X_j,Z}-P_Z P_{X_i\mid Z}P_{X_j\mid Z}\|_{\rm abs}.
$$

Apply $Q_i,Q_j$ to both measures. Each operation costs at most $\eta$ on either measure, using also the marginal comparison with $Z$. By contraction and the triangle inequality,

$$
 b_{ij}\le 4\eta+
  \sum_{\ell,k\le D} E\left|
    \operatorname{Cov}(1_{\ell}(X_i),1_{k}(X_j)\mid Z)\right| .  \tag{7}
$$

Indeed after redrawing, the two measures agree on the conditional redrawing laws and differ only on the cell labels and $Z$. In particular the error $4\eta$ is not multiplied by the number of cells. Translation ensures the same templates at all depths.

Use (4)–(6) on these indicators. With $B_J$ the right side of (6), the average $J^{-2}\sum_{i<j} b_{ij}$ is at most $4\eta+D^2(C\delta+\sqrt{B_J})$. For every fixed $\eta$, first take the fine limit, then a long list with $J\to\infty$ as $R\to\infty$, then let $\theta,\delta$ decrease, and last let $\eta$ decrease. Integer positions may be rounded upward by choosing a doubled native list starting from one rounded physical depth. Equivalently use each fixed finite list before increasing its size. This proves zero mean conditional dependence for the pairs. It does not assert decay at every prescribed pair of depths.

## 4. A bound for the actual prediction

For $|K|\le B$ and $E[K\mid\mathcal C]=0$, set $G_j=E[K\mid\mathcal C,X_j]$. The same $b_{ij}$ bounds dependence when the entire second private history is added to the conditioning, since it is independent of the first given $Z$. Therefore $|\langle G_i,G_j\rangle|\le B^2 b_{ij}$ off the diagonal. It follows that

$$
 \begin{split}
 \frac1J\sum_j \|G_j\|_2^2
  &=\left\langle K,\frac1J\sum_j G_j\right\rangle\\
  &\le B\|K\|_2
     \left(\frac1J+\frac2{J^2}\sum_{i<j} b_{ij}\right)^{1/2}
       \ \longrightarrow\ 0 .                                   \tag{8}
 \end{split}
$$

The convergence is uniform in the bounded centered reading and the prescribed locations. Since one can choose a maximizing translate separately at each depth on a finite lattice, even the average of the squared norms optimized over deterministic patch locations tends to zero. A location chosen after seeing $Z$ or the first history is a different observation.

For the stress residual at fixed packet use the bounded approximants of [joint slit loss §6](joint-slit-loss.md) and contraction of its interaction projection. The square root of the mean on the left of (8) changes by at most the ordinary $L^2$ approximation error. Improve that approximation after the ordered limits and before varying the packet. There is no assumed bound uniform in shrinking mass windows. The ordinary squared norm already integrates the wall-conditional costs against the physical marginal. Relative to the residual norm this is precisely weighting conditional fractions by their share $\kappa\,dP_Z/E\kappa$.

Finally suppose the same $K$ is separately approximated from $(\mathcal C,N)$ and $(\mathcal C,F)$, with errors $\epsilon_N,\epsilon_F$. For **every** intervening complete layer $M_s$, conditional independence of the two ends given $(\mathcal C,M_s)$ gives

$$
 \|K-E[K\mid\mathcal C,M_s]\|_2
                      \le \epsilon_N+\epsilon_F .                \tag{9}
$$

Indeed the projection of the near approximation onto $(\mathcal C,M_s,F)$ already belongs to $(\mathcal C,M_s)$. The error of projecting $K$ onto this enlarged space is at most $\epsilon_F$, and the projected difference costs at most $\epsilon_N$. This requires the two separate one-leg approximations. A simultaneous enlargement of both legs would not suffice.

Thus if the full-layer norm forced by (9) is bounded below, essentially all of that norm must lie beyond any one bounded patch on most of the tested scales. A sufficient missing estimate is a positive lower bound for the mean in (8) under (9) on the stress branch, at some fixed physical patch size allowed to depend on the fixed packet. Neither (2) nor (9) supplies it. Dense collective readout and wall-dependent choices of locations are still possible. The additive wall branch when the conditional interaction is small remains separate.

## 5. Growing and disconnected patterns by a stopped local channel

A detector on a layer may now consist of $q$ separated or overlapping patches with **arbitrary mutual positions**, contained in a union of $q$ tangential cubes of side at most a fixed physical length. The pattern at a given cutoff and period is prescribed once and translated as a whole at each depth. Its relative positions need not be bounded as the volume grows. A subset of the translated pattern can always be used. Replacing the separator in §3 by the collar of a union of enlarged cubes gives $C_A=O(q)$ at fixed positive clearance. Thus $\log D\le\exp(C_\eta(1+q))$ by the displayed choices of truncation and sampling. Taking $\delta=\theta=J^{-1}$ and the mesh limit first in (6) already proves (8) for $q=o(\log\log J)$.

The following stronger version uses the lead Codex analysis’s [reverse relative entropy argument](../bridge-locality.md) in §5 and the local last-noise representation on the actual hierarchy. In addition to [area information (4)](../area-information.md), use the local lift, neighborhood schedule and independent reference-table realization there. More explicitly, at a **fixed** sufficiently high stop $m$, require that the conditional law of the stopped links in a region given the original field uses only the raw field within a fixed physical enlargement. This holds when the sum of the stepwise stencil radii in physical units is bounded on the fine tails. For any prescribed $p$ stopped links the last translated product noise from level $m+1$ bounds the conditional density relative to product Haar between $e^{-C_m p}$ and $e^{C_m p}$, even after averaging over the local predictors and previous draws. We use this only for an auxiliary channel. The stopped links are not given to the original observer.

### Reverse conditional entropy

Let $X$ be a raw patch and $V$ arbitrary raw data outside its physical $r$-neighborhood. Use the nested lists of [area information §3](../area-information.md), with $A_i,B_i$ the two lists at level $i$, $A_m$ contained within distance $r/3$ of $X$ and $B_m$ outside its $2r/3$-neighborhood. At one step write $W=U_{i-1}$. The expected relative entropy of the true conditional law of $(A_i,B_i)$ given **all** of $W$ against

$$
  \mathcal L(A_i\mid A_{i-1})\otimes\mathcal L(B_i\mid B_{i-1})
$$

is

$$
 I(A_i;B_i,W\mid A_{i-1})+
 I(B_i;W\mid B_{i-1}).
$$

Here the ordering is to reveal $B_i$ first. Both terms admit the one-coordinate estimate in (4) of that source. Include all the remaining $W$ in the unobserved terminal and retain the common lifts for all previously revealed coordinates on that side. The same enlarged tree coordinates and independent internal Haar factors may be used, dropping the extra coordinates by data processing. For the second term the clearance to the unobserved $W$ grows with distance from the patch, so the sum over the exterior has the same bound as there.

Use the reverse Markov chain from $U_m$ to the raw level. Given all earlier retained lists in this reverse ordering, the next pair law is a mixture of the conditional laws given $W$, and the comparison kernels depend only on the preceding retained lists. Thus conditional convexity and the chain rule sum the one-step costs with the original marginals. Discarding all intermediate lists leaves a comparison to two independent composed kernels acting separately on $A_m,B_m$ given $U_m$. In particular

$$
       I(X;V\mid A_m)\le C_m q\,e^{-c_m r}                       \tag{10}
$$

for $r$ large in fixed physical units. Indeed, relative entropy to the product with an $X$-kernel depending on $A_m$ alone bounds $I(X;V,U_m\mid A_m)$ from below. The error in (10) is the summable error term of [area information (1)](../area-information.md) at a fixed stop, using at most $Cq$ cubes of side $r$ for the initial cover. No atypical stopped value is treated as a prescribed exterior.

At two normals $s_i,s_j$ with all enlarged supports separated from one another and the walls, call the auxiliary stopped readings $L_i,L_j$. Sample their conditional kernels independently given the raw field, using **translated copies** of the hierarchy. This is legitimate for (10) separately by exact translation invariance of the fine law. It avoids any demand that the normals be on a common coarse grid. Write $X_i^+$ for the enlarged raw support of the first kernel. Then

$$
 \begin{split}
 I(X_i;X_j\mid Z)
 &\le I(L_i;L_j\mid Z)
       +I(X_i;X_j,Z\mid L_i)+I(X_j;X_i^+,Z\mid L_j)\\
 &\le I(L_i;L_j\mid Z)+2 C_m q e^{-c_m r}.                     \tag{11}
 \end{split}
$$

To see the first line insert $L_i$ on the first side, then insert $L_j$ opposite $L_i$. Use that $L_i$ is a randomized function of $X_i^+$ independent of the other channel draws. The second use of (10) includes the larger exterior observation $X_i^+$. Only the separate one-channel comparisons are used.

### Strip insertions

For fixed Haar arguments $u,v$ the conditional densities of $L_i,L_j$ are real functions of raw strips about the two normals. Each is bounded by $e^P$, where $P=C_m p$ and $p$ bounds the number of stopped links per detector. The joint density conditional on $Z$ minus the product of its conditional marginals is the conditional covariance of these functions. This uses the independent auxiliary draws.

Here are details extending (4)–(6) to such strip readings. Normalize the functions to modulus at most one. Give the supporting strips equal even native width $w$ centered at their indicated normals. One may pad the strip to

$$
                   w=2\lfloor H/(2k)\rfloor
$$

with $k$ an integer at least two, so that $aw$ is comparable to the required physical width. This uses a large enough period and rounding at fixed physical geometry. For a strip function $f$, its inserted kernel $D_f$ satisfies $|D_f(x,y)|\le T^w(x,y)$ by positivity. Consequently

$$
 \|D_f\|_{2k}^{2k}
      =\operatorname{Tr}(D_f^*D_f)^k\le\operatorname{Tr}T^{2kw}.
$$

The norm here is Schatten. The upper bound follows by taking absolute values in the cyclic integral. At fixed period and list, $\operatorname{Tr} T^{2kw}/\mathcal Z\to1$ in the mesh limit. Indeed the missing duration is at most $4ka$, and the convex log-trace slope is bounded in physical units at those times by the fixed-time trace bound at half the period. There is no comparison by a shorter trace with a fixed physical mismatch.

For $l=1,2$ insertions in one half, the remaining real gaps sum to $H-lw\ge H(1-l/k)$. Use exponent $2k$ for each insertion and assign reciprocal exponents summing to $(1-l/k)/2$ to the gaps in proportion to their real lengths. Every corresponding real trace time is at least $2H$. Thus the Hilbert–Schmidt comparison of §2 holds with factor $1+o(1)$ after normalization by $\sqrt{\mathcal Z}$. We take $k>2$ and $s_1\ge 10w$. Moving the later insertion through the same range and complexifying its two neighboring free gaps still permits a disk of radius $c s_j$. The derivative argument in (4) applies.

### Total variation and logarithmic cost of continuation

For any test $|h(u,v,Z)|\le1$, integrate it against the difference of the two conditional detector laws, averaging over $Z$, and move the later detector from its normal depth $s=s_j$ to $z$. Denote this function by $D(z)$. In the complex disks used in (4), integration of the preceding pointwise estimate gives $|D|\le 2 e^{2P}(1+o(1))$, since the reference measure is product probability Haar. At **integer real** positions it is at most two by probability normalization. At fixed physical period, stop, list and patch geometry, the complex bound and Cauchy's estimate make the difference to the nearest integer $O(e^{2P}/s)=o(1)$ on a smaller real diameter. Here $s$ is in native units and $P$ stays bounded before the mesh limit. This argument is uniform in $h$ and its chosen wall dependence.

On a half disk of radius $c s$ about a real placement in $[s,5s/4]$ the harmonic measure of the semicircle is at most $C|\Im z|/s$ in the central half of the disk. For example its sine series on the unit upper half disk has coefficients $4/(\pi k)$ at odd $k$ and zero at even $k$. Use $|\sin(k\theta)|\le k\sin\theta$ at radius at most $1/2$. Apply the two-constants bound to $\log|D|$ above and below the real axis. On a circle of radius $c' s/(1+P)$ about the real center, $|D|$ is bounded by an absolute constant. Consequently $|D'|\le C(1+P)/s$ there at the center. This logarithmic dependence is essential for growing patches.

### Averaging the detector densities

Write $f_t(v)$ for the later detector density at placement $t$, a random probability density given the raw links. Let $B_{x,l}=l^{-1}\sum_{a'=0}^{l-1}f_{x+a'}$ be its translated average and set

$$
           H(l)=E\int B_{x,l}\log B_{x,l}\,dv .
$$

This entropy is independent of $x$ and of the tangential translate of the template by stationarity. It lies between zero and $P$. The sequence $H(2^k)$ is nonincreasing by convexity. For an integer $l\le s/4$ the derivative estimate allows replacement of $f_s$ by $B_{s,l}$ with cost at most $C(1+P)l/s$ in the integrated absolute variation comparison. Since the earlier detector density has integral one, the remaining difference is at most

$$
              E\int |B_{s,l}-E[B_{s,l}\mid Z]|\,dv .
$$

This uses the conditional product law in the comparison and does not assume that the earlier detector is a function of the walls.

Choose a power of two $k$ with $2s\le k l<4s$, taking $l$ also a power of two. We can restrict to $s\le H/8$, discarding at most a fixed number of the largest depths. Then $B_{s-kl,l}$ lies strictly in the other half. It is conditionally independent of $B_{s,l}$ given $Z$. These averages use **the same translated template**, without reversing any internal orientation. By conditional Jensen and the triangle inequality the last display is at most $2 E\|B_{s,l}-B_{s-kl,l}\|_1$.

Tile the interval of length $2kl$ beginning at $s-kl$ by $2k$ consecutive blocks of length $l$, with density averages $b_0,\ldots,b_{2k-1}$, and denote their grand mean by $\bar b$. The exact entropy difference is

$$
 H(l)-H(2kl)=\frac1{2k}\sum_{p'=0}^{2k-1} E D_{\rm KL}(b_{p'}\Vert\bar b).
$$

Each pair $b_{p'},b_{p'+k}$, $0\le p'<k$, has the same mean squared $L^1$ difference as the designated pair, by translation. The triangle inequality and Pinsker bound this common mean square by $8[H(l)-H(2kl)]$. Using **all** pairs avoids a factor $k$. Writing $\widetilde b_{ij}$ for the absolute variation at the stopped detectors as in (7), we obtain

$$
 \widetilde b_{ij}\le C(1+P)l/s+C\sqrt{H(l)-H(2kl)} .            \tag{12}
$$

The right side is independent of the earlier depth within the stated separation.

Take $l_j$ the largest power of two at most $s_j/J$. At fixed list and sufficiently fine mesh this exists. The dyadic intervals from $l_j$ to $2k_j l_j$ have multiplicity $O(1+\log J)$ on the log scale. Indeed $l_{j+1}\ge2l_j$ and $2k_j\le16J$. Their total entropy loss is thus at most $CP(1+\log J)$. By Cauchy, (12) bounds the stopped mean over pairs by

$$
        C\left[\frac{1+P}{J}+
                 \sqrt{\frac{P(1+\log J)}J}\right].
$$

The argument compares averages on the whole periodic array by translation, even when some auxiliary blocks in the tiling cross a wall. Only the two designated blocks need to be on opposite open halves.

### An explicit size range

To return to raw absolute variation, first replace $X_i$ by a draw from its law given $Z,L_i$ independently of $X_j$, retaining $Z,L_i,X_j$. After forgetting $L_i$ the cost is at most $\sqrt{2I(X_i;X_j\mid Z,L_i)}$ by conditional Pinsker and contraction. This comparison now needs only the variation between $L_i,X_j$ jointly and independently given $Z$, since the redraw preserves the true $X_i$ marginal given $Z$. Repeat on the other side. The two error terms in (11) thus give

$$
           b_{ij}\le \widetilde b_{ij}+2\sqrt{2 C_m q e^{-c_m r}} .
$$

This avoids multiplying an absolute variation estimate by an upper log likelihood bound.

Take $r=C_m'(1+\log(q+1)+\log(1/\eta))$, with the constant large enough that the last error is at most $\eta$. At the fixed stop $p\le C_m q(1+r)^4$ by covering the enlarged support. For a filled tangential cube of physical side $b_0\ge1$ use the sharper $p\le C_m(b_0+r)^3(1+r)$ and $q=O((1+b_0)^3)$. Discard the first $O(1+\log(1+r))$ depths if necessary to make the new first depth at least $10w$ and to provide all clearances. Here $w$ is in native units with $aw=O_m(1+r)$. Discarding $o(J)$ depths changes a bounded average by $o(1)$. At fixed $\eta$ the stopped comparison tends to zero if $P(1+\log J)=o(J)$. Consequently the prediction bound (8) holds if

$$
 \begin{array}{ll}
 q(1+\log(q+1))^4(1+\log J)=o(J)&\text{for an arbitrary translated pattern},\\
 b_0^3(1+\log(1+b_0))(1+\log J)=o(J)&\text{for a filled tangential cube}.
 \end{array}                                                     \tag{13}
$$

Take $\eta$ to zero last. The list can have $J$ of order $\log R$ in fixed length units. The position restriction on the pattern matters. The proof using (10)–(13) relies on the stated local conditional kernels, beyond the numerical area bound alone.

## 6. The common pair and a separate conditional consequence

At each $Z$, write $R_Z$ for the first partial trace of the squared skew tensor as in [joint slit loss (5)](joint-slit-loss.md). Thus $\operatorname{Tr} R_Z=\kappa(Z)$ and $R_Z\le(\kappa(Z)/2)I$. Lift all the following projections to the centered first-half history space. Let $P_{A,j}$ observe the patch, $P_j$ the complete layer at that depth, and write $P_t^{\rm time}$ for a prescribed temporal observation. Then

$$
 \begin{split}
 \frac1J\sum_j E_Z\operatorname{Tr} R_Z P_{A,j}&\longrightarrow0,\\
 E_Z\operatorname{Tr} R_Z (I-P_j)&\le(\epsilon_N+\epsilon_F)^2 .
 \end{split}                                                     \tag{14}
$$

Indeed the two traces measure exactly the squared norms in (8) and (9). The first average is over small projections, the second is a bound at every depth on the loss from a larger observation. A time persistence cost adds as a separate positive form $I-P_t^{\rm time}$ with its own normalization, as in [joint slit loss (14)–(15)](joint-slit-loss.md). The projection errors from the single-time approximation have no justified factor $1/a$.

If a sum $B$ of these positive forms divided by the respective tolerances has trace at most one in $R_Z/\kappa(Z)$, its compression to the original half observation space has a spectral subspace below 3 of dimension at least two. Otherwise the complement of that subspace carries at least half the density and costs at least $3/2$. This gives two orthogonal unit directions on the **same** initial observation passing all the individual tests up to a factor 3. For a real skew tensor one can instead select a contributing orthogonal pair by its skew normal form and the average of the two vector costs. The applicable exceptional-wall probability is always computed with $\kappa(Z)dP_Z/E\kappa$. The conclusion on physical packets requires nonvanishing interaction weight. Two good directions alone need not realize the observed signed overlap.

The [short bridge estimate (2)](../bridge-locality.md) of the lead Codex analysis and the growing-bridge analysis removes the average under its hypotheses over depths for fixed interior readings of a far-readable signal. Namely, suppose $I(A;M_s\mid M_0)\to0$ for a compact raw box $A$ strictly within the open segment $(0,s)$ at fixed positive placement, with $s\le H$ and its physical distance to the far end growing. This is **an additional input**, not used above. With $\mathcal E_s$ the entire complementary arc including its end cuts, the exact Markov law gives

$$
 I(A;\mathcal E_s\mid Z)=I(A;M_s\mid M_0)-I(A;M_H\mid M_0).
                                                               \tag{15}
$$

Indeed $M_H$ is in the complementary arc, and given $M_0,M_s$ its interior is independent of $A$. Thus the extra input would bound the left side by a quantity tending to zero, also with $U'$ supplied in the conditioning. Pinsker then bounds the norm of the prediction of a bounded far-readable $K$ from $(\mathcal C,A)$ by the far approximation error plus a vanishing amount. The same argument applies to readings on any subset of the complementary arc. It does not include tangentially distant readings still lying inside $(0,s)$ with the intermediate region pinned. Nor does it yield an estimate on a growing or dense first-half observation without a uniform version of the input.

## 7. A compact contact and a displaced wall

Here are two consequences for [the replica exterior calculation](slit-replicas.md), §§1 and 4.

First the local comparison in [short bridge §§3–4](../bridge-locality.md) can test a **single rigid cluster** crossing the joining wall. Let $B$ be any bounded raw reading on both arms of the stitched experiment in a fixed compact box meeting the wall, with $|B|\le1$. Take the pattern $F$ of the [sixteen-copy argument §4](growing-bridges.md) to be all of $B$, with dummy spectator $G=1$ of empty support. There are two empty time gaps about the marked copy after the three diagonal translations. No internal time gap in $B$ is needed. The coefficients annihilating the low powers of the displacement move all the links of $B$ together, including any that originally lay on the join. The Taylor bound on the marked copy and continuation back in the three diagonal displacements are unchanged. On the initial open range translate the whole cluster onto one arm, where either stitched law has the ordinary marginal. The single continuation of [short bridge (8)–(9)](../bridge-locality.md) to its original placement therefore gives

$$
  \limsup_a \sup_{|B|\le1}
       |(Q_s-Q_\circ)B|\le C s^{-\eta}                         \tag{16}
$$

with $s$ here a **physical** far separation and constants depending on the compact geometry and the pressure assumptions there. This uses the genuine two-arm laws of that calculation. No singular four-arm law is inserted into the comparison.

In particular take $B=(\Theta f) f$ with $f$ an arbitrary bounded one-arm function, allowed to touch the joining wall and to use a bounded portion of it. One obtains the squared conditional norm difference of [short bridge (1)](../bridge-locality.md) at contact. More generally let $\Delta$ be the conditional law of a compact contact reading $T$ given $M_0,M_s$ minus its law given $M_0$. The signed measure obtained by averaging $\Delta\otimes\Delta$, retaining any prescribed compact portion of $M_0$, has absolute variation bounded by (16). This follows by expanding the two factors and using $E[\Delta\mid M_0]=0$. For any vector function $u(T)$ in a real Hilbert space with pointwise norm at most one, possibly using the retained portion of the wall, this also gives

$$
            E\left\|\int u\,d\Delta\right\|^2
                      \le C s^{-\eta}
$$

in mesh upper limit, by testing the kernel $\langle u(T_1),u(T_2)\rangle$. The estimate does not give the total variation of $\Delta$ before averaging. A cutoff-dependent sign or direction chosen using the entire wall may be invisible to this signed measure. In particular (10) here needs a gap between the raw observation and the exterior. It cannot simply be used for a contact test with the whole adjoining wall included in the exterior.

Second, an exterior prediction lower bound is available at a finite normal width without a contact hypothesis. Let $Q$ be the spacetime box disjoint from the observed temporal section(s) in [the replica calculation (13)](slit-replicas.md). Take any square-integrable section reading $W$ with conditional interaction $K$, $\rho=\|W\|^2$, $\kappa=\|K\|^2>0$. Translate the two perpendicular walls by distance $y$ so $Q$ lies strictly inside one of the new private half-volumes. The translated reading $K_y=\tau_y K$ depends on the translated walls and on data from the same complete temporal sections. It is therefore measurable on the exterior $\mathcal E_Q$. Its pairing with every interior $F$ vanishes by centering in the opposite private history. Moreover

$$
       \frac{|\langle W,K_y\rangle|}{\sqrt\kappa}
          \ge \big(\sqrt\kappa-\|\tau_y W-W\|\big)_+ .
$$

Subtract the component of $W$ along $K_y$ before pairing with $E[F\mid\mathcal E_Q]$. Cauchy yields

$$
  \|E[F\mid\mathcal E_Q]\|^2\,
       \left[\rho-\big(\sqrt\kappa-\|\tau_y W-W\|\big)_+^2\right]
                   \ge |\langle F,W\rangle|^2 .                \tag{17}
$$

This needs no readability from either end. For the normalized slit state the squared displacement error is $O(\log(2+|y|)/L)$ in the ordered limits, from integrating $2(1-\cos(qy))$ against the normalized slit density and splitting at $|q|=1/|y|$. Thus for $\log(2+|y|)=o(L)$ this forces nearly the full interaction cost. Each geometry and displacement is fixed before the physical limits at its packet. The estimate alone loses its strength if the exterior is exhausted at fixed packet. No convergence rate of that exhaustion is supplied by (17).

## 8. Locations selected using the walls

The estimate can pay for some adaptive locations, including a different address map at each layer. At depth $s_j$ prescribe a list of $M$ possible tangential translates of one fixed-size cube, before seeing the field. The locations and their relative positions can be completely different at every depth. Let $a_j$ be any selector into its list measurable in $\mathcal C=(Z,U')$. In (8) take $X_j$ to be the selected raw patch. Then (8) still holds under the assumptions of §5 if

$$
             M(1+\log(M+1))^4(1+\log J)=o(J).                 \tag{18}
$$

The selector cannot inspect unobserved values in the first private history.

To prove this, use the same stopped channel for every candidate, translated to the appropriate location. For each pair $i,j$ and pair of fixed choices $a,b$, the absolute variation comparison following (12) also holds when the opposite half is supplied. Restrict its test to the event $a_i=a,a_j=b$. The raw and stopped comparison errors then sum to at most $2M^2\sqrt{2C_m e^{-c_m r}}$ for unit cover cost, with constants adjusted for the fixed cube. For the stopped laws the restricted terms sum to precisely the comparison for the selected pair, conditional on $\mathcal C$, since the choice events partition that conditioning space. Choose $r=C_m'(1+\log(M+1)+\log(1/\eta))$, leaving raw error at most $\eta$. Now $P\le C_m(1+r)^4$.

For continuation at a fixed pair of depths, split the selected test by the same $M^2$ events. Each gives a wall function bounded by one after integrating out $U'$ at fixed $Z$, even if the test uses $U'$. Thus the complex estimate is at most $2M^2e^{2P}(1+o(1))$. At every real mesh shift the selected average is still a difference of probability laws of absolute variation at most two. Hold the address maps fixed during this shift. The argument preceding (12) bounds the derivative by $C(1+P+\log(M+1))/s_j$.

In the averaged reading term following that derivative estimate, only the **later** selected address needs to be charged. Indeed the earlier density integrates to one even at the selected address. Write $B_{s,l}^b$ for the later translated average using its candidate $b$. Its conditional expectation given $\mathcal C$ equals that given $Z$ at fixed $b$. Thus

$$
 E\left\|B_{s,l}^{a_j}-E[B_{s,l}^{a_j}\mid\mathcal C]\right\|_1
 \le \left(\sum_{b=1}^M E\left\|B_{s,l}^b-E[B_{s,l}^b\mid Z]\right\|_1^2\right)^{1/2}
 \le C\sqrt{M[H(l)-H(2kl)]}.
$$

The second inequality uses the conditional Jensen estimate against the opposite block in squared norm and the same stationary entropy for every deterministic translate. Summing over depths as in §5 proves an upper bound on the mean pairwise absolute variation of

$$
 \eta+C\left[
 \frac{1+P+\log(M+1)}J+\sqrt{\frac{MP(1+\log J)}J}
 \right]+o(1).
$$

Dropping the required $o(J)$ earliest depths and taking the same ordered limits proves (18) by the second moment calculation in (8).

For a selector with no bound on its finite alphabet, let $h_j$ be the ordinary Shannon entropy of the address in the true law. If $J^{-1}\sum_j h_j=o(\log J)$, retain at each depth only choices of probability at least $J^{-1/2}$. The discarded probability is at most $2h_j/\log J$. Filling in a default choice and applying (18) with at most $1+\sqrt J$ candidates gives the same conclusion for bounded centered readings, since changes occur on known choice events and each squared predictor is bounded by $B^2$. One can use coarse physical location cells as addresses by enlarging the observed cube by a fixed amount to cover all fine locations in the chosen cell. Thus a surviving single-cube readout over a positive fraction of the geometric depths requires at least order $\log J$ mean location entropy along that sequence. This is a restriction on such a readout, not on unrestricted collective use of the layer.

More quantitatively, let $0<\sigma<1$ and keep addresses of probability at least $J^{-\sigma}$. The same proof gives

$$
 \limsup \left[\frac1J\sum_j \|G_j\|^2 -\frac{B^2}{J\log J}\sum_j h_j\right]\le0 \tag{19}
$$

in the ordered upper limits. Indeed the estimate first gives coefficient $B^2/\sigma$. On any subsequence where the difference could be positive the normalized entropy is bounded, so one can pass to $\sigma\uparrow1$.

## 9. Paying for selection of the test at a wall contact

In the two-arm setting of (16), let $T$ be a compact first-half reading allowed to touch $M_0$ and let $Z_c$ be any fixed compact portion of $M_0$. Use $s$ in physical units and $s\le R/2$, with $T$ inside $[0,s)$. The complete other arm $U'$ is still independent given $Z=(M_0,M_H)$. Suppose that a test $f_\theta(T,Z_c)$, $|f_\theta|\le1$, is selected by a parameter $\theta$ from $U'$ and $Z$, with optional independent randomness. For a fixed value of that parameter define

$$
  D_\theta=E[f_\theta(T,Z_c)\mid Z,F]-E[f_\theta(T,Z_c)\mid Z]
$$

on the first arm, where the far strip $F$ is contained in the complement of $(0,s)$. In this formula the conditional kernels use the first-arm law and the parameter is an argument of the test.

First sample a reference parameter with law $P(d\theta\mid Z_c)$ independently of the remaining field given $Z_c$. Use an independent uniform seed and a deterministic function of $Z_c$ at each cutoff, since the finite observations are on standard Borel spaces. At each fixed seed the resulting function of the compact raw data is a deterministic bounded reading. By nesting through $M_0,M_s$ and (16),

$$
                   E_{\rm ref}|D_\theta|^2
                         \le C s^{-\eta}+o_a(1).
$$

Indeed the projection difference for $(Z,F)$ versus $Z$ is bounded in norm by the one for the full exterior of $(0,s)$ versus $M_0$. This argument needs uniformity over all deterministic readings in (16).

In the original law the distribution of $\theta$ given $Z,F$ is $P(d\theta\mid Z)$. Thus the divergence of its joint law with $Z,F$ from the reference just used is $I(\theta;Z\mid Z_c)$. Apply the data processing inequality to a Bernoulli draw of success probability $|D_\theta|^2/4$. For success probabilities $p,q$ under the two laws, $D_{\rm KL}(p\Vert q)\ge p\log(1/q)-\log 2$. Consequently for large $s$

$$
       E |D_\theta|^2 \le
          \frac{4[I(\theta;Z\mid Z_c)+\log 2]}
               {\eta\log s-\log C'+o_a(1)} .                     \tag{20}
$$

Increase $C'$ if necessary and take the mesh limit first. If $K$ has centered first leg and far approximation error $\epsilon_F$ as in (3), condition on $\mathcal C,F$ and subtract the mean given $\mathcal C$ to obtain

$$
     |\langle K,f_\theta(T,Z_c)\rangle|
           \le\epsilon_F+\|K\|_2(E |D_\theta|^2)^{1/2}.          \tag{21}
$$

An auxiliary seed in the choice is taken independently and included in both conditioning spaces.

In particular for a deterministic bounded shell function of the two contacting private shells $T_1,T_2$, put $T=T_1$ and $\theta=T_2$. It would suffice that $I(T_2;Z\mid Z_c)=o(\log s)$ for some fixed compact wall patch containing all direct wall reads. More economically one may supply just the label needed to choose the first-shell test, including an approximate representation with a controlled $L^2$ error under the original joint law. A finite list of subpower size in $s$ suffices. No estimate asserting the needed conditional information for the *whole* contact shell is proved here. The fact that $T_2$ is far from the omitted part of the wall does not allow dropping the intervening wall pins from the conditional mutual information.

## 10. Replacing an exterior prediction by an actual coarse collar

This addresses a different difficulty in the [replica exterior problem](slit-replicas.md). Conditioning on an auxiliary measurement can correlate the independent interior and exterior of an exact separator. A monotone profile controls this cost. The construction permits a compact collar meeting the perpendicular wall, because it only uses clearance of the **preparation** from the collar.

Fix a bounded raw preparation $F_0$ in the interior of a nested family of boxes $Q_u$, with increasing physical radius $u$ in a fixed interval $[u_0,u_1]$, a fixed positive clearance from its endpoints and the observed temporal sections outside. Take concentric boxes for definiteness. Write $\mathcal E_u$ for the exterior observation and $T_u$ for its raw boundary collar, with the one-plaquette convention in the replica argument. Then

$$
  G_u=E[F_0\mid\mathcal E_u]=E[F_0\mid T_u],\qquad
  a(u)=\|G_u\|_2^2
$$

is an exterior prediction with nonincreasing squared norm. Use any $0<\delta$ smaller than the clearance and enlarge the interval slightly in setting up the family. For the raw observation $X=T_u$ let $L_{u,m}$ consist of the stopped links used in (10), now using a **small** physical separation $r<\delta/4$ and increasing $m$. The error bound before fixing $m$ in (10) is the one of [short bridge (11)](../bridge-locality.md). Hence with a fixed maximum radius, the uniform error

$$
  I(T_u;F_0\mid L_{u,m})\le e_m(\delta),\qquad e_m(\delta)\longrightarrow0
$$

holds on the ordered tails at each fixed $\delta$. This uses a bounded physical covering of the collar, the reverse kernels and the same bare trajectory. The forward localization means $L_{u,m}$ can be drawn from the actual raw collar enlarged by $\delta$ and extra independent randomness. For sufficiently high $m$ this whole enlarged collar is in $\mathcal E_{u-\delta}$. Use a slightly smaller margin if necessary for native rounding.

Put $Y=L_{u,m}$, $G_Y=E[F_0\mid Y]$, $V=E[F_0\mid T_u,Y]$ in the actual coupling. By conditional Pinsker, then nesting and orthogonality,

$$
 \begin{split}
 \|V-G_Y\|_2^2&\le2\|F_0\|_\infty^2 e_m(\delta),\\
 \|V-G_u\|_2^2&=\|V\|_2^2-\|G_u\|_2^2
                               \le a(u-\delta)-a(u).
 \end{split}                                                     \tag{22}
$$

The second inequality follows by enlarging the conditioning to the entire nearer exterior and the independent random seeds, on which the prediction is $G_{u-\delta}$. In particular

$$
 \int_{u_0}^{u_1}\|G_Y-G_u\|_2^2\,du
   \le 4(u_1-u_0)\|F_0\|_\infty^2 e_m(\delta)
                  +2\delta\|F_0\|_\infty^2 .                    \tag{23}
$$

One may first use localizations at fixed $m,\delta$ in the mesh and period limits, then send $m$ to infinity, then $\delta$ to zero. Alternatively take a common monotone profile extraction and use every continuity radius. Averaging the stochastic output $G_Y$ over its independent seeds at fixed raw data is a contraction relative to the raw $G_u$ in (22)–(23).

The same estimate applies to a normalized limiting stress preparation through any fixed bounded approximating list to the extent that the **exterior** approximation is separately controlled. The constants above use the ordinary bound on the actual preparation. There is no assumption of uniform ordinary moments for the unbounded stress. This bypasses a possible error of treating the stopped observation as if it were an exact separator.

In particular, to prove $\langle K,G_u\rangle\to0$ at continuity radii, it suffices to do so for the true stochastic collars at each fixed stop with the displayed clearances. Those have a finite number of outputs independent of the mesh and period at fixed $m$. The outputs whose forward stencils cross the perpendicular wall can still jointly use both arms. Finite output dimension does not give a finite one-sided communication bound for such a test. Neither (20) nor the ordinary positive separation between $F_0$ and $Y$ removes this last dependence.

## 11. A smooth compact approximation with small integrated gradient

Here is a way to place a concrete exponent on the remaining slit comparison. It uses the observation of [retained gradient §§1–2](../retained-gradient.md) that averaging disjoint positions of a predicted surface saves another power of the mesh. The surfaces here are the boundaries of compact four-dimensional boxes, and the argument uses only local score estimates at a stop that is fixed during the finer physical limits. No unbounded set of hidden observations is supplied.

Fix the family in §10, with $|F_0|\le1$ for convenience, and take $Q_u$ concentric cubes in maximum distance, $u$ a radius in a fixed interval of length $l_0>0$. Other rectangles with face velocities bounded above and below by positive constants also work. Choose all radii with fixed positive preparation clearance. Write $a_j$ for the spacing at a high stop, $B=\widehat\beta_{j+1}\asymp\log(1/a_j)$, and let

$$
  r_j=a_j B^{100},\qquad
  A_j(u)=\{\text{stopped links within } r_j\text{ of } T_u\},\qquad
  v_{u,j}=E[G_u\mid U_j(A_j(u))].
$$

Rounding of the raw and stopped neighborhoods may use fixed margins throughout. In (22) the predictor $G_Y$ approximates $G_u$ from a subset of this list by taking $\delta=2r_j$ and a suitably smaller fixed fraction of $r_j$ in (10). The observation kernel has radius $a_j B^{o(1)}$. The error bound in [short bridge §5](../bridge-locality.md) or [area information (1)](../area-information.md) before fixing the stop has at most a polynomial in $a_j^{-1},B$ against $\exp(-c B^{68})$. Thus (22) and the optimality of $v_{u,j}$ give

$$
            \int E|G_u-v_{u,j}|^2\,du \le C r_j .                \tag{24}
$$

Use the same observation chain for all radii. All estimates at growing $j$ in this section are made first on the fine tails above that fixed $j$, with large enough physical period to contain the fixed compact boxes. Their constants can depend on the chosen boxes and on $l_0$.

### Last-noise scores on a local list

Here are details on the needed uniformity at the stop. For any bounded reading $|G|\le1$ on the raw field set $V=E[G\mid U_j]$. In the step $Y=U_{j+1}\to W=U_j$, retain the sampled frame and bond choices in the predictor $Q$, with the original sharing rule. Conditional on those choices and $Y$, write $S_e$ for the score of the final noise in its **output** coordinate $W_e$. In an orthonormal Lie basis $|S_e|\le CB$ by [W §7.1](https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=37). The derivative of the positive mixture quotient gives

$$
 d_e V=\operatorname{Cov}(G,S_e\mid W),\qquad
 \sum_{e\in A}|d_e V|^2
      \le \|\Sigma_A(W)\|_{\rm op}\operatorname{Var}(G\mid W)
$$

for any list $A$, where $\Sigma_A$ is the conditional covariance matrix of the scores on $A$. The same derivative formula with just the indicated noise coordinates gives derivatives of $v_{u,j}$ when $G=G_u$ and $A=A_j(u)$. First and second single-coordinate derivatives of either quotient are bounded by $CB^2$, and first derivatives of the log marginal density by $CB$. Indeed all dependence on the output coordinates is in the positive last noise. The posterior law of the tags themselves need not be smooth in $Y$.

For two bonds $e,f$ at output distance greater than $B^{60}$, the needed bound is

$$
             E|\Sigma_{ef}(W)|\le C e^{-c B^3}.                 \tag{25}
$$

We give the reduction to [posterior screening (3),(9)](../posterior-screening.md) to avoid any reliance on a fixed-period prefactor or on independence of distant sampled tags under arbitrary conditioning. Given $Y,W$ the free frame choices have single-site weights from the predictor rule and one pair factor for each bond, obtained by averaging its last noise over its own bond choice. Given the frames, the remaining bond choices are independent. Off the sites at which the deterministic frame criterion fails, the actual frame is fixed. Thus only connected sets of nearest-neighbor failed frame sites can transmit conditional dependence of the choices. On the event that the clusters meeting the endpoints of $e$ lie inside distance $B^{50}/2$ of it, $E[S_e\mid Y,W]$ uses only $Y,W$ in its $B^{50}$ neighborhood, including the incident noise weights and fixed frames. Use zero as a local proxy if the cluster examination reaches the smaller radius. For separated bonds with both examinations successful, the conditional covariance given $Y,W$ vanishes.

To check the exceptional probability, each failed frame needs a nearby failed local test of [posterior screening §2](../posterior-screening.md). Indeed the small chart on the patch forces the minimizing branch, as in §4 there. The stencil radii are $B^{o(1)}$ and the small cells have side at most $B^{1/4+o(1)}$ in input units. A connected path of failed frames reaching output distance $B^{50}/2$ forces a connected path of marked or neighboring small cells of diameter at least $B^{48}$ in small-cell units. Here one may enlarge the adjacency by a fixed number of cells, choosing the slow gates so the predictor patches are shorter than a small cell. Select a self-avoiding path of that length, recording one of a bounded number of witness cells at each step. A fixed fraction of the witnesses are distinct by bounded overlap. The count from the prescribed neighborhood is at most $B^C C^{B^{48}}$, which (3) there absorbs even after a fixed thinning of the cells. This gives an error smaller than $\exp(-c B^3)$ on the true marginals. Finally apply the conditional variation estimate (9) there with all of $W$ supplied to the two local proxies, at distance a fixed fraction of $B^{60}$ in output units. Its cost is polynomial in $B$ times $\exp(-cB^{28})$. The conditional covariance decomposition over $Y,W$ and the score bound now give (25). All distances can be used on the large-period tails, and no union over the whole torus is made.

For $A=A_j(u)$, the cardinality is $O(a_j^{-4})$. Row sums for the near entries of $\Sigma_A$ cost $C B^C$, and the sum over all its far entries in mean is negligible by (25). It follows that

$$
    E\sum_{e\in A}|d_e V|^2
       \le C B^C E\operatorname{Var}(G_u\mid W)+ e^{-c B^3}.
$$

Moreover $\|V-v_{u,j}\|_1\le e^{-c B^3}$ by [nonlinear screening (2),(5)](../nonlinear-screening.md) with $G=G_u$, supplied on the bounded shell. Use the same polynomial cover and $r_j/\lambda$ as in (24). For $D=V-v_{u,j}$, Haar integration by parts on the full $W$ density $p$ bounds

$$
 \|d_e D\|_2^2
     \le \|D\|_1\,
          \|\Delta_e D+\langle d_e\log p,d_e D\rangle\|_\infty
     \le C B^C e^{-c B^3}.
$$

Only the same-coordinate derivative bounds of the positive mixture enter. Summation over $A$ and (24) therefore give

$$
            \int E|d v_{u,j}|^2 du\le C B^C r_j .               \tag{26}
$$

Put $\bar G=l_0^{-1}\int G_u\,du$ and $v_j=l_0^{-1}\int v_{u,j}\,du$. At each stopped link the set of radii for which it can occur in the derivative has length at most $C r_j$. Hence Cauchy in the contributing radii on each link, then summation, gives

$$
          E|v_j-\bar G|^2\le C r_j,\qquad
          E|d v_j|^2\le C B^C a_j^2.                            \tag{27}
$$

This construction is smooth on the compact stopped list and uses no derivative of a raw cutoff estimator. It is the disjoint-position gain from the averaging of **actual exterior predictions**.

## 12. What a far-readable interaction forces at a fixed stop

Here is the conditional consequence of (27). The spatial localization analysis proposed testing a conditional Poincaré estimate on the narrow unmeasured strip of a stopped field. Two additional features matter for the exponent below. One uses smooth **posterior** averages (27) on compact boxes. The second keeps the smooth test fixed and moves **the testing wall** through many positions. This gives another power of the stopped spacing.

Let $W_0$ be a fixed physical section reading represented in the ordered Hilbert limit, with translations continuous in the $x_1$ direction. Assume that for every $\epsilon>0$ it can be approximated to $L^2$ error at most $\epsilon$ in ordered upper limit by an average $\bar G$ as in §11 with a fixed bounded preparation. Here the bound on the preparation can depend on $\epsilon,W_0$. Cubes can be replaced by nested positive-time rectangles, provided every face moves with speed bounded away from zero over the fixed averaging interval and the preparation and observed sections have positive clearance. This approximation follows for the stipulated fixed packets from [the exterior prediction comparison](../local-prediction.md), §§5–6, with the [displaced rectangle argument](outer-shells.md) §8, and bounded matched representatives. Indeed first approximate the section vector by the prediction of a fixed bounded preparation. Take the positive-time rectangle giving a sufficiently small upper gain with the bottom face at a small positive time. All slightly larger rectangles still disjoint from the measured sections have intermediate predictor norm by nesting, so one can average over such a fixed nonempty interval. Then choose $j$ large in (27), with all these choices preceding the mesh limit.

Use $K=\Pi_{\rm int}W_0$ and suppose $\|K\|_2^2\to\kappa>0$ on the extraction. For this section assume the far-strip approximation of §1, with ordered upper error $\epsilon_F$ such that

$$
                       c_0=\sqrt{\kappa-\epsilon_F^2}>0 .
$$

The far strip lies on the other side of a layer going to infinity in physical units. We do not need a near approximation. For $|y|\le d$, translate the two complete walls and the whole experiment by $y$ along direction 1. The conditional interaction is $K_y=\tau_yK$, and the approximation error is unchanged. Choose $d>0$ so small that $\|\tau_y W_0-W_0\|\le c_0/8$ in the limit on that interval. Only fixed **finite** lists of displacements are used at each $j$. Choose the compact preparation and average so that $\|\bar G-W_0\|\le c_0/8$, then take $j$ large such that $\|v_j-\bar G\|\le c_0/8$, in the corresponding upper limits. Here $v_j$ stays **unchanged** as $y$ varies.

Take a compact stopped list $A_j^*$ containing the support of $v_j$ with any fixed additional physical margin. It can include a large fixed surrounding box. Let $S_j(y)$ be its strip $|x_1-y|\le w_j$ with $w_j=a_j B^2$, enlarging the constant initially if needed. This is a physical length. The total forward dependence radius down to the stop is $a_j B^{o(1)}$ under the stated slow gates. Thus every stopped link in the complement of the strip uses raw links entirely on **one** side of the translated slit, and on the first side uses only a compact set strictly away from both walls at that fixed $j$. The complete raw first-arm set can be enclosed in a fixed box with positive clearance. Independent seeds for the actual stochastic observations can be supplied, including the seeds shared by several outputs. This does not reveal the values of any unseen raw links.

Let $P_y$ condition in the raw law on the two translated walls, the whole other private history and this enlarged compact first-arm set. By [short bridge (16)–(17)](../bridge-locality.md) or (15) here and conditional Pinsker,

$$
                 \limsup \|P_y K_y\|\le \epsilon_F .
$$

Use bounded interaction approximants before improving the norm error if necessary. Given the walls, $P_y$ acts by a projection in the first private history and identity on the second. It therefore commutes with the translated conditional interaction projection. Every stopped test $V$ on the off-strip list, averaged over forward seeds given the raw data, belongs to the range of $P_y$. Consequently

$$
              \|V-\tau_y W_0\|\ge\|(1-P_y)K_y\| .
$$

First contract the difference by averaging its seeds, then by the commuting projections. This argument handles a joint function of both off-strip parts and does not pay the norm of the additive component.

Take $V=E[v_j\mid U_j(A_j^*\setminus S_j(y))]$. Triangle inequality gives for every tested displacement, in ordered lower limits,

$$
  E\operatorname{Var}\big(v_j\mid U_j(A_j^*\setminus S_j(y))\big)
                          \ \ge\ c_0^2/4 .                       \tag{28}
$$

The left side denotes the limiting lower bound, with $v_j$ evaluated on its stopped marginal inherited from the whole history. Choose a deterministic list $\mathcal Y_j\subset[-d,d]$ with spacing $4w_j$ and cardinality comparable to $d/w_j$. Harmless mesh rounding does not spoil disjointness. By (27) the mean strip gradient satisfies in ordered upper limits

$$
  \frac1{|\mathcal Y_j|}\sum_{y\in\mathcal Y_j}
      E\sum_{e\in S_j(y)}|\nabla_e v_j|^2
                      \le C B^C a_j^3 .                           \tag{29}
$$

All estimates use the same test and compact list on each history. In particular any conditional Poincaré comparison of the left side of (28), averaged over these strips, to (29) plus an error tending to zero must have multiplier at least $c a_j^{-3}B^{-C}$ for all sufficiently high fixed stops. A multiplier $O(a_j^{-3+\gamma})$ for any $\gamma>0$ would exclude this far-readable branch. Only an inequality on these bounded smooth test families is necessary.

The operator to test is on the **actual compact marginal**. Conditioning also on every link outside $A_j^*$ could lower the variance, and that would require an additional comparison. Conversely extra observations known to be functions of the same off-strip raw sets and independent seeds can already be included in the projection proof of (28). The list may be enlarged at each $j$ before the physical limits, as long as it remains inside a fixed physical region for that $j$, with the strip still shielding the two sides. No strip Poincaré estimate of the required strength is established here. The exterior upper estimate and the bridge estimates are additional inputs from [the public working derivations](https://github.com/arivero/ym-gap/commit/9a4e07a83540bc77d525cbc510ce80bac2f72262). The result is a necessary slow conditional response if the interaction persists, with no conclusion that this hypothesis occurs on the Wilson trajectory.

### An explicit slow spectral component

The quantity $c_0^2$ above is exactly the lower limit of the squared far prediction when the far approximation is its own conditional expectation with error $\epsilon_F$ in upper limit. Thus (28) applies even to a **partial** persistent prediction. The simultaneous hypotheses of near and far approximation in (9) are not used in this part.

For each fixed stopped law and displacement $y$, define $A_{j,y}$ by the quadratic form on functions of $U_j(A_j^*)$

$$
        \mathcal D_{j,y}(f)=
          E\sum_{e\in S_j(y)}|\nabla_e f|^2 .
$$

This is the direct integral of the compact conditional link diffusions at fixed observed complement in this list. The local marginal is smooth and strictly positive from the last noise, so the kernel consists exactly of functions of the complement. This uses connectedness of the product group. We may work on all functions or on the invariant subspace when the chosen observations are gauge invariant and all its gauges act on the list by the induced endpoint action. A zero spectral component alone cannot give (28).

The spectral theorem and (28)–(29) imply that for suitable constants $C_1,C_2$, independent of large $j$ for the fixed construction,

$$
 \liminf_R\liminf_{a\downarrow0}
 \frac1{|\mathcal Y_j|}\sum_{y\in\mathcal Y_j}
 \|\mathbf1_{(0,C_1 a_j^3 B^{C_2}]}(A_{j,y})v_j\|^2
                      \ge c_0^2/8 .                             \tag{30}
$$

Indeed the component above that interval costs at most (29) divided by its upper endpoint. If $|v_j|\le b_*$ from the fixed preparation, the product law of a uniformly chosen tested displacement and the corresponding observed exterior therefore assigns a fraction at least $c_0^2/(16b_*^2)$ in lower limit to fibers carrying squared spectral mass at least $c_0^2/16$ in this interval. This follows by bounding the other fibers by $c_0^2/16$ and every fiber by $b_*^2$. It rules out attributing the needed slow contribution wholly to a vanishing probability of exceptional conditioning data with that fixed preparation. The spectral statement refers to the auxiliary stopped conditional diffusion with the metric above. It is not a bound for the physical Hamiltonian.

The independent [temporal averaging argument of slit replicas §12](slit-replicas.md) uses a related translation of the tested wall and the actual Gamma prior on moving raw sections. Here the averaging is over compact box boundaries and the measurement and energy both use one stopped marginal. The localized list and the extra posterior hypotheses in (24)–(27) are specific to this route.

## 13. Angular information across the omitted strip

A nearly rigid color rotation of one face relative to the other can remain after a Dirichlet bound on the other components. Here is the constant-direction information in a transverse Gaussian comparison. This concerns the **averaged curvature** for that comparison. A conditional Poincaré inequality in the interacting law needs additional control.

### The two Gaussian faces

Use $-\operatorname{tr}(XY)$ on $\mathfrak{su}(3)$. Let $L,R'$ be two lists of centered Gaussian observations with the same covariance structure in each of the eight independent color components. Restrict to nonsingular coordinates and use the real covariance in one color. Write $\sigma_i<1$ for the singular values of the cross covariance after whitening the two separate covariance matrices. Rotate the second list by the same $\operatorname{Ad}_{\exp(tX)}$ in every entry. Then the Fisher information of this relative rotation at the true joint law is

$$
             \mathcal I_X
         =6|X|^2\sum_i\frac{\sigma_i^2}{1-\sigma_i^2}.            \tag{31}
$$

Indeed the whitening and the two singular changes of basis commute with global color rotation. On a paired mode the negative log density has the only varying term

$$
      -\frac{\sigma_i}{1-\sigma_i^2}
                   \langle L_i,\operatorname{Ad}_{\exp(tX)} R'_i\rangle .
$$

Its second derivative has mean
$\sigma_i^2\operatorname{Tr}(\operatorname{ad}_X^*\operatorname{ad}_X)/(1-\sigma_i^2)$.
The adjoint trace is $6|X|^2$ by the $SU(3)$ Killing form in this metric. Orthogonality of the adjoint rotation preserves the normalization. Differentiating twice therefore identifies this expectation with the variance of the score. Unpaired modes contribute zero. Keeping only some linear observations transforming in the same color representation gives a lower bound for the full information by conditional Jensen on the score.

For the free Wilson curl form in temporal gauge, take tangential momentum $p\ne0$ in the three-dimensional Brillouin zone and the two tangential polarizations perpendicular to the tangential difference vector. Put

$$
        \lambda(p)=4\sum_{\nu=1}^3\sin^2(p_\nu/2),\qquad
           \cosh\omega=1+\lambda/2 .
$$

In each polarization the precision on the infinite normal line divided by the coupling is $2+\lambda$ on the diagonal and $-1$ at displacements one. The covariance at separation $d$ times the coupling is $e^{-d\omega}/(2\sinh\omega)$, by substitution in the difference equation. Equivalently minimize on a strip of $d$ steps at fixed endpoints, with half the tangential magnetic cost at each end. The minimizing sequence is

$$
      A_r=\frac{\sinh((d-r)\omega)L+\sinh(r\omega)R'}{\sinh(d\omega)} .
$$

The two endpoint derivatives give the diagonal coefficient $\sinh\omega\coth(d\omega)$ and the off-diagonal coefficient $-\sinh\omega/\sinh(d\omega)$. The Gaussian determinant is independent of the endpoints. This sign gives a positive expected cost for rotating the two measured colors out of alignment.

Thus $\sigma=e^{-d\omega}$. With both polarizations, (31) per tangential site and per $|X|^2$ gives

$$
 m_{\rm ang}(d)=12\int_{[-\pi,\pi]^3}
          \frac{1}{e^{2d\omega(p)}-1}\,\frac{d^3p}{(2\pi)^3},
 \qquad
 d^3 m_{\rm ang}(d)\longrightarrow \frac{3\zeta(3)}{2\pi^2} .      \tag{32}
$$

One may first use a real Fourier basis on a finite transverse torus omitting the zero mode and then the normalized integral. The singularity at zero is integrable, bounded by $C/(d|p|)$. For the limit use $p=u/d$, $\omega(p)\sim |p|$ and $\omega(p)\ge c|p|$ on the zone. Radial integration of $\sum_{k\ge1}e^{-2k|u|}$ gives (32). At $d=1$ the integrand is the one-step covariance above, so the value is $12(g_4-1/8)$ by the lattice Green equation at the origin. This agrees with the conditional coefficient in [the one-slit calculation](../spin-loss.md). The agreement concerns this normalization only.

### What is insensitive to the fine symbol

For a color-independent Gaussian form one need only know a low-frequency window. Take the normal separation $d=\lceil B^\zeta\rceil$ in native units, for any fixed $\zeta>0$. Consider a unit tangential linear polarization perpendicular to the tangential difference vector, and let $C_B(p,q)$ be its free covariance symbol times the coupling, at normal momentum $q$. Assume

$$
 |C_B(p,q)|\le \frac{B^{o(1)}}{|p|^2+q^2},\qquad
 C_B(p,q)=\frac{c_B}{|p|^2+q^2}
                   +O\!\left(\frac{B^{o(1)}}{\sqrt{|p|^2+q^2}}\right)
$$

in the second assertion near zero, with $c_B,c_B^{-1}\le B^{o(1)}$ positive. It suffices that the second range contains the ball of radius $2d^{-2/3}$. This is an explicit hypothesis on the comparison symbol, avoiding any claim about derivatives of hard selectors.

On $1\le |u|\le2$, $p=u/d$, the normal Fourier covariances at separations $0,d$ are

$$
    \frac{c_B d}{2|u|}\,[1+o(1)],\qquad
    \frac{c_B d}{2|u|}\,[e^{-|u|}+o(1)] .
$$

Indeed the portion $|q|>d^{-2/3}$ costs $B^{o(1)}d^{2/3}$ in absolute integral, also for the omitted tail of the leading continuum term. The error on the inner interval costs $B^{o(1)}\log d$. The leading real-line Fourier integrals give the displayed values. Thus one such polarization alone in (31) supplies at least $c d^{-3}$ per tangential site in the Gaussian comparison, with a fixed positive $c$. The concentration of the information at transverse wavelengths of the order of the width is the reason to retain this annulus.

### A score test without a Gaussian law

Suppose now that a smooth strictly positive joint density on a finite array has a volume-preserving variation that rotates the second list of measured colors by the same adjoint matrix, leaving the first fixed. Write $S_X$ for the corresponding derivative of log density at zero. For any deterministic real weights $b_i$ take the scalar

$$
          D=\sum_i b_i\langle L_i,[X,R'_i]\rangle .
$$

If the paired second moments are color isotropic, $E L_i^a R_i^{\prime b}=c_i\delta^{ab}$, integration by parts gives

$$
 E[D S_X]=6|X|^2\sum_i b_i c_i,\qquad
 E S_X^2\ \ge\
       \frac{36 |X|^4|\sum_i b_i c_i|^2}{\operatorname{Var} D}. \tag{33}
$$

The ratio is used when the denominator is positive. For example, on $N$ modes with unit variances, mean paired covariance bounded below, and $\operatorname{Var} D\le C N|X|^2$ for unit weights, this gives information of order $N|X|^2$ from a second and a fourth moment. No independence of the modes is required. In the Gaussian canonical modes (31) is attained by choosing $b_i=\sigma_i/(1-\sigma_i^2)$.

For the actual slit, rotations of *raw* link colors without a frame give no such measured face comparison, since the free site gauges must be respected. The unresolved step is to realize the relative orientation and the two moments in compatible local frames of the stopped action and then control the angular form on the **conditional**, spatially varying slow modes of (30). Even a positive averaged Fisher coefficient does not establish a conditional Poincaré upper bound. In particular (32) cannot be used as a physical mass or as a substitute for the nonlinear two-copy estimate of [crossing screening §§2–4](../crossing-screening.md).

## 14. A relative rotation on the bare interacting array

One can implement (33) at a growing **native** width on the bare law, assuming the small-box comparison of [overlapping paths §7](overlapping-paths.md) through its equation (8). This does not yet address the inherited stopped density of (30). Write $b=\beta/3$, $d=\lfloor b^{1/200000}\rfloor$, and use a three-dimensional grid of $N=d^3$ centers on the first face, with tangential spacing $S d$ for a fixed sufficiently large integer $S$. Use two opposite flat faces $d$ steps apart in direction 1. Choose a real smooth nonzero $h$ of compact support on $\mathbb R^3$ with nonzero integral, supported within one grid cell. At each center $x_i$ use the weights $d^{-1}h((x-x_i)/d)$ on tangential $23$-plaquettes. Sum the scaled traceless skew parts $\sqrt b\,\Phi(P_{23})$, after parallel transport to a common root. On the first face use short coordinate paths in that face. On the second face first use those same paths on the first face and then the straight normal connector to the given plaquette. Thus both sums are in the same color frame. Clip each summed vector to the ball of a large fixed radius $M$ by radial projection, defining $L_i,R'_i$.

For every used tangential position $x$, let $U_x$ be the root path to the left endpoint and $V_x$ the normal connector. Vary only the first normal link of that connector by left multiplication with $U_x^{-1}\exp(tX)U_x$. This product flow preserves Haar volume since the $U_x$ are unchanged. It leaves both faces fixed and sends every right reading to $\operatorname{Ad}_{\exp(tX)}R'_i$. A common gauge change at the root makes the paired moments color isotropic. The integration by parts in (33) works on the true link law with the score of this flow. It also works if all other links are fixed first and the score is then averaged over their actual law. The moment comparison below is annealed.

### Second moments and the score test

In the infinite-lattice Gaussian curl comparison the same-position variance and the paired covariance of the uncut linear readings, per color, use respectively the symbols

$$
  w(p)=\frac{\lambda_2(p)+\lambda_3(p)}{2\sinh\omega(p)},
       \qquad w(p)e^{-d\omega(p)},\qquad
                   \lambda_\nu(p)=4\sin^2(p_\nu/2).
$$

Indeed the $23$-curl annihilates the longitudinal part of the one-form, and the normal integral is the same Green function as in (32). The filter multiplier is

$$
  H_d(p)=d^{-1}\sum_x h(x/d)e^{ip\cdot x},\qquad
  |H_d(p)|\le C_k d^2(1+d|p|)^{-k}
$$

by repeated finite differences. On rescaling $p=u/d$, $d^{-2}H_d(u/d)$ tends to the ordinary Fourier integral. Since $w(p)\le C|p|$, the paired covariance tends to the strictly positive integral of

$$
         |\widehat h(u)|^2\,\frac{u_2^2+u_3^2}{2|u|} e^{-|u|}
                    \frac{d^3u}{(2\pi)^3}.
$$

The variance has the same limit without the exponential. The covariance operator on the joint list has bounded norm independently of $N,d$. For a single face, sampling at spacing $Sd$ folds $|H_d|^2 w$ into the sum over reciprocal translates divided by $(Sd)^3$. Each term is bounded by $C_k(1+d|p|)^{1-2k}$ on its translated zone, summable uniformly for $k>3$. The two-face operator norm is at most twice the larger one-face bound by positivity.

Consequently, after taking $M$ sufficiently large, Gaussian tail bounds leave a strictly positive paired covariance for each clipped pair. With unit weights the scalar $D$ in (33) has Gaussian mean zero and variance $O_M(N|X|^2)$. Indeed radial clipping is a contraction, so the squared gradient in the uncut vector coordinates costs at most $C M^2 N|X|^2$. Apply Gaussian Poincaré with the covariance norm just established.

Here is the size check for using the private input. Put the entire graph, of diameter $O(d^2)$, near the center of **one** box of side of order $b^{1/100}$. Use the centered axial frame of that comparison and the product chart $\max |A_e|\le b^{0.08}$ for the scaled link logs. The box comparison there costs $O(b^{-0.22})$ in mean absolute variation plus superpolynomial tails, and the expected squares of individual conditional Gaussian curl means are $O(b^{-1/250})$ on acceptable boundaries. The loss of centered covariance relative to the infinite-lattice curl projector is a positive matrix with diagonal $O(b^{-18/1000})$ by the distance bound there. Thus for each weighted sum the mean error in norm is $O(d^2 b^{-1/500})$ by the absolute weight sum and Cauchy. Couple the centered Gaussian to the full one by adding the independent omitted covariance. The corresponding mean error is $O(d^2 b^{-9/1000})$. One may give the root frame an independent common Haar rotation throughout, preserving the actual law by gauge invariance.

On the chart the nonlinear error of a single scaled curvature in its transported frame is at most $C b^{-1/2} (1+d^2)b^{0.16}$ by multiplication of the four links and conjugation by a path of length $O(d^2)$. Multiply by $C d^2$ for the weighted sums. All three errors and the variation cost are $o(1/N)$ at the stated exponents. Since the variables are clipped, the pairwise errors for each summand of $E D^2$ are $o(|X|^2/N)$, uniformly on the list. The total error is $o(N|X|^2)$. This transfers the two moment bounds to the original law under the stated small-box estimates. By (33) one obtains

$$
           E S_X^2\ge c N |X|^2 .                                \tag{34}
$$

The same lower bound holds for the information of the measured clipped lists themselves, by projecting the score before Cauchy. The tangential volume used is of order $N d^3$. Thus the annular scale $d^{-3}$ in (32) can be witnessed by a local face statistic in this comparison. The normal transports occur in the test. They are not inferred from the tangential observations alone. This is still only a bound on a common angular motion in the **bare** law, conditional on the spatial localization analysis’s unreviewed small-box input. Extending it to the stopped marginal and to the relevant conditional quadratic form would require new estimates.

## 15. Two moments at the actual stop by a local Haar identity

There is a second way to obtain the angular statistic, using a tangential difference to avoid the unknown harmonic boundary field of a small box. Under the weak-region and relative-density hypotheses below, this method also works at the actual high stop. It uses no estimate of the full determinant or of the full-volume Lipschitz norm. It does not use (34).

Let $B=\widehat\beta_j$, $b=\beta_j/3\asymp B$, and first fix a sufficiently high stop $j$ in the usual ordered limits. Then increase $j$. Choose $0<\zeta\le1/20000$, $d=\lfloor B^\zeta\rfloor$, $R_*= \lfloor B^{1/100}\rfloor$, in native units of the stop. This choice of $d$ can be used as the strip width in §12, with an inessential fixed multiplier, since the total forward stencil radius in these units is $B^{o(1)}$. The powers of $B$ in (27)–(30) allow that change. The normal spacing of the tested faces may be enlarged by a fixed factor to put the measured face data outside the strip.

Keep the following strengthened history inputs.

* The positive actual marginal $p$ has [W §7.3, item 1, and (7.4)](https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=40). Its flat base precision on links in the metric of §13 is $b K$, $K=d_1^*\widetilde H d_1$, where $d_1$ denotes the lattice curl. The curvature metric has $\widetilde H(0)=I$ and its upper bound, inverse ellipticity bound and fixed path moments through order twenty cost at most $B^{o(1)}$. Use this notation for the symmetry average. The kernel is color scalar, and actual transports and selectors are included before expanding at the flat field.
* Use the direct clipped plaquette bound and the simultaneous local tests, the relative gas comparison for clean replacements and the path, regular and inherited loop estimates of [contact bounds's sparse note, inputs and relative bounds](contact-bounds.md). Equivalently, for the log derivative argument below it suffices to assume the following local version. In a $B^{20}$-neighborhood of this box the stopping-level plaquettes lie below a fixed small fraction of the marking and chart thresholds, with chord at most $B^{-1/2+o(1)}$, outside probability $O_P(B^{-P})$ for each fixed $P$. On the same probability tails a perturbation of one link in the box through distance at most $B^{-10}$ leaves the log of the full forced factor unchanged up to $O_P(B^{-P})$ for every fixed $P$. Only a local perturbation on an unchanged clean neighborhood is needed. The relative bound uses the sparse-animal event there. No assertion about a torus entirely free of flags is needed. These are assumptions on an inherited positive density, not consequences of the free symbol.
* Require the local weak-row bounds of [posterior screening §4](../posterior-screening.md) with the fixed derivative reserves on this history. Retained cubic and quartic rows have the indicated $B^{o(1)}$ path moments before multiplying by $\beta_j$, the actual loop coefficient moments cost $B^{o(1)}$, and the regular hits have size $B^{o(1)} g_{\rm ref}^{11/5}$ with each derivative costing at most the inverse threshold $B^{1/2+o(1)}$. Only the first two derivatives on a clean chart are used. The needed zeroth-order tail of the other terms is in one-link oscillation. The positive last noise gives the polynomial derivative bounds on the **total** log density.

These suffice uniformly in the finer cutoff and period on the admitted tails. In particular the statement below is conditional on the relative local estimate, which still needs independent verification.

### The test and its local inverse

Place the two arrays of §14 in a box of radius $R_*/10$ about the origin. Use $d$ as just specified, $N=d^3$, and replace the scalar filter there by its sixth finite difference over tangential translations through $d$ in direction 2. Thus for each array entry the filter $f$ is a $23$-cochain with $\|f\|_1\le C d^2$, supported within $C d$ of its own center. Its Fourier multiplier is $H_d(p)(1-e^{id p_2})^6$ up to phase and reversal. Increase the fixed spacing $S$ of the grid if needed. No clipping is used in this argument. Include one color basis vector in $f$ when testing a component.

Let $d_0$ be the site gradient, $P=K+d_0d_0^*$, and on the infinite lattice put

$$
      h_f=P^{-1}d_1^*f,\qquad K h_f=d_1^*f .                     \tag{35}
$$

Use the Fourier inverse away from zero. The gradient sector is orthogonal to the input of the inverse and the precision preserves this splitting. Write $h$ for the restriction of $h_f$ to the box of radius $R_*/2$, with zero outside. Then

$$
   \|h_f\|_1\le B^{o(1)} C d^3,\qquad
   \|h_f-h\|_1\le B^{o(1)} C d^8 R_*^{-5}.                        \tag{36}
$$

Indeed the symbol of $P^{-1}d_1^*$ has derivative bounds $B^{o(1)} C_k|k'|^{-1-k}$ for derivatives of order $k\le 12$ at momentum $k'\ne0$. These follow by differentiating the inverse, using $P\ge B^{-o(1)}|\widehat d_0|^2 I$, the two first-order factors of $K$, and the fixed path moments. On a smooth dyadic shell of radius $\tau$, Fourier inversion and integration by parts twelve times give a kernel bounded by $C B^{o(1)}\tau^3(1+\tau|x|)^{-12}$. Taking six unit differences supplies another $\tau^6$ by the symbol estimates. Summing over shells gives decay $(1+|x|)^{-3}$ and $(1+|x|)^{-9}$ respectively. Outside $C'd$ of the filter center, express the sixth $d$-step difference as a sum of $d^6$ translated sixth unit differences. This costs $C B^{o(1)}d^8(1+|x|)^{-9}$ relative to that center. Inside $C'd$ use the undifferenced kernel and the absolute filter sum. Summation in four dimensions gives (36). This cancellation permits a local score comparison even in the presence of a smooth background field in the box.

### A transported variation

Choose root paths to each site of the box of radius $2R_*$. For the readings use paths along the first face and straight normal continuations as in §14. Extend to the rest of the box by the same rule, using coordinate paths of length $O(R_*)$. Write $G_x$ for the path to site $x$, $\bar U_e=G_x U_e G_{x+\hat\nu}^{-1}$, and $A_e=\sqrt b\log\bar U_e$ on the good neighborhood. The logarithm is small there. Each loop defining $\bar U_e$ uses at most $C R_*^2$ plaquette slides, giving

$$
                  \max_e |A_e|\le B^{o(1)} C R_*^2 .
$$

Write $F_f$ for the actual scalar filtered reading of $\sqrt b\,\Phi(P_{23})$ in the root frame. On the good event,

$$
 F_f=\langle d_1^*f,A\rangle
                +O(B^{-1/2+o(1)}d^2 R_*^4),
 \qquad |F_f|\le B^{o(1)} C d^2 .                               \tag{37}
$$

The second bound uses the raw plaquette size, before estimating any tree logs. Outside the event the elementary bound is $C\sqrt b d^2$.

Let $\mathcal D_h$ move raw link $e$ from $x$ by left velocity $b^{-1/2}\operatorname{Ad}_{G_x^{-1}}h_e$. This is a smooth vector field on the actual product group, using the paths at the original configuration. Its Haar divergence is bounded in absolute value by $C b^{-1/2} R_*\|h\|_1$, by differentiating the coefficients. For a second filter $f'$ from these arrays,

$$
 \mathcal D_h F_{f'}=\langle d_1^* f',h\rangle+
               O(B^{-1/2+o(1)}d^2 R_*^2\|h\|_1) .                \tag{38}
$$

For the four varied letters in each plaquette, use the fixed frame at the current configuration. The error in the transported linear curl is bounded by the maximum chord of a framed link times the sum of the variations. The variation of the path to the plaquette itself acts by a commutator on its skew part and is bounded by its small raw chord and the sum of path velocities. The paths can be taken simple. This proves (38), with a deterministic polynomial bound on all fields.

At an individual link of the support of $h$ use the total log density. In the fixed frame the scaled first derivative of $-\log p$, with left velocities divided by $\sqrt b$, equals

$$
           (K A)_e+O(B^{-1/2+o(1)} R_*^4)                       \tag{39}
$$

on the good event, extending $A$ by zero beyond its defining box. Here is the local justification. In the variation of the log density discard terms of dependence diameter beyond $R_*/4$ by the path and cover reserves in one-link oscillation. The discarded cost is smaller than every inverse power of $B$, including remote selector reads, since the reciprocal decay lengths and logarithmic selector widths are subpower in $B$. The relative forced estimate gives the same conclusion for the rest of the normalized ratio. On the retained stencils the masks are unchanged with slack, and the base rows are unclipped. For these retained rows the scaled Taylor remainder after the linear term in the first derivative of the base action is bounded by the fixed path moments times $\sqrt b\max|\log\bar U|^2$. The two curvature factors vanish at the flat field. Their first jets give precisely $K$ by the flat factorization in W §7.3. The cubic and quartic rows have zero quadratic term and satisfy the same remainder estimate. The loop term has the lower coefficient scale of the hypotheses, and the regular term costs at most $B^{-1/2+o(1)} t^{-1}g_{\rm ref}^{11/5}$ for $t$ the native threshold. All fit (39). Only the retained analytic rows are differentiated. To pass from one-link oscillation errors to the derivative of the full density use a difference step $B^{-C_*}$ with $C_*$ large and fixed, bounding the second derivatives of the total log and the retained formulas by the indicated polynomials. Integrating a path in any one coordinate does not require the other coordinates to remain away from all distant selector discontinuities. The comparison is of the smooth density with local formulas. Gauge invariance permits the fixed frame for the calculation of the directional derivative at its starting point.

It follows from (35)–(39), using the absolute row bound on $K$, that

$$
 \left|\mathcal D_h(-\log p)-F_f\right|
       \le C B^{o(1)}\left[
             d^8 R_*^{-3}+B^{-1/2}(d^3+d^2)R_*^4\right].           \tag{40}
$$

In fact the truncation in (36) is paired against $K A$, bounded by $C B^{o(1)} R_*^2$ by the chosen extension. Every retained field, score and divergence has a deterministic polynomial bound, so the exceptional event contributes less than any fixed inverse power in the finite moments below.

### Consequence for the measured covariance

For a product $G$ of at most three of the $F_{f'}$ use

$$
       E[G\mathcal D_h(-\log p)]
            = E[\mathcal D_h G]+ E[G\operatorname{div}\mathcal D_h].
$$

Equations (36)–(40) therefore give

$$
 E[F_f G]=
  \sum_{\text{slots }r}
       \langle d_1^* f_r,P^{-1}d_1^* f\rangle
          E\!\prod_{l\ne r}F_{f_l} + O(B^{-1/50}).                \tag{41}
$$

The biggest truncation cost allowed in this display is $C B^{o(1)} d^{14}R_*^{-3}$. Replacing $h$ by $h_f$ in the pairings of (38) costs no more by (36). The number of factors is fixed and no sum over the tangential volume enters (41).

It remains to check the Gaussian covariance in (41) at the scale of these filters. For $p$ tangential and $q$ normal, the $23$ entry of $d_1P^{-1}d_1^*$ differs from its free Wilson value by at most

$$
                   C B^{o(1)}\frac{|p|^2}{\sqrt{|p|^2+q^2}} .
$$

Indeed $P$ differs from the scalar lattice Laplacian times identity by at most $C B^{o(1)}|(p,q)|^3$, since $\widetilde H(0)=I$. Take the inverse difference, use the lower ellipticity bound and note that the $23$-curl row costs $C|p|$ at either end. After the normal integration with any phase, the error is at most $C B^{o(1)} |p|^2(1+|\log |p||)$ at small $p$, with the evident bounded-log convention elsewhere. Multiplication by the squared filter in §14 including the sixth difference and integration therefore costs $O(B^{o(1)}(1+\log d)/d)=o(1)$. The same error bound holds for the norm of the matrix on the array, by folding as in §14. Indeed after division by $(Sd)^3$ the terms are bounded by $C_k B^{o(1)}d^{-1}(1+\log d)(1+d|p|)^{3-2k}$, and a sufficiently large fixed $k$ makes that sum uniform. Thus the comparison covariance has bounded norm and the same-center paired covariance has a strictly positive limit given by §14 with the additional factor $|1-e^{iu_2}|^{12}$ in the integral.

In particular (41) gives the second and fourth moments of these linear observations to $O(B^{-1/50})$ per entry against the Gaussian law with that covariance. In the Gaussian law the variance of the unclipped commutator sum $D$ in (33) is $O(N |X|^2)$, by the covariance norm and Gaussian Poincaré, since the expected squared norm of its linear gradient is $O(N |X|^2)$. The fourth moment errors cost at most $C N^2 B^{-1/50}|X|^2=o(N |X|^2)$. The color rotations and the exact Haar identity (33) therefore yield on the **interacting stopped law**, with the stated inputs,

$$
                 E S_X^2\ge c N |X|^2 .                           \tag{42}
$$

As in (34) the same lower bound applies to information in the measured list. The use of a difference in the tangential coordinate eliminates a possible slowly varying background without an equipartition theorem for this marginal. A fixed number of unsmeared raw plaquettes could miss the $d^{-3}$ information scale per tangential volume.

This remains a test of a prescribed rotation, using measured normal transports. The derivative of the slit projection in (29) can follow the conditional sample, vary along the strip and exploit nonquadratic regions. A lower bound on the mean score for **one** uniform rotation is not a lower spectral bound on the conditional form. In particular (42) alone does not contradict (30).

## 16. Estimating the relative adjoint orientation from the two faces alone

The score calculation can be turned into a local observation that does **not** use the normal transports. It gives a preliminary tube for a pair of stopped histories with the same tangential data, extending the regression idea of [crossing screening §2](../crossing-screening.md) to a strip of growing native width. The high-level hypotheses of §15 are retained with larger fixed derivative and path reserves for the inverse kernel. In particular use the symbol bounds through order eighty. All powers below are in stopped native units. The estimates are uniform on the physical tails at each sufficiently high fixed stop.

Let $d=\lfloor B^\zeta\rfloor$ with $0<\zeta\le1/20000$. Use

$$
         n_0=\lfloor B^{1/5}\rfloor,\quad N=n_0^3,\quad
         l=C S d n_0,\qquad R_*=\lfloor B^{1/100}\rfloor .
$$

Thus $l=O(B^{1/5+\zeta})$. Take $N$ centers on the first face in a cube of side $l$, at spacing $S d$. The origin $o$ is a prescribed point on that face in the cube. For each $i$ use the same tangential filter as in §15 with **sixty-four** differences at spacing $d$ instead of six. Choose $S$ fixed and sufficiently large. Constants can depend on this fixed choice. Let $P_i^L,P_i^R$ be coordinate paths on the two faces from the origins to the corresponding $i$-th centers, using identical paths on the cover. Transport each of the filtered plaquettes to its own center by coordinate paths of length $O(d)$ and then to the respective origin by $P_i^L,P_i^R$. Call the resulting two observed color vectors $L_i,R_i$. All rotations now refer to the real eight-dimensional adjoint representation.

Write $V_x$ for the unobserved straight normal transporter from the first to the second face at $x$. For the proof only put

$$
       U_i=P_i^L V_{x_i}(P_i^R)^{-1},\qquad R'_i=\operatorname{Ad}_{U_i} R_i .
$$

Thus $R'_i$ uses the left root path, a **single** normal connector at the center and the short tangential paths on the right. The estimator will use just

$$
                   M=N^{-1}\sum_i L_i R_i^{\mathsf T}.
$$

It is equivariant under independent changes at the two roots. We claim that for every fixed $P_0>0$, on sufficiently high tails,

$$
   \Pr\big(\|M-c_B\operatorname{Ad}_{V_o}\|>B^{-0.29}\big)
                 \le C_{P_0} B^{-P_0},\qquad \liminf c_B>0 .      \tag{43}
$$

Here $c_B$ is the same-center cross covariance per color in the infinite-lattice Gaussian comparison of §15 with the revised filter. Its limit is positive because the extra factor $|1-e^{iu_2}|^{128}$ does not kill the full spectral region of positive measure. The norm on matrices may be Frobenius throughout.

### Score identities with a local frame for each center

Use the good neighborhood of §15 around each center, with the whole array inside the admitted larger clean region. Polynomially many sites and stencils do not alter the stated superpolynomial probability. At center $i$, choose the gauge for (39) on a box of radius $2R_*$ about that center only. Each root path consists of the common $P_i^L$ followed by a local path. For points on the second face use the route through $V_{x_i}$. The common prefix cancels in each local framed link. The local bounds in (37)–(40) therefore still use $R_*$, even though $l>R_*$. Each path can be chosen to use each bond at most a fixed number of times. In particular for the divergence of a vector field it suffices to differentiate its coefficient at each link **in that link**, costing $C b^{-1/2}\|h\|_1$ even if the global prefix is long.

For each color component $a$ of each first-face filter denote the transported vector field of (35)–(40) by $\mathcal D_{ia}$. Use the same construction at a second-face component when bounding its own moments. Estimate (36) now has $d^{66} R_*^{-63}$ instead of $d^8R_*^{-5}$, by the same dyadic argument with at least seventy-two integrations by parts. The error in (40) is at most $B^{-0.4}$ on the good neighborhood, including the divergence, since

$$
           d^{66} R_*^{-61} + B^{-1/2} (d^3+d^2)R_*^4
                      \le B^{-0.45+o(1)} .
$$

Thus for each fixed-degree polynomial $G$ in the readings with at most polynomial total coefficient cost, and any $P_0$,

$$
 \left| E[L_i^a G]-E[\mathcal D_{ia}G]\right|
          \le C B^{-0.4} E |G| + C_{G,P_0}B^{-P_0}.              \tag{44}
$$

The last constant is uniform for a fixed degree and fixed polynomial cost bound. On the exceptional fields all involved quantities have at most fixed polynomial growth, and their probability can be taken smaller than any prescribed inverse power. The same relation holds on the right. For any one scalar component $Y$ the corresponding derivative is bounded by an absolute constant on the good neighborhood, by (38) and the bounded comparison variance. Apply (44) to $Y^{2k-1}$ and use Hölder. This gives

$$
                 \sup_{i,a} E(|L_i^a|^{2k}+|R_i^{\prime a}|^{2k})
                             \le C_k
$$

for every fixed integer $k$. Orthogonal rotations give the same estimate for the norm of $R_i$.

For the derivative of another component $Y_j$ under $\mathcal D_{ia}$ there are two sorts of terms. The following bounds hold on the same good neighborhood for any one pair of color labels and either choice of face for $Y$.

1. Varying the four plaquette letters with the transport paths fixed gives a matrix of bounded operator norm in $i,j$. To see this compare with the infinite Gaussian covariance matrix, bounded as in §15. The direct variation is zero outside distance $2R_*$. There the omitted comparison matrix has row and column sums $o(1)$. Indeed the inverse in (35), after the sixty-four differences of the first filter, has norm $O(B^{o(1)}d^{66}|x|^{-67})$ outside $C'd$. Pairing it against the second curl costs at most a further $C d^2$, and summation over the three-dimensional lattice beyond $R_*$ gives the claim. At closer positions the frame of the second reading can differ from that used in (38). The two transports from the common root to a plaquette differ by a loop of length $O(l)$ in the clean cube. Coordinate slides bound its chord by $B^{-1/2+o(1)}C l^2$. Thus the additional error per entry is at most $C B^{-1/2+o(1)} l^2 d^5$ by (36) and the filter sum. Together with the ordinary local Taylor and truncation errors this has row and column sums $o(1)$, since there are at most $C R_*^3$ close centers in either sum. At the matching center the paths agree by construction. The direct error there is at most $C B^{-0.4}$.
2. Varying the paths to the measured plaquettes contributes at most $C B^{-1/2+o(1)}d^5$ per entry by the commutator estimate in (38) and bounded path multiplicity. For each fixed $j$ at most $C(1+l) R_*^3$ center indices $i$ can contribute. Indeed the paths all lie on one root path of length $O(l)$ with an $O(d)$ enlargement around the center and its normal segment. An index $i$ contributes only if its $R_*$ box meets this set. This controls the total absolute sum without asserting uniform sparsity in the reverse order of indices.

In particular $\mathcal D_{ia}R_i^{\prime b'}=c_B\delta_{ab'}+O(B^{-0.4})$. For

$$
 Z_{ab'}=N^{-1}\sum_j L_j^a R_j^{\prime b'}-c_B\delta_{ab'},\qquad
 T=1+N^{-1}\sum_j (|L_j|^2+|R'_j|^2)
$$

we have on the good neighborhood

$$
    \left|N^{-1}\sum_i R_i^{\prime b'}\mathcal D_{ia}Z_{ab'}\right|
                           \le C T/N .                           \tag{45}
$$

Indeed the direct part is a quadratic form in the two lists divided by $N^2$, using the first bound. In the path part both undifferentiated readings cost at most $C B^{o(1)} d^2$ by (37). The price is at most $C N^{-1}B^{-1/2+o(1)}d^9(1+l)R_*^3=o(1/N)$ by the second bound.

### Concentration and removal of the hidden transports

Put $Z_*=Z_{ab'}$, $x=(E|Z_*|^{2k})^{1/(2k)}$. Use (44) with $G=R_i^{\prime b'}Z_*^{2k-1}$, average over $i$, and subtract the matching covariance. In the first derivative term use the matching-center estimate. In the other use (45), with exceptional events charged by the stated polynomial bounds. Since every fixed moment of $T$ is bounded by the preceding one-component proof and Jensen, Hölder gives

$$
           x^{2k}\le C_k B^{-0.4}x^{2k-1}
                     + C_k N^{-1}x^{2k-2}+C_{k,P_0}B^{-P_0}.
$$

Taking $P_0$ sufficiently large at each $k$ yields $x\le C_k N^{-1/2}$. The important point is that the local error multiplies the preceding moment rather than entering as a fixed absolute error for a high moment.

For each center the rectangle between the two matching coordinate paths uses at most $C l d$ plaquette slides. Hence $\|\operatorname{Ad}_{U_i}-\operatorname{Ad}_{V_o}\|\le C B^{-1/2+o(1)}ld$ on the good neighborhood. Consequently

$$
   \left\|M\,\operatorname{Ad}_{V_o}^{\mathsf T}
            -N^{-1}\sum_i L_i(R'_i)^{\mathsf T}\right\|
             \le C B^{-1/2+o(1)}ld\,T .
$$

This costs at most $B^{-3/10+2\zeta+o(1)}$ in each fixed moment norm. The bound just proved for the centered matrix and Markov's inequality at arbitrarily high fixed moments prove (43).

For example take a nearest adjoint rotation to $M/c_B$. For any two stopped histories with the same two measured faces and the original single-history marginals, (43) and the triangle inequality imply that the two normal transports at $o$ differ by a center element times a matrix at distance $O(B^{-0.29})$ from identity, except with probability smaller than any inverse power of $B$. The passage from the adjoint matrix to this group distance follows from local invertibility on $SU(3)/Z_3$ and compactness. This argument uses no uniformity at a prescribed pair of faces. It applies as well to conditional replicas given additional exterior observations when their averaged marginals are the actual stopped ones. The same center works over any connected polynomial-size tangential region on which all the point tests and intervening plaquette bounds hold. In fact along a nearest neighbor the two relative transports are related by conjugation by the common tangential link up to $C B^{-1/2+o(1)}d$ from the two normal stacks, so their two nearest centers coincide.

The result is a statement on prescribed polynomial-size windows of the **actual stopped field** under the local hypotheses of §15. It gives a preliminary angular tube even at positions on a larger compact list, provided the two face patches used in that regression are available. It does not justify a union over all sites of a fixed physical region as $j$ increases. The next steps are a simultaneous sparse failure estimate for many separated windows and a conditional quadratic-form estimate for the normal and interior tangential fluctuations in a good tube. The global center must be handled separately. No bound on a physical spectral edge has been obtained.

## 17. Many separated orientation tests

This section strengthens (43) in the form needed for a spatial exchange argument. A large dense animal can make tests fail at many nearby origins. It must be charged by its own witness and diameter. The estimate below separates that event from ordinary failures. In addition to the assumptions of §15 use the simultaneous small-cell estimate of [conditional screening (6)](../conditional-screening.md) for all fixed multiples of the marking scale used below, and the rooted sparse-event form of the relative ratio estimate in [contact bounds's sparse note](contact-bounds.md). In particular the ratio bound must hold on the stated local clean and rooted sparse events, up to null sets. An unspecified bound on a one-patch exceptional probability would not suffice.

Write $b_c=\lceil B^{12}\rceil$ for the side scale of large cells, $W_*=\lceil B^{20}\rceil$, and $\ell_c=\lceil C/\sqrt t\rceil=B^{1/4+o(1)}$ for the small cells. These auxiliary cell tilings may have widths up to twice their indicated sides. Call a root surrounded by a dense animal if for a large cell meeting the root's core a connected set of $k\ge k_*= \lfloor W_* /(C_* b_c)\rfloor$ large cells containing that cell meets more than $k/4$ marked small cells. Adjust $C_*$ upward for the root and collar choices of the relative estimate. The core is a cube of radius $10l$ about the origin of the orientation test, with $l$ as in §16. It contains every vector field support, link of the two test arrays and root path used in their construction, for a sufficiently large choice of its fixed constant.

Consider any prescribed list of $m_0$ roots separated by at least $B^{21}$ in native distance, and write $D_i$ for the dense event and $E_i$ for failure of (43) at the $i$-th root. We can include in $E_i$ a raw weak-chart failure anywhere in the $2W_*$ neighborhood. For every fixed $P_0$ the following estimate then holds for sufficiently high stops:

$$
      \Pr\!\left(\bigcap_{i=1}^{m_0} (E_i\cap D_i^c)\right)
                          \le B^{-P_0 m_0}.                      \tag{46}
$$

Uniformity includes $m_0$ growing with the volume. There is also the disjoint-witness variant below.

### Keeping all other tests in the integration by parts

Define $\mathcal S$ by requiring the complements of the $D_i$ after **ignoring** every small cell incident to any of the cores when counting marks. This event is exterior to every core. It includes the event that no tested root is surrounded by a dense animal. No deletion of actual plaquette terms is made. Each core and its incident links meet only a bounded number of small cells, since $l=o(\ell_c)$. A connected animal of $k$ large cells meets at most $C(1+k b_c/B^{21})$ such cores, by traversing a spanning tree and splitting the walk into pieces shorter than the separation. Thus on $\mathcal S$, **every** completion inside the cores has at most $k/2$ marks on each tested animal for $k\ge k_*$, on increasing the stop. This is the reason distant cores can be treated as free even after a comparison has discarded their own local tests.

Take a smooth cutoff $0\le\chi_i\le1$ equal to one on the strict local weak event in the $2W_*$ neighborhood, supported on a slightly relaxed version still strictly inside the clean chart with all required small cells unmarked in the $W_*$ neighborhood. One can use the product of smooth functions of squared plaquette chords divided by the squared threshold. The two thresholds are fixed small fractions of the marking threshold, with the smaller one used for the simultaneous estimate. All first derivatives cost fixed powers of $B$. Let $B_i^*$ denote failure of the strict local event. Outside it the cutoff is one and its derivatives vanish. At every field on $\mathcal S$ in the support of $\chi_i$, the derivative argument of §15 applies at the $i$-th test under the same rooted hypotheses. The relaxed clean support supplies the local slack, while the possible extra markings in all other cores are covered by the preceding deterministic count.

For every bounded nonnegative multiplier $H_0$ measurable off the $i$-th core and vanishing outside $\mathcal S$, and every fixed $P$, we have

$$
            E[H_0 1_{E_i}]
                \le B^{-P} E H_0+B^{C_P} E[H_0 1_{B_i^*}] .       \tag{47}
$$

To prove this perform the integrations by parts of §16 with weight $H_0\chi_i$. No derivative of $H_0$ is taken, which is justified by Fubini in the core variables. The only new terms differentiate the smooth cutoff. At every chosen finite order they cost $B^{C_k} E[H_0 1_{B_i^*}]$ by the deterministic polynomial bounds. For detail normalize $H_0$ to have expectation one when nonzero. If $E[H_0 1_{B_i^*}]$ exceeds $B^{-M_0}$, choose $C_P\ge M_0$ and the desired bound is trivial. Otherwise choose $M_0$ sufficiently large in advance for the moment order and powers used in (44)–(45). The weight then has $E[H_0\chi_i]\ge1-B^{-M_0}$, and all exceptional terms in those moment inequalities satisfy their required small errors after normalization. The proof of (43) gives a power stronger than $P$ on this weighted law by increasing the fixed moment order first. The removed part costs $E[H_0 1_{B_i^*}]$. This proves (47) without any conditional independence claim about the original fields in different boxes.

Use $H_0$ equal to $1_{\mathcal S}$ times indicators of the other local tests or their $B_i^*$ replacements. Iterate (47). For $r$ distinct specified neighborhoods the simultaneous marking bound with the smaller threshold gives

$$
                \Pr(\text{all }r\text{ strict failures})
                         \le [B^C e^{-c\varpi^{\,2-o(1)}}]^r
$$

with $\varpi=\exp((\log\log B)^2)$. The possible witness locations per neighborhood cost only a fixed power of $B$. Hence the total is bounded by

$$
          (B^{-P}+B^{C_P+C}e^{-c\varpi^{\,2-o(1)}})^{m_0}.
$$

Take $P>P_0$ to obtain (46).

### Large witnesses

A specified dense animal of size $k$ can be charged by at least $k/4$ marked small cells. There are at most $C^k$ connected shapes through one specified large cell and at most $(C b_c^4)^{Ck}$ choices of the required small cells. Thus for any prescribed collection of additional such tests with sizes $k_r\ge k_*$, whose possible witnesses are confined to pairwise disjoint balls disjoint also from the $2W_*$ neighborhoods in (46), the same estimate with their simultaneous occurrence on the left has the extra factor

$$
                            \exp(-c\sum_r k_r).
$$

In fact include their indicators in $H_0$ at every step. The final marking estimate uses one combined disjoint witness list, with the smaller of the two thresholds, absorbing the counts above. Sites or radii may be summed with their counting costs. A dense animal is contained in a ball of radius $C k b_c$ about its root in native units. For specified balls in a tiling one may require an animal with that range of sizes and sum over its start within a prescribed polynomial-size tile. These are precisely the separated charges relevant to the construction of [posterior screening §3](../posterior-screening.md). One must not replace disjointness of the large witness balls by disjointness of the root tiles alone.

For a pair of conditional replicas the estimates apply to each marginal before Cauchy–Schwarz. For instance, for separated ordinary tests on which neither line has dense witnesses, a failure of agreement up to the center on each patch requires at least one of the two single-line failures there. Split by the assignment of failing lines and use the square root of the product of the two marginal bounds. This loses a factor of two in the power and a factor two per test, which can be absorbed at the initial choice of $P$. The corresponding joint variant can charge separated dense witnesses on either line with the same square-root loss.

These estimates concern probabilities of failures. Conditioning on the success indicators before proving convexity on a whole exchange domain would require a new argument. In particular a pointwise small gradient covariance on the actual pair does not by itself control a conditional inverse on fields interpolating between the pair.

## 18. The longitudinal cancellation in the small-angle form

The following calculation isolates the signed terms that a conditional angular proof would have to retain. It works at quadratic order in the small bank fields and angular gradients. It does not impose a new action on the stopped measure.

In a finite axial chart let $M\ge0$ be the color-independent Gaussian **bank precision after eliminating the open interior tangential links**. The coupling $b$ is outside the form. Thus if $K_{II}>0$ on the interior tree slice, this matrix in the bank coordinates is $K_{EE}-K_{EI}K_{II}^{-1}K_{IE}$. Work in its seminorm quotient, writing $\langle\cdot,\cdot\rangle_M$ and $\|\cdot\|_M$. A joint infinitesimal gauge gradient on the two banks represents zero, by extending the site variation through the interior. Let $G$ be the gradient acting on the right bank alone, with sign chosen as initial minus terminal site value. The left gradient is its negative in the quotient. Write $\mathcal P$ for the $M$-orthogonal projection onto $\operatorname{ran}G$, removing constant angles if necessary. Write $L,R$ for the separate embedded left and right bank potentials in the local frame. Both $\mathcal P$ and the precision commute with **constant** color brackets.

Use a right-bank change by the group field $e^x$ acting on framed links. In the following jet calculation count $L,R,Gx$ as small of first order, with $x=0$ in undifferentiated coefficients after taking the two variations. Give the angular test a constant value $v$ in color brackets, write $J=\operatorname{ad}_v$, and retain its first difference $D$ as a separate slot of first order, $D\in\operatorname{ran}G$. This is the frozen common-value calculation on one block. It is not a substitution of $D\ne0$ for the gradient of an actual constant vector.

Put $Y=Gx$. The changed right-bank field in its linear part in $R,Y$ is

$$
  \operatorname{Ad}_{e^x}R+
         \int_0^1\operatorname{Ad}_{e^{s x}}Y\,ds .
$$

This follows by differentiating $e^{x_i} e^R e^{-x_j}$ at $R=x_i-x_j=0$, with $x=x_i$. Differentiating twice along the two slots $(v,D)$ gives the leading jets

$$
 B'=D+J(R+Y/2),\qquad B''=J D+J^2(R+Y/3).
$$

Thus the degree-two part of the second variation of the bank energy divided by $b$ is

$$
 \begin{split}
 \mathcal Q&=\|B'\|_M^2+\langle L+R+Y,B''\rangle_M\\
   &=\|D\|_M^2+\langle D,J(R-L)\rangle_M
      -\langle JL,JR\rangle_M
      -\tfrac13\langle J(L+R),JY\rangle_M
      -\tfrac1{12}\|JY\|_M^2 .
 \end{split}                                                     \tag{48}
$$

In particular the terms linear in $D$ and in $Y$ cancel each other in their mixed coefficient. The curvature costs are signed.

Set $U=\mathcal P(L+R)$, $L_\perp=(1-\mathcal P)L$, $R_\perp=(1-\mathcal P)R$. Completing the square gives an exact identity for this jet:

$$
 \boxed{
 \mathcal Q=
 \|D+\tfrac12 J\mathcal P(R-L)\|_M^2
 -\langle J L_\perp,J R_\perp\rangle_M
 -\tfrac1{12}\langle J(Y+U),J(Y+3U)\rangle_M .}                  \tag{49}
$$

Indeed the longitudinal part of the mixed bank term together with the subtracted quarter square equals $-\|JU\|_M^2/4$. Dropping this term or using $Y$ alone in the final factor changes the order-one answer.

For the conditional Gaussian in the angle with precision $b G^*M G$ and shift $U=G u$, the mean of $x$ on the quotient is $-u$. Integrate by parts with $J^*J(x+3u)$. One obtains

$$
 b E\langle J(Y+U),J(Y+3U)\rangle_M
                =6\,r_G\,|v|^2,                                 \tag{50}
$$

where $r_G$ is the rank of the spatial gradient in the quotient per color. The potentially large shift of the observed banks drops out, since the first factor is centered. In exponential coordinates the single-copy Haar logarithm has quadratic term $-\operatorname{Tr}(\operatorname{ad}_x^*\operatorname{ad}_x)/24=-|x|^2/4$ per site. The Hessian of its negative therefore supplies $+|v|^2/2$ per site. The negative term of (49) multiplied by $b$ and averaged in (50) costs exactly $|v|^2/2$ per independent angular coordinate per color count $r_G$. The rank convention means one contribution per site when the angular field has no residual constant in the domain, and one fewer if the constant is removed. This comparison concerns the leading jets only.

The remaining bank term of (49) has a direct statistical meaning. After eliminating $G$ the effective form of the two transverse bank variables is $\|L_\perp+R_\perp\|_M^2/2$. The second derivative of that form under a constant rotation of the right bank is $-\langle JL_\perp,JR_\perp\rangle_M$. In its normalized joint Gaussian the mean after multiplying by $b$ is precisely (31). In particular the correct positive scale to seek in that part is $d^{-3}$ per tangential site for a strip of $d$ steps.

For an interacting proof one still needs uniform control in several places. Eliminating tangential variables in the curvature of an actual conditional density introduces a score variance, and its comparison with the Schur term above is a bound to prove. The spatial variation of $v$ and the localization of $\mathcal P$ produce errors. A truncated angular tube has a boundary term in (50), with no automatic good sign for $J^*J(x+3u)$. An estimate against the conditional slow vectors also needs control of the transverse bank pairing on typical blocks. Testing a constant rotation after integrating over the unmodified field, as in (42), addresses only its mean magnitude. These distinctions keep (49)–(50) separate from the missing conditional inequality in §12.

## 19. Handling a tube boundary in the shifted integration by parts

There is a way to control the boundary sign in (50) while allowing a tube for **differences** much narrower than the tube for the angles themselves. It uses convex penalties on the angular differences, whose own Hessian is retained in the comparison. The following finite-dimensional statement is useful independently of the still missing application to the full stopped strip.

Let $x_i\in\mathfrak{su}(3)$ on a finite graph, $|x_i|<\rho$ with $0<\rho<1$. Use fixed orthogonal adjoint transports $C_e$ and

$$
            D_e x=x_i-C_e x_j,\quad e=(i,j).
$$

Fixed values at a pinned neighbor are allowed, with the variation and the integration by parts field there set to zero. Write $A_i=\operatorname{ad}_{v_i}^*\operatorname{ad}_{v_i}$ for a differentiable one-form $v$ regarded as a vector by the Euclidean metric. Let $u_i$ be independent of $x$, $\max |u_i|\le \eta\rho$. Suppose $\max|D_e u|\le \eta h$, with $h>0$ the difference cutoff. For edges to a pin take the affine boundary datum satisfying $x_j+3u_j=0$ in the following lemma, or restrict the penalty below to free-free edges. This qualification avoids inserting untested terms on an exterior boundary.

Use a probability density proportional to

$$
      \exp[-V(x)-P(x)],\qquad
      P(x)=\sum_e \phi_e(|D_e x|^2/2),
$$

with smooth convex nondecreasing $\phi_e$ constant up to $h^2/2$. The functions may tend to positive infinity at an outer difference radius $2h$, with their exponential weights and first derivatives tending to zero there. Take the needed integrations first for bounded smooth fields and penalties with convergent integrals. Powers of a positive inverse distance in the exponent near the outer radius satisfy this condition. The ordinary angle balls can have Neumann boundary. The argument is local in the other variables, which may be integrated afterwards.

Take $C_*\eta\le\theta\le1$ for a sufficiently large dimensional constant and put

$$
           w_i=(A_i+\theta |v_i|^2 I)(x_i+3u_i).
$$

On each angle boundary $\langle x_i,w_i\rangle\ge(\theta-C\eta)\rho^2|v_i|^2\ge0$. On an edge with $q_e=\phi'_e(|D_e x|^2/2)>0$, orient the edge toward the site with the smaller $|v|$, changing frames if necessary. With $A_i'=A_i+\theta|v_i|^2I$, we have

$$
        D_e w=A_i'(D_e x+3D_e u)
                  +(A_i'-C_e A_j'C_e^{-1})C_e(x_j+3u_j).
$$

The operator norm of the matrix difference is at most $C |v_i|\,|D_e v|$, by equivariance and bilinearity. Since $|D_e x|\ge h$, this gives

$$
 \langle D_e x,D_e w\rangle
   \ge (\theta-C\eta)|v_i|^2 |D_e x|^2
             -C \rho |v_i|\,|D_e x|\,|D_e v|
   \ge - C \rho^2\theta^{-1}|D_e v|^2 .
$$

On a pin with $x_j+3u_j=0$ the last term of the identity is absent. The positive penalty curvature satisfies $P''[v,v]\ge\sum q_e|D_e v|^2$. Thus the integration by parts of §18 now gives the one-sided estimate

$$
 \begin{split}
 E\langle \nabla V,w\rangle\ \le\
       &(6+8\theta)E\|v\|^2+
             C\rho E[\|v\|\|\nabla v\|]\\
       &+C\rho^2\theta^{-1} E P''[v,v].
 \end{split}                                                     \tag{51}
$$

Indeed the derivative on the explicit $x_i$ gives the displayed trace, the derivative of $A_i'$ the middle error, and the outward boundary term is subtracted. One can first remove an arbitrarily thin layer at the singular outer difference radius and pass to the integral using its vanishing weight. Equivalently differentiate the extended weight which is zero beyond that radius.

### Removing the extra scalar test

For the auxiliary quadratic case $V=b\langle Dz,\mathcal M Dz\rangle/2$, $z=x+u$, take a bounded-degree graph with no pins and $a I\le \mathcal M\le A I$ in the edge metric, $a>0$. For each pair $e,f$, fix a path of length $r_{ef}$ connecting the two chosen initial vertices. Use a constant $K_0$ bounding the absolute block row sums of $\mathcal M$ and

$$
           \sup_g\sum_{e,f:\,g\in {\rm path}(e,f)}
                       r_{ef}\|\mathcal M_{ef}\| .
$$

One may take the worst of the two endpoint choices for each edge, using fixed shortest paths, counting the finitely many endpoint choices in the bound. On a lattice, exponential block decay with polynomial prefactor gives such a bound with polynomial losses in the decay length. Let $C_0$ below depend polynomially on $1+A+1/a+K_0$ and on the fixed degree.

Orienting toward smaller $|v|$ as before, put $q_e^*=|v_i|$ and let $Q$ be multiplication by these scalars on edges. For any edge array $Z'$,

$$
          \|[Q,\mathcal M] Z'\|_2
                    \le C_0 \|Z'\|_\infty\|Dv\|_2 .
$$

Indeed the difference between the two site norms is bounded by the sum of $|Dv|$ on the connecting path. Square by Cauchy with the absolute row sum and then use the path length and congestion. No common global frame is needed for this estimate.

Set $\psi_i=|v_i|^2(x_i+3u_i)$. Then

$$
             D\psi=Q^2(Dz+2Du)+Q T,\qquad
                   \|T\|_2\le C\rho\|Dv\|_2
$$

by the edge difference of the two squared norms. Move one $Q$ onto $\mathcal M Dz$, commute it through the matrix, and use the lower ellipticity bound, Cauchy and $\|QDu\|_2\le C\|Du\|_\infty\|v\|_2$. Completing a square in $\|QDz\|_2$ gives

$$
 \langle \nabla V,\psi\rangle\ge
    -C_0 b\left[\|Du\|_\infty^2\|v\|_2^2+
             (\rho^2+\|Dz\|_\infty^2)\|Dv\|_2^2\right].
$$

On the stated tube $\|Dz\|_\infty\le C\rho$. Combining with (51), and allowing $\gamma>0$, yields

$$
 \begin{split}
 \frac1{12}E\langle\nabla V,A(x+3u)\rangle
  \le &\left[\frac12+
       C_0\theta(1+b\|Du\|_\infty^2)+C\rho^2/\gamma\right]E\|v\|^2
       +\gamma E\|\nabla v\|^2\\
   &+ C_0 b\theta\rho^2 E\|Dv\|^2
                + C\rho^2\theta^{-1} E P''[v,v] .                \tag{52}
 \end{split}
$$

Here $A$ in the pairing denotes the sitewise matrix $A_i$. For $u=0$ the extra scalar test in (51) can be taken with $\theta=\rho$ whether or not a difference cutoff is present. For $u\ne0$ the useful regime has $C_0\theta(1+b\|Du\|_\infty^2)$ small compared with the angular coefficient and $\rho^2/\theta$ small. Thus the leading $1/2$ cost in the single-copy Haar cancellation can be retained in this model even with a difference boundary. The argument does not bound the extra derivatives of a field-dependent $u$ or $\mathcal M$. Nor does it establish that the nonlinear conditional marginal has the required quadratic score approximation, or that a smooth penalty changes its predictions negligibly. These issues remain in applying (52) to the stopped slit.

## 20. Removing the interior variables under explicit local bounds

Here is a finite-dimensional estimate for one step of the passage to the angular form. It addresses the possible boundary bias of the eliminated variables. It also shows precisely which mixed derivative estimates are still needed. Take linear coordinates $y=(y_i)$ for the tangential links in the open strip, with fixed site dimension, domain $\prod_i\{|y_i|\le h'\}$, and a parameter $x$ for the angular variables. Let the conditional negative log density, including Jacobians, have the form

$$
 V(x,y)=b\left[\tfrac12\langle y,T y\rangle
                +\langle y,f(x)\rangle+g(x)\right]+W(x,y).
$$

Here $T$ is symmetric and independent of $x$, $T\ge \lambda I>0$. The error and Hessian assumptions are

$$
 \|\partial_y W\|_\infty\le b\epsilon,\qquad
                   V_{yy}\ge b\lambda I/2 .
$$

The infinity norm of a vector here takes the maximum of the site norms. Assume the graph has polynomial volume growth with dimension bounded independently of its size, and take $\chi_i=e^{-\tau{\rm dist}(i,k)}$ about each site $k$. Require

$$
 \sum_j \|T_{ij}\|(\exp(\tau\,{\rm dist}(i,j))-1)\le\lambda/4 ,
 \qquad
 M=\sup_k\sum_i \chi_i^2 .
$$

A positive $\tau$ that is inverse polynomial in the width and local moment bounds is sufficient. Put $m=-T^{-1}f$ and assume $\|m\|_\infty\le h'/4$. Absorb the fixed site dimension into constants.

For $z=y-m$ one has $\langle\chi^2 z,T z\rangle\ge(\lambda/2)\|\chi z\|^2$ by the weighted row and column bound on $\chi T\chi^{-1}-T$. Integrate by parts with $\chi^2 z$. Its boundary pairing is nonnegative on every ball since $m$ lies strictly inside. The divergence costs at most $CM$. The error in the pairing with $\partial_y W$ is bounded by $b\epsilon\sqrt M\|\chi z\|$. It follows uniformly in $k,x$ that

$$
                  E_x|y_k-m_k|^2
       \le C M\big(1/(b\lambda)+\epsilon^2/\lambda^2\big).       \tag{53}
$$

Here $E_x$ denotes the normalized conditional expectation, with $x$ fixed. Take the right side at most $(h'/8)^2$. The conditional mean at each site then lies inside radius $3h'/8$. The Brascamp–Lieb bound on the convex domain applies also after tilting by an arbitrary linear function. Thus the log moment generating function for each unit component of a site, centered at its mean, is at most $t^2/(b\lambda)$ by integration of its second derivative. A fixed finite sphere net gives

$$
                P_x(|y_i|\ge 3h'/4)\le C e^{-c b\lambda h'^2}.
$$

All assertions are per site, with no union over the volume.

Use a single-site cutoff equal to one on the smaller ball of radius $3h'/4$, vanishing near the boundary and of derivative bounded by $C/h'$, in the integration of a constant coordinate field. If $L=\sup_i\sum_j\|T_{ij}\|$ and $L_-=\|T^{-1}\|_{\infty\to\infty}$, the result is

$$
  \|E_x y-m\|_\infty
      \le L_-\Big[\epsilon+C\big(Lh'+\epsilon+1/(bh')\big)
                                       e^{-c b\lambda h'^2}\Big]
      =:\epsilon_1 .                                             \tag{54}
$$

Indeed $T m+f=0$, and $|(Ty+f)_i|\le 2L h'$ on the domain. The test only removes a tail at the coordinate where that row is tested. For the inverse norm one can use $L_-\le C \sqrt M/\lambda$, by the conjugated lower bound on $\chi T\chi^{-1}$ and Cauchy. The point of (54) is the order of the bias rather than the standard deviation of the tangential fields.

Let $V_{\rm eff}=-\log\int e^{-V}dy$, $\Phi=b(g-\tfrac12\langle f,T^{-1}f\rangle)$, with $v$ any angular direction independent of $y$. With $A=b\,\partial_v f$, let

$$
            \eta_1=\sup_y\|\partial_y\partial_v W\|_2,\qquad
            \eta_2=\sup_y|\partial_v^2 W|,\qquad
            \eta_3=\sup_y\|\partial_y^2 W\|_{\rm op}.
$$

Differentiate the normalized integral. The cost of the negative score variance in its Hessian is bounded above by Brascamp–Lieb applied to $\partial_v V$ with precision $V_{yy}$. Replacing that inverse by $(bT)^{-1}$ in the $A,A$ term costs at most $2\eta_3\|A\|^2/(b\lambda)^2$ by the resolvent identity. Consequently

$$
 \begin{split}
  |\partial_v(V_{\rm eff}-\Phi)|
      &\le b\epsilon_1\|\partial_v f\|_1+\sup_y|\partial_v W|,\\
  \partial_v^2 V_{\rm eff}
      &\ge\partial_v^2\Phi
          -b\epsilon_1\|\partial_v^2 f\|_1-\eta_2
          -\frac{2\eta_3}{b^2\lambda^2}\|A\|^2
          -\frac{4\eta_1\|A\|+2\eta_1^2}{b\lambda}.
 \end{split}                                                     \tag{55}
$$

The term $-\langle A,(bT)^{-1}A\rangle$ is part of $\partial_v^2\Phi$. Discarding the score variance from a lower estimate would have the wrong sign.

For a flat axial strip of $d$ steps with interior tangential variations and zero boundary values, $T$ is the corresponding block of the base precision. Its quadratic form bounds the sum of the squared normal differences times the lower ellipticity constant of $\widetilde H$. Thus $\lambda\ge c_J/d^2$ by summing along each normal line. The exponential kernel bounds of §15 give the required weighted row estimate at a sufficiently small $\tau$. If the strip width, inverse ellipticity and moment losses are all $\varpi^{o(1)}$, one may, for example, take $h'=B^{-1/2}\varpi^{1/2}$ and $\epsilon=B^{-1+o(1)}$ provided the displacement $m$ fits its stated margin. Then the error $\epsilon_1$ is $B^{-1+o(1)}$. These last parameter choices require the stated stronger width regime. They are not inferred for a width $B^\zeta$ from §16. Applying (55) to actual active domains still requires a common chart with the stated margin, derivative bounds and a controlled change of the domain. The lemma alone gives no uniform estimate at an imposed bad boundary.
