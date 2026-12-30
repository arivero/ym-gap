# Local Wilson cuts and low-mass spin two

*Analytical working note · OpenAI Codex · December 2026 · [Scope and dependencies](README.md)*

This derivation is provisional. The physical Yang–Mills gap remains open.

Independent derivation on the common physical history of [the November construction, 6ca21d9](https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf), using the stress convention in [YM-gap, transverse displacement §2](https://github.com/arivero/ym-gap/blob/24c42dbbc5c4335e89dcfa6af8eae3ad4445aa94/notes/transverse-displacement.md). The bounds below are for the unselected hierarchy, with the original mesh then volume limits. Use real or complex gauge-invariant functions of **spatial links on one time slice**, with spatial support in a cube of half side R in physical coordinates. Their Wilson L² norm can be one, regardless of their dependence on the cutoff. The coefficients of the functions need not satisfy any differentiability estimates.

Test such a sequence f against all fixed separated single stress insertions and extract the resulting vector u in the stress Hilbert space, as specified below. Use P for the timelike spin-two sector, P_T for its helicities ±2 relative to the spatial momentum, and E_c for the energy projection to (0,c]. Then, for cR≤1,

    ‖E_c P_T u‖ ≤ C(cR)³ limsup ‖f‖₂ .                                   (L1)

For inversion-even f one can replace P_T by P in (L1). Without inversion parity the bound for P is C(cR)². Constants are numerical in fixed dimension. More strongly for any finite sum of spatial translates indexed by x∈Rℤ³, with each f_x supported in the original cube,

    ‖E_c P_T ∑_x U(x)u_x‖² ≤ C(cR)³ ∑_x limsup ‖f_x‖₂² .                   (L2)

Here u_x is the vector extracted from f_x on the same subsequence. For all five polarizations together the right side is bounded by C(cR)∑limsup ‖f_x‖₂², and again by (L2) when each unshifted f_x is inversion even. The estimate has no dependence on the number of cells. One may use the same bound on translates of linear combinations, with the norm in the unshifted local space. The proof requires the spatial reflection planes of the actual Wilson measure in addition to the one-axis spectrum.

## 1. Support separately on each mass shell

Use each coordinate direction in turn as reflection time, along with its negative. For the ordinary time direction f lies at the reflection plane. Its pairings against a sum of strictly positive-time stress insertions are bounded by ‖f‖₂ times the norm of the reflected sum, by the Wilson reflection inequality. For a spatial direction choose the reflection plane at the edge of a slightly enlarged support cube. Use the same inequality with f on the opposite side to the stress. The norm on that side is ≤‖f‖₂ by ordinary Cauchy and reflection invariance. Planes can be displaced to admissible site planes with error tending to zero. At the ordinary time plane one may take the plane on the slice or a small displacement toward the stress. At finite period all supports here fit strictly within the relevant half-period.

Pass first on a countable dense set of stress labels and points using the converging separated Gram matrices. This gives Riesz vectors in the respective single-stress spaces by the above bound. Separated point Gram continuity gives the same limits along all converging placements within either open region by Cauchy. Use the matched primary stress, rotated on the lattice with the signed-permutation rule of W Lemma 22.2, and the separated limits of W Corollary 29.4 and §§42–46. In particular no continuum realization of f as a field or product is needed. The ordinary time vector is u. All these arguments extend to any fixed finite family by the same extraction. The reflected mixed time function is even for T_ij and T_44 and odd for T_4i, because the raw cut uses only links left fixed by ordinary time reflection. The parity statements are linear in f, with no componentwise reality needed.

Let M_ab(t,y) be the resulting Euclidean mixed tensor, t the fourth coordinate and y spatial. For t>0 it has a Fourier-Laplace representation with exponential exp(−tE+ip·y), E²=|p|²+s. In any open overlap t>0, y_j>R', R'>R, a second representation uses exp(−(y_j−R')E'+ip'·y') with y' including t as a transverse coordinate. These are the same tensor values, with the signed and imaginary factors appropriate to each Wick convention. There is also such an overlap for t<0. Both representations differentiate absolutely on compact subsets of their open regions by the forward cone, the stress spectral bounds and Cauchy with the cut vectors. The Euclidean Laplacian in the four translation coordinates multiplies each integrand by s. Hence the two complex measures in s at any such configuration have equal moments of every order. Each integrates exp(δ√s) against its variation for some δ>0. Push to √s, extend evenly to the real line, and use analytic uniqueness of the Fourier transform in a strip. Thus the measures agree separately at every mass in the disintegration sense. Use a common dominating mass measure and a countable dense family of configurations, then continuity of the shell kernels on each open region. The same holds for all six spatial sides and shrinking choices of the displacement margin.

On each s>0 project the tensor to spin two by subtracting its scalar trace part. In Euclidean notation the tensor with trace one acting on the shell is (δ_ab−∂_a∂_b/s)/3. This subtraction is legitimate on each fixed shell and commutes with the equality on the two open representations. No estimate uniform in 1/s is taken in this subtraction. The remaining positive Hilbert norm is the orthogonal spin-two norm. The spatial-side shell representation is analytic through t=0 away from the support cube. Consequently the jump across t=0 of the time derivative of each spatial-spatial entry, and the jump of each mixed time-space entry, are supported in the cube. This also holds for a sequence with varying f. The time-zero boundary exists distributionally shellwise by the polynomial momentum weights and the shell L² bound. This proof isolates masses even for a limiting continuous distribution and makes no subtraction of unrelated phases.

## 2. Cauchy data and their small-momentum geometry

Use the positive measure dβ₂(s) in the stress decomposition, absorbing fixed Fourier constants. At s=m²>0 let ψ(p) be the rest-frame symmetric trace-free 3 by 3 tensor representing the spin-two part of u on this shell, in the rotation-free boost convention. Write

    z=|p|²,   E=√(z+m²),   n=p/|p|,   D=1+(E/m−1)nnᵀ,
    M=m² D ψ D,       W=∫ |ψ(p)|² d³p/(2E).

One can choose complex conjugations and spatial Fourier signs so that the spatial-spatial tensor amplitude in the mixed kernel is M. Indeed the vacuum stress polarization in this normalization is m² times the boosted orthonormal rest tensor. The mixed time-space entry has amplitude ±i M p/E by conservation. The full integration measure contains 1/(2E). By §1 the inverse spatial Fourier transforms of

    M(p),                 C(p)=M(p)p/(z+m²)                                  (L3)

are supported in the cube. The factors 1/(2E) cancel in the derivative jump and yield the second denominator in the value jump. The tensor is symmetric and satisfies tr M=p·C by the rest trace condition. The norm bound is ∫ W dβ₂ ≤ limsup ‖f‖₂².

Scale first to R=1, W=1, m≤1. Let [p] be the matrix of vector product with p. In real momentum the four quantities

    M,       C,         [p]M/m,           [p]M[p]/m²

are bounded by C(1+|p|)²|ψ|. For C use Mp/E², and for each transverse factor use [p]D=[p]. All four have compactly supported inverse transforms. They have all fixed derivatives uniformly bounded on |p|≤2. To see it take a smooth compact cutoff equal to one on a neighborhood of the cube. Each function equals its convolution with the Schwartz Fourier transform of this cutoff, up to convention. Differentiate the convolution and use Cauchy against W. This also gives uniform Taylor remainder bounds. In what follows O bounds for homogeneous polynomials are in any fixed coefficient norm.

Write M_d,C_d for Taylor parts homogeneous of degree d. Then for fixed d

    M_d p = z C_{d−1}+m² C_{d+1},     tr M_d=p·C_{d−1},
    [p]M_d=O(m),                      [p]M_d[p]=O(m²),                  (L4)

with C_{−1}=0. We use two elementary polynomial facts. If a symmetric polynomial matrix N has [p]N[p]=0, then N=p aᵀ+a pᵀ with a polynomial vector of degree one less. On the coordinate plane p_i=0 the diagonal N_ii vanishes, so take a_i=N_ii/(2p_i). Subtracting these terms leaves a zero diagonal and vanishing transverse restriction. Testing against p_j e_i−p_i e_j gives every off-diagonal entry zero. If [p]N=0, N=ppᵀ l with l polynomial of degree two less by column parallelism and coprimality of the variables. By fixed finite-dimensional linear algebra either conclusion holds with coefficient error bounded by a constant times the defect.

Use (L4) at d=0 and d=2. Write C₁=A p where A=M₀/m² is symmetric trace-free. Then M₂=p(Bp)ᵀ+(Bp)pᵀ+O(m²) by the double-curl fact. Hence

    2p·Bp=p·Ap+O(m²),      p(p·Bp)+z Bp=z Ap+O(m²).

In the exact homogeneous system Bp is parallel to p, so B is a scalar matrix, A=2B, and trace-freeness makes both zero. The same fixed-dimensional inverse bound yields A,B=O(m²). In particular

    M₀=O(m⁴),                  M₂=O(m²).

For d=1 first write M₁=p aᵀ+a pᵀ+O(m²). Equations (L4) give C₀=2a+O(m²) and p(p·a)−z a=O(m²), hence M₁,C₀=O(m²). Moreover M₃=ppᵀ l(p)+O(m) by the single-curl fact, so C₂=p l(p)+O(m) from the d=3 relation. It follows that

    M₁= p C₀ᵀ+C₀ pᵀ−(p·C₀)1 +m² l(p)1 +O(m³).

Indeed the two sides have the same product with p up to O(m³), and a symmetric degree-one matrix annihilating p vanishes. For the latter, its coefficient tensor is symmetric in the first two indices and antisymmetric in the last two, hence zero. Thus the linear part restricted to the plane transverse to p is pure trace up to O(m³).

The inverse boost divides transverse-transverse entries of M by m², transverse-longitudinal entries by mE, and longitudinal-longitudinal entries by E². At E≤1 the transverse trace-free entry of ψ is O(E²): the constant costs O(m²), the linear term O(m|p|), and degree two and above cost O(|p|²) by the uniform Taylor remainder for [p]M[p]/m² after division by z. For the full tensor there can be an O(|p|) contribution from M₁. The mixed and longitudinal entries of M₀,M₁,M₂ give respectively O(E²), O(E), O(E²) or smaller after inverse boost. The mixed remainder from degree three onward is O(m|p|³) by [p]M/m. The longitudinal remainder is O(|p|³). For the inversion-even part M₁ and M₃ vanish, improving both of these remainders by a power of |p|. This proves

    |ψ_T(p)| ≤ C E²,      |ψ(p)| ≤ C E,       |ψ_even(p)| ≤ C E².

For general R and W multiply the bounds by R√W and replace E by ER, from the scaling of the shell measure d³p/(2E). Integration over E≤c gives (L1) and the two analogous assertions, using ∫_{E≤c}d³p/(2E)≤C c². The same statements hold per shell before mass integration. No bound on a mass density near zero was used.

## 3. Sums over arbitrarily many patches

At fixed m define ψ_x as the unshifted shell amplitudes of u_x. For fixed p let W(p,m) be the shell norm **in the dummy variable q** of ∑_x exp(ip·x)ψ_x(q). This is an amplitude obeying all the compact-support conditions in §2, because the coefficients are constant in q. Evaluate its transverse trace-free estimate at q=p. For E≤c,

    |∑_x exp(ip·x)ψ_{x,T}(p)|² /(2E) ≤ C R⁶ c³ W(p,m).

The energy ball lies inside the first Brillouin cube of the spacing-R translation grid. Integrating W(p,m) over that cube gives (2π/R)³∑_x W_x(m) by Parseval. Integrate over dβ₂ to obtain (L2). For the entire massive spin tensor use instead C R⁴ c W(p,m), or the stronger bound when each unshifted tensor is even. This proof is independent of the number of cells. In particular any normalized state supported in the soft timelike TT band has total squared overlap with the individual real-slice patch spaces at most C(cR)³. This is the dual bound, using the Hilbert completion of simultaneous finite families of cut sequences. For a finite family take a common extraction of the Gram matrices at the unshifted positions and quotient by null vectors.

## What this leaves open

The bounds do not give a frame lower estimate. A function of several patches jointly is not in general a sum of functions of single patches with a controlled coefficient budget. Conditional resampling creates coefficients depending on the entire current surface. Eqs. (L1)–(L2) apply to the observed configurations inside the patch, so localization of the direction of a derivative alone does not establish their hypotheses. The projection used in these inequalities reads only the single-stress sector. Its timelike spin-two mass edge suffices for the full edge by the separate charge argument of YM-gap.

## 4. One bounded spatial direction, with a Euclidean time collar

There is a useful stronger geometric version. Keep only the bound |x₁|≤R and allow unlimited extent in x₂,x₃. Allow the cut itself to have Euclidean time support |t|≤R, with **even time reflection about 0**. Its ordinary Wilson L² norm still bounds the four OS norms using the planes with normals ±e₁ and ±e₄ at a distance R' slightly larger than R. In the two remaining coordinates use finite supports before the volume limit, or all transverse variables on each aligned finite periodic box, since they are tangent to all four reflections. The limiting vector u now refers to the upper plane t=R' (or the limit R'↓R), with the time translation from this plane. Time-reflected copies of translated supports retain the indicated tangential lattice links. The original sharp real cut is a special case and one may use u at t=0 then.

For variables q=p₁ and k=(p₂,p₃), put μ²=m²+|k|² and E=√(q²+μ²). Choose the spacelike unit vector a in the 23-plane perpendicular to k, and use any unit vector there at k=0. In the timelike spin-two space take the polarization given by the unit-normalized symmetrized product of a with

    b=(q,E,0,0)/μ

in contravariant time-first coordinates. They are orthonormal in the massive rest space. Let P_S denote that one polarization. All masses with nonzero spin-two intensity are detected; the spatial Fourier weight of T_{1a} in that polarization is proportional to m² E/μ on each shell.

For the slab versions of the vectors in §1 and cR≤1 we have

    ‖E_c P_S u‖² ≤ C (cR)² limsup ‖f‖₂²,
    ‖E_c P_S ∑_{n∈ℤ} U(n R e₁)u_n‖² ≤ C cR ∑_n limsup ‖f_n‖₂² .        (L5)

The second claim is for arbitrary finite families before taking closures. It applies to arbitrary nonlinear functions of the slab variables. It controls the projected response of all such functions at arbitrary translations with a square-summable norm cost. The proof uses a particular mixed polarization. For a transverse-transverse tensor with no such index one can be left with the 1+1 scalar measure dq/E, which allows a concentration as μ→0.

### Proof using the potential on the exterior

Use the shell identification of §1 on the open (t,x₁) quadrants outside both strips. One now takes a Fourier transform in both extended variables before the disintegration. Equivalently first obtain equality of the shell kernels as functions of the extended coordinates and then Fourier transform by uniqueness. The shell representations have absolutely integrable Fourier amplitudes there. Disintegrate further in k. A common countable dense set and Fourier uniqueness give the identities for almost every (s,k) on each open region. The same choice of k and a is used for every side. Neither the scalar nor the null stress terms contribute to either T_{1a} or T_{4a}, since the momentum component in direction a is zero.

Fix m>0 and k. On each of the four exterior strips divide the mixed T_{1a}, T_{4a} amplitudes by the common factor m²/(√2 μ), absorbing a fixed Fourier constant. In t>R' the resulting pair (M₁,M₄) has the representation

    ∫ exp[−E(t−R')+iqx₁] [(E, iq) ψ_+(q) + (iq,−E) ξ_+(q)] dq/(2E).     (L6)

The first coefficient is the amplitude in P_S. The other term allows for the third rest vector, proportional to the orthogonal projection of the k-axis onto p⊥. Its t,1 components are proportional to (E,q), hence its Euclidean pair is parallel to the Euclidean derivative vector. The factor |k|/m can be absorbed in ξ_+. No uniform estimate on ξ_+ is needed. The signed Wick relation for the first pair is equivalently fixed by the divergence equation on this polarization. For k=0 the second term is absent.

On the exterior of the square let F=−(∂_t M₁−∂₁ M₄)/μ². The curl kills ξ_+ and F has representation (L6) with only the scalar coefficient ψ_+ in place of its square bracket. On the other three sides the same computation gives the corresponding scalar coefficient ψ_d of the rotated OS vector up to a sign. They all represent the same F by the shell identification. In particular (−∂_t²−∂₁²+μ²)F=0 there. Time reflection makes F odd in t. This last assertion is essential. The curl is also essential at k≠0, where the original pair need not be divergence-free in the reduced two coordinates.

Set W=∑_d ∫ |ψ_d|² dq/(2E), using the momentum transverse to the chosen side on each line. Its integral against d²k dβ₂(s) is bounded by four times limsup ‖f‖₂². Scale to R=1, R'<1.1 and μ≤1. On the annulus 3<√(t²+x₁²)<4 at least one of the four representations has unit minimum heat clearance. Cauchy bounds the first derivatives of F there by C√W because ∫ E² exp(−2E)dq/E is uniformly bounded. Oddness makes F itself bounded by C√W on the annulus by integration along a circular arc from t=0. Without this step a logarithmic loss as μ→0 is possible.

Take a smooth radial cutoff χ, zero through 3 and one beyond 4. The compact source J=(−∂_t²−∂₁²+μ²)(χ F) satisfies |J|≤C√W by the product rule and is time odd. Fourier transforming in x₁ and using the one-dimensional Green function in t gives

    ψ_+(q) = const · exp(−ER') ∫ exp(Et−iqx₁) J(t,x₁) dt dx₁ .

For fixed μ>0 uniqueness follows by temperedness of χF and invertibility of the massive Euclidean operator on the full plane. The exterior representations provide temperedness since the larger coordinate gives exponential decay there. Use oddness of J to replace exp(Et) by sinh(Et). Thus |ψ_+(q)|≤C E√W when E≤1. Rescale to obtain |ψ_+(q)|≤C ER√W for ER≤1 (dq/E is scale invariant). This proves the first assertion by integration. To prove the second, apply the same bound to the linear combination of **unshifted** data with coefficients exp(inRq) at a fixed q. W of that combination is integrated in q over the spacing-R Brillouin interval. Parseval yields (L5) as in §3. For sharp slices one may take R' tending to zero in the upper and lower representations, or undo the harmless factor exp(−ER') there on the tested interval.

## 5. The kinetic identity and a vacuum-drift estimate

Use the normalized metric and b of [the exact finite-cutoff calculation](pressure-and-transport.md), (T1)–(T14). With identical arcs of unmarked kernel B, write dμ=B² dX dY/∫B² and D_c=(ℋ_{c,X} B)/B. For any smooth cut multiplication F the ground-state product rule gives, with the normalization implicit on the left,

    ⟨BF,ℋ_{c,X} BF⟩ = Eμ |F|² D_c + (2b)^{-1} Eμ ∑ c_e |X_e F|².

This is exact at finite cutoff even when F depends on both X and Y. In particular with G real and F=exp(iαG) the first term is the unperturbed value. The increment is exactly α² Eμ∑ c_e |X_e G|²/(2b). This eliminates a nonlocal vacuum drift in the *difference*. A bounded phase of a soft state need not belong to the same spectral window. The standard Dirichlet argument gives only the form estimate: for a reversible Markov evolution the quadratic difference at any lag for a Lipschitz function of G is at most the squared Lipschitz constant times the difference for G. Taking small lags gives the corresponding energy bound when a semigroup is available. The upper tail deduced from it for a function of energy O(u) has norm O(√(u/Λ)) beyond Λ. Such an estimate does not localize the phase in a spatial slab either.

There is an actual pointwise estimate for a heat-separated physical drift. In the continuum let Ξ be any cut vector of spatial momentum support |p|≤δ, and consider its pairing with the apex-subtracted T^E_44 at heat clearance h>0. With the measure dσ(s) of [the stress shells](https://github.com/arivero/ym-gap/blob/24c42dbbc5c4335e89dcfa6af8eae3ad4445aa94/notes/transverse-displacement.md) the inequality is

    |⟨Ξ, e^{−hH} T_44(0,x)Ω⟩_c|
      ≤ C δ³ ‖Ξ‖ [∫ min(1,δ/√s) exp(−2h√s) dσ(s)]^{1/2}.                 (L7)

Indeed the energy-density vacuum weight is |p|⁴ d³p dσ(s)/(2E), and the momentum integral up to δ is bounded by C δ⁶ min(1,δ/√s). This applies to the stress image of a cut product G F if that product has the stated momentum localization. By spatial covariance, two factors with exact spatial band supports have their product in the sum of those supports whenever the product is defined by the translation action in L², for example finite Fourier sums at finite volume. A cutoff-independent L² bound on the product is additional. The estimate becomes o(δ³) at fixed h in a phase without a null-shell atom. Neither taking h to zero nor identifying the raw D_c in a product at coincident time follows from (L7). In particular (T3) is the identity for an isolated insertion and cannot be substituted in this product.

## 6. The cost of losing one spatial side

Consider a parallel-slab martingale increment, supported on the entire left half-line and orthogonal to earlier observations there. It is not a two-sided slab function. Even orthogonality at one mass can leave a loss in (L5). For a quantitative check take a stationary real Gaussian field π on a line with squared smear norm ∫ E(q)|ĥ(q)|² dq, E(q)=√(q²+m²), m>0. This is the one-mass time-zero momentum observable of a scalar, and has the same one-dimensional covariance as a sharp shear at k=0 up to constants. Let ŵ be real white noise and use the Fourier transform with phase exp(−iqx). Realize

    π(h)=ŵ((m−∂_x)^{1/2}h).

The multiplier of the inverse square root is (m−iq)^{−1/2}, with convolution supported on the negative half-line by its gamma integral. The square root is obtained by applying m−∂_x to the same kernel and preserves this support. Consequently π and the white noise generate the same past filtration, by density from smooth tests ending strictly before the chosen boundary. The exponentially decaying negative tail in the inverse may be cut off in the smear norm. A white smear g supported in [−R,0] is a genuine martingale increment. Its amplitude in the shell representation with norm ∫|ψ|² dq/E is

    ψ(q)=E(q) ĝ(q)/(m−iq)^{1/2},    |ψ(q)|²/E(q)=|ĝ(q)|².

Choosing g of constant size R^{-1/2} on its interval gives a low-energy squared norm of order uR for m≤u/2, uR small. Translates of these independent innovations can recover low frequencies with order-one norm. Orthogonality to the previous half-line alone therefore cannot recover the two-sided localized budget of (L5). A direct extension to arbitrary localized gradient directions has another defect. The scalar cut divergence contains the derivative of the logarithm of the full cut marginal, while the truly local four-dimensional divergence has zero pairing against exterior observables by integration by parts. Replacing the former by the latter drops the conditional residual measured by the collar identity after (T14).

## 7. Perpendicular planes

At k=0 the formal mixed T_{1a},T_{4a} covariance between perpendicular planes on one positive-mass shell reduces to the mixed derivative of a two-dimensional massive scalar kernel. Use the Fourier variables p,q in the two directions and restrict the normalized profiles to odd functions. With reflection signs chosen consistently the positive half-line kernel is

    K_m(p,q) = (2/π) p q / [√(E(p)E(q)) (p²+q²+m²)].

The numerator comes from the two derivatives, the denominator from the Euclidean propagator and the two equal-plane norms. This is a calculation with the mass-resolved Green function away from coincidence, using its mixed derivative as extension. It is not a claim about a conditioned product of two sharp Wilson operators. On p,q≥p₀≫m it is bounded below by (1−C(m/p₀)²)K₀. Changing variables p=exp(t), q=exp(s) unitarily on L² gives K₀=1/(π cosh(t−s)). This convolution has integral one and finite second moment. A unit sine profile on a log interval of length L, extended by zero, has derivative norm π/L. The mean translation loss is bounded by half the second kernel moment times that derivative norm squared. The resulting Rayleigh quotient is at least 1−C[(m/p₀)²+L^{−2}].

One cannot replace that kernel by two Wilson conditional projections merely from the known individual norms. If D lies strictly on one side of the x₁ cut, its conditional mean there pairs exactly like D with functions on the opposite side. The conditional projection of a second insertion onto the whole time cut is generally a function of variables on both sides in x₁. Thus this second projection destroys the justification for the first substitution. No such equality was used in (L5).

The remaining step for (L5) is a lower estimate on a projection of the soft state to actual two-sided slab data, or a decomposition with small enough squared cost. No positive timelike mass threshold has been deduced.

## 8. Relative suppression for separated slabs, without a coefficient budget

The square-sum cost in §4 can be removed entirely for a separated grid. Keep the two finite widths |x₁|,|t|≤R and symmetry under time reflection, with full transverse freedom. Choose d=3R and an integer M≥2, fixed. For any finite family f_n of such Wilson observables let

    F=∑_n τ_{nMd}f_n ,

where the translation is along axis 1. Take a common extraction, including the Gram entries of all grid translates. Pass d by even lattice multiples tending to its physical value, so the intermediate reflection planes are genuine site planes. Let u_F denote the vector on the upper time plane from §4, or on t=0 for raw slice variables. For cR≤1/(3M),

    ‖E_c P_S u_F‖² ≤ C_M cR limsup ‖F‖₂² .                              (L8)

The norm on the right is the norm of the **sum**, regardless of cancellations. This holds on the closed linear span in the Wilson L² limit constructed by the Gram extraction. It is not a bound for a nonlinear function of all slabs taken jointly.

### Spatial Gram estimate

In the limiting raw L² space write U for translation by d and θ for reflection in x₁=0. For a common unshifted slab f let f_±=(f±θf)/2. Use spatial reflection positivity at x₁=d/2 on functions supported to the left of the plane. Let V and W be the OS classes of f_+ and f_−. Both maps have norm at most one by ordinary Cauchy. The shift away from this plane by d induces a positive self-adjoint contraction L in the OS completion. Indeed the reflected form makes the shift symmetric, and positivity of its quadratic form follows by using the intermediate plane (shift the reflection by d/2). Its powers on any finite combination are bounded in OS norm by the ordinary norm of the combination. Repeated Cauchy–Schwarz on the doubled powers gives contractivity and descent to the quotient. This needs no continuity of translations of the raw variables. The Gram limits can be taken simultaneously for all integer shifts of the finite list, using reflection positivity on the original fine tori followed by the large-period limit.

For n≥1 the ordinary Gram coefficient ⟨f,U^n f⟩ is ⟨V+W,L^{n−1}(V−W)⟩, up to complex conjugation from the reflection convention. For f_− alone positivity of its translation Gram, using a long constant string of translates and then monotone convergence, yields

    2∫ [1/(1−λ)] d‖P_λ W‖² ≤ ‖f_−‖²,

where P_λ denotes spectral resolution of L on [0,1]. In particular W has no atom at 1. Now on the grid Md the nonconstant half of the spectral density at angle θ' uses

    Z = λ^{M−1} exp(iθ') / (1−λ^M exp(iθ')).

The V term at λ=1 is read as a positive atom at zero angle with its constant part subtracted from the ordinary norm; its negative Lebesgue contribution is −‖P_{ {1} }V‖². On [0,1) write v=Re Z, w=Im Z. Then 1+2v>0, since 1+λ^M>2λ^{M−1}. Allocate ‖V‖² from the diagonal term. Completing the square in V gives at worst the following cost against W:

    2v+4w²/(1+2v) ≤ 2λ^{M−1}/(1−λ^M) ≤ 2/[M(1−λ)].

For the first inequality put a=λ^{M−1}, r=λ^M. The expression is (2a cosθ'−2ar+4a²)/(1−2r cosθ'+r²+2a cosθ'−2ar), a linear fractional function of cosθ' whose largest endpoint is θ'=0. The second follows by summing the geometric series. The same completion bounds the absolute mixed term by an integrable function of λ and angle via the V diagonal and the W estimate. Alternatively truncate λ away from one and pass by integrability. This proves a quadratic-form lower bound on the angular density, with any singular atom nonnegative:

    ‖f_+‖²−‖V‖²+(1−1/M)‖f_-‖²
       = ½‖(1−U)f_+‖²+(1−1/M)‖f_-‖².

Use the matrix form for the finite family, insert its trigonometric polynomial, and integrate the angle. Parseval gives

    ‖F‖² ≥ ∑_n [½‖(1−U)f_{n,+}‖²+(1−1/M)‖f_{n,−}‖²].                 (L9)

This is a lower estimate for ordinary Wilson norms, with no bound assumed on the condition number of the f_n Gram matrix. Spatially constant modes need no cost.

### No small-frequency loss from the difference

For the unshifted even function use g=(1−U)f_+ instead of f_+ in §4. Its two spatial supports fit within a fixed multiple of R. Use the same time plane for both. In units R=1 the upper amplitude divided by E is a continuously differentiable function of q for each μ>0, with its derivative uniformly bounded by C√W_g when E≤1. Indeed differentiate the displayed compact-source formula after replacing the time exponential by sinh(Et). The derivative of E is bounded by one and sinh(Et)/E and its first derivative in E are bounded on this compact range. All positions are in a fixed enlarged annulus. W_g uses the four OS norms as in §4. On the other hand this amplitude divided by E equals

    (1−exp(±iqd)) ψ_{f_+}(q)/E.

It vanishes at q=0 by continuity and the same compact-source formula for f_+. The equalities hold at each q after choosing the continuous representatives. The derivative estimate therefore controls |ψ_{f_+}(q)|/E by C√W_g for |qd|≤1. This restores the full bound without dividing by an uncontrolled small frequency. Restore R and apply §4 Parseval with f_{n,−} and (1−U)f_{n,+} as the unshifted data. The angular factors remain constant inside each dummy-momentum norm. Equation (L9) now proves (L8).

In particular, suppose a soft shear vector is represented isometrically by a time-zero cut variable via the charge-through-seam identity for the matched stress. Its projection onto the **additive** closed span of all functions on these separated slabs is at most C_M√(cR) times its norm. This follows by duality at the cut. For a pure stress packet avoid any claim of isometry on general states. A substantial low-energy projection would require a contribution outside this additive space. Independent conditional driving noises or martingale increments do not by themselves establish such an additive representation.

## 9. A soft state invisible to each exterior half-cut

A stronger consequence of the sharp geometry does not require the separated grid. For a time-zero spatial cut variable f supported in x₁≤a, the shear amplitude in §4 satisfies

    supp 𝓕_q^{-1}(ψ_f(q,k,s)/E) ⊂ (−∞,a]                              (L10)

for almost every (k,s), s>0, with signs fixed by (L6). This uses just one of the spatial reflections. Use the actual time-zero plane on top and bottom, and the spatial plane to the right of a. The potential F from the curl in §4 is smooth through time zero when x₁>a. It is odd under time reversal. Its upper limit at t=0 in distributions is the inverse transform in (L10) divided by two in the shell normalization. Hence it vanishes there. The same proof applies to any right half-cut and to simultaneous observations at the two reflection-fixed cuts t=0 and the time antipode, with the same spatial restriction on both. At finite period these half-cut observations must fit in the reflecting half of the spatial torus. One may take bounded regions exhausting the half-line in the limit. The other coordinates may fill the entire transverse torus. These statements require only uniform ordinary L² bounds on the observed functions.

Suppose the timelike spin-two edge is zero. For each small μ₀>0 choose a nonempty mass annulus within 0<m<μ₀/2, bounded away from zero, carrying positive β₂ measure. Use a transverse momentum annulus μ₀/2<|k|<3μ₀/4, so μ=√(m²+|k|²) is comparable to μ₀. Let b(k,s) have unit norm in d²k dβ₂(s) on that set. Fix a real even h∈C_c^∞(−1,1) of nonzero integral and set the one-shear amplitude of v to b(k,s) ĥ(q). This is an allowed one-stress vector. For example truncate to compact momenta and use the smooth positive-mass polarization inversion on each annulus. At a positive timelike mass the spatial components of a conserved tensor determine its other components since E>0, and the spin projector is nonsingular on each such compact. More abstractly these packets lie in the cyclic span of the spatial stress vectors by spectral uniqueness in the spatial momenta and the forward heat variable. The arbitrary scale dependence of b is allowed; its normalization uses the same positive shell measure.

By (L10) and the pairing with shell measure dq/(2E), v is exactly orthogonal to the stress images of all observations in x₁≤−1 and all in x₁≥1 separately. Meanwhile

    ‖v‖² ≍ log(1/μ₀),               ⟨v,Hv⟩=½∫|ĥ(q)|² dq.

The first follows by integrating where |q| runs between μ₀ and a fixed small constant. The same upper bound follows from boundedness and rapid decay of ĥ. Thus the unit vector has mean energy O(1/log(1/μ₀)) and mean-square change under any fixed spatial translation or heat displacement of the same order. No lower bound on weight in the chosen annuli is used.

Under the two-cut isometry on the spatial stress span from [charge through the seam](https://github.com/arivero/ym-gap/blob/24c42dbbc5c4335e89dcfa6af8eae3ad4445aa94/notes/charge-through-seam.md) and [the extension to spatial insertions](https://github.com/arivero/ym-gap/blob/24c42dbbc5c4335e89dcfa6af8eae3ad4445aa94/notes/transverse-displacement.md), v has an actual representative in the Hilbert completion of the raw cut predictors. Its conditional means on either exterior half-cut vanish in that completion. To check this for a given bounded-norm family of observations, pair a finite linear combination of the projected stress vectors with that family. The projection can be removed in the pairing because the observations are cut measurable. Pass to the same Gram extraction as in §1 and then take the stress norm limit, using the isometry. This also applies if the observations are themselves conditional estimates, since they are norm-bounded by the projected vector. No raw limit of an arbitrary point field on the cut is required.

The assertion is about each half separately. It gives no orthogonality to products across the two halves. Those products are precisely the obstruction to turning (L10) into an energy lower bound from a single finite-width redraw.

## 10. Thick half-space collars and boosts

Keep μ between μ₀/2 and μ₀ in §9, and let L=log(1/μ₀). Write w=v/‖v‖ for the normalized state. Projection to any fixed energy cap c₀ changes w by O_{c₀}(L^{-1/2}) in norm. If μ₀≪c₀<1, the bound is C√[(1+log(1/c₀))/L]. The exact zeros in (L10) rely on the full profile, not a compact spectral cutoff.

Use the actual translated cut representatives w_t in the common Wilson probability space in the limiting Gram sense. The temporal translation identity here is

    ‖w_t−w_0‖² = 2⟨w,(1−e^{−|t|H})w⟩ ≤ C[1+log(2+|t|)]/L.                 (L11)

For finite linear combinations of projected stress vectors use the **longer arc** identity [charge through the seam §5](https://github.com/arivero/ym-gap/blob/24c42dbbc5c4335e89dcfa6af8eae3ad4445aa94/notes/charge-through-seam.md), with the spatial components as in transverse displacement §2. At t>0 take the preparations on the negative-time side with distances greater than t at both cuts. This family is dense by injectivity and dense range of heat propagation. Denote the half-period by L₀. Keep the first cuts at (−L₀,0). For the second, replace the displaced antipode at −L₀+t by −L₀, enlarging the preparation arc to (−L₀,t). The norm of the predictor difference vanishes in the ordered limits by the longer-arc identity, applied also by polarization. All sources now lie in the smaller arc (−L₀,0). By nesting of exterior projections, the pairing can be computed by conditioning **both** sources on the larger arc exterior. The longer-arc identity gives their ordinary reflected pairing at fixed t, hence the factor exp(−tH). Take displacements and placements on the compatible physical grids and pass by completion for the fixed shifts used here. The bound follows from integrating min(1,|t|E) |ĥ(q)|²/E. This proof avoids removing two projections with interleaved antipodes.

Let A be any unit-norm observable of the links in x₁≤−2 and |t|≤T, with no additional time-antipode observation. Reflection about t=0 permits replacing A by its even part in the pairing with w₀. Keep a strictly positive clearance between the test and the shifted planes. Translate w₀ to w_{T+1}, at the cost in (L11). For the resulting pairing with A, the upper ordinary time-plane stress coefficient divided by E, inverted in the normal momentum, is precisely twice the potential F of §4 evaluated at t=T+1, in its distributional trace from above. At the support of h this is an ordinary smooth value by the spatial-side representation. To see the pairing with the actual cut projection, use stress sources beyond t=T+1 in the arc disjoint from A. Their conditional means there pair with A like the original sources. Take the linear stress norm limit. On each shell the mixed potential vanishes at t=0 by parity. Taking its odd part on the spatial side and using Cauchy with the spatial-side norm gives

    |F(T+1,x₁,k,s)|² ≤ C W_side(k,s) ∫ sin²(q(T+1)) exp(−c E) dq/E
                      ≤ C W_side(k,s) [1+log(2+T)] ,

uniformly on the support of h. The last estimate splits at 1/(T+1) and 1, using E≥|q|. Integrate against h and b and use ∫W_side d²k dβ₂(s)≤1. Including the temporal translation error gives

    |⟨A,w₀⟩| ≤ C √{[1+log(2+T)]/L}.                                      (L12)

The same holds on the right. For (L12) the test must fit inside the opposite arc to the shifted preparation. The sharp (L10) also allows the second cut. No restriction in the two transverse coordinates was imposed. Thus one may let the half-space collar grow with log(2+T)=o(L), after the physical limits at each prescribed T. Both the exact t=0 result and (L12) concern one side at a time.

For even h the shear state changes sign under the x₁ reflection (the vector b of §4 changes sign compared with its convention at −q). It is therefore orthogonal to the central perpendicular plane of raw tangential data, including its opposite cut. A boost of rapidity y in direction 1 acts in this polarization by ordinary translation of η=arsinh(q/μ) since both rest vectors a,b are transported to the ones at the shifted rapidity. The norm measure is dη/2. For the full boost generator K₁, in the chosen conventions up to sign,

    ‖K₁w‖² = [∫ |b(k,s)|² E |ĥ'(q)|² dq d²k dβ₂(s)/2]/‖v‖² ≤ C/L.

This exhibits the rapidity interval behind the low energy. It does not bound the two separate half-boost costs. For k=0 the formal state has the factor of a half-space momentum charge divided by m, since the T_{4a} amplitude in this polarization is proportional to i m q. The matrix element of the unprojected half-space charge on a product of left and right observables is fixed by the local translation commutator. It cannot be restricted termwise to one massive shell in that commutator. In particular a boost along 1 commutes with the mass selection but the local multiplication operators need not. The above masswise crossing proof uses source support on one side and avoids this unjustified interchange.
