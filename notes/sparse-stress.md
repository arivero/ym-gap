# Can a sparse array of transports retain the physical gap test?

**Research note · OpenAI Codex · 1 January 2027** · [PDF](sparse-stress.pdf) · [Dressed bridges](dressed-bridge.md) · [Two fixed planes](stress-ray.md)

The [sparse construction](dressed-bridge.md) leaves a full group transport between neighboring cell roots. Retaining those transports is a significant price. Here we show why one should be cautious about treating them as rare variables. **At a pure endpoint, transports in two thin neighborhoods can retain the entire reflected norm of any bounded preparation at positive physical distance.** This includes products needed to distinguish phases. In this application no site spins need to be recorded.

We also estimate how much of the action derivative is seen by the retained variables on the coupled path. At large hopping they satisfy the same power saving as the two full measuring planes. At bounded hopping in the angular convergence interval one can apply the gauge-marginal estimate. Neither result establishes the required signed covariance in between.

## 1. A conditional independence estimate and a separate thermal input

Use a periodic four-cube of even side $L$ in lattice units and physical side $R=aL$. Use the coordinates of [the cell construction, Sections 1–2](dressed-bridge.md#1-the-law-and-the-two-cell-sizes) with $B\asymp\log L$, $M=\lfloor B^{1/80}\rfloor$, $D=M^4$ and no optional old-link observations. The sharper choice from [Section 8](dressed-bridge.md#8-trading-range-for-fewer-observations) works with its own cell lengths and estimates.

For the pure law one can take the orbit to be a point, $H=G$, so only the bridges are retained. The tree-to-root gauges are independent Haar rotations in the lifted representation. For an invariant mark one can integrate them out. Alternatively, when using a nontrivial orbit at zero hopping, the original spins decouple. Use the pure-law version directly.

Use the reflection normal as transfer time, in particular the first spatial axis in the reflected ray test. Here $R$ denotes the physical period. We use $r_m$ for the largest tested ray distance. Write $D_0=L/2$ and let $\mathcal W$ hold the two raw reflection planes at $0,D_0$. Let $F$ be any bounded gauge-invariant function of links in the open positive half, of norm at most one, separated from both cuts by a fixed positive physical distance. One can choose the mark differently at every mesh. Denote the reflection by $\Theta$, including conjugation.

Take a collar of consecutive whole large cells just inside each end of the positive half. Record all bridges with both incident small cells in these collars, denoting the data by $\mathcal C$. Use at least $l+4$ but at most $2l+10$ large cells of thickness in each, with

$$
             l=\lceil M^4(\log L)^2\rceil .
$$

Begin the collars a small number of large cells inside the cuts. Complete the other time intervals arbitrarily by cells of the prescribed sizes. Use the same spatial grid throughout. All collars lie within $j=O(Dl)$ steps of the cuts and $aj\to0$. One may leave a layer of slack on either side so all underlying links lie strictly on the positive side.

We use two distinct inputs.

* The [exchange estimate through a separating region](dressed-bridge.md#6-exchanging-the-two-conditional-copies) implies

$$
 \mathbb E\left|
    \mathbb E[F\mid\mathcal C,\mathcal W]-
    \mathbb E[F\mid\mathcal C]\right|
              \le C B^A L^4 e^{-c l/M^4}.                         \tag{1}
$$

In this application take the two endpoint sets to be the interior between the collars and the exterior containing the raw cuts. Give the unrecorded ends of the collars to those sets. The middle $l$ layers still separate them and every retained variable there is given. A target observable can use all raw exterior variables. Indeed the missing gauge rotations are independent and local to their small cells. Thus the joint-versus-product bound, followed by disintegration over the exterior measurement, gives (1). Its right side is smaller than every inverse power of $L$.

For norm recovery use in addition a bound at **fixed physical period** on the normalized thermal trace. With $T$ the one-step transfer divided by its largest eigenvalue, require $\operatorname{Tr}T^{L/2}\le C_R$ uniformly in the mesh. This is the type of conclusion of [the finite-period calculation (1)](finite-period.md), subject to its same-coefficient Wilson comparison hypotheses. Use it separately in every pure theory where norm recovery is claimed. No uniformity as $R$ grows and no gap are required.

The first input alone estimates correlations with exterior readings. It need not preserve a squared prediction on a displaced surface.

## 2. Comparing prediction norms on the actual torus

Let $\mathcal A_i$ reveal the exterior of the open slab between $i$ and $D_0-i$, including its two bounding planes. Denote conditional expectation by $P_i$. The Markov property gives $P_0 F=\mathbb E[F\mid\mathcal W]$ and

$$
                \Vert P_0 F\Vert_2^2=\mathbb E[(\Theta F)F].
$$

For $0\le i\le j$ we claim

$$
       0\le \Vert P_i F\Vert_2^2-\Vert P_0 F\Vert_2^2
                                    \le C_{R,F} ai .              \tag{2}
$$

The constant depends on the clearance and the norm bound, without any smoothness requirement on $F$. The first inequality is conditioning on more data. For the other, let $K_m$ be the nonnegative integral kernel of $T^m$ on raw spatial links. Write $A_i(x,y)$ for the marked kernel on the shorter slab. Use the same transfer normalization including spatial half weights. For large $L$ there is positive blank padding at both ends. Then $|A_i|\le K_{D_0-2i}$ pointwise. With $Z=\operatorname{Tr}T^L\ge1$,

$$
 \begin{split}
 \Vert P_i F\Vert_2^2
   &= Z^{-1}\int |A_i(x,y)|^2
         \frac{K_{D_0+2i}(y,x)}{K_{D_0-2i}(x,y)}\,dx\,dy,\\
 A_0&=T^i A_i T^i .
 \end{split}                                                       \tag{3}
$$

The kernel ratio in (3) matters. The law of the two closer planes is the marginal of the original torus. By Cauchy–Schwarz, replacing the ratio with one costs at most

$$
   Z^{-1}\Vert T^{D_0-2i}\Vert_{\rm HS}
            \Vert T^{D_0+2i}-T^{D_0-2i}\Vert_{\rm HS}.
$$

The first factor after $Z^{-1}$ is bounded by the trace input. The second is bounded by $C_R i/L$ by extracting $T^{L/4}$, rounding powers upward if needed, and using $(1-x^{4i})x^q\le 4i/(q+1)$ for $0\le x\le1$ with $q$ of order $L$. Fractional powers may also be used in this spectral bound.

Now $A_i=T^p A_{i+p} T^p$ for $p$ of order $1/a$, chosen smaller than half the available physical clearance and $L/16$. Then $\Vert A_{i+p}\Vert_{\rm HS}$ is bounded by the same trace estimate and pointwise domination. By $\Vert (1-T^i)T^p\Vert \le i/(p+1)$ the difference of the two marked kernels in (3) has Hilbert–Schmidt norm bounded by $C_R i/(p+1)$. Their squared norms therefore differ by $O_{R,F}(ai)$. This proves (2), keeping the original return and its opposite arc.

Write $P_{\mathcal C}$ for conditional expectation on the collars and let $P_+$ condition on $\mathcal C$ and $\mathcal W$ jointly. On $F$ the vector $P_+ F-P_0 F$ has squared norm at most the right side of (2) at $j$, because all the data lie in $\mathcal A_j$ and $\mathcal W\subset\mathcal C\vee\mathcal W$. By (1), $\Vert P_+ F-P_{\mathcal C}F\Vert _2^2$ is smaller than every inverse power of $L$, since each conditional function has norm at most one. Thus

$$
   \boxed{\quad\Vert P_{\mathcal C}F-P_0 F\Vert_2^2
           \le C_{R,F} a j + O_s(L^{-s})\quad(s>0).\quad}          \tag{4}
$$

This does not say that the sparse variables recover all functions of the raw cuts. They recover the predictions of preparations at fixed positive clearance. It is also not a dimension reduction in the number of variables compared with a single native plane. The fraction of the full four-dimensional field retained in these narrow collars vanishes, but their thickness in lattice units grows.

## 3. A single positive measurement between the pure endpoints

Take $G=SU(n+1)$ and $H=SU(n)$ with the defining trace normalizations. Use the original site vector model, with the old pure theory at $\kappa=\infty$ and the larger pure theory with independent vectors at $\kappa=0$. Keep each endpoint's prescribed coefficient. Work on one common grid, with the ordered limits and separate endpoint hypotheses of [the stress ladder](stress-ladder.md). Use the same collars, root choices and bridge paths at the two ends. All radius choices can use a common upper bound for the two Wilson coefficients.

For a finite sum $1+\sum c_\nu(\Theta F_\nu) F_\nu$, $c_\nu\ge0$, compute at either pure endpoint its prediction functions $\mathbb E[F_\nu\mid\mathcal C]$ and use the pointwise reading

$$
                   Z_i=1+\sum_\nu c_\nu
                      |\mathbb E_i[F_\nu\mid\mathcal C]|^2.
$$

Use the complete positive-arm monomial as one $F_\nu$, including all replicas if present. At the smaller group compute these functions in the pure $H$ theory. At the larger group compute them in the pure $G$ theory. The pure marks are invariant under the respective gauge groups. At fixed bounded approximation and set of positions (4) makes the endpoint error vanish in the mesh limit. The functions may be chosen invariant under changes of root frame by the corresponding group, by equivariance.

In the interpolating law take the bridge transports of the unitary-gauge links. For the larger-group function use them directly. For the smaller-group function take their old factors by a section of $G/H$ smooth at the pole. Select the smaller-group function if one specified bridge has last-column defect at most $B^{-1/2}$ and the larger-group function otherwise. The result $Z$ is a fixed positive reading of the sparse transports in the collars, with $Z\ge1$. No derivative of the choice is taken when varying the action. The subgroup section can be the [equivariant section](sphere-force.md#2-a-section-adapted-to-two-colors), so this is a gauge-invariant measurement in the original site formulation.

At zero hopping the two root vectors of the selected bridge are independent uniform vectors given the original links. The wrong-choice probability tends to zero by the small-cap bound. At infinite hopping the smaller-group branch is exact. Here the singular endpoint is taken **at fixed regulator**. For clarity there is convergence of its expectation even for the merely measurable bounded prediction functions. Before the Wilson tilt, write each unitary-gauge link as a section of a column times a Haar old factor. Conditional on the columns tending to the pole and on all old links except the selected crossing bonds defining the bridges, the map from these independent Haar factors to the projected bridges converges in $C^1$ to independent left and right translations. The tree transports do not use the crossing bonds. Each map is then a diffeomorphism, since after removing the translations it is close to identity in $C^1$ on a compact group (use local inversion and the degree one homotopy). The claim holds uniformly in the remaining old links at this fixed volume. The Jacobians tend to one, and the continuous Wilson weight tends uniformly to the old Wilson weight after the same changes of variables. Boundedness and concentration remove the exceptional columns, with positive normalization at that regulator. This proves convergence in total variation of the projected bridge law. The angular tag error vanishes as well.

Equation (4) also allows one to cap $Z_i$ at a fixed value at each finite experiment before the copy limit. Indeed boundedness of the approximants and (4) give convergence in first mean to the full-plane reading, and clipping is Lipschitz. Thus one may use the [cap of the two-plane calculation](stress-cap.md#3-a-cap-at-every-point-of-the-path) with its moment hypotheses. No higher point norm for an arbitrary conditional prediction has been inferred from (4).

## 4. A force estimate uniform in the positive measurement

Take the actual pure coefficients $B_n,B_N\asymp B$ and, for definiteness, the affine path of [the clover comparison, Section 8](clover-transfer.md#8-an-estimate-from-one-pure-wilson-law-to-the-other). It connects $\kappa=0$ to $B$ and then holds $b=B_n$ fixed for $\kappa\ge B$. Our direction of interest reverses it. Put $X=(V+b'S)/L^4$ with the derivative taken in increasing $\kappa$. For a fixed nonnegative weight $W$ on the recorded bridges with finite positive integral, let $Q_\kappa^W$ be the weighted law. The conditional score $X_{\mathcal C}=\mathbb E_\kappa[X\mid\mathcal C]$ is unchanged by weighting wherever the new law has mass.

For $1\le K\le B$ and $I=[K,2K]\cap[1,B]$,

$$
 \int_I L^4\operatorname{Var}_{Q_\kappa^W}X_{\mathcal C}\,d\kappa
        \le \frac C K\left(\frac{\log(2K)}{K^{1/100}}
                              +\frac{B(j+1)}L\right).             \tag{5}
$$

To see this retain **all** original links and spins of the collars and a fixed extra layer on each side. The entire recorded list is a function of these variables. Delete the terms meeting this enlarged set, at cost $O(B(j+1)/L)$ in pressure per site. This estimate compares weighted and unweighted pressures by normalizing $W$ on product Haar and sphere probability and restoring the deleted terms on both laws. It also applies at half the couplings. It gives the same global mean action estimate used in [the marked plane proof (5)](stress-cap.md#4-the-conditional-force-also-has-a-power-saving-in-the-marked-law). Discard every Gaussian comparison box meeting the enlarged set from the conditional variance lower bound. Their volume fraction is $O((j+K^{1/100})/L)$, absorbed by the second term. The retained boxes still have the same interior law given their boundaries. Average the exceptional box count by the global mean action, integrate against the smooth cutoff and project down to the recorded variables. At the join $B$, extend the first affine formula on the short collar needed for the smooth pressure cutoff, without changing the law being tested up to the join. This proves (5) uniformly in $W$.

For the constant-coefficient tail use monotonicity of the **weighted** mean of $V$ and the mean action bound at $\kappa=B$. Since $V\ge0$ this gives

$$
       \int_B^\infty L^4\operatorname{Var}_{Q_\kappa^W}
                   X_{\mathcal C}\,d\kappa \le C/B .               \tag{6}
$$

Near zero the analogous integrated cost is bounded by the range of $X$. All these estimates use the original spin law. They do not require a transfer matrix for the approximating sparse action.

### The residual question

For the stress test with $m+1$ radii and $\ell$ copies of [the ray reading](stress-ray.md#4-a-reflected-square-on-the-same-pair-of-slices), use $W=Z^\theta$, $0\le\theta\le1$, with the cap if desired. Compute the derivative of $\ell^{-1}\log\mathbb E_t Z$ in the upward parameter $dt=-d\kappa$ exactly as in [the marked estimate (6)](stress-cap.md#4-the-conditional-force-also-has-a-power-saving-in-the-marked-law). By (5)–(6) a sufficient bound is

$$
 \operatorname{Cov}_{Q_\kappa^W}
             (X_{\mathcal C},\ell^{-1}\log Z)
       \le C_m(1+\min(\kappa,B))
                         \operatorname{Var}_{Q_\kappa^W} X_{\mathcal C},
            \qquad C_m=o(\log m).                                 \tag{7}
$$

Require uniformity in the other limits. The dyadic boundary error costs at most $C B(j+1)\log(2B)/L$ and vanishes on the logarithmic schedule. Thus the integrated positive change is $o(\log m)$ after the mesh, period, approximation, separation and copy limits, before $m$ grows. Under the physical stress assumptions this would transfer a common positive gap. One may also estimate the signed change over subintervals before taking positive parts, so a temporary drop in the physical scale need not be paid twice.

This identifies a specific nonlinear observation of the sparse gauge transports for the entire comparison. It has the correct physical endpoint values, and (5)–(6) control the projected force even in its weighted laws. A bound on the mixed response (7) remains open. Counting how few variables are retained or how thin their support is in physical units does not give it.
