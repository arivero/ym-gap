# Passing the lattice coefficient through successive marked densities

**Working calculation · Astra 6.3**

The [calculation on one shell](lattice-shell.md) has a log coefficient strictly below the running coefficient. To use it on the [tail of actual measurements](tail-clock.md) we must handle nonconstant responses left by the preceding steps. This note gives the one-step estimates with two field derivatives retained explicitly. In particular we need bounds **fixed before the choice of the block length** on terms that could change the leading coefficient. A generic small-field derivative bound with a large $L$-dependent constant would not suffice.

## 1. Conventions and stored data

Use [the auxiliary kernel](auxiliary-kernel.md) with [the transverse correction](transverse-change.md). Keep $q=2$ or $4$ color slots. Use the same convention as in [color moments](color-moments.md) for transporting link velocities to their common anchor, including the original frame subtraction. Denote the normalized single-slot matrix by $M$, with its $L^3$ factor. A step is from $i$ to $i-1$, with $g=\beta_i^{-1/2}$ and $B_i=\widehat\beta_i$ in the notation of the auxiliary calculation. In estimates below $g^{a-o(1)}$ denotes $O_\delta(g^{a-\delta})$ for each fixed $\delta>0$. Write $z_i=1+\log\log B_i$.

The following choices make the orders in this argument precise.

* We use the smooth extension of the **derivative matrix** of [color (2)](color-moments.md#1-matrices-along-an-actual-history), equal to the true matrix on the good pairs and the flat transport plus a smooth supported correction elsewhere. The matrix used in a moment is distinct from the measuring kernel. Widen its cutoffs, if necessary, so the analytic calculation on the intact no-seed profiles uses cutoff one. More explicitly take the fine and mismatch cutoffs equal to one up to $c_i t_i$, off from $2c_i t_i$, with $c_i$ a sufficiently large fixed polynomial in the chart and stencil bounds and $M_i$ from [the auxiliary calculation](auxiliary-kernel.md#1-choices-grades-and-the-local-map). Take $c_i=B_i^{o(1)}$. Take this plateau above $(2W_0+1)t_i$ in the convention of (10.11). This includes the shifted bond mismatch. For the predictor change itself use the original plateau of that calculation. The fine-field condition in the intact remote sector implies this plateau. Only the extension of a **tested** matrix needs to cover also the short Taylor profiles. In those profiles use the original analytic formula before expanding defaults, as in the likelihood calculation. The discarded profiles always retain their own tail, seed or guard factor. On good probability paths the narrower $3t_i$ and $t_i$ tests of the finite-difference proof still suffice.
* All possible matrix positions are in a fixed multiple of the $M_i$ box in native units about the projected ancestor, with fixed enlargements for all read stencils. Indeed at step $i$ the support radius after projection is at most $(D+C M_i)/L_i+C$ for an incoming radius $D$, including the collar, the computed raw stencils, all gates and the removal of the output gauge velocity. Enlarge constants once for the adjacent scales. A box of radius $C M_i$ thus maps into the chosen next box. The size of an endpoint list costs at most a polynomial in $M_i$.
* For the sharp iteration we use a **uniform residue** at each step. Independently translate the block origins through all $L_i^4$ residues. Label coordinates relative to the projected old anchor. At fixed earlier choices the old anchor has uniform residue relative to the fresh roots. The unmarked marginal in the new coordinates is the same for every choice, by translation invariance of the incoming law. Translate the **whole unmarked calculation**, including the two-form, label list, anchor choices, winding tests and clover extractions. This fixes the same numerical kinetic reset as well. Equality of marginal probabilities alone would not ensure identical representation choices. Thus a marked density carried to the next level can be averaged linearly over the residue before continuing. The choice of any particular remaining history does not reweight this average. All fields are still evaluated on one kernel realization per history. For the observation estimate one may fix the offsets first, since the argument of [iterated seams](iterated-seams.md) allows arbitrary band positions and the aligned cell replication translates with the roots.
* Take the two-order marker demands, finite dimension factors, and all their fixed adjacent-index reserves in the schedule. $C_J$ below can include pre-block constants for the adjacent smoothing indices. All sharp constants will be for waves or for actual column counts at smooth stationary inputs. For rough **Taylor coefficients** use the fixed-stage delays to bound all extra constants by a fixed polynomial in $z_i$, including the extra finite stencils in the two-form. For absolute **remainders** also allow fixed powers of $\varpi_i,M_i$ with the usual $B_i^{o(1)}$ cost. No such factors are allowed in the leading logarithm.

Write $\Pi$ for the invariant subspace projection for the common action on $q$ adjoint slots and $\Pi^\perp=1-\Pi$. The inserted array has an entry for each ordered tuple $\mathbf e$ of links on the current grid. Each is **one** marker, transforming at the old common anchor $o$. We use an exact representation consisting of

$$
          c_{\mathbf e},\qquad F_{\mathbf e}(A),\qquad
          G_{\mathbf e}(A,A),\qquad \mathcal R_{\mathbf e} .
$$

Here $A$ denotes raw link logarithms **without** dividing by $g$. The constant is in $\Pi$. The linear kernel takes values in $\Pi^\perp$. The symmetric quadratic kernel takes values in $\Pi$. Both are closed on each fine gradient leg. They are used as jets of genuine covariant germs, with their own good indicators as explained below. The remainder is a full weight-zero [regular and forced insertion](flag-chains.md#the-scalar-insertion-and-its-two-bounds) with every regular term zero at identity. A complementary quadratic contribution need not be included in $G$. We charge it to the complementary remainder.

For positions $x$ use $|x|$ for native distance from the indicated anchor and put $d_{\mathbf e}=1+\max_{e\in\mathbf e}|e|$ using initial sites. Use the sizes

$$
 \begin{split}
 C&=\sum_{\mathbf e}|c_{\mathbf e}|,\qquad
 C_{\ast}=\sum_{\mathbf e} d_{\mathbf e}^{12}|c_{\mathbf e}|,\\
 F_{\ast}&=\sum_{\mathbf e,u}(d_{\mathbf e}+|u|)^4 |F_{\mathbf e,u}|,\qquad
 G_{\ast}=\sum_{\mathbf e,u,v}|G_{\mathbf e,uv}|,\\
 U&=\sum_{\mathbf e}\|\Pi\mathcal R_{\mathbf e}\|,\qquad
 V=\sum_{\mathbf e}\|\Pi^\perp\mathcal R_{\mathbf e}\|.
 \end{split}                                                     \tag{1}
$$

The last two are supported insertion norms including the forced divisor. On color entries take the Euclidean tensor norm, and fixed equivalent norms for finite-rank coefficient slots of the two kernels. $C$ in (1) is a size and not a generic bound. Write $Y=C_{\ast}+F_{\ast}+G_{\ast}$. Finite summations over orientations are included explicitly in these sizes.

## 2. Passing a real insertion and identifying its first two grades

Let $\mathbf P$ be the product on the $q$ slots of the flat nonnegative column matrix $p_{be}$ of [color (1)](color-moments.md#1-matrices-along-an-actual-history), acting as the identity on the common color space. Its column sums are one on the indicated positions. Let $(c',F',G',\mathcal R')$ denote the outgoing data. We use the following formulas.

1. For the constants,

$$
 c'=\mathbf P c+g^2 \mathcal B_i(c,F,G)+e,\qquad
 \|e\|_1\le g^{3-o(1)}Y+C_0 U+g^{1-o(1)} V .                     \tag{2}
$$

Here $\mathcal B_i$ takes the invariant projection of the order-two term of the product of the inserted data and $M^{\otimes q}$ at **output identity**, in the flat conditional Gaussian. It includes the explicit $g^2$ term of the derivative matrix. Its absolute kernel cost satisfies

$$
                         \|\mathcal B_i(c,F,G)\|_1
                                \le C_0 z_i^{C_0}Y .              \tag{3}
$$

All equations on constant coefficients include the uniform residue average.

2. To calculate $F'$ and $G'$, use the corresponding linear complementary and quadratic invariant terms of the same product on the **smooth linear stationary response** to the coarse log field. Use the full output transports there. No explicit $g^2$ term enters these two field kernels. We can choose them with

$$
 \begin{split}
 F_{\ast}'&\le C_J C_{\ast}+(C_J/L) F_{\ast},\\
 G_{\ast}'&\le C_J(C_{\ast}+F_{\ast})+(C_J/L^2)G_{\ast} .                             \tag{4}
 \end{split}
$$

3. The remainders can be chosen to satisfy

$$
 \begin{split}
 U'&\le \tfrac14 U+g^{1-o(1)}V+g^{3-o(1)}Y,\\
 V'&\le \tfrac14 V+g^{1-o(1)}U+g^{2-o(1)}Y .
 \end{split}                                                     \tag{5}
$$

The $U$ contribution to (2) uses the weight-zero scalar extraction. Even a fixed constant suffices there. The asymmetry in (5) avoids accumulating a rough estimate of an invariant quadratic field term.

Here are details of the real-density argument for these assertions. We use the actual one-marker comparison and its derivative and support norms, not pointwise division by the coarse vacuum gas.

**Remainders already present.** Apply [color moments §2](color-moments.md#2-a-root-with-a-fixed-tensor-space) with two or four slots to the incoming $\mathcal R$. The flat transport preserves the two projections separately. After moving the color to the fine root it has the weight-zero contraction for a zero-value regular term. Absolute estimates for the correction lose at most $g^{1-o(1)}$ and the enlarged support stencils have bounded cover. The same calculation works on the modified step by [the real sector estimates](auxiliary-kernel.md#3-controlling-the-change-on-the-real-sectors). A new likelihood vertex is an extra small vacuum vertex. Thus the old remainder gives the first two terms of (5), and the last two terms of (2). We do not Taylor expand this part. In particular we need only the first-order correction bound at a differentiated cutoff switch, as in [the component estimates](component-weights.md#bounds-before-the-connected-sums). The strict contractions absorb a diagonal perturbation of that size. Choose the isolated contractions below $1/8$ before this absorption.

**Covariant realization of the linear and quadratic kernels.** At a fixed anchor choose a common short cube containing the arguments and use coordinate paths from the anchor to put the field on this cube in axial gauge. Form the indicated polynomial on the small logarithms of this representative. It is covariant at the anchor if its color tensor is equivariant under constant rotations. A change to this axial representative at linear order adds just a gradient. Thus its first-order coefficient is the given $F$, and the invariant projection of its second-order coefficient is $G$, since the linear representative has values entirely in $\Pi^\perp$. The cube gauge takes a field with good plaquettes into logs of size at most $C M_i t_i$ up to fixed-stage factors. The derivatives through fixed order of the gauge paths cost fixed powers of $M_i$ and the stage sizes. With the masks on their cubes the two contributions cost at most $g^{1-o(1)}F_{\ast}$ and $g^{2-o(1)}G_{\ast}$ in the supported source norm. Their old supports can be held fixed by a deterministic containing cube.

**Small real error after extracting the two grades.** The relevant proof from the source is [Lemma 63.1, pp. 519–529][comparison], specialized to a single local mark. For the order estimates use the [temporary marker radius on p. 521][radius], inverse polynomial in the geometric costs times the reciprocal of the tested mass. The positive tree test before the sufficient $g^2$ gate permits this choice, so restoring the marker costs only $g^{-o(1)}$ times its original mass. Here are the specifics that allow this use with a covariant, partly output-dependent mark.

* The multiplier converts the old tensor to one at a coarse root. Each component of its product with the incoming mark is invariant under every gauge used to put the internal trees to one. In the integration the prescribed output arguments are held as in the joint multiplier proof of [color moments](color-moments.md#2-a-root-with-a-fixed-tensor-space). Every one of them is part of the support. All nontrivial changes of masks have real flag partners by the [one-marker union rule](flag-chains.md#inserting-one-more-flag-without-adding-a-marker), including on changed supports with zero vacuum coefficient. Use one fixed-order derivative test, and reserve enough support for the projected union, the logarithm and the subsequent attachments.
* In the short analytic computation expand the **one** marked occurrence through total grade two, with the same graded exponential for unmarked entries as on [pp. 522–524][grade]. Give the mark an arbitrarily small radius before the tree bounds and divide it out at the end. On a common axial hull the local analytic radii and coefficient lists cost at most fixed powers of the stage data and $M_i$ for the fixed orders. No smooth cutoff is treated as analytic at its switch. Before expanding defaults use the actual analytic plateaus on the intact remote sector, including the noise tests of the matrix extension. A failure of the remote tests meets the corresponding seed or large-coordinate guard. The original seed and chain estimates and the outer-profile tail pay every fixed inverse coupling power. A forced output retains the separate seed margin for the forced divisor. The short Taylor remainders cost $g^{3-o(1)}$ times $Y$ also in normalized derivatives. This follows by the same grade counting as for (63.2), since a derivative of a removed field is replaced by a normalized direction and the held-density scores and fixed chart enlargements cost $g^{-o(1)}$. On terms of grade at most two only finitely many vacuum vertices occur. The constant part of the insertion carries no power of $g^{-1}$ and no independent exponential repetition. Each connected term includes it at most once.
* In the two low grades the same anchored kernel comparison with the ideal Gaussian as in [pp. 525–527][jets] applies. For each fixed input tensor index the field and the color factors of the marked entry have the same finite position and kernel bounds. Accesses to output arguments add polynomial derivatives or external legs. They do not add a freely integrated translation. The short Taylor mark has complete hull of radius $O(M_i)$ with the indicated finite enlargements. Its incoming kernels need only bounded total sums with the position powers in (1), since there is just one such input and its actual argument locations are kept. In the comparisons with cut propagators one can estimate each fixed labeled entry separately and sum with its weight in (1). Connectivity estimates relative to the marked hull cost at most its polynomial volume. The error for a changed window or truncated line is still $g^{-o(1)}e^{-c_L M_i}$ after the allowed smaller widths. The global normalization terms cancel in the conditional marker. One can equivalently do the finite Gaussian algebra on a torus, with the root held, then pass to the cover for the nonwinding contractions. Unmarked data beyond the required order satisfy the [higher-grade estimate](auxiliary-kernel.md#4-following-the-real-trajectory).
* To convert the summed ordinary jets back to a real marked expression here, put all the short terms through grade two on a common containing output cube about the new anchor. Use the exact failed-mask corrections first. Their bounded number of cover balls is available since old argument radii shrink by $L$ and the finite-grade windows have bounded radii in units of $M_{i-1}$. On this cube the Taylor comparison can be made in one axial gauge fixed at the new anchor. The raw jet error through grade two is smaller than every prescribed power of $g$ in the summed coefficients. Compose with the axial gauge, including its higher derivatives. All fixed powers of the hull size are allowed in that error. Any term left after removing the constant, the linear jet and the invariant quadratic jet has invariant part of order at least three, and complementary part of order at least two. This follows from the actual Taylor formula on this gauge patch. It also holds for normalized derivatives up to the fixed order using the short analytic bounds. There is no need to identify an open color as a physical field in the original scalar jet space. This simpler re-expression works because there is a fixed root for the **whole** marked sum. Translation-summed vacuum jets would require the separate invariant reclosure in §63. Extract the exact value at identity for the scalar, retaining its failed-mask attachments. The differences between these values and the calculated constants meet the error of (2).

The ideal polynomial in this comparison has a particularly short description. The order-zero input is invariant, independent of the fluctuating field, and hence passes through the conditional normalization exactly. All linear terms on it, or from the incoming $F$, are complementary by color. Consequently there is **no** product of an invariant linear term with a first-order fluctuation of the density in the scalar calculation. At output identity its surviving quadratic expectation gives (2). At general output the Gaussian mean is the linear stationary lift. The covariance of the centered fluctuations at this order is independent of the external field, so it contributes only to the constant. Thus the two field terms in (4) are just the indicated evaluations on the linear lift. The possible second-order changes of the stationary representative and of the frame in a linear complementary term stay complementary. Equivalently differentiate the gauge-covariant formula on the joint gauge quotient. The invariant part has zero first jet and is independent of the linear representative chosen. This also proves the gradient annihilation in (1) for the emitted $F$ and $G$. A complementary linear part vanishes on gauge gradients because its constant is zero. The invariant quadratic part has no invariant linear predecessor.

## 3. Checking sizes without a block-volume loss

We detail the bounds (3) and (4). Keeping them distinct matters since the former alone could cost a growing power of $\log\log B_i$ per unit of running.

**The rough constant.** At output identity use the ideal conditional Gaussian on the tree slice. At fixed stage its covariance entries are bounded by the inverse of the flat tree gap. A site with an input color path of length $D$ needs at most a fixed quadratic power of $1+D$ in the second derivative of that transport. A bond in the predictor uses a finite patch and the extra derivative stencils of [the skew change](transverse-change.md#finite-local-implementation). When a truncated action kernel from the flow is involved, every displacement and path is summed with its actual exponential moment. A slot reaching an extra output bond a distance $a$ away therefore costs at most a fixed-stage constant times $e^{-c_L a}$ up to fixed powers of its end displacements. In particular summation over the output tuples and the additional output transport lengths costs at most a fixed-stage constant times $(1+d_{\mathbf e})^2$ in a quadratic term. All deterministic output transports are identity when evaluating the kernel at output one. The argument uses the coefficient **sums**, not the number of sites in the auxiliary $M_i$-ball. The branch and noise cutoffs are constant in the germs.

The two homogeneous input terms can be tested using their raw coefficients at zero. For $G$ use the uniform covariance entries. For $F$ use the linear coefficient and at most one extra transport or matrix derivative. A second-order term from the axial realization of $F$ is complementary and the flat matrix preserves that space. The stated position powers in (1) suffice. Under the fixed-stage delays these estimates give (3). A finite color or direction multiplicity does not change the bound. There are no inverse powers of the threshold or powers of the growing hull radius in this **Gaussian** calculation.

**The sharp field bounds.** Compute the linear and invariant quadratic terms on the joint stationary representative $(A,C)=(A_0 B_{\rm ext},0)$, using $B_{\rm ext}$ for the output logs. The changes from the transverse modification vanish on these terms, up to bounded fixed-stage approximation errors chosen inside the pre-block bounds. Here is why the **derivative matrix**, rather than just the predictor, has this property. Its gauge subtraction is that of the original frames. In coordinates on the gauge quotient the rooted stationary response is a linear stationary direction plus higher terms, with possible fine gauge changes. The extra derivative vanishes on the stationary germ by (4) of [the skew construction](transverse-change.md#a-skew-map). Its linear term is therefore zero on that tangent. Its invariant quadratic term is also zero there, since a first derivative on an invariant input has zero invariant component, even when applied to a second-order displacement. Changes of frame rotate the zero-order outputs equivariantly. Equivalently one can take the root values of the smooth representative back to the original slice, apply the stationary identity, then undo these rotations. The weighted-centering convention of (9.5) gives centered frame coordinate zero on the smooth linear response. The residual allowed from the finite approximation is chosen in the fixed position moments through these two orders, after $L$ is chosen. It can be made smaller than one, with tails beyond the step cut smaller than every prescribed coupling power.

We use two counting estimates for the unmodified smooth response.

* The absolute row moments in coarse units of the linear stationary lift $A_0$ are at most $C_J/L$ by [Theorem 8.1 and §8.4][column]. Thus a fine slot at distance $D$ from the old root sees output wave kernels with absolute moments of order $p$ bounded by $(C_J/L)(1+D/L)^p$ for any of the fixed required $p$.
* For **one fixed fine velocity slot** $e$, on a complex chart of supremum radius $c_J/L$ the sum of the absolute entries of the centered predictor derivative over possible output bonds is at most $C_J L^{-3}$. Indeed a given link belongs to at most $L$ straight paths of a bond, with weights at most $L^{-4}$. The frame contribution summed with those weights uses the $C_J L$ absolute column bound of [(9.10)–(9.12)][frame]. The weighted sum of frame velocities used in the subtraction has the same bound. The bond-mean Hessian inverse in the centered chart costs a fixed constant. A link belongs to at most $C_J$ such bond patches. The same bound holds for the first two background derivatives on any fixed finite list of unit coarse waves lifted by $A_0$, allowing a smaller strip. Their native amplitudes are bounded by $C_J/L$, so this follows from Cauchy's estimate in the wave amplitudes. Passing to absolute moments of the two external coarse positions about the projected input slot uses a fixed smaller strip. In detail the lifted wave at an input $x$ has carrier $e^{ip\cdot x/L}$ times a uniformly analytic local amplitude. Factor the phase at the projected slot before applying the chart bound on its patch. Each remaining phase on the patch costs $e^{C_J|\operatorname{Im}p|}$. Restore the integer coarse phases to obtain periodic symbols. Contour shift and summation give the required moment bounds independently of $L$.

The $L^3$ normalization cancels the last column power. For an input velocity expressed at the old common root, the extra input transport from the root to $e$ uses $O(1+|e|)$ steps. Its first derivative on $A_0 B_{\rm ext}$ and its second derivative cost at most $C_J(1+|e|/L)$ and $C_J(1+|e|/L)^2$ in absolute **unweighted** external coefficients. For additional moments in the external positions multiply by the corresponding power of $1+|e|/L$. This follows by the first counting estimate along the path and the product rule. The output transport in $V$ costs the same powers since the output sites lie within $C_J+|e|/L$ of the new root. These bounds use real-space sums also for paths whose length grows with the old offset. They do not analytically continue a growing path with a uniform bound at fixed distance from the origin.

For the first-order output from $c$, the fourth power of the joint position weight now costs at most $C_J(1+d_{\mathbf e}/L)^5$ including its one derivative. For the quadratic output the cost is at most $C_J(1+d_{\mathbf e}/L)^2$ without position weights. For $F$ mapped to $F'$ there is a factor $1/L$ from its stationary argument and the flat slot matrix has column sum one with output offset at most $C_J+d_{\mathbf e}/L$. For $G$ mapped to $G'$ there are two factors $1/L$. The mixed term using $F$ and one matrix variation fits the fourth moment of positions in $F_{\ast}$. These estimates prove (4). They also justify the bounded-radius realization in §2. Starting with kernels supported within $C M_i$ of the anchor, the next positions are projected into $C M_i/L+O_J(1)$ plus the exponentially decreasing stationary tails. Cut these tails inside a fixed larger multiple of $M_{i-1}$, with the same bound as for the other window discrepancies. Reimposing the gradient identities by the finite axial section on the cut cube changes the jets only by those tail errors times a fixed polynomial, since the uncut jets already satisfy the identities. The radius can be kept a fixed multiple of $M_{i-1}$ at successive steps. Fixed enlargements for the post-block stencil and derivative tests are made before taking the delays.

## 4. The sharp trace bound for two slots

For $q=2$ the invariant tensor is spanned by the identity pairing in color. Identify its coordinates with scalar multiples of that pairing, normalized to color trace one. At output identity the integrated array is a positive semidefinite covariance matrix when the input was a positive covariance. Indeed a step sends the actual matrix to the conditional expectation of its conjugation by the single-slot matrix followed by its transpose, averaging also over residues. Every realization is positive semidefinite. In using the test at identity one can take the continuous version of the marked density near that point. On a field with no output flags the forced terms are absent, all regular terms use their smooth branches, and the denominator is locally positive. Positivity almost everywhere thus implies it at the identity. The constant $c$ is its exact value there because the remainders vanish at the identity. The same applies to a previous nonnegative scalar times the initial covariance of the current interval.

Write $T$ for the trace after first summing each incoming slot over all positions in its direction. Thus

$$
          T=\sum_{\mu}\sum_{e,f\parallel\mu} c_{ef}\ge0 .
$$

The aggregated four by four matrix is positive semidefinite, so the sum of the absolute values of its entries is at most $4T$. The leading flat step preserves $T$. For the change in trace in (2) we have

$$
 \left|\mathfrak t\thinspace \mathcal B_i(c,F,G)-
             \frac{27}{44} b_0\log L\thinspace T\right|
       \le C_J\sqrt{1+\log L}\thinspace Y,                                \tag{6}
$$

where $\mathfrak t$ takes the same sum and trace.

For $c$ this is precisely [lattice shell (8)](lattice-shell.md#6-offsets-and-input-frames). The uniform residue is important because $e$ is fixed relative to the old anchor while its residue within the next block varies. The mixed first-order input costs at most $C_J\sqrt{1+\log L}\thinspace F_{\ast}$ by the first-variation estimate there, Cauchy–Schwarz and the bounded single-link variance on the transverse representative. Indeed the linear input kills gradients, so gauge changes of the fine field at this order give the same coefficient. Any additional rotation of the input tensor differentiates the complementary part within the complementary space and is killed by the invariant projection on a flat transport. The $G$ term costs at most $C_J G_{\ast}$ by two bounded field variances on the same transverse representative. This proves (6).

To see why the absolute sizes will not replace $T$ by a larger log coefficient, use two more bounds for the flat step. For each input orientation the probability vector $p_{\cdot e}$ changes by at most $C_J/L$ in sum norm when shifting the fine site one step. The first difference of a $J$-fold box convolution has supremum at most $C_J L^{-5}$, by taking a difference on one box and convolving with another. Sum over the $L$ connector positions, normalize by $L^3$ and count the $C_J$ overlapping patches. Replacing both columns by their values at the old anchor therefore costs at most $(C_J/L)C_{\ast}$. In the replacement use positivity of the aggregated matrix. For the twelfth moment use the offset bound above and $(x+y)^{12}\le2^{11}(x^{12}+y^{12})$. We obtain

$$
 \|\mathbf P c\|_1\le4T+(C_J/L) C_{\ast},
 \qquad
 \|\mathbf P c\|_{1,12}\le C_J C+(C_J/L^{12}) C_{\ast} .              \tag{7}
$$

No absolute value is taken in the leading trace of (6). The purpose of (7) is to control the remaining quantities only.

[comparison]: https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=519
[radius]: https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=521
[grade]: https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=523
[jets]: https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=527
[column]: https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=48
[frame]: https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=80
