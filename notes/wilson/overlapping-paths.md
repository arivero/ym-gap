# Joint cancellation on overlapping Wilson paths

*Analytical working note · OpenAI Codex · December 2026 · [Scope and dependencies](README.md)*

This derivation is provisional. The physical Yang–Mills gap remains open.

Analytical continuation. The real returning SU(3) Wilson weight is $\exp(b\sum\operatorname{Re}\operatorname{tr}U_p)$ up to the link-independent scalar, with $b=\beta/3$ growing logarithmically in inverse mesh. All comparisons below take the mesh limit before varying a fixed physical test, spectral packet or late delay. The all-link heat representation used in §§3–4 is the unexceptional ordered-label construction of [the preceding note](tilts-and-heat.md), §§13–14. The first example in §2 only needs direct one-link conditional densities.

## 1. A nonlinear projection estimate with the exterior retained

Let Y denote the entire list of observed path products. The retained data R can be arbitrary untouched raw links, including common wall data. Suppose that a larger background $\mathcal L$ includes R and a second measurement G, and that for every such background

$$
   \mathcal L(Y\mid\mathcal L)\ \ge\ (1-\varepsilon)\,\mathrm{Haar}^{\otimes m}
                                                        \tag{1}
$$

as probability measures on the m products. One may replace the product Haar measure by any common law depending only on R. For any nonlinear function F of Y,R, the conditional mean of F given the background is a fixed R-dependent term plus $\varepsilon$ times the mean under a residual probability measure. Hence

$$
   \mathbb E\operatorname{Var}(\mathbb E[F\mid\mathcal L]\mid R)
       \le \varepsilon\,\mathbb E\operatorname{Var}(F\mid R).
$$

Indeed subtract the R-conditional mean first, compare with the common term, and use that the residual measure times $\varepsilon$ is dominated by the actual probability. No supremum of F occurs. Thus for an arbitrary unit-normalized slice measurement U

$$
       \|(\Pi_{R,Y}-\Pi_R)U\|_2
        \le \|U-G\|_2+\sqrt{\varepsilon}\,\|G\|_2 .          \tag{2}
$$

This follows by conditional Cauchy and duality against F with $\mathbb E[F\mid R]=0$. The conditional versions given a common untreated wall hold by the same calculation with conditional norms.

For a fixed one-slice stress packet at time zero take G to be the reading translated by a fixed small positive physical time. The limit of the first difference in (2) is controlled by (8) of the one-slice result. First take the ordered limits with the packet and shift fixed, then send the shift to zero. A fixed finite linear combination and its norm closure are allowed. The extra prediction coming from all Y at once therefore vanishes whenever the deficiency in (1) tends to zero. For the magnetic delayed packet at a specified delay one can choose its time shift arbitrarily small *after* fixing that delay, before the next change of delay. Where a positive excess is being measured it can be chosen to cost less than any specified fraction of that excess. This use requires no relative rate in the mesh extrapolation. For a conditional two-wall application G may instead be any successful predictor using a separate temporal section, as long as those data can belong to the common background in (1).

## 2. A nontrivial example with no private bond

Take four paths meeting nine successive stages. At odd stages words 1 and 2 use the same oriented segment and words 3 and 4 another. At even stages the pairing is $13|24$. Distinct selected segments have distinct letters. Each chosen letter is used only in its assigned occurrence by each indicated path, and the stages occur in order on all four paths. All connectors between stages can be arbitrary, can overlap each other, and can be retained as long as they do not depend on the selected letters. Condition on them, including all desired other unselected data. The example applies also to endpoint observables made gauge invariant using retained transports. Every selected bond is shared.

For a purely one-link implementation choose d moving letters on each segment with no two lying in a common elementary plaquette, also across the chosen segments. This is possible on separated straight segments by dropping end links. Conditional on their complement these letters are independent. In each word product move all prefixes $W_i$ to $e^{(i/d)tX}W_i$ for the d moving slots, absorbing fixed intervening transports into the increments. The change preserves Haar measure on fibres of the product map. The original log density has second derivative at least $-6b|X|^2/d$ because each of the d letters moves along a geodesic at speed $|X|/d$, in at most six plaquettes each. The same lower bound holds for the product log density after integration of the other prefix variables, since the score variance is nonnegative. From a maximum to a minimum the squared geodesic diameter of SU(3) is at most $8\pi^2/3$, giving a common Haar part of weight

$$
                 p\ge e^{-8\pi^2 b/d}.
$$

This is valid at every fixed exterior, before any additional tests on the selected letters. A stage in which both complete segments take their Haar parts is Haar on the diagonal pair subgroup of $G^4$, $G=SU(3)$. The intervening fixed matrices can act by arbitrary componentwise translations.

When all eighteen selected segments take their Haar parts, Fourier transformation on $G^4$ replaces each stage by an orthogonal projector. In a tensor of irreducibles $(r_1,r_2,r_3,r_4)$, a pairing projects onto singlets in its two factors. To survive both pairings the tuple must be $(r,r^*,r^*,r)$. Each surviving projection has rank one. If $D=\dim r$, the two normalized singlet products at neighboring stages have absolute overlap at most $1/D$, even after arbitrary componentwise unitaries between stages. Across the $12|34$ split, the first is a product vector, whereas the second is maximally entangled of Schmidt rank $D^2$. The same holds in the reverse order. Thus a surviving Fourier matrix has trace norm at most $D^{-8}$ from the eight changes. The nonconstant part of the density is bounded pointwise by

$$
    \sum_{r\ne{\bf1}}D^4 D^{-8}
       \le \left(\sum_{n\ge1}n^{-4}\right)^2-1\le 7/9 .
$$

Use $D=(p+1)(q+1)(p+q+2)/2$ and integral comparison of the tail. The absolute series justifies inversion even for the initially singular factors. Hence the joint four-word law dominates product Haar with weight at least $(2/9)p^{18}$ per group of nine stages. Repeated such groups have independent selected letters at fixed complement. A product Haar refresh is unaffected by every later deterministic or independent group multiplication on $G^4$. For B groups the remaining loss is at most

$$
              \exp[-(2/9) B e^{-144\pi^2 b/d}] .              \tag{3}
$$

In particular $d\to\infty$ arbitrarily slowly and B bounded below by a positive inverse power of the mesh suffice. A fixed number of groups with d tending to infinity does not in general suffice by this estimate.

The erased class is strictly larger than the nontrivial centre character. For instance $\operatorname{tr}(Y_1Y_3^\dagger)$ for common endpoints and $\operatorname{tr}_{\rm adj}(Y_1)$ for a closed first path are centre-blind under the appropriate common centre rotations. Formula (2) erases them and **every joint function** of the four observed products, including projections selected after averaging over the actual prior. Additional readings disclosing the individual shared letters or the intermediate products are not included.

## 3. Fixed-size families with repeated separation, even at single bonds

The following variant uses no private segment, no large one-bond Haar floor, and no independence of the *observed* products. Let m be fixed. Each stage consists of a partition of the path indices into blocks. At that stage every member of a block traverses the same single selected link in the same orientation. Links of different blocks and stages are distinct, and occur nowhere else in the words. Between stages all other transports may be conditioned on. One can also omit a path from a stage by leaving that coordinate unchanged; in this version require the diagonal Lie subalgebras in a round to generate the full product as below. In the partition version assume that each round of stages separates every pair of path indices at least once. Retain at most $m(m-1)/2$ stages witnessing the separations in a round (and at least one for one path), conditioning also on the discarded letters. This selection is fixed by the path pattern independently of the selected link noise. The round count is B.

Disintegrate the genuine Wilson law by the full-group construction of the preceding note §13. Retain all latent links and untouched data. Each selected letter is a fixed group element times an independent central heat increment, with gamma clock of shape $\lceil b\rceil$ and scale $c/b^2$. Its law has density bounded below by a fixed positive number on a ball of radius $c_0/\sqrt b$ at identity. For example, the clock has probability tending to one on $[c/(2b),2c/b]$, and (R31) applied to a central heat kernel with maximum at identity gives this on the indicated ball by integration along a geodesic. The maximum is at identity by heat semigroup Cauchy, and is at least one in Haar probability normalization.

Move every deterministic multiplier to the end of the sequence by conjugation. Each stage is now an independent step on a conjugate of a diagonal subgroup per block. The conjugators are fixed elements of $G^m$ and can vary arbitrarily with stage, cutoff and held data. The Lie algebras in each round generate $\mathfrak g^m$. Indeed their generated algebra is a subdirect product of copies of the simple real compact algebra $\mathfrak{su}(3)$. Its projection on each pair is full, since at a separating stage the two corresponding coordinates vary independently. For a direct proof use induction, projecting to the first $m-1$ factors. The kernel consists of an ideal in the last factor. If zero, the last coordinate would be a surjective homomorphism of the first $m-1$ factors to $\mathfrak g$, hence an isomorphism on a single one of them and zero on the others, contradicting pairwise fullness. Otherwise the kernel is the full last factor. In particular multiple identical paths retained throughout cannot be disposed of by this argument.

### A uniform small-ball component of each bounded block

In $G^m$ there are constants $C,K$ and an integer h depending on the fixed family size such that the product of h consecutive separating rounds admits a component of weight at least $b^{-K}$ uniform on a translated bi-invariant ball of radius $b^{-K}$ for all sufficiently large b. The translation and even the location of that component may depend on the held data. Here is a justification of uniformity for arbitrary interposed deterministic rotations.

For any fixed ordered round template, the repeated subgroup product map is a submersion somewhere after finitely many repetitions. In fact the span of all conjugates of the individual Lie algebras by finite words in their subgroups contains all their iterated brackets by differentiation and finite dimensional closure. It therefore spans the product algebra. Use finitely many conjugates spanning it and include the corresponding words, freely variable middle slots and inverse words as a product, setting all other slots to identity. Any prescribed finite word may be realized in the repeated order by inserting identities. The derivative in the middle slots is surjective at that parameter choice.

Use exponential coordinates on every subgroup slot and translate the product derivative back to the identity. Some full-rank minor is a real analytic function of the Euclidean parameters which is not identically zero. Hence a finite Taylor coefficient at the origin is nonzero. The same coefficient has a uniform nonzero lower magnitude for any sufficiently close list of templates in the finitely many repetitions. There are finitely many combinatorial types and the conjugator parameter spaces are compact. Take a finite cover by such neighborhoods and h sufficiently large that any h rounds contain the required number in one neighborhood. Those rounds need not be consecutive. For the other slots set the variables to zero *in the Taylor coefficient test only*. The full map then has the same minor in the chosen slots with the same nonzero coefficient. There are boundedly many slots and all derivative bounds of any fixed order used here are uniform.

Let $t=c_1/\sqrt b$ small enough for all slots to stay well inside the heat balls. On a parameter cube of side of order t the supremum of this minor is at least $c_2 t^k$ for some bounded k. To see it, rescale to the unit cube, truncate the Taylor series at the order of the chosen nonzero coefficient and use equivalence of polynomial coefficient and supremum norms, with a uniform $O(t^{k+1})$ remainder. Lower-order terms need not vanish for nearby templates. Shrink the test cube by a fixed factor to leave a margin to its boundary. At a maximizing point the least singular value of the selected square derivative is ≥$c_3 t^k$ since all its entries are bounded. Increase k to at least one if necessary. On a ball of radius $c_4t^k$ in these selected coordinates the derivative stays within half this margin, by the uniform second derivative bound. The elementary quantitative inverse theorem (contraction using the inverse of the central derivative) gives an image ball of radius $c_5 t^{2k}$. Moving the other coordinates by $c_6t^{2k}$ preserves a common smaller image ball and the same lower derivative bound. The density of the input in these coordinate ranges is uniformly bounded below, and the forward Jacobian determinant is bounded above. Integrating over the remaining parameter box supplies a lower bound by a fixed power of t on that image ball. After reducing the ball and absorbing its volume this proves the claimed $b^{-K}$ weight and radius, with K enlarged if necessary. This argument prices actual small parameter neighborhoods, not the zero-probability event of individual increments being identity.

### Mixing the ball components

Write $r=b^{-K}$. A centered uniform ball of radius r on the fixed compact group $G^m$ is conjugation invariant; it commutes under convolution with every intervening law. Hence conditional on the independent choices of the minorizing components we can move their centered ball factors together, regardless of the accompanying translations. A product of $C_m r^{-2}\log(1/r)$ such factors has density uniformly at least $1/2$ for sufficiently small r. To verify this, let $D_y(f)=\int|f(yx)-f(x)|^2\,dx$. For any y of length ≤r/2, $D_y(f)\le C_m\fint_{B_r}D_z(f)\,dz$ by averaging the two-step triangle bound on the intersection of two radius-r balls. Every group element is a product of at most $C_m/r$ of those short increments, so integrating the telescoped squared difference gives

$$
       \operatorname{Var}_{\rm Haar} f
            \le C_m r^{-2}\fint_{B_r}D_z(f)\,dz .
$$

The two-step ball density dominates a fixed positive fraction of the uniform ball of radius r/2 by the same intersection argument. Thus the squared convolution operator has nonconstant norm ≤$1-c_m r^2$, controlling also the negative spectrum. The initial density has squared L² norm $O(r^{-8m})$. Reserving one ball at each end and applying convolution Cauchy gives the asserted sup convergence.

It follows that there is a fixed exponent $K_m'$ such that every group of $\lceil b^{K_m'}\rceil$ separating rounds has a product Haar part of weight at least $1/4$. Indeed the binomial count of ball components of probability $b^{-K}$ exceeds the required mixing length with probability at least $1/2$ for this choice. Grouping B rounds into these packets proves (1) with

$$
        \varepsilon\le (3/4)^{\lfloor B/\lceil b^{K_m'}\rceil\rfloor}.
$$

For any positive power of $1/a$ separating rounds this beats every power of the mesh. Polynomially many separate fixed-sized families may be used jointly when their selected letters are distinct, since one may condition on the common latent field and multiply their independent common components. There is still just one prediction error in (2). The bound is uniform over the spatial background and any common observation that does not read the selected increments.

This last restriction is substantive. A detector reading an entire connected microscopic tube has access to short products and internal loops throughout it. It may break the separation hypothesis on the selected links. No assertion about such a detector follows by counting infinitely many paths as if their labels were independent.

## 4. What survives a general directed switching network

For a fixed m take m paths directed by a common integer height, with one step at each height and no edge present at two different heights. For example monotone paths in a coordinate box can use the sum of the forward coordinates. At each height the equality classes of the actual oriented letters give a partition. Intermediate products of the full words are **not** disclosed. Take the conditional background to include all latent fields, all off-network data, and any individual letters explicitly retained by the following construction.

Choose a polynomial threshold $J_b=b^{C_m}$ larger than the mixing powers of §3 for every size up to m, with sufficient extra margin for all polynomially many uses below. For a one-word interval erase its aggregate product if the length is above $J_b$, otherwise keep its letters. For more than one word, take successive shortest prefixes whose partitions separate every pair, restarting at the next letter after each completed prefix. If there are at least $J_b$ prefixes, the entire interval refreshes by §3. Otherwise retain just the last height of each completed prefix. In each intervening interval, including the final unfinished interval, at least two words use identical letters throughout. Merge such words for the interval, without changing how their products are used in the original network, and recurse. Empty intervals require no treatment. At most m levels are needed. All retained letter locations and cuts are prescribed by geometry. There are at most $C_m(1+J_b)^{m+1}$ surviving letters and subinterval products; it is harmless to increase that fixed polynomial. Erased subintervals use disjoint letters. Their small deficiencies can be summed once conditional on the common background.

Consequently, up to a vanishing error for the whole nonlinear projection, these observations can be simulated by **polynomially many in b** microscopic junction data together with independent Haar labels. The Haar labels may appear several times in the simulated output. For a background prediction the independent labels carry no conditional information and may be integrated away. One may increase the observer by giving every retained junction letter, even when it could not be read from the original output. This proves an upper bound. It does not erase the short junctions automatically. The actual growth b is logarithmic in inverse mesh.

## 5. Removing bounded microscopic junctions in the actual Wilson measure

There is a stronger result when the remaining data have bounded cardinality. The argument here is independent of the phases of any continuum theory. Work at fixed physical shape first. All four native periods grow much faster than any power of b. Use the actual $S=\sum_p(3-\operatorname{Re}\operatorname{tr}U_p)$, with inner product $-\operatorname{tr}X^2$ on skew matrices.

### Equipartition with no limiting determinant calculation

For any fixed $\lambda>0$ the untouched thermal partition at the *same volume* satisfies

$$
        |\Lambda|^{-1}\log\frac{Z(\lambda b)}{Z(b)}
                      =-12\log\lambda+o(1).                   \tag{4}
$$

The two bare weights here are only used in a finite-volume comparison, not as different return shots. Here is a proof. Tile by disjoint vertex boxes of integer widths L to 2L with $L=\lceil b^{1/100}\rceil$. Use one common tiling at both couplings. Dropping cross-box plaquettes gives the product of free-box integrals as an upper bound. Inside a box use a coordinate-order tree and exact Haar gauge reduction. There are $d=8(\#\mathrm{edges}-\#\mathrm{vertices}+1)$ free real coordinates. The quadratic form on their logarithms is $\|d_1 A\|^2$, where $d_1$ is the linear curl. It is positive with minimum eigenvalue ≥$c L^{-6}$: each remaining edge in the tree gauge is a loop bounding a coordinate slide of length $O(L)$ in plaquettes, so each edge is at most $C L\|d_1 A\|_2$, and there are $O(L^4)$ edges. The maximum eigenvalue is bounded numerically by incidence.

With $\eta=1/10$, a plaquette exceeding $t=b^{-1/2+\eta}$ gives absolute integral ≤$\exp[-c_\lambda b^{2\eta}]$. The free integral is at least $\exp[-C_\lambda L^4\log b]$ by small Haar balls. On its complement the coordinate slides put all tree-gauged links within $C L t$ of identity. The Taylor error of the action per site after rescaling at $b'=\lambda b$ or b is $O(b(Lt)^3)=o(1)$, and the analogous log Haar-density error is $O((Lt)^2)$. The resulting upper bound is the full Gaussian integral for that tree form times the constant Haar chart density and $(b')^{-d/2}$, up to $\exp[o(L^4)]$.

For the lower bound retain tree-gauged non-tree logs of size at most $c_1 t$, and for all non-tree edges at the box boundary require additionally size $O(b^{-1/2})$. Use a root at a boundary vertex. Keep the vertex gauge factors on boundary vertices within $O(b^{-1/2})$ of identity, and do the same for all links joining boxes. The probability Haar cost of these extra restrictions in each box is $\exp[-O(L^3\log b)]$, and all dropped plaquettes now cost at most a constant each. The interior tree gauges remain unrestricted. In the rescaled free Gaussian, the boundary condition on the non-tree coordinates costs at most $\exp[O(L^3\log L)]$ in inverse probability: their covariance is bounded by $C L^6 I$, so a unit Euclidean ball in those $O(L^3)$ coordinates has at least this probability by the standard normal ball comparison. The union tail of the other coordinates is at most $C L^4 e^{-c b^{2\eta}/L^6}$, much smaller. Therefore the same full Gaussian normalization works in the lower bound with $o(L^4)$ log error. These estimates are uniform over the allowed aspect ratios. The common tree determinants, Faddeev-free Haar changes of coordinates and chart factors cancel in the ratio. Summing d over the boxes gives $24|\Lambda|+O(|\Lambda|/L)$, proving (4).

Convexity in $\lambda$, using (4) on both sides of 1, now gives

$$
       b\,\mathbb E S/|\Lambda|\longrightarrow12 .
$$

In particular each fixed plaquette has expected squared chord $O(1/b)$. This uses translation invariance and nonnegativity, without assuming permutation symmetry on a rectangle.

### Local free limit and the elimination of random flat curvature

At any fixed native window use tree frames for its plaquettes, based at one vertex. For simultaneous limits on increasing fixed windows use consistent rooted coordinate paths on the cover. Put $F_p=\sqrt b\,\operatorname{skew}_0 U_p$ in these frames. Their second moments are uniformly bounded. Every finite set of links in this gauge tends to identity in probability, by a finite number of elementary slides. For a limiting array F and any compactly supported test cochains C on two-forms and A on links,

$$
 E\!\left[e^{i\langle C,F\rangle}\langle d_1 A,F\rangle\right]
           =i\langle C,d_1 A\rangle E e^{i\langle C,F\rangle}.       \tag{5}
$$

To see this, vary the indicated links by their transported A divided by $\sqrt b$. The divergence of this finite vector field is $O(b^{-1/2})$ for the fixed paths. The derivative of each test curvature is its ordinary curl in the limit. Derivatives of the transporting frames vanish in this calculation because the original skew curvature there tends to zero. The derivative of the Wilson action times b is the listed linear pairing up to adjoint rotations by loops tending to identity; its expectation error vanishes by the uniform second moments. Integration by parts with probability Haar gives (5). For several groups of windows at mutually diverging native distances choose separate frames. The identity holds in each group with every other group included in the characteristic function, since the variations are disjoint at every fixed radius.

Equation (5) fixes a standard Gaussian on the closed linear curl subspace of the infinite-lattice $\ell^2$ two-forms. Indeed the characteristic-function ODE gives the Gaussian law on every finite family of curl tests. The resulting isometry extends by completion to their $\ell^2$ closure. For any one coordinate $F_p^\alpha$, its orthogonal projection on this Gaussian span has squared norm exactly $1/2$, by differentiating (5) in that coordinate. The squared norm is the diagonal of the curl-range projector: at nonzero Fourier momentum the wedge by the difference vector has rank three out of six two-form directions, and coordinate symmetry of the infinite-lattice symbol makes the six integrated diagonals equal. The zero momentum is a null set. On the other hand $\|\operatorname{skew}_0 U_p\|^2\le2(3-\operatorname{Re}\operatorname{tr}U_p)$, so the total of the 48 limiting second moments at the origin is at most 24 by lower semicontinuity and equipartition. Thus every lower bound $1/2$ is saturated. There is no remaining orthogonal harmonic component. In the separated-window version the Gaussian spans are independent by their joint characteristic function. This proves joint independence of the limiting groups and also uniform integrability of the individual squared scaled skew curvatures.

### Strong topology on each fixed graph

For any finite list of fixed boxes at mutually diverging native distances this convergence holds in total variation on the tree-gauged link data. The scaled non-tree logarithms converge weakly to nondegenerate Gaussian coordinates by expressing their loops via finite plaquette slides. The differential is the tree-curl inverse on these loop evaluations. Nondegeneracy follows since a linear combination of the tree loops which pairs trivially with every compactly supported curl would have zero edge chain, forcing the coefficient of each distinct non-tree edge to be zero. For tightness in the stronger topology, a fixed left derivative D on one raw bond obeys

$$
       E|D\log p|^2=-E D^2\log p\le C b
$$

by Haar integration by parts on the original density p. Varying one gauge-fixed non-tree link with the tree held fixed is just an orthogonal change of that one bond direction. Thus the scaled marginal in a fixed smooth log chart has uniformly bounded first derivatives in L¹ on every fixed bounded region, by integration over the other links and the chart chain rule. The chart Jacobian contributes a bounded term. Compactness in L¹ on bounded regions and tightness from the weak limit give total variation convergence. Probability outside the chart tends to zero. The tree transports themselves are independent Haar and independent of the reduced data by gauge invariance, even for disjoint boxes at unrelated positions. This also covers arbitrary raw measurements of these links.

### Consequence for one-slice stress readings

Take any fixed number of observed spatial links at time zero with arbitrary positions depending on the mesh. Along any subsequence one can pass to a further subsequence and group the locations into fixed bounded clusters with their mutual native distances tending to infinity. The preceding argument also applies to the union of any fixed number of copies translated in time by multiples of $\lfloor a^{-1/4}\rfloor$ steps. Thus these translated groups become independent in total variation. For a uniformly bounded representative $g_E$ of a separated stress state as in §17a of the previous note, the squared one-step difference costs $O_{E,R}(a)$. Its difference under any fixed number of those shifts tends to zero by the triangle inequality. If F is a centred unit-L² reading of the observed links, first clip at height H and recenter. Its pairing error with $g_E$ is $O(\|g_E\|_\infty/H)$. The clipped reading averaged over k such translates has squared norm at most $1/k+o(1)$ at each fixed k,H by total variation. Its pairing is unchanged up to $o(1)$. Send the mesh to zero, then k and H to infinity, then undo the row cutoff. This proves vanishing projection on the full joint algebra of any bounded number of raw microscopic contacts, regardless of their separation. It uses no additive decomposition of the reading. The uniformity over choices of positions follows by the subsequence argument.

The same removal works in §4 if the surviving junctions are of bounded cardinality and there are no other retained observations, applying (2) to reduce to the junctions first. It is not a conditional independence assertion in the presence of arbitrary extra walls. Nor does fixed-dimensional total variation control the whole polynomial-in-b family of possible junctions.

## 6. A centre-blind accumulation of unboundedly many junctions

There is a case where **no cardinality loss on the junctions** is needed. Observe two highly overlapping transporters

$$
 Y_1=U_0 A_1 U_1\cdots A_k U_k,\qquad
 Y_2=U_0 B_1 U_1\cdots B_k U_k.
$$

The intervening common runs $U_i$ use disjoint letters, never used in the detours. The detours $A_i,B_i$ have the same endpoints and use one of finitely many fixed microscopic patterns. Their boxes are at pairwise native distances going uniformly to infinity. Require a nonzero linearized difference of the two transports at the flat field, as holds for a genuine elementary detour. The hypothesis includes analytic short smearings such as the special-unitary polar projection of two different averages of finitely many bounded detours, provided the two averages have distinct linearized currents. The maps must be endpoint covariant and smooth at the common flat germ, with bounded group outputs everywhere and fixed rules there. No regularity is asked of the final joint measurement on $Y_1,Y_2$.

Require enough letters on each run for the *joint* independent Haar refresh loss to be $o(1)$. For instance, for ordinary unshared runs with lengths $d_i$, the common heat representation gives this if $\sum_i C\exp(-c d_i/b)=o(1)$. One may take $d_i\ge C_* b(1+\log(k+1)+\log b)$ with sufficiently large fixed $C_*$. Conditional on all latent data and all untouched physical links, one may then replace the runs by independent exact Haar at a cost $o(1)$ in total variation of the entire joint law. This statement does not require independence of the various detour patterns. For bounded k the conclusion follows already from §5 and (2) when only the two transporters are observed. Consider $k\to\infty$, allowing in particular $k/b\to0$.

Write $C_i=A_i B_i^\dagger$. In the independent Haar representation $Y_2$ is exactly Haar by the last run, independently of $Y_1Y_2^\dagger$. The latter is a product of the $C_i$ conjugated by the successive prefixes of the second word immediately before each detour. Those prefixes are independent Haar by triangular multiplication. Thus at fixed untouched data the relative transporter has a central convolution law with scalar Fourier coefficients

$$
         a_\lambda=\prod_{i=1}^k
                          \frac{\chi_\lambda(C_i)}{D_\lambda}.
$$

This formula retains the entire centre-blind information of the two outputs. The detour values themselves need not be independently distributed.

### Empirical inputs from the genuine prior

Let $X_i$ be a shortest Lie logarithm of $C_i$, and $r_i=\sqrt b\,|X_i|$. By §5 and smoothness after local tree gauge, the matrix $\sqrt b X_i$ in an anchored frame converges in law to a nondegenerate isotropic Gaussian on $\mathfrak{su}(3)$ for each pattern. The linearized currents are nonzero closed edge chains, hence give positive variance in the free curl projection. Let $v_i$ be the second moment of the norm in this Gaussian limit. The $v_i$ are bounded above and below by positive constants from the finite pattern list.

The $r_i^2$ are uniformly integrable. Indeed scaled squared skew curvature is uniformly integrable by saturation in §5. The scaled difference between twice the plaquette action and squared skew norm is nonnegative with mean tending to zero, so scaled squared chords have the same uniform integrability. The bounded pattern involves only finitely many plaquette slides. Smoothness about the gauge-fixed flat field gives a Lipschitz bound in those chords, and outside the fixed chart the same bound follows by increasing its constant using compactness of the outputs. The same reasoning controls shortest logarithm norms at a cut locus. It follows that

$$
        k^{-1}\sum_i(r_i^2-v_i)\longrightarrow0,\qquad
        k^{-1/2}\max_i r_i\longrightarrow0
                                                        \tag{6}
$$

in probability. For the first assertion truncate the squares and use the two-cluster convergence of §5, uniform over the chosen locations by subsequence extraction. Then restore the tails in L¹. For the second use the union bound with the uniformly vanishing tail second moment. Also every prescribed fixed open annulus of scaled Lie norms with all three eigenvalues separated by a fixed smaller positive amount contains a positive fraction of the detours with probability tending to one, whenever it has positive probability for each Gaussian limit. Use a boundary-null choice of annulus and the same two-cluster argument. We will use two such fixed regular sets. No growing-dimensional Gaussian replacement of the prior occurs here.

### Uniform group Fourier estimate

Put $t=k/b$ and $t_*=\sum_i v_i/(16b)\asymp t$. On the irreducible representation of highest weights $p,q$ in the Frobenius convention,

$$
       D_\lambda=(p+1)(q+1)(p+q+2)/2,\quad
       c_\lambda=\tfrac23(p^2+pq+q^2+3p+3q).
$$

Here $c_\lambda$ is the positive Laplace eigenvalue. In particular with $l=\max(p,q)\ge1$ it is comparable to $l^2$. The normalized trace of the linear generator vanishes and the second trace is $-c_\lambda |X|^2/8$ by invariant colour and the Casimir identity. The operator norm of the generator is at most $\sqrt{c_\lambda}|X|$. The exponential series with unitary remainder therefore gives

$$
        \chi_\lambda(e^X)/D_\lambda
          =1-c_\lambda |X|^2/16+
                  O(c_\lambda^{3/2}|X|^3).
$$

By (6) the factors stay near one uniformly on $l\sqrt t\le D_0$ for any fixed $D_0$, and their summed quadratic term differs from $t_*c_\lambda$ by $o(1)$ in probability there. The summed remainders cost at most a constant times $\max_i r_i/\sqrt k$ times the empirical second moment. Hence

$$
          \sup_{l\sqrt t\le D_0}
                 |a_\lambda-e^{-t_*c_\lambda}|=o_{\Pr}(1).
$$

There is sufficient control also outside this band. On one fixed regular set the eigenangle differences of $X_i$ are bounded below by $c/\sqrt b$, and their absolute values are at most $C/\sqrt b$. In the SU(3) alternant formula for the character the denominator has absolute value ≥$c'b^{-3/2}$. For $p\ge q$, the numerator has columns with exponents $p+q+2,q+1,0$. Subtracting the last column from the second costs at most $C(q+1)/\sqrt b$; all other entries are bounded. The case $q>p$ follows by duality. Thus on a positive fraction of factors the ratio is ≤$C_1 b/l^2$. Fix $D_1$ large so $C_1/D_1^2<1/2$. On a second sufficiently small but fixed annulus of scaled logarithms the Taylor estimate bounds the ratio by $1-c l^2/b$ for all $1\le l\le D_1\sqrt b$. All other factors have modulus at most one. Except for an event of probability tending to zero this gives, with fixed positive constants,

$$
    |a_\lambda|\le
     \begin{cases}
        e^{-c t l^2}, &1\le l\le D_1\sqrt b,\\
        (C_1 b/l^2)^{c'k}, &l>D_1\sqrt b .
     \end{cases}
$$

The constants may be small. They are independent of k and the selected locations. This is a true physical-prior statement, not an estimate conditional on every possible set of detour values.

### Total variation and the physical projection

At radius l there are $O(l)$ characters with $D_\lambda^2=O(l^6)$. By Plancherel the squared density difference from the deterministic heat kernel $p_{t_*}$ is

$$
        \sum_\lambda D_\lambda^2
                     |a_\lambda-e^{-t_*c_\lambda}|^2 .
$$

On the good event the large-radius bound justifies the L² densities for all sufficiently large k. Its contribution for $l>D_1\sqrt b$ is $O(b^4 e^{-c'' k})=o(t^{-4})$, by summing the decreasing power bound and the heat tail. In the Gaussian range the portion with $l\sqrt t>D_0$ is bounded by $C t^{-4}e^{-c D_0^2}$ for $D_0\ge1$, by elementary shell summation. The remaining part is $o_{\Pr}(t^{-4})$ for $t\le1$ by the uniform small-band approximation. Sending $D_0$ large proves squared L² error $o_{\Pr}(t^{-4})$ for $t\downarrow0$, and $o_{\Pr}(1)$ on $t$ bounded below (if t tends to infinity use the decaying bounds directly).

When t tends to zero, restrict first to a geodesic ball of radius $D_2\sqrt t$, whose Haar measure is $O(D_2^8 t^4)$. Cauchy gives vanishing L¹ error there for each fixed $D_2$. The complement has mass $O(D_2^{-2})$ for both laws on the event of bounded empirical second moment. Indeed the fundamental coefficient gives the expectation of $1-\operatorname{Re}\operatorname{tr}U/3$, bounded by $\sum_i C |X_i|^2$ by the telescoping product and vanishing linear term. On the compact group this cost dominates squared distance from identity. This proves total variation convergence in probability to the deterministic heat kernel also in the shrinking regime. Averaging the bounded total variation costs no exceptional density ratio.

Thus given the common background the conditional law of $(Y_2,Y_1Y_2^\dagger)$ is close in mean total variation to the deterministic product of Haar and $p_{t_*}$. For any background measurement G of bounded norm in $L^\infty$ the extra pairing with a centred unit-L² reading of the outputs vanishes. To avoid a density ratio on rare events one may clip the reading at H, paying $O(\|G\|_\infty/H)$ in the actual marginal, and apply total variation only to the clipped reading. The same conclusion holds for conditional centring on any retained background subalgebra, by comparison with the conditionally independent product retaining the actual output marginal given that subalgebra. Its total variation loss is at most twice the stated mean loss. The bounded row approximation followed by the temporal shift of §5 now removes this extra pairing for fixed separated stress packets. Retaining other measurements of the detours themselves may of course leave a contribution through those measurements.

This explicitly treats unboundedly many weak, localized, centre-blind deviations between two paths. It includes pairs of different smeared choices at each junction. The proof does not cover a detector that retains every intermediate traversal, or a tube with a growing connected cross-section of individually read plaquettes. Those readings can access the short loops directly and need not be determined by the two aggregate transporters.

## 7. A simultaneous spatial screen for arbitrary contact sets of size $b^{1/10000}$

The fixed-contact argument admits a quantitative extension. The small exponent is chosen for elementary volume bounds. Use the actual Wilson prior, fixed physical period first, with side counts growing faster than every power of b. All sites and positions in the estimates below are in native units. The sets are prescribed before observing the field. No product assumption on their readings is made.

**Claim.** Take up to $C b^{1/10000}$ spatial links on each of a fixed number of time cuts. Let their time separations be larger than $10\lceil b^{1/100}\rceil$ on the circle. Their joint marginal differs in total variation by $o(1)$ from the product of its separate time marginals, uniformly over all their positions. In particular any one-slice stress packet as above has vanishing centred projection on the algebra of any one such set, including arbitrary nonlinear measurements with bounded L² norm. This is not a uniform assertion given additional raw exterior data.

### Quantitative energy normalization

The comparison in (4) has error $O(b^{-1/100}\log b)$ for $\lambda\in[1/2,2]$. Indeed the boundary and tree count errors are $O(L^{-1}\log b)$, the cubic error per site is $O(b^{-1/2} L^3 b^{3/10})$, and the Gaussian ball and exceptional errors have the displayed superior powers in §5. Convexity at $1\pm b^{-1/250}$ gives

$$
            b\,E S/|\Lambda|=12+O(b^{-1/250}).             \tag{7}
$$

There is an alternative way to state the prior-contact hypotheses: only (7), the elementary fixed-site Wilson upper tail from §2, the group action, and a one-link score identity below are needed. No information about spatial mixing of the interacting marginal enters.

### Small boxes and their true boundary law

Write $K\le C b^{1/10000}$ for the total number of queried edges, $D=\lceil b^{1/100}\rceil$, $r=\lceil b^{9/1000}\rceil$. Partition into four-dimensional boxes of side D to 2D with disjoint interiors and common boundary hyperfaces. A translation of the tiling leaves every queried link at least r from all box boundaries, since the union of forbidden fractions costs $O(Kr/D)=o(1)$. Retain only the boxes with a query. None contains two different time cuts. Condition on all links other than their interiors, keeping every boundary-tangent link fixed. Interiors are independent in this conditional law, by the plaquette action. Their boundary data remain correlated.

In each box choose a rooted spanning tree of the boundary edge graph of depth $O(D)$, using a shortest-path tree on that graph. Determine the boundary gauge from that tree alone. Root each interior vertex at the lower first-coordinate wall by the straight path in that coordinate. Gauge transformation at the interior sites is an exact change of variables: each tree variable integrates to one and all remaining interior links retain probability Haar in their new coordinates. For the boundary this is just a fixed change of frame; when boxes share a boundary they may use separate frames for the following conditional computations. The common root paths have length $O(D)$. On the event all plaquettes of the selected boxes have chord at most $(\log b)^2/\sqrt b$, all the transformed links, including boundary links, have chord ≤$C D^2(\log b)^2/\sqrt b$, since a coordinate loop of length $O(D)$ in a box can be filled by $O(D^2)$ elementary interchanges. The event fails with probability smaller than every inverse power of b by the one-plaquette chessboard argument of §2. This assertion is annealed; we do not condition the original law on the plaquette event before gauging.

Denote the scaled logarithms by A, so the links are $e^{A_e/\sqrt b}$, and write $J=b^{.08}$. Call the boundary acceptable if the transformed boundary logs have norm ≤$C D^2(\log b)^2$; this depends only on the boundary. The probability of an unacceptable boundary, or of any true interior outside the chart $\max|A_e|\le J$, is superpolynomially small in b. On an acceptable boundary compare to the Gaussian on the free interior non-tree links with energy

$$
                   \tfrac12\sum_{\square}|d_1 A|^2
$$

and the same boundary values and zero tree links. Terms depending only on the boundary may be included. Its precision is fixed, independent of the boundary. The inverse of the interior curl on its range has operator norm $O(D^3)$ by the same tree-slide estimate as in §5, now for variations vanishing on the boundary. In particular the covariance has operator norm $O(D^6)$. The mean is bounded in Euclidean norm by $C D^3\|d_1 A_{\partial}\|_2\le C D^{13/2}(\log b)^2$, using at most $C D^3$ prescribed boundary links and extending their values by zero on interior links before solving. Both the mean and the maximum Gaussian fluctuations are $o(J)$ with superpolynomial tail.

On the chart the absolute log error from the quadratic action and the nonconstant Haar Jacobian in a box is $O(D^4 b^{-1/2}J^3)=O(b^{-.22})$. Thus the true conditional law restricted and normalized on the chart differs from the analogous Gaussian restriction by $O(b^{-.22})$ in total variation. Going back to the full laws costs also their conditional tail probabilities. The latter have the required smallness **on integration over the actual boundaries**, even without a uniform true conditional tail. Summing over the queried boxes costs $O(K b^{-.22})$ plus superpolynomial errors. This proves an annealed joint comparison with a mixture of conditional Gaussians.

### The harmonic boundary field cannot carry the contacts

Let $m_p$ be the mean of the linear plaquette curl at an interior plaquette p in this Gaussian. Its covariance per colour is the diagonal of the orthogonal projection onto curls of edge variations supported in the interior with zero boundary. This range is unchanged by the tree constraint, since a variation of an interior link can be tree-gauged by a linear site gradient vanishing at the fixed boundary. At distance ≥$r/2$ it has diagonal at least $1/2-Cr^{-2}$. In detail the infinite curl projector is $d_1\Delta^{-1}d_1^\dagger$ on two-forms, with $\Delta$ the ordinary positive lattice Laplacian on one-forms. Replace the inverse on a single test plaquette by

$$
           \frac1{16}\sum_{h=0}^{\lfloor r/4\rfloor-1}
                       (1-\Delta/16)^h .
$$

The resulting curl is in the box subspace. Its squared error relative to the full projection is bounded by the normalized Fourier integral of $(1-\widehat\Delta/16)^{2\lfloor r/4\rfloor}$, which is $O(r^{-2})$ by the quadratic lower bound on $\widehat\Delta$ in the four-dimensional Brillouin zone. The infinite projection diagonal is $1/2$ as in §5. The squared approximation error is an upper bound on the loss of that diagonal since the subspace is contained in the infinite curl range.

At any interior site at distance ≥$r/2+2$ sum over the six plaquettes based there. On the chart $2b S_p=|d_1 A|^2+O(b^{-1/2}J^3)$. The error in comparing its expectation with the Gaussian is $O(b^{-.22}J^2)$ per box calculation plus the superpolynomial tails. For a lower bound one may drop the nonnegative true action on the exceptional part. The actual expected sum of the six $2b S_p$ is $24+O(b^{-1/250})$ by (7) and translation invariance. The Gaussian covariances already contribute at least $24-Cr^{-2}$. Therefore

$$
             E\left[1_{\rm acceptable}|m_p|^2\right]
                    \le C b^{-1/250}.                     \tag{8}
$$

Here the indicator can use that one box only. The discarded Gaussian tail and changes of mass on the acceptable boundary are controlled by the preceding chart bound times $J^2$. This estimate concerns the actual distribution of the boundary, and does not require that all small boundary values produce a small mean at the centre.

### Cotree coordinates, joint total variation and projection

Take a spanning forest of the actual queried graph. Its components have diameter at most K and lie well inside the selected boxes, since $K\ll r$. Each non-tree edge corresponds to a simple rooted cycle of length at most $2K+1$, using just that edge outside the forest. The loop can be filled by at most $C K^2$ plaquettes still at distance $r/2+2$ from a wall. Use the scaled log of each rooted loop, first in the box frame. Its linearization is the sum of the corresponding edge logs, and its error in norm on the chart is $O(b^{-1/2}K^2J^2)$, by multiplication and the logarithm on this shrinking neighborhood. By (8) the expected squared norm of the **joint** vector of linearized means on acceptable boundaries is at most $C K^5 b^{-1/250}=o(1)$. No independence of different means is asserted.

The joint Gaussian covariance in these cycle coordinates has a uniform positive lower bound. Indeed a linear combination of the cycles is an edge current orthogonal to all interior gradients. The curl norm on link variations is bounded above by a numerical constant times their Euclidean norm, and each cycle has its own non-tree edge. In the variational formula for the covariance, take free variations just on these non-tree edges with the indicated coefficients, projecting to the interior tree gauge if necessary. This gives the lower bound even for cycles sharing many other edges. Thus discarding the joint mean has total variation price $O((K^5 b^{-1/250})^{1/2})$ by the elementary Gaussian shift formula. The centered Gaussian covariance is independent of the boundary and block diagonal across the selected boxes.

When returning from box frames to the originally observed graph, average independent Haar gauges at all queried vertices. This is exact in law by gauge invariance at the sites, and the same averaging is used on the approximation. Equivalently take independent Haar tree transports and apply independent common conjugations to the based-cycle data, one per component. The extra conjugations preserve the error estimates. This averaging matters if several components lie in one box.

For clarity, the following smoothing argument upgrades the nonlinear log error to total variation, avoiding any dimension-dependent inverse-function theorem. In the actual marginal after forest gauge fixing, the L¹ norm of one derivative in any *scaled* cotree coordinate is bounded by a constant on a fixed small group chart, with a smooth cutoff to that chart in each coordinate. Changing the non-tree letter does not alter any other forest loop. Its left derivative at the original link is an orthogonal rotation of that direction. The score inequality $E|D\log p|^2\le Cb$ from §5 and the $b^{-1/2}$ scale factor give the desired bound after integration of all other links. The Jacobian and chart cutoff have uniformly bounded derivatives in these units. The cut mass is negligible by the good-box estimate. The Gaussian mixtures, before or after their common conjugations, also have uniformly bounded L¹ derivatives per coordinate by the covariance lower bound. Smooth both distributions by a Euclidean Gaussian of standard deviation $b^{-.01}$ in each of at most $8K$ coordinates. The integrated error at either end is $O(K b^{-.01})$ by telescoping translations one coordinate at a time. For the smoothed laws the nonlinear log change costs at most

$$
       C b^{.01}\sqrt K\, b^{-1/2}K^2J^2=o(1)
$$

by the Gaussian shift formula on the chart, in addition to the earlier joint conditional comparison and tail costs. This proves joint total variation convergence to a product across the selected boxes, with a reference depending on their geometry. It implies the claimed approximation by the product of the actual time marginals by contraction.

Finally apply the clipped translated-reading argument of §5, using any fixed number of time translates separated by $\lfloor a^{-1/4}\rfloor$ steps. Alternatively one can first take a fixed small physical separation and let it go to zero at the end if the needed uniform integrability of the tested one-slice states is available. The row version keeps the order of approximations explicit. This removes arbitrary collections of $O(b^{1/10000})$ raw contacts and all joint functions of them. The estimates here do not cover every power of b. The loss of powers in (8) versus $K^5$ is a real limitation of this direct first-order Gaussian argument.
