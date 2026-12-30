# Spatial plaquettes at the free ends of a Wilson strip

*Analytical working note · OpenAI Codex · December 2026 · [Scope and dependencies](README.md)*

The reflected free-boundary construction remains incomplete. The periodic and Perron estimates require the specified source bounds. In particular the proposed cumulant estimates are not claims of the cited manuscript.

Analytical calculation on pure SU(3). The target is [weak joining layer §4, (9)](weak-joining-layer.md) with the marginal trial. Use its notation b=β/3, f=tr of a spatial plaquette with its static magnetic correction, n layers, spatial side 2n and A=(2n)³. The comparison cube has physical side R=2na. Keep the same returning coupling throughout. The fine limit here is at each fixed admitted R. Constants depending on R are not thermodynamic estimates.

The upstream W source is the [15 November manuscript at 6ca21d9](https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf). I checked selected passages, with a separate targeted source search by Sol. The reference revision of ym-gap is 71dc17e. W does not state an estimate for this boundary condition. The reflected construction below distinguishes the identities and estimates that survive from extensions of its proof which require separate verification.

## 1. Why the periodic theorem cannot simply be used

W Definition 4.1 and Theorem 4.2 (pp. 22–24) use (3.1) on an admitted periodic cube. Section 7.1, pp. 36–38, uses a full set of smoothed blocks of odd ratio L, root frames and a normalized noise kernel on every coarse bond. The universal kernels and their path lifts in §§7.3–9 are applied periodically. The vacuum class (7.4), pp. 43–46, has a fixed clipped base and a small regular remainder vanishing at identity and with zero affine Hessian on short lifts. Its label family is translation and signed-permutation covariant. The forced gas has exact flag coverage. Deleting a kinetic seam changes the quadratic form already at flat fields, even with no flags. In the exponent the added term on a missing face is +β s(U_p), s=1−Re tr(U_p)/3. Its normalized good-field size can be of order βt², with t the W chart threshold. It is not an allowed small affine-null remainder. Nor is it an alternative on a forced label with a genuine bad flag.

The fixed-end operator of W §23.3 (pp. 266–267) is legitimate. The uniform estimate (23.16) replicates it around a period and divides by the cyclic trace. The free strip instead uses A₀(n)=⟨g,T^{n−1}g⟩ with g the magnetic half-weight. Replacing the cyclic trace by this matrix element in the normalized inequality is an extra step. Its possible surface cost is extensive in the number of boundary sites. The periodic short-distance bound for two marked bulk plaquettes gives no such relative estimate by itself.

## 2. Reduction to one ordinary open measure

Let c be the mean of the uncorrected plaquette at one free bank in the untwisted open law. It is real by charge conjugation and is the same at the other end and for every position and orientation. For a fixed spatial twist m write E_m for the open law, A_m(n) for its raw partition function and μ_m for the corrected endpoint mean. Time reflection and the positive temporal transfer give

    0 ≤ Cov_m(f_X,conj f_Y)
      = E_m[(f_X−c)conj(f_Y−c)] − |μ_m−c|² .

The comparison only asks for the weighted average with weights A_m(n)/∑ A_{m'}(n). To control it one can remove spatial twists **before** a boundary blocking argument. Here is the precise reduction for a single aligned pair.

Choose the lower corner as coordinate zero. Put spatial twisting sheets on the cuts of each direction, away from the marked pair, by center changes of variables constant in time. Keep the corrections on the marks when changing representatives. Along one spatial axis use two site seams at distance n, placing the marked pair near the center of the retained half. The static twists using that axis give a unitary translation of a boundary section at the join. The remaining twists are the same in each section. One can equivalently integrate with their effects on the crossing plaquettes and change the section by the corresponding center cocycle. The cocycle leaves all within-section plaquettes unchanged, including those using time, since it is constant along the open direction. The two end layers carry their ordinary full magnetic weights, split at spatial sections in the usual transfer convention. Hilbert–Schmidt Cauchy on the two open spatial half-kernels drops the unitary and replaces the marked half by its reflected product and the empty half by an empty product on the same spatial period. The same calculation with no marks bounds A_m(n) by A₀(n). Repeating in the other two spatial axes gives

    |A_m(n) E_m[(f_X−c)conj(f_Y−c)]|
       ≤ A₀(n) |E₀ ∏_{ν∈{0,1}³} R_ν[(f_X−c)conj(f_Y−c)]|^{1/8}.      (1)

The conjugations and actual orientation changes are part of R_ν. Choose the planes ±n/2 in each coordinate for n even. Each subsequent reflected pair remains in the retained half of every still unused direction. The final placements are separated in physical units at fixed R. This is the same spatial removal as in [weak joining layer §§1,5](weak-joining-layer.md), keeping the signed marked product on the retained side. No estimate divided by the partition function of one rare magnetic sector is required.

In particular a bound C_R a^{d k} on centered products of k of these separated marks for k up to 16 gives C_R a^{2d} per aligned pair after the weighted magnetic average, hence C_R a^{2d−3} for the full sum. One may center each mark by any individual constant giving this estimate for all subproducts, then use the singleton estimates and expand to center them at their actual untwisted means. The test only needs d>3/2 for the sum to vanish.

## 3. Exact reflection at a link midpoint

On the original periodic cube reflect t↦−1−t in native site units. Keep layers 0 through n−1. Extend the spatial links by reflection, copy the internal temporal links with inversion under reversal, and set both fixed crossing links in each time column to the identity. Write ι for this extension. Every plaquette straddling a seam is the identity and every other plaquette has a reflected mate. Thus

    S_open(U)=½ S_per(ιU),                                        (2)

with no altered magnetic endpoint coefficient. Integrate exactly one independent Haar link for each free pair. This is a choice of field coordinates, not conditioning the periodic probability on an event of positive measure. In particular neither the periodic covariance nor its determinant is the one on the half.

Use the W block hierarchy with temporal root offset (L−1)/2 in each step, the other origins fixed as usual. This is only a translation of the full hierarchy, and blocks pair across the seam with no block cut in two. At every used level require n in native layers divisible by all remaining block ratios. This holds on the returning W cubes through any fixed high stop since R is an integer multiple of four and the ratios are odd. Use independent tree and predictor tags on the retained blocks and bonds and their exact reflected mates on the double. For noncrossing output bonds evaluate the same predictor on the extended field. Use the usual independent noise on just those retained coarse bonds. This is a gauge-covariant mass-one Markov kernel by Haar translation. At the opposite endpoints of a fixed crossing link the gauge transformations are mirrored, so the independent endpoint gauge group of the open strip is intact.

On a smooth fixed crossing bond the analytic predictor is I. The two endpoint frames are reflected images. The samples in W p. 37 pair by inversion with equal weights, so the analytic minimizer is self-inverse. On the flat branch near I it must be I. On a sufficiently small reflection-symmetric gauge patch the same conclusion follows by covariance. One can take a gauge on the open half by axial paths inside it and reflect its values, keeping each crossing link I. The usual patch slide bound, W §10.1.1 and Lemma 10.2, applies on the retained rectangle. Only a fixed enlargement is needed when a patch reaches a wall.

In a rough sector do **not** condition a sampled crossing bond on having its predictor I. There is no such variable in the open kernel. For the doubled energy formulas put its fictitious predictor, copied link and output link all equal to I, so its physical noise chord is zero. This preserves the uses of (10.5) and (10.6). For every noncrossing coarse square the four predictor bonds used in (10.5) are genuine choices. For a crossing square the left side is zero, both for the product of predictors and for the coarse plaquette, since the noncrossing sides are mirrored. The left side of (10.6) is zero on a fixed crossing and the other links use the real predictors. No change of the active chart is made by this convention.

## 4. Which Gaussian and which source jet

Gauge the internal trees in the retained cells, and use the mirrored trees on the double. The flat fine action and the no-hole block penalty on the open chart are half their periodic values on the extension, by (2) and the smooth crossing identity. This is also the natural convention for the subsequent folded base action, including the complete orientation channels. If A is the flat active precision on the double, write J for the isometric embedding of the retained real increment coordinates, with each reflected pair divided by √2 and the fixed crossing coordinates zero. The open precision and inverse are

    A_o=J*AJ,      A_o^{-1}=J*A^{-1}J .                            (3)

The second identity uses commutation with reflection, not an inverse of a principal submatrix. It also holds for a reflected selected Gram matrix with an invariant seed set, using the full potential row sets and the transported V-dependent reflection of W §10.4 pp. 121–123. On a reversed link that transformation is −Ad of the inverse copied link, and on a fixed crossing it is −I. Use the complete channel permutation in the row space. Rows selected by the doubled rule may be retained even if their linear parts vanish on the retained increments. The log determinant on the active space obeys

    log det A_o = ½ log det A + ½ Tr(θ log A) .                    (4)

The same is true with identity completion on the inactive links. This follows by the two orthogonal projections (I±θ)/2. The number of independent Haar charts and the mass-one noise normalization must likewise count only retained links. The flat scalar can be kept exactly. In a field-dependent determinant it is wrong to discard the second term.

The spectral gap c_L of the **selected precision** in W Lemma 10.5 passes to (3) and to its principal windows by testing J times the vector extended by zero. This finite-block coercivity has no interpretation as a physical mass. The exponential row bounds pass with the open distance since the distance to a mirror point on the double is at least the distance to the nearer representative. Each retained coordinate has at most two images. The derivative of the moving adjoint on J costs a factor of t' times the position weight at that link. In the fixed differentiated orders this is among the errors of (10.17). In particular (4) has an image term localized at the wall. For example, on a uniformly gapped finite-range precision with the row bounds of (10.17), the inverse resolvent has exponentially decaying entries at a smaller rate c_L. Conjugate by an exponential of the distance from a site, use the row and column estimates to keep the norm change below half the gap, and invert. Integrating the resolvent gives this decay for off-diagonal entries of log A as well, using a second inverse power of the resolvent parameter for large parameter by subtracting its scalar part. In a reflected trace the pair of indices is separated by twice its depth up to fixed shifts. Fixed crossing coordinates themselves are on the wall. Thus the image trace is a surface contribution, with no smallness asserted for its constant.

### No weight-three regular term at a free bank

Let F be a smooth strictly gauge-invariant coefficient with nonwrapping support in the open geometry, evaluated on its good branch near a flat stencil. Subtract F(1). In each connected graph of its link arguments fix a spanning tree by vertex gauges. This is legitimate also at the boundary, where the endpoint gauge is free. The other link arguments become holonomies of closed walks. For the smooth connection test in W (21.1), each walk is I+O(h²). Indeed its first coefficient is the constant connection paired with the total signed displacement, which is zero. At the identity tuple the differential in any single Lie direction is invariant under the residual common conjugation. Such a linear functional vanishes for su(3). The Taylor expansion of F therefore starts at h⁴. This argument uses smoothness near the flat configuration, without a field equation, a rotation interchanging time and space, or a spatial parity average.

A Chern–Simons density on a three-dimensional face would have engineering weight three. Its local polynomial in a connection changes by a derivative and a winding term under a gauge change. It is not a strictly invariant local coefficient of the preceding type. Even if one worked only with an integrated functional, an ordinary tangential reflection reverses its orientation while leaving the given bank fixed. A continuous real Chern–Simons coefficient in the untwisted Wilson action would violate this symmetry. A large-gauge phase at quantized level does not arise by choosing a real logarithm of the positive Wilson weight. The local argument is the stronger one here. An arbitrary integrated gauge-invariance statement, or a gauge condition freezing the endpoint vertices, would not justify it. Wrapping coefficients and Borel forced terms must instead be controlled by the weighted support and flag estimates.

### Polynomial estimate at the wall

On the reflected empty-sector geometry the linear stationary response of W (10.28) restricts to the even field. In a symmetric axial gauge the coarse logarithms admit an even extension on the double. The linear comparison in the smooth chart uses A₀ on that extension, with the same signed link convention. The fine gauge removing the tree gradient may be restricted to the open endpoints. The row estimates in (21.7) and the discrete polynomial decomposition (21.5) on the cover are estimates for arbitrary weighted coarse inputs, including reflected inputs. No smooth even continuum extension is needed.

In particular the terms from the flat Taylor polynomial in (21.27) through weight three vanish for a regular coefficient after subtraction of the constant. Equivalently a link direction of polynomial weight one is constant. After the tree gauge its linearized loop holonomy is zero. A quadratic evaluation of total weight at most three has at least one such direction. A cubic evaluation of that total weight has only such directions. Terms differentiating a loop twice before differentiating F either leave a linearized constant direction on another argument or multiply the vanishing first differential of F. Linear evaluations vanish directly. This proves the needed cancellation in the small-support part without importing an invariant-polynomial classification for an integrated boundary action.

For orientation, the desired one-step estimate on the isolated smoothed term of a nonconstant regular source of norm n_X is the analogue of W (21.27) without rescaling,

    ‖L_X^o(F)‖ ≤ [C_J L^{−4} + C_L r^C(t+ϖ^{−1})] n_X .          (5)

Here r is the W coarse cover radius, t the chart threshold, ϖ its slowly growing factor and L the odd block ratio. The preceding cancellation proves the L^{-4} in the deterministic Taylor comparison. To use (5) for the actual conditional integral requires the analogues of (21.24)–(21.26), including the held-variable estimates and guards. For large supports with cover cost above L^{1/3}, the direct estimate (21.23) would give C_J exp(−c_J L^{1/3}) after the support conversion. Whatever finite list of margins is used, these comparisons must be made before a sum over boundary positions.

## 5. A way to avoid the boundary theorem

**This changes the interpolation, as proposed by the lead Codex analysis.** Work in the untwisted block. Let T be the isotropic temporal transfer on spatial side R in physical units, normalized by its top eigenvalue. Let φ be its positive unit Perron vector. Thus Tφ=φ and 0≤T≤1. At a join use magnetic half-vector G_σ equal to φ near zero, returning to the true magnetic half-vector g at full strength. One could also interpolate by φ^{1−σ/b} g^{σ/b} pointwise. At each finite lattice the functions are strictly positive. For the first mixed coefficient only G₀ matters, since the rank-one discrepancy vanishes through order three. The ordinary open strip in (2) still has g at its ends.

The zero-strength pair for this new path is the probability

    dμ(X,Y) = φ(X) T^{n−1}(X,Y) φ(Y) dX dY,        dπ = φ² dX,       (6)

in spatial Haar coordinates. Its two marginals are π. For any complex multiplication F=f−c, positivity gives

    0 ≤ Cov_μ(f(X),conj f(Y))
      ≤ ⟨φ,F T^{n−1} F* φ⟩
      ≤ Tr(T^{3n/2} F T^{n/2} F*).                                 (7)

Indeed the first comparison adds |E_π f−c|². For the second use n/2≤n−1 and the Perron term in the first index of the trace, whose entries are λ_i^{3n/2} λ_j^{n/2}|F_{ij}|² in a transfer eigenbasis. The argument works with the conjugate orientation too. No commutation of F and T or cancellation of the imaginary part has been used. With this choice the trace is on the **original** R cube, at separation R/4, aligned through the hierarchy since R is an integer multiple of four in the reference units. The sharp-time separation n−1 itself would give the same comparison with the other exponent n+1.

Divide and multiply the trace by Z_R=Tr T^{2n}. At each sufficiently large fixed returning R the pressure hypothesis [diagonal pressure (2)](../diagonal-pressure.md) gives limsup_a Z_R<∞ by [finite period (1)–(2)](../finite-period.md), with the original coupling. With c the periodic expectation, (7) only needs a **periodic connected** pair estimate. Below the same comparison is applied to polynomials containing many marked factors, using Cauchy between the two banks first. Gauge invariance makes the insertions multipliers on the physical slice space. A temporal electric average in this untwisted case leaves φ invariant by Perron uniqueness and invariance of the kernel.

## 6. A periodic finite-history estimate including colliding marks

Here is a proposed proof from the absolute, unextracted W source estimates. It uses no open-boundary flow. The precise hypotheses are the real periodic Wilson construction with the common high-level source requirements of W §§21–22, the support and order reserves of (12.1), (21.11), and the post-block delays specified below. All limits are at a fixed admitted R. Fix a finite k before choosing a sufficiently high stop m on that history. Each of at most k elementary insertions is a gauge-invariant smooth function of a bounded stencil in native units, with bounded full-group and fixed derivative costs including the required marker alternatives. Finite products of Wilson matrix elements averaged over the site gauges of their own stencil are allowed. The stencils may coincide and may be placed at arbitrary mesh positions. Use the actual literal translates on a single hierarchy. There is no calibration at a separate offset.

Write a=a_N and s_j=log(1/a_j) for the fine and intervening mesh sizes and logarithms. Put M_j=⌈(log β̂_j)²⌉ and ĝ_j=β̂_j^{−1/2}. Use the ordinary torus maximum distance in physical units. For a finite subset S of the marked positions, let T(S) be a minimal spanning tree, with repeated positions still distinct names and zero-distance edges allowed. Put

    U_d(S) = ∏_{e∈T(S)} (1+length(e)/a)^{−d}                       (8)

with empty product one. We will use 3<d<4. It suffices to take one fixed d, for example 13/4. Use the fixed-index choices before L with C_J L^{d−4} tending to zero and L large for the analogous large-support tail below. Use the post-L delays so the errors of (21.22), (21.23), (21.27) **before physical rescaling**, after multiplication by L^d, are small. These are allowed finite choices in W §16.1 and §§21.6–22.1. In particular for d=13/4 the powers in (22.1)–(22.2) at D_*=3 have slack. For d arbitrarily close to four one can include the stronger fixed powers at the same stage as D_*=4. Take P≥3, k_der≥6, J≥6 and a fixed working support exponent with fixed reserves at each step. Require log L=o(log β̂) and the factors p of (12.2) for the fixed orders, including reanchoring and the finitely many tree tests, to be β̂^{o(1)} on the high tail. W pp. 195–197 and 215 explain the choice of finite power gates. Only the corresponding smallness inequalities below are needed. All little-oh estimates are for fixed k and test family.

**Claim.** For the periodic law the physical cumulant on a nonempty S is bounded by

    C_{R,k} exp(o(s_N)) U_d(S).                                   (9)

For subsets spanning a fixed temporal distance the proof supplies an extra gain, and §8 below gives the two-bank version needed in (6). The constants are uniform in the locations, including their coincidences. This is a fixed-order estimate, not a series bound uniform in k.

### Keeping the supports of a product

Use the commuting square-zero variables of W p. 230. Let τ=ĝ_N^B with B a fixed sufficiently large integer, and insert ∏_i(1+τ λ_i f_i). At level ℓ write the exact marked density as a scalar exponential exp Γ_ℓ(λ) multiplying the actual vacuum exponential with regular marked terms and the marked gas, as in W (22.7). The scalar polynomial Γ has no empty coefficient. Every nonscalar term on λ_S retains **each** ancestor of S in its complete support. Every regular term has its value at identity subtracted, and all forced terms retain genuine nonempty flags. One obtains the constant split on a mask by the exact identity

    1_G F = F(1) + 1_G (F−F(1)) − (1−1_G) F(1).                    (10)

The last contribution requires a flag and is attached to the covering gas with the same exclusions, as in (21.21). This version introduces no new stencil and never shrinks the support of a regular remainder. For a smooth gauge-invariant coefficient, §4 gives the zero jet through weight three on any nonwrapping lift. On a wrapping support the constant removal is precisely the required condition.

At N this is the initialization on W p. 253 with the same marker weights, or directly split f_i−f_i(1) into the masked term and its complement and merge the latter with the old forced gas. The marker times the complement is bounded by C τ before the forced divisor. Every nonzero merged correction retains a vacuum K, with hit bound w_N paying the one divisor κ_N=√w_N. The factor τ can cover any fixed presentation and halo costs. Coincident labels involve at most k names and do not require spatial separation in this initialization. The initial Γ contains just the singleton τ f_i(1).

### Weights for all subsets

At level j join positions in S whose original physical anchors have distance ≤r_j=C a_j M_j². Let c_j(S) be the number of connected components on S. The fixed C can exceed every rounding constant. By increasing the stop, the r_j decrease toward the fine end. Distinct components have ancestors at least c M_j² sites apart at level j, since the total projection error of an ancestor is O(a_j). Put

    b_N(S)=1,       b_{ℓ−1}(S)=b_ℓ(S) L_ℓ^{−d c_{ℓ−1}(S)} .          (11)

For disjoint S,T we have c_j(S∪T)≤c_j(S)+c_j(T), whence b_ℓ(S)b_ℓ(T)≤b_ℓ(S∪T). This inequality is in the direction required for products. Use the actual fixed input support exponent at each level, with the finite larger output reserves of (21.11). Measure the total regular and forced source mass on each S in the norm of (21.12), including the **single** forced divisor κ_ℓ^{-1}. For the derivative norm take the anchor of the least named point in S. Denote this total without the multiplier radius by H_ℓ(S). The induction is

    H_ℓ(S) ≤ ĝ_ℓ^K b_ℓ(S)                  (S nonempty),              (12)

for a fixed large K, for instance K=8, with B chosen larger in the initialization. All these coefficients are for the unscaled inserted density. The factors in (11) are bounds, not engineering factors put into the actual transfer.

### Reissuing the names at one step

Temporarily treat each S as a single auxiliary name u_S. Exclude any two names with intersecting original sets, and identify u_S with λ_S=∏_{i∈S}λ_i **after** the step. The identification is an algebra homomorphism in that direction. Replacing λ_S by u_S in the regular exponent and each gas entry is a choice of lift of the representation. It need not define an inverse homomorphism on the expanded polynomial. Because transfer is applied coefficientwise with the same vacuum and deterministic choices, evaluating the identified result gives the exact transfer of the old density. There are at most 2^k auxiliary names. Their multiplicities are fixed in the sense required by W p. 230, with no assumption that different names have different geometric sites. The whole source occurrence keeps all its old positions, not just the anchor used for the norm. The projection of its full support and the merger rules of W pp. 229–230, 232–238 retain these projected positions. Do not move a nonconstant jet onto a shorter stencil. This differs from a repeated application of the product grouping estimate (23.4), whose halo costs would need tracking.

Take provisional radii ĝ_ℓ^{-1}/b_ℓ(S) on the auxiliary names. The input bound in (21.12) is at most C_k ĝ_ℓ^{K−1}, so the unextracted (21.13) applies. For an output contributed by h≥2 auxiliary names of disjoint union S, removal of these radii costs at most ĝ_ℓ^h b_ℓ(S). Thus all such terms together cost at most

    C_k p_ℓ ĝ_ℓ^{K+1} b_ℓ(S)

at the enlarged output exponents, with the post-block factors discussed in §6. Reanchoring to the chosen point from a contributing name uses (21.20), or simply retains the maximum over the contributing auxiliary anchors in (21.13). This part has a spare coupling power independently of the size of the original separations.

For the term with only u_S use deletion consistency to work in that singleton restriction. Its regular input has zero readout through weight three by §4, and its forced terms have only the required supremum bounds. Use the isolated term (21.15) and the improved remainder (21.14). For a short lifted support (21.27) applies with D_*=3. For a long one (21.23) and (21.11) supply the extra exp(−c_J L_ℓ^{1/3}). At any of the requested strengthened output exponents the resulting mass before extraction is bounded by

    [C_J L_ℓ^{−4} + C_J exp(−c_J L_ℓ^{1/3}) + ε_ℓ] H_ℓ(S),         (13)

where ε_ℓ can include the post-block errors in (21.14), (21.23), (21.26)–(21.27) after support conversion. In particular take L_ℓ^d ε_ℓ small. The factor before L in the leading term is essential. The estimate uses the unextracted part of the proof of W Theorem 21.2. The printed rescaled contraction q_D by itself need not give an exponent arbitrarily close to four.

Now perform (10) on each output. Its good term costs at most twice its old norm, with no reanchoring. Retain the scalar **separately for every nonempty S**, as an increment γ_{ℓ−1}(S) to Γ. The correction contains a flag in the very same support. Its merger with the old gas is the indicator compensation of W pp. 237–238 with just the constant projection. For detail, root the merger at one marked occurrence. With only that marked occurrence a new correction must meet a vacuum K. The prescribed overlap tree (12.11)–(12.12) gives the small factor w_{ℓ−1}/κ_{ℓ−1} up to cover-polynomial costs. If there are several marked occurrences, a forced marked constituent already carries κ_{ℓ−1}, or a vacuum constituent supplies it. Inflate each candidate gas weight by κ_{ℓ−1}^{−1} before the tree sum and keep one inflation per output, as in W p. 259. All new products of several marked inputs pay at least two small powers ĝ_ℓ^K and satisfy (11) on multiplying. Unmarked operations stay fixed. Terms with no correction are untouched. This proves the same bounds with a numerical multiple of (13) and additional small terms absorbed in ε_ℓ and C_k p_ℓ ĝ_ℓ^{K+1}. Support reserves for the hit conversion and mergers are fixed in advance.

### Spatial cost and early constants

For c=c_{ℓ−1}(S)>1 every output support **before** the scalar extraction contains at least c mutually separated projected positions. The connecting-cover argument of W (22.13) now gives cost ≥c' M_{ℓ−1}(c−1). One can select one representative per component and apply the tree traversal of that proof. A fixed spare exponential on the supports absorbs L_ℓ^{d(c−1)}, since log L_ℓ=o(M_{ℓ−1}). This argument is needed only for the weights. It imposes no separation within a component. For c=1 use no such exponential. The remaining L_ℓ^d is paid by (13) and the post-block delays. This proves (12) one step lower, since ĝ_ℓ≤ĝ_{ℓ−1}. In particular one can keep enough of the exponent at each step for the following separate scalar estimate.

Choose R and m fixed, m high enough for all the preceding estimates. For S of diameter D_S the extractions at level j obey

    |γ_j(S)| ≤ C_k b_j(S) exp[−c D_S/(a_j M_j)].                  (14)

Indeed use the actual unshortened support of the term whose value at identity is extracted. Its cover has diameter at most C M_j times its cover number in native units, and each original position differs from its ancestor by O(a_j). Keep a second fixed reserve in the preceding step to pay the displayed exponential. This is automatic for the initial singleton constants with D_S=0. One must not estimate Γ as a local function after forgetting where its coefficient came from.

The bounded-hit assumptions here are exactly those for finitely many local cylinder insertions, the preselected larger support exponents, the sufficiently slow gates and the corresponding unmarked vacuum. In particular (11) avoids using the mixed **separated** theorem (22.10) at colliding points. The use of (21.27) is on each rooted smooth coefficient, never on a ratio to a gas sum or a nonsmooth insertion. Borel forced alternatives are handled only by the forced estimates.

## 7. From the density to periodic cumulants

Let `P(λ)` be the normalized moment polynomial, the expectation of the square-zero exponential of the sum of the scaled insertions. The preceding representation gives

    P(λ)=exp Γ(λ) H(λ),          H(0)=1,      |[λ_S] H| ≤ C_{R,m,k} b_m(S).       (15)

At the fixed stop this is the numerator and denominator argument of W (22.15)–(22.16) with the scalar markers removed. Expand the bounded number of marked coefficients using (12) and (11), and bound the unmarked gas and regular terms by their absolute sums only at m. The denominator there is bounded below using the no-flag balls. The vacuum scalar cancels. There is no growing number of stop sites at fixed R. The coefficient of log H is bounded by the same weight times a constant depending on k, by expanding the finite formal logarithm and using submultiplicativity.

For a minimal spanning tree on S the number of components at threshold r_j equals one plus the number of its edges longer than r_j. This follows by adding edges in increasing order and joining components when possible. Thus at any stop j,

    b_j(S)=(a/a_j)^d ∏_{e∈T(S)} ∏_{i=j}^{N−1} L_{i+1}^{−d 1_{length(e)>r_i}} .

The inner product for length t is at most C [(a M_N²)/min(t,a_j)]^d when t>0, and at most one. To see the first bound, if the edge is already longer than r_j the product is (a/a_j)^d. Otherwise stop at the first finer threshold where the inequality holds and use the immediately preceding threshold, losing at most its block ratio. Accordingly allow also a factor max_{i≤N} L_i^d per edge in this bound. This is exp(o(s_N)) on the stated history. With that harmless factor, the result for all t can be written

    b_j(S) ≤ exp(o(s_N))(a/a_j)^d U_d(S) (1+D_S/a_j)^{d(|S|−1)}.   (16)

This covers t=0. At fixed m the last factor is bounded. In (14) the exponential absorbs the last factor in (16) at cost at most a fixed power of 1+M_N. The number of levels N is O(1+s_N). Summing the scalar increments proves (9) after dividing by τ^{|S|}. This division costs exp(o(s_N)). Crucially, if D_S≥δ₀>0 then

    |[λ_S] Γ| ≤ C_{R,k,δ₀} exp(o(s_N)) a^d U_d(S).                 (17)

Indeed retain half of the exponential in (14) to absorb a_j^{-d}, at cost polynomial in M_N and δ₀^{-1}. The logarithm has no unrestricted scalar term joining distant sites.

## 8. Transfer to the two Perron banks

For a list S of spatial marks on one layer use the scalar polynomial Γ_S of the periodic construction. By deletion consistency its coefficients on subsets are those of the corresponding smaller lists. Fix the auxiliary anchor rule by inherited order of the names and use conjugated coefficients on the conjugate array. Translation by R/4 preserves the hierarchy through the terminal stop. Define

    D_S(λ,X) = exp(−Γ_S(λ)) ∏_{i∈S}(1+τ λ_i f_i(X)) .

The scalar here is periodic data. It need not agree with the logarithm of the Perron-law moments. Write D_I for its coefficient on I, with D_∅=1. Use (7) for this multiplication operator without centering. The periodic trace on the right is the coefficient of the compensated product on two copies at 0,R/4, using independent names and the appropriate conjugate. All pure scalar terms within either copy cancel exactly. For each scalar term crossing the time gap, (14) gives

    |[λ_U] Γ_cross| ≤ C_{R,m,k} b_m(U).                           (18)

Indeed divide by b_m(U), use b_j(U)/b_m(U)≤(a_m/a_j)^{d|U|} and sum the fixed-distance exponential in (14). Choose m so that every r_j for j≥m is smaller than R/4. The two temporal copies stay separate in (11), so b_m(U) factors between them. The coefficient of the residual exponential times H in (15) is bounded by the product of those two weights, by (11), (15), (18) and the finite number of allowed partitions. Hence

    ‖T^{(n−1)/2} D_I φ‖ ≤ C_{R,m,k} b_m(I)                         (19)

and similarly for its conjugate, with the fixed-R trace bound. For one bank on either side of (6), Cauchy between these two propagated vectors gives

    |[λ_I ξ_J] E_μ[D_S(λ,X) D_{S'}(ξ,Y)]|
           ≤ C_{R,m,k} b_m(I) b_m(J),                              (20)

where the empty weight is one. The same estimate holds for the logarithm by (11). Undoing the compensation adds only pure within-bank coefficients to that logarithm. Consequently for ordinary joint cumulants of the original tests under (6) the proposed bounds are

    |cum_μ(I_X)| ≤ C_{R,k} exp(o(s_N)) U_d(I),
    |cum_μ(I_X,J_Y)| ≤ C_{R,k} exp(o(s_N)) a^{2d} U_d(I) U_d(J)     (21)

when I,J are nonempty in the second line. Thus the positive trace is used for the entire compensated coefficient before taking the logarithm. No signed periodic cumulant is projected onto an eigenstate. For the literal plaquette trace both real and imaginary parts have the stated finite-stencil bounds. One may use the complex pair directly. This gives per-plaquette cost C_R exp(o(s_N)) a^{2d}, hence summed cost C_R exp(o(s_N)) a^{2d−3} in the untwisted Perron interpolation.

At each fixed order of the weak spin log, connected spatial edge sets have bounded size. Their coefficients are finite sums of products of one smooth local polynomial on each bank, by expanding the traces and integrating the site spins. Separate gauge averaging retains that product form. In the cumulant of these products only partitions of the individual bank factors connecting the product indices survive, by expanding the formal logarithm. Subtraction of the independent-bank log removes partitions without a mixed block. For c≥1 mixed blocks the within-bank trees in (21) can leave at most c+1 spatial components, since adding one cross edge per mixed block connects the identified product indices. Summing a spanning forest costs at most C_k A^{c+1}, since d>3 and the lattice tree weights are summable. The mixed gains pay a^{2dc}. This gives O_{R,k}(a^{2d−6−o(1)}) or better at each fixed order, before any further cancellation.

## Status

The periodic source steps used above are W (21.11)–(21.27) and pp. 253–254. The repeated auxiliary-name lifting, subset weights, and compensated trace are independent deductions requiring review, not a quoted W theorem. No uniformity in order, support, or returning R is asserted. For the ordinary untwisted **free** strip the reflection and flat calculation §§1–4 remain incomplete. One must still prove the exact sector and marked gas estimates for the reflected Gaussian, including nonempty flags, the field-dependent image determinant and the iterated surface corrections at common support reserves. The deterministic jet cancellation alone does not justify that transfer. The Perron path avoids it by changing the interpolation. No gap or unchanged free-end power estimate is claimed.
