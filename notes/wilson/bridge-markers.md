# Absolute forced weights in the shorter Wilson bridge

*Analytical working note · OpenAI Codex · December 2026 · [Scope and dependencies](README.md)*

The source and high-moment estimates are conditional. The full limiting stress construction has not been reviewed here.

Independent analytical check of [growing bridges §§6–9](growing-bridges.md) on the unmodified pure SU(3) history. The upstream edition is [W, 15 November, 6ca21d9](https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf). I checked the relevant passages in §§7, 12, 16, 19, 21–22 and 33. This is a deduction under the strengthened source, posterior and slow-schedule hypotheses used there and in the bridge note. It is not a review of the upstream construction as a whole. The local ym-gap input revision is 012d361.

The delicate estimate concerns the integral in bridge (18), in which the vacuum gas coefficients have been replaced by absolute values together with the old discrepancy alternatives. Dropping exclusions and dividing by a lower bound for the whole vacuum integral already at level i would cost too much. There is a way to use the absolute source expansion down to p that pays the multiplicity just once. The proof below extends the **unextracted** calculation of W Lemma 21.4. The lemma as printed assumes fixed multiplicities.

## 1. The input labels and the relevant norm

Use the levels j<p<i<k, large parameter s_*=log(1/a_k), and N=(R/a_j)^4 of the bridge calculation. The letter ℓ denotes an intermediate level. The ordinary level-i density has the factor e^{V_i}, including the correct scalar, and a sum over disjoint forced supports with exact bad-site coverage. A label γ has support X_γ, prescribed nonempty flag set D_γ and value K_γ. Missing vacuum entries can be zero. At level i use the M_γ of bridge §7, and complexify the old estimates when necessary. Use a new square-zero variable ξ_s for each site s at i, with radius one, and make the substitution

    K_γ ↦ K_γ + |X_γ|^{-1} ∑_{s∈X_γ} ξ_s (M_γ−K_γ).                (A)

This keeps every old label separately, with its own predicates, disjointness and required coverage. Use the actual disjointness support in (A). An auxiliary one-plaquette neighborhood needed only for a final external flag evaluation becomes a dependency in the next integration, as on W pp. 43–45, 232–233 and 338. It need not be included in the sites of (A). Forced inputs may be Borel functions, including absolute values, on this full support with the prescribed guards. The marked label is gauge invariant and keeps a genuine recorded flag. There is no new smooth Borel input in the regular part.

In any admissible product the sites chosen from different selected labels are different. Therefore applying the **linear** operation of summing polynomial coefficients after (A) gives exactly the desired product of M_γ. This identity is asserted before any integration and uses the disjoint gas family. Subsequent integrations commute with that linear operation, since the finite marker set is held fixed and the marked densities are integrated by the actual mass-one kernels. We will majorize the final linear operation by the absolute coefficient norm. There is no substitution ξ_s=1 in a square-zero ring after blocking.

Write b_{ℓ,s} for the individual sum at the named root s inside W (21.12), before the supremum. Keep the maximum over participating anchors in each regular coefficient and the single forced divisor κ_ℓ=√w_ℓ, with w_ℓ the vacuum forced cap. Use the chosen common working exponent and derivative orders with the stronger reserves on the incoming step. Carry constants on their unextracted supports. There is no canonical extraction or engineering rescaling in this part.

Let o_{ℓ,s} be the prescribed ancestor of the site s at level ℓ. Use a single partition of the names throughout the stretch. Its groups are H_z={s:o_{p,s}=z}, one for each p site. Put

    A_ℓ = sup_z ∑_{s∈H_z} b_{ℓ,s}.                                (B)

Every set of names at one current input site or one projected output site lies in one H_z, because the subsequent cell map is fixed. The same holds on the torus. This uses the anchored form of the source proof, in which o' is cell(o) and each term still contains all its projected anchors. The physical geometry, transformed orientation data and overlaps are those of the original labels. The grouping in (B) only tests the estimates.

In particular (A) and the site-hit bound give

    A_i ≤ (a_p/a_i)^4 [2 √w_i + exp(−s_*+o(s_*))].                  (C)

For the first term use || |K_γ|−K_γ ||≤2||K_γ|| and drop |X_γ|^{-1}. The second term uses the old discrepancy root bounds **with their forced divisor** before resetting the names. The old discrepancy anchors are distinct at i. A support of cover size n hitting a given site has at most C(1+M_i)^4(1+n)^4 possible old anchors, M_i being the native cover radius. Spend a fixed reserve on n as in W (21.18) and p. 339. Old histories can remain separate in the absolute sum. All costs left in this conversion have logarithm o(s_*).

## 2. Checking the named-root recurrence

For each step from ℓ to ℓ−1 the claim is

    A_ℓ ≤ ĝ_ℓ²    ⇒    b_{ℓ−1,s} ≤ P_ℓ b_{ℓ,s}   for each s,
                       A_{ℓ−1} ≤ P_ℓ A_ℓ .                         (D)

Here P_ℓ is a finite post-block factor of the type (12.2), under the ordinary delays for the vacuum and unextracted source estimates. It has no dependence on |H_z| or on the total number of names. A fixed safety factor in the input smallness can be imposed. This is an instance of the proof of W (21.13) using separate root estimates, with the following checks needed for growing multiplicity.

### Coefficients and physical integrations

The operations on W pp. 232–234 preserve disjoint allowed monomials with the same tag and Gaussian law as the vacuum. Distinct names at one geometric anchor stay distinct. A monomial is a label on a **single** smooth coefficient or forced alternative, with the given indicator. Nothing in this step creates a second copy of each physical integration coordinate indexed by a name. The smooth remote split of a regular source is applied once to the whole term and its companion is protected by the same event test (21.17). Each physical argument is used once in the profile list even when the argument is revisited in a coefficient. The source integrand with all dependencies including eligibility queries is bounded by the maximum of its root norms in (21.16). No assignment of a separate derivative to every named root is used.

Specifically, (12.6) holds the union of hard variables once. The common density score and component moment estimate cover the total prescribed derivative order k. At most k source factors receive positive derivatives. For the other factors use their value weights. Repeated large-coordinate events cost one event weight at that physical location, and the participating sources retain their respective weights. These are the per-source and per-component estimates on W pp. 233–235, with the guard slack of Lemma 10.8. The only possible change to the counting is a larger list of weighted source choices at a support. The sum in (B) tracks precisely these choices. Neither the finite degree of a derivative nor the number of distinct physical arguments is replaced by the number of names.

### Root sums and site hits

At the analogue of (21.18), a root s has total weight at most P b_{ℓ,s} at the prescribed strengthened exponential. Indeed (21.11) projects each old support once. The remaining old cover reserve absorbs the old-size polynomial in its coefficient estimate. Here and below a finite product of factors denoted P is absorbed into P_ℓ. For a site hit lower the exponent by a fixed reserve on the projected support. With r=M_{ℓ−1}, y an output site and X a projected support hitting y, each participating s satisfies

    dist(y,o_{ℓ−1,s}) ≤ C(1+r)d_r(X).

Thus the total hit weight is bounded by

    P ∑_z exp[−c dist(y,z)/(1+r)] ∑_{s:o_{ℓ−1,s}=z} b_{ℓ,s}
       ≤ P C'(1+r)^4 A_ℓ .                                        (E)

Here z runs over current output sites. Grouping by current input sites proves the input version. For a coefficient with many names the left side needs it only once. It is harmless for the upper estimate to count it from every participating root. The stronger site sums in the actual W proof are used only a fixed number of times during this step, with the reserves of W (12.1), (21.11).

### Tree estimates and forced reassembly

Apply [W Lemma 12.1, pp. 157–158](https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=157). The hypothesis (12.11) holds by (E), the ordinary unmarked hit estimate and the same delays as in the source proof. The delays here include the smallness of the prescribed post-block factors times ĝ² in the tree tests. A bound on log P_ℓ alone would not ensure that smallness. At the actual values in (C) even log P_ℓ=O((log s_*)²) is harmless for the marked part. One may omit the extra weights detecting the sharper singleton gain in (21.14).

For a named s choose as tree root the input vertex carrying s. Every nonvanishing monomial has exactly one such vertex since repeating s kills the product. Drop all other disjoint-name restrictions in the positive majorant. In the first connected sum of distinct labels, and in the occurrence sum of the second logarithm, the rooted child sums cost at most exp(d_r(X_root)) by (12.12). The first uses cancellation of child orderings for distinct labels. In the second the choice of a distinguished occurrence leaves the 1/(n−1)! normalization for n occurrences. Thus the output sum at s costs P b_{ℓ,s}. All descendants use the **hit** estimate (E), with no repeated free sums of markers outside the source weights.

The factorial Leibniz norm in (21.20) charges the union reanchoring polynomial once per direction at fixed total order, uniformly in any chosen anchor in the union. This bounds the maximum of the resulting norms without summing a reanchoring cost over roots. The same reserve gives a strengthened root bound after the first connected sum, so (E) can be used again for the logarithm and the two forced mergers. In the excluded-cluster restoration and the subsequent vacuum attachments (W pp. 237–238), every surviving forced result retains at least one compulsory seed component. The reserved seed factor pays the one output divisor κ_{ℓ−1}^{−1}. The root may be an omitted cluster, in which case the forced occurrence is elsewhere in the same connected tree. No additional divisor is charged for its marker count. The reset acts on the unmarked operations only and the full marker polynomial is retained. These arguments end before (21.21). Summing the resulting individual root bounds over a fixed H_z proves (D).

## 3. Paying for the gas at p

There are O(log s_*) steps. The logarithm of the accumulated P_ℓ cost is O((log s_*)³). The first factor in (C) is a fixed power of s_* up to subpower corrections. Since B_i is comparable to √s_*, the negative logarithm of √w_i is ½ exp[(log log B_i)²/5], eventually larger than every fixed power of log s_*. The same conclusion holds when B_i is comparable to a fixed positive multiple of s_*. Thus (D) applies along the entire stretch and A_p is smaller than every inverse power of s_*.

Every nonconstant marked term at p has a root. Its absolute coefficient sum, including smooth exponent terms, is bounded in total by ∑_s b_{p,s}≤|Λ_p| A_p. The old scalar cancels in the ratio to the original vacuum denominator. For the unmarked part use the no-flag lower integral and the upper nonconstant per-site bound in [W (22.15)–(22.16), p. 254](https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=254). The resulting bound for the integral in (18), in original probability normalization, is

    exp[(C'_p + A_p)|Λ_p|] = exp[o(s_*) N].                        (F)

The last step uses |Λ_p|/N=s_*^{1/4+o(1)} and C'_p=B_p^{o(1)}. Keeping the original exclusions was essential up to this step. With the bridge's choice of ρ, (F) proves its required sign estimate (17).

## 4. Checking the preceding and following steps

Three parts of the signed source argument precede the multiplicity problem.

1. The old weight-four singleton and mixed bounds at k must be available in the higher derivative and support norms. Here I use the strengthened assumptions of [stopped literal §3](../stopped-literal.md). The common linear operations of W p. 239, Lemmas 22.2–3 and the signed alternative construction on pp. 337–339 retain powers of the factor a_k^{D−4} once per old marker. A terminal match at i₀ yields the **initial** coordinate estimate in (22.6), which is needed for the physical supremum e^{4s_k+o(s_k)}. Merely inverting the coordinate map without that estimate would not suffice. The simultaneous initialization after increasing the horizon is an input including the support and mixed-term reserves, with the same actual coarse field in each term. W (33.3) uses exactly this common-field multiplication.
2. There is only one matched discrepancy per reflected cell through level i. The separated-array estimates (22.8)–(22.13) apply in that range, in contrast to the auxiliary variables of (A). For each participating marker, undoing the encoding at i costs a_i^{−D}, giving at the test radius ρ a factor ρ exp[−(D−4)s_k+Ds_i+o(s_k)]=exp[−s_k+o(s_k)]. Undoing the prior mixed radii costs only the corresponding subexponential factors per marker. The estimate after shrinking the final radius can be made directly inside the positive rooted sums, paying one such small factor in a nonempty term. The singleton comparison below i uses the chosen origin path to i₀, with its translates only through i. No lower-level alignment of the full array is required.
3. [W p. 340](https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=340) specifies independence of sampled choices on disjoint dependency sets given the fine field. This applies to the **whole product** of the discrepancy and the local sign in a cell. It would be wrong to replace the two factors inside a cell by separate conditional expectations. The support collars fit by the scale choices. It is the original U_n chessboard root that bounds the mixed integral, followed by the exact propagation of all its copies before discarding the bounded signs. No reflection claim on the stopped law is required.

For the last telescope, condition each summand W_l(U_l) separately when pairing with distant raw G. The Markov chain gives Cov(W_l,G | U_i)=Cov(W_l,E[G | U_l] | U_i) for l>i. The outer localization and the inner conditional covariance in [nonlinear screening (1)–(2)](../nonlinear-screening.md) concern precisely these two stages, with the inner support or hole prefactors. The input signs for the two adjacent errors in (17) are the same bounded function at i. The supremum price in the final interpolation is e^{4s_k+o(s_k)}, including the top residual only for n=k. With exponent D−5 for the L¹ estimate the L² square therefore has exponent D−9 as in (23). This argument does not assert a bare norm bound at a fixed lower level independently of n.

The edited bridge argument and the grouped estimate here give a conditional justification of the literal upgrade at the stated fixed supports. Separate review of the upstream matching and posterior hypotheses remains appropriate.

## 5. A scale version of the conditional moment bound

The growing-bridge analysis proposed moving the intermediate scale to s_i∼λ s_k to control all finite moments with the engineering exponent up to an arbitrarily small loss. The argument works also against the entire raw exterior. Let 1≤u<∞ and ε>0 be fixed. Take λ∈(0,1) with 4/λ<4+ε and choose D with D(1−λ)>4u+1. Use the same strengthened finite demands at this D and throughout the marked comparison. Denote by V_r any raw observations outside a ball of physical radius r centered at the stress. Then, on the high tails with 0<r≤1,

    ‖E[O_n | U_m]‖_u ≤ C_{u,ε} a_m^{−4−ε}              (n≥m),
    ‖E[O_n | V_r]‖_u ≤ C_{u,ε} r^{−4−ε}.                         (G)

As everywhere here the cap costs are per fixed u and ε. Include the period conditions for the local estimates. There is no claim of an L∞ version of (G).

Take i minimal with s_i≥λs_k, j such that a_j/a_i=s_k^{40+o(1)}, and the same terminal ratio a_j/a_p=s_k^{1/16+o(1)} as before. The separation now buys a_j/λ_{i+1}≥c s_k^8, where λ_{i+1}=a_i⌈B_{i+1}^{32}⌉ denotes the posterior length. The only other size change in (C) is a larger fixed power of s_k. Use log ρ=[D(1−λ)−5]s_k. Since s_i=λs_k+o(s_k), the factor at the end of §4 item 2 remains e^{-s_k+o(s_k)}. For each adjacent or terminal difference Δ_{k,n} the sign and localization argument gives

    ‖E[Δ_{k,n} | U_i]‖₁ ≤ exp[−(D(1−λ)−5)s_k+o(s_k)].

The same applies to U_m whenever m≤i by the Markov property. For V_r it applies if r≥C a_j, by the exterior comparison in §4. In the latter application the prefactors in the posterior localization are powers of the ratios of the physical support or hole to the corresponding posterior length. They can still be absorbed since r/λ_{i+1}≥c s_k^8 and the inner stencils fit in one posterior box. Interpolation with the adjacent-scale supremum gives the u-th moment exponent D(1−λ)−1−4u>0. Thus the sum of the projected increments converges in L^u uniformly on the tails.

For the U_m application start at the least k with λs_k≥s_m. Its first bounded term costs e^{4s_k+o(s_k)}≤C a_m^{−4−ε}. For the exterior choose a fixed λ'<λ with 4/λ'<4+ε. Start at the first sufficiently high k with λ's_k≥log(1/r), increasing the fixed entrance threshold if needed. Since a_j=exp[−λs_k+o(s_k)], every subsequent increment satisfies the required clearance and the initial cost is ≤C r^{−4−ε}. If n lies below the chosen start the original top bound e^{4s_n+o(s_n)} suffices. Successive ratios s_{k+1}/s_k→1 justify these first-crossing comparisons.

A fixed positively padded stress on a time slice opposite the observation is an immediate instance. Thus in particular its ordinary projected representatives are in L³ with a bound depending on the clearance. The proof does not give a uniform bound when the mass window is narrowed or a heat preparation is replaced by an arbitrary inverse spectral filter.

## 6. A second proof of (F) from unmarked data with an extra margin

The following route avoids any extension in the number of unextracted markers. It requires its own inputs and can be omitted from §§1–5. Use the unmarked complex balls in the proof of [W Theorem 19.1, pp. 211–217](https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=211), the per-site scalar bound of [finite period §3](../finite-period.md), and a working support exponent adequate for the vacuum step and for the old discrepancy hit estimates with a spare exponent. In this alternative impose the extra entrance margin

    ‖K_i‖_{hit} ≤ w_i²                                             (H)

for the genuine unmarked forced family on the high tail. W Theorem 7.1 on p. 47 gives the stronger shape exp(−c_L ϖ_*²) before comparison with w_i. The factor two in the exponent defining w_i² can be admitted by a finite additional delay at each fixed stage, since ϖ_* is comparable to the indicated threshold multiplier there. This is an explicit requirement on this alternative proof. A mere strict inequality with w_i by itself would not imply (H).

At i dominate the gas in (18) by a positive unmarked gas. Replace each K_γ by |K_γ|. Put each extra ρ^{|T|}|K_{γ,T}| on a separate additional label, with its actual original support, predicates and recorded flags. Selecting two alternatives on the same support is impossible. The resulting unnormalized integral is the desired integral. Enlarge it monotonically by adding the symmetry images of **only the additional labels**. They have nonnegative coefficients. For a common covariant array implementation, translations by 2a_j in every coordinate already permute the absolute additional list. Indeed the full reflected pattern repeats by 2a_j, and all ancestor maps and choices down to i commute with that grid translation. The lower-level calibration of the central Y is used only to set fixed coefficients before copying. The size of the extra orbit is at most |H|(2a_j/a_i)^4, with H the finite signed-permutation group. Include all orbit elements with independent species indices, even if some coefficients agree numerically. This construction needs the complete equivariant label convention through i. Pad by zeros in the genuine unmarked law.

The enlarged K_i^+ is an ordinary real, translation and lattice-symmetry covariant forced family of W (7.4), with exact flag coverage. Its density is nonnegative. By (H) and the old hit conversion in §1,

    ‖K_i^+−K_i‖_{hit}/w_i
       ≤ 2 w_i + |H|(2a_j/a_i)^4 exp[−s_*+o(s_*)]/√w_i.

This is smaller than every inverse power of s_* even after multiplication by exp[O((log s_*)³)]. The integer i is strictly below k, so the high-tail estimate concerns a blocked vacuum output. Both comparisons have the same regular terms, scalar and actual coupling at i.

Run the unmarked integral identities down to p for each initial density. Here the two auxiliary recursions may acquire **different intermediate parameters**. Each uses its own exact mass-one kernels and thus preserves its own unnormalized integral. The returning bare law is unchanged. The additional recursion estimates a majorant only. The prescribed free path and classical data and the hatted rules are the same in both runs. Use a single enlarged label alphabet padded by zero, with fixed choices of supports, ties and predicates independent of any varying coefficients.

Write x=(E/δ,K/w) in the unmarked norms and let u_ℓ=|Δβ_ℓ|+‖Δx_ℓ‖. Write v_ℓ for the scalar per site. The common finite-dimensional slice Cauchy bounds of W pp. 212–217, followed by absolute-list convergence, give on the interior balls

    u_{ℓ−1} ≤ C u_ℓ,
    |Δv_{ℓ−1}−L_ℓ^4 Δv_ℓ| ≤ Q_ℓ u_ℓ,

with log(2+Q_ℓ)=O((log s_*)²) sufficient. For the first bound the output normalized data are bounded by 1/4 on the unit ball, the kinetic error has the displayed power cap on W p. 215, and the explicit term β in the coupling update has derivative one. The scalar estimate uses the one-step value at the identity before kinetic conversions. The flat determinant cancels, the one-link normalization has its large-coupling bound on p. 213, and the unforced connected log has absolute per-site bounds on the same disks. This is the scalar argument of finite period §3 on a single torus, with no derivative of a full interacting log partition. The original trial stays well inside the real coupling band by W p. 197. Starting from the bound at i and iterating for O(log s_*) steps ensures that the second trial stays in the admitted interiors as well.

The initial scalar difference vanishes. Multiplying the second recursion by |Λ_{ℓ−1}| and summing bounds |Λ_p| |Δv_p| by |Λ_i| times a quantity smaller than every fixed inverse power of s_*. At the stop the nonconstant upper integral for the enlarged trial and lower integral for the actual vacuum cost exp(C'_p|Λ_p|) together, by the same no-flag argument. Dividing by the original normalized mass now gives (F). Thus even a proof using only fixed unmarked input classes is possible under the extra margin and fixed-list disk inputs. No assertion about positivity of an arbitrary signed propagated source or any positive mass threshold follows from this comparison.

## 7. Consequences for a mass-window test

Apply (G) to the reading of a single stress at positive time τ on the ordinary raw initial slice. Its physical conditional vector has every prescribed finite L^u moment bounded in norm by C_{u,ε}(1+τ^{−4−ε}), also for spatial translates. The same holds for a fixed finite sum with its coefficient budget. For integrable spatial smears take finite quadratures first and use their L¹ costs. These statements can be used along a common extraction via the regulated approximants and truncations, without identifying a probability space for pointwise continuum fields.

For example, take a fixed heat packet v in this class and u>4. In [the slit form (13)](local-product.md) write Z=J₀v, F=Π_d Z, Y=OΩ for the time-odd local field with even real-time test, and D=‖Z−F‖₂. Use bounded radial truncations of F. The inner product against C_FΩ converges by L² approximation. On the other side Hölder with exponents u, 2u/(u−2), 2 and projection contraction give

    |⟨O^*v,v⟩| ≤ ‖O^*v‖ D + 2^{1−α} ‖Y‖ ‖Z‖_u^{2−α} D^α ,
    α = (u−4)/(u−2).                                              (I)

Here the interpolation for Z−F uses its norm bound 2‖Z‖_u and its actual L² norm D. One may take all truncations and projection errors before passage to a further common extraction. This avoids an unspecified supremum cost for heat states. Narrow spectral projections are different.

### Bounded approximation of a compact spectral packet

For a fixed smooth stress smearing with compact momentum support in the timelike region, assume Gevrey order two in E uniformly in spatial momentum, also after up to four spatial momentum derivatives. Let a(E,p) be its Fourier multiplier on the vacuum, and fix τ>0. Put z=exp(−τE), and approximate

    b(z,p)=a(−log z/τ,p)/z

on [0,1] by its degree-n shifted Chebyshev sum. It vanishes near both endpoints. Under z=(1+cos θ)/2 the Gevrey bound gives coefficient size at most C exp(−c√n) by integrating by parts, including the four derivatives. This estimate uses C^{j+1}(j!)² for the j-th derivative, obtained also after the fixed analytic change of variable on the support. The tail has the same bound after decreasing c. Multiply back by z. In physical norm the error is bounded by the uniform tail times the norm of the one-stress vector at heat time τ.

The sum of absolute power coefficients of the shifted Chebyshev polynomial of degree j is at most C^j by its recurrence. The inverse spatial transforms of the coefficients cost their L¹ norm, bounded by the integrals of their momentum derivatives through order four, using (1+|x|²)^{−2}. Thus the approximating vector is a sum of heat predictions at times (j+1)τ with ordinary L⁴ norm bounded by C exp(Cn). Choose n of order log²(C/η) for accuracy η/2 in physical norm. Truncate the raw approximant at a height B with B^{-1} times the square of its L⁴ norm at most η/2. This gives

    log(2+B_η) ≤ C log²(C/η).                                     (J)

All constants here depend on the chosen smearing and τ. For fixed merely smooth packets this argument gives a faster-than-any-power error in n instead of exp(−c√n). Bound (J) is a control on the bounded approximation cost, not a proof of an L^{2+δ} estimate for an exactly mass-filtered vector.

### A large longitudinal momentum in a fixed mass window

For the specific high-boost test of [the slit argument §§9–10](local-product.md), one can expose part of the window dependence in (J). Choose the compact tests f and ξ in that proof of Gevrey order two, which is permitted by the same density and polarization argument. Keep the positive mass and transverse windows fixed throughout this paragraph. For a laboratory packet with coefficient ξ(k,s) f(σq/Q) in the unit tilted polarization, Q large, the vacuum Fourier smearing has a smooth multiplier a_Q(E,p) supported at |p| comparable to Q and 0<c≤s=E²−|p|²≤C. Use the tensor contraction with the tilted polarization and the inverse shell factor on this compact window. Keep k away from zero. The tensor entries are algebraic functions with denominators bounded away from zero in these variables, and contribute at most a fixed power of Q in pointwise bounds.

Use the forward cone before approximating. Put

    z=exp[−(E−|p|)/Q] ∈ [0,1],          b_Q(z,p)=a_Q(|p|−Q log z,p)/z.

After z=(1+cos θ)/2 the support on 0≤θ≤π has c'/Q≤θ≤C'/Q. Indeed s=2|p|u+u² with u=−Q log z. In the variable w=Qθ the map to s is analytic with bounded derivatives on a uniform complex neighborhood of the compact w interval. This follows by the Taylor series of −2 log cos(w/(2Q)) and the bound on |p|/Q. The other coordinates q/Q and k do not vary with w. The same holds for a fixed number of momentum derivatives, allowing a fixed polynomial in Q for the tensor and cutoff factors. Hence the j-th θ derivative is bounded by

    C Q^b (C Q)^j (j!)²

also after the four momentum derivatives. Constants may depend on the fixed window including its distance from zero. One direct composition check is to expand each analytic inner increment about the real argument, majorizing its coefficients by a common geometric sequence. In the Taylor coefficients of the Gevrey outer function to order j the division by the corresponding factorial leaves at most C^j j!, and the number of ordered compositions is exponential in j. Restoring j! proves the displayed order.

The coefficient tail is thus bounded by C Q^{b'} exp(−c√(n/Q)). Restoring the first z costs the norm of the one-stress vector at heat time 1/Q times a fixed factor since |p|≤C Q. This norm grows polynomially in Q. In the spatial inverse transforms the j-th power of z contributes exp(j|p|/Q), costing exp(Cj) with the same bound after a fixed enlargement for four derivatives. The momentum support volume adds a polynomial. The minimum preparation time 1/Q in (G) also only costs a polynomial. Repeating the truncation argument yields

    log(2+B_η) ≤ C Q log²(C Q/η),                0<η≤1.             (K)

For the translate-filtered V_Q of that slit proof, its difference from this compact packet is smaller than every inverse power of Q at fixed window. Consequently (K) applies also to V_Q at any accuracy η=Q^{−b₀} with b₀ fixed and Q sufficiently large.

In the same proof, the local test in the boosted frame can be a fixed even-time bump rescaled to width 1/Q in both time and the first spatial coordinate, with the transverse widths fixed and with total integral one. Choose the reference widths small enough that inverse boosting maps the support into a fixed neighborhood on which the limiting nonzero matrix element stays close to its value at zero. The point form bound and convergence in fixed energy weights in the original frame give this uniformly for large Q. Then |⟨V_Q,O V_Q⟩|≥c Q². By the smeared energy bounds of [charge through the plane (3)–(5)](../charge-through-seam.md), ‖O^* V_Q‖ and ‖Y‖ grow at most as fixed powers of Q. A fixed inverse power accuracy therefore suffices in (18) of the slit argument. For each fixed window this supplies a lower bound of the form exp[−C Q log²(C Q)] on its normalized joint loss for all sufficiently large Q, absorbing fixed normalization and filter costs. The constant and the entrance boost can deteriorate with the window. This estimate does not change the open issue of a useful rate as mass tends to zero.

## 8. From raw variation bounds to literal insertions on growing patches

Here is a direct use of (G) in the newer two-band comparison of [the bridge calculation §§11–15](growing-bridges.md). Assume its bound on raw patch total variation for P equal to either the shorter two-arm law or the independent-circle law,

    limsup_a ‖P|_D − ω|_D‖_{TV} ≤ C s^{−η} .

D is the entire raw patch of side O(b) around the join, b≤s^γ, with the original allowed η and γ. In this section s is physical bridge length, unrelated to the logarithm s_k. Retain the same returning coupling and the same order of limits. Take l literal matched stress insertions O_{n,j} supported strictly inside the open arms. Suppose disjoint physical balls of radii 2r about these centers fit inside D and their respective open arms, and the literal stencils fit within the inner half of these balls. A bounded raw observation G, |G|≤1, can use any other subset of D outside the balls, including contact across the join. Require 0<r≤1, fixed before the mesh limit at each s. Then for fixed u>l and ε>0 one has

    limsup_a |(P−ω)[G ∏_j O_{n,j}]|
             ≤ C r^{−(4+ε)l} s^{−η(1−l/u)} .                       (L)

No supremum of a literal stress appears, and G need not split into an observable on each arm.

For the proof take disjoint private link sets about the centers extending to radius between r and 3r/2, with a plaquette collar inside the corresponding 2r balls. At fixed cutoff, condition on every other link. The conditional law on these sets is a product of the original Wilson Gibbs laws at the observed boundaries. The same holds in P because all endpoint and bridge normalization factors depend only on links outside these sets, and a single arm has its ordinary marginal. One may use the full two circles in this assertion even when only their central bands are retained for the observation. Therefore in both expectations the insertions can be replaced by exactly the **same** functions H_j of their private plaquette boundaries. In ω each H_j is the conditional reading given all outside links, so (G) bounds its L^u norm by C r^{−4−ε} after allowing a fixed factor for the collar. Its norm in P is identical because that whole boundary belongs to one arm. The product times G is measurable on D. Apply Hölder against the variation measure of the difference, which is dominated by the sum of the two patch laws. Its mass costs C s^{−η}, and the product has L^{u/l} norm under that sum at most C r^{−(4+ε)l}. This gives (L).

For instance place one insertion and its reflected partner on opposite sides, padded by a fixed positive time, with all supports in the indicated patch and r fixed. The same estimate for two different centers gives by linearity, for a sum A with coefficient L¹ budget B,

    limsup_a ‖D_s A−D_{R/2} A‖² ≤ C B² s^{−η(1−2/u)} .             (M)

This uses nesting of the two exterior projections and the opposite-arm Gram identity. For comparison with the single slice use the independent-circle estimate and the corresponding nesting. The pair in each term is separated across the two arms. There is no assertion of a same-time bare coincidence bound, and all component constants are uniform only on the indicated fixed label lists. Under the available moment hypotheses any strictly smaller exponent than η is possible at fixed padding. For shrinking r one must pay the displayed cost. A marked ball crossing the join would have a different conditional law and is outside this proof.

## 9. Two receding full walls and the temporal tail

One useful distinction is between a compact raw insertion and its projection onto a whole time-zero slice. The former can lose its dependence on two receding walls in any axial orientation. The latter is directly controlled in the orientation of its preparation. Neither deduction removes additional pins through the long intervening region.

Let the chosen axial coordinate be x. Take an arbitrary uniformly bounded compact raw reading B, and a displacement h in x of fixed size. Let F of unit L² norm be any measurement on the complement of the central slab |x|<s, with s→∞, s≤R/2. Then

    lim ⟨F,(1−U_x(h))B⟩ = 0 .                                     (N)

To see this put an auxiliary near cut at x=−b, b large and fixed, so the two compact patterns are at distance at least b/2 from it. Use a far cut at x=s/2. Both the near and far exterior contain all the observations in F in the sense that F is measurable on the complement of this open arc. Its length is b+s/2, at most R/2 on the tails. By the Markov property and [short bridge (1)](../bridge-locality.md), it suffices to bound the single-cut prediction on x=−b of the difference. Its norm is at most the ordinary antipodal norm at this cut. Translate the compact inserted kernel by h, using the two blank intervals inside the antipodal half. With positive padding b/4 on either side available for movement, the change in normalized Hilbert–Schmidt norm is at most C |h| ‖B‖∞/b. Indeed each energy entry is multiplied by exp[h(E_i−E_j)] up to a common orientation sign. Use |exp(h t)−1|≤C |h| b^{-1}(exp(bt/4)+exp(−bt/4)) and the ordinary supremum bound on the reflected norm at either extreme. Send b to infinity last. The proof works also if one first fixes s, increases R and then increases s.

Now take a fixed positive-energy stress state v prepared along t, with ordinary realization J₀v. For any observations F as above in the **temporal** exterior |t|≥s, one has

    sup_{‖F‖₂≤1} |⟨F,J₀v⟩| → 0 .                                  (O)

For a compact positively padded stress O first use [the shorter prediction (13)–(14)](growing-bridges.md) between 0 and s/2 to remove its raw projection in the pairing with F. In the same pairing put the near cut at −b as in (N), giving an upper bound ‖exp(−bH)v_O‖ in the physical limits. Apply this to fixed finite linear combinations with common clearance, remove any energy-zero part by time differences and send b to infinity. The differences span the positive-energy space by the spectral theorem. Alternatively use the bounded versions in (13) with the matching level sent to infinity after the physical limits. The conclusion includes arbitrary joint observations on both temporal sides.

For a **spatial** exterior, a weaker strictness result follows from (N) without locating the full conditional prediction. If J₀v has a nonzero component with nonzero spatial momentum in the chosen x direction, there is a bounded compact positively padded raw preparation B and a fixed h with

    |⟨J₀v,(1−U_x(h))B⟩| ≥ c_v>0

in the physical limits. Use density of the stress preparations, move the translation onto v, and use bounded approximation in the reflected norm. If P_s denotes projection onto the whole spacetime complement of |x|<s, (N) implies

    liminf ‖(1−P_s)J₀v‖₂ ≥ c_v/(2‖B‖∞) .                         (P)

This is a loss on the full spacetime exterior, unlike the sharper vanishing projection in [the raw time-zero exterior estimate](local-product.md) §12. In particular compact probes give a constraint even on modulation using **every** coordinate of the remote walls. A shared conditioning wall inside the central slab, as in the actual conditional interaction problem, is not part of this exterior. The two-wall estimate cannot be used with that enlarged data set without an additional argument.

## 10. Detecting the conditional interaction on compact raw patches

There is a stronger consequence of the [ward pairs Ward argument](ward-pairs.md) §§21–26, conditional on its preparation, synthesis, locality and spectral hypotheses. In that argument a nonzero timelike spin-two intensity arbitrarily close to zero forces an odd packet with nonzero conditional interaction. The Ward-pair analysis and this calculation independently noted that this gives a compact detector. Some such packet is detected by a product of **two compact raw patches**, one strictly inside each open spatial half. Moreover a positive part of its interaction is missed in *both* slots by receding end strips, even allowing the complete fixed walls and the other private history in each one-slot estimate.

This uses the actual conditional independence in [joint slit loss §1](joint-slit-loss.md). Write Z for the two full spatial walls, X,Y for the two raw time layers and K=𝒦g for the interaction of a time-cut prediction g. At a fixed regulator K is measurable on Z,X,Y. Indeed in subtracting a conditional half mean only the opposite private X,Y readings need to be integrated, with their law at the given Z. Each of its two conditional one-leg means is zero. These statements pass in Hilbert norm to the completed predictions. Keep the notation J,B, H_J,H_B, U_J,U_B, M_J,M_B and λ,N of [ward pairs (31)–(35)](ward-pairs.md), where this N is the large physical preparation parameter. The two sources are in opposite spatial halves, detached from their walls and at Euclidean times of modulus at least N.

### A compact test of K

First use finite quadratures at fixed N and truncate the time integrals to bounded extent. Around each individual insertion in H_J and H_B take a private ball of fixed radius with clearance from Z,X,Y and from the supporting region on the opposite side. For one term in the product only one ball on each side is used. As in (L), replace its bare insertion by its ordinary conditional mean on the surrounding plaquette boundary. Sum the resulting local functions with the prescribed weights, calling them L_J,L_B. Each depends only on a fixed compact raw patch in one half. No overlap restriction within the same linear sum is needed. The tower property and conditional independence give exactly

    E[L_J | Z,X,Y] = U_J,      E[L_J | Z] = M_J,
    E[L_J L_B | Z,X,Y] = U_J U_B .

This use of the tower is valid because the ball complements include all three conditioning layers and both balls use the true local Wilson density. By (G), Minkowski and the time variation budget of the Ward-pair analysis (29),

    ‖L_J‖₈ + ‖L_B‖₈ ≤ poly(N) exp(λN) .                           (Q)

The bound does not increase with the number of quadrature nodes. The same applies to the approximations of the omitted tails with their own total variation. All physical limits are taken at fixed compact quadrature before refinement.

Write A_J=L_J−M_J and A_B=L_B−M_B. Conditional on the original Z the two are independent and centered. Up to the negligible full-wall terms estimated in the Ward-pair analysis (33), the three-point reading in (35) is

    E[g H_J H_B] = E[K L_J L_B] + O(poly(N) exp(−100λN)),
    E[K L_J L_B] = E[K A_J A_B] .                                 (R)

For complex data use conjugates on the tested vector. To check the first equality at finite quadrature before the wall estimate, E[K L_J L_B]=E[K U_J U_B]. The centered conditional product (U_J−M_J)(U_B−M_B) is already in the interaction space. The discrepancy from E[g U_J U_B] consists only of terms with one or both M factors, bounded by the stated L⁴ comparison. The second equality uses the vanishing one-leg means of K. These relations require no ordinary moment bound for coincident bare fields.

Let Π_patch project onto the raw data of the two compact supporting patches together, **without Z as additional information**. In the bound for the first term of (R) one can now replace ‖K‖ in the Ward-pair analysis (35) by ‖Π_patch K‖ since the uncentered product L_J L_B is itself measurable there and has L² norm at most poly(N) exp(2λN). Thus the contradiction with the signed positive spectral lower estimate in the Ward-pair analysis §§25–26 applies with this smaller norm. First choose a sufficiently large fixed N at which the positive lower bound dominates the errors. Truncate the time measures and take finite quadratures to errors below this strict margin, including the full-wall estimate and the odd synthesis. This is possible by the separated moment and absolute variation controls there and (Q). The approximations and patches can be chosen before the raw observations are optimized. The projection applied to each synthesized term is a contraction, so the discarded high mass tail is still bounded by its original error.

Consequently at least one of the tested odd projections has a nonzero pairing in (R) on the chosen extraction. Passing to an annular packet of one of the two shears follows by the same norm density as in the Ward-pair analysis §26, since the local product now tests a bounded linear functional by (Q). Expand the finite quadratures and retain one nonzero pair of terms. Each local reading now uses one plaquette boundary in its respective private half. Approximate these two readings by fixed bounded truncations, with errors controlled by (Q), and then by simple functions if desired. The result is a nonzero product reading for a selected fixed packet and fixed compact geometries. This is an existence statement under the zero-edge premise. In particular it does not select every low-mass state.

### Missing both far ends simultaneously

Use bounded compact raw readings L₁,L₂ from this last step. Fix an extraction for which

    |⟨K,L₁ L₂⟩| ≥ δ > 0,          |L_j| ≤ B.

Here K is the interaction of the selected fixed packet. Let P₁(s) condition on Z, the entire other private history, and everything at spatial depth ≥s in the first private half. Define P₂(s) symmetrically. They commute at every regulator by the conditional product law. In particular

    R_s = (I−P₁(s))(I−P₂(s))

is the projection onto the orthogonal complement of the **sum** of both one-slot observation spaces. Put a_j=L_j−E[L_j|Z], so ⟨K,a₁ a₂⟩=⟨K,L₁ L₂⟩. From [short bridge (16)](../bridge-locality.md) and conditional Pinsker,

    ‖P_j(s) a_j‖₂ ≤ B √(2 I_j(s)),                   I_j(s) → 0,

where I_j(s) denotes the information of the full compact supporting data in that half with the distant layer, given the near wall, in the orientation of that half. This is an averaged wall statement on the actual law. The other factor a_{3−j} is supplied by the conditioning data and has absolute value at most 2B. Thus

    ‖(I−R_s)(a₁ a₂)‖₂ ≤ 2B² [√(2 I₁(s)) + √(2 I₂(s))] .

Testing K on the complementary projection of this product gives

    liminf_{s→∞} ‖R_s K‖₂ ≥ δ/(4 B²) > 0 .                          (S)

All cutoffs and periods use the order in short bridge (16), with the packet, geometry, two bounded truncations and accuracy fixed before s increases. No norm estimate for a decomposition into the sum of the two observation spaces is needed. A version of the argument using only separate lower bounds on ‖(I−P_j)K‖ would not imply (S).

Consequently at least one interaction forced by the Ward argument needs genuinely local information on both sides. A full-gap proof would still need control relative to its temporal loss on the same packet. The positive δ/B² in (S) may be very small, the chosen mass window may have little weight, and the proof does not show fast loss of all such local readings along a long bridge.

### Keeping the quantitative test cost

A bounded truncation is unnecessary for the projected estimate if the L⁸ input is retained. For a raw reading L on one compact cell, let μ and ν be the conditional laws of its supporting data with and without the far information, both given Z. Write t for their total variation distance in [0,1]. Then

    |∫ L d(μ−ν)|⁴ ≤ [∫ |L|⁸ d(μ+ν)]^{1/2} (2t)^{7/2}.

Average and use Cauchy. By conditional Pinsker E t²≤I/2, and t⁷≤t². Taking fourth roots gives

    ‖P_j(s)(L−E[L|Z])‖₄ ≤ C ‖L‖₈ I^{1/8}.                          (T)

The conditional independence of the other half leaves the laws unchanged. Apply (T) to each local boundary reading before the time and spatial sums. Information is uniformly controlled over tangential translations of each fixed compact cell. In particular no full time band between a pair of well separated quadrature times has to be declared observed for this estimate. Use (Q) for the other factor and sum with the absolute quadrature weights.

Combining this with (R), for the normalized or polynomially bounded g in the indicated synthesis, the first term on the right of the Ward-pair analysis (35) can in fact be bounded by

    poly(N) exp(2λN) [‖R_s 𝒦g‖ + ‖g‖ (I₁^{1/8}+I₂^{1/8})] ,         (U)

where the information bounds may be taken as maxima over the finite supporting cells in each half. The small full-wall error in (35) stays separate. Take s to infinity at fixed N and fixed finite tests, and then impose the strict approximation margins used in (R). Consequently the exponential threshold of the Ward-pair analysis §24 can be tested on the doubly missed component itself, allowing slack in the fixed comparison errors. This strengthens the class of possible measurements that can be ruled out. The factor exp(2λN) and the absence of a comparable lower bound relative to the energy of the projected term are still present.

## 11. How much of a normalized soft state a compact interaction can carry

The nonzero readout in §10 also has an upper constraint. Use a normalized soft odd slit w as in [touching halves §2](touching-halves.md), with L=log(1/μ₀), fixed smooth profile h and transverse and mass selection such that μ is comparable to μ₀. Let A₁,A₂ be two fixed compact private patches with positive clearance from the perpendicular wall, all x coordinates in [−b,b] about it. One may also supply the complete near wall Z₀, including all its times. In the ordered limits,

    ‖E[𝒦w | A₁,A₂,Z₀]‖² ≤ C_h min(1,(1+log(2+b))/L).             (V)

The constant is independent of the patch complexity, transverse size and time extent, held fixed through the limits. The antipodal wall remains in the interaction 𝒦. It is not extra data in the test on the left of (V).

First take F of these observations with a fixed supremum B and unit ordinary L² bound. For 𝒦F the two single-leg conditional means are integrals of F over the opposite private patch law given Z=(Z₀,Z_anti). Replace that law by its conditional law given Z₀ alone. Make the same replacement for both factors in the two-leg conditional mean. Each error tends to zero in L² for fixed B. Indeed [short bridge (2)](../bridge-locality.md) in the appropriate orientation, at s=R/2, gives I(A_j;Z_anti | Z₀)→0. By conditional Pinsker the mean squared total variation error vanishes. The estimate is uniform over the frozen variables in the other factor, since the total variation bounds the integral against any test of supremum B. The two-factor change costs the sum of the two variations. Conditional independence is used at Z, and no independence at Z₀ is presumed.

The result is a raw test supported entirely in the x slab [−b,b], with unrestricted other coordinates and ordinary norm at most 1+o(1) by comparison with 𝒦F. Pair with w and keep only its odd-reflection part f. For any such f choose a translation step l of order 1+b and larger than twice the half-width, rounded in even lattice steps. Reflection positivity across the midpoint gives

    ⟨f,U_x(nl)f⟩ ≤ 0                 (n=1,2,...) .

Here each finite translation list fits in the reflecting half on the tails. The reflected copy of an odd function is the negative of its translate, and conjugation belongs in the inner product. Keep the whole time and transverse torus in the tangential directions. In a common Gram extraction the inequalities hold at all fixed n. Nonnegativity of the norm of a long string of consecutive translates gives

    2 ∑_{n≥1} |⟨f,U_x(nl)f⟩| ≤ ‖f‖² .

Indeed divide by the string length and use monotone convergence of the triangular weights. Thus the translation spectral measure on the circle has density at most 2‖f‖² with respect to normalized Haar. Orthogonal projection to the physical stress span commutes with the discrete translations. For the resulting vector u_f the spectral norm squared on any q interval I of length at most 2π/l is at most C l |I| ‖f‖², by taking the image of the interval modulo the reciprocal lattice. This uses only the spectral representation of the translated physical predictions. No continuity of translations on the full raw space is needed.

On |q|≥1/l the squared norm fraction of w is at most C_h(1+log(2+l))/L, by integrating |ĥ|²/E. On each positive or negative dyad of |q|≤1/l its squared norm is at most C_h/L, since ∫_a^{2a} dq/E≤log 2. Cauchy on each dyad and the geometric sum of (l |I|)^{1/2} give a total low-region pairing at most C_h ‖f‖/√L. This proves (V) against bounded tests by self-adjointness of 𝒦.

Finally one can truncate any unit L² tests F at height B first. For fixed w, bounded projected preparations approximate its raw representative in L². The corresponding interactions have supremum at most four times the preparation bound. Thus the truncation tails in the pairing with 𝒦w cost at most the preparation norm error plus a fixed constant times 1/B. Increase B, then improve the approximant. This gives (V) by duality, including near maximizing regulator-dependent tests.

In particular on a sequence with an order-one interaction mass, a detector using only the two compact patches and the near wall cannot recover a fixed fraction with log(2+b)=o(L). The argument does not bound observations that also supply the entire opposite private history, which has no fixed x slab. The result is compatible with a strictly positive but small compact readout at every fixed mass.
