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

## 4. A product-link image and its positive coefficients

Write $G={\rm Ad}(SU(N))\simeq{\rm PSU}(N)\subset O(D)$, $D=N^2-1$, and $H=SU(2)^r$. The rank N is fixed and at least three. On each oriented link e put a G-valued random variable $Y_e$ from a kernel of just the r input link values $V_e\in H$, with fresh choices independent between links. A reversed link uses the inverse. Allow dependence of the kernel on the position, orientation and regulator. There is no common history-dependent environment in these kernels. Additional changes of frames at vertices are immaterial for the projective tests. The r input histories are independent ordinary rank-two Wilson fields, or their independently measured fields at the comparison stop. The argument allows r to increase without a fixed bound. This class includes products of arbitrarily many independent embedded rotations at a given link. It excludes kernels depending on other links in a patch or on previously generated space-time fields.

Denote the real matrix mean by $M_e(v)$, an element of the convex hull of G. For an irreducible unitary representation $\sigma$ of H of dimension $d_\sigma$, put

$$
  A_{e,\sigma}=\int_H M_e(v)\otimes\overline{\sigma(v)}\,dv,\qquad
  w_\sigma(C)=E\,\chi_\sigma(V(C))/d_\sigma .
$$

Then $\|A_{e,\sigma}\|_{\rm op}\le1$ and
$\sum_\sigma d_\sigma\|A_{e,\sigma}\|_{\rm HS}^2\le D$.
For a simple loop C of edges carrying these oriented matrices,

$$
       E\operatorname{Tr}Y(C)=\sum_\sigma d_\sigma\,w_\sigma(C)
                            \operatorname{Tr}\prod_{e\in C} A_{e,\sigma}.
                                                                   \tag{6}
$$

Indeed average over independent gauges of the r input fields at each vertex. Given the holonomy, integrate the first letters independently in Haar with the last fixed by their product, followed by conjugation of the holonomy. The resulting convolution is central after tracing and conjugacy averaging. Its character coefficient is the trace in (6). Reversal takes $A_{e,\sigma}$ to its adjoint. Absolute convergence for all the loops used here follows by Cauchy in the two Hilbert–Schmidt factors and the remaining operator norms. The same computation for a flat field of independent site gauges gives (6) with every $w_\sigma=1$. These identities can alternatively be justified by first approximating matrix entries in Haar second norm on the simple loop, since each single link has Haar marginal.

For the special kernel common to all positive links and a simple loop with l positive steps followed by l negative ones, the normalized weights are exactly

$$
     c_{\sigma,l}=\frac{d_\sigma}{D}\|A_\sigma^l\|_{\rm HS}^2\ge0,
        \qquad \sum_\sigma c_{\sigma,l}\le1 .                   \tag{7}
$$

In this direction each $w_\sigma$ factors into ordinary independent SU(2) loop means. This proves positivity on the image. We have used a true link law including its normalizer. Positivity on that image does not identify it with the higher-rank Wilson law.

## 5. Weak plaquettes force a representation at each vertex

Use a native parameter $B\to\infty$, comparable to all the prescribed inverse couplings at the rank-comparison scale. Assume on each fixed stencil under consideration

$$
 \begin{split}
   E\|1-V^l_p\|_{\rm HS}^2 &\le B^{-1+o(1)}\quad (1\le l\le r),\\
   1-D^{-1}E\operatorname{Tr}Y_p&\le B^{-1+o(1)}.              \tag{8}
 \end{split}
$$

The bounds are uniform over the stencils, positions and histories required in the test. The first is a weak-field bound on each actual SU(2) input. The second is necessary for an image claiming even the elementary projective plaquette scale of the parent. Below denote a common upper bound by $\epsilon^2$. All representation constants may depend on N.

We first pass (8) to the experiment with independent Haar site gauges $s_x\in H$ and input links $s_xs_y^{-1}$. For a plaquette, Hölder in (6), in the matrix trace and in the representation sum, gives

$$
 (1-C\epsilon^2)D
 \le \prod_{e\in p}
   \left(\sum_\sigma d_\sigma\|A_{e,\sigma}\|_4^4\right)^{1/4},
$$

where the norms are Schatten norms and each sum is at most D. Thus for each incident e,

$$
   \sum_\sigma d_\sigma
         (\|A_{e,\sigma}\|_2^2-\|A_{e,\sigma}\|_4^4)
                                     \le C D\epsilon^2 .
$$

For $d_\sigma>2D$ the operator norm squared is at most $D/d_\sigma<1/2$, so the entire contribution from these terms, even in the flat formula, is $O_D(\epsilon^2)$. For $d_\sigma\le2D$ only a bounded number of factors act nontrivially and their spins are bounded. Hence $|1-w_\sigma(p)|\le C_D\epsilon^2$, by the input bound and the quadratic vanishing of the normalized character difference at identity. The characters of H are real. No estimate accumulating the number of copies is used. It follows that

$$
        E_{\rm flat}\|I-Y_p\|_{\rm HS}^2\le C_D\epsilon^2.       \tag{9}
$$

Here is a local stability argument for (9). Work on a small box about a vertex x containing x and its neighbors. All its paths and fillings have bounded size in native units, independently of B. Choose a root o distinct from these sites. For each of these sites z take two paths from z to o with disjoint interiors and no common links. One may take o three steps from x in a chosen direction, one path with at most two coordinate directions and the second its translate in an unused direction with endpoint connectors. Every loop comparing these paths or comparing two primary paths across a nearest-neighbor bond bounds a fixed finite collection of elementary squares, with multiplicities allowed. Hence (9) bounds the root mean square distance of the two transports by $C\epsilon$ using invariance of the matrix norm under multiplication by orthogonal matrices. Here and below a fixed enlargement of the initial weak-plaquette stencil is used.

Given the gauges at z and o the two transports are independent. Their conditional means depend only on $s_z s_o^{-1}$ by common right invariance of the site gauges. Thus the primary transport is within $C\epsilon$ in second norm of a measurable $g_z(s_zs_o^{-1})\in G$. In fact the conditional variance about its mean is bounded by the conditional squared path difference, and taking a nearest group matrix costs at most another fixed factor. For a bond from x to y, the comparison around the remaining loop now gives

$$
       \|Y_{xy}(ab^{-1})-g_x(a)g_y(b)^{-1}\|_{L^2}
                             \le C\epsilon                      \tag{10}
$$

for independent Haar a,b. The notation includes the actual kernel draw at that input. Use the same draw after the simultaneous shift $a,b\mapsto ah,bh$. By (10) the increments $g_x(a)^{-1}g_x(ah)$ and $g_y(b)^{-1}g_y(bh)$ are within $C\epsilon$ in second norm in $a,b,h$. Conditional independence at h gives a common group-valued approximant $r(h)$ to the increment at x and to each neighbor's increment. Use a nearest group matrix to the mean at x. Telescoping three increments shows

$$
                 \|r(hk)-r(h)r(k)\|_{L^2(h,k)}\le C\epsilon .   \tag{11}
$$

### Removing the error in the group multiplication

For any prescribed h the random matrix $r(hk)r(k)^{-1}$ has variance $O(\epsilon^2)$ in Haar k. Indeed compare k and $ku$ for independent Haar k,u. The two errors in (11), at $(hk,u)$ and $(k,u)$, have the stated bound even with h prescribed. Project the average onto the nearest point of G to obtain $r_1(h)$. This is continuous, since the average is a Haar convolution of second-norm functions and lies uniformly in the smooth nearest-point tube of the compact matrix group. The resulting comparison holds in second norm in k uniformly at each h. Factoring $r(hkl)r(l)^{-1}$ through $r(kl)$ and integrating over l gives

$$
  \sup_{h,k}\|r_1(hk)-r_1(h)r_1(k)\|\le C\epsilon ,
        \qquad \|r_1-r\|_{L^2}\le C\epsilon .
$$

An elementary iteration gives an exact continuous homomorphism nearby. For a uniform defect $\delta$ let
$b(h,k)=\log[r_1(h)r_1(k)r_1(hk)^{-1}]$ on the small real chart and let $a(h)=\int b(h,k)\,dk$. Associativity and the quadratic remainder in multiplying small exponentials give

$$
 b(h,k)+b(hk,l)
     =\operatorname{Ad}_{r_1(h)} b(k,l)+b(h,kl)+O(\delta^2)
$$

uniformly. Integrate over l and replace $r_1(h)$ by $e^{-a(h)}r_1(h)$. Its uniform defect is at most $C\delta^2$ and its uniform distance from $r_1$ is $O(\delta)$. Iteration converges to an exact $\rho$ within $C\epsilon$ of r in second norm. Only local multiplication constants for the fixed target G have been used.

Consequently $g_z(a)\rho(a)^{-1}$ is close in second norm to a constant group matrix $S_z$, by comparing its values at a and $ah$. Return to (10). On this star, the image of $v$ on any oriented edge is within $C\epsilon$ of $S_x\rho(v)S_y^{-1}$ in second norm under Haar v. Use now the local construction at every vertex independently. It gives a homomorphism $\rho_x:H\to G$ at the initial vertex, common to all its outgoing directions. For an oriented edge x to y, the two local descriptions imply

$$
       \|Y_e(v)-\rho_x(v) C\|_2+
       \|Y_e(v)-D' \rho_y(v)\|_2\le C_N\epsilon
$$

for some group matrices C and $D'$. There is an **exact** intertwining group matrix in these approximations. Indeed $\int\rho_x(v) C\rho_y(v)^{-1}dv$ is within $O(\epsilon)$ of $D'$. Its nearest group matrix intertwines exactly by uniqueness and left-right invariance of nearest-point projection there. Inserting that matrix on the right and then moving it past $\rho_y$ retains the same order of error.

On the connected patch choose frames identifying all $\rho_x$ with one $\rho$ using a tree of these exact intertwiners. In these frames

$$
                 \|Y_e(v)-\rho(v)A_e\|_2\le C_N\epsilon,
                      \qquad [A_e,\rho(H)]=1 .                  \tag{12}
$$

There is no accumulation in the bound along the frame paths because the intertwining relation is exact. Each deterministic $A_e$ is in the centralizer. By (9), (12) and cancellation of the $\rho(s_xs_y^{-1})$ around each flat face, the deterministic plaquette defects of the $A_e$ are at most $C_N\epsilon$. A further axial choice in that centralizer on a cube of width $O(d)$ makes $A_e=1+O(d^2\epsilon)$, by filling coordinate loops. This derivation allows position-dependent kernels with no assumed covariance in the separate factors. The extra independent site-gauge averaging in (9) was in the actual input, where it is exact.

## 6. The angular index and two small loops

The common $\rho$ lifts to $SU(N)$ since $SU(2)^r$ is simply connected. The lift starting at identity is a homomorphism by uniqueness on the connected product. Let $I_l$ be the index of the l-th factor in the defining N-dimensional representation, so the differential of that factor multiplies squared Lie length by $I_l$ in fundamental Frobenius metrics. A spin-j summand contributes

$$
                   \frac23 j(j+1)(2j+1)
             =\frac{d_j(d_j^2-1)}6,\qquad d_j=2j+1 .
$$

This follows by diagonalizing the unit generator with eigenvalues $\pm i/\sqrt2$ in the doublet. All indices are nonnegative integers. Distinct simple factors are orthogonal by invariance of the trace form. There are at most $\lfloor N/2\rfloor$ active factors, since each simple constituent with k nontrivial tensor factors has dimension at least $2^k\ge2k$ for $k\ge1$. These bounds hold even when the input count is unbounded.

For orientation, here is the simpler bare diagnostic for one common kernel on all positive links. Use the loops $C_1=(1,2,3,-1,-3,-2)$ and $C_2=(1,2,3,-1,-2,-3)$, each with three forward and three backward steps. On the true weak bare law, for any fixed representation $\sigma$,

$$
     1-w_\sigma(C)=\frac{C_\sigma}{2 b_k}\,\Gamma(C)+o(b_k^{-1}),
 \qquad
 \Gamma(C)=\sum_{e,f\in C}\sigma_e\sigma_f
          {\bf1}_{\mu_e=\mu_f}\,\mathcal G(x_e-x_f).             \tag{13}
$$

Here $\sigma_e$ is the orientation sign, $x_e$ the start of the corresponding positive link and $\mathcal G$ the infinite four-dimensional lattice Green function. Use the SU(k) version of the bare curl calculation in [overlapping paths §5](overlapping-paths.md#5-removing-bounded-microscopic-junctions-in-the-actual-wilson-measure), with the color count $k^2-1$. The rescaled mean action per site is now $3(k^2-1)/2+o(1)$. Its saturated Gaussian covariance is the curl-range projector. Pairing with a filling of this loop gives $\Gamma$ by the transverse inverse on the closed edge current. The trace quadratic term is the Casimir average, and uniform integrability of scaled squared plaquette chords gives (13) by a finite filling. For independent product representations the Casimirs add at the common rank-two coupling. The three opposite parallel pairs are at separations of types $(11,1,1)$ for $C_1$ and $(11,11,11)$ for $C_2$. Consequently

$$
            \Gamma(C_2)-\Gamma(C_1)
                 =4(\mathcal G(e_1)-\mathcal G(e_1+e_2))>0.
$$

Strictness follows by the heat integral of the product of one-dimensional walk kernels, since the kernel at zero exceeds that at one at every positive time by Fourier inversion.

Taking the difference in (7) at this same perimeter removes a scalar perimeter price. For a common homogeneous link kernel, the description on one edge has the form $Y(v)\simeq\rho_0(v)A$ in second norm. Comparing incoming and outgoing edges at the same vertex shows that A can be taken to commute with $\rho_0$. Apply the exact intertwiner correction with the same vertex homomorphism at both ends, since an incoming positive edge uses the same positive-link law as an outgoing positive edge. For the limiting weights, the Fourier matrix of $\rho_0$ itself is projection onto the invariant part of $\rho_0\otimes\bar\sigma$. Multiplication by the commuting constant preserves this subspace unitarily. Hence the weights of (7) are asymptotic to $d_\sigma[\rho_0:\sigma]/D$ on this finite list. In detail the approximation gives total squared Fourier error $O_N(\epsilon^2)$ in Plancherel norm. For all other modes $\|A_\sigma\|_{\rm op}\le C_N\epsilon$, so their total weight at $l=3$ is $O_N(\epsilon^6)=o(1/b_2)$. Errors on the present list are $O_N(\epsilon)$ times the order $1/b_2$ difference. There are finitely many representation types up to permutations of the lower-rank copies. No rate of convergence to a single choice of indices is needed.

In the adjoint of the upper group the trace of the squared restriction generators with sign reversed and summed over the three unit directions of factor l is $6N I_l$. This follows from the adjoint Casimir $2N$ per unit fundamental Lie norm. Matching the two-loop difference at $b_N/b_2\to N/2$ would require

$$
                        6 N\sum_l I_l=4(N^2-1).                 \tag{14}
$$

It implies $N\mid2$ and fails at every higher rank. For $N=3$ the required trace is 32 and every actual trace is a multiple of 18. This checks a simple coefficient mechanism on raw short loops. Their unscaled difference tends to zero. A physical temporal comparison requires separate control.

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

Here are details extending the two-moment argument to a bounded nonlinear reading. Let $P=K+d_0d_0^*$ in the infinite stopped lattice and use $u=P^{-1}d_1^* f_{\alpha,d}$ in one specified color, then truncate to the box of radius $R_*/2$. The sixth difference kills the nonlocal low moment in this inverse. The argument of [bridge patches (35)–(36)](bridge-patches.md#the-test-and-its-local-inverse) gives

$$
       \|u\|_1\le C B^{o(1)}d^3,\qquad
       \|u-u_{\rm cut}\|_1\le C B^{o(1)}d^8 R_*^{-5}.
$$

Indeed the inverse-curl kernel is bounded by $B^{o(1)}(1+|x|)^{-3}$ and its sixth unit difference by $B^{o(1)}(1+|x|)^{-9}$ by shellwise Fourier inversion. Away from the support, the sixth d-step difference costs $d^6$ times the unit difference and the absolute filter sum costs $O(d^2)$. These estimates also apply to the translated filters since $d\ll R_*$.

Use the transported variation with left velocity $b_{k,j}^{-1/2}\operatorname{Ad}_{G_x^{-1}}u_{{\rm cut},e}$, with $G_x$ the current path from the root to x. By local axial slides the scaled logs in this frame are at most $B^{o(1)}R_*^2$. The score paired with this variation differs from the corresponding component X by at most

$$
       C B^{o(1)}[d^8 R_*^{-3}+B^{-1/2}(d^3+d^2)R_*^4] .
$$

This follows from $Ku=d_1^*f_{\alpha,d}$, the assumed scaled score and the Taylor error in the transported curvature. The Haar divergence costs $C B^{-1/2+o(1)} R_* \|u_{\rm cut}\|_1$. The derivative of another component $X'$ is its linear curl paired with $u_{\rm cut}$, up to $C B^{-1/2+o(1)}d^2 R_*^2\|u_{\rm cut}\|_1$, as in (38) there. The change to a projective chart agrees in first order and its bounded higher derivatives permit the same estimates. The exceptional part is negligible since all required expressions have polynomial bounds at the fixed orders.

Consequently, testing Haar integration by parts on $e^{i\langle z,X\rangle}$, for each fixed real vector z,

$$
    E[X_l e^{i\langle z,X\rangle}]
       =i\sum_{l'} W^{(j)}_{ll'} z_{l'} E e^{i\langle z,X\rangle}
                       +o(1),                                  \tag{17}
$$

where $W^{(j)}$ pairs the linear curls through P inverse. The error is uniform on compact z sets. The list is fixed in number. This test needs only one derivative of the exponential. Along a radial line the characteristic function solves its scalar Gaussian differential equation with a vanishing uniform error and initial value one. It remains to take the limit of $W^{(j)}$.

At low four-momentum $k=(p,q)$ the inverse of P differs from the scalar inverse Laplacian by $O(B^{o(1)}/|k|)$ using $\widetilde H(0)=I$, as in [bridge patches §15](bridge-patches.md#consequence-for-the-measured-covariance). With the two spatial curls and the normal integral the error is bounded by $C B^{o(1)}|p|^2(1+|\log|p||)$. The filter multiplier is bounded by $C_k d^2(1+d|p|)^{-k}$ for fixed k and converges after rescaling to the indicated continuum transform. The error integrated against the two filters is $O(B^{o(1)}(1+\log d)/d)$. Integrating the leading normal inverse at separation rd gives the factor in (16), with the corresponding spatial curls. Thus (17) proves convergence in distribution. Bounded Laplace readings need no passage of large unbounded moments.

There is a useful check on the measurement noise. Add a translated copy at $\lfloor\sqrt d\rfloor$ native steps. The same proof gives covariance $z_0 I_3$ with the original list, since the rescaled delay tends to zero. Thus their bounded Laplace readings have vanishing squared difference. Their sampling supports are disjoint for large j. By conditioning on the original fine history, this squared difference bounds twice the expected conditional variance of one reading. Hence the limiting joint laws of the **deterministic fine-field pullbacks** are identical to the ones just obtained. The signal cannot be attributed to an auxiliary final noise.

## 9. What survives a noisy direct link map

It would be incorrect to substitute (12) into (15) with a termwise absolute sum. At a single plaquette the error permitted there is already of the size being read. The cancellation used here is an actual consequence of the independent vertex symmetries and the difference filter.

Sample the true product field and fix local axial frames of the active factors for the estimates. All their needed link logs are $O(d^2 B^{-1/2+o(1)})$ except on a set of probability tending to zero, by the assumed box tests and elementary slides. Only the bounded number of active factors need satisfy these estimates. Apply independent Haar input gates $s_x\in H$ at the vertices afterwards, so the resulting input law is the original one. Write $V_e$ for the value before applying these gates. Use the fixed frames and centralizer axial gauge in (12). Undo the induced site action $\rho(s_x)$ on the output. In this frame,

$$
              \widetilde Y_e=\exp(\zeta_e)\rho(V_e) A_e           \tag{18}
$$

on the small error chart. For estimates define $\zeta_e$ as zero on its complement. More precisely take the local logarithm of the error of $Y_e(v)(\rho(v)A_e)^{-1}$ and conjugate by $\rho(s_x)^{-1}$, with $v=s_x V_e s_y^{-1}$ in the adjusted coordinates. Since $s_x,v$ are independent Haar conditionally on the entire pre-gate field, we have

$$
  E[|\zeta_e|^2\mid V]\le C\epsilon^2,\qquad
  E[\zeta_e\mid V]=\bar\zeta_e\in\mathfrak c_\rho ,
$$

where $\mathfrak c_\rho$ is the centralizer Lie algebra and the mean is deterministic. Errors on edges with disjoint endpoints are independent conditionally on the pre-gate field. We have used a fresh kernel draw per link. The mean is common to all pre-gate values on the same edge, even if its kernel is position dependent.

All the errors in this compact test are at most $B^{-2/5}$ with probability tending to one, with (18) on its actual chart. Indeed $C d^4 B^{4/5}\epsilon^2=o(1)$. The deterministic centralizer logs and the active input logs also satisfy this bound on the same tails. In the transported plaquette logarithms, the error from replacing each link log by the sum of those of the three factors, taking the linear curl and omitting the small local frame corrections is $O(d B^{-4/5})$ per plaquette. This uses the finite product Taylor bound on each face followed by conjugation along a path with $O(d)$ edges. After the absolute weight sum and the square root coupling this costs $O(d^3 B^{-3/10})=o(1)$.

In the remaining linear sum write $a_e=(d_1^*f_{\alpha,d})_e$. At each spatial link $|a_e|\le C d^{-2}$ since it is a first difference of a smooth profile of scale d and height $d^{-1}$. There are $O(d^3)$ of them on a time layer. Bounded incidence of the endpoint dependence gives the conditional variance bound

$$
 E\left[\left|\sqrt{b_{N,j}}\sum_e a_e(\zeta_e-\bar\zeta_e)\right|^2
                 \ \middle|\ V\right]
              \le C b_{N,j} \epsilon^2/d=o(1).                  \tag{19}
$$

Here $B^{o(1)}/d\to0$ for the fixed positive $\zeta$. The deterministic field $\bar\zeta_e+\log A_e$ is orthogonal to the image of every active simple algebra because invariance of the trace form pairs a centralizing element to zero with every bracket, and the simple algebra is its own bracket. Equations (18)–(19) therefore give the following joint formula up to a vector tending to zero in probability,

$$
   X_{\alpha,j}^{\rm image}(t)
      = m_{\alpha,t}+
         \sqrt{b_{N,j}/b_{2,j}}\sum_l d\rho_l
                       X^{(2,l)}_{\alpha,j}(t)+o_{\Pr}(1).
                                                                  \tag{20}
$$

Here $m_{\alpha,t}\in\mathfrak c_\rho$ is a deterministic possibly varying displacement, and $d\rho_l$ denotes the representation differential in Lie coordinates. Replacing the linearized input curls by the transported projective ones in (20) uses the same Taylor estimate. The local axial choices for the input list can use the same common root on all three time faces. The scalar S itself is independent of every such choice.

This proves a restriction even for a map that tries to populate the missing directions by a small extra independent group rotation at every link. A joint hidden field correlating rotations on distinct links would enter (19) and must be charged separately. A common deterministic choice of frames has already been allowed.

## 10. A positive mixed fraction on one pair of physical delays

For the bounded scalar in (15) define

$$
  \mathcal L_j(w)=\frac{1}{w^2}\left[
    \frac{E[A_w(0)A_w(\tau_j)]}{E[A_w(0)]\,E[A_w(\tau_j)]}
        -\frac{E[A_w(0)A_w(2\tau_j)]}{E[A_w(0)]\,E[A_w(2\tau_j)]}
                                    \right].                  \tag{21}
$$

On the actual law the means agree by stationarity. Their subtraction here removes every constant Gram component. For an image with position-dependent kernels the separate means remove a deterministic one-time displacement price. Require the three means at some fixed $w_0>0$ to stay bounded below on the image. This is necessary even to match those of the target, whose Gaussian limits are strictly positive. If this condition fails the one-time law already disagrees.

Pass to any subsequence with the index list fixed up to permutation. The deterministic $m_{\alpha,t}$ in (20) are bounded under the assumption on the means. Indeed their norm is orthogonal to the random part in that formula, and $e^{-w_0|X|^2}$ has a global Lipschitz bound in X. Their deterministic factors $e^{-w\sum_\alpha |m_{\alpha,t}|^2}$ then cancel in each normalized ratio. By (16), (20) and the orthogonality of the different simple factors, the limiting random part of $S_j^{\rm image}$ in (21) is a sum of independent squares of Gaussian arrays with covariance $z_r$ per unit component. Each lower-rank triple has its nine coordinates multiplied in the quadratic form by $a_l=(N/2)I_l$. The target has $3D$ unit components. For one real Gaussian pair the covariance of its squared values at separation r is $2 z_r^2$. The two-time ratio of the bounded Laplace readings starts at one, with coefficient of $w^2$ exactly the covariance of the two squared norms. Thus

$$
 \begin{split}
 \lim_{w\downarrow0}\lim_{j\to\infty}\mathcal L^{(N)}_j(w)
                  &=6(N^2-1)(z_1^2-z_2^2),\\
 \lim_{w\downarrow0}\lim_{j\to\infty}\mathcal L^{\rm image}_j(w)
                  &=18(N/2)^2\sum_l I_l^2\,(z_1^2-z_2^2).
 \end{split}                                                     \tag{22}
$$

Each inner limit is **after** the original mesh and period limits at each fixed stop. The comparison holds along the corresponding extractions if stopped correlations have no specified unique limit. The calculation uses bounded observables throughout these limits. Only the last Taylor expansion on the finite Gaussian list differentiates in w.

The possible ratio is

$$
                      \frac{3N^2}{4(N^2-1)}\sum_l I_l^2 .        \tag{23}
$$

Equality to one is impossible for $N\ge3$, since it would require $N^2\mid4$. A zero representation loses the whole response. One defining doublet, the closest undershoot, has missing fraction

$$
                  \boxed{\quad \frac{N^2-4}{4(N^2-1)} .\quad}     \tag{24}
$$

It is realized by the ordinary rank-two coordinate embedding with the other colors spectators and the two **actual** couplings. At $N=3$ the image carries $27/32$ and the missing temporal contrast is $5/32$ of the target. Two or more units in the integer sum overshoot the parent contrast and hence do not give an exact model either. The first limit in (22) is strictly positive. There are finitely many possible active index lists. Thus any strict smaller margin in the separation holds with some sufficiently small fixed w and then all sufficiently high fixed stops, on the stated tails. At that stage both lags are positive fixed physical lengths.

This is an actual scalar discrepancy of the direct image experiment. It does not assert a positive decomposition of the upper spectral measure into the lower one and a measure of total mass (24). In particular (24) is neither a lower nor an upper bound on the missed fraction at arbitrarily late times. It excludes using an identity of all these projective observations on every sufficiently high measurement level to deduce a gap just by scalar tensorization. Uniform polynomial approximation on each fixed compact link list allows the same obstruction for the algebra generated by projective spin networks. Adjoint matrix entries separate projective group elements, their real polynomial algebra contains the constants, and averaging at the incident sites gives the invariant polynomials.

## 11. One-sided comparison at other angular strengths

Let $\mathcal P_r(w)$ denote the ratio of the two-time Laplace expectation to the product of its one-time means at lag $r\tau_j$ after the same ordered high-stop limit. For the target and the product image, respectively,

$$
 \begin{split}
 \mathcal P_r^{(N)}(w)&=(1-\theta(w)^2 u_r^2)^{-3D/2},\\
 \mathcal P_r^{\rm image}(w)&=\prod_{l:I_l>0}
                       (1-\theta(a_l w)^2 u_r^2)^{-9/2},
 \quad u_r=z_r/z_0,\qquad
 \theta(w)=\frac{2wz_0}{1+2wz_0}.
 \end{split}                                                     \tag{25}
$$

Indeed each real Gaussian pair contributes the inverse square root of the relative determinant of its two-by-two covariance perturbation. Orthogonality in (20) cancels the deterministic factor from each ratio. These formulas require independent lower histories at the same physical lag. They allow any fixed positive variance factors $a_l$ from a change of the relative coefficients on the same measurement grids.

For $n\ge0$ write

$$
             F(n)=(1-u_1^2)^{-3n/2}-(1-u_2^2)^{-3n/2}.
$$

This is strictly increasing. The difference of the two image products in (25) increases in each squared $\theta(a_lw)$. Differentiate that factor while leaving all the others positive and ordered at the two lags. Hence, at every w,

$$
     \mathcal P_1^{\rm image}(w)-\mathcal P_2^{\rm image}(w)
                  \le F(3\lfloor N/2\rfloor)<F(D) .
$$

The target difference tends to $F(D)$ as w increases. At a sufficiently large **fixed** w its excess is at least half the strict difference between these two displayed F values. This is a positive lower bound on the amount the pure product-link mechanism must miss, even if a small-w coefficient were retuned.

One may take the two lags $c\tau_j,2c\tau_j$ for any fixed $c>0$, first rounding to measurement planes. Use $z_c,z_{2c}$ in (16). As $c\downarrow0$, $1-(z_c/z_0)^2\sim 2c|z'_0|/z_0$ with $|z'_0|>0$. Thus the ratio of the image upper bound to the limiting target contrast decreases to zero as $O(c^{3(D-3\lfloor N/2\rfloor)/2})$. Choose c, then w, then a sufficiently high stop before the physical limits in each experiment. There is no uniform multiplicative upper domination of these mean-normalized contrasts by this class of product-link images. This does not preclude estimates with probe-dependent constants at late physical time.

If the lower observations themselves must be projective, there is a further restriction. Invariance of a kernel on replacing a single factor $v_l$ by $-v_l$ forces $\rho(-1_l)=1$ in G by (12) and the distance from identity of a nonidentity orthogonal involution. At $N=3$ any nontrivial factor in the lift then acts by the spin-one irreducible. Its index is four. The coordinate doublet plus a spectator used in (24) requires the ordinary SU(2) link, as allowed here.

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

## 14. When a finite-stencil angular correction can change the answer

One can go beyond a single-link channel under a different, explicit regularity assumption. This helps distinguish a local projection through the center construction from an unconstrained new angular action. Use a fixed number of independent lower histories and a fixed homomorphism $\rho:H\to G$. Suppose a proposed deterministic mean transporter $Q_e(V)$ has a translation-covariant fixed stencil in native units, satisfies $Q_e(1)=1$ and transforms by $\rho(s_x),\rho(s_y)$ at the endpoints. Assume a smooth identity branch in log coordinates with first and second derivatives bounded by $B^{o(1)}$ on the weak neighborhoods in use. For extra centered randomization put

$$
           Y_e=\exp(\xi_e)Q_e(V),\qquad
  |E[\xi_e\mid V]|\le B^{-1+o(1)},\qquad
  E[|\xi_e|^2\mid V]\le B^{-1+o(1)} .                          \tag{28}
$$

Use bounded Lie logarithms for the extra errors in a weak local frame, allowing the indicated conditional statements off an input exception of probability $o(1)$. Let $\Gamma_j$ be the expectation on that event of validity of the operator norm of the conditional covariance of the error array on the tested patch, in counting metric. Then

$$
                 \Gamma_j=o(d/B)                               \tag{29}
$$

is sufficient for precisely the same contrast formula (23), and the same upper obstruction (25).

To prove this, the derivative T of the mean map at the identity agrees with $d\rho$ on every additive site gradient by covariance. On a fixed rectangular enlargement of the stencil a potential with zero curl is a gradient, by elementary slides. Consequently

$$
                         T=d\rho+R d_1
$$

for a finite stencil R with coefficients at most $B^{o(1)}$. This follows either from a fixed finite-dimensional inverse on the curl range or by expressing each non-tree edge by its tree loop. The formula is translation covariant. The new term in a filtered curl pairs $d_1 A$ against $R^* d_1^* f_{\alpha,d}$ in the scaled input variables. The squared norm of this test array is $O(B^{o(1)}/d)$ by the same first-difference count as in (19). It is still a fixed linear combination of translated sixth differences with the same or smaller absolute-weight bound. The characteristic-function proof of (17) thus applies, with fixed stencil shifts in any of the four directions allowed. Its leading covariance is at most $B^{o(1)}$ times the squared test norm by ellipticity of $d_1^*\widetilde H d_1$ on the transverse space. Hence this correction tends to zero in probability. No independence of the input plaquettes was used.

The ordinary Taylor errors on the weak stencil are bounded by the same $o(1)$ estimates as in §9, now allowing the subpower derivative constants. The large-error union bound of that section only needs the second moments in (28). The conditional bias of the linear error is at most $B^{-1/2+o(1)}d$, and its mean conditional variance is at most $C B\Gamma_j/d$. This proves the assertion. In particular with the other assumptions fixed, matching the true contrast along high stops requires

$$
                        \liminf_j (B/d)\Gamma_j>0.              \tag{30}
$$

Otherwise a subsequence would obey (29). This is a lower requirement on a correlated angular input, not a conclusion that such input is generated. Independent random numbers on fixed overlapping neighborhoods with (28) have bounded covariance incidence and obey (29).

There is a specific limitation for conditional center variables. Suppose at the **bare** comparison scale the extra errors (28) are functions of bounded-radius pieces of the conditional label gas in [center reconstruction §12.3](../center-reconstruction.md#123-local-evaluation-of-the-remaining-sum), after fixing the continuous projective input. Allow independent local auxiliary numbers and any fixed number of independent such gases. On accepted fields, the strong clusters have bounded diameter at fixed r. Two bounded local readings at native separation L large enough have conditional covariance bounded by

$$
               C_{N,r}\,(D_{\rm deg}\eta)^{\lfloor L/C_{N,r}\rfloor},
         \qquad \eta=e^{-6 b c_N} .
$$

Here $D_{\rm deg}$ is the degree bound of that enlarged weak graph. To see the estimate, separate the two bounded sets of incident weak variables by a ball about the first of graph radius a fixed fraction of their graph distance. Apply (38) there with arbitrary exterior weak data, and then average the independent strong-cluster draws. Their neighborhoods can be enlarged by one graph step first. The constants can absorb a fixed reduction of the radius. At bounded distances use the conditional second moments of (28) instead. Summing the resulting absolute covariance rows gives $\Gamma_j\le B^{-1+o(1)}+O(e^{-cB})$ when the native comparison coupling b is comparable to B. The local vacant-exterior evaluation with disjoint draws has the same short-range limitation. Thus **under (28) and the smooth equivariant mean assumption**, summing local center labels cannot supply (30).

The distinction matters. The finite-range action on the continuous projective fields need not have short-range conditional correlations in those fields. Equations (28)–(30) impose no such property on the true vacuum. Nor may one identify the history-dependent effect of eliminating an entire interval of finer levels with a fixed native stencil at a stopped level. The direct link test, the regular finite-stencil extension and the whole-section scalar comparison have these different scopes.

## Evidence and scope

The rank-two reference uses the ordinary spectral assumption stated in §2. The Haar calculation (6)–(14), the noisy correction (19), the scalar contrasts and the conditional probability comparison are independent deductions. The stopped score input and transported-variation method are from the companion [face calculation](bridge-patches.md#15-two-moments-at-the-actual-stop-by-a-local-haar-identity). The [center sum](../center-reconstruction.md#12-arbitrary-powers-and-local-insertions) is used with the same returning law. The Ogilvie comparison and its direction were checked against [the original manuscript](https://arxiv.org/abs/hep-lat/9806018) by the source specialist. Here only the specified source passages and local estimates have been examined. The full upstream construction, a uniform physical rank comparison, and the Yang–Mills gap have not been independently established in this note.
