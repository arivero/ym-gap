# How often the convex temporal-spin region fails in many separated boxes

**Working derivation · Astra 6.3**

The [common-center calculation](common-center.md) uses a fixed tolerance for deciding a center label. To estimate [spatial screening](spin-screening.md) we need the full fluctuation-scale tolerance of [the convex region](spin-chamber.md). In this note we bound the probability of simultaneous failures, with no bound on the number of specified boxes.

Use $s=\sqrt{3/\beta}$, $l=s^{-1/10+o(1)}$ an allowed odd divisor and $\tau=s^{1-1/100}$. All lengths here count lattice sites. Fix the finite stencils and tolerances of [spin chamber, (2)–(6)](spin-chamber.md) for a positive Hessian margin $\kappa<12 c_4-3/2$. Condition on all spatial links $\mathcal X$. Take a reference $V^0$ and two other independent copies $V,V'$ of the temporal links given $\mathcal X$. Work in any one temporal layer. Tile its spatial grid by the $l$-cubes. Group these cubes into larger boxes, with sides between $M$ and $2M+O(l)$ for

$$
                              M=\lceil s^{-6/5}\rceil .
$$

Use intervals made of whole cubes on each axis. Such a partition exists by dividing the number of $l$-cubes on the circle as evenly as possible into intervals of at least $\lceil M/l\rceil$ cubes. The number of large boxes per axis tends to infinity faster than any power of $1/s$.

## 1. Tests used in the conditional probabilities

At an $l$-cube check the reference bounds of spin chamber, including the fixed magnetic tests and chord bounds on their reference stencils. For each of $V,V'$ separately check that **some** $z\in Z(SU(3))$ puts the whole cube inside [the product constraint (4)](spin-chamber.md#2-a-product-of-convex-sets) relative to the adjusted reference $V^{\ast}$. A successful label is unique at small $s$. Mark a failure at the cube if any required test fails. For two successful neighboring cubes mark their common edge if the labels differ in at least one of the two copies. Call a large box bad if it contains a failed cube or an endpoint of a marked edge. Record the union of failures across the two copies. These are all the tests on the copies. In particular no condition on an electric plaquette crossing an active cube face is included.

For any $A>0$, all sufficiently fine cutoffs and any $b$ specified distinct large boxes, we claim

$$
                \Pr\{\text{all specified boxes bad}\}\le s^{Ab}.    \tag{1}
$$

Auxiliary witnesses below are used to estimate this probability only. Conditioning on those witnesses during an exchange could change the active density.

## 2. A local estimator with weighted moments

The only long computation needed for a witness is [the high moment bound for two samples](spin-precision.md). We give its local version. Use the spatial site $x$ of the test as origin. Let $\Lambda$ be the spatial cube of radius $L=\lceil1/s\rceil$ around it. Extend by zero off $\Lambda$ in the covariant inverse in [temporal spin (5)](temporal-spin.md#2-constructing-the-estimator). Thus $\mathcal L_\Lambda$ is the principal restriction with diagonal six. Take $\mu=s^{2/3}$,

$$
        G=(\mathcal L_\Lambda+\mu^2)^{-1},\qquad D=\mu^2 G .
$$

Use the polar factor of $(D M_{\rm mag})_ x$ where $M_{\rm mag}$ denotes the two-slice magnetic reading called $M$ in temporal spin. Choose a bounded measurable orthogonal completion also at singular matrices. Denote the estimate by $\widehat R_x$. It uses only spatial data in a fixed enlargement of $\Lambda$.

On **one full Wilson sample**, use a spacetime patch of radius $C L$ around the test containing all the following paths, temporal and spatial incidence lists, and the truncations of the local inverse. Define $H=1+\max_{p\ \mathrm{in\ patch}} r(U_p)/s$. For every integer $p\ge1$ and any bounded nonnegative function $W$ of links off the patch,

$$
             \mathbb E W\|\widehat R_x-R_x\|^{2p}
                     \le C_p s^{2p-3}\mathbb E W H^{C_p}.          \tag{2}
$$

Take the patch constant fixed and large. All estimates can be used after fixing the exterior variables, without differentiating $W$. We detail the uniformity of (2) since a marginal estimate with a negligible error per site would not imply (1).

**Walk and boundary.** The Dirichlet Green row has the same positive scalar majorant (7) of temporal spin by killing the walk at its first exit. Its covariant row energy, with the row extended by zero, is still at most $64g(0)$ by $G\mathcal L_\Lambda G\le G$. The geometric walk in $D$ reaches the inner rim with probability at most $C\exp(-c s^{-1/3})$. Indeed the tail past $s^{-5/3}$ steps costs that much, and the maximal displacement bound up to that length follows by applying the exponential martingale to either sign of each coordinate with parameter of order $L s^{5/3}$. The identity for $R-DR$ in [temporal spin (13)](temporal-spin.md#5-the-spin-fluctuation-left-by-spatial-averaging) now uses the full six-bond $\mathcal L R$ inside $\Lambda$ plus the missing exterior values on the inner rim. After applying $G$ the latter term costs at most $C\mu^{-2}\exp(-c s^{-1/3})$. All derivatives in the divergence formula there are on interior spins.

**Magnetic reading.** In [the local inverse (7)–(8)](local-wilson-limit.md#5-a-local-inverse-useful-for-the-noisy-measurements) use truncation $L$. In the pointwise proof of [common center (5)](common-center.md#2-simultaneous-failures-on-separated-patches) retain the actual incidence lengths instead of the maximum radius. For $Z_y$ and the error in [temporal spin (10)–(11)](temporal-spin.md#4-averaging-the-noisy-plaquette-reading) this gives

$$
       |Z_{y,e}/s|\le C h_0(e-y)H^C,\qquad
                  |E_y|+|E'_y|\le C H^C .
$$

Here $h_0$ is the summable first-moment envelope of the absolute differentiated walk sums there. Indeed each shifted comparison uses at most $C(1+|e-y|)$ plaquettes. This factor is summable against the envelopes for $v_L$ and $dG_L c$. The tail $\|P^L c\|_ 1$ costs $O(s^2)$. In $E'_ y$ there are only the incident differentiated spatial bonds and a convolution of $h_0$ with a bounded Green entry. The inverse derivative is on the interior restriction, with no variable crossing the Dirichlet boundary in $\mathcal L_\Lambda$.

For the scaled derivatives $D_i=sX_i$ of [spin precision (2)](spin-precision.md#1-a-weighted-divergence-bound-of-fixed-order), the **counting** square norm at each field satisfies

$$
          |D^j(Z'_x/s)|_2\le C_j\mu^{3/2} H^{C_j} .
$$

Indeed derivatives on the paths in $Z_y/s$ cost at most $C_j(1+s\sqrt L)^j$ by summing their slots. For $i$ slots on the inverse the chain bound in [spin precision §2](spin-precision.md#2-higher-moments-of-the-magnetic-approximation) is $C_i s^i\mu^{-(i+1)/2}$ before the $\mu^2$ factor. The product convolution uses $\sum h_0$ and $s/\sqrt\mu\le1$. In the divergence moment proof every released derivative stays in the patch. Its pointwise contractions bound the moment with weight $W$ by the integral of $W$ times the same products of counting norms. Since $\mu^{3/2}=s$, (11) there gives

$$
         \mathbb E W |(D(M_{\rm mag}-R))_x|^{2p}
                         \le C_p s^{2p}\mathbb E W H^{C_p}.
$$

**Temporal divergence.** Use the notation $Y=d_V^{\ast} U_x/s$, $Z=U_x/s$ of [spin precision §3](spin-precision.md#3-the-temporal-divergence-and-the-polar-factor) for one matrix component. Now $|\langle Z,d_VY\rangle|\le C H^C$ pointwise. To see the bound, the score has size $C H/s$ at each link, and $Z_y$ and its first two spin derivatives cost $C s\thinspace g(x-y)$. The terms with a derivative on the coefficient or its divergence cost $C(sH+s^2)/\mu$. The action Hessian term uses the row energy above plus $C s^2 H^2/\mu$ from one-step transports and $C s H/\mu$ from the chord remainder, by [temporal spin (3)](temporal-spin.md#1-the-conditional-spin-law-and-its-lower-bound). These quantities are bounded by $C H^C$. Integrating $W Y^{2p-1}$ against the divergence and applying Young therefore give $\mathbb E W |Y|^{2p}\le C_p\mathbb E W H^{C_p}$.

**Skew projection.** The full $G C R$ term of temporal spin (13) costs $C s^2 H^2/\mu^2$. The skew part of $C$ itself costs $C s^3 H^3$ per site. For the transported symmetric part apply the forward and reverse martingale calculation of [temporal spin (16)](temporal-spin.md#6-removing-the-symmetric-error) at fixed field on the finite cube. Use a simple walk that holds with identity transport for every proposed exit. It is reversible in the uniform law on $\Lambda$. Every one-step transported change in $R$ has size at most $C s H$. The moment expansion in spin precision §3 then gives a $2p$-th moment at most $C_p n^p s^{2p}H^{2p}$ for a path of $n$ steps starting uniformly. To fix its starting site at $x$ costs at most $|\Lambda|\le C s^{-3}$ in the moment. The killed paths used in the inverse are obtained by retaining only paths without a proposed exit, which decreases this positive upper bound. After subtracting $R_x$ inside the skew projection of a transported symmetric input, sum the geometric average of $\sqrt n$. The resulting pointwise bound on the skew part relative to $R_x$ is

$$
         C_p H^{C_p}
            \left(s^3/\mu^2+s^{-3/(2p)}s^3/\mu^3\right)
                           \le C'_p H^{C'_p}s^{1-3/(2p)} .
$$

This is where the factor $s^{-3}$ in (2) enters.

For the polar estimate the error is bounded by a fixed constant times the skew error plus the square of the full perturbation. Locally this is Taylor's theorem at an orthogonal matrix. Outside that neighborhood it follows by boundedness of the two orthogonal matrices. The $4p$-th moment of the full perturbation is bounded with the same weight by $C_p s^{8p/3}\mathbb E W H^{C_p}$, using the full symmetric estimate and the divergence estimates. This proves (2).

## 3. Combining the witnesses

For the adjustment in spin chamber (2) the shift is bounded by $C s H$ for the fixed stencil. The unadjusted reference and either sample use the same local $\widehat R_x$ given $\mathcal X$. Hence failure of common-center proximity at a site with tolerance a sufficiently small fixed multiple of $\tau$ requires a large chord, or $\|\widehat R_x-R_x\|>c\tau$ on a **single** line, including possibly the reference. The latter event in (2) costs $C_p s^{2p/100-3}$ with the indicated local power of $H$. This is an arbitrarily high power by increasing the fixed order. The bonds force equal labels on adjacent sites except at a failed proximity or large chord, as in [common center §1](common-center.md#1-a-local-witness-for-a-wrong-adjoint-frame). The common logarithms then fit the chart bound.

The remaining reference and sample requirements use fixed-tolerance empirical tests, the energy on the small cubes and the chords, by [spin chamber §§1–2 and 5](spin-chamber.md). They admit the same simultaneous estimates.

* For a raw chord this is [common center (4)](common-center.md#2-simultaneous-failures-on-separated-patches) and its exponential version.
* For electric or spatial energy use [spin patches §§1 and 3](spin-patches.md#1-a-one-layer-energy-bound) on the disjoint $l$-cubes. The chessboard inequality for a product gives one replication root per specified exponential. The excess at fixed tolerance thus costs $\exp(-c l^3)$ per cube, with the omitted rim covered by the chord witness. Reflected placements and fixed translated stencils can be split into finitely many common tilings.
* For each fixed empirical product with a curl entry the proof of [spin patches (4)](spin-patches.md#2-empirical-covariances-in-a-common-frame) gives (5)–(6) of common center with $l^{-2}$ omitted from the remainder. The comparison paths have length $O(l)$ and all pointwise bounds follow with powers of $H$ before taking moments. The same derivation works with any nonnegative exterior weight $W$. The deterministic approximation and the energy estimate of spin patches §3 restore all the raw entries. The reference subtraction and the change to the affine bound in spin chamber (5) then use only deterministic estimates. No test on the joint law is hidden in that replacement.

For well-separated specified boxes there are at most a fixed power of $1/s$ possible witnesses per box. Split by witness type and line and use Hölder a fixed number of times. For a common type on one line apply the weighted estimate successively with all other tests and earlier envelopes in $W$, using (4) of common center for the final product of the $H$ powers. The patches of radius $C/s$ fit in disjoint enlargements because $M s\to\infty$. Arbitrary distinct boxes have a separated sublist of size at least a fixed fraction. Increase the initial powers to absorb packing, Hölder and the union over witnesses. This proves (1), uniformly in $b$.
