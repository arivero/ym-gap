# Locality for the whole Wilson slit and a two-photon comparison

*Analytical working note · OpenAI Codex · December 2026 · [Scope and dependencies](README.md)*

This derivation is provisional. The physical Yang–Mills gap remains open.

Derivation for pure isotropic SU(3), using [diagonal pressure](../diagonal-pressure.md) §§1–3, [one slice](../one-slice.md), and the fixed trajectory in [W, 15 November, pp. 260–267](https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=260). The ym-gap tree for these inputs is 012d361. The question is whether the unit odd shear of [slit-joint §1](slit-joint.md) can be seen by the two exterior measurements taken together. Under the assumptions below one can pass a compact real-time commutator through **arbitrary joint raw measurements**. Selecting a narrow positive invariant-mass interval inside that commutator is a separate problem. Section 5 works out the same normalized experiment in free Maxwell theory.

**Main consequence.** Equations (14) and (18) use momentum-density matrix elements between mass-selected states. For an explicit smooth slit profile, in every occupied positive mass window one can select a normalized tilted shear with strictly positive conditional loss on the complete joint exterior. No rate uniform toward zero mass has been proved. The free Maxwell comparison (19) shows that the squared loss relative to the mean energy can tend to zero in narrowing mass windows while the conditional interaction in (10) tends to full norm. This is a calculation pending independent review.

## 1. Statement and inputs

Use the returning cube of physical period R, mesh a and the very same bare coefficient on every comparison geometry. Let x be the first spatial coordinate, t the fourth (Euclidean time), and y the two remaining coordinates. Let F be any gauge-invariant function, possibly depending on the regulator, of the spatial links at time zero with x in the periodic interval [d,R−d]. Allow every transverse coordinate, both spatial ends together and the spatial antipode. Use ordinary Wilson norm ‖F‖₂≤1. For the direct joint argument take d≥8r₀ fixed and R sufficiently large. Here r₀ is the fixed pressure reference in [diagonal pressure (2)](../diagonal-pressure.md). Under the stronger unmarked comparison hypotheses of §6 the reference can be taken below any fixed d/8. An additional product version below allows any d>0 even with a single pressure reference.

Let O be one of the matched centered stress components with definite time reflection parity σ=±1. Use W Lemmas 22.2, 23.2 and the separated Gram limits for these components on the same history. In particular use the signed-permutation variants of the literal cutoff stencils and the original **Cartesian** reflection-cell bounds at each fixed side and interior margin. Use the bounded matched approximations in [seam regularity §5](../seam-regularity.md) for positive temporal clearance. For the identification with a raw time-zero vector use the assumptions of [one slice (1)](../one-slice.md) for the corresponding stress span. No existence of a positive mass is used.

On any simultaneous limiting extraction of mixed pairings put

    M(t,x,y) = lim E[conj(F) O(t,x,y)]                       (t real, t ≠ 0).

The order is mesh first at fixed R, followed by large R. For |x|≤d/4 the two germs t>0 and t<0 are restrictions of **one holomorphic function** on |t|<c d for a numerical c>0. They agree there under t↦−t with parity σ. Constants on smaller disks are independent of the raw observation and its support size. Consequently the two boundary orderings at t=iτ have the same value for |τ|<c d. Equivalently, on the raw cut realization of the stress span, the compact real-time vacuum commutator combination has zero projection onto this entire exterior. This is a linear statement about mixed vacuum pairings. It does not construct an operator-valued local net for regulator-dependent observables.

## 2. Diagonal transfer with the torus shift kept

Set u=x+t and v=x−t in physical lattice units, so one transfer step along (1,1) changes u by 2a. In the other diagonal orientation interchange u and v. Let D(l) be the **raw** unshifted trace for u period l and v period 2R, with the two spectator periods R. Take real powers of the positive two-step transfer when needed. The shift S through R in v is present on the original cube, whose raw integral is

    Z = Tr(S T^{R/(2a)}),               D(l) = Tr T^{l/(2a)}.

Use the Gaussian splitting of [diagonal pressure §2](../diagonal-pressure.md) with its cited antecedents. At a u seam keep the y links and the Gaussian feature variables on the two-edge segments. Each x,t plaquette across the seam has two paths with the same endpoints there, through the apices on the two sides. Integrating their two Gaussian factors gives exactly the original plaquette. The two one-layer kernels alternate as adjoints. T is their product and has positive spectrum up to possible null space. A strip with an insertion strictly inside it is integrated with the same boundary variables. Reflection gives the adjoint, and an insertion of absolute value at most B gives a kernel dominated pointwise in modulus by B times the unmarked strip kernel. A twist can be placed in any unused seam by choosing a lift of the markings to the cover.

Write p₀ and p_R for the raw axial pressures at r₀ and R. For l≥2r₀,

    log D(l) ≤ l R³ p₀,                    log Z = R⁴ p_R.        (1)

Indeed normalized log partition per physical four-volume decreases separately with the two diagonal periods by monotonicity of Schatten norms and interchange of the diagonal axes. First decrease l to 2r₀, then decrease the other period to 2r₀. In x transfer the latter torus has period r₀ with a t shift by r₀ on the t circle of length 2r₀. Dropping that unitary and decreasing the axial periods to r₀ gives (1). The same comparison covers real l by the Schatten inequality. We retain the full finite price exp[R⁴(p₀−p_R)] at fixed R before taking the mesh limit. No uniformity of that price in R will be needed. The pressure hypothesis need only give bounded mesh limsup at each sufficiently large returning R.

### A stress mark in one diagonal slab

Choose a fixed small side a_m of the W hierarchy with b=2a_m<d/32. The u slab for the mark has width b, an even number of native u layers. Its center may miss the insertion by a single native layer so as to use the chosen parity of boundary layers. Let K_O be its kernel, and put p=2R/b, an even integer on the W grids. The following comparison keeps only the **original** W cell input,

    ‖K_O‖_p ≤ Z^{2/p} C_b .                                      (2)

In fact its p-th power is a column of p reflected marks on the untwisted diagonal cover with periods (2R,2R) in (u,v). This is an x cylinder of width R and temporal circumference 2R, joined with a shift R in t. Successive mark centers differ by b/2 in x and t up to the single-layer offsets. Their x positions go once around the x cylinder, with fixed separation also across the join. Choose a smaller fixed W side s dividing a_m with generous margins. For a single centered column the real x,t coordinates lie within O(a) of fixed translates of the a_m grids, with the joins by R preserving the smaller grids. Choose the grid offsets to place the marks near the centers. The two spectator offsets are arbitrary. All supports fit for small mesh. The finite family of transformed marks is covered by the signed-permutation rule.

Here are details of the comparison. Cut the x cylinder into rows of width s and use trace Hölder with exponent R/s on each row, dropping the joining unitary in norm. The even Schatten power of each row is the untwisted x replication on the rectangle R by 2R, with the same two spectators. Its t rows still have at most one mark in any Cartesian cell because the x reflections leave the t coordinates unchanged. On the t rows use Hölder with exponent 2R/s. Bound each of those norms from above by the Schatten norm at R/s. Taking its even power R/s reproduces the original cube with that row replicated by t reflections. Each occupied cell of this cube costs at most C_b by W (23.10)–(23.12). For a t row with j insertions the resulting bound on its norm is Z^{s/R} C_b^j. Multiplying the 2R/s bounds gives Z² times one factor per mark on the rectangle. Taking the x roots and multiplying gives Z² C_b^p on the cover. This proves (2). The same argument applies to site-seam rows with interior offsets by W Lemma 23.2, using a fine fixed subdivision if needed. This is the reason for using the double diagonal cover in (2).

### The joint exterior

First take |F|≤B. Around the middle of the slit reserve a u arc of width h tending to 3d/2, rounded to even native layers. The complementary arc of width w=R−h contains all the observations with clearance. Its integrated kernel K_F satisfies

    ‖K_F‖₂ ≤ B D(2w)^{1/2}.                                       (3)

The absolute dominance and the unmarked Hilbert–Schmidt integral prove (3) on the Gaussian seam space. This uses a **single** kernel for the whole nonlinear exterior. Center the O slab inside the cleared arc. The two blank gaps have total width G=h−b. For complex u displacements of the mark keep the sum fixed and both real gaps positive with fixed clearance. Give K_F exponent 2, K_O exponent p and each blank of complex width g exponent l/Re g, where

    l=G/(1/2−1/p).

These are trace Hölder exponents adding reciprocally to one, and l≥2r₀. A blank norm is D(l)^{Re g/l}. Holomorphy follows from the positive transfer, with the usual zero convention on its null space, as in W §23.3. Equations (1)–(3) bound the normalized mixed trace by

    B C_b exp[(R−b) R³(p₀−p_R)].                                 (4)

Indeed the normal lengths paid at p₀ are w+G=R−b. The b contribution from (2) is at p_R. Rounding preserves this accounting with the actual widths. This works throughout |Re u|<d/2 for real v in the same interval on the lattice. Interchanging u and v gives the second bound. At ordinary lattice placements both traces give the same physical pairings.

For comparison take F=A B' with bounded separate observations on the opposite sides, each supported at bounded x distance from the middle before R tends to infinity. Now any d>0 suffices. For large R put the observations in disjoint u arcs of widths w_i close to R/4, one ending at −3d/4 and the other starting at 3d/4, with harmless lattice rounding. Use Schatten exponent 4 on each, with cost at most its supremum times D(4w_i)^{1/4} by the even power integral. The remaining blanks have total G=R−b−w₁−w₂. Use the same l=G/(1/2−1/p), now of order R. All pressure comparisons are at large lengths. This gives (4) with the product supremum for every sufficiently large fixed R. In this version the two x supports may not run round the back of the circle into the same arc.

## 3. Through the time seam

First fix B and R. Choose the subgrid of u and v both even in native units. The two transfer interpolation problems agree on this real grid. Cauchy bounds from (4) give equicontinuity separately in both variables on smaller real rectangles. A subsequential mesh limit is continuous and separately holomorphic with the other argument real, by taking limits along individual rows and columns. For example take a real square [−r,r]² with r=d/3. In either variable use the Bernstein ellipse of parameter 2, whose real extent is 5r/4<d/2. For the double Chebyshev coefficients use the univariate contour bound in the variable of larger degree and integrate on the real interval in the other. The result is bounded by a fixed multiple of (4) times 2^{−max(i,j)}. Consequently the limit is jointly holomorphic on the product of ellipses of any common parameter 1<ρ<√2. In particular a t disk of radius c d is available at |x|≤d/4, with c numerical. One can shrink the disk once more throughout. It is enough to use the even subgrid because ordinary separated-time mixed pairings are continuous. In detail the one-step change in the reflected stress vector norm is O(a) by [W Theorem 29.2 and Corollary 29.4](https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=321) at each fixed time clearance. Its pairing with F costs at most this change times ‖F‖₂.

The bound (4) is unsuitable for passage in R. To remove it, use ordinary t transfer on either open side. The two-cut reflection Gram bound at a real temporal margin τ>0 controls the continuation to τ+iσ' by the same norm. Indeed an imaginary displacement multiplies opposite sides of the inserted half-period kernel by spectral unitaries on the positive subspace, without changing its Hilbert–Schmidt norm. Bound the pairing of the inserted kernel with the boundary multiplier by Cauchy against the unmarked half-period kernel times F. At noninteger real τ interpolate between neighboring placements by log convexity of the squared Hilbert–Schmidt norm. At each fixed positive τ the separated two-stress Gram is bounded on the mesh tails by W (23.12) and the separated estimate on pp. 264–265. The same holds at negative τ. Thus after the mesh limit, with ‖F‖₂≤1, the disk function obeys

    |M_R(t)| ≤ C_d (1+|Re t|^{−J})          when Re t≠0,            (5)

with finite J independent of R and B. Equality with the disk function follows by agreement on real intervals on each side. The constants for small real parts use the **ordinary** small-cell W bounds at each fixed positive margin. They require no diagonal pressure comparison at that small margin.

Take 0<γ<1/J. The mean-value inequality for the subharmonic function |M_R|^γ on interior disks and local integrability of (5) to that power give a bound throughout every smaller disk, independent of R and B. Thus the large-period limit is holomorphic through zero. Retain the temporal reflection parity of the raw spatial observations. For an L²-bounded sequence of joint measurements truncate radially at B. Their L¹ errors are at most 1/B, but their L² errors need not tend to zero uniformly. At a fixed real τ>0 replace the stress prediction by a bounded matched approximant in the two-cut norm to accuracy ε. The error against the discarded part is at most ε in the limiting comparison. The bounded term costs at most its bound times 1/B. Use a common extraction for integer truncations, send B to infinity first at fixed approximant and then ε to zero. This identifies the positive-time limit for the original observations. Reflection does the same on the negative side. The uniform smaller-disk bounds give the same continuation by normal families.

## 4. What the continuation tests

In the physical limits the side of positive Euclidean real part represents the mixed stress vector by the forward heat integral. The other ordering is obtained by reflection. For a smooth real-time test in |τ|<c d and spatial support strictly inside the indicated slit, take the boundary value of their difference at t=iτ. The two values coincide by §3. They agree distributionally as well, by smearing first and using the physical spectral bounds. In particular for the time-odd curl in [slit-joint §1](slit-joint.md), an even compact real-time test annihilates the mixture, up to the common Wick phase. Differentiation for the curl can be done distributionally on the open spatial and temporal margins. The limit vectors are in the single-stress completion by smooth smearing and the polynomial stress spectral bounds. For each fixed such vector the one-slice isometry identifies its pairings with raw measurements by taking fixed, positively padded approximants before norm completion. The conclusion for the corresponding conditional projection follows by choosing a near maximizing raw observation on each regulator. This does not assert equality of time-zero products of unbounded stress readings.

One can now propagate the exact compact product statement at arbitrary d to bounded joint observations on **fixed compact** exterior regions by [slit-joint §§2–3](slit-joint.md), under the additional information and lift assumptions there. This is unnecessary for d≥8r₀. In neither case is a time test selected separately on each invariant mass. For a mixed product with the stress between the two spatial supports, the perpendicular transfer uses energy **differences**. Its Euclidean Laplacian variable can be negative, unlike the half-space spectral parameter in [localization §1](low-mass-localization.md). Exponential integrability in the square root of the absolute parameter no longer gives the one-sided moment-uniqueness proof.

## 5. The normalized magnetic experiment in free Maxwell theory

Here is a test of what the locality input alone can imply. The model in this section is the free four-dimensional Maxwell field. It differs from the W theory in its dynamics. All the magnetic observations below are gauge invariant. There is no restriction to a compact time filter or to a product of bounded rank.

Use the unit shear w of [slit-joint §1](slit-joint.md), with total normal momentum q, transverse k, mass m in a small positive annulus comparable to μ₀, and |k|/m→1 uniformly. Write L=log(1/μ₀) in fixed physical units. Keep the profile h even, smooth, of nonzero integral and supported strictly inside |x|<d for fixed d. The unit-polarization coefficient is ξ(k,m) ĥ(q)/N with N² comparable to L. Its mean energy is O_h(1/L). In this model the normal-ordered vacuum stress creates two photons. Let P be the one-photon orthogonal projection onto the closed complex span of magnetic field smears at time zero on **both** open exteriors |x|>d. Then

    ‖(P⊗P)w‖² ≥ 1−C_{d,h}/L .                                    (6)

The left side is the squared projection onto all joint exterior observations. Indeed the equal-time magnetic law is Gaussian. The projections of its symmetric second chaos onto the observed sigma-field are obtained by projecting each factor. This follows by splitting the Gaussian linear space into the observed part and an independent orthogonal part, then conditioning Wick products. Equivalently (6) is already a lower bound from linear combinations of centered products of two exterior magnetic smears. Each separate half has zero projection by the sharp one-sided support argument (L10) for this time-even magnetic algebra. One can first use compact smears and then exhaust the exteriors at each fixed packet.

### A one-photon estimate

Use Coulomb polarizations, one-photon momentum p=(q₁,κ), transverse κ in two dimensions, r=|κ|, energy e=(q₁²+r²)^{1/2}. The one-photon vector ψ is a complex spatial vector orthogonal to p, with integration measure d²κ dq₁/(2e). A magnetic smear f has amplitude i p×f̂ up to harmless signs. At r>0 put q₁=r sinh θ. In these variables dq₁/e=dθ. The zero-transverse-momentum fiber can be omitted. For a unit vector g in the range of I−P in a fixed κ fiber,

    U(q₁)=i p×ψ_g(q₁)/e,        ∫ |U|² dq₁/(2e)=1,
    supp Fourier^{-1} U ⊂ [−d,d].

The support follows by testing the magnetic pairing, and the norm by transversality. Fiberwise use is justified by translations in both transverse directions, or by tensor-product tests in those directions and a countable dense set in each open exterior. Under r≤C μ₀ and for large L this implies

    |ψ_g(q₁)| = |U(q₁)| ≤ C' (L^{−1/2} + d|q₁|),    |q₁|≤1/d.     (7)

To see this scale to d=1. Multiply the inverse transform by a smooth cutoff equal to one on a neighborhood of the slit. Convolution and Cauchy in the weighted norm give a bounded first derivative on |q₁|≤1 since the squared Schwartz derivative times e is uniformly integrable there. In the integral of |U(0)|²/e replace the constant by U(q₁) plus this Lipschitz error. The integral of q₁²/e is bounded and the integral of 1/e grows at least as L up to fixed constants. Rescaling gives (7). Compact support is used on U and the norm on ψ_g. There is no assertion that ψ_g itself has a compactly supported inverse transform.

### Conditioning on the partner photon

For the two photons write q_i=r_i sinh θ_i, e_i=r_i cosh θ_i and r_i=|κ_i|. In the support of w,

    m²+|k|² = r₁²+r₂²+2r₁r₂ cosh(θ₁−θ₂) ≤ C₀² μ₀².

Thus r_i≤C₀ μ₀. At fixed κ₁, κ₂ and θ₂ the allowed θ₁ lie in an interval of length at most

    ℓ = C [1+log(C₀ μ₀/r₁)+log(C₀ μ₀/r₂)] .

Pair w in this conditional first slot against g as in (7), with the other polarization held fixed. The constant term from (7) costs at most C√(ℓ/L) times the slot norm of w. The linear term costs at most C times the square root of the slot integral of d e₁ |w|², by Cauchy and

    ∫_{|q₁|≤1/d} d |q₁| dθ₁ ≤ 2.

For |q₁|>1/d the same energy bound follows by the unit norm of g. Take the supremum over g, square and integrate in the remaining variables. In the physical two-photon norm this proves

    ‖((I−P)⊗I)w‖² ≤ (C/L) ∫ ℓ |w|² + C d ⟨w,Hw⟩ .              (8)

The first integral is bounded uniformly in the chosen mass window and the unit transverse profile. At fixed total momentum and positive mass, use a rest-frame photon direction n on the unit sphere. The product mass-shell measure with four-momentum delta has constant angular density. This follows by the delta functions in the rest frame, with the two radial momenta equal to m/2. For the unit spin-two stress direction its conditional density after summing polarizations is bounded by a numerical constant times that uniform law. Indeed each linear field strength at rest momenta has amplitude O(m) in unit transverse polarizations. Their bilinear stress is O(m²), and its angular squared integral is a strictly positive constant times m⁴ for any unit symmetric trace-free rest tensor, by rotations and irreducibility. Nonvanishing can be checked with opposite z momenta and both electric polarizations along x, whose bilinear spatial stress has unequal xx and yy components. Unitary changes of photon polarization under boosts preserve this squared sum.

Take the first boost along the transverse axis of k, then a boost along x. The second leaves both κ_i invariant. With e₂ parallel to k and e₃ the other transverse direction the two lengths are

    r_{1,2} = ½ [(|k| ± √(m²+|k|²) n₂)² + m² n₃²]^{1/2} .

Each log singularity lies at n₃=0, n₂=∓|k|/√(m²+|k|²). There |n₁| is bounded below for the stated ratios, hence the surface measure in these two coordinates is bounded. The local integral of the negative log of the two-dimensional radius is finite uniformly. Elsewhere the logs are bounded. This proves the claimed integral estimate even when the allowed ξ concentrates in an arbitrarily narrow subwindow. The energy term in (8) is O_{d,h}(1/L). Apply the same bound on the other slot and use I−P⊗P≤(I−P)⊗I+I⊗(I−P) to obtain (6).

### Consequence for the interacting question

This example permits every continuum orientation of locality, the gauge constraint and ordinary joint magnetic measurements. A narrow invariant-mass selection can nevertheless be recovered with probability norm tending to one from those measurements. Its two photon rapidities are linked by the small total mass. Their bounded mean relative interval is the step that does not follow from a one-variable support theorem. The source-free model supplies no claim about asymptotic photons or factorization on the Wilson trajectory. For the latter, the remaining task is a bound on the conditional two-sided interaction or the dependence on the perpendicular wall using a dynamical property absent from this model. No lower timelike mass threshold has been obtained.

The earlier [compact-filter obstruction](slit-joint.md) used the spectral density of the same model. The present comparison tests the full normalized joint projection. The Ward-pair analysis’s parallel [half-space analysis](ward-pairs.md) uses each photon rapidity to bound a different observable, the cost of additive cancellation. The diagonal transfer and charge inputs are credited above. These calculations are provisional, with selected W source passages checked and no independent proof review of this note.

## 6. Arbitrarily narrow physical slits on the strengthened history

Here retain the unmarked lift, spare exponent, trajectory and summability hypotheses of [finite period §§2–4](../finite-period.md), beyond the single upper bound [diagonal pressure (2)](../diagonal-pressure.md). Its proof uses a second cube only down to a fixed high stopping level. As a result r₀=4a_j for any fixed sufficiently high j can be the smaller reference for (1).

In detail the smaller cube need not admit an entire trajectory to level zero. Its side in native units at i≥j is 4 times the product of the intervening odd block lengths. Thus it meets divisibility and alignment at all used levels. [W §16.1 pp. 195–197](https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=195) states that at transition i the cover, representability and mesh error requirements fit inside C_L r_{i−1} output sites, with C_L r_{i−1}a_{i−1}≤1/J_i on entering the later plateaus and decreasing along a plateau. Here r_{i−1} is the native cover radius of W. Thus the tail meets every one of these diameter conditions at the given fixed r₀. Top startup obeys the same condition. Stop at m≫j, large enough also for the lifted short histories in the comparison. All prescriptions use the original thresholds, reference coupling, universal cover kernels and exact periodizations. There is no new shooting argument. The common-input and no-exit arguments in finite period (3)–(4) apply to this tail. The integral bounds at its stop on W p. 197 use only the no-flag balls and absolute per-site estimates. Their proof has no need of a step below m. The resulting bound on the pressure difference may depend on j. This proves the claimed arbitrary fixed d version under these assumptions.

A quantitative form is available if the comparison's subexponential margins hold for every fixed stage constant entering the two support reserves and the final per-site bound. Write s_i=log(1/a_i). For any δ>0 one then has, in mesh upper limit and for small physical t,

    p_cube(t)−p_cube(R) ≤ C_δ t^{−4−δ},
    log Tr P_R^{t/a} ≤ C'_δ R³ t^{−3−δ}.                         (9)

P_R is the usual axial Perron-normalized transfer. Use integer periods and 2t≤R. To see the first bound choose r₀=4a_j immediately below t on the nested grids. Its logarithmic inverse equals log(1/t)(1+o(1)) as t decreases because log L_j=o(s_{j−1}). Use a small fixed ε>0 and stop at the first m with (1−2ε)s_m≥log(1/r₀), after any fixed entrance thresholds. Then s_m=(1+o(1)) log(1/t)/(1−2ε). In the comparison proof replace the auxiliary cut lengths D_i and d_i by

    D_i=⌊exp(εs_i)⌋,               d_i=exp(εs_i/2).

The short records and the finite enlarged stencils fit in the shorter cube uniformly at i≥m, since their physical diameters are at most exp[−(1−ε)s_i+o(s_i)]. The discarded labels cost exp(−cD_i) from the spare support exponent. The scalar and reset losses in finite period §3 are exp(o(D_i)) since the log reciprocal caps, polynomial factors, threshold costs and stage constants have growth exp(o(s_i)). The same estimates with i−1 at a transition use s_i/s_{i−1}→1. Thus the errors in finite period (4) still have size at most C exp(−d_{i−1}), and d_{i+1}≥3^{ε/2}d_i gives the same convergent no-exit iteration. The summed scalar error after multiplication by a_{i−1}^{−4} stays bounded. The stopped cost is at most exp[4s_m+o(s_m)] by the stated margins. Choose ε with 4/(1−2ε)<4+δ. Monotonicity from r₀ to t proves the first inequality. The second follows as in [far information (1)](../far-information.md) by cancelling the Perron factor with the comparison at 2t. This ultraviolet control supplies no small total purity cost at large physical time.

## 7. The conditional interaction can carry the entire soft signal

Keep the free Maxwell comparison of §5, now with the **touching** halves and the full perpendicular wall of its infinite-volume Gaussian probability space. This section tests the more restrictive [joint-slit-loss §§1–3](joint-slit-loss.md) separation into an additive response with arbitrary wall dependence and a genuinely joint response. It uses the two separate reflection relations derived by the Ward-pair analysis in [ward-pairs §§2–3](ward-pairs.md).

Take the support of the same normalized w in an interval of m² of width at most Δ μ₀², with m comparable to μ₀ and |k|/m→1. One may take Δ arbitrarily small at each μ₀. Write κ for the squared norm of the interaction after subtracting both conditional means as in joint-slit-loss (1). Then

    κ ≥ 1 − C_h/L − C √Δ .                                      (10)

Thus the Gaussian comparison with full real-time locality, a physical transverse gauge constraint and time persistence of w is compatible with a nearly pure conditional interaction. This statement concerns the infinite-volume control. It does not assert such a limit for the Wilson conditional projections.

### The two independent Gaussian halves

Take the Euclidean Maxwell field strength as dA with covariance δ_{ij}/|p_E|² for the auxiliary potential. This realization is used only to compute gauge-invariant Gaussian covariances. At fixed momentum P tangent to the perpendicular wall, put λ=|P|>0, with normal Fourier variable z. The tangential strength is iP∧A_T, determining the transverse tangential part A_T perpendicular to P. This part has scalar covariance 1/(z²+λ²) on each of its two directions. The normal strength has transverse part ∂_x A_T. Its longitudinal part i z A_parallel−i λ A_x is independent white noise in x since its multiplier has squared magnitude z²+λ² before the covariance denominator. These statements can be read on test functions, ignoring the null set λ=0.

The wall of tangential strengths is therefore equivalent to A_T(0). For the latter the x covariance is proportional to e^{−λ|x−x'|}. The covariance between two opposite open halves factors exactly through x=0. Subtracting the conditional mean leaves independent halves with reflected identical laws. The white noise splits independently. This gives the full Gaussian analogue of the Wilson wall splitting, retaining the actual wall distribution. A spatial magnetic smear at ordinary time zero in an open half is measurable in the corresponding whole half-history, by smoothing time and taking the variance limit.

Let J be the first-chaos projection onto the wall. Let Q_L and Q_R be the orthogonal projections onto the two independent private first-chaos subspaces. They sum with J to the identity on the underlying field-strength space. In the equal-time one-photon space use the two polarizations of the Ward-pair analysis, denoting spatial reflection by R and its even and odd projections by P₊ and P₋. The subscript here refers to reflection parity, irrespective of photon polarization. With ω Fourier dual to individual rapidity θ put

    A(ω)=tanh(πω/2).

It anticommutes with R. A left magnetic smear has coefficient ψ satisfying P₋ψ=A P₊ψ by [ward pairs (1)–(2)](ward-pairs.md). Indeed the two polarizations use respectively û(q₁) and e v̂(q₁) with u,v supported on the negative half-line. The contour shift through iπ in θ implements momentum reflection with the corresponding sign. A right smear satisfies the negative of that identity.

For a left smear, reflection and conditional independence give

    ‖Q_L ψ‖² = ‖ψ‖²−⟨ψ,Rψ⟩ = 2 ‖P₋ψ‖²,            Q_R ψ=0.

The reflected assertion holds on the right. Consequently on the entire equal-time one-photon space the three norm forms are represented by

    B_L=(P₋+A P₊)/√2,       B_R=(P₋−A P₊)/√2,
    B_Z=sech(πω/2) P₊ .                                          (11)

For example ‖Q_L ψ‖=‖B_L ψ‖ on a sum of left and right smears because both maps kill the right summand and have identical norm on the left. The sum is dense. By §5 a vector orthogonal to both sets would give U with inverse normal transform supported at a point, hence polynomial U, which is impossible in dq₁/e except at zero norm. The J formula follows by subtracting the first two squared norms. Polarization gives the full forms, so tensor products of these norm identities are legitimate even though the Q operators take values in the larger history space.

### Both photons in one half, or one photon on the wall

In second Gaussian chaos the interaction is precisely the sum of the two opposite private-slot projections Q_L⊗Q_R and Q_R⊗Q_L. Terms with a wall photon are conditional one-variable terms or the common part. Two photons on the same side belong to that side. This identification applies to the actual equal-time reading since conditioning on the whole half-history plus the wall integrates out just the independent other private history. In fact the cross term is a bilinear function of the two centered Gaussian residuals, independent of the wall, so its conditional squared norm is constant in the wall.

Use R₁R₂ w=−w and write A_i for the multiplier in slot i. The two same-side norm forms in (11) obey

    (B_L⊗B_L)w = ½ P₋^{(1)}P₋^{(2)}(A₁+A₂)w = −(B_R⊗B_R)w.

This follows by expanding the two parity possibilities, odd/even and even/odd. Since |A(ω₁)+A(ω₂)|≤π|ω₁+ω₂|/2, the sum of their squared norms is bounded by (π²/8) times the squared common boost norm. Both chosen photon polarization frames transform by a common rapidity translation modulo a gauge vector. The tilted stress frame also transforms by that translation. Hence this squared norm is bounded by C_h/L by [localization §10](low-mass-localization.md), or directly by differentiating ĥ(√(m²+|k|²) sinh η) in the total rapidity η.

For the first wall slot drop the contraction P₊ in (11), which commutes with the even multiplier. At fixed individual transverse momenta and partner rapidity θ₂, the allowed cosh(θ₁−θ₂) lie in an interval of length at most Δ μ₀²/(2r₁r₂). Indeed the transverse sum is fixed, leaving only the m² interval in the equation of §5. On either nonnegative radial branch, cosh(b)−cosh(a)≥(b−a)²/2 for b≥a≥0. The θ₁ support therefore has Lebesgue measure at most C√Δ μ₀/√(r₁r₂). Cauchy in that support bounds the squared supremum of the θ₁ Fourier transform by its measure times the squared slot norm up to a numerical normalization. Integrating against the integrable sech² multiplier gives

    ‖(J⊗I)w‖² ≤ C √Δ ∫ μ₀ |w|²/√(r₁r₂) ≤ C' √Δ .

The last integral is bounded by the same rest-frame angular calculation as in §5. The two zeros of either projected photon momentum are simple in the local coordinates there and the zero sets for the two photons stay apart. The inverse square root of the local radius is integrable. The other wall slot obeys the same bound. These four estimates exhaust the complement of the interaction, proving (10).

Time translations commute with this fixed spatial splitting. In particular (10) coexists with the bound C log(2+|t|)/L on the squared change of the joint reading over physical time t. A proof for pure SU(3) based on preventing two such conditional modes must use an interaction estimate that fails for these freely propagating pairs. The separate angular conditions control the common-wall cancellation in this example, while the two opposite private slots retain the low-mass state.

## 8. Bounded exterior measurements between physical words

The same diagonal argument gives a local commutator **form** with spectators. It uses no multiplicativity of a compression. Retain the separated word and energy-bound hypotheses in [one slice, scope for several insertions](../one-slice.md) for all labels used here and their reflection transforms. At the two raw time cuts, let J₀ be the isometry of positive-time Euclidean words by conditional prediction in the limiting reflected Gram space. This isometry needs just the two-cut Markov factorization and reflection. One-slice closure, when available, lets one replace those predictions by the single-slice ones. For |F|≤1 on the prescribed exterior define the weak compression C_F on the physical Hilbert space by extracting

    ⟨v,C_F w⟩ = lim E[(ΘV) F W] = lim ⟨J₀ v,F J₀ w⟩ ,

where V,W are the preparing words and the last pairing uses the corresponding regulated conditional means. Use one common extraction on a dense family. The equality at finite cutoff before passage to the limit follows from conditional independence of the arcs. In particular ‖C_F‖≤1. We do not assume C_{FG}=C_F C_G.

For the matched stress O and a smooth real-time smearing f with compact support strictly in |x|<d/4 and |τ|<c d, with c as above after reducing it once, the form identity in the usual Minkowski convention is

    ⟨O(f)^* v,C_F w⟩ = ⟨v,C_F O(f) w⟩ .                          (12)

Use the word domain with the required finite energy weights. Here take the full joint slit with the pressure assumption used in §2. To prove the identity first put all spectator points at distinct nonzero Euclidean times, at a distance greater than 2d from zero. Require their coordinates x_j±t_j both to stay outside [−2d,2d] modulo the period. Fixed open boxes with strict time order satisfy this on the tails. For each fixed finite word this is a nonempty open set of preparation data. Use bounded matched representatives of the spectators at fixed sufficiently high matching level, strictly inside those margins. They and the bounded exterior F are all in the same complementary u arc in §2, and likewise for v. The diagonal comparison (4) pays their suprema at the fixed matching level. This proves the same holomorphic disk across the seam with those spectator approximations.

The uniform estimate replacing (5) follows from ordinary time trace Hölder. The raw F at the time plane is a multiplication operator of norm at most one. Give the distinguished stress a slab of width 2s with s a W grid length at most a fixed small fraction of |Re t|. Give the other spectators disjoint slabs of fixed positive widths 2s_j inside the time separations. Use the exponents R/(2s), R/(2s_j) and R/Re G for all blank arcs G. The sum of reciprocal exponents is one, with F assigned infinity. Every imaginary time displacement of the distinguished insertion affects only the two neighboring blank powers and preserves their norms. For the other slabs the column argument of W (23.16) applies also to the bounded approximants. Their cell seminorms stay bounded as matching improves by the signed approximation input of [seam regularity §5](../seam-regularity.md), at each fixed grid of spectator placements. Fit the cell centers on the corresponding compatible finer grid, put identities in unused cells, and use the even replication of the slab. The resulting constant in (5) may depend on the fixed word, but stays bounded in the ordered limits and as matching improves. A finest necessary grid can be fixed for each word before varying the distinguished time. The stress itself uses W (23.12). The supremum norm of the approximating spectator disappears from the smaller-disk estimate by the same subharmonic argument.

At real separated times one passes from the bounded spectator words to their literal limits by Cauchy with the two-cut Gram norms on each side and ‖F‖∞≤1. The error on the side containing O uses the separated word approximation including O. Passing to the imaginary diameter now gives (12) on the indicated words. In detail the positive ordering has matrix element of C_F followed by the distinguished field with the positive-time word farther in. Imaginary displacement continues this field to real time between the boundary and the heat-padded word. The other ordering puts the reflected adjoint field on the bra, with the time-reflection parity included in the Wick convention. Smear before taking the boundary values, using the real-time energy bounds in [W §§45–46](https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=384). The same continuation can be checked by inserting energy bands in the distinguished field and then summing against the Fourier transform of the test with the external heat padding.

Finally the fixed Euclidean word vectors are real analytic in their ordered separated times and spatial positions, also after a fixed power of 1+H, by the heat gaps and physical spectral cone in the W word construction. Grid data first extend by continuity to the open boxes. Each side of (12) is real analytic in the two spectator configurations there and on the connected chambers of strictly ordered positive preparation times. This uses the finite energy weight for O(f) and its adjoint on that domain. Equality therefore extends to all such words, followed by completion in the corresponding graph norms. In particular no restriction on the x coordinates of the final spectators remains. The claim is a form identity in the reconstructed Hilbert space. Essential self-adjointness, saturation of the observable algebra by the completion, and separate mass filtering of (12) are not used.

## 9. A strictly positive joint loss in each occupied mass window

There is a mass-resolved consequence of (12) even though a single compact time filter cannot select the desired window. It tests a **family** of packets. Assume in addition the physical local translation Ward commutator on the stress words, with the normalization of [transverse displacement §2](../transverse-displacement.md), and the W Lorentz covariance and energy bounds. Use the same unselected law throughout. No phase is isolated by modifying the probability. Write Π_d for the ordinary conditional projection to the two-sided exterior of the slit of half-width d, and set

    D_d(v) = ‖(1−Π_d)J₀ v‖₂.

The projections may be realized in the limiting raw Hilbert space, or by extracting the Gram of each fixed finite family including its conditional estimates. Use (12) also at half the indicated width. Thus one may take d≥16r₀ under the single pressure reference or any fixed positive d under §6.

Fix an occupied positive spin-two mass annulus bounded away from zero and a bounded transverse window away from k=0, with interior carrying positive product measure. These windows may be chosen at arbitrarily small positive scale with |k|/m near one when the timelike edge is zero. Then some normalized tilted slit packet

    w = ξ(k,s) ĥ(q)/N

with h real, even, smooth, supported inside |x|<d/8 and of nonzero integral satisfies **D_d(w)>0**. In fact there is a fixed finite list of such packets in the window for which the maximum loss has a strictly positive lower bound on the same stipulated limits. The constant can depend on the window, the spectrum and the costs of preparation. In particular this gives no uniform lower bound as m decreases. The sign of this conclusion is consistent with the gain (6), which may tend to one.

### A form estimate measuring the loss

Use a real compact real-time smearing f even in time, supported strictly inside the locality region for half-width D. Put O=T₀₁(f), Y=OΩ. This component is time-odd before the common Wick factor, so (12) at the vacuum and time-reflection parity, equivalently §4, give Π_D J₀Y=0. For any bounded F on this exterior and any physical v in the indicated graph domain, (12) gives

    ⟨O^* v,C_F Ω⟩ = ⟨J₀v,F J₀Y⟩
                    = ⟨(1−Π_D)J₀v,F J₀Y⟩ .                     (13)

The last identity only multiplies an L² exterior function by a bounded one. In particular, if v is exactly measurable on the exterior, O^*v is orthogonal to the projection of **every** exterior measurement into the physical Hilbert space.

For a fixed state z of the stress span choose a bounded raw approximation to J₀z with norm error ≤ε and bound B_ε. These approximations follow by first using fixed positive-time preparations and then the matched bounded approximants in §1. Let F be its conditional mean on the exterior. Cauchy in (13) yields

    |⟨O^* v,z⟩| ≤ B_ε ‖Y‖ D_D(v) + ‖O^* v‖ [D_D(z)+ε].           (14)

The same proof uses a common extraction for the bounded conditional means. Neither v nor z is required to be bounded in ordinary probability. Taking z=v and choosing ε small compared with a nonzero matrix element forces D_D(v)>0. What needs proof is that there exists such a test within the desired preparation class.

### A nonzero momentum matrix element

Use compact Fourier stress preparations supported strictly in the timelike region with the selected mass and transverse windows. The unit tilted shear can be prepared there by contraction with the smooth polarization and division by its nonzero shell factor. This is nonsingular on the fixed compact. Choose a smooth preparation A with v=AΩ nonzero and q strictly positive on its support. We claim the stress form T₀₁ has nonzero expectation in some such v at some spacetime point.

For details take a real smooth time weight of integral one supported in |t|<1/4 and a smooth spatial cutoff equal to one on the unit ball. Scale both by a large length b, keeping integral one in time and height one in space, and denote the resulting integrated T₀₁ by Q_b. Then

    lim ⟨v,Q_b v⟩ = ±⟨v,P₁v⟩ ≠ 0 .

Indeed [the translation commutator](../charge-through-seam.md) on local words, with the spatial component as in transverse displacement, gives this for the commutator term ⟨v,[Q_b,A]Ω⟩. Truncate the Schwartz field test of A to a ball of radius b/8 in spacetime first. The plateau contains its entire causal contact for each time under the integral. The discarded test tends to zero faster than any power in every fixed Schwartz seminorm. The scaled test of Q_b costs a fixed polynomial in b, so temperedness suffices to remove the truncation.

For the other term Q_b Ω tends weakly to zero. Its norm is bounded by the spectral measure (3) in [transverse displacement](../transverse-displacement.md). Each squared component density for T₀₁ costs at most C E⁴ against the locally finite polynomially bounded mass measures including any null term. The smearing contributes b⁶ times a rapidly decreasing function of bE in squared modulus. Integrating E⁴ b⁶(1+bE)^{−N} against d³p/(2E) is bounded by C_M(1+b√s)^{−M} for N large, by scaling. The part at energy above any positive cutoff tends to zero and the vacuum component is absent by rotations. This implies weak convergence even if a null mass atom survives. Pair with A^*v, which has finite norm on the stress word domain. This proves the claim without requiring a sharp null-plane restriction.

The point forms between smooth energy vectors obey, for a finite n,

    |⟨v,T_{ab}(z) w⟩| ≤ C ‖(1+H)^n v‖ ‖(1+H)^n w‖ .             (15)

Use the padded slab bound of [W Lemma 42.1](https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=378) and the ordered-time representation (45.1). On two unit energy bands j,l unpad at time 1/(2+j+l), paying a polynomial in 2+j+l. Sum with a sufficiently large n. This also proves continuity in z by band truncation and translation, with Lorentz covariance on compact packets by W §45.3. We can therefore translate v so that its T₀₁ expectation is nonzero at the origin. At least one null combination T₀₀+T₁₁±2T₀₁ has nonzero expectation there. The translation used here just changes the smooth Fourier coefficient of v.

### Compressing the longitudinal profile by a boost

Boost in direction 1 with the sign giving the nonzero null component, and let Q=e^{|rapidity|}. In the resulting vector v_Q the expectation of T₀₁(0) divided by Q² tends, up to convention, to one quarter of that nonzero component. This is just the Lorentz tensor law at a single point between finite-energy vectors. No limit of an integrated null current is invoked.

In the tilted polarization the boost only translates the total rapidity. In the variable z=q/Q the coefficient of v_Q is a uniformly smooth family supported on a common compact set away from z=0. Indeed on a compact support in the original rapidity the rescaled momentum is a signed sum of μ exp(±η)/2 and an O(Q^{−2}) smooth term. Its derivative in η stays away from zero since μ is bounded below in this window. All transverse and mass variables stay in their original compact. The inverse q transform is therefore Q times a uniformly Schwartz profile in Qx. Multiply by a fixed smooth cutoff equal to one near x=0 and supported in |x|<d/16. The resulting error in any fixed energy-weighted norm is O_N(Q^{−N}) for every N, by the Schwartz tail in Qx and Plancherel, with constants allowed to depend on the chosen v and window. In (15) the norm of v_Q itself grows at most polynomially in Q. Thus for some fixed large Q the truncated profile still has nonzero T₀₁ expectation at the origin.

By continuity one can replace the point stress by a real smooth test f of integral one, even in time, sufficiently concentrated at the origin for (14) with D=d/2. All subsequent choices are at fixed Q. Approximate the truncated inverse profile by finite sums h_i(x) ξ_i(k,s) in the same energy-weighted norm, with h_i smooth and supported in |x|<d/8. This follows by ordinary approximation on the compact transverse and mass window with a finite number of x derivatives. Complex h_i can be split into real and imaginary parts. For odd h_i its primitive from −∞ is even and compactly supported. Approximate that derivative by a centered difference of short translates of the primitive. Any even function of zero integral can be written as a difference of two even functions with nonzero integral by adding a fixed bump. The approximation can be taken close enough that the final vector

    V = ∑_i c_i U(a_i e₁) w_i,                |a_i|<d/4,

has a nonzero smeared expectation M=⟨V,O V⟩. Here w_i are normalized tilted packets exactly of the stated even slit form. The energy-weighted approximation uses only a fixed finite number of derivatives, with arbitrarily small physical translations chosen before the cutoff limits.

Each translate of the d exterior lies inside the d/2 exterior. Apply (14) with z=v=V and ε chosen so that ε ‖O^*V‖≤|M|/2. The result is

    max_i D_d(w_i) ≥ |M| / [2(∑_i |c_i|)(B_ε ‖Y‖+‖O^*V‖)] > 0.    (16)

This proof uses the norm of the **joint** conditional projection. All tests, masses, boosts, approximations and translations in (16) can be fixed in the limiting physical theory before the comparison with the raw observations. The same constant works on further Gram extractions of that theory, since the bounded matched approximation of V is chosen before taking the exterior conditional mean.

### Fixed profiles on a hypothesized soft branch

The finite list in (16) depends on the window. One can still get a **single** profile with strict loss along a countable family of shrinking occupied annuli on a common Hilbert extraction. Fix a symmetric compact support interval inside |x|<d/8 with nonempty interior about zero and use the real Fréchet space of even smooth functions supported there. The above construction fits any such interval by increasing Q and sharpening the cutoff. For each window pick one transverse and mass profile ξ from its finite list for which the unnormalized linear map

    h ↦ (I−Π_d)J₀ [ξ(k,s) ĥ(q)]

is nonzero. The map is continuous by the fixed positive lower mass in that window. Its kernel is closed and nowhere dense. A countable intersection of the complements and the nonzero-integral open dense set is dense. Thus one fixed h is available, with unit ξ on each window. Choose the windows with m comparable to μ₀ decreasing to zero and |k|/m→1. The resulting states have the original O(1/L) mean energy and squared common boost bounds. Every one has strictly positive joint squared loss, but the proof gives **no lower bound comparable to 1/L**, let alone one exceeding that scale. The statement concerns the chosen common extraction. The finite-family lower bound (16) is preferable when further extractions matter.

This calculation uses a matrix element of the unfiltered local momentum density between mass-selected states. It never restricts the vanishing commutator itself to one invariant mass. Controlling the right side of (16) with scale, or finding a comparable interaction estimate on Wilson histories, remains necessary for a mass-gap argument.

## 10. One explicit fixed slit profile works across mass windows

The preceding argument can be sharpened. Choose a real even Gevrey-2 cutoff χ equal to one near zero with sufficiently small support inside |x|<d/8 and 0≤χ≤1. Set

    H₀(q)=exp[−(1+q²)^{1/8}],          h(x)=χ(x) Fourier^{-1}(H₀)(x).   (17)

The support of χ can be made so small that h has positive integral since the inverse transform is positive at zero. This single h is independent of the mass window and the extraction. In each occupied window of §9 one can choose a unit ξ so that **this individual normalized w** has strictly positive loss with a common bound on all further extractions of the given physical theory. The rapid decrease of H₀ exacts a large cost.

### Longitudinal filtering by short translates

The error ĥ(q)−H₀(q) is O(exp(−c√|q|)). Indeed the inverse transform g of H₀ is Schwartz and real even. For x>0 rotate the two real rays of the Fourier integral into angles π/4 and 3π/4 in the upper half-plane for the positive exponential convention. On the intervening sectors the principal eighth root has positive real part, growing like |q|^{1/4} at infinity. The arcs vanish for every fixed derivative order. Integration on the rotated rays gives

    |g^{(j)}(x)| ≤ C^{j+1} j! x^{−j−1} .

Use reflection for negative x. Away from the origin these bounds are integrable for j≥1, and g itself is integrable. The product rule on (1−χ)g gives L¹ derivative bounds C^{j+1}(j!)². Integration by parts with j of order √|q| gives the stated decay. For clarity Gevrey-2 cutoffs here can be made by convolving the characteristic function of a smaller interval with a rescaled nonnegative bump proportional to exp[−1/(1−x²)] on (−1,1), zero outside. Cauchy on circles of radius a small fixed fraction of the endpoint distance t gives a derivative bound j!(C/t)^j exp(−c/t), which has the required order.

For any compactly supported Gevrey-2 f on the positive half-line, boost sign σ=±1 and Q large, take the multiplier

    L_Q(q) = f(σq/Q) exp[(1+q²)^{1/8}].

On the rescaled compact the exponential has a fixed complex neighborhood with bound exp(C Q^{1/4}), by positive separation from z=0 in z=σq/Q. Cauchy and the product rule give Gevrey-2 bounds there with that common prefactor. The inverse transform l_Q satisfies

    |l_Q(a)| ≤ C Q exp(C Q^{1/4} − c√(Q|a|)) .

Consequently the restriction to |a|<d/4 has L¹ cost at most C exp(C Q^{1/4}) and the complement has L¹ cost O(exp(−c'√Q)). Multiplying ĥ by L_Q gives f(σq/Q) plus a rapidly vanishing error by the first estimate. Replacing l_Q by its restriction retains an error decreasing faster than any power of Q in every fixed energy weight on the mass and transverse window. For this last error use the L¹ tail times the fixed weighted norm of ĥ. Thus a superposition of short translates of this **same** h prepares the desired high-frequency packet. The large coefficient norm is retained.

### A separable packet with nonzero response

For a boost of rapidity σ log Q write B_σ for the limiting form of Q^{−2}U^*T₀₁(0)U on compact bands. It is the corresponding signed null combination above, with B₊+B₋=T₀₁(0). For at least one sign this form is nonzero on the tilted sector of the window by §9. In that sector write z=(E+σq)/2>0. The measure separates as dz/(2z) times dλ=d²k dβ₂(s). One can select a vector

    v(q,k,s)=ξ(k,s) f((E+σq)/2)

with ⟨v,B_σ v⟩≠0, where f is as above and ξ is smooth on the compact window. To see this, work first in a compact product region containing the nonzero test, enlarged within positive z and the original window. The form is bounded there by (15). Gevrey-2 tests are dense in the first factor by smooth approximation with the displayed bumps. Smooth tests are dense against the finite transverse and mass measure, including singular mass measures. If every product expectation vanished, polarize first in f at fixed ξ, then in ξ with the two f tests fixed. All matrix elements on a dense tensor-product span would vanish. Normalize ξ without changing nonvanishing.

In the laboratory take the packet V_Q prepared from ξ ĥ by the restricted l_Q above. Undo the boost. Its limiting coefficient in the rest variables is ξ f(z), since σq_lab/Q = z−(E−σq)/(2Q²). On the support of f in this expression z stays in a fixed compact subset of (0,∞) for large Q, as E−σq=(m²+|k|²)/(2z). The convergence therefore holds in every fixed energy weight. The filtering error remains negligible after the inverse boost since an energy weight of order n grows at most by Q^n. Using (15) in this frame proves

    Q^{−2} ⟨V_Q,T₀₁(0)V_Q⟩ → ⟨v,B_σ v⟩ ≠ 0 .

Choose a fixed large Q and a sufficiently small even-time test O as in §9, so M=⟨V_Q,O V_Q⟩≠0. If N is the norm of ξ ĥ, translation covariance and the slit inclusion imply

    D_{d/2}(V_Q) ≤ N ‖l_Q‖₁ D_d(w).

The integral may be approximated in the physical weighted norm by finite translation sums. Their exterior estimates use translated raw tests contained in the d/2 exterior. One may use the common Hilbert extraction closed under those countably many shifts, or use ordinary finite sums with a small fixed approximation error absorbed in M. Equation (14) now gives for the individual normalized packet

    D_d(w) ≥ |M| / [2 N ‖l_Q‖₁ (B_ε ‖Y‖+‖O^*V_Q‖)] > 0             (18)

with ε chosen as in (16). All costs are finite at each fixed window. The one-slice approximants and physical test fixing the bound can be chosen independently of any attempted raw exterior reconstruction. This conclusion requires neither an absolutely continuous spectrum nor a state-dependent modification to the Wilson probability.

Equation (18) is a strict, mass-window-specific loss. It can be far smaller than the O(1/L) energy of the normalized state. The coefficient norm in (17)–(18), the degree of boost needed for the nonzero local form, and the cost of bounded approximations cannot be treated as uniform when the mass approaches zero. No positive spectral edge follows from strictness alone.

## 11. Narrow mass windows can beat the mean-energy scale

In the free comparison the joint prediction loss can be smaller still. Retain the hypotheses of §§5 and 7 with 0<Δ≤1. Then

    1−‖(P⊗P)w‖² ≤ C_{d,h} Δ(1+log(1/Δ))/L .                      (19)

In fact the convolution proof of (7) for arbitrary q₁ also gives |U(q₁)|²≤C(1+d|q₁|) on d|q₁|≥1. In scaled units the cost is the integral of a squared Schwartz kernel centered at q₁ against the energy e, bounded by C(1+|q₁|). Together with (7) this gives a global bound C(L^{−1}+d e₁). If b(κ₁,κ₂) is the measure of the allowed relative rapidities imposed just by the interval of m², Cauchy over that support bounds the squared first-slot error by the integral of

    C b(κ₁,κ₂) (L^{−1}+d e₁) |w|² .

The set can have two components. Its measure does not depend on the partner rapidity. Bound e₁ by the total energy before taking the conditional angular average.

For clarity, b≤C√Δ μ₀/√(r₁r₂) from §7 already gives O_{d,h}(√Δ/L). For the stronger estimate let δ be the actual relative rapidity and n the rest-frame direction in §5. In the frame before the longitudinal boost,

    r₁r₂ |sinh δ| = |q₁ e₂−q₂ e₁| = m μ |n₁|/2,
    μ=√(m²+|k|²).

For |n₁|≥C₁√Δ, with C₁ large enough, the allowed cosh interval length is at most (cosh δ−1)/2. Indeed cosh δ+1≤C μ₀²/(r₁r₂), so cosh δ−1=sinh²δ/(cosh δ+1)≥c μ₀² n₁²/(r₁r₂). Over that allowed interval the positive inverse hyperbolic cosine has derivative bounded by C/|sinh δ|. Thus b≤CΔ/|n₁|. For |n₁|<C₁√Δ and Δ small, both r_i are bounded below by c μ₀ because the angular zeros stay away from the equator. There b≤C√Δ. Integrating both estimates over the sphere gives CΔ(1+log(1/Δ)), uniform in the total momentum and the occupied total mass. Larger Δ use the first estimate and integrability of the angular inverse square roots. The second slot obeys the same bound. The mean energy O_h(1/L) now proves (19).

The same angular estimate in §7 improves the last term of (10) to CΔ(1+log(1/Δ)). For fixed profile and window scale the normalized energy is also bounded below by c_h/L. Consequently a narrowing window can make the squared joint loss arbitrarily small even relative to this energy. This is a reason to track the dependence on mass width in any proposed Wilson comparison.

## 12. A mass-resolved bound when the two exterior measurements recede

The failure of exact masswise orthogonality at fixed slit width leaves a useful consequence of §4. Write Π_D for projection on **all** raw spatial links at ordinary time zero in |x|≥D, including the spatial antipode in each finite volume. For every fixed stress packet v with a Schwartz Fourier preparation separated from energy zero,

    ‖Π_D J₀ v‖ ≤ C_{v,N} D^{−N}                  (D large, each N).  (20)

This applies to the actual normalized tilted packet w at every fixed positive mass window for smooth compact ξ away from k=0, including the full unbounded longitudinal momentum profile ĥ. In particular neither an additive decomposition nor a growing product partition enters (20).

Take the positive-energy Fourier test for each tensor component with reflection sign σ. Extend it to negative energies with parity −σ, first cutting away a smaller neighborhood of zero. The positive-energy vacuum vector is unchanged. For the tilted packet one can use the smooth polarization inversion on the support of ξ(s,k), with s=E²−|p|², multiplied by ĥ(q). The inverse powers of m and μ are harmless at fixed window. Every derivative grows at most polynomially in q before the rapid profile factor. Since |E| is comparable to 1+|q| for large |q| there, these are Schwartz tests in all variables. The parity extension is allowed even though each tensor component may use a different coefficient.

In spacetime multiply the inverse tests by a smooth cutoff equal to one on a ball of radius c' D and supported strictly inside |x|<D/4 and |τ|<c D, preserving time parity. The resulting vacuum vector is orthogonal to the joint exterior by §4. The lost tail is O_N(D^{−N}) in every fixed Schwartz seminorm, hence also in the vacuum norm by temperedness. This proves (20) by taking the mesh and volume limits for each D, with approximants to the actual cut vectors taken by isometry. Momentum and test profiles are fixed before D increases.

By density, for every fixed vector in the positive-energy single-stress subspace one has ‖Π_D J₀v‖→0, without a rate on general vectors. More explicitly, heat-padded stress vectors with their energy-zero component removed may first be cut to E≥δ and approximated by smooth positive-energy tests there, then δ sent to zero in the spectral norm. This includes arbitrary transverse and invariant-mass profiles in the occupied windows. If a sequence of L²-bounded readings is approximable by such receding exterior data then its overlap with every fixed such packet vanishes. The conclusion also holds for a bounded signal with arbitrary joint dependence on both ends that is approximated by **one** reading on that raw exterior. A release of the complete perpendicular wall as additional common information is not covered.

The fast rate for a fixed smooth packet can have a large coefficient transient as the selected masses decrease. For instance selecting a narrow window of s at large q requires resolving an energy width of order the s width divided by |q|. Equation (20) applies with the full mass filter because the allowed real-time diameter grows after the packet is fixed. It does not repair the fixed-diameter Maxwell obstruction.

## 13. Receding joint exteriors with a time collar

There is a variant when the distance can grow with the returning size. Let D=D(R) tend to infinity with D≤R/4. Allow the raw measurement F on **all** links of |x|≥D and |t|≤T=T(R), with both coordinates read by periodic distance. Require

    D / [(1+T) log R] → ∞ .                                      (21)

The mesh limit is still first at each specified R. For the one-sided collar −T≤t≤0, every fixed positive-energy stress vector has vanishing projection on these data. The same holds for the reflected collar using the reflected preparations. For a two-sided collar of fixed T the comparison with the normalized soft slit incurs at most the ordinary time-shift error of [localization (L11)](low-mass-localization.md). In particular for the chosen unit packet it gives squared projection at most C log(2+T)/L in the physical upper limit. T may grow after that limit with log(2+T)=o(L). This argument does not give the same assertion when a complete fixed spatial wall at all times is among the observations.

First suppose |F|≤B fixed with ‖F‖₂≤1. For a central stress at a fixed spatial point, the two diagonal distances to the allowed observations are at least D−T−O(1). The argument of §§2–3 gives a disk |t|<cD through the seam with log upper bound C R⁴+log(2+B), using the single reference pressure. Keep b in (2) fixed independently of D and use the mesh limit before varying R. Here the two orderings are analytic continuations of the actual mixed values. F itself need not have definite time parity. On the part of this disk with |Re t|≥T+1 the bound is a uniform constant, by ordinary temporal reflection on a plane outside the F band and with a fixed positive clearance from the stress. The Hilbert–Schmidt comparison uses the unmarked normalization Z and the OS norm of F on that side, bounded by its ordinary unit norm. The reflected stress pair is uniformly bounded for separations at least a constant and at most R/2 by the fixed-cell bounds. One can shrink c once.

In the rectangle |Re t|≤T+1, |Im t|≤cD/2 use subharmonicity of the log modulus. At points with |Im t|≤cD/4 the harmonic measure of the horizontal sides is at most C exp[−c' D/(1+T)]. For example dominate it by a fixed multiple of cos(π Re t/(4(T+1))) cosh(π Im t/(4(T+1))) divided by its hyperbolic factor at the top. This majorant is nonnegative on the vertical sides and at least one on the horizontal ones. By (21) the product of this bound and C R⁴+log(2+B) tends to zero. Together with the ordinary bound outside the rectangle this supplies a uniform bound on |t|<c'D. The derivative on a smaller disk is therefore O(1/D). There is no assumption of time analyticity on the raw measurement.

For the collar on the negative side of zero, use T as its absolute width in the preceding comparison. A pairing of the raw test with the difference of two strictly positive-time stress preparations at the same spatial point equals the actual mixed difference by the two-cut Markov identity, followed by one-slice closure where required. It tends to zero by the derivative estimate. For unbounded measurements of norm at most one truncate at fixed B, remove the tails by bounded approximation of the two padded preparations as in §3, and then increase B. The differences span the positive-energy stress space by the spectral theorem, since I−exp(−hH) has dense range there for h>0. This proves the claimed projection bound by duality. The estimates are uniform over all unbounded test sequences of unit norm in this order of limits.

For the symmetric collar and a fixed T, first move the raw cut realization to time T+1. Relative to that slice the observations are one-sided, still obeying (21). The displaced prediction consequently has limiting projection zero. The squared difference from the original prediction of the same state is 2⟨v,(1−e^{−(T+1)H})v⟩ by the translated Gram identity, which has the stated bound for w. This last step requires no rate of convergence in (21) for changing packets. A time window of order R or a wall through the packet would invalidate the geometry.
