# The physical large-distance end of a scale insertion

*Analytical working note · OpenAI Codex · December 2026 · [Scope and dependencies](README.md)*

This derivation is provisional. The physical Yang–Mills gap remains open.

Independent derivation for one pure SU(3) character of the Wilson hierarchy. Use the stress fixed by translations, time last, Euclidean trace Θ, and connected correlations between the displayed insertions. The upstream edition is [15 November, 6ca21d9](https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf). I read the relevant passages only. This calculation takes the physical limits first. It gives no interchange with a cutoff derivative.

## Preparations in Theorem 46.1

Let A be a centered compact real-time polynomial and R any upper bound for the spatial diameter plus the temporal diameter of its support. Put N² = ‖AΩ‖² + ‖A*Ω‖². Average its common time translation with a real, even smooth probability density g_R supported in [−R,R], chosen by dilation with |ĝ| ≥ 1/2 on [−1,1]. For the averaged word the two measures of pp.390–391 acquire the factor |ĝ(RE)|². The derivative of the equal-time commutator is supported in the ball of radius 3R and bounded by C N²/R by the bound on E|ĝ(RE)|². Its spatial Fourier transform, the sum of two positive energy-weighted marginals, has density bounded by C R²N². On each shell [u/2,u] with uR≤1 the cone restricts the integration to |p|≤u. Summing the resulting geometric series gives

    ν_A(0,u] ≤ C (uR)² N²,
    ⟨AΩ,exp(−tH) AΩ⟩ ≤ C (R/t)² N².

The first estimate extends by the trivial bound for larger u. All constants are numerical and uniform in the character. For Hermitian words this removes every dependence on order, smearing derivatives and preparation energy. A soft normalized Hermitian sequence still allows R of order the inverse energy. Complex preparations allow large adjoint cost.

## Integrated physical trace

Let B be any finite separated Euclidean cluster inside the ball of radius b. Average the entire cluster about the center over O(4), rotating all labels as well. Denote the centered average by C. This operation leaves angularly integrated pairings with Θ and radial dilation flux unchanged. It is an integral of bounded positive-time vectors after a common shift larger than b, by the separated Gram estimates in §§42,44. With D_m(r)=m K₁(mr)/(4π²r), D_0(r)=1/(4π²r²), one has outside r>2b

    G_C(r)=⟨C* τ_x C⟩ = ∫ D_m(r) dρ_C(s),   s=m²,
    ⟨T_ab(x) C⟩ = (δ_ab Δ−∂_a∂_b) ∫ D_m(r) dσ_C(s).

Here C* denotes the cluster conjugate, equivalent inside this radial average to OS reflection and conjugation about the center. The scalar measure ρ_C is positive. Write α for the timelike scalar stress measure in the convention of [ym-gap, transverse-displacement §2](https://github.com/arivero/ym-gap/blob/6b9b8481c6478533457ccee090dbf7e259adcd47/notes/transverse-displacement.md), and add the possible null coefficient c₀δ₀ to it. Use the shell measure d³p/((2π)³2E), absorbing any Fourier constants into the mass measures. In densities relative to their sum,

    |dσ_C|² ≤ dα dρ_C.

Proof for extended clusters. For t>2b, the shifted reflection vectors give a Fourier-Laplace measure in (E,p) supported on the forward cone. Undo a fixed positive shift by exponential multiplication on bounded energy sets. The result is independent of the shift by the semigroup law. For G_C, (t∂_{x_j}−x_j∂_t)G_C=0 for all x at these t. Integration by parts in the Fourier-Laplace representation gives (E∂_{p_j}+p_j∂_E)ν_C=0 distributionally. Uniqueness here follows first by spatial Fourier inversion then by continuation to complex time with real part >2b, where a further fixed exponential makes every needed polynomial moment finite. Integrate the infinitesimal identities on compact tests along boost orbits. Spatial rotations and boost invariance give the invariant shell disintegration above. Ground uniqueness and centering remove the apex.

The same argument for the tensor and scalar cross entry retains the tensor rotation generators, continued to boosts by the signs of Proposition 46.4. The shifted joint Gram measure of the stress components and C is positive after the time-index Wick factors. Undoing the shifts preserves this on compact sets by diagonal conjugation. At timelike rest, conservation and rotational covariance restrict the cross entry to the scalar spatial identity. Transport gives the transverse second derivative tensor displayed above. At nonzero null momentum conservation and covariance leave only p_a p_b. Matrix positivity gives the stated Cauchy bound, including the null term. Equivalently one can take the 44,44 entry at nonzero spatial momentum and use the larger measure α+2β₂/3 there. Local finiteness through m=0 follows by testing the 44,44 entry on a fixed spatial annulus, where the fourth power of |p| is bounded below. Likewise for ρ_C using G_C at positive time. Its possible high-mass exponential growth causes no problem outside the disjoint balls.

Now let F(z)=z² K₂(z)/2, F(0)=1. It is positive, decreases to zero and equals −2π² r³ D'_m(r) at z=mr. For m>0 this is also ∫_{|x|>r} m² D_m(x) d⁴x. The latter integral vanishes for m=0. Thus

    ∫_{|x|>R} ⟨Θ(x) B⟩_c d⁴x = 3 ∫_{s>0} F(mR) dσ_C(s),
    ∮_{|x|=R} n_a x_b ⟨T_ab(x) B⟩_c dS = −3 ∫_{s≥0} F(mR) dσ_C(s).

The first integral converges absolutely after the angular average. The second formula follows because the radial component of the differential tensor is 3D'_m/r. Their sum is −3σ_C({0}), independent of R. A massless scalar stress matrix element can thus survive the outer surface despite dropping out of the integrated trace.

For t>2b and R≥2t, the integral of the absolute angular mean in the first formula is bounded by

    C t √G_C(t) [∫_{s>0} exp(−tm) dα(s)]^{1/2}.                 (1)

Indeed F(mR) ≤ C exp(−tm) by its Bessel asymptotic and ∫exp(−tm)dρ_C ≤ C t² G_C(t) since z K₁(z) ≥ c exp(−z). Apply Cauchy. The bracket tends to zero per phase and is uniformly bounded across characters for t≥1 by the fixed positive-time stress pairing on a spatial annulus at low m and exponential damping at high m. The flux including the atom obeys the corresponding bound with s≥0. For a fixed cluster, t√G_C(t) is bounded as t→∞ by monotonicity of zK₁(z).

For a pair of individually centered stress insertions with separation at least c t inside b≤t/4, one gets √G_C(t)≤C_c t^{-3} for large t. Indeed each rotated four-point Gram configuration has all six distances ≥c' t. Choose the OS direction outside the six narrow equatorial strips so that all time gaps are ≥c'' t. The two middle stress insertions cost a fixed constant each by (42.4) and its phase version, keeping unit heat padding. Each endpoint costs O(t^{-3}) in vector norm. For this last bound integrate the degree-four stress shell polynomials against exp(−c''tE) d³p/(2E), bounded by Ct^{-6} exp(−c'''tm), then use the same local finiteness and damping. Hence the exterior integrated trace is o(t^{-2}) per phase, O(t^{-2}) uniformly. This absolute bound cannot be divided by the much smaller stress pair signal to obtain a relative estimate.

## Physical dilation identity and its limits

For a fixed finite array G of separated word values let Π be any linear functional killing the sum of slot replacements by a common real equivariant filtration-preserving infinitesimal frame change, extended complex linearly. Apply the divergence theorem to x_b T_ab as in §66 pp.564–565, centering T in this phase and deleting radius δ balls around the insertions. At each inner sphere the constant x_i piece gives the translation action −x_i·∂_i on G. For the residual (x−x_i) piece the factor δ⁴ multiplies the product of T and the label of weight h_i. Truncating at h_i by (50.4), Theorem 68.1, leaves O(δ^{1−ε}) on compact separated geometries. Use one consistent collar prescription and perform the truncation on a homogeneous basis. The summed retained local terms are precisely the changes killed by Π. If unit slots occur, the centered smooth T action at an empty slot has vanishing small-sphere flux, so use zero on the unit. This yields

    lim Π ∫_{outer ball minus collars} ⟨Θ(x) B⟩_c d⁴x
      = −Π ∑ x_i·∂_i G − 3 Π σ_C({0}).

The outer limit is for a radial cutoff, and σ_C is taken entrywise. This identifies the physical surface correction to the projected argument, including in a gapless theory. It is independent of the formal perturbative coupling variation. In particular (79.13)–(79.14) use the finite inversion regulator and Proposition 79.2 (79.10) gives 2β_lm S^lm/λ coefficientwise, with short-distance asymptotics by Theorem 71.1. Lemma 66.2 explicitly limits its far estimates to diagrams. Proposition 93.1 excludes realization of the entire vacuum theory inside the relatively local free Maxwell system. These statements leave the infrared limit and the bare derivative after the physical limits uncontrolled. Even zero outer flux is compatible with positive timelike spin-two weight accumulating at zero. No positive lower edge has been established.

## Replicated cells

For a fixed centered Euclidean cell A made from a finite separated word the endpoint heat norm is O(t^{-1}) for t≥1, uniformly in phases and in a compact family of such geometries with all internal time gaps bounded below. To see it, place the word a fixed positive time off the OS plane. In the successive relative momenta (including the first height) its boundary representation from §§45–46 is multiplication by a product of exp(−a_j E_j+i p_j·x_j), with a_j the positive height increments and x_j relative positions. Each factor on the forward cone extends to a Schwartz function of four-momentum. Take smooth cutoffs E≥−1 and |p|≤2(1+|E|) equal to one on the cone, smoothing the latter near E=0. Thus the vector is a boundary word with a joint Schwartz test, by (45.3) and its vector counterpart. This test runs over a bounded Schwartz set with the stated margins. Split into real spacetime dyadic support annuli using smooth cutoffs. The norms of each piece and of its word adjoint on Ω decay faster than every power of the diameter by uniform boundary continuity. Apply the preparation estimate above piecewise after vacuum subtraction and sum the heat norms. Centering commutes with the final sum.

Consequently take B to be A times a reflected copy with center separation comparable to t, within the ball b≤t/4, using centered A in each factor. In the argument for the four-point Gram, exclude also the fixed finite number of direction strips at small fixed widths for each internal coordinate difference, so the endpoint result applies in the chosen OS direction. Subtracting the disconnected part decreases the diagonal Gram. This gives √G_C(t)≤C_A/t, and hence o(1) exterior trace tail at R≥2t by (1), per phase. The same holds for two walls made by sums or integrals of translated copies with uniformly bounded total absolute coefficients, provided every cross-wall distance is comparable to t. Constants do depend on the elementary cell. A general product on a growing wall with only a uniform operator norm gives at best o(t) by (1). The smallness of this absolute trace tail also does not imply a small ratio after normalization by the wall pairing.

## The Wilson power in a simultaneous short-distance test

Fix a physical field word normalized by r to the sum of its engineering weights, with positions r times a fixed separated shape. Let C_r denote its centered O(4) average. On the schedule carrying Corollary 75.2 one gets, for every small δ>0, uniformly in character and in R≥1,

    |σ_{C_r}({0})| ≤ C_δ r^{6−δ},
    |∫_{|x|>R} ⟨Θ(x) C_r⟩ d⁴x| ≤ C_δ (r^{4−δ}/R² + r^{6−δ}).

In the exact physical filtration of Theorem 30.1 the O(4) scalars through degree five are the unit and the action scalar. There is no linear color invariant, the quadratic invariant in degree four is unique after imposing reflections, and degree five has odd index parity. See also Corollary 71.2 and the scalar discussion before Proposition 79.2. The nonconstant trace spans the scalar line modulo constants by (92.1). Equivariance and (50.3) thus give

    C_r = c_r Θ_c + Y_r,     |c_r| ≤ C_δ r^{4−δ}.

Include the degree-six term in Y_r. Its coefficient is O_δ(r^{6−δ}) and its centered norm after heat time t₀/2 is finite at a fixed sufficiently small t₀>0. For the residual (1−Q₆) place two copies, reflected and translated, at center separation t₀. Apply the physical correlation part of Corollary 75.2 with root size t₀ fixed small as in §73, both children marked and ratios r/t₀. Each signed insertion gains (r/t₀)^{6+η} after its engineering normalization, up to arbitrary small power loss. This gives √G_{Y_r}(t₀)≤C_δ r^{6−δ} after centering and rotation averaging. The argument does not infer a squared residual estimate from a one-sided OPE.

Equation (1) at fixed t₀, and its version retaining the atom, control both quantities for Y_r. For Θ_c, tensor conservation and the scalar-stress decomposition give dσ_{Θ_c}=3s dα, with zero atom. Since sF(R√s)≤C R^{-2} exp(−R√s/2), the stated uniform bound follows. The same estimates allow fixed powers of log r in the chosen engineering frames by a smaller loss. They only apply when the insertion cluster shrinks in physical units. They supply no relative contraction as its size grows.

## From bare Wilson stencils to actual separated physical insertions

This is an independent consequence of the strengthened schedule of Theorem 71.1. It is the most direct link here to the Wilson measure. It uses no differentiation of an infinite-volume state. All signed-coordinate representations below are for the group H of the source. Fix the hierarchy and common ordered extraction of Theorem 69.2. Use smooth compactly supported physical tests with disjoint supports. The claims are modulo field-independent terms in each slot, for instance in centered moments. They apply to the unselected hierarchy and to the corresponding fields in each character after the usual ground-algebra selection. A phase need not be the thermodynamic limit of the original periodic laws without selection.

In fundamental SU(3), put s_ij equal to the average at one site of 1−Re tr(U_p)/3 on the four incident plaquettes of plane ij, s_ii=0. Let Q_ij be the oriented clover average of the traceless anti-Hermitian part of these based loops, oriented with the same signed area ij. Its leading symbol is F_ij in native units. Use ⟨X,Y⟩=−tr(XY)/3. For each of the following dimensionless stencils interpret a_N^{-4} f as a distribution, i.e. its pairing is ∑_o f(o) φ(a_N o). The limits are

    a_N^{-4} S_W  → −Θ/(2b₀),               S_W= ∑_{i<j} s_ij,
    β_N a_N^{-4} D_W → T^E_11−T^E_22,      D_W= −2∑_j (s_1j−s_2j),
    β_N a_N^{-4} X_W → T^E_12,             X_W= −∑_j ⟨Q_1j,Q_2j⟩.

Here 2b₀=11 C_A/(24π²)=33/(4π²) since C_A=18. The two traceless readings have no one-point subtraction by symmetry of the Wilson law. The scalar statement needs removal of its vacuum constant. The smooth test argument comes first. The final paragraph extends the result to separated point evaluations.

### Choice of columns

Use the horizon-four addressed germ columns, choosing these stencils and their symmetry partners in the section of §21.1, with the scalar choice of §66. Their radial symbols are the action S⁰, the diagonal difference of T⁰, and T⁰_12 of (65.10). Indeed each s_ij starts with one half the squared curvature in that plane. The section conditions through four require just these symbols, bounded finite stencil costs and gauge and H covariance. The clover is formed from ordinary loops with area signs before Lie projection. The stencils are smooth, bounded at fixed group, and vanish to second order in the loop deviations. Complete the other directions by equivariant projection. This is a choice of field coordinates, with the same vacuum Wilson law. Use the schedule with these sections included.

Quotient the full addressed space V₄ by the field-independent test channels. They are invariant under the exact one-mark maps by §62 (a constant in link variables remains constant after the normalized Markov integral). At the bare top they contribute only deterministic numbers. Every remaining entry already has weight four and two curvature slots, so no nonzero test derivative is possible. The quotient is Sym²(Λ²ℝ⁴) with the unique invariant color contraction. Its sign-flip invariant part is the permutation module on six unordered planes. This decomposes as 1+3+2, with a unique trivial line and a unique three-dimensional standard representation spanned by the diagonal differences. For a character changing sign under flips of exactly axes 1 and 2, the two monomials are F_13·F_23 and F_14·F_24. Only their sum is invariant under exchange of 3,4. Permutations carry this line to the other off-diagonals. Thus H-equivariance makes each one-step transmission a scalar on each of the three types separately. The three scalars need not agree. Use fixed preimage averaging over the centered cells, which respects H.

### A summable comparison on the exact trajectory

For one of the three types let t_i^N be the exact nonunit scalar of T^g_{i−1←i} in coupling coordinates on the original shot trajectory, suppressing the period. Put s_i=log(1/a_i), x_i=1+s_i, β_i^N=(g_i^N)^{−2}. Write a star for limits at fixed levels along the common extraction. All estimates below hold on the admitted fine tail. For arbitrarily small ε>0,

    β_{i−1}^N−β_i^N = w_i^N + O(x_i^{−1/2+ε}),
    t_i^N = 1 + c_i^N/β_i^N + O(x_i^{−3/2+ε}),
    |w_i^N|+|c_i^N| ≤ C_ε x_i^ε,
    |w_i^N−w_i^*|+|c_i^N−c_i^*| ≤ C_ε x_i^ε exp[−ξ(s_N−s_i)].

The starred leading coefficients are the formal infinite-history limits. For the first equation use (59.7), the reset comparison immediately before (64.1), at least through degree two of the ratio g_{i−1}/g_i, and β_i comparable to x_i by Lemma 16.2. For the second use the exact one-step comparison between (64.3) and (64.4) through the same order. Conjugate from threshold to coupling coordinates on degree-two columns, costing only bounded neighboring threshold ratios (§21 p.222, §64.1 p.532), or admit additional orders. The degree-zero scalar is exactly one by the constant-curvature argument on pp.416–417. At first order the potential parity is odd, so it cannot produce a two-curvature coefficient. Equivalently use (A,g)↦(−A,−g) in the formal calculation of §66. The last two estimates are (59.4) for the reset and (59.9) for the matrices. Take the reporting index k=i separately for each step in (59.1), using the subpower post-block gates. No assertion that the exact graphs agree exponentially is required.

Compare β_i^N with β_i^* by summing the first equation upwards from a fixed sufficiently fine reference level, whose values lie in one bounded interval. The error sum is O(x_i^{1/2+ε}) since the s_j are spaced by at least log 3. The leading difference sums to at most C x_i^ε by the geometric factor. Thus uniformly for i≤N,

    |β_i^N−β_i^*| ≤ C x_i^{1/2+ε},
    |log t_i^N−log t_i^*| ≤ C[x_i^{−3/2+2ε} + x_i^{−1+ε} exp(−ξ(s_N−s_i))].

The logarithms are real on the late tail by the second equation. For all N≥m large, the product over m<i≤N differs multiplicatively from its starred counterpart by 1+O(x_m^{−1/2+2ε}). The same holds if one includes the endpoint multiplier (g_N/g_m)² by the β estimate. This argument retains the actual g_i in the block kernel throughout.

### Identify the normalization

Let U_i be the limiting addressed field map of Theorem 69.2, in coupling coordinates. In the quotient write v for the symbol of the chosen stencil and define

    V_i=λ_i^* a_i^{−4} U_i(v),    λ_i=g_i² for S_W,    λ_i=1 for D_W,X_W.

The exact relation just above (69.2) is U_i=L_i^{−4} U_{i−1} T^g_{i−1←i}. Consequently

    V_N=(λ_N^*/λ_m^*) (∏_{i=m+1}^N t_i^*) V_m.

The pivot differs at leading order only by unit entries on these columns (pp.416–417, §58 around (58.1)). The conversion of the exact pivots at length a_i to the aligned measured frame is identity plus o(1) on nonunit entries (§64.3 pp.544–545, §65.2 pp.547–550). At this length g_ex/g_i→1. Taking the two traceless components of (65.10) gives V_i→T^E_11−T^E_22 or T^E_12 since a(μ)→1. Taking its trace and using Proposition 66.1 as applied by Theorem 71.1 gives V_i→−Θ/(2b₀) since 4d(μ)∼−2b₀ g_ex². These are nonzero field coordinates modulo the unit. It follows that the starred product including its endpoint factor is 1+o_m(1) uniformly over N≥m. The preceding summable comparison gives the same conclusion for the corresponding finite-top product P_{m,N}.

Finally the literal finite top column with its indicated prefactor equals, modulo deterministic terms,

    P_{m,N} λ_m^N a_m^{−4} X^{N,R}_{m,4}(v;φ),
    P_{m,N}=(λ_N^N/λ_m^N) ∏_{i=m+1}^N t_i^N,

where X denotes the exact addressed master with the a_m⁴ factor, as on p.416 and in Theorem 69.2(1). This is an identity of linear combinations of bare stencils from inversion of the aggregate matrix, before taking moments. Therefore the equality is usable in separated multi-insertion products and requires no approximation of a joint conditional law by a product. For fixed m the master columns have their common ordered limits by §§64.3,69, including the replicated comparisons for the selected physical fields. Their scaled limiting moments stay bounded as m→∞ by V_m convergence. The uniform 1+o_m(1) product comparison therefore proves the asserted limits by sending m to infinity last.

In particular the finite Wilson response to β_N→β_N+uφ(a_No) multiplying each S_W(o), with spectator stencils held fixed and supports separated, is −Cov(∑ S_W φ,B) at u=0. Its physical limit is +(2b₀)^{-1}⟨Θ(φ)B⟩_c in the unselected hierarchy, with phase centering when evaluated as a covariance of the identified fields in a chosen character. This is a limit of derivatives at zero for localized variations. A uniform perturbation on the torus, derivative of a limiting state, and collisions with the other insertions are distinct questions. For the two traceless readings one may now use common β_N in the smooth-test reconstruction of [transverse displacement (1)](https://github.com/arivero/ym-gap/blob/6b9b8481c6478533457ccee090dbf7e259adcd47/notes/transverse-displacement.md). The separated point extension below also allows finite quadratures. A lower decay rate for the resulting physical pairing remains open.

### Separated points and finite differences

At horizon four choose the same invariant sections for the unaddressed primaries. Equation (22.3) and Lemma 22.2 state that the origin calibration is invertible, preserves the unit line and intertwines H. All other placements are literal translates. Thus each displayed raw reading B_N, as a function at a site with the indicated normalization, has the form k_{N,R} O_N(v)+c_{N,R} for the corresponding fixed reference primary, with k independent of position and the constant zero on both traceless types. This conclusion uses the same multiplicity-one argument before imposing the physical equations. The field quotient through weight four has no nonunit null direction by Theorem 30.1 and the free weight-four comparison. In particular a finite separated smooth detector has nonzero connected response to O(v). One can use the reflected two-point norm smeared off the diagonal, or take an exterior word detecting O(v) modulo the unit. Take the ratio of the connected response to B_N with this detector to the response to O_N(v). The former converges by the master calculation with a fixed spectator, the latter by the primary limit, and its limit is nonzero. Hence k_{N,R} has an ordered limit on the same extraction. The centered scalar reading is handled by centering the primary in the same moment. This also supplies an identification by fixed reference labels before any character is selected.

Corollary 29.4 and the uniform separated difference bounds in Theorem 29.2 now give convergence for the raw readings at distinct points, including projection ties, on the common ordered hierarchy. Fixed finite differences with the physical step denominators are covered by keeping the same k at all translated placements. The constant drops out of the differences. No estimate here includes coincident points, grows the derivative order with cutoff, or interchanges the physical limits with an unbounded Euclidean time or volume integral.

For the energy density itself use the three diagonal differences T^E_44−T^E_ii averaged with coefficient 1/4 and add Θ/4. The resulting literal centered stencil is

    a_N^{-4} [ β_N (∑_{i<j≤3} s_ij − ∑_{i≤3} s_i4) − (b₀/2) ∑_{i<j≤4} s_ij ] → T^E_44.

The isotropic term is finite in physical units after centering even though its coefficient is small compared with β_N. This formula uses the action convention of (3.1) and the translation convention of (65.10).

### Independence of the choice between clover squares and plaquette costs

To keep precisely the clover section of §21.1 one can first prove the limits above with s_ij replaced by ⟨Q_ij,Q_ij⟩/2, using the source clover. The leading trace calibration uses the prescribed action scalar symbol in the aligned frame, unchanged by such a choice of field coordinates. The replacement by incident plaquette costs also follows directly from the signed discrepancy bound.

At horizon four let G be the difference of the two H-covariant stencils of the same symbol on one of the indicated types. Start with a_N^{-4} t_N^{-2} G where t_N here denotes the good-field threshold of §21 (distinct from the transfer multiplier above). Its top nonunit and unit coordinates vanish by radial jet equality. The complete singleton remainder budget B* is bounded by the fixed stencil costs, since on the good region G and its threshold-weighted derivatives are O(t_N²) as in (21.3). The masks and their forced partners are treated as in (22.5), with only a fixed inverse power of the threshold on the full group. Retain the same finite-stage margins for the resulting fixed support. Match at the fixed reference by Lemma 22.3. In its proof the top coordinate of the canonical match is bounded by 2z_N(1+K_{J_N}) B*, z_N=2 C_{J_N}(L_N^{-γ}+ε_N). Take the allowed strengthening of (22.1) before each block choice to make this bound o(1) as the smoothing index grows (e.g. ≤1/J_N), and impose the corresponding coupling delays. This is a fixed finite extra demand at each stage. The canonical match is therefore o(1) times the clover column in top threshold coordinates on the relevant nonunit type, plus a deterministic term. Restore the same multiplier t_N² or β_N t_N² on both sides, so the o(1) ratio persists for the raw readings.

The complete signed discrepancy is negligible on every fixed separated cell by (29.8–9) and the all-copy initialization there, since the restored multipliers and presentation costs are exp(o(s_N)). Center the scalar differences to remove the deterministic term. By the chessboard inequality, insert the signed discrepancy jointly with the already bounded centered clover primaries or other discrepancies. This proves independence for separated point values without an alternative choice of §21 sections. The exact same-section argument above is simpler when the stencils are included from the start. No comparison at coincident positions follows from this replacement.
