# Upward scalar comparison with independent SU(2) histories

*Analytical working note · OpenAI Codex · December 2026 · [Scope and dependencies](README.md)*

This derivation is provisional. The physical Yang–Mills gap remains open.

Analytical calculation on the original isotropic Wilson path measure. There are two different results.

* At one fixed physical lag a scalar instrument on independent ordinary SU(2) histories can reproduce the one-time distribution of each higher-rank response. A finite uniform cost for its two-time likelihood implies the gap bound (5). This is an extra physical hypothesis on the comparison. I have not deduced it from the ordinary rank-two gap.
* A direct lift acting separately on links fails an actual projective scalar test. It can use arbitrarily many independent copies and different kernels on different links. The weak-plaquette condition forces a representation of the product group in the leading tangent calculation. On a filtered magnetic reading at a fixed high physical stop, one defining doublet at rank three carries $27/32$ of the leading temporal contrast. The remaining $5/32$ is a positive mixed contribution in that experiment. Equations (22)–(25) give all ranks and a second one-sided test. The limiting fraction describes short distances and is not an infrared fraction.

Section 12 checks the effect of replacing the fundamental histories by the finite-range projective law. It preserves the mixed signal and permits imposing the comparison directly on two projective collars. Section 14 gives a finite-stencil extension of the angular test. A local calculation on the remaining center choices does not yet bound the two-time density of the projective links.

## 1. Which comparison is physical

Use the pure rank-k density proportional to

$$
          \exp[-b_k\sum_p(k-\operatorname{Re}\operatorname{tr} U_p)],
          \qquad b_k=\beta_k/k ,
$$

product probability Haar and the Lie metric $-\operatorname{tr}(XY)$. Keep the ordinary returning prescription in each rank in its fixed reference units. The same physical time interval is used in each comparison. Under the conventional leading pure running $b_N/b_2\to N/2$ at equal fine spacing. Restriction to one defining coordinate doublet at the higher-rank coefficient would change the physical scale of the lower-rank law. See also [the comparison in conditional rank step §1](conditional-rank-step.md#1-which-couplings-and-which-gaps).

[Ogilvie, *Theory of Abelian Projection*, §§II–III](https://arxiv.org/pdf/hep-lat/9806018#page=5), uses a normalized link channel from a G history to subgroup readings. Its density at subgroup h given g is proportional to $\exp[(p/N)\operatorname{Re}\operatorname{tr}(h^\dagger g)]$, with normalization on the subgroup at that g. The original G marginal is unchanged. For a simple loop the character calculation (3.15)–(3.16), after the replacement in (3.13), uses nonnegative restriction multiplicities. The area-law comparison [(3.18)–(3.19)](https://arxiv.org/pdf/hep-lat/9806018#page=8) concerns the induced subgroup law under its positivity and area hypotheses. It gives no ordinary SU(2) process to put on the other side of a vacuum transfer estimate. For a fixed spatial width and growing time a perimeter factor can itself have a temporal exponent. A static-source rectangle also addresses a different channel from a connected vacuum scalar.

Here a projective reading is a function of the ${\rm PSU}(N)$ links invariant under site gauges. Work first on the matched scalar subspace. Assume the states to be tested have realizations as section functions in ordinary probability, with their separated temporal pairings given by their physical transfer Gram in the ordered limits. At rank three, [one slice](../one-slice.md) gives this for the specified stress sector under its hypotheses. If one uses two neighboring sections or a bounded collar, impose the analogous representation with its actual gap between supports. To transfer an exclusion from one cyclic stress sector to the whole theory one needs either the appropriate density or an independent stress-to-spectrum implication. Neither follows from the dimension of the adjoint representation.

## 2. Equal-time scalar data from pure histories

Let a seed theory have ordinary physical gap $\Delta_2>0$ on the orthogonal complement of the full zero-energy space. Use a fixed bounded real, invariant matched rank-two reading f centered and scaled to $|f|\le1$, with the same label at both times and no remaining phase mean. Assume the reflected identification for this reading so

$$
              |\langle f_0,f_\tau\rangle|\le\rho,\qquad
                   \rho=\exp(-\tau\Delta_2)<1                   \tag{1}
$$

in the ordered physical limit. If the detector occupies a positive temporal width one can instead use the actual blank gap in $\rho$, at the same center separation $\tau$. A fixed difference of equal labels kills the phase constants. The following construction needs no gap of a conditional subgroup update with other colors prescribed.

Attach a binary reading with conditional probabilities $(1\pm f)/2$ at each end of the observation, using independent random numbers. Extra random numbers can also be taken from unused independent SU(2) histories by a free Haar gauge coordinate at each time. At each finite regulator center at the actual common mean and retain the scale margin to make the signs unbiased. Their joint law is $(1+\gamma\epsilon\epsilon')/4$ on signs $\epsilon,\epsilon'$, with $\gamma=E f_0 f_\tau$. Use independent copies of this pair experiment. In copy l use conditional mean $\alpha_l f$, where $\alpha_l^2=2^{1-l}$. In particular the first copy is unchanged.

On the Walsh product indexed by a finite nonempty set I of signs, conditional expectation from the second list to the first is multiplication by $\prod_{l\in I}\alpha_l^2\gamma$. The constant is exact. Consequently for any centered second-norm reading of the signs the absolute paired correlation is at most $|\gamma|$ times its squared norm. This is the elementary product calculation behind [the independent-pair comparison](https://doi.org/10.1137/0128010). It applies also to countably many signs by finite-list approximation. The joint density on the first m bits relative to independent fair lists is at most

$$
                  \prod_{l=1}^m(1+\alpha_l^2|\gamma|)\le e^2 .
$$

This passes to every coarsening of the whole lists. The weakening of the later bits prevents the reference from building artificial infinite information into the two readings.

Take any bounded finite-valued quantization $X$ of a real scalar section reading of the rank-N law and center it. Write $p_{xy}$ for its two-time probability table at lag $\tau$, $\nu_x$ for the common one-time distribution and $V=\sum_x x^2\nu_x$. Partition $[0,1]$ into intervals of these lengths in increasing order of x. Use the two lists of binary signs as digits to generate two uniform variables, and read the levels from the same partition on the two lists. Write $q_{xy}$ for the resulting probabilities. Then both one-time laws are exactly $\nu$, and $q_{xy}\le e^2\nu_x\nu_y$. Finite lists suffice in approximation by rounding the finitely many partition endpoints to dyadic numbers. Equivalently stop revealing digits once the label is determined, almost surely after finitely many digits. The time support of the input does not grow.

This construction uses the full parent one-time distribution as data. It need not preserve cross-correlations of different parent operators. The parent probabilities in the next step are measured on the genuine rank-N path integral.

## 3. A conditional gap at one physical lag

For $V>0$ put

$$
  \mathcal B=\frac1{2V}\sum_{x,y}
       (x-y)^2 q_{xy}[\log(q_{xy}/p_{xy})]_+,\qquad
  D_p=\tfrac12\sum_{x,y}(x-y)^2p_{xy},                           \tag{2}
$$

and similarly $D_q$. Take zero terms at $q_{xy}=0$ and infinite cost for a failed support inclusion at a nonzero disagreement. The cost samples disagreements of the independent reference, with a price only where the actual Wilson history assigns less mass. It is a logarithm of probabilities of two marked outcomes. Both marginals match, so the ratio can also be evaluated on the conditional transition probabilities at each start level.

By the product bound and convexity of the exponential,

$$
 \begin{split}
      D_q&\ge(1-|\gamma|)V,\\
      \frac{D_p}{V}
         &\ge\frac{D_q}{V}\exp\left(-\frac{V\mathcal B}{D_q}\right)
          \ge (1-|\gamma|)\exp[-\mathcal B/(1-|\gamma|)] .        \tag{3}
 \end{split}
$$

For the middle step sample $(x,y)$ with probability $(x-y)^2q_{xy}/(2D_q)$ and insert $p_{xy}/q_{xy}$. Only a nonnegative amount is lost by restricting the p sum to this support. The last expression is interpreted by continuity at $|\gamma|=1$. There is no inverse of a rank-N spectral loss.

For a matched parent state $\psi$ orthogonal to the vacuum subspace take $X$ approximating the ordinary section realization of $e^{-rH_N}\psi$ for each $r=j\tau/2$, $j\ge0$. One may first apply the increment $(1-e^{-u H_N})$, $u>0$, on a dense family of labels to remove the entire vacuum space. It does not annihilate any positive energy. Assume at each prescribed wait and for every label there are arbitrarily accurate quantizations with

$$
         \limsup_R\limsup_{a\downarrow0}\mathcal B\le B<\infty .
                                                                  \tag{4}
$$

B is common. Work on one physical extraction, fixing each accuracy before the mesh and period limits and then improving it in section norm. For zero test norm the conclusion is automatic. Formula (3), the matched Gram on both sides and continuity under second-norm approximation give

$$
  \|e^{-(r+\tau/2)H_N}\psi\|^2
       \le \big[1-\delta e^{-B/\delta}\big]\|e^{-rH_N}\psi\|^2,
          \qquad\delta=1-\rho .
$$

Complex words can be tested by real and imaginary components with the appropriate real transfer structure. Iteration and positivity of the spectral measure imply on the stated closed sector

$$
                \boxed{\quad
     \Delta_N\ \ge\ -\tau^{-1}\log(1-\delta e^{-B/\delta})>0 .
                         \quad}                               \tag{5}
$$

Indeed positive weight below the displayed number would contradict the exponential upper bound at large j. No uniformity of physical convergence as j grows is required. The uniformity of B and the use of the same physical time unit are essential. Equations (2)–(5) have no group-specific assertion that (4) holds. The proof would work with any seed with quantitative one-interval decorrelation. A direct physical embedding would have to provide additional information beyond this scalar probability instrument.

For independent lower-rank link kernels, weak plaquettes force a homomorphism with indices $I_l$, and the two-lag contrast (21) of the reading (15) is $\frac{3N^2}{4(N^2-1)}\sum_lI_l^2$ of the target (23): never one for $N\ge3$; one doublet at $N=3$ gives $27/32$, missing $5/32$ (24). Derivation in the [earlier version](https://github.com/arivero/ym-gap/blob/c449cd97ba747698896aa2d083cde789a889be26/notes/wilson/scalar-comparison.md?plain=1#L104-L451). Equations (6), (14), (19), (22), (25), cited in what remains, are there too.

## 7. A projective scalar at a physical stop

Now take the actual inherited marginal at a sufficiently high *fixed* physical stop j. Use the same physical stop spacing $a_j$ on the comparison grids. At both ranks assume $B\asymp\log(1/a_j)$, the actual quadratic coefficients $b_{N,j},b_{2,j}\asymp B$, and $b_{N,j}/b_{2,j}\to N/2$ in common reference units. For a different limiting ratio replace the factor $N/2$ below by that ratio. The result uses the exact prescribed histories at each fixed stop. If common spacings are unavailable on the two grids this is an additional comparison hypothesis.

Use the weak-neighborhood, actual log-derivative and flat symbol assumptions of the companion [stopped face calculation §15](bridge-patches.md#15-two-moments-at-the-actual-stop-by-a-local-haar-identity) at each rank. In detail the true marginal is smooth positive with polynomial score bounds, and the scaled negative log derivative on a box of radius $R_*=\lfloor B^{1/100}\rfloor$ equals $K A$ up to $B^{-1/2+o(1)} R_*^4$ per interior link in the indicated local frame. Here $A=\sqrt{b_{k,j}}\log \bar U$ and $K=d_1^*\widetilde H d_1$ is color scalar, with $\widetilde H(0)=I$, inverse ellipticity and fixed required path moments $B^{o(1)}$. This is (39) there under the relative gas and positive density assumptions, used only inside the weak chart with its stated slack. The complement costs less than any inverse power for the polynomial neighborhoods used. The rank extensions must be supplied for ranks at which that argument has not been verified. In particular no derivative of a hard selector or identification with a new bare Wilson law is used.

Use the transfer normal as coordinate 4, with three spatial coordinates on each section. Take $d=\lfloor B^\zeta\rfloor$, $0<\zeta\le1/20000$. For a real radial smooth compact bump h of nonzero integral and unit translation operators T put

$$
          \phi(x)=\sum_{\nu=1}^3(2-T_{\hat\nu}-T_{-\hat\nu})^3 h(x).
$$

For each spatial orientation $\alpha=23,31,12$, use $f_{\alpha,d}=d^{-1}\phi(x/d)$ at the plaquette centers. These are fixed sums of translated sixth differences. Use a conjugation-covariant function $\Phi$ of each projective plaquette equal to its small Lie logarithm near identity, cut off smoothly inside a fixed injective chart and zero beyond. This is exactly center blind. Carry each curvature to a common root on the section along paths of bounded multiples of d in length, averaging over the four starting corners and coordinate orders. Write

$$
 \begin{split}
   X_{\alpha,j}(t)&=\sqrt{b_{N,j}}\sum_p f_{\alpha,d}(p)
                   \operatorname{Ad}_{U(\gamma_p)}\Phi(U_p),\\
   S_j(t)&=\sum_\alpha |X_{\alpha,j}(t)|^2,\qquad
   A_w(t)=\exp[-w S_j(t)],\qquad w>0 .                         \tag{15}
 \end{split}
$$

The three entries transform as an axial spatial vector with a common adjoint action at the root. This is a real spatial cubic scalar even under time reflection. The analogous lower-rank array uses $b_{2,j}$.

At each fixed j use the two positive lags $\tau_j=a_jd$ and $2\tau_j$, in the physical mesh and volume limits. The actual forward dependencies of a compact measured reading are within $a_j B^{o(1)}$ under the strengthened gates, smaller than the two successive time gaps. Hence the pairings of (15) equal exactly the pairings of their **separate** raw conditional averages on the original fine history. This uses independence of the auxiliary draws in separated neighborhoods and the common hierarchy. No reflection positivity of the stopped law is required. The conditional averages have positive separation from an intermediate reflection plane, and the time difference below is a scalar transfer difference in the original theory. For the time-even reading the two-time Gram is the squared reflected transfer norm at the corresponding padding, with the appropriate grid roundings. Identifying a specific continuum field from this bounded reading is an additional matching question.

## 8. The joint law of finitely many filtered colors

On the high stops after the physical limits, the list in (15) at times $0,\tau_j,2\tau_j$ has a centered Gaussian limit, independently in each color. Its common spatial covariance matrix at a separation of r such steps is $z_r I_3$ with

$$
 z_r=\int_{\mathbb R^3}\frac{p_2^2+p_3^2}{2|p|}
                |\widehat\phi(p)|^2 e^{-r|p|}
                             \frac{d^3p}{(2\pi)^3},\qquad
                 z_0>z_1>z_2>0 .                              \tag{16}
$$

The scalar covariance structure in spatial indices follows from cubic symmetry. The range is nonempty since the smooth filter has a nonzero Fourier transform on an open set with nonvanishing contracted curl. Use the normal paths to align roots between times during the proof. These common rotations do not affect S. Paths differing inside the box give the same leading linear term.

## 10. A positive mixed fraction on one pair of physical delays

For the bounded scalar in (15) define

$$
  \mathcal L_j(w)=\frac{1}{w^2}\left[
    \frac{E[A_w(0)A_w(\tau_j)]}{E[A_w(0)]\,E[A_w(\tau_j)]}
        -\frac{E[A_w(0)A_w(2\tau_j)]}{E[A_w(0)]\,E[A_w(2\tau_j)]}
                                    \right].                  \tag{21}
$$

On the actual law the means agree by stationarity. Their subtraction here removes every constant Gram component. For an image with position-dependent kernels the separate means remove a deterministic one-time displacement price. Require the three means at some fixed $w_0>0$ to stay bounded below on the image. This is necessary even to match those of the target, whose Gaussian limits are strictly positive. If this condition fails the one-time law already disagrees.

## 12. What the finite-range projective law removes

Use [center reconstruction §§11–12](../center-reconstruction.md#11-a-finite-range-action-on-the-actual-projective-links) at 46bcf9c, in particular (26), (33)–(42), with its stated rank-dependent local and tail estimates. At the original fine spacing a, fix the actual returning period R and the sector of six zero periods. For rank k, on the tail where $\varepsilon_r\le1/2$, the normalized law of the projective links is within $O(\varepsilon_r)$ in total variation of the normalized finite-range weight $W_r$ in that sector, where

$$
     \varepsilon_r=C V(1+b_k)^C\exp(-r c_k b_k),\qquad
                      c_k=k\sin^2(\pi/k).                       \tag{26}
$$

For each prescribed power of a one may choose the single fixed r sufficiently large before the fine limit. The global period selector must still be retained. The Haar factor $k^{-3V+3}$ cancels from normalized scalar pairings, while the corresponding whole-trace comparison has the multiplicity in (31)–(32) there. No separate positive transfer of the approximate weight is being assumed.

For bounded functions already on the **fine projective links** this immediately gives joint convergence on the entire arrays. In particular any proposed product channel on those arrays which realizes this law to the same precision would have to pass the bare test (14) in its homogeneous case. The stronger noisy-channel calculation (15)–(25) also applies with the comparison level itself bare, under the simpler bare versions of the weak assumptions, using $K=d_1^*d_1$ and its local derivative directly. The nonconstant time signal at a fixed physical stop needs a little more care. Its raw conditional averages need not themselves be functions of the fine projective variables.

Here is the extension of (42) in the cited note used for that purpose. A fixed number of bounded gauge-invariant readings on **contractible physical boxes** at fixed positive separations can have arbitrarily many fine links inside each box. The corresponding enlarged neighborhoods stay separated on sufficiently fine meshes. Fill each support out to the box, so that a reading depends only on the projective links and the plaquette labels in that box. Two lifts with those same labels differ by a site-center gauge. The local rule of §12.4 there needs the weak-polymer vertices touching the box and the weak neighbors of its incident strong clusters. At each fixed r there are at most $C_{k,r} V$ such vertices on the entire torus. Thus the union error from the coupling (38) there, for graph distance $\lceil r/6\rceil$, is at most

$$
        C_{k,r} V \left(C_{k,r} e^{-6b_k c_k}\right)^{\lceil r/6\rceil}
                               \le C'_{k,r} V e^{-r b_k c_k}.
$$

The factor V was already included in (26). This uses a coupling on the *whole query set*, so there is no product of error factors over all interior links. The strong components can then be sampled identically on the agreement event. Equivalently compare their conditional laws after the weak occupations have been coupled. The global omission bound and the log replacement bound (41) of that note cost $O(\varepsilon_r)$ once. All finite-volume choices of a gauge lifting inside a box yield the same gauge-invariant outcome. One can perform the local computations separately for two separated boxes by using the vacant exterior rule. The conditional independence before that local replacement is only given the weak exterior, as in §12.4 there.

It follows that the one-time means and the two pairings of (15) have bounded raw projective versions on $W_r$ with vanishing errors. Indeed each deterministic pullback is supported on one contractible physical box of the required size, with a fixed positive time gap at each sufficiently high fixed j. Apply the preceding construction to that pullback, or to any bounded function of it for a probability table. Limits in (22)–(25) are unchanged. This use does not require the map from the original fine field to a stopped field to commute with quotienting by the center.

### The gap test can be made on two complete projective collars

The [whole-section extension §12.5](../center-reconstruction.md#125-whole-sections-at-positive-separation) applies to any fixed finite binning of a section reading invariant under the three flat center shifts and site gauges. This includes the raw one-slice prediction of an invariant preparation on a contractible box. Indeed apply a spatial center sheet simultaneously at every time. The probability is unchanged. The restriction of this closed center shift to the support of the preparation is a site-center gauge. The preparation is invariant, and the conditional mean given the near section is consequently invariant under the corresponding flat shift there. Use the same argument for its translates, linear combinations and increments. The symmetry must hold for each mark separately.

At fixed quantization draw the scalar bin on each collar by its local conditional distribution as in §12.5. Let $p^{(r)}$ be the resulting two-time table in the normalized zero-period projective law. Use its own one-time marginal for the rank-two interval lengths, and the actual seed signs or their projective versions if the same invariances apply. Then (4) with these tables is sufficient for (5) with **no** uniform lower bound on a bin probability. In fact one first applies (3) to $p^{(r)}$ itself and only then transfers the variance and squared difference:

$$
        |D_p-D_{p^{(r)}}|+|V-V^{(r)}|
                   \le C\operatorname{osc}(X)^2\varepsilon_r .
$$

This follows from the joint total variation estimate and the two independent draws representation of the one-time variance. A difference of centering constants does not affect either quantity. The right side vanishes at fixed physical return size before advancing the wait or improving the fixed finite approximation. For a fixed number of polynomially growing marks choose r first to absorb their powers. Infinite precision in the sign instrument is obtained after finite-bit comparisons, or via its bounded density. For a zero limiting denominator use the direct positive inequality $D_p\ge \delta e^{-B/\delta} V$ with the limiting norms.

There is a second useful robustness detail. In (2) one may replace $p^{(r)}$ by $(1-\eta)p^{(r)}+\eta q$, with $0<\eta<1$. If the resulting cost bound satisfies $\delta e^{-B/\delta}>\eta(1+\rho)$, then (3) and $D_q\le(1+\rho)V$ give a strictly positive lower variance fraction $[\delta e^{-B/\delta}-\eta(1+\rho)]/(1-\eta)$. This can remove a zero-probability issue in individual logarithms. Merely using the trivial cost supplied by the added q part is insufficient.

In the reverse direction, total variation alone gives no uniform control of a logarithm with a vanishing denominator. The local contraction of the residual **center** variables at fixed projective field controls no coupling between the continuous angular variables in the two collars. It neither implies (4) nor realizes $W_r$ as independent SU(2) input channels. Winding probes requiring a relative phase across different collars also lie outside this comparison.

## 13. Bounding the log cost in the scalar experiment

For the specific test (15) the extra cost can be bounded in the order of the high-stop comparison. Use the actual deterministic raw pullbacks and any fixed nontrivial binning of $A_w$ for which the bin edges have zero limiting probability. The limiting Laplace reading has no atoms for $w>0$, by (16) and the nondegenerate Gaussian squared norm. At lag $r\tau_j$ with $r=1,2$, the two Gaussian lists have a joint density with nonsingular covariance. Thus every pair of positive-mass bins has positive probability. If desired use the finite-range representation of §12 for each bin event with its actual local conditional probabilities. One should first evaluate the bin event on the specified reading, not threshold the mean of that reading after integrating out labels.

Let $\nu$ and p now be the limiting bin probabilities and their joint table. The bin centers may be chosen in $[0,1]$ before the common subtraction, hence $(x-y)^2\le1$. With the reference q of §2,

$$
 \begin{split}
 \mathcal B
 &\le \frac{e^2}{2V}
       \left[2+1/e+D_{\rm KL}(\nu\otimes\nu\Vert p)\right]\\
 &\le \frac{e^2}{2V}\left[2+1/e+
      \frac{3D}{2}\left(\frac{2u_r^2}{1-u_r^2}
                              +\log(1-u_r^2)\right)\right].       \tag{27}
 \end{split}
$$

Indeed $q\le e^2\nu\otimes\nu$ and the negative part of the unweighted relative entropy integrand costs at most $1/e$. For the second line apply data processing from independent Gaussian vectors versus the paired Gaussian law. The displayed trace and determinant come from inverting $3D$ two-by-two covariance blocks with correlation $u_r$. At each fixed binning this bounds the ordered upper limit by the same calculation at finite regulator followed by convergence on the nonempty bins. Bins of zero width can be discarded. For any refining sequence with variance bounded below, (27) stays finite as the bins are refined **after** the high-stop limit. It does not bound the continuous log likelihood of arbitrarily many cutoff-dependent bins before that limit.

Thus the angular discrepancy has both a strict lower size (24) on one test and a controlled positive probability comparison (27). The two calculations use different instruments. Formula (24) tests an actual embedded link law. Formula (27) compares matched one-time quantiles. The lags in (27) decrease only after the physical limits at each fixed test. These are not estimates uniform over all normalized low-energy continuations at one common physical lag, as required in (4). That uniform estimate or a different comparison controlling the mixed temporal sector is open.

A fixed translation-covariant stencil with errors (28) leaves the contrast (23) unchanged unless $\liminf_j(B/d)\Gamma_j>0$; bounded-radius sums of conditional center labels give $\Gamma_j\le B^{-1+o(1)}$ and cannot supply it. This restricts the stencil class only, not the true vacuum. The proof is in the [earlier version](https://github.com/arivero/ym-gap/blob/c449cd97ba747698896aa2d083cde789a889be26/notes/wilson/scalar-comparison.md?plain=1#L515-L558).

## Evidence and scope

The rank-two reference uses the ordinary spectral assumption stated in §2. The Haar calculation (6)–(14), the noisy correction (19), the scalar contrasts and the conditional probability comparison are independent deductions. The stopped score input and transported-variation method are from the companion [face calculation](bridge-patches.md#15-two-moments-at-the-actual-stop-by-a-local-haar-identity). The [center sum](../center-reconstruction.md#12-arbitrary-powers-and-local-insertions) is used with the same returning law. The Ogilvie comparison and its direction were checked against [the original manuscript](https://arxiv.org/abs/hep-lat/9806018) by the source specialist. Here only the specified source passages and local estimates have been examined. The full upstream construction, a uniform physical rank comparison, and the Yang–Mills gap have not been independently established in this note.
