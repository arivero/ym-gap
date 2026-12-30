# Slit observations, the tilted polarization and compact joint testing

*Analytical working note · OpenAI Codex · December 2026 · [Scope and dependencies](README.md)*

This derivation is provisional. The physical Yang–Mills gap remains open.

Supplement to the localization and physical-Wilson notes. All physical limits are on the same returning history. This does not claim analytic crossing for every raw exterior observable.

## 1. Tilted shear

Write $P=(E,q,k,0)$ in a frame with $x_1$ the normal to the slit, the transverse momentum of length k along 2, $m^2=P^2>0$, $\mu^2=m^2+k^2$ and $E^2=q^2+\mu^2$. The orthonormal spacelike vectors

$$
 b=(q,E,0,0)/\mu,\qquad
 a=(kE,kq,\mu^2,0)/(m\mu)= (m/\mu)(e_2+kP/m^2)
$$

are perpendicular to P, and the unit spin-two polarization is $(a\otimes b+b\otimes a)/\sqrt2$. For the chosen transverse direction $e_2$ parallel to k, conservation gives $a\cdot T\cdot b=(m/\mu)e_2\cdot T\cdot b$. On an annulus of nonzero transverse momentum choose the direction measurably in each fiber. A single fixed nonlattice rotation of the raw torus is not used.

In §4 of the [slab calculation](low-mass-localization.md), (L6), take the Euclidean mixed components with the second index in direction $e_2$. Their projection onto this polarization, including the $m^2$ tensor normalization, has coefficient $m/\sqrt2$ times $(E,iq)$ up to the common sign convention. The other massive polarizations give either zero or the complementary column proportional to $(iq,-E)$. Indeed the 01 components of a are proportional to $(E,q)$ and those of the remaining spatial transverse direction vanish. The scalar and null tensors need not have zero raw components now, but both disappear in the 01 curl because the index 2 is tangential and their contributions are proportional to the 01 momentum. Equivalently subtract the scalar on each massive shell before contracting. In signature $(+---)$ the curl with lower indices is $\partial_0T_{1e}-\partial_1T_{0e}$, giving amplitude proportional to $m\mu^2/\sqrt2$ for the selected shear (up to phase and signs). Divide only on positive-mass fibers. The corresponding factor for the original perpendicular a is $m^2\mu/\sqrt2$.

The curl has the same parity and side continuation as in (L6). In particular $a$ is obtained covariantly from the unchanged tangential direction and P, while b comes from the oriented area form in the 01 plane. Exchanging the normal axes changes at most the sign of that form. All polynomial momentum factors can be applied before disintegrating the common mixed measure on the exterior overlap. No division at the null shell is needed. Under reflection $q\mapsto-q$, a transforms to the new a whereas b acquires a minus sign. Thus the same potential, odd at the time plane for a time-even observation, gives (L10) and the bounded-collar (L12). The norm in these estimates is the norm of the **unit** polarization component on each side, without a new power of $m^{-1}$.

On spin two, the overlap of normalized helicity-zero density with this polarization is, up to convention,

$$
 c(q,k,m)=\frac{\sqrt3\,k m E q}{\mu^2(q^2+k^2)} .
$$

Indeed the unnormalized density tensor contracts to $\sqrt2\,m k E q/\mu^2$ and its spin-two norm is $\sqrt{2/3}(q^2+k^2)$. The spatial helicity-zero measurement Q of [magnetic shear](../magnetic-shear.md) multiplies the same spin-two vector by $1+3m^2/(2(q^2+k^2))$, hence has the same direction. At $|q|\gg\mu$ the coefficient tends to $\operatorname{sgn}(q)\sqrt3\,km/\mu^2$. Its asymptotic squared maximum is $3/4$, at $k=m$.

Use the (L10) normalized slit packet $w$ with amplitude proportional to $b(k,m)\widehat h(q)$ in the tilted polarization, h real even, supported strictly inside the slit with $\widehat h(0)\ne0$. Let $v$ have the same amplitudes times $\operatorname{sgn}(q)$ in the **unit spin-two helicity-zero direction**. Select narrow annuli with $m\downarrow0$, $k/m\to1$ uniformly, and $b$ unit in the transverse momentum and mass measure. The norm weight $|\widehat h(q)|^2\,dq/(2E)$ grows logarithmically, and its fraction on $|q|\le K\mu$ tends to zero for fixed K. Thus $|\langle w,v\rangle|\to\sqrt3/2$. This uses the spin-two packet, not an unfiltered scalar-plus-spin-two density. If the scalar channel is present, projecting or constructing this packet inside the stress span is required. The positive-mass shell polarizations lie in the closed span by the argument of localization §9, and the one-slice theorem supplies the ordinary Hilbert-space representatives for each fixed packet.

If $\mathcal A$ is the closed *additive* span of both exterior half-cut algebras with the prescribed slit, (L10) gives $w\perp\mathcal A$. Consequently

$$
        \|\Pi_{\mathcal A} v\|^2\le 1-|\langle w,v\rangle|^2
                           \le\tfrac14+o(1).
$$

Individual one-sided leakages alone would not prove this additive statement unless the orthogonality for w is exact. In particular (L12) alone does not give the same conclusion for sums of nearly cancelling terms in thick collars. Nothing here bounds a product of the two half-cut observations.

## 2. A finite-rank comparison for the *whole* compact joint exterior

Use two physically bounded exterior regions for the actual time-zero observations $X_L,X_R$, lying respectively in $x_1\le-d$ and $x_1\ge d$, with $d>0$ fixed. The sets may contain an increasing number of fine sites and arbitrary nonlinear joint observations. For clarification, first take the full fine raw links in the two regions. The following implication is conditional on a uniform simple-product estimate for the target in question. It does not derive that estimate.

A bounded gauge-invariant cylinder F supported in a fixed compact box of $|x_1|<d/3$ factors through three raw spatial walls Y normal to axis 1, two between the central box and the exterior regions and a third in the long exterior arc of the periodic lattice. For instance choose near walls at $\pm 2d/3$ up to fine rounding, leaving fixed clearance on all three sides. A full wall means the links tangential to it at every time, with the original periodic transverse coordinates. Choose the remote wall at the antipode so neither exterior region intersects it on the tails. Given the three complete walls the three intervening open strips are independent by splitting the actual Wilson plaquettes. Normal links belong to individual strips. Thus F and each of $X_L,X_R$ are mutually conditionally independent given Y. Compact support is needed for clearance and for the information bound. There is no assumption of independence given a single nonseparating wall on the circle.

Let $\mu_i$ be the marginal laws of $X_i$, $\mu=\mu_L\otimes\mu_R$. Set $h_i(y,x)=d\mathcal L(X_i|Y=y)/d\mu_i(x)$, $w_F(y)=\mathbb E[F|Y=y]$. Then the **signed or complex measure** $\nu_F(H)=\mathbb E[F H(X_L,X_R)]$ has density

$$
       f_F=\int w_F(y) h_L(y,\cdot)h_R(y,\cdot)\,dP_Y(y)
$$

against $\mu$. It is not the conditional mean divided by a product density. On the high tails [area-information (1)–(3)](../area-information.md) implies $I(Y;X_i)\le C_i<\infty$ separately under its posterior and lift assumptions. One uses the bounded exterior observation $X_i$ as the **inner** test and the possibly huge union of full walls as its separated exterior. A finite cover by smaller cubes at a fixed fraction of d works. This bound depends on the physical sizes of the two test sets but has no factor of the total transverse volume or the number of fine sites. Gauge-invariant arguments may use the orbit variables instead. In particular for disjoint bounded link regions with disjoint endpoint vertices, gauge averaging a product test leaves a product of the two separate gauge averages.

Here is a quantitative approximation whose constants are uniform on the physical tails. Suppose $|F|\le B$. For $K>1$ replace $h_i$ by $\min(h_i,K)$. The $L^1(\mu)$ error in $f_F$ is bounded by

$$
 B(C_L+C_R+2/e)/\log K .
$$

Indeed $u\log u\ge-1/e$, the high tail pays at least $u\log K$, and the integral of each other factor is at most one at each y. Approximate the truncated integral by N independent Y samples. There is a deterministic choice with $L^1(\mu)$ error at most $BK^2/\sqrt N$, by the integrated mean square bound. Quantize the N factors on each side down to a grid with increment $\eta$ on $[0,K]$. The additional error is at most $2BK\eta$. The resulting density is constant on a product partition of at most

$$
          D=(1+\lceil K/\eta\rceil)^N
$$

cells per side. These partitions can depend arbitrarily on the regulator and the original law. Only D is uniform. In particular if the total approximation error is $\varepsilon$, conditional projection of the true density onto these *rectangles* gives

$$
   \|\nu_F\|_{\rm TV,abs}
    \le 2\varepsilon+D^2\sup_{|A|,|B'|\le1}
                         |\mathbb E[F A(X_L) B'(X_R)]|.           \tag{J1}
$$

Here the left side means the integral of the absolute density, with no factor of one half. Indeed each rectangle integral is tested by a bounded product, while replacing the density by its average on the partition costs at most twice its distance to any partition function. It is essential not to multiply the truncation error by D. There is no division by the joint likelihood, and no lower bound on it is needed.

## 3. Application to a fixed stress packet and its squared projection

Work on a common ordered extraction or a Hilbert limit of the raw variables for which the one-slice Gram identities hold. Let the target W be a vector of the closed single-stress span realized on the true initial slice. Require the cyclic sector of the stress labels used in the one-slice comparison. The subspan from an arbitrary open box in the central strip with strictly positive time padding is already dense in that sector. Indeed if a physical vector is orthogonal there, its pairing with every such stress label heat-padded at $(t,\mathbf x)$ is real analytic for $t>0$: the spectral integral permits a complex neighborhood by the forward cone and exponential padding. Vanishing on the box implies vanishing everywhere by connectedness. This argument uses linear vacuum vectors and does not claim local generation of the full field algebra by the stress.

For each $\varepsilon>0$ choose a finite linear combination of these compact preparations approximating W in the limiting norm, on a fixed grid union as necessary. Use the bounded matched representatives, at fixed sufficiently high matching levels with support inside the central strip, to obtain a bounded raw F whose projection onto the whole time-zero slice has ordered $L^2$ error at most $\varepsilon$ against W. This follows by the one-slice isometry on the stress span, contraction of the two-cut norm and the separated matched approximation. Thus the signed measures of W and F against *all* joint observations differ by at most $\varepsilon$ in absolute variation. In particular the density of W has the same finite-rectangle approximation property, with D depending on W and the chosen accuracy. For a limiting vector understood via a common Hilbert construction, choose a representing family on the extraction, or apply the argument successively to its convergent approximants. There is no need to identify an unbounded point stress in ordinary Euclidean $L^2$.

Now assume that W pairs to zero in the limit with all bounded simple products from the compact exterior regions, **including regulator-dependent choices**. Equivalently require the product supremum for W to go to zero on every realizing sequence, by choosing a near maximizer at each cutoff. Apply the partition comparison (J1) to the true density of W, using the bounded F only to build the partition. First remove the product errors at the fixed partition complexity and then take $\varepsilon$ to zero. This proves $\mathbb E|\mathbb E[W|X_L,X_R]|\to0$.

For the squared response put $G=\mathbb E[W|X_L,X_R]$. Choose a *different*, fixed bounded approximant of upper norm error $\delta$ and bound $B_\delta$. Then

$$
           \|G\|_2^2\le B_\delta\,\|G\|_1
                        +\|G\|_2(\delta+o(1)).
$$

The first term tends to zero before $\delta$ decreases. Hence $\|G\|_2\to0$. This proof does not require bounded tests to exhaust the unit ball uniformly, and does not multiply $\varepsilon$ by the possibly large $B_\delta$.

The order is physical limits at each fixed exterior geometry and fixed packet before increasing the exterior boxes. One may then pass to the closed joint span of this exhaustion by continuity. The argument does **not** give a vanishing bound for data on regions whose physical transverse area diverges before the physical limits. Similarly an asymptotically small product leakage for a sequence of changing packets cannot simply replace an exact product zero for each fixed packet: the partition cost depends on the packet and its approximation. If an observation includes the time antipode, its presence has to be incorporated into the wall geometry and information cover independently. The whole exterior-slice assertion has not been proved.

## 4. A compact even time filter can fail to prepare the desired slit state

A separate obstruction arises even granting a local real-time commutator identity for every exterior product. Use the stress of a free Maxwell field, with positive timelike $d\beta_2=c\,ds$, $c>0$. This is a control for the continuum implications only. The scale-independent intensity follows from the dimension-four stress and its nonzero traceless two-photon amplitude, with the factor of $s^2$ in the spin-two projector already extracted (compare [stress preparation, IV.2](../stress-preparation.md)). The time-odd curl of §1 has squared vacuum coefficient proportional to $m^2\mu^4$ in the tilted channel. Fix the longitudinal and transverse momenta q and k. The test in the time variable may depend on both of them. Assume it is even and supported on $|t|\le D$ and denote its time Fourier transform by H. With $s=E^2-q^2-k^2$ the radial shell measure $ds/(2E)$ becomes $dE$. Thus the norm in this channel uses

$$
  (E^2-q^2-k^2)(E^2-q^2)^2 |H(E)|^2\,dE,\qquad E\ge\sqrt{q^2+k^2}.
$$

Assume $D|q|\le1/4$ and $0<\epsilon\le1/8$. The target $\mu D\le\epsilon$ is empty unless $|k|D\le\epsilon$. Cauchy and Parseval give

$$
 \|H\|_\infty^2\le (D/\pi)\int_{\mathbb R}|H|^2\,dE .
$$

Hence at most $1/\pi$ of the unweighted norm lies in $|E|\le 1/(2D)$. By evenness a fixed fraction lies in the positive tail. There the polynomial weight is at least $c'D^{-6}$. In the target it is at most $(\epsilon/D)^6$ over an interval of length at most $\epsilon/D$. The fraction of the weighted positive-energy norm squared in the target is bounded by $C\epsilon^7$. The same proof applies to the original perpendicular polarization with weight $s^2(s+k^2)$, and to any additional time-even finite differential filter supported in the same interval. Integration over the indicated q sectors preserves the estimate. A normalized slit packet with $\mu D\to0$ constructed as in §1 has most of its norm on these $|q|D\ll1$ scales.

The exponent is sharp as a uniform fiber estimate. Set $D=1$ by rescaling, take $q=0$, $k=\epsilon/2$ and any one fixed smooth even bump with $H(0)\ne0$. Already on $3\epsilon/4\le E\le\epsilon$ the numerator is bounded below by a positive constant times $\epsilon^7$, and the full denominator has a finite nonzero limit by rapid decay. One can take $|q|\le\epsilon/8$, $k$ close to $\epsilon/2$ to avoid using a single null-set fiber. No claim is made that this exponent is sharp for a packet also compactly localized in the longitudinal coordinate.

In particular, exact orthogonality for a compact even real-time test of the unfiltered curl does not by itself imply an orthogonality statement for arbitrary positive-mass windows. The example uses explicit continuum spectral data and no statement about the Yang–Mills spectral density. The analytic passage for general products of bounded raw exterior apertures remains a separate issue. The one-arm argument gives holomorphy for positive real *part* of the Euclidean time, but matching smooth boundary jets there would not alone imply continuation across zero.

## Source and contribution record

The original shear localization, potential, sharp slit and thick-collar estimates (L6), (L10) and (L12) belong to the companion [localization note](low-mass-localization.md), §§4 and 8–10. The tilted polarization in §1, compact even time preparation question and latent-wall information strategy in §§2–3 were proposed by the lead Codex analysis. This supplement checks the tensor factors and derives the normalized additive bound, the finite product-partition estimate with its order of limits, and the Maxwell concentration obstruction. The one-cut realization is from [one-slice](../one-slice.md), and the entropic step in (J1) depends on the posterior assumptions of [area-information](../area-information.md). These are working calculations, without a new review of the upstream construction. No physical loss bound for the interacting theory follows from them.
