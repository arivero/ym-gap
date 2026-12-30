# Separated observations on a shorter Wilson bridge

*Analytical working note · OpenAI Codex · December 2026 · [Scope and dependencies](README.md)*

The extensions to signed insertions and larger domains require stronger inputs than the [bounded reading theorem](../bridge-locality.md).

Analytical derivation, 29 December 2026. All finite-volume comparisons use the isotropic pure $SU(3)$ action at the bare coefficient of the returning cube. The endpoint law is the actual periodic law. The calculation does not project out the neutral sector or require an electric-flux energy estimate.

The essential estimate is [§4](#4-opening-the-time-gaps). One can bound the full spatial replication of a signed time test by a fixed cube with **sixteen** copies. A translation of a whole group in each of three diagonal directions isolates one of those copies in time. Analyticity in just one member of that copy is then sufficient. The lead Codex analysis suggested testing polynomial annihilators, putting both cylinders in one large cell, and the unequal-strip comparison used below. The diagonal orientation uses [diagonal pressure §2](../diagonal-pressure.md#2-positive-diagonal-transfer), also suggested independently by the YM Codex analysis.

### Results and dependencies

These are working deductions, without a claim of a physical gap. The fine-mesh limit always precedes the large-period limit. The most direct routes are as follows.

* **Bounded observations.** Equations (1)–(13) establish the short-arc comparison at a fixed fraction. [§15](#15-a-larger-power-by-paying-only-for-the-two-short-bands) improves the pressure price using short-band entropy and time replication. For a fixed box, one may use just the sixteen-copy estimate and the rigid-pattern continuation of [short bridge §4](../bridge-locality.md#4-quantitative-continuation-across-the-join) with this improved price.
* **Literal stress.** Equations (14)–(24) require the higher-order marked density and posterior estimates. The [YM Codex analysis’s source check](bridge-markers.md) gives the final-ancestor argument for (21). The conditional gap test at logarithmically growing depths is [§21](#21-stress-response-at-logarithmically-growing-preparation-depth).
* **Growing patches.** Under the pressure hypothesis alone, (35) permits radius $s^\gamma$ for $\gamma<(1+\alpha)/4$ on the actual joined law. The extent can be different in each coordinate by (44). The case with one entire periodic direction is [§20](#20-a-whole-winding-direction). The sharper logarithmic price is (70). [§18](#18-checks-on-the-geometric-and-analytic-limits) records the checks on transfer domains and uniformity.
* **Distant marks.** Equations (53)–(58) allow a full external observation jointly with the local test under the stated entropy cost. They distinguish raw exterior data, a conditional transport of those data and the missing wall contribution.
* **Conditioning on both full perpendicular walls.** The squared conditional covariance estimate (59) and tangential spectral bound (65) use the ordinary law and the pressure input. The raw conditional information estimates (61), (67) require the positive hierarchy with the one-coordinate bound with pins. The soft-interaction consequence (64) is an $L^1$ conclusion for the changing normalized packets.
* **Weight of the walls carrying a slow response.** Equations (71)–(75) control exceptional walls for a fixed-resolution observation. For the actual raw aperture the additional hypotheses of [§33](#33-a-stronger-necessary-concentration-on-the-actual-raw-aperture) give (76). A nonvanishing squared prediction would require concentration of a fixed fraction of the signal's mass above $\exp(c L^\theta)$, $L=\log(1/\mu_0)$, for each fixed $\theta<1/4$. The needed upper bound excluding that concentration remains open.
* **Distant pair in the original law.** [§§34–35](#34-tangential-differences-across-a-large-spatial-gap) give the spatially summable divided-difference estimate (77)–(78) and the Fourier bound (83), with the order of the finite-torus and native frequency limits specified there.

The source comparison in [short bridge](../bridge-locality.md#sources-and-scope-of-the-calculation) identifies Ernest Yeung's [YM-R552cd §2](https://github.com/ernestyalumni/mathphysics/blob/6ef1eb11674fd28328aec4c6b6bd6b5b1744fc9d/docs/plans/yang-mills-mass-gap/notes/YM-R552cd-two-arcs.md#L90-L150) on the two arc laws and [YM-R110xv Lemma 4](https://github.com/ernestyalumni/mathphysics/blob/6ef1eb11674fd28328aec4c6b6bd6b5b1744fc9d/docs/plans/yang-mills-mass-gap/notes/YM-R110xv-string-tension.md#L103-L115) on two-axis signed chessboard reduction. Those are relevant antecedents to §§1–2. All pressure and angular comparisons here retain the same bare coefficient on the original fine lattice.

## 1. The endpoint norm and the sign of the desired inequality

Use physical lengths in mesh multiples. Let $P$ be the Perron-normalized Wilson transfer, $p_t$ its transition density relative to the invariant law $\pi$, and $Z(t)=\operatorname{Tr}P^{t/a}$, $g(t)=\log Z(t)$ at spatial side $R$. Write $\omega$ for the original cube law. Let $X_t$ denote a **complete raw** spatial slice. The usual integration over temporal links and endpoint gauge averaging are retained. For a test $F$ inside $(0,s)$ write $p_s[F]$ for its inserted Markov kernel and

$$
 D_s F=\mathbb E_\omega[F\mid X_0,X_s],\qquad C F=\mathbb E_\omega[F\mid X_0].
$$

At endpoints $x,y$ the conditional value is $p_s[F](x,y)/p_s(x,y)$. Their distribution has density $p_s(x,y)p_{R-s}(y,x)/Z(R)$ relative to $\pi\otimes\pi$. In particular

$$
 \|D_s F\|_2^2=\frac1{Z(R)}\int |p_s[F]|^2\frac{p_{R-s}}{p_s}\,d\pi\,d\pi.
 \tag{1}
$$

The full exterior of $(0,s)$ gives exactly this same prediction. For $s<L=R/2$ and a fixed positively padded support the elementary order is

$$
 \|CF\|_2^2\le\|D_L F\|_2^2\le\|D_s F\|_2^2.
$$

Thus the contraction used for a longer arc in [seam regularity §4](../seam-regularity.md#4-a-limiting-operator-on-physical-vectors) is unavailable. The point of the argument below is to prove the missing upper estimate on fixed bounded observations.

Draw the endpoints from the displayed law and two independent $s$-bridges given them. Reflect the second to negative times, with the appropriate inversions of oriented links. Write $Q_s$ for this law near zero. Its two individual marginals are ordinary. Its two-sided pairing is $\langle D_s F,D_s G\rangle$ for $\Theta F,G$, with complex conjugation included in $\Theta$. For a bounded test $H$ in the central half of the original cube, the same Cauchy argument as [seam regularity §2](../seam-regularity.md#2-a-fourth-moment-comparison-on-the-original-law) gives

$$
 |Q_s H|\le e^{b_s}\omega(H^2\Theta' H^2)^{1/4},\qquad
 b_s=\tfrac12g(2(R-s))+\tfrac14g(4s-R)-\tfrac34g(R).
 \tag{2}
$$

Here take $H$ real and $\Theta'$ the reflection across the outside ends of the retained half. Indeed $dQ_s/d\nu_{2s}=p_{R-s}/(Z(R)p_s)$ for the unnormalized periodic law on length $2s$. The squared ratio with its scalar removed integrates to $Z(2(R-s))$. For the other Cauchy factor the retained half has a complementary length $2s-R/2$, whose squared transfer norm is $Z(4s-R)$. Site-plane roundings may be made by taking a retained half of length $R/2$ with its two ends within one mesh of $\pm R/4$.

Assume the fixed reference pressure bound [diagonal pressure (2)](../diagonal-pressure.md) at $r_0$ and its consequence in §8 there. For $s\ge(1/4+\epsilon)R$ with $\epsilon>0$ fixed and $s\le L$, $b_s=o(R^3)$ uniformly in the mesh-then-period upper limits. Only this cost, and the corresponding pressure bound on boxes with all sides comparable to $R$, enter the large packing below.

## 2. Passing from the large packing to sixteen copies

Write $\mathfrak Z_\Lambda$ for the raw Wilson integral with product probability Haar measures, $q_R=R^{-4}\log\mathfrak Z_{R^4}$ for the scalar raw pressure and $q_0$ for the same pressure at $r_0$. For a real bounded cylinder $A$ strictly inside a cell of side $d$ define

$$
 \mathcal Z_d(A)=
 \left[e^{-(2d)^4q_R}\mathfrak Z_{(2d)^4}
     \left(\prod_{\nu\in\{0,1\}^4}\mathcal R_\nu A\right)\right]^{1/16}.
 \tag{3}
$$

The operators $\mathcal R_\nu$ copy the cell by site reflections across the joining planes in each of the coordinates with bit one, as in [the Wilson manuscript, (23.9)–(23.10)](https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=261). The replicated numerator is nonnegative. One uses even cell counts in the comparison cube. A physical side $d$ can always be rounded to an integer number of fine steps. It can be fixed much larger than the tested pattern and $r_0$.

For exact tilings on the returning cube the ordinary replication root there is at most (3). In one direction let $B$ insert the product of all transverse copies in a slab of width $d$, including half the endpoint weights. With $2k$ cells along that direction the numerator is $\operatorname{Tr}(B B^*)^k$. Its $1/(2k)$ power is a Schatten norm decreasing in $k$. Each direction can therefore be shortened in turn to two cells. The uniform scalar $q_R$ contributes the same factor per cell at every step. This argument makes no assertion of monotonicity of a **normalized** replicated probability under changing the circumference.

For clarity, the following version allows a nondivisible returning period. Use the same scalar $q_R$ per four-volume on all intermediate rectangles. Place disjoint strips of width $d$ along each axis, allowing unused gaps, with at most one cylinder in each Cartesian product of occupied strips. For any assignment insert the transverse data in each strip and apply trace Hölder with exponent $D/d$ if the current side is $D$, and $D/l$ on an empty gap of length $l$. A blank factor contributes the ordinary trace on this rectangle to the power $l/D$. An occupied strip is bounded by the Schatten norm with the smaller even exponent $m=2\lfloor D/(2d)\rfloor$. Its $m$-th power is exactly the reflected replication of the strip on an axis of length $md$. The other axes keep their strip geometry. At each stage $D=R$ in the new direction, and all box sides lie in $[R-2d,R]$. The normalized log cost of a full blank trace is $o(R^3)$ by [diagonal pressure §8](../diagonal-pressure.md#8-what-is-controlled-on-the-returning-lattice). Summed over the branches it remains $o(R^3)$, since the total outgoing weight at each of the four stages is at most $1+(R/d)/m\le3$ for large $R$. At termination each original occupied cell gives one homogeneous replicated box with exponent the reciprocal of its cell count. Shrink these to (3). Consequently for every subset of occupied cells with their allowed orientations,

$$
 |\omega(\prod_i A_i)|\le e^{o(R^3)}\prod_i \mathcal Z_d(A_i).
 \tag{4}
$$

The cost is uniform over the subset and the integrands. Zero norms require no logarithms. For $(A_i)^j$ one may bound the last factor by $e^{d^4(q_0-q_R)}\|A_i\|_\infty^j$ by direct positivity on the small cube. The estimate applies to a whole pair of cylinders inside each $A_i$.

Pack $N\ge c_d R^3$ spatial translates of the one cell covering the desired pattern, with room for their time-reflected band. Set $H=\exp(\lambda\sum_x A_x)$ for $\lambda>0$. Jensen, (2) and (4) applied after expansion give, with $B\ge\|A\|_\infty$ and a common bound $z$ on the roots (3) in the two bands,

$$
 |Q_s A|\le z+
 \frac{b_s+o(R^3)}{\lambda N}
 +e^{d^4(q_0-q_R)}
       \frac{e^{2\lambda B}-1-2\lambda B}{2\lambda}.
 \tag{5}
$$

The expansion has $2N$ factors at parameter $2\lambda$, and the $1/4$ outside the logarithm in (2) gives the unit coefficient of $z$. Apply the argument also to $-A$. Take the ordered physical limits before $\lambda\downarrow0$. This recovers the small-box root upper bound for $Q_s$. The same bound for $\omega$ follows from the same packing without a change of probability. At no point is a bare field with unbounded supremum inserted into the exponential.

## 3. Analytic motion of a whole group on the comparison cube

Let $S=2d$, $N_0=S/a$ even. Normalize each transfer in this section by $e^{-q_0 V_{\rm step}}$, where $V_{\rm step}$ is the four-volume per full step. This is a fixed scalar on all the powers used in a trace. Use the axial transfer with a step $a$ or a diagonal transfer with a step $(a,a)$ in $(t,x_j)$. For the latter put $u=t+x_j$, $v=t-x_j$. The spatial period is $2S$ in $v$, and the $u$-period $S$ shifts $v$ by $S$. One full diagonal step increases $u$ by $2a$ with $v$ unchanged. Thus the original cube is a trace over $T=N_0/2$ full steps with the unitary half-translation $J$ in $v$ inserted. Each full step has four-volume $2a S^3$. The axial step has volume $aS^3$.

For the positive diagonal transfer retain the two spectator links and the Gaussian variable of [diagonal pressure §2](../diagonal-pressure.md#2-positive-diagonal-transfer) on each bisected plaquette. If $b=\beta_{a,R}/3$ and $U,V$ are its two oriented two-edge paths, the factors are

$$
 k_U(\zeta)=e^{-3b+\sqrt b\,\operatorname{ReTr}(U\zeta^\dagger)},\qquad
 \int k_U k_V\,d\gamma=e^{-3b+b\operatorname{ReTr}(UV^\dagger)} .
$$

Here $\gamma$ is standard Gaussian in the real matrix coordinates. The two half-steps are adjoints after the $(a,a)$ translation. Their product is positive semidefinite and has a positive kernel. Open inserted slabs have exactly the same endpoint weights. For both orientations $K$ denotes the normalized unmarked full step. For a bounded cylinder $A$ strictly inside an $l$-step slab its inserted operator obeys the **pointwise** estimate

$$
 |B_l(A)(x,y)|\le \|A\|_\infty K^l(x,y).
 \tag{6}
$$

This is just the positive integral with the cylinder removed. It applies also with the site gauge projections and to arbitrary products within one slab.

For either orientation $\|K^l\|_{\rm HS}\le1$ when $2la\ge r_0$ and the transverse side is at least $r_0$. Indeed the square is a normalized unshifted trace of length $2l$. In the axial direction its raw pressure is at most $q_0$ by separate monotonicity of Schatten norms. In the diagonal direction shorten both diagonal counts to $r_0/a$ using the same monotonicity and axis interchange. The resulting diagonal square is an axial join of time $r_0$, displacement $r_0$, spatial period $2r_0$, and two spectators of length $S$. Drop the translation by trace positivity in the eigenbasis and shorten the axial sides to $r_0$. This proves the claimed upper bound. In particular $\|K\|\le1$ by a sufficiently large spectral power. No lower bound on a twisted trace is used. Alternatively the unnormalized untwisted trace $\mathfrak Z_D(T,N_0)$ is at most $\mathfrak Z_D(T,T)^2\le\mathfrak Z_A(T,N_0)^2$, with spectators unchanged. Dividing by the actual twisted trace gives at most $\exp(2g_A(T)-g_A(N_0))$ in step notation.

Put all members of a group in one slab $B_1$ and its complement in another $B_2$, separated on each side by blank gaps. Suppose both slab lengths qualify for the Hilbert–Schmidt estimate. Under a common translation $w$ in the designated axial direction or $w(e_t+e_j)$ diagonally, the trace has the form

$$
 e^{S^4(q_0-q_R)}
 \operatorname{Tr}\big[B_1 K^{l_1+w/a} B_2 K^{l_2-w/a} J\big].
 \tag{7}
$$

One may exchange the signs according to the placement. In the axial case $J=1$. The cut carrying $J$ can be placed in a blank gap, keeping fixed lifts of the two groups. For positive real parts of the two powers use zero on the kernel of $K$. The powers are holomorphic in operator norm there by the spectral calculus. By (6), Hilbert–Schmidt Cauchy and $\|J\|=1$, the magnitude is bounded by

$$
 e^{S^4(q_0-q_R)}\prod_i\|A_i\|_\infty .
 \tag{8}
$$

For real mesh shifts (7) is the original raw integral times $e^{-S^4q_R}$. The comparison has acquired no marked-source assumption on the small box. There is no need to continue the conditional kernel ratio in (1).

## 4. Opening the time gaps

Take two bounded cylinder patterns $F,G$ with fixed compact physical supports and common supremum at most one, allowing cutoff-dependent formulas. Suppose their time bands are separated by at least $\eta>0$. Keep every displacement and the entire continuation path in a fixed bounded region. One of the patterns may be a fixed finite product. Write $F_v$ for a common time translation of $F$ by $v$ and take $h>0$ small enough, for example $h\le\eta/64$. For any finite real mesh weights with

$$
 \sum_i |c_i|\le1,\qquad |v_i|\le h,\qquad
 \sum_i c_i v_i^k=0\quad(0\le k\le m),
 \tag{9}
$$

place $A=(\sum_i c_i F_{v_i})G$ in a single cell centered on the pattern, anywhere on the large cube. The claim is that there are constants $C,c>0$ independent of $m$, the weights, and the regulators such that

$$
 \limsup_R\limsup_{a\downarrow0}\mathcal Z_d(A)\le C e^{-cm}.
 \tag{10}
$$

The estimate includes a supremum over (9) at each mesh. It suffices to choose $d$ fixed and very large. Concretely put $\delta=d/1024$ and require $\delta\ge64\max(r_0,B,h)$, where $B$ bounds the half-width of the entire pattern in every coordinate, including all translations and margins. Permit harmless fixed slack for rounding. Both bands can cross the original conditioning plane. Their mutual time clearance is the constraint.

For (3) label the sixteen centers $d(1/2+\nu)$, $\nu\in\{0,1\}^4$, up to mesh rounding. Mark $\nu=0$. For $j=1,2,3$ translate the entire group

$$
 \mathcal G_j=\{\nu:\nu_t=\nu_j\}
 \quad\text{by}\quad w_j(e_t+e_j).
 \tag{11}
$$

These are translations of the **already reflected copies** in the comparison box. Neither the two members of a pair nor the alternatives in its signed sum are split in this operation.

Fix the other shifts at real mesh values in $[0,2\delta]$. In $u_j=t+x_j$ modulo $2d$ the two groups at $w_j=0$ lie near $d$ and $0$ respectively. Each width from its nominal center is at most $2B+4\delta+O(a)$. Each fits in a slab of full $u_j$-width $d/8$ with macroscopic clearance. The adjacent gaps give (7) on $|w_j|<5\delta$ with uniform bound (8). Each slab contains a product of bounded signed cylinders. Real grid shifts return the required expression exactly. This argument is separate in each $w_j$ with the other shifts real.

Now put all three $w_j$ in $[\delta,2\delta]$ on the mesh. The mark has time $d/2+w_1+w_2+w_3$. Every other $\nu$ with $\nu_t=0$ misses at least one of the positive shifts. Its time is earlier by at least $\delta$. Copies with $\nu_t=1$ are separated by at least $d-6\delta$ around the circle. Thus the marked pair has a free time interval on either side of width at least $\delta-2B-O(a)$. In the marked copy alone replace the signed sum by $F_v$. Its time band is separated from its own $G$. Give the $F_v$ slab extra length $\delta/4$ toward the empty interval on the side away from $G$. Leave gaps of at least $4h$ on **both** sides of this slab for $v=0$. The complementary slab containing every other insertion can be chosen long as well. This geometry is available whether $F$ precedes or follows $G$. The choice of $\delta$ guarantees both Hilbert–Schmidt bounds even when $\eta$ is small.

The axial formula (7) is now holomorphic for $|v|<3h$, uniformly bounded by (8). Its Taylor polynomial of degree $m$ at zero has remainder bounded by $C2^{-m}$ on $[-h,h]$ by Cauchy on the circle of radius $2h$. All other copies retain their own signed sums. Restoring (9) in the marked factor proves the same exponential bound on the **whole replicated integral** on the three real mesh intervals. No independent complex translations of sixteen insertions are needed.

To undo the three translations, use the following elementary one-variable step. If a function is holomorphic and bounded by $M$ on $|w|<5\delta$ and bounded by $b$ at real mesh points in $[\delta,2\delta]$, then on $[5\delta/4,7\delta/4]$ it is bounded by $b+C Ma/\delta$ by the Cauchy derivative bound. Apply the subharmonic maximum principle to the log modulus on $|w|<4\delta$ cut along this shorter interval. At zero its modulus is at most

$$
 M^{1-\theta}(b+C Ma/\delta)^\theta ,
 \tag{12}
$$

where $\theta>0$ is the harmonic measure of the slit at zero, independent of $\delta$ by scaling. The estimate also follows by a positive regularization at zeros. Apply (12) in $w_3$ with the first two shifts still real on their mesh intervals, then in $w_2$ with $w_3=0$, then in $w_1$ with $w_2=w_3=0$. The intermediate mesh errors vanish at fixed $m$ before the ordered period limit. At zero shifts the integral is nonnegative. Taking its sixteenth root gives (10), for instance with $c=\theta^3\log(2)/16$. Reflections of the entire pair or translations of its center give the same estimates.

## 5. From exponential approximation to the shorter prediction

Use (5) with (9)–(10) and $B=1$. For any fixed bounded pair, extract the limiting pairings $Q_s(F_vG)$ and $\omega(F_vG)$ along a common countable dense list of placements, including the tuple under study. The same $C e^{-cm}$ bounds their tests by the annihilators (9). To pass to a finite list of limiting positions one can project the coefficients onto the nullspace of its nearby mesh Vandermonde matrix and normalize in $\ell^1$. Distinct nodes have full rank up to their count. Equivalently fix the anchors first and correct the finitely many moments there. Thus the bounds hold for every finite subset of this dense list.

On each finite subset the dual norm formula for distance in $\ell^\infty$ to the degree-$m$ polynomial subspace gives approximation error at most $Ce^{-cm}$. Use $m+1$ fixed distinct anchors to bound the coefficients of the polynomials, then compactness along an increasing finite exhaustion gives one polynomial on the whole dense list. The approximations converge uniformly on the interval by density. They give a real analytic extension on its interior. Indeed successive polynomial differences are bounded by $C'e^{-cm}$ on the real interval. After rescaling to $[-1,1]$ their Chebyshev coefficients are bounded by twice that bound, and on an ellipse of parameter $1<\rho<e^c$ a degree-$k$ Chebyshev polynomial has magnitude at most $\rho^k$. The resulting series converges locally uniformly there. The extension requires no bounds on the growth with order of the matched-field derivatives.

Consider $F$ on the right and a reflected $G$ on the left. First place the left pattern sufficiently far to the left that the right one can be translated wholly to negative time while keeping positive clearance from its partner. On an open interval there the two laws give identical moments by the ordinary marginal. Continue across zero and up to the desired right position using the just-proved separate analyticity. Now hold the right position fixed and continue the left one from its distant interval to its desired placement, again with positive clearance. A countable dense set of left shifts in the distant interval suffices for the first continuation. All positions can be chosen in one fixed compact range before taking the limits. This proves equality of the two limiting pairings and hence

$$
 \limsup_R\limsup_{a\downarrow0}
       \|D_s F-D_L F\|_2^2=0
 \tag{13}
$$

for every fixed, uniformly bounded gauge-invariant pattern of bounded physical extent strictly inside the positive half with positive padding. Use nested exterior projections and the genuine antipodal Gram for the squared difference. The bounds are uniform for $(1/4+\epsilon)R\le s\le R/2$ on the admissible meshes. They include cutoff-dependent test formulas with fixed common support and supremum bounds.

For such patterns one may also compare to the single slice using the [one-slice two-circle measure and inequality (3)](../one-slice.md#comparing-two-conditionally-independent-circles). Its cost is again $o(R^3)$, its marginals are ordinary, and the same exponential packing and crossing argument applies. Thus the gain over $CF$ vanishes as well. By duality this includes arbitrary unit-$L^2$ tests of the complete exterior of $(0,s)$, with no bound on their complexity. The estimate concerns the fixed interior preparation.

For matched stress take a fixed bounded representative first, with its support reserves and the separated Gram approximation of [seam regularity §5](../seam-regularity.md#5-smooth-matching-through-time-zero). Then take the two physical limits, and improve the matching last. This yields the original reflected stress Gram and the same predictor in the completion of the bounded preparations. A literal cutoff stress has a potentially divergent ordinary supremum and coincidence variance. Equation (5) alone does not bound its short-arc norm error against the bounded representatives. A separate estimate is required for that stronger claim. No result here is uniform as the physical support grows with $R$ or the preparation depth is taken large before the physical limits. No positive spectral edge has been established.

## 6. A separate estimate for literal stress against the whole distant exterior

This is a candidate extension of (13) requiring the high-order matching, sampling, and screening inputs specified here. It is logically independent of the diagonal motion after the bounded result is available. The conditional predictions of the literal cutoff field and an auxiliary bounded cylinder agree to arbitrary accuracy, **uniformly over the distant data**, under these inputs. The estimate can also be used for a finite list of separated insertions with the corresponding several-marker bounds.

Let $W$ denote [the pinned Wilson construction](https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf). Assume the common slow schedule and the high-level one-step hypotheses of [posterior screening §1](../posterior-screening.md#1-statement) and [nonlinear screening §§1–3](../nonlinear-screening.md#1-statement). Assume the strengthened **source** requirements of [stopped literal §§1–3](../stopped-literal.md#1-statement) at one fixed horizon $D$, including simultaneous initialization and transfer for the separated arrays below. Use (21.11)–(21.13), (22.4)–(22.16) of $W$ with their finite support and derivative reserves, also at the higher weight introduced in that matching. The estimates on the *unextracted* source terms in the short extra stretch below are important. I spell out the dependence on marker multiplicity in §8. Require the site-hit bound on the unmarked gas at a fixed stronger support exponent throughout. As in [coarse flags](../coarse-flags.md#which-schedule-and-density-estimates-enter), include the slow gates on stage constants, block sizes, and the terminal cost. It suffices that $L_i=\widehat\beta_i^{o(1)}$, the post-block factors $p$ of (12.2) at the fixed orders obey $\log(2+p)=O((\log\widehat\beta_i)^2)$, and $C_i$ in (22.16) is $\widehat\beta_i^{o(1)}$. These conditions concern one common trajectory.

Here $n$ denotes the fine **level** and $a_n$ the fine spacing. Write $s_k=\log(1/a_k)$ in reference units, $B_k=\widehat\beta_k=\bar\beta+b_*s_k$ with $b_*>0$, and $U_k$ for the actual sampled field at level $k$ on the chain from $U_n$. Take the literal point insertion $O_n$ at the origin and translated copies under the same coefficient convention. For a fixed $D>10$, say $D=16$, take $Y_{k,n}(U_k)$ as in [stopped literal §3](../stopped-literal.md#3-increasing-the-order-only-on-the-high-tail). It is matched at one common fixed level $i_0$ where this horizon is admitted. Put

$$
 A_{k,n}(U_n)=\mathbb E[Y_{k,n}(U_k)\mid U_n].
$$

The sampling support of this pullback has radius $O_D((J_{k+1}+1)a_k)$ by [W p. 340](https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=340), tending to zero. The fixed-$k$ supremum is bounded uniformly in $n,R$. The target, with $V$ **any** raw observations at distance at least a fixed $r>0$ from the insertion, is

$$
 \sup_{n\ge k,\ R\ {\rm on\ the\ admitted\ tails}}
 \|\mathbb E[O_n-A_{k,n}\mid V]\|_2
 \le C_{D,r}\exp[-c_D s_k] .
 \tag{14}
$$

In this statement the support and matching levels must fit the prescribed torus, and the tails include the high-level conditions above. In particular a pair of arbitrary complete walls may serve as $V$. The right side needs no bound on a same-time bare coincidence.

The difficulty with using [stopped literal (3)](../stopped-literal.md#2-a-small-moment-for-general-marked-densities) directly is that the small moment exponent there may decrease with the stopping level. Instead use a spatially localized sign test on a **shrinking** reflection cell, retaining all translated discrepancies jointly. A second set of auxiliary square-zero variables handles the absolute values of the vacuum terms for a short part of the transfer. No modification of the coupling or vacuum scalar is needed.

### The three intermediate scales

Fix $k$ high and set $s_*=s_k$. Choose $j<p<i<k$ as follows, with physical cell side $a_j$. The symbol $p$ here is a **level**.

* Take the first $i$ with $s_i\ge\sqrt{s_*}$. Then $s_i=(1+o(1))\sqrt{s_*}$.
* Go toward coarser levels until $a_j/a_i\ge s_*^{22}$ for the first time.
* Starting at $j$, go toward finer levels until $a_j/a_p\ge s_*^{1/16}$ for the first time.

By the block-size gate, either overshoot is $s_*^{o(1)}$. In this stretch $B_\ell\asymp\sqrt{s_*}$ and $i-j=O(\log s_*)$ since each block ratio is at least three. In particular all these levels exceed $i_0$ eventually. The number of sites at level $p$ per replicated cell is

$$
          (a_j/a_p)^4=s_*^{1/4+o(1)}.
 \tag{15}
$$

The comparison sign will use only $U_i$ within distance $a_j/10$ of the insertion. At the same time the conditional screening length $\lambda_{i+1}=a_i\lceil B_{i+1}^{32}\rceil$ obeys

$$
         a_j/\lambda_{i+1}\ \ge\ c s_*^6 .
 \tag{16}
$$

These are compatible despite the very small physical size of the cell.

## 7. A localized sign test evaluated on the original fine chessboard

For any real gauge-invariant $G(U_i)$ with $|G|\le1$ supported in that $a_j/10$ neighborhood, I obtain

$$
 \left|\mathbb E[(O_n-Y_{k,n})G(U_i)]\right|
       \le \exp[-(D-5)s_*+o(s_*)].
 \tag{17}
$$

This is also true with $Y_{k+1,n}$ when $n\ge k+1$, using the **same** $i,j,p$. The test need not be smooth. It can be chosen after the insertion and its conditional law are known.

Take the conditional mean of the entire product given $U_n$. It is a bounded cylinder at each cutoff, with no uniform bound needed here. All its sampling dependencies and shared choices fit strictly inside one centered link-seam cell of side $a_j$, since the extra radius from sampling down to $i$ is $O((J_{i+1}+1)a_i)$. Use the actual Wilson chessboard inequality $W$ (23.9)–(23.10). The number of cells is $N=(R/a_j)^4$, with $R/a_j$ even and $a_j/a_n$ odd. Reflected copies have disjoint sampling dependencies and all their centers are aligned through level $i$. Thus the $N$-th power of the left side in (17) is bounded by the joint expectation of the product of the $N$ reflected discrepancies times their separate $G$ copies. Only this first step uses reflection positivity. Below it all fields are on the actual hierarchy. In particular no reflection positivity of the $U_i$ law is assumed.

Use one stress marker at each center, suppressing the factors $G$ for now. At level $i$ the coefficient of **all** markers in the represented density (22.7) is the marginal image of the product of discrepancies. In physical units take common radius

$$
                  \rho=\exp((D-5)s_*).
$$

The complete rooted bounds for all marked regular and forced terms, including units, at this radius are at most $\exp[-s_*+o(s_*)]$. The forced bound includes the divisor $\kappa_i^{-1}$ for $\kappa_i=\sqrt{w_i}$, $w_i=\exp(-\varpi_i^{1/5})$, $\varpi_i=\exp((\log\log B_i)^2)$.

Here is the source accounting for this assertion. The incoming weight-four representation at $k$ has bounds $e^{o(s_*)}$ after undoing the old radii, per participating marker, by (22.4) and (22.8)–(22.10). Re-encode at weight $D$ as in [stopped literal (6)](../stopped-literal.md#3-increasing-the-order-only-on-the-high-tail). This multiplies every nonempty coefficient on a set $T$ by $a_k^{(D-4)|T|}$. Canonical extraction, simultaneous initialization of the alternative, and the substitution selecting their difference use the rooted norm and the disjoint marker algebra of [W pp. 337–340](https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=337). After factoring out

$$
                    H_k=\exp[-(D-4)s_*+o(s_*)]
$$

per marker, the initial costs are the ordinary admitted subexponential ones at this fixed horizon. The initial-coordinate part of (22.6) gives $\|Y_{k,n}\|_\infty\le e^{4s_*+o(s_*)}$. The discrepancy including its unit has a singleton envelope $H_k e^{o(s_*)}$ all the way through $i$ by (22.6), dropping the further contraction. One needs this estimate on the centered column only. Its translated and reflected copies have identical transfer through $i$, even though they need not all be aligned with the continuation from $i$ to $i_0$.

For the simultaneous bound use (22.9)–(22.10) with this common envelope, enlarging it by a subexponential factor at initialization as above. The ratio of successive envelopes can be taken to be one. The separation at $i$ is $a_j/a_i\ge s_*^{22}$ in native sites. It only improves on moving to finer levels by the adjacent $M^2$ gate of $W$ (23.13). Thus (22.13) applies no matter how many cells occur. Undoing the physical encoding at $i$ costs $e^{D s_i}$ per marker. The factor $\rho H_k e^{Ds_i}$ is $\exp[-s_*+o(s_*)]$, including all inverse powers of the reference coupling at $i$. The transfer with the enlarged radius test is only a final estimate at $i$. The chosen $\rho$ is smaller than the available radius there. This is the use of matching **every factor as a difference**, as opposed to estimating the difference of two long products.

Write $e^{V_i}$ for the vacuum scalar and bulk factor together and $K_\gamma$ for the vacuum coefficient on a forced label with support $X_\gamma$. The nonempty marked coefficients on this same label are denoted by $K_{\gamma,T}$, with histories summed in absolute value if there is more than one. Define

$$
         M_\gamma=|K_\gamma|+
                      \sum_{T\ne\varnothing}\rho^{|T|}|K_{\gamma,T}|.
$$

Taking the absolute weighted coefficient norm, and using $|G|\le1$ separately in each copy at this level, bounds the $N$-th power in (17) by

$$
 \rho^{-N}\exp\big[N e^{-s_*+o(s_*)}\big]\,
 \int e^{V_i(U)}\sum_{\mathcal A\ {\rm admissible}}
                      \prod_{\gamma\in\mathcal A}M_\gamma(U)\,dU .
 \tag{18}
$$

The exponential outside the integral pays for all marked regular terms and units. Each has at least one root. The admissibility conditions include the original support exclusions, actual flag coverage and every internal predicate. Dropping these conditions throughout the volume at $i$ would be far too expensive. To bound (18), it is sufficient to pay $e^{o(s_*)}$ per replicated cell.

## 8. Paying for the absolute forced coefficients

This is the extra estimate needed when the cell in §7 shrinks. Keep the genuine vacuum, and at each $U_i$ site $x$ introduce a new commuting square-zero variable $\xi_x$. There are finitely many at a finite regulator. On every forced label use the alternative

$$
 K_\gamma \quad\mapsto\quad
 K_\gamma+
 \frac{\sum_{x\in X_\gamma}\xi_x}{|X_\gamma|}\,(M_\gamma-K_\gamma).
 \tag{19}
$$

This operation uses exactly the same support, gauge convention, predicates, nonempty flags, and compatibility. A label with zero vacuum term is allowed. At initialization, summing the polynomial coefficients gives the integrand in (18), because supports in a selected gas family are disjoint. In particular no site marker occurs a second time in one such product. The functional summing coefficients is linear. After a step we bound it by the absolute coefficient norm at radius one. We never treat its action as a ring homomorphism on a square-zero algebra.

At radius one the initial supremum over marker roots in (21.12) is bounded by

$$
              \Theta_i\le 2\sqrt{w_i}+e^{-s_*+o(s_*)}.
 \tag{20}
$$

The first term divides the vacuum hit estimate $2w_i$ by $\kappa_i$. For the extra forced terms convert the previous root sums into site hits by (21.18). Indeed a support of cover size $q$ passing through $x$ has its marker anchors within $C M_i q$ sites, where $M_i=\lceil(\log B_i)^2\rceil$. Use a fixed reserve on the previous exponent to absorb $q^4$. At most a polynomial in $1+M_i$ remains since the old anchors are distinct. This proves (20) for a fixed working support exponent of the next passage. The absolute values in (19) are allowed because an input forced coefficient may be Borel, even if a regular input must have a smooth extension.

### Transfer when several marked sites acquire the same ancestor

Use only the unextracted assertion (21.13) of [W Lemma 21.4, pp. 230–238](https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=230), with no canonical projection or engineering rescaling. Its printed statement fixes the anchor multiplicities. The following explicit accounting of them is part of this argument. Write $M$ for the maximum number of old marker names at any one input or projected output site of the step, increasing it to at least one. With $p_\ell$ an allowed factor of the type (12.2), enlarged for fixed norm conversions, the sufficient form is

$$
 M\Theta_\ell\le\widehat g_\ell^2,\qquad
                  \Theta_{\ell-1}\le p_\ell M\Theta_\ell .
 \tag{21}
$$

Here $\widehat g_\ell=B_\ell^{-1/2}$, and the same working exponent is recovered at output by (12.1), (21.11). A fixed safety factor in the first inequality is harmless.

For clarity, the anchor count enters the absolute argument in the following way.

1. Keep all labels distinct after projection. The polynomial reindexing at fixed supports in §21.4 retains the original products, disjoint marker restrictions and deletions. The physical integration, guards, covariance, and seed events are unchanged. In the bound for a single occurrence the directions use a maximum over its anchors. All such anchors are in its support. Reanchoring to any participating output root has the cost of the same cover polynomial in (21.16)–(21.18), regardless of coincident names. Each derivative allocation has the fixed total order of that lemma. No sum of independent score estimates indexed by markers occurs.
2. In (21.18) the sum at each **named** root is at most the ordinary factor times $\Theta_\ell$. For a hit at a specified site $y$ sum over all possible roots $s$. After reserving an exponent on the projected support, the extra sum is bounded by
   $$
       \sum_s e^{-c\,{\rm dist}(y,o'_s)/(1+M_{\ell-1})}
          \le C M (1+M_{\ell-1})^4 .
   $$
   Here $o'_s$ denotes the output site, and $M_{\ell-1}$ the cover radius, distinct from the multiplicity $M$. The corresponding input hit uses the same bound at input radius. This is the site-hit conversion directly following (21.18). One can instead start with the sum of all named-root budgets at each site, bounded by $M\Theta_\ell$.
3. In the rooted connected-component estimates (21.19)–(21.20), a prescribed marked root pays a root bound. Every other marked vertex is summed with the site-hit bound just given. The overlap and tree tests (12.11)–(12.12) therefore have the identical smallness margin with $M\Theta_\ell$ as input. More explicitly, on a tree with $j$ marked vertices there are at most $j$ such factors $M$, one per marked vertex sum, all included by replacing each input budget by $M\Theta_\ell$. The fixed-derivative reanchoring uses the support of the connected union. Physical trigger multiplicities count sites or events and are unchanged by this replacement. The final logarithm and the reassembly of forced terms use these same tests. A sum of output components at a site may be estimated directly from the site tests, or by this conversion again in the **next** step from the bound at a named root. No factor depending on the total lattice volume is involved. These estimates give (21) without using the separation improvement of (22.13).

Equivalently, one can take a norm rooted at a site with all the markers there summed from the start. In the connected estimate with the output root prescribed, root at an input occurrence carrying that name. After summing the names over a projected site, this costs at most $M$ times the named bound. Dropping the remaining disjoint-marker restrictions increases the positive tree sum. The estimates on the labeled products depend on the names only through these rooted and site sums. This is why a delay depending on the **number** of projected names is unnecessary in (21).

On the stretch from $i$ to $p$, the largest multiplicity at any site is at most $(a_p/a_i)^4\le s_*^{89}$ eventually. Even a further fixed power in (21) would have no effect. Since $\log p_\ell=O((\log s_*)^2)$ and there are $O(\log s_*)$ steps, the total possible log amplification is $O((\log s_*)^3)$. On the other hand

$$
 \log(w_i^{-1/2})=\tfrac12\exp\!\left[\tfrac15(\log\log B_i)^2\right]
                 \gg (\log s_*)^A
$$

for **every fixed** $A$ since $B_i\asymp\sqrt{s_*}$. Thus (20) implies the input inequalities of (21) inductively on the whole stretch. It also gives $\Theta_p\le s_*^{-A}$ for each fixed $A$ eventually.

### Integral at the last level

At zero markers the law is the original one with the identical scalar. All the upper transitions are the original normalized Markov kernels evaluated at the genuine couplings. Thus integration of the marked polynomial is preserved coefficient by coefficient. Use the proof of [W (22.15)–(22.16), p. 254](https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=254) at $p$ **before extracting any coefficient**. The absolute marked regular and forced sums at radius one are bounded by $|\Lambda_i|\Theta_p$, using the number of original names and the fact that every term has a root. The nonconstant vacuum exponent and the absolute unmarked gas cost at most $\exp(C_p|\Lambda_p|)$ after the common scalar is removed. The ordinary denominator has the inverse bound of the same order by the no-flag small Haar balls there. Consequently the last integral in (18) is at most

$$
 \exp(C'_p |\Lambda_p|+|\Lambda_i|\Theta_p)
                   = \exp[N o(s_*)].
 \tag{22}
$$

Indeed $|\Lambda_i|/N=(a_j/a_i)^4\le s_*^{89}$, while (15) and $C'_p=B_p^{o(1)}$ control the first term. This proves (17). The short extra transfer avoids a per-site denominator bound at the much finer scale $i$.

## 9. Summing bounded increments against arbitrary raw measurements

The sign estimate (17) is needed on **two adjacent levels at a time**. For fixed $n$ take the actual joint chain and put

$$
 \Delta_{k,n}=Y_{k+1,n}(U_{k+1})-Y_{k,n}(U_k)\quad(k<n),
 \qquad
 \Delta_{n,n}=O_n-Y_{n,n}(U_n).
$$

The adjacent-scale supremum bound is $\|\Delta_{k,n}\|_\infty\le e^{4s_k+o(s_k)}$ by [stopped literal (4)](../stopped-literal.md#3-increasing-the-order-only-on-the-high-tail), $s_{k+1}/s_k\to1$, and the literal top bound from $W$ (22.3)–(22.4). There is no estimate of the top supremum by a much coarser one. Write $h_i=\mathbb E[\Delta_{k,n}\mid U_i]$ and let $h_i^\circ$ condition on just the links within $a_j/10$ at $i$.

Using the sign of $h_i^\circ$ as $G$ in (17) and its $k+1$ version gives

$$
         \|h_i^\circ\|_1\le 2\exp[-(D-5)s_*+o(s_*)].
$$

The conditional sign can be taken gauge invariant by equivariance of the sampled law. For $k=n$ only the first comparison is required. The localization estimate [nonlinear screening (2)](../nonlinear-screening.md#1-statement) gives

$$
          \|h_i-h_i^\circ\|_1\le e^{-c s_*^5}.
$$

Indeed apply it separately to the two bounded summands on their own upper levels with physical distance a fixed fraction of $a_j$. Their fixed native stencils fit in one $\lambda_{i+1}$-box, and (16) beats both supremum costs. The one-step hypotheses hold for the actual marginal at each upper level. The proof of nonlinear screening only uses the intervening steps and thus applies to these partial chains.

For a real $|G_V|\le1$ of the distant raw observations, consider a single summand $W_l(U_l)$ of the increment, with $l=k,k+1$ or $n$. First condition $G_V$ to $U_l$ and set $g_l=\mathbb E[G_V\mid U_l]$. By the Markov property of the sampling chain, the conditional covariance of $W_l$ and $G_V$ given $U_i$ equals the conditional covariance of $W_l$ and $g_l$. For $l<n$ localize $g_l$ outside the ball of radius $r/2$ by the second estimate of nonlinear screening (2), with slack in the distances. For $l=n$ it is already there. This costs $C\exp(-c r/\lambda_{l+1})$ in $L^2$ for $l<n$. The conditional expectation on the retained exterior is bounded by one. Apply nonlinear screening (1) from $l$ down to $i$ on the resulting separated pair. The support prefactors concern the small inner stencil or hole. They are absorbed by the exponent since $r$ is fixed, $\lambda_{l+1}\ll\lambda_{i+1}$ for $l<n$, and $r/\lambda_{i+1}\gg s_*^6$. Multiplication by $e^{4s_k+o(s_k)}$ is harmless. Thus

$$
 \mathbb E|\operatorname{Cov}(\Delta_{k,n},G_V\mid U_i)|
                       \le C_r e^{-c s_*^5}.
$$

It suffices to take $G_V$ a gauge-invariant sign, since all applications are to exterior projections of gauge-invariant data. For an arbitrary subcollection one may first enlarge it to the full complement of the ball and then contract.

Take the sign of the actual exterior prediction. The preceding bounds and the identity for total expectation give

$$
 \|\mathbb E[\Delta_{k,n}\mid V]\|_1
      \le \exp[-(D-5)s_*+o(s_*)],
 \qquad
 \|\mathbb E[\Delta_{k,n}\mid V]\|_2^2
      \le \exp[-(D-9)s_*+o(s_*)].
 \tag{23}
$$

The second bound interpolates with the adjacent-scale supremum only. Sum the norms over $k$ through $n$ using $s_{k+1}-s_k\ge\log 3$. The result is (14), for instance with $c_D=(D-9)/4$. The pullback $A_{k,n}$ gives the identical prediction because $V$ is measured on the fine field.

For the literal singleton, (14) bounds both short and antipodal exterior errors uniformly. Equation (13) on the bounded pullback then proves the same statement for the literal cutoff reading, taking $k$ large **last**. The identical argument gives the single-cut comparison. The short-arc gain over $CF$ thus tends to zero for the actual normalized reading under the strengthened source and posterior hypotheses, including the neutral sector. Translation invariance of the bare law allows the calculation to be centered anew at any one prescribed point, with the original literal coefficients. Finite linear combinations follow by the triangle inequality. These estimates do not require a fixed ordinary variance of the bare stress, a pointwise kernel-ratio bound, or a gap. The critical extra check is the multiplicity estimate (21) in the unextracted source transfer. Neither the fixed-stop $L^p$ bound alone nor the bounded-cylinder continuation supplies it.

## 10. Moment growth at varying observation levels

In §8 one can charge the multiplicity just once, as observed by the YM Codex analysis. Fix the grouping of the names by their **final** level-$p$ sites. Let $\Theta_{\ell,s}$ be the contribution at the individual name $s$ before taking the supremum in (21.12), and set $A_\ell=\sup_y\sum_{s:o_s^p=y}\Theta_{\ell,s}$. All names at any one intermediate site belong to one final group. Hence every site-hit conversion uses $A_\ell$. Root the tree at the prescribed name before summing the other vertices. Its bound is $p_\ell\Theta_{\ell,s}$, since that first root is used once and the site tests use $A_\ell\le\widehat g_\ell^2$. Thus $A_{\ell-1}\le p_\ell A_\ell$, with the power $s_*^{89}$ needed only at initialization. Either accounting gives (22).

Here is a further consequence of (17)–(23). For any fixed $1\le q<\infty$ and $\epsilon>0$, with the corresponding higher finite horizon admitted,

$$
  \|\mathbb E[O_n\mid U_m]\|_q\le C_{q,\epsilon}\,a_m^{-4-\epsilon}
             \qquad(n\ge m\text{ on the high tails}).
 \tag{24}
$$

This avoids a uniform small-moment exponent in the earlier fixed-stop calculation. Fix $0<\lambda<1$ so close to one that $4/\lambda<4+\epsilon$. Choose the first $i=i(k)$ with $s_i\ge\lambda s_k$. Now choose $a_j/a_i=s_k^{40+o(1)}$ by the same first-overshoot rule, keeping $a_j/a_p=s_k^{1/16+o(1)}$. This gives $a_j/\lambda_{i+1}\gtrsim s_k^8$ in (16), since $B_i\asymp s_k$. The multiplicity power becomes $161$ instead of $89$, still absorbed by (20). The physical conversion from $i$ costs $e^{D\lambda s_k+o(s_k)}$. Thus take $\rho=\exp([D(1-\lambda)-5]s_k)$ in §7. The localized sign bound and its extension to the whole $U_i$ give

$$
 \|\mathbb E[\Delta_{k,n}\mid U_{i(k)}]\|_q^q
       \le \exp\{[4q+1-D(1-\lambda)]s_k+o(s_k)\}
$$

by interpolation with the same adjacent supremum. Choose the fixed $D$ so that the exponent is strictly negative. For $s_k\ge s_m/\lambda$ the conditional prediction contracts on passing to $U_m$ by the Markov property. Telescope starting at the first such $k$. The first bounded approximant has supremum $e^{4s_m/\lambda+o(s_m)}$, and the remaining increments sum in $L^q$ uniformly. If $n$ ends earlier, use directly the top bound at $n$. This proves (24).

## 11. Direct total variation on a patch of power-law growing size

Here is a version that keeps many repeated cells. This part uses **only** the fixed reference pressure and its power saving, with $\alpha=10^{-5}$ allowed. It is independent of the source estimates in §§6–10. Use the doubled $Q_s$ as in §1 and the independent-circle $Q_\circ$ in [one slice](../one-slice.md). Take the half-arcs there near $R/4$. For each of these laws restrict to a box $\mathcal D_b$ about zero with normal and tangential radii at most $b$ in fixed physical units, including all its raw links. The center may be translated tangentially. Take $1\le b\le s^\gamma$, $s\le R/2$ and let $s$ grow after the mesh limit at each geometry. Under these assumptions the claim is

$$
 \boxed{\quad
 \limsup_{a\downarrow0}\sup_{\substack{|F|\le1\\F=F(\mathcal D_b)}}
     |(Q-\omega_R)F|\le C_{\gamma,\eta}s^{-\eta},
 \qquad 0\le\gamma<\alpha/3,\quad 0<\eta<(\alpha-3\gamma)/2 .
 \quad}
 \tag{25}
$$

This compares joined laws on the full patch. It includes a test with arbitrary contact across time zero and needs no factorization of that test into separate arms. It differs from an estimate of conditional information for a growing array, since the latter involves all the endpoint data jointly with the array. For the squared improvement of conditional predictions of any one bounded reading in such a patch, apply (25) to the reflected product. The proof uses the rigid-pattern observation recorded by the lead Codex analysis in [short bridge §§2–4](../bridge-locality.md). The new step below is the analytic motion of a positive fraction of **all** the copies, and a derivative estimate in which the frequency signs reinforce one another.

### The two scales of cells and periods

Choose a cell width

$$
             d=C(1+b)(1+\log s)^2
$$

with fixed sufficiently large $C$, and a comparison period $D=M d$ with $M$ a multiple of 16 such that $s/2\le D\le s$ on the large tails. The letter $D$ in this section denotes a length. Round $d$ down in fine steps and keep $M$ fixed at each physical geometry. All inequalities permit fixed slack. Let $N=M^4$ and let $z$ be the **normalized** reflection seminorm on this cube,

$$
 z(A)^N=\omega_{D^4}\!\left(\prod_{\nu\in\{0,\ldots,M-1\}^4}
                                      \mathcal R_\nu A\right).
$$

All boxes have the same returning coupling. Copies of complex $A$ include conjugation for every odd number of reflections. In particular $0\le z(A)\le\|A\|_\infty$. The chessboard inequality, triangle inequality and log convexity of $z(T_x A)$ under axial translations $T_x$ inside a cell are [W (23.9)–(23.11)](https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=261).

In §2 stop the shortening of all axes at $D$ instead of $2d$. One may work with the shorter comparison circle of size $2s$ in the first Cauchy inequality of §1, without the second Cauchy step. For that circle

$$
 |Q_s H|\le \exp\{\tfrac12(g(2s)+g(2R-2s))-g(R)\}
                      \omega_{2s}(|H|^2)^{1/2}
$$

with spatial periods $R$. For $Q_\circ$ use [one slice (3)](../one-slice.md#comparing-two-conditionally-independent-circles). The log cost in each case and that of the unused strips in the packing are $O(R^3s^{-\alpha})$ on the fine upper limits. Indeed the intermediate sides lose at most $2d=o(s)$, and for the $2s$-circle its volume is at most $2sR^3$ while the excess raw pressure is $O(s^{-1-\alpha})$. For the $R$-cube use the estimate at $R/2$. This is the same proof as [short bridge §3](../bridge-locality.md#3-spatial-packing-on-boxes-without-common-cell-divisors).

The normalization cost multiplying $z(A)$ is at most $e^{C d^4 D^{-1-\alpha}}$ by [diagonal pressure (17)](../diagonal-pressure.md#8-what-is-controlled-on-the-returning-lattice). It tends to one here. There are at least $c(R/d)^3$ spatial translates. Thus (5), with the corresponding two-circle variant, gives for real $|A|\le1$ centered in one cell

$$
        |(Q-\omega_R)A|\le C z(A)+C(d^3s^{-\alpha})^{1/2}+o_a(1).
 \tag{26}
$$

Choose the exponential parameter of order $(d^3s^{-\alpha})^{1/2}$. The error $o_a(1)$ denotes a vanishing upper error at fixed $s,R$, uniform in the patterns. The estimates below have to suppress the **root** $z$. A bound which made just one copy small before taking the $N$-th root would have a vanishing exponent.

## 12. Analytic motion of all spatially even copies

Suppress the dependence on $a$ in this section. Put $\delta=d/10^4$. Require the support of $A$ to lie within $\delta/100$ of its cell center and $\|A\|_\infty\le1$. Let

$$
 \mathcal S=\{\nu:\nu_1,\nu_2,\nu_3\ \text{are all even}\},\qquad
           |\mathcal S|=N/8.
$$

Write $\Phi_A(w)$ for the normalized replicated expectation in which every already-reflected copy in $\mathcal S$ moves by the **same positive-axis time translation** $w$. The others stay fixed. In particular $\Phi_A(0)=z(A)^N$.

There is an absolute $c_0>0$ such that at fixed $s,R$ every mesh sequence has a subsequence on which $\Phi_A$ on $|w|\le c_0d$ converges on the real grids to a holomorphic function on $|w|<2c_0d$ with bound $C e^\Gamma$, where one can take

$$
                   \Gamma=C D^{3-\alpha},\qquad
                   \Gamma/N\le C d^4 D^{-1-\alpha}=o_s(1).
 \tag{27}
$$

This remains true for varying $A$ with the stated common bounds.

First, the complex trace estimate of §3 extends to many occupied bands. Use $q_0=q_{\rm cube}(D/8)$ as normalization in that calculation, and divide by the actual raw cube of side $D$ at the end. On either transfer write $T$ for the total number of full steps, $D/a$ axially and $D/(2a)$ diagonally. For an inserted band of length $l\le T/4$ full steps use Schatten exponent $T/l$, bounded by the smaller even exponent $m=2\lfloor T/(2l)\rfloor$. By the pointwise inequality (6) and the alternating trace for even powers,

$$
 \|B_l\|_{T/l}\le\|B_l\|_m
      \le(\operatorname{Tr}K^{ml})^{1/m}\le1 .
$$

Here the product of the inserted suprema is at most one, and $ml\ge T/2$. For a complex blank gap $v$ with positive real part use exponent $T/\Re v$, with norm at most one by the same trace bound at length $T$. The exponents in Hölder have reciprocal sum one. The unitary twist costs nothing. Group and round the bands and choose gaps so the total real length remains exactly $T$. The scalar correction is bounded by (27). Only the **total** pressure cost in the large comparison cube occurs. No factor is repeated independently for each gap.

Next repeat (11) in every pair of rows, using groups $\nu_t=\nu_j\bmod 2$. At fixed real $\lvert w\rvert\le\delta/64$ and fixed other mesh shifts in $[0,2\delta]$, the $u_j$-bands at spacing $d$ alternate between the two parities. Each fits within full $u_j$-width $d/8$, with ample blank gaps even for $|w_j|<5\delta$. All selected bands move simultaneously in this one variable. The complex traces therefore have the common bound $e^\Gamma$. When every $w_j\in[\delta,2\delta]$, the even-time rows have $\mathcal S$ as their **latest** group, since it receives all three shifts. The odd-time rows have $\mathcal S$ as their **earliest** group, since it receives none. Each such group is separated from the rest of that row by at least $\delta-2\delta/100$ before the $w$-motion. Distinct rows are separated by at least $d-7\delta$. Use one occupied axial band for the selected group and another for the rest of each row. This gives a disk $|w|<\delta/4$ with the same bound, neglecting harmless mesh rounding on the fine tails.

For a signed averaging functional of norm at most one annihilating the first $k+1$ monomials in $w$ on $[-\delta/64,\delta/64]$, the last trace gives a bound $C e^\Gamma 8^{-k}$ there by Cauchy. Apply the three slit estimates (12) to that *one linear combination of traces*, keeping the real $w$'s fixed. This gives $C e^\Gamma 8^{-\theta^3 k}+o_a(1)$ at zero diagonal shifts. The same derivation works for complex weights and complex products. Polynomial approximation duality, real mesh compactness at each fixed degree, and the ellipse argument in §5 prove (27) on a smaller absolute disk. For explicit compactness, choose near-optimal polynomials on each mesh for each degree, use fixed separated anchors to bound their coefficients, and extract simultaneously in the degree. The limiting polynomials differ on the full real interval by the sum of their uniform mesh errors, by density of the grids. This construction also identifies the limit along every converging sequence of real grid points on a strict subinterval.

We will use one weaker compactness fact for the cell seminorm itself. At fixed $s,R$,

$$
   \lim_{\epsilon\downarrow0}\limsup_a
      \sup_{|t-t'|\le\epsilon} z(T_t F-T_{t'}F)=0
 \tag{28}
$$

for $|F|\le1$ and the small shifts keeping its support in the indicated central region. To prove this, use the same three groups and put the difference in every copy. At the positive diagonal shifts isolate just **one** copy instead, using groups $\nu_t+\nu_j=0\bmod M$ for that mark at the origin. Each selected diagonal band is still a union of whole projected rows, with all other rows at distance at least $d$ up to the stated displacements. In the time row $\nu_t=0$ only the origin receives all three positive shifts. It is isolated axially. Bound the other $N-1$ differences by 2, and use Cauchy for this one difference, gaining $C |t-t'|/\delta$. The slit argument gives a bound of order $C_{s,R}|t-t'|^{\theta^3/N}$ for the root in the fine upper limit. No uniform exponent in (28) is needed. This use of just one isolated copy is restricted to fixed-geometry compactness.

## 13. A derivative estimate and coherent frequency signs

Pass to an extraction in (27) on which $z(A)$ also has a limit $q>0$. Denote the analytic limit by $\Phi$. At real displacements the chessboard estimate is

$$
 |\Phi_A(x)|\le z(A)^{N-|\mathcal S|}
        \big[z(T_xA)\,z(T_{-x}A)\big]^{|\mathcal S|/2}.
$$

The two signs arise from the time-reflected rows. By log convexity between zero and a translation of size $d/8$ in either direction, using the bound one at those endpoints, we get on the real interval

$$
 \log|\Phi(x)/\Phi(0)|\le C N\log(1/q)\,|x|/d,
                       \qquad \Phi(0)=q^N .
 \tag{29}
$$

This is where working with the normalized seminorm in the large comparison box matters. A vanishing $q$ will require no derivative inequality.

Put $L_*=1+\log(1/q)+\Gamma/N$. I claim that

$$
       |\Phi'(0)|\le C d^{-1} N L_* \log(2N L_*)\,q^N .
 \tag{30}
$$

Rescale the analytic disk to the unit disk with fixed slack. The subharmonic function $\log|\Phi/\Phi(0)|$ is bounded above by $CNL_*$ there and by $CNL_* |x|$ on its real diameter. In the upper half-disk use the harmonic majorant given by an appropriate multiple of $N L_*$ times

$$
          \int_{-2}^2 |u|\,\frac{y}{(x-u)^2+y^2}\,du .
$$

On the diameter this has limiting value $\pi|x|$, and it has a positive minimum on the unit semicircle including the endpoint limits. At $|x+iy|\le r\le1/4$ it is at most $Cr\log(2/r)$, by splitting $|u|\le |x|+|u-x|$. Use the reflected majorant below. Choose $r=c/(N L_*\log(2N L_*))$ with small fixed $c$ and apply Cauchy. This proves (30).

Fix an axial translation interval of length $L=\delta/100$, centered at zero with endpoints rounded to an even number of fine steps. The new $L$ in §§13–14 is unrelated to the antipode. For any integer $k\ge2$ choose a real cutoff $\phi$ equal to one on $[-L/4,L/4]$, supported strictly inside $(-L/2,L/2)$ and satisfying

$$
        \|\phi^{(j)}\|_1\le L(C_1 k/L)^j,\qquad 0\le j\le k .
$$

For instance convolve $\mathbf1_{[-3L/8,3L/8]}$ with $k+3$ identical probability boxes of half-width $L/[16(k+3)]$. Differentiate a separate box for each derivative and use its total variation. This gives the indicated smoothness with one extra derivative. Use the same rescaled profile on the successive grids. Put $K_*=C_1 k/L$.

For an integer $n\ne0$ define $\Omega=2\pi n/L$ and, with $F_t=T_t F$,

$$
       A_j=\frac{a}{L K_*^j}\sum_t
                  e^{i\Omega t}\phi^{(j)}(t)F_t,
                         \qquad 0\le j\le k .
 \tag{31}
$$

Sum over the grid in this interval. Suppose $F$ is centered within radius $\delta/1000$, so all these tests fit the supports of §12. Their suprema are $\le1+o_a(1)$ for fixed $s,R,k,n$ by the Riemann sums of the absolute weights. The negligible normalization can be made first since $N$ is fixed in this limit.

Extract the finitely many $q_j=\lim z(A_j)$ and analytic limits of §12. Ordinary translation of $A_j$ has derivative in the sense of the limiting mesh formula

$$
                 -i\Omega A_j-K_* A_{j+1}\qquad(j<k).
$$

Indeed shift the weight in the sum backwards and Taylor-expand that fixed smooth weight. The difference quotient remainder in supremum norm tends to zero as the translation tends to zero after the mesh limit. This argument makes no continuity assumption on a bare cylinder. In the product first take $s,R,k,n$ fixed, so the finitely many remainders can be summed. Each spatially even copy with odd time index reverses the translation and also conjugates the factor $-i\Omega$. The two signs cancel. Every selected copy therefore has the **same** phase derivative. The remaining contributions each have modulus bounded by the chessboard inequality with one replacement. Hence, denoting the limit function of $A_j$ by $\Phi_j$,

$$
 \left|\Phi_j'(0)+i\Omega\,\frac N8 q_j^N\right|
            \le \frac N8 K_*\,q_j^{N-1} q_{j+1}.
 \tag{32}
$$

The derivative identification can equivalently be made by subsequence extraction of the finitely many single-replacement expectations before taking the difference quotient.

For $|n|\ge C_2\log(2N)$ and sufficiently large $s$, take

$$
            U=c_2\,\frac{|n|}{\log(2+N|n|)}
$$

with small enough $c_2>0$. If $q_j>e^{-U}$, (27) gives $L_*\le 2+U$, and (30) bounds the derivative in (32) by $\tfrac12|\Omega|(N/8)q_j^N$. To check constants, $|\Omega|d$ is a fixed positive multiple of $|n|$, and $(2+U)\log(2N(2+U))\le C\log(2N)+C c_2|n|$ after enlarging $C_2$. Thus either $q_j\le e^{-U}$ or

$$
                    q_j\le (C_3 k/|n|)\,q_{j+1}.
$$

For $|n|\ge 2 C_3k$ iteration gives the following normalized **root** bound,

$$
 \limsup_a z(A_0)\le
       \exp\!\left[-\frac{c_2 |n|}{\log(2+N|n|)}\right]
               + (C_3 k/|n|)^k .
 \tag{33}
$$

The use of the largest allowed derivative in the taper concerns a prescribed finite $k$ at that geometry. In particular (33) is not inferred from uniform factorial growth of the microscopic stress derivatives.

## 14. The frequency bound implies power-size continuation

Let $h=2b$ with additional fixed margin if needed, and take a real mesh combination $B=\sum_\ell c_\ell F_{t_\ell}$ with $0\le t_\ell\le2h$, $\sum|c_\ell|\le1$ and $\sum c_\ell t_\ell^v=0$ for $0\le v\le k$. Use $F$ of radius at most $b$ about the join. The choice of $d$ ensures $2h<L/4$ on the large tails. The following estimate holds for every fixed $\kappa>0$ with $k$ within one of $\kappa\log s$ and any prescribed finite $A>0$,

$$
                        \limsup_a z(B)\le C_{A,\kappa}s^{-A}.
 \tag{34}
$$

In this display the constants in the low-frequency split may depend on $A,\kappa$, while (33) is unchanged.

Use periodic Fourier reconstruction of $\phi(t)F_t$ on the interval of length $L$. At a fixed integer frequency $n$ its coefficient in the sign convention of (31) is $A_0$. To justify reconstruction in the varying cell spaces, first use the Fejér mean with fixed truncation $P$ on the fine cyclic grids. For more than $2P$ grid points its convolution weights are nonnegative, sum to one, and their sum outside any fixed neighborhood of zero is $O(1/P)$ as $P$ grows. By (28), the triangle inequality and the cutoff, the error in $z$ tends to zero uniformly in $t$ as $P\to\infty$ after the mesh upper limit at fixed $s,R,k$. The function is zero near the two endpoints, so wrapping causes no discontinuity. For the signed combination the same error bound applies by the unit $\ell^1$ constraint. This procedure only requires (33) at a **fixed** frequency before summing its upper bounds, and works for a changing number of mesh points or annihilating weights.

For $|n|\le n_0=\lfloor\epsilon kL/h\rfloor$ the Taylor remainder and (9) give

$$
 \left|\sum_\ell c_\ell e^{-2\pi i n t_\ell/L}\right|
                \le\frac{(4\pi |n|h/L)^{k+1}}{(k+1)!}
                \le (4\pi e\epsilon)^{k+1}.
$$

Use $z(A_0)\le1+o_a(1)$ here. There are $O_\kappa((\log s)^3)$ such terms. Choose a sufficiently small fixed $\epsilon$ to obtain any required power of $s^{-1}$ from their sum. For $|n|>n_0$ use just the unit bound on the signed coefficient. Now $n_0\asymp_{\epsilon,\kappa}(\log s)^3$ and $\log(2N)=O(\log s)$. Both sums in (33) beyond $n_0$ are smaller than every inverse power of $s$. For the exponential term one can use

$$
 \frac{|n|}{\log(2+N|n|)}
         \ \ge\ c\min\left(\frac{|n|}{\log(2N)},\sqrt{|n|}\right)
$$

and sum the two exponential tails. For the other term compare to the integral of $x^{-k}$. This proves (34).

Finally apply (26) to $B$ and use the exact finite-dimensional duality of uniform distance to the space of polynomials of degree at most $k$. On the real mesh in $[0,2h]$, $f(t)=(Q-\omega_R)F_t$ is within

$$
             C_{A,\kappa}s^{-A}+C(d^3s^{-\alpha})^{1/2}+o_a(1)
$$

of such a polynomial. On $[h,2h]$ the whole pattern is inside an ordinary marginal, where $f=0$. The supremum of the approximating polynomial on that half interval is at most its mesh supremum times $1+o_a(1)$ by the Markov derivative inequality at fixed degree and fixed geometry. The Chebyshev bound for continuation to zero is at most $\exp(k\,\operatorname{arcosh}3)$, as in [short bridge §4](../bridge-locality.md#4-quantitative-continuation-across-the-join). Since $(d^3s^{-\alpha})^{1/2}\le C s^{-(\alpha-3\gamma)/2}(1+\log s)^3$, choose $\kappa$ so small that $\eta+\kappa\operatorname{arcosh}3<(\alpha-3\gamma)/2$ and take $A$ sufficiently large. This proves (25). All cylinder bounds were uniform in the raw test at each indicated geometry. For an ungauged test one can average all incident site gauges on the relevant local links, since both laws use the same local gauge symmetries including the common one on the join.

The physical implication is a direct local estimate on growing **raw** regions, so interaction transmitted through a nonlocal conditional drift has not been dropped from the observation. The permitted power is small. This calculation neither controls a raw region of full transverse size $R$ nor bounds the common information of arbitrary measurements of several widely separated growing regions at once. It supplies no positive invariant-mass edge.

## 15. A larger power by paying only for the two short bands

One can improve (25) to

$$
 \boxed{\quad 0\le\gamma<(1+\alpha)/4,\qquad
                   0<\eta<(1+\alpha-4\gamma)/2 .\quad}
 \tag{35}
$$

This uses the original pressure input and the elementary entropy slope of [stopped purity §2](../stopped-purity.md#2-thickening-both-slices-costs-little-on-the-exchanged-circle), attributed there to Magicalliuning. The additional factor comes from retaining short bands and using the transfer many times in the **time** direction as well as packing in space.

Use the same $d,D,M,N$ as in §11 with $d$ rounded to an even number of fine steps. Thus $D\asymp s$, and $d=o(s)$ under (35). Put $l=d/2$. Consider the two **entire** adjacent bands of length $l$ about zero, including their common raw layer. Denote the positive band by $U$. In the original law write

$$
               \Phi(t)=\mathbb E_R\log p_t(X_0,X_t).
$$

For $l<t<R$ the bridge densities give exactly

$$
 I_R(U;X_t\mid X_0)=
        \Phi(t-l)-\Phi(t)-\Phi(R-l)+\Phi(R).
 \tag{36}
$$

The likelihood ratio at the four relevant arguments is
$p_{t-l}(X_l,X_t)p_R(X_0,X_0)/(p_t(X_0,X_t)p_{R-l}(X_l,X_0))$.
All link observations inside $U$ have the same conditional kernels given its endpoint slices. The function $\Phi$ is decreasing and convex on the mesh. The entropy comparison $\Phi(v)-\Phi(R-v)\le g(2v)-g(R)$ for $v\le R/2$ follows by comparison with the normalized $p_v^2$ law. For $t=s$ choose $v$ within a mesh of $s/2$, and for $t=R-l$ choose $v$ near $R/4$ and bound the slopes at $t-l$ by an earlier slope near $R/2$. The secant comparison for these decreasing convex functions gives

$$
 \limsup_a I_R(U;X_t\mid X_0)
        \le C l R^3 s^{-1-\alpha}
           \qquad(t=s,\ R-l).
 \tag{37}
$$

For $t=s$ this uses $v<t-l\le R-v$ and $t-l-v\gtrsim s$. In the case $t=R-l$ the difference between $\Phi(R/4)$ and $\Phi(R/2)$ is bounded by the difference between $\Phi(R/4)$ and $\Phi(3R/4)$. Only the same pressure saving on times comparable with $s$ or $R$ occurs.

Write $P$ for either $Q_s$ or the original $\omega_R$, restricted to the two bands. Given $X_0$, the independent-circle law $Q_\circ$ on these bands is the product of their common one-arm marginals. Thus $D_{\rm KL}(P\|Q_\circ)$ equals the conditional mutual information between the two bands under $P$. Under $Q_s$ the bands are conditionally independent given $(X_0,X_s)$. Under the original law they are independent given $(X_0,X_{R-l})$ by slab separation. The distribution of $(U,X_0,X_t)$ in each comparison is the original one for the appropriate $t$. Data processing and (37) prove

$$
                 \limsup_a D_{\rm KL}(P\|Q_\circ)
                        \le C l R^3 s^{-1-\alpha}.
 \tag{38}
$$

Neither an entropy lower bound nor the reverse relative entropy is being used.

For $H\ge0$ on these bands let $K_H$ be the inserted open kernel on their total width $d$, in the Perron-normalized representation. As in [one slice (3)](../one-slice.md#comparing-two-conditionally-independent-circles), bound the two factors $p_{R-l}(u,x)$ and $p_{R-l}(x,v)$ by the square roots of $p_{R-d}(u,u)p_R(x,x)$ and $p_R(x,x)p_{R-d}(v,v)$ respectively. The denominator at $x$ cancels. Pair the resulting outside weights using the **operator norm** of $K_H$. Both outside vectors have squared norm $Z(R-d)$. Therefore for $m=2\lfloor R/(2d)\rfloor$,

$$
 \begin{split}
 Q_\circ H &\le e^{g(R-d)-g(R)}\|K_H\|_{\rm op}\\
 &\le e^{g(R-d)-g(R)+g(md)/m}
     \left[\omega_{md}\left(\prod_{\nu=1}^m H_\nu\right)\right]^{1/m}.
 \end{split}
 \tag{39}
$$

Here $\omega_{md}$ has time side $md$ and spatial side $R$, and $H_\nu$ are the alternating time reflections. The last line is the Schatten $m$-norm with the two inserted slabs paired in the trace. By convexity of $g$ and the pressure saving at $R/2$, the log cost in (39) is $O(d R^{2-\alpha})$ on the fine upper limits. In particular there is no unsubtracted half-purity cost of order $R^{3-\alpha}$.

Now choose $H=\exp(\xi\sum_x B_x)$ for at least $N_x\ge c(R/d)^3$ spatial translates of the signed cell $B$ of §14. The entropy inequality gives

$$
       \xi N_x P B\le D_{\rm KL}(P\|Q_\circ)+\log Q_\circ H .
$$

Expand (39) and use §2 on the $mN_x$ cells, with the comparison stopping at $D$. The unused-strip price $O(R^{3-\alpha})$ occurs once **inside** the $1/m$ power. The scalar correction per occupied cell is $\exp(O(d^4D^{-1-\alpha}))=1+o_s(1)$ by (35). The reflected cells have the same seminorm. Thus after division and the corresponding test with $-B$, for $0<\xi\le1/2$,

$$
 |P B|\le C z(B)+C\left[\xi+
                      \frac{d^4s^{-1-\alpha}}{\xi}\right]+o_a(1).
 \tag{40}
$$

The same estimate holds directly for $P=Q_\circ$. All the tested translates and the signed sums fit in the two bands, including the displacement range in §14. Choose $\xi=(d^4s^{-1-\alpha})^{1/2}$. The comparison-cube bound (27) still has $\Gamma/N=o_s(1)$ under (35). Thus the entire proof in §§12–14 applies with the error of (40) replacing the one in (26). The polynomial extension loss is absorbed by taking $\kappa>0$ with $\eta+\kappa\operatorname{arcosh}3<(1+\alpha-4\gamma)/2$. This proves (35) for the actual raw patch.

In particular for a fixed patch the exponent may approach $(1+\alpha)/2$, and even for growing side $s^{1/4}$ the exponent $\alpha/2$ can be approached under the pressure hypothesis. The proof uses the entropy slope for a full band. Obtaining the stronger rate for a potential joint signal with arbitrarily many remote pins is a different question.

**Short proof for a fixed patch.** One can dispense with §§11–14 in the fixed-size application. Use (36)–(39) with a large **fixed** $d$ and reduce the spatial and temporal replications all the way to $2d$ by §2. The scalar correction per occupied cell is then a fixed number bounded by $\exp(d^4 C_*)$, so (40) holds with constants depending on $d$ and the root (3). Use §4 on the whole rigid test, with no second factor. Since the isolated marked copy has an axial disk of radius $c d$ for an absolute $c>0$, Taylor approximation on the fixed translation interval of half-width $h$ has ratio at most $C h/d$. The three slit applications and the sixteenth root give an exponent $\theta^3\log(d/(Ch))/16$ per annihilated order, which can be made arbitrarily large by first fixing $d$ sufficiently large. Polynomial approximation duality and the one-sided Chebyshev bound of [short bridge §4](../bridge-locality.md#4-quantitative-continuation-across-the-join) now give every exponent below $(1+\alpha)/2$. The scalar correction is held fixed as $s$ grows. This version works for all $s\le R/2$ tending to infinity and never uses $4s-R>0$.

## 16. A rectangular patch with fixed or slowly growing normal depth

The cost in (35) can be made proportional to the actual normal depth of a patch instead of its largest tangential radius. Assume tangential radii at most $b_x$, normal radius at most $b_t$, and

$$
 1\le b_t\le b_x,\quad b_x\le s^{\gamma_x},\quad b_t\le s^{\gamma_t},
 \qquad 0\le\gamma_t\le\gamma_x,\qquad
                   3\gamma_x+\gamma_t<1+\alpha .
$$

Then the estimate (25) on that rectangular patch holds with

$$
                         0<\eta<(1+\alpha-3\gamma_x-\gamma_t)/2.
 \tag{41}
$$

In particular the tangential radius may grow as $s^{1/3}$ at fixed normal depth under the assumed pressure saving. The improvement uses several short temporal slots in each large reflection cell. I give the details because a separate small error for just one slot would not suffice after expanding the exponential.

Let $d_t=C(1+b_t)(1+\log s)^2$ rounded to an even number of fine steps, $J=\lceil(1+b_x)/(1+b_t)\rceil$, and $d=C_0 J d_t$ with a fixed even $C_0$ large enough, say $10^9$. Keep $D=M d\asymp s$ and the $N=M^4$ comparison cells of §11. Here $N$ refers to the comparison box, independent of the number of copies in the first packing. Keep $\delta=d/10^4$. Center a run of $J$ consecutive time intervals of width $d_t$ in the middle of a cell. In each slot allow a bounded factor with temporal radius at most $d_t/8$ about its center and all tangential coordinates within $\delta/1000$ of the common center. Rounding the centers by a mesh is harmless. This entire product fits the small central support requirement of §12.

For one slot write $B_r$ for the combination used in (34), with $h=2b_t$ and $k$ within one of $\kappa\log s$ for prescribed $\kappa>0$. It can be translated and reflected to its slot. Allow distinct bounded tests, or their reflected and conjugated versions in each slot. All other slots can carry arbitrary factors of supremum at most one with the stated support. If $q$ of the slots carry such first powers $B_r$, the required uniform estimate for the product $A$ is

$$
              \limsup_a z(A)\le e^{\Gamma/N}\,(C_{A_0,\kappa}s^{-A_0})^q
                \quad\text{for every fixed }A_0>0 .
 \tag{42}
$$

Here and below $\Gamma=C D^{3-\alpha}$ may be enlarged by a fixed constant. In this geometry $\Gamma/N$ need not be small. For $q=0$ use just $z(A)\le1$.

### A simultaneous derivative for any subset of the slots

Use the periodic interval $L=d_t/1000$ in (31) separately at each active slot, centered on its own time placement. This interval covers the required translates on the large tails. The derivatives and the product Fourier sums in the proof refer to the **local** time coordinate of each slot. A time-reflected slot may have its Fourier sign reversed. The variables below include either sign.

The proof of §12 gives a uniform analytic limit with bound $C e^\Gamma$ and radius $c d_t$ when a chosen subset of slots is moved by $e_r w$ in the spatially even copies, $e_r\in\{1,-1\}$ individually prescribed. In the other copies move nothing. Indeed the diagonal shifts move each entire cell product as before. In the axially isolated group of each row take separate bands of width $d_t/2$ about the slot centers. The intervening blank gaps preserve positive real parts for $|w|<c' d_t$ even if neighboring slots move oppositely. The other copies lie outside the long margin around the entire selected group. All band lengths are below a quarter of the total length, and the same Schatten trace proof works. Undo the diagonal shifts by testing polynomials in the single variable $w$. The scaled slit geometries are unchanged. Likewise (28) applies to translation of just one factor in this product, uniformly in the other bounded factors at fixed $s,R$. Isolate one entire cell first and then one slot in its free interval.

Fix a nonempty collection of active slot indices $r$ with frequencies satisfying $|n_r|>n_0=\lfloor\epsilon kL/h\rfloor$. Use the normalized tapered derivatives $A_{r,j_r}$ of (31), for $0\le j_r\le k$. Allow each one a further displacement $u_r$ with $|u_r|\le H=d_t/32$. All supports stay inside the allowed central parts of the slots. Write $q(\mathbf j,\mathbf u)$ for a subsequential limit of the seminorm of the whole product with these factors and any permitted bounded spectators. The dependence on $\mathbf u$ is continuous, uniformly on the compact ranges at each fixed $s,R$ and finite set of frequencies and orders. Indeed the translated smooth sampling weights have a uniform modulus in their discrete $\ell^1$ norm. For the other fixed slots only boundedness is required. The same compactness gives simultaneous limits for all the finitely many derivative choices.

I claim for a large fixed constant $C_4$ that

$$
 q(\mathbf j,\mathbf u)\le
 \exp\left[\Gamma/N-\sum_r W_r(1-2|u_r|/H)\right],
 \qquad W_r=(k-j_r)\log\frac{|n_r|}{C_4 k}.
 \tag{43}
$$

Here $W_r$ is positive whenever $j_r<k$ on the large tails. Use induction on $\sum_r(k-j_r)$. At zero the supremum bound suffices. Slots with $j_r=k$ can always be treated as bounded spectators. A violation cannot occur on a face $|u_r|\ge H/2$ for an active slot, since dropping it to the spectators gives the stronger claim by induction. This use of the induction permits arbitrary bounded spectators in the other slots.

If there is a violation, maximize the ratio of the two sides over $\mathbf u$, and denote the maximizing seminorm by $q_*>0$. Put $W=\sum_r W_r$ over the remaining active slots. Necessarily $\Gamma/N<W$ since $q_*\le1$. Also $\log(1/q_*)\le W$. Choose $e_r=\operatorname{sign}n_r$. For the analytic motion above, the real-axis chessboard inequality uses the two products at shifts $\mathbf u\pm\mathbf e x$, each to the power $N/16$, and the unchanged copies. Maximality gives the relative bound

$$
             \log|\Phi(x)/\Phi(0)|\le C N W |x|/d_t
$$

on a fixed small fraction of $d_t$, with $\Phi(0)=q_*^N$. This argument replaces log convexity for a motion of several separate parts of one cell. The half-disk proof of (30) therefore bounds the derivative in modulus by

$$
             C N(1+W)\log(2N(1+W))q_*^N/d_t .
$$

If the number of active slots is $q'$, let $\bar n=\sum_r |n_r|/q'$. By concavity of log,

$$
      W\le k q'\log(\bar n/(C_4k)),\qquad \bar n\ge n_0 .
$$

We have $q'\le J$, $\log(NJ)=O(\log s)$, $k\asymp\log s$, and $n_0\asymp_{\epsilon,\kappa}(\log s)^3$. Consequently $(1+W)\log(2N(1+W))/\sum_r|n_r|=o_s(1)$ uniformly, including arbitrarily large individual frequencies. To see the uniformity, bound the quotient by a constant times $(1+k\log\bar n)(\log s+\log(2+\log\bar n))/\bar n$, decreasing on the indicated large tail. Thus the derivative costs less than half the coherent phase contribution $(N/8)(2\pi/L)\sum_r|n_r|\,q_*^N$.

Differentiating exactly as in (32), the terms from the tapers then give

$$
 q_* \le \frac{C_5 k}{\sum_r |n_r|}
                    \sum_r q(\mathbf j+\mathbf1_r,\mathbf u).
$$

Each summand on the right is bounded by the right side of (43) at the maximum times $|n_r|/(C_4 k)$, by the induction hypothesis. This contradicts the violation when $C_4>C_5$. All real weights and frequencies were fixed before the mesh limit, and the constants in the final bound are uniform in their choices. This proves (43).

Set $\mathbf j=\mathbf u=0$. Each high-frequency slot now contributes $(C_4 k/|n_r|)^k$. Reconstruct the $q$ signed combinations as in §14, using Fejér means first at each fixed geometry. A telescoping of the products and the one-slot continuity after (42) justify this step, since all other Fejér averages are themselves uniformly bounded. Each low-frequency slot is treated as an arbitrary bounded spectator after its scalar annihilator coefficient is removed. Its sum costs $O(n_0)(4\pi e\epsilon)^{k+1}$. The high-frequency absolute sum costs at most $2\sum_{n>n_0}(C_4 k/n)^k$. Multiply these bounds by expanding the choice between low and high in each slot. The factor $e^{\Gamma/N}$ is paid **once per cell** by (43). Choosing $\epsilon$ sufficiently small proves (42).

## 17. Packing the short normal intervals

Use (38) with $l=d_t/2$ and (39) with a temporal exponent

$$
          m=2 C_0 J\lfloor R/(2d)\rfloor .
$$

Thus the total repeated time $m d_t$ is at least $R-2d$ and the scalar and trace cost in (39) is $O(d_tR^{2-\alpha})$. The kernel has width $d_t$. There are $N_x\ge c(R/d)^3$ spatial translates with spacing at least $d$ as before. Use the exponential of $\xi$ times their sum for the signed test in this short band.

In the resulting repeated trace group successive intervals into periods of $C_0 J$ slots. Color each period by $C_0$ colors, giving each color a single run of $J$ consecutive slots. Apply ordinary Hölder to these colors with exponent $C_0$. For any one color, translate the temporal origin of the tiling so each run is centered in its own $d$-interval. This leaves the clearance assumed in §16. The exponential parameter for that color is now $C_0\xi$. Expanding it, a power one at any slot has the reduction from (42), and a higher power is a bounded spectator. The number of cells in this color is $N_x m/(C_0J)$.

Apply (4) with shortening stopped at $D$ as in §11. Charge the scalar $d^4(q_{\rm cube}(D)-q_R)$ and the log price $\Gamma/N$ of (42) to **every cell including an empty one**. Their sum per cell is $O(d^4 s^{-1-\alpha})$. In a single color the remaining series bound per slot is

$$
           1+C_0\xi\,C_{A_0,\kappa}s^{-A_0}
                     +e^{C_0\xi}-1-C_0\xi .
$$

This series evaluation is valid on the fine upper limits. At fixed geometry the power choices in the finitely many slots can first be truncated, with the remaining tails bounded by the ordinary supremum series for the positive trace law. Equivalently (42) is uniform for all bounded choices of the spectator powers. After taking the color Hölder mean, logarithm and the $1/m$ factor from (39), the charge per original spatial translate is bounded by

$$
 C d^4 s^{-1-\alpha}/J + C(\xi s^{-A_0}+\xi^2)
      \le C d^3 d_t s^{-1-\alpha}+C(\xi s^{-A_0}+\xi^2)
$$

for $C_0\xi\le1$. The unused-strip price $O(R^{3-\alpha})$ divided by $mN_x$ is bounded by the same first term. The relative entropy (38) divided by $N_x$ is also of that order. Hence for either law in (38), or $Q_\circ$, the absolute signed expectation on the mesh upper limits is bounded by

$$
                       C\left(s^{-A_0}+\xi+
                              \frac{d^3d_t s^{-1-\alpha}}{\xi}\right).
$$

Choose $\xi=(d^3d_t s^{-1-\alpha})^{1/2}$ and use the polynomial extension of §14 with $\kappa\operatorname{arcosh}3<(1+\alpha-3\gamma_x-\gamma_t)/2-\eta$. The power of $\log s$ from the widths is absorbed by the strict inequality. This proves (41). The price is now determined by the volume of the rectangular box up to these logarithms. A conditional-information assertion for the same growing box would require a separate estimate of the alphabet dependence.

## 18. Checks on the geometric and analytic limits

The following points apply also to the variants below.

* All transferred expectations with insertions use the full oriented-link law. A bounded raw test on a prescribed set can be averaged over its incident site gauges without enlarging that link set. At zero the two arms have the same transformation at a vertex. There is only one gauge projection for each shared layer. Periodic temporal gauge is never imposed on a closed loop.
* A gap between projection bands is measured on the lifted time coordinate, modulo the axial or diagonal period as appropriate. In the diagonal case it is $u=t+x_j$ modulo $D$ with a shift of $D$ in $v=t-x_j$ at the cut. In using (7) keep the cut in a blank arc, lift each moving band once, and place all its boundary steps in one parity class of $u/a$. Rounding either end by at most two mesh steps preserves the specified clearances. Real translations by $a(e_t+e_j)$ then move between the identical Hilbert sections. The two inserted kernels are held fixed while the intervening powers vary. With more bands apply the same rule to every gap, changing its exponent by the difference of the two neighboring displacements. Their sum does not change, even when two neighboring displacements have opposite signs.
* The powers of $K$ act as zero on its null space throughout every open domain with positive real gaps. On the positive spectrum they are the usual powers with real logarithms. The axial and two-half-step diagonal operators are Hilbert–Schmidt or better. On every smaller disk the real parts of the blank exponents exceed two on sufficiently fine meshes. The sum of the spectral powers and its derivative series converge in trace norm there, using the extra positive power to absorb powers of the logarithm. The norm inequalities for inserted operators follow from **pointwise kernel** domination in alternating even traces. They require no operator order between noncommuting kernels. There is no inverse on a zero mode.
* The comparison count $M$ can be chosen with $3s/5<Md<4s/5$ before rounding, since $d/s\to0$. At each fixed geometry $M,N$ stay fixed as the mesh decreases, though they can be arbitrarily large on later geometries. If a rounded count of occupied bands has more than one limit, extract the finitely many alternatives at that geometry. Constants in (27), (30) and (43) do not depend on these counts except through the displayed $N,\Gamma$ and logarithms. No convergence speed on the very small exponent in (28) is used. At fixed $s,R$ the number of copies and slots is finite when passing to the Fejér limit. The frequency-tail estimates, rather than a rate for the mesh approximation to a growing trigonometric polynomial, give the uniform bounds for subsequent larger $s$.
* For (43), all inactive slots may be fixed first. A violation for changing mesh data survives on a subsequence with the active translated products converging in their scalar seminorms, uniformly on the compact displacement box. This uses Lipschitz bounds for the translated smooth weights at the fixed frequencies and orders. Each product differs from the old one by a telescoping sum, with the other factors bounded by $1+o_a(1)$. Choose the maximizer on this limiting box. Approximate it by mesh displacements and extract the analytic function of the additional common motion. The signs in (32) still agree when a slot is itself reflected before replication. Its initial frequency is then chosen in its actual slot coordinate. In the odd time rows one displacement sign and one conjugation are introduced by replication, so its contribution after multiplying by $e_r$ is $-i\,2\pi |n_r|/L$ in both kinds of rows. The terms in which a taper is differentiated are bounded in modulus by the replacement seminorms. None needs a sign. If a slot is dropped at the boundary of the maximizing box, it is retained as a fixed bounded spectator, with its supporting interval unchanged.
* The pressure estimate for an intermediate box of comparable sides involves the real log partition, with the original coupling. In the geometric comparisons the scalar price divided by the number of comparison cells is bounded by the volume of a cell times $C s^{-1-\alpha}$. If this is large, (43) allows exactly this log price **before** charging the small factors. Ignoring the price on a dense set of empty cells would not justify a small parameter expansion. In (40) the single band already has a price tending to zero. In (41) one instead uses the identity $d=C_0 J d_t$ to pay it over the $J$ short slots.

### Explicit check of the short-band entropy argument

For $l=o(s)$, $s\le R/2$ and $v$ within a mesh of $s/2$, the grid slope formula in (36) gives

$$
 I(U;X_s\mid X_0)\le
   \frac{l}{s-l-v}[\Phi(v)-\Phi(R-v)]
 \le \frac{l}{s-l-v}[g(2v)-g(R)].
$$

For $t=R-l$ use $v$ near $R/4$, replace $s-l-v$ by $R/2-v$ and compare the slopes on $[R-2l,R-l]$ to those on $[v,R/2]$. At the complementary position $R-l$ under the original circle the left band includes the cut itself. Conditional on $X_0$ and this cut, its remaining variables are separated from the right band. Thus (38) applies without excluding the observed endpoints. In (39) the two outside norm factors multiply to $e^{g(R-d)}$ and the remaining normalization is $e^{-g(R)}$. For $d<R/4$,

$$
       g(R-d)-g(R)\le\frac{d}{R-d-R/2}g(R/2).
$$

For either repeated time $m d$ or $m d_t$ in §§15 and 17 one has $g(m d_t)\le g(R/2)$ when the shorter slot is being used, and likewise with $d$ in §15. The cost $g(R/2)/m$ is $O(d_tR^{2-\alpha})$ for §17 and $O(dR^{2-\alpha})$ for §15. In particular the fourth-volume factor in (40) comes with the **extra inverse power of the separation**. The estimates compare probabilities on local bands of the two-arm laws. They impose no spectral lower bound on sectors of the Wilson transfer.

## 19. Unequal tangential radii

One need not pay the largest tangential radius in every direction. With tangential axes reordered, let

$$
 1\le b_t\le b_3\le b_2\le b_1,\qquad
 b_\mu\le s^{\gamma_\mu},\qquad \gamma_1<1,\qquad
                 \gamma_t+\gamma_1+\gamma_2+\gamma_3<1+\alpha .
$$

Order the upper exponents correspondingly. The same direct patch estimate as (25) holds with

$$
 \boxed{\qquad
             0<\eta<\tfrac12(1+\alpha-\gamma_t-\gamma_1-\gamma_2-\gamma_3).
       \qquad}
 \tag{44}
$$

If a tangential radius is shorter than the normal one it can be enlarged to the normal one in this sufficient condition. Here are details of the arithmetical placement, since simply changing the periods of three axes in a diagonal transfer could change its twist.

Set $d_4=d_t$ as in §16. Choose lengths $d_1,d_2,d_3$ successively from $3$ to $1$, such that $d_j/d_{j+1}=P g_j$ with $P$ a large fixed even integer, say $10^{12}$, and $g_j$ a positive odd integer. Take the smallest such $g_j$ with $g_j d_{j+1}\ge C(1+b_j)(1+\log s)^2$. Choose the ratios first on the limiting physical widths and use the exact same integer ratios on the grids. Since there are only three steps and the target widths are ordered, $d_j\asymp(1+b_j)(1+\log s)^2$ with absolute constant factors. In particular $d_1=o(s)$. The **cell** has temporal width $d_1$ and tangential widths $d_1,d_2,d_3$. The comparison **torus** is still a cube of side $D=M d_1\asymp s$, with $M$ divisible by 16. Thus all cell counts are even. Use the rectangular version of the chessboard inequality, proved by the same axis-by-axis duplication, on

$$
       N=(D/d_1)^2(D/d_2)(D/d_3)
$$

cells. The raw scalar correction per cell and the analytic log price per cell are at most $C d_1^2d_2d_3 s^{-1-\alpha}$.

### Placing the time slots

Take $m=2(d_1/d_t)\lfloor R/(2d_1)\rfloor$ short time repeats in (39). In each interval of width $d_1$ index the slots by digits $0\le n_j<Pg_j$ with consecutive strides $d_{j+1}$, so their times have the form $\sum_j n_j d_{j+1}$ up to a common origin. Color each digit by its quotient on division by $g_j$. Hölder on the resulting $P^3$ colors leaves

$$
                   J=g_1g_2g_3=\frac{d_1}{P^3 d_t}
$$

slots per temporal cell and color. The change in the exponential parameter by $P^3$ is a fixed constant factor. Center each retained color separately by a translation of the time tiling. The resulting slot centers in row $k$ have times

$$
             \tau=(k+\tfrac12)d_1+\sum_{j=1}^3 m_j d_{j+1},
              \qquad |m_j|\le(g_j-1)/2,\quad m_j\in\mathbb Z .
 \tag{45}
$$

This set is invariant under reflection in the row center. For each $j$ the center time can be written as $d_1/2+q_j d_j+e_j'$ with $q_j$ integral and $|e_j'|\le 2d_j/P$. Indeed the terms from digits of index below $j$ and the row shift are multiples of $d_j$, and the rest have the stated geometric sum. Slots in a given row are separated by at least $d_t$. The short factors and their allowed time shifts take up only the middle quarter of their own slots.

### Opening mixed bands

Index a spatial center by $\nu_j$, with coordinate $(\nu_j+1/2)d_j$ on axis $j$. For each slot separately choose the three diagonal translations with membership

$$
       q_j+\nu_j=0\bmod 2,\qquad
       w_j(e_t+e_j),\qquad \delta_j=d_j/10^4 .
 \tag{46}
$$

These are movements of whole measured factors in each slot. To use the final axial transfer choose the positive shifts in the sets

$$
 E_j=\left\{w\in[\delta_j,2\delta_j]:
       \ \operatorname{dist}(w,2d_h\mathbb Z)\le 10^{-7}d_h
                                      \ \text{for all } h>j,\ h\le3\right\}.
 \tag{47}
$$

The modular constraints on the earlier, larger movements keep each subsequent projection band in its assigned parity. Each set has length at least $c\delta_j$ with a fixed $c>0$, even with the inequalities made twice as strict and the outer interval shortened to $[5\delta_j/4,7\delta_j/4]$. For example, retain the intervals of radius $10^{-7}d_{j+1}/2$ about the interior points of $2d_{j+1}\mathbb Z$ and then do the same inside each retained interval at $d_{j+2}$ if necessary. The ratios are at least $P$, so the loss from endpoint intervals is a fixed small fraction at each of the at most two refinements.

At step $j$ the larger displacements are fixed on the real sets (47), and the smaller ones may be zero or on their respective sets. In $u_j=t+x_j$ every factor is in a narrow band around

$$
                 d_1/2+d_j/2 + m d_j,\qquad
                              m\equiv q_j+\nu_j \pmod 2 .
$$

Indeed the unshifted error consists of $e_j'$, the short slot and the spatial support of radius at most $b_j$ centered on its cell. Earlier diagonal displacements in time, when present, are within $10^{-7}d_j$ of even multiples of $d_j$. The later displacements are at most $2\sum_{h>j}\delta_h$. The extra axial motions used for (43) have size at most a small fraction of $d_t$. The total error is below $d_j/100$ with the above constants. Thus the alternating projected rows have analytic common motion in $|w_j|<5\delta_j$ by the same occupied-band estimates of §12. A gap is always taken on the actual comparison cube, so the diagonal half-translation is unchanged.

With the positive choices (47), every spatially even copy of a slot is isolated axially from all different slots and all copies with a different spatial parity, up to other spatially even copies of the very same time slot. To verify this compare a selected copy with any competitor, in order $j=1,2,3$.
If all earlier time bins $q_h$ and spatial parities agree, the earlier motions are identical. At the first scale with distinct time bins the two times are at least $d_j-4d_j/P$ apart before the motions at that and finer scales, on the time circle. This dominates their total remaining shift. Here bin indices are read modulo $D/d_j$, an even integer. If the bins agree but the spatial parities differ, just one copy receives the shift in (46), hence the new separation is at least $\delta_j-4d_j/P-2\sum_{h>j}\delta_h$. This is much larger than $d_t$. If all three bins and parities agree, the shifts are identical and distinct original slot centers are still at least $d_t$ apart. The selected slot supports, including the permitted extra motions, therefore admit the separate axial bands used in (43). Group the other occupied positions into stationary bands between these moving ones. The centers (45) lie in the central part of their $d_1$ row, as do the shifted positions, so no band needs a length approaching a quarter of the total period.

For the compactness assertion (28) for a single slot factor, select just the projected row containing one designated copy at each of the three scales, instead of its full parity class. At each step the earlier displacements are fixed. The chosen row is determined before varying the current and later displacements. At the first equal-bin scale with a different spatial index, the competitor is in a different projected row because the earlier displacements were identical. The selected copy therefore receives the corresponding separating shift. The previous argument applies with specific indices instead of parities. Only this compactness step at fixed geometry uses one isolated copy.

In reversing the three shifts one needs a uniform two-constants estimate for the sets $E_j$. Scale each disk by $\delta_j$. The smallness estimate at real mesh points extends to the stricter sets above with a vanishing error by Cauchy, at fixed geometry. In the upper half-disk of radius four, the harmonic measure of a real subset of $[1,2]$ of length at least $c$ is bounded below by a positive constant on a closed arc about $i$ of the unit circle. This follows from the positive continuous Poisson density there on the indicated diameter interval, or by the half-disk Green function. Apply the two-constants inequality there, then the subharmonic mean inequality on the unit circle for the value at zero. This supplies a fixed positive exponent, independent of the number of short real intervals in (47). Apply it first in $w_3$, then in $w_2$, then in $w_1$. Only real choices of earlier displacements are used. In particular the row assignment for the one-copy argument need not extend as a function of complex values of an earlier shift.

This gives the analytic motion required in (43) with radius $c_0 d_t$ and bound $C e^\Gamma$, where $\Gamma=C D^{3-\alpha}$. Both the weighted maximization and the Fourier proof of (42) now apply verbatim with these rectangular counts. There are $N_x\gtrsim R^3/(d_1d_2d_3)$ spatial translates. The entropy and unused-band costs divided by $N_x$ after the temporal root are $O(d_1d_2d_3d_t s^{-1-\alpha})$. The once-per-cell price divided by $J$ has the same order, since $d_1/J=P^3d_t$. The proof of §17 gives the error $(d_1d_2d_3d_t s^{-1-\alpha})^{1/2}$ before the arbitrarily small exponent loss in polynomial continuation. This proves (44).

## 20. A whole winding direction

If one spatial coordinate is observed throughout its period, leave it as a spectator in every comparison. For clarity let the other two tangent radii and the normal radius all be at most $b\le s^\gamma$, $b\ge1$. Suppose $R\le C s^{1+\epsilon_0}$, $0\le\epsilon_0<\alpha$. Then the direct total variation estimate of (25) on this winding strip holds with

$$
                 3\gamma<\alpha-\epsilon_0,\qquad
                  0<\eta<(\alpha-\epsilon_0-3\gamma)/2 .
 \tag{48}
$$

In particular at $s$ a fixed fraction of $R$ this includes the entire unmodified links of a strip winding once, with bounded thickness in three coordinates. All tests may depend on the mesh. The exponent is small.

Use $d=C(1+b)(1+\log s)^2$ from §11 in only the three short coordinates. The comparison torus has lengths $D,D,D,R$, $D=M d\asymp s$, and $N=M^3$ cells. The uncut coordinate is tangent to the normal axis, the other two axes and both diagonal reflections used. It is never reflected or shortened. In place of three groups in §12, use the two groups defined by the short spatial parities. The common shift then selects $N/4$ copies. All selected copies have even parity in the two reflected spatial directions, so (32) has the identical sign with $N/4$ in place of $N/8$. The single-copy compactness argument likewise uses just two projected rows. The trace normalization by $q_{\rm cube}(D/8)$ is valid because the spectator length is larger than $D/8$. This gives

$$
       \Gamma\le C R D^{2-\alpha},\qquad
       \Gamma/N\le C R d^3 s^{-1-\alpha}=o_s(1).
$$

The common scalar in the shortened boxes obeys the same per-cell bound. The number of spatial translates is now at least $c(R/d)^2$. Repeating §15 gives $(R d^3 s^{-1-\alpha})^{1/2}$ before the arbitrarily small polynomial continuation loss, proving (48). No cross-section was held fixed in native units.

For example, the normalized trace of a spatial Wilson line winding around that coordinate has supremum at most one. Its prediction may be taken on the whole layer and both endpoints may be completely raw. The same estimate applies to an arbitrary bounded joint reading of this line, nearby short loops and every other link in the strip. A center transformation leaves the action invariant, and the line itself carries center charge. Center-invariant products and other neutral readings satisfy the very same estimate. This gives an absolute bound on the improvement in conditional prediction. A small or vanishing bare overlap would prevent using it as a relative estimate for a flux energy. It gives no constraint on the energy of an unobserved neutral state by considering the center sectors alone.

## 21. Stress response at logarithmically growing preparation depth

The higher-moment estimate and the direct total variation estimate have a useful joint application. The local Gibbs substitution here was suggested by the YM Codex analysis, who records the raw exterior moment estimate in [the source check §5](bridge-markers.md). Use the same strengthened hypotheses as in §§6–10 for the literal version. For a fixed clearance $r>0$ the consequence needed is

$$
          \sup_{n,R}\|\mathbb E[O_n\mid V_r]\|_u\le C_{u,r}
                                      \quad(1\le u<\infty),
 \tag{49}
$$

where $V_r$ denotes all raw links outside an open box with that clearance. This also follows from (23) by interpolating its $L^1$ estimate with the adjacent supremum to power $u$, choosing fixed $D>4u+1$ and telescoping. For dependence on decreasing $r$, the choice of §10 with $a_j\ll r$ gives $C_{u,\epsilon}r^{-4-\epsilon}$ at small $r$. Indeed take the first $k$ with $s_k\ge(1+\varepsilon')\log(1/r)/\lambda$ and choose $4(1+\varepsilon')/\lambda<4+\epsilon$. The polynomial enlargements $a_j/a_i$ and $B_{i+1}^{32}$ are absorbed by the extra power of $r$. If the cutoff ends earlier the top supremum suffices.

Consider a product of $m$ literal stresses in disjoint small boxes inside the two arms. Require a positive clearance $r$ from their respective box boundaries and from the joining and ending layers, and a collar between boxes. A further bounded test may use any measured data outside these boxes in the patch. Enlarge the patch by the indicated collars first. Under either joined law, conditioning on the complementary links leaves the same local Wilson integrals in those boxes as in the original law, independently in the different boxes. This follows by cancelling all factors depending only on the endpoints and using the plaquette support. No conditional comparison at a specific exceptional boundary is required. Each literal stress can therefore be replaced in the product by its conditional reading on its local boundary. This reading is a function of one arm. Its $L^u$ bound on either joined law is (49) since that marginal is the genuine one. The total variation measure of the local difference is dominated by the sum of the two patch laws. Hölder against it bounds the difference of the two product expectations by

$$
             C_{u,r,m} \,s^{-\eta(1-m/u)},\qquad u>m,
 \tag{50}
$$

times the supremum of the additional test, when the relevant box bound permits $\eta$. This uses the physical supports before the mesh limit. It does not require the bare field itself to have an ordinary bounded moment.

### A consequence in the actual finite boxes

Use one fixed physical step $h>0$ and a fixed positively padded literal stress difference $F$, for example the two $T^E_{44}$ readings at $h$ and $3h$ of [charge through the plane §5](../charge-through-seam.md#5-the-exact-moving-loss). Let $F_j$ translate it by $jh$ and put

$$
       A_j=\|D_{R/2}F_j\|^2,\qquad
       A_j^s=\|D_s F_j\|^2,\qquad A_j^\circ=\|C F_j\|^2 .
$$

For each finite $c_*>0$ and each $\zeta<(1+\alpha)/2$, (35) and (50) imply

$$
 \limsup_{a\downarrow0}\sup_{0\le j\le c_*\log s+1}
  \left(|A_j^s-A_j|+|A_j^\circ-A_j|\right)\le C s^{-\zeta}.
 \tag{51}
$$

Take integer $j$. For any fixed arbitrarily small positive $\gamma$, this whole pattern fits in radius $s^\gamma$ eventually. Use $m=2$, large **fixed** $u$, and fixed positive boxes for every reflected singleton in the finite linear combination. The centers change with $j$ but (49) uses translation of the same original stress coefficients at each placement. One can supply a bounded compact preparation instead using (35) directly. By nesting, (51) also bounds the squared distance between the two raw predictors.

For the centered energy reading retain the positive separated spectral measure of the original gap argument. Write $M_*=\inf\operatorname{supp}\pi_h$, $e_j=\int e^{-2jhE}\,d\pi_h(E)>0$ for the physical limits at **fixed** $j$. Thus $e_{j+1}/e_j\uparrow e^{-2hM_*}$ by the Laplace principle. Use the same admitted extraction for the following comparison of relative losses.

At each finite cutoff, the nonnegative moment representation of $A_j$ holds with ratios of transfer eigenvalues. In fact, enclose $F$ including both terms in a strip, and include positive exterior powers at both ends for every translate considered. Let $\lambda_i$ be the eigenvalues of the Perron-normalized single step. Translating the inserted half-kernel through $jh/a$ steps multiplies its $(i,k)$ entry by $(\lambda_i/\lambda_k)^{jh/a}$ whenever both eigenvalues are positive. All rows and columns belonging to a zero eigenvalue are zero at every placement by the positive padding. Equivalently, start with the actual factorization $P^{l+jh/a}B_F P^{m'-jh/a}$ and restrict to the contributing support **before** forming ratios. The Hilbert–Schmidt norm squared divided by $Z(R)$ gives $A_j$. Cauchy therefore gives $A_j^2\le A_{j-1}A_{j+1}$. Positivity of the fixed-index limits supplies nonzero denominators on the tails. There is no assumption that the finite-circle eigenvalue ratios are all below one.

Take any $q<e^{-2hM_*}$, $q>0$. Choose a fixed $j_0$ with $e_{j_0+1}/e_{j_0}>q$. On the tails, $A_{j_0}$ is bounded below by a positive constant and $A_{j_0+1}/A_{j_0}\ge q$. Consequently $A_j\ge c_q q^j$ for $j_0\le j\le c_*\log s+1$. If $2h c_* M_*<(1+\alpha)/2$, choose $q$ and $\zeta$ with

$$
              c_*\log(1/q)<\zeta<(1+\alpha)/2 .
$$

The errors in (51) are now small **relative** to the antipodal norms throughout this window. For any sequence $j(s)\to\infty$ with $j(s)\le c_*\log s$, the limiting lower ratio of $A_{j+1}^s/A_j^s$, or of $A_{j+1}^\circ/A_j^\circ$, is at least $e^{-2hM_*}$, by monotonicity of the antipodal ratios and then $q\uparrow e^{-2hM_*}$. This does not exchange the fixed-$j$ Gram limit with the growing-depth limit.

In particular, suppose on such a common extraction the relative loss $1-A_{j+1}^s/A_j^s$ or $1-A_{j+1}^\circ/A_j^\circ$ is bounded below in the ordered lower limit by $0<\rho<1$. Under the same energy-density matching and phase hypotheses giving $\Delta_\chi\ge M_*/2$, one then has

$$
 \boxed{\quad \Delta_\chi\ \ge\
    \min\left\{-\frac{\log(1-\rho)}{4h},
                        \frac{1+\alpha}{8h c_*}\right\}.
      \quad}
 \tag{52}
$$

Indeed, either the strict condition giving relative control holds and the ratio estimate gives the first entry, or its failure already implies the second. This is a sufficient test on growing-depth short-bridge or single-layer readings. No such lower bound on the loss is derived here. On a zero-edge branch the absolute estimates ensure the lower ratio tends to at least one for every fixed logarithmic window. A gap cannot be inferred merely from the small gain of the second observation.

## 22. Retaining a common observation together with a growing raw patch

There is a useful extension of the direct estimate. A **single auxiliary variable** $Y$, potentially an entire distant raw field, can be kept as part of the observed data on both laws. The price is its information about a band, not the size of its alphabet. This yields an explicit distinction between a bounded patch of the wall and the full wall in §24.

Let $X=X_0$, and let $U,V$ be the two full bands of physical width $l$ on the positive and negative sides of $X$. Set $l=d_t/2$ for the proof of (41) or (44), or $l=d/2$ for (35) or (48). Suppose that $P_1,P_2$ are two laws of $(X,U,V,Y)$ invariant under simultaneous tangential translation, with identical marginal on $(X,V,Y)$. The action on the mark $Y$ may be any measurable action of the finite tangential translation group. Suppose also that the laws have the same $Y$ marginal $\nu$ and satisfy

$$
 \limsup_a D_{\rm KL}(P_j\|Q_\circ\otimes\nu)\le C l R^3 s^{-1-\alpha}
                      \qquad(j=1,2).
 \tag{53}
$$

Here $Q_\circ$ is restricted to the two bands. Take the laws invariant under local gauges in the bands, with $Y$ unchanged under those gauges. Equality on the positive instead of the negative side gives the reflected version.

Then every direct patch estimate (35), (41), (44), (48) holds for the difference between $P_1$ and $P_2$ on the joint data of the indicated patch and $Y$, with the same permitted exponents. The test can be an arbitrary bounded joint function of both. To prove this, use $F_t(\cdot,Y)$ in the annihilator, **holding $Y$ fixed** in the displacement. In the entropy bound translate both arguments tangentially. The logarithm of the generating function in the product reference is bounded by the supremum of its logarithm at fixed $Y=y$. At fixed $y$ each spatial translate is a bounded cylinder on its own patch, with the supplied parameter translated as appropriate. These functions may differ from one cell to the next. All the upper bounds on the signed tests in the comparison cells were uniform over their formulas and apply separately to those functions. This proves (40) or its rectangular version using (53). In the polynomial argument translate through zero into the common marginal on $V$, keeping $Y$ unchanged. One can reverse the displacement interval in §14. Both the exact marginal agreement and the analytic bound then refer to the **same** parameter. No product decomposition or approximation of a function of $Y$ is made.

More generally if the right side in (53) is $R^3\varepsilon_s$, the additional squared cost in the bracket optimized over $\xi$ in (40) is at most $C d_1d_2d_3\varepsilon_s$ in the setting of (44), or $C d^3\varepsilon_s$ in (35). Indeed this is just the entropy divided by the number of spatial translates. The polynomial continuation still costs $s^{\kappa\operatorname{arcosh}3}$ with arbitrarily small fixed $\kappa>0$. For a whole winding direction the corresponding new term is $C R d^2\varepsilon_s$. All such estimates are useful only when the resulting optimized costs are small.

### Which distant observations meet the cost?

Work on the original law. Let $B$ be the complete exterior of $(-s,s)$, including both endpoint layers. It may be a single layer for $s=R/2$. Suppose $Y$ is sampled from $(X,B)$ using additional independent randomness, with tangential covariance. Let $P_1$ be this actual joint law. For $P_2$ keep $(X,V,Y)$, but draw the entire positive band $U$ afresh from its marginal given $X$. Then $P_2$ has the required common negative marginal. For the actual law

$$
 \begin{split}
 D_{\rm KL}(P_1\|Q_\circ\otimes\nu)
    &= I(U;V\mid X)+I(X;Y)+I(U,V;Y\mid X),\\
 D_{\rm KL}(P_2\|Q_\circ\otimes\nu)
    &= I(X;Y)+I(V;Y\mid X).
 \end{split}
 \tag{54}
$$

The information terms on the right are under the original sampling. By data processing and the chain rule,

$$
 I(U,V;Y\mid X)\le I(U,V;B\mid X)
   \le I(U;B\mid X)+I(V;B\mid X)+I(U;V\mid B,X).
$$

The last term vanishes by separation at $X,X_s,X_{-s}$. Each of the other terms is bounded by (37), since its adjacent $s$-slice screens the rest of $B$ together with $X$. The first term in (54) is bounded by (38). Thus (53) applies whenever $I(X;Y)$ is zero, or at most the same order as that right side.

Taking the **untransformed** entire exterior $Y=B$ costs a larger amount. The Markov property gives $I(X;B)=I(X;X_s,X_{-s})$. Relative to the product of the $X$ and endpoint marginals, its log likelihood has expectation

$$
          I(X;B)=g(R)+2\Phi(s)-\Phi(R)-\Phi(2s)
                     \le 2g(s) .
 \tag{55}
$$

For the inequality use the decreasing $\Phi$ and
$\Phi(s)-\Phi(R)\le g(s)-g(R)$ by diagonal Cauchy and Jensen under the actual central marginal. At $s=R/2$ the two distant endpoint variables coincide and the same expression follows after canceling their shared support. Thus one may take $\varepsilon_s=C s^{-\alpha}$ in the preceding extension. For instance a patch of radius $s^\gamma$ with $\gamma<\alpha/3$ and the entire raw $B$ then have the following property. Their joint law differs in total variation by $O(s^{-\eta})$, $\eta<(\alpha-3\gamma)/2$, from the law obtained by first drawing $(X,B)$ and then redrawing the observation on the positive-side patch given just $X$. One can keep the local part of $X$ as a third observed coordinate by including it in the translated pattern. This is a joint statement after averaging the rest of $X$. It does not bound the same total variation with every coordinate of $X$ retained in the test.

## 23. An invertible conditional observation without a wall information cost

There is a choice retaining all the distant degrees of freedom given the complete initial wall and having $I(X;Y)=0$ exactly. This distinction matters for a wall that can modulate many different tangential positions.

At each finite cutoff write $q_x(z)$ for the density of $B$ given $X=x$ with respect to the product Haar measure on its distinct links. The action is smooth positive on a compact product, so $q_x$ is strictly positive and smooth. The dependence on $x$ is invariant under gauge changes supported at that wall, since the intervening links are integrated out. Choose product bi-invariant metrics. With the convention $\Delta=\operatorname{div}\nabla$, solve

$$
     \Delta u_x=q_x-1,\qquad \int u_x=0,\qquad
     \rho_{\tau,x}=(1-\tau)q_x+\tau .
$$

The mean-zero inverse exists on the compact connected product, for instance by the spectral expansion of the Laplacian. The flow starting at identity with vector field $\nabla u_x/\rho_{\tau,x}$ exists through $\tau=1$ and is invertible. It transports $q_x$ to the density one because
$\partial_\tau\rho_{\tau,x}+\operatorname{div}(\rho_{\tau,x}\nabla u_x/\rho_{\tau,x})=0$.
Let $Y=T_X(B)$ be the final value. Uniqueness of the mean-zero solution and the flow gives covariance under every tangential translation. The construction is invariant under wall gauge transformations and including gauges in either open band costs no information. It is a volume-form transport on external data at a fixed regulator. No locality, uniform inverse, or simulation of this flow is required. Any covariant conditional change of variables to a fixed distribution has the same use.

Let $A$ be a raw array in the positive portion of the patch, and $D_0$ any observations of the initial wall inside the patch, including all its raw links there if desired. In the comparison law $P_2$ of §22, $(A,D_0)$ is independent of $Y$, with both marginals unchanged. Thus (53) gives

$$
 \limsup_a \left\|\mathcal L(A,D_0,Y)
                    -\mathcal L(A,D_0)\otimes\mathcal L(Y)\right\|_{\rm TV}
                      \le C s^{-\eta}
 \tag{56}
$$

for the whole positive observation paired with the **entire** transformed $B$. The exponents of (35), (41), (44), or (48) apply. The test can be nonlinear in all the data. In particular (56) implies the averaged conditional total variation with $D_0$ retained, since $Y$ and $D_0$ are independent. This allows contact of the near observation with $X$.

The assertion is stronger than its application to one choice of coordinates. It holds uniformly for any covariant use of the distant raw fields, the full initial wall and fresh randomness whose output law given $X$ is fixed, provided the band gauge invariance above is retained. The whole law of the output must be fixed in this statement. Separate independence of each component from $X$ is insufficient. A bounded non-invertible version needs no transport. For example any far conditional innovation array with a common distribution given $X$ and the stated covariance properties qualifies.

## 24. A polynomial information estimate and the remaining wall term

Assume in addition the one-coordinate estimate with pins of [area information (4)](../area-information.md#2-a-pinned-one-step-estimate), the local positive observation and noise inputs of [short bridge §5](../bridge-locality.md#5-from-a-bounded-reading-to-the-conditional-mutual-information-of-the-full-array), and their slow gates. Keep a fixed clearance $r>0$ from $A$ to $X$ and the distant exterior. The wall part $D_0$ is still allowed to contain every wall coordinate inside the patch. In (44) put $\chi=\gamma_t+\gamma_1+\gamma_2+\gamma_3$. The result for the observations of §23 is

$$
     \limsup_a I(A;Y\mid D_0)\le C s^{-\sigma},
              \qquad 0<\sigma<(1+\alpha-3\chi)/2 .
 \tag{57}
$$

This has content when $\chi<(1+\alpha)/3$. For fixed boxes the exponent can approach $(1+\alpha)/2$. The full distant array in (56) remains unquantized.

Here is the alphabet estimate. Choose one high stop $m$ at each fixed $s$ before the fine limit, with $a_m^{-1}=(\log s)^{2+o(1)}$. Such a choice uses the adjacent log-spacing ratios. Denote by $A_m$ the near stop list of [short bridge (11)–(12)](../bridge-locality.md#5-from-a-bounded-reading-to-the-conditional-mutual-information-of-the-full-array). The chain of local comparison kernels there gives

$$
     I(A;X,B\mid A_m)\le C s^{C'}(B_{m+1}^{\rm ref})^{C'}
                      e^{-c r/\lambda_{m+1}} .
$$

Indeed the proof pays a fixed power of the near-region cover count and no count of the far exterior. Here the number of fixed-radius balls covering $A$ is $O(s^\chi)$, and $X,B$ both lie in the prescribed far set. Since $\lambda_{m+1}^{-1}=(\log s)^{2+o(1)}$, the bound beats every power of $s^{-1}$.

Conditional on the fine field, $A_m$ has a density between $e^{-M_m}$ and $e^{M_m}$ relative to product Haar with $M_m\le C s^\chi(\log s)^{8+o(1)}$ after absorbing $B_{m+1}^{\rm ref}$. This follows by counting the sites of the fixed-width enlargement, using the last independent bond noise and averaging the positive normalized kernels. The sampling is independent of the extra choice of $Y$ given the fine field. Its dependence on those fields lies in a fixed enlargement of the same patch. Use (56) on that enlargement and contract total variation by the sampling kernel. The conditional density of $A_m$ given $(D_0,Y)$ and that given $D_0$ obey the same two-sided bounds. Their log ratio has magnitude at most $2M_m$. The sum of the two relative entropies is the difference of the densities paired with this log ratio. In particular

$$
   I(A_m;Y\mid D_0)\le
   4M_m\left\|\mathcal L(A_m,D_0,Y)-
                 \mathcal L(A_m,D_0)\otimes\mathcal L(Y)\right\|_{\rm TV}.
$$

By the chain rule, $I(A;Y\mid D_0)\le I(A_m;Y\mid D_0)+I(A;Y,D_0\mid A_m)$. The last term is bounded by $I(A;X,B\mid A_m)$ since the extra sampling of $Y$ uses only that pair and independent randomness. Take $\eta<(1+\alpha-\chi)/2$ sufficiently close to its endpoint in (56). This proves (57). It is important that the cost here is the **logarithmic** density bound. The premise for using it is the direct comparison of the two joint laws with the mark included.

For the conditional transport of §23, $B$ can be recovered given $(X,Y)$. Consequently

$$
 \boxed{\quad I(A;B\mid X)=I(A;Y\mid D_0)+I(Y;X\mid A,D_0).\quad}
 \tag{58}
$$

Indeed $I(Y;A,X)=I(Y;A\mid X)$ since $Y$ is independent of $X$, and the other chain order uses $D_0$ as a function of $X$. The new estimate controls the first term. Any persistent conditional gain on these growing patches must therefore be due to the remaining dependence on the **unobserved part of the initial wall**, after $A$ and $D_0$ are supplied. Uniformizing $B$ cannot by itself remove this term, even though no information is lost when the whole wall is supplied. For the particular full exterior $B$ one has $I(A;B\mid X)=I(A;X_s\mid X)$ by the Markov property. The fixed-patch estimate in short bridge §5 addresses that full conditional quantity separately. No bound of the strength (57) on the last term of (58) is inferred here.

## 25. A conditional covariance estimate on the actual two walls

There is another use of the frequency estimate that requires no information assumption on a hypothetical signal. It concerns a fixed compact test translated many times **along** the wall. Put the normal axis at $x_1$ and write $Z=(X_0,X_{R/2})$ for both full perpendicular walls, including their time links. Identify the two private half-histories $U,V$ by reflection. Conditional on $Z$ they are iid with their actual normalized law, as in [joint slit loss §1](joint-slit-loss.md#1-exact-geometry-of-the-two-halves). Write

$$
      J=(I-\Pi_{Z,U})(I-\Pi_{Z,V})
$$

for the orthogonal projection deleting the two one-arm conditional means. These conditional projections commute by independence. Their intersection projects onto $Z$.

For a large **fixed** physical scale $T$ choose tangentially separated patches at bounded distances from $X_0$ in the first half. Enlarge the fixed radius $b$ so each patch and its reflection fit in the box of radius $b$ about the near wall at its chosen tangential position. Real or complex tests $f_i$ of the patch can also use its local portion of the shared wall if the patch meets the wall. First assume they are gauge invariant and $\|f_i\|_\infty\le1$. They may vary from patch to patch. Put

$$
 C_{ij}(Z)=\mathbb E[f_i\overline{f_j}\mid Z]-
                 \mathbb E[f_i\mid Z]\overline{\mathbb E[f_j\mid Z]} .
$$

Use $m$ patches centered on an array of cells of width $d\asymp (1+b)(1+\log T)^4$ in the tangent directions, with $m\le C T^3$. For example take a string of order $T/d$ time translates, using a common fixed physical grid spacing near $d$. Then on the ordered limits at this $T$,

$$
             \boxed{\quad
            \limsup_R\limsup_a \mathbb E\sum_{i,j=1}^m |C_{ij}(Z)|^2
                         \le C_b m . \quad}
 \tag{59}
$$

This bounds the squared covariance **before averaging the wall**. Unconditional orthogonality of translates would not imply it.

Indeed let $B_i=f_i(U)\overline{f_i(V)}$, with the common $Z$ arguments understood. Writing $\bar f_i(Z)=\mathbb E[f_i\mid Z]$, one has $J B_i=(f_i(U)-\bar f_i)(\overline{f_i(V)-\bar f_i})$. Thus

$$
                  \mathbb E\sum_{ij}|C_{ij}|^2
                            =\|\sum_i J B_i\|_2^2 .
 \tag{60}
$$

The second copy in this formula is the ordinary reflected half. An additional replica probability is unnecessary.

Here is the subtraction which controls the right side. Take $k$ within one of $\log T$, $h_0>2b$ large enough to put every translated pattern strictly into one arm, and $h_1=h_0(1+\log T)^2$. Choose $k+1$ Chebyshev extremal nodes on $[h_0,h_1]$ and interpolation coefficients $c_v$ for evaluation at zero at degree $k$. Their absolute sum is

$$
       \sum_v |c_v| =
        \left|T_k\!\left(-\frac{h_1+h_0}{h_1-h_0}\right)\right|
                      \le C .
$$

Here $T_k$ is the Chebyshev polynomial. The signs of the Lagrange coefficients outside the interval alternate, and the argument of $\operatorname{arcosh}$ on taking the absolute value differs from one by $O((1+\log T)^{-2})$. Round the nodes first at each fine mesh and recompute the interpolation coefficients. At fixed $T$ the nodes remain distinct and the same uniform bound holds eventually. Put

$$
              \widetilde B_i=B_i-\sum_v c_v T_v B_i
$$

where $T_v$ on a cylinder denotes **normal** translation. All shifted terms are one-arm variables, so $J\widetilde B_i=J B_i$ exactly. The new scalar weights annihilate polynomials through degree $k$ and have bounded absolute sum. Choose $d=C h_1(1+\log T)^2$. By (34) on a comparison cube of side comparable to $T$, for every fixed $A>0$ the seminorm of $\widetilde B_i$ is at most $C_A T^{-A}$ on the fine upper limits. In applying §14 use interval half-width $h_1$, independent of the smaller actual support $b$. That proof needs only the ratio $d/h_1$, the moment cancellations, and the bounded weight sum. It works for complex $B_i$ by linearity and the triangle inequality.

For (59) we need a two-cell estimate without the extensive additive pressure cost of (4). Here are details of the grid choice. At a fixed returning size $R\gg T$ choose an even integer $m_R$ close to $R/d$, rounding the ideal cell side to $R/m_R$. Round that side **down** to a whole number $d_a/a$ of fine steps and set $R'=m_R d_a$. Thus $R-R'<m_R a$ and $R'\to R$ at fixed $R$. For the tiling use all $m_R$ intervals on each axis with one residual gap. Applying the strip Hölder proof of (4) with even exponent $m_R$ makes every intermediate side either $R'$ or $R$. Their total log costs tend to zero in the fine limit. Indeed, while moving one side, the raw Perron scalar cancels in pressure differences, and the log trace is convex and bounded at half that length uniformly on the fine tails at fixed $R$. The resulting pressure difference is $O_R(R-R')$. One obtains the ordinary replicated roots on $R'^4$ up to $1+o_a(1)$. Now shorten to a comparison cube with an even multiple of $d_a$ near $T$ as in §11. The scalar price per occupied cell is $\exp(O(d^4T^{-1-\alpha}))=1+o_T(1)$. For patches on a fixed ideal grid only finitely many positions occur at each $T$, and the $O(d/R)$ relative rounding error vanishes on the large-period tails. One may center the normal cell on the seam. The small allowed deviations of the centers leave all the margins of §12 intact. Alternatively use the actual cell grid throughout and take the translated observations on its mesh. No common large period divisor is assumed.

Consequently

$$
 \|\sum_i J B_i\|_2^2
       \le\|\sum_i\widetilde B_i\|_2^2
       \le C m+C_A m^2 T^{-2A}
$$

in the ordered upper limits. The diagonal terms use just the bounded coefficient sum. The off-diagonal terms use the two-cell estimate, and $A$ can be chosen larger than three. This proves (59). The same proof with coefficients $a_i$ on the $B_i$ gives $C_b\sum_i|a_i|^2$. No volume rate of convergence to a selected phase occurs in this argument.

## 26. The whole near patch and arbitrary modulation by the wall

Use again the pinned information and forward sampling inputs of §24. This time keep the patches $A_i$ strictly inside the first half, each separated from $Z$ by a fixed $r>0$. Use the arrays of §25 with $cT^\epsilon\le m\le C T^3$ for some fixed $\epsilon>0$. All patches may be enlarged by one fixed small collar. For every $0<\theta<1/4$,

$$
 \limsup_R\limsup_a \frac1{m^2}
       \sum_{i\ne j} I(A_i;A_j\mid Z)
                \le C_{b,r,\epsilon,\theta}\exp[-c(\log T)^\theta].
 \tag{61}
$$

This addresses actual raw observations under the wall conditioning. It is an average over distinct pairs. The diagonal must be omitted for continuous variables.

Take a stop $\ell$ with $a_\ell^{-1}=(\log T)^{\xi+o(1)}$, $\theta<\xi<1/4$, fixed at each $T$. Denote the local stopped observations by $A_i'$ and the conditional density at value $z$ given the whole fine field by $q_{i,z}$. They have the common bounds

$$
      e^{-M_\ell}\le q_{i,z}\le e^{M_\ell},
              \qquad M_\ell\le (\log T)^{4\xi+o(1)}.
$$

The forward stencils are disjoint between patches, so for $i\ne j$ the conditional density given $Z$ of the pair at $(z,z')$, minus the product of its conditional marginals, is the conditional covariance of $q_{i,z}$ and $q_{j,z'}$. If a density at fixed output is not invariant under interior gauges, average it locally over the incident fine vertex gauges. These averages preserve both conditional marginals and the joint density at distinct patches since the relevant gauge groups are disjoint and leave $Z$ unchanged. They keep the same bounds and supports.

Apply (59) to $e^{-M_\ell}q_{i,z_i}$ at arbitrary values $z_i$ and then integrate all the $z_i$ independently in probability Haar. Positivity and the product lower bound on the denominator of the chi-squared divergence give

$$
           \limsup_R\limsup_a
               \sum_{i\ne j} I(A_i';A_j'\mid Z)
                               \le C m e^{6M_\ell}.
$$

The uniformity in (59) is over all bounded patch formulas at the given geometry. In particular no mesh limit was moved through a supremum of nonuniformly bounded tests.

For the transfer back to raw fields, enlarge the two arguments of mutual information by their respective stops. The chain rule gives the upper bound

$$
 I(A_i;A_j\mid Z)
 \le I(A_i';A_j'\mid Z)
       +I(A_i;A_j,A_j'\mid A_i',Z)
       +I(A_j;A_i'\mid A_j',Z).
$$

For the middle term one can include $Z$ with the second argument and supply the full raw enlargement of $A_j$ on which $A_j'$ depends. The added independent sampling randomness has no further information. Use [short bridge (11)](../bridge-locality.md#5-from-a-bounded-reading-to-the-conditional-mutual-information-of-the-full-array) at clearance $r$ decreased by a fixed factor. For the last term interchange the patches. Each residual is at most $C\exp[-c(\log T)^\theta]$, with no price for the number of wall links. Since $e^{6M_\ell}/m$ tends to zero faster than this bound, (61) follows.

For any bounded $g_i$ of $(A_i,Z,V)$, $|g_i|\le1$, set $g_i^0=g_i-\mathbb E[g_i\mid Z,V]$. The $g_i$ may be unrelated and may use **all** the wall coordinates and the entire other half. Conditional on $Z,V$, the private patches have their original law given $Z$. Their conditional covariance is therefore bounded by twice their conditional total variation against a product, uniformly in the chosen functions. Conditional Pinsker and (61) imply

$$
 \limsup_R\limsup_a
       \left\|\frac1m\sum_i g_i^0\right\|_2
       \le C_{b,r,\epsilon,\theta}\exp[-c'(\log T)^\theta].
 \tag{62}
$$

The diagonal contributes $O(1/m)$ to the squared norm. Decreasing the positive rate absorbs the successive square roots. The centering is performed for the same $Z,V$ before the spatial or temporal shifts are averaged. Multiplying a hidden common signal by signs supplied by the wall would preserve unconditional orthogonality while violating this conditional bound.

## 27. What this implies for a soft interaction

Use the axes of [joint slit loss §§1–3](joint-slit-loss.md#3-application-to-the-low-mass-slit-states). Let $K$ be centered given $(Z,V)$, with $\|K\|_2\le1$ on the ordered limits, and $K_i$ its time translates at a fixed list of shifts in $[0,T]$. For any fixed compact patch $A$ in the first private history at positive perpendicular wall clearance, let $A_i$ be the same translates. Choose the grid of §25 with $m\asymp T/(1+\log T)^4$. Then

$$
 \limsup_R\limsup_a \|\mathbb E[K\mid Z,V,A]\|_1
 \le C_{b,r,\theta}e^{-c'(\log T)^\theta}
                +2\limsup_R\limsup_a
                        \max_i\|K_i-K\|_2 .
 \tag{63}
$$

In fact take $g$ of modulus at most one attaining the sign of the indicated conditional prediction. Translate it to the $g_i$ in (62). By the invariance of $Z,V$ as observation sets under time translations and the centering of $K_i$, the desired expectation equals the pairing of $K_i$ with $g_i^0$ at every shift. Replace $K_i$ by $K$, paying the second term, and apply (62) to the remaining average. For complex tests use the unit complex phase. The result uses the actual averaged $Z$ law. It needs no assumption of separate recovery from two ends of the bridge.

In particular let $K$ be the interaction projection of the normalized odd slit vector at mass scale $\mu_0$, $L=\log(1/\mu_0)$ in fixed units. Under [joint slit loss (2), (7)](joint-slit-loss.md#3-application-to-the-low-mass-slit-states) the last term is $O(\sqrt{\log(2+T)/L})$. For each mass choose $T$ and the finite list before the physical limits, and complete the fixed vector by approximation in norm. Taking $\log T=(\log L)^p$ with fixed $p>1/\theta$ gives

$$
           \limsup_R\limsup_a \|\mathbb E[K\mid Z,V,A]\|_1
                     \le C_{p,b,r} L^{-1/2}(\log L)^{p/2}
 \tag{64}
$$

on the small-mass tail. The bound is uniform over bounded tests of the first near patch, all of the other half and every wall coordinate. The extra hypotheses are those of (61) and the given small time loss on the normalized packet. In particular it concerns the interacting raw fields without subtracting any spatially nonlocal drift.

This is an $L^1$ conclusion for the projection of a possibly unbounded normalized family. It would imply an $L^2$ conclusion by interpolation under a uniform $L^u$ bound on the family for some $u>2$. Such uniformity as the mass window changes does not follow from (49) for each fixed matched preparation. Without it, a putative nonzero bounded-patch prediction in squared norm has to concentrate. For example its squared norm below height $M$ is bounded by $M$ times (64), so retaining positive squared norm requires weight at heights growing at least almost as fast as $\sqrt L$ on suitable tails. The estimates leave the possibility of joint dependence on many patches, and do not by themselves establish a positive gap.

## 28. Tangential spectral consequence of the same subtraction

There is a pointwise-in-lag consequence on a **common limiting extraction**. The projections onto the two whole private histories can use unbounded tangential times. Their appearance need not produce a singular time spectrum for the interaction of a fixed compact test.

Choose a fixed tangential time step $h$ exceeding twice the tangential time radius of a compact bounded test $B$ across the wall, with slack. Let $U$ now denote this translation, not a private history. For a finite or countable list of such tests take a common ordered Gram extraction containing their translates by integer powers of $U$, their interaction projections $JB$ and the auxiliary compact translates used below. On this Hilbert space $U$ is unitary and $J$ is the orthogonal interaction projection, commuting with $U$. These statements follow directly from the finite probability identities, by including the projections in the Gram list. The total estimate below is uniform over bounded cutoff-dependent formulas of supremum at most one with the prescribed support.

The spectral measure of $JB$ under $U$ has **no atom at zero angle** and has a density bounded almost everywhere by

$$
           C_{b,h}\big(1+\log_+(1/|\vartheta|)\big)^4
                            \quad(-\pi<\vartheta\le\pi)
 \tag{65}
$$

relative to normalized angular measure. This is a bound for ordinary Euclidean translations of the interaction, with no Hamiltonian assigned to a conditional history. The claim covers $B$ itself in place of the special product in §25 for purposes of the interaction projection.

To see the absence of the atom, use exactly the signed subtraction of §25 with $B$ and a growing string of its translates. The estimate $\|\sum_{i=1}^m U^{n_i}JB\|^2\le C m$ with $m\to\infty$ holds for the sparse grid there. Choose the grid spacing to be an integer multiple of $h$ from the outset. Any atom at zero would contribute $m^2$ times its weight. Include all the finite grids before extracting. This argument requires neither mixing nor a chosen phase.

For each large dyadic $T$ form the signed translate $\widetilde B_T$ from §25. It has norm and supremum at most a fixed constant and its normal support radius grows at most as $C_b(1+\log T)^2$. Crucially its **tangential** time support is unchanged. The ordinary spectral measure of $\widetilde B_T$ dominates that of $JB$ since $J\widetilde B_T=JB$ and $J$ commutes with $U$.

We recall the one-coordinate spectral calculation with the ordinary Wilson law. Place a tangential site reflection halfway between time slots, taking the step $h$ in even mesh multiples. For any compact $H$ strictly inside the initial slot let $v,w$ be the two reflection-space classes of $H$ and of its time reflection through the center of the slot, both on the same side of the midpoint plane. The translation by $h$ away from that plane induces a positive self-adjoint contraction $P$ on the ordinary reflection completion. Equivalently, on the extracted compact cylinders reflection makes the shift symmetric and positivity follows by the intermediate reflection. The norm of every fixed power on a given vector is bounded by the ordinary probability norm of its representative. Iterating Cauchy at doubled powers gives contractivity and descent to the quotient. This uses the fixed powers before the period limit, as in [the spatial Gram estimate](low-mass-localization.md#8-relative-suppression-for-separated-slabs-without-a-coefficient-budget). With the placement convention exchanging $v,w$ if necessary, the ordinary correlation at $n\ge1$ is

$$
            c_n=\langle H,U^nH\rangle=\int_0^1\lambda^{n-1}\,d\sigma(\lambda),
                 \qquad d\sigma=\langle v,dE_P w\rangle .
$$

The two diagonal measures of these classes are the corresponding correlations against the reflected test. All the classes have norm bounded by the ordinary probability norm. At $\lambda=0$ the zeroth power in this formula is one. No negative powers are used.

Take $H=\widetilde B_T$ and $n_T$ with $n_T h$ within $h$ of $d=C h_1(1+\log T)^2$ of §25. The two diagonal correlations at this separation are bounded by $C_A T^{-2A}$ by the two-cell estimate of that section. Indeed either tangential reflection of the translated pattern still has the same normal annihilator weights and strict support margins. Choose the two cell centers to this bounded accuracy in the fixed comparison, then use the grid adjustment of §25. By Cauchy on the spectral partition,

$$
                     \int\lambda^{n_T-1}\,d|\sigma|(\lambda)
                            \le C_A T^{-2A}.
$$

For angles away from zero sum the geometric tail of the Abel-regularized ordinary correlations starting at $n_T$. The modulus of the resulting density there is at most

$$
       C n_T+C\int\frac{\lambda^{n_T-1}}{|1-\lambda e^{i\vartheta}|}
                                     \,d|\sigma|(\lambda)
           \le C n_T + C_A T^{-2A}/|\vartheta|.
$$

The formula is justified first with Abel radius below one. On closed arcs missing zero the denominators are uniformly bounded away from zero, so dominated convergence and weak convergence of the Poisson integrals identify an ordinary density there. Every possible singular part is at zero. The same density bound thus applies to $JB$ by domination. Use the countably many dyadic $T$ with $T$ comparable to $\max(T_0,1/|\vartheta|)$ and recall $n_T=O_{b,h}((1+\log T)^4)$. This proves (65).

The density in (65) belongs to every fixed finite $L^p$ of the angular variable. For two such compact tests $B,B'$ the cross density is bounded by the geometric mean of the diagonal ones, by spectral Cauchy. Parseval therefore gives a uniform square sum of the **ordinary interaction correlations**. For the products $B_f=f(U_{\rm private})\overline{f(V_{\rm private})}$ of §25 this says

$$
     \sum_{n\in\mathbb Z}
       \left(\lim \mathbb E
          |\operatorname{Cov}(f,U^n g\mid Z)|^2\right)^2
                  \le C_{b,h}
 \tag{66}
$$

for bounded $f,g$ on the private near patches of supremum at most one. Inside this formula $U^n$ translates the second patch tangentially. The limit is on the chosen common Gram extraction. The outer square is important. This conclusion would not follow from an unconditional covariance estimate for the original one-arm functions.

## 29. A two-patch consequence on one limiting extraction

With the extra hypotheses of §26 one can obtain decay at a prescribed remote tangential lag, in addition to the uniform average there. Keep two fixed compact patches $A,A'$ at positive wall clearance. Use a time step $h$ as in §28, aligned with the finitely many sampling grids at each stop, for example a sufficiently large integer in reference units. Take a single common ordered extraction including all integer translates and all the fixed stop lists below. Then

$$
          \lim_{n\to\infty}\ \limsup_{\rm extraction}
                     I(A;U^n A'\mid Z)=0 .
 \tag{67}
$$

This takes the large lag **after** a common family of physical limits. No rate uniform over extractions is asserted here. For a uniform average the statement is (61).

At a fixed stop $\ell$ and output values $z,z'$ take the bounded test formulas for its two conditional density kernels as in §26. Take their one-patch gauge averages where necessary, and normalize each by its supremum bound. For distinct sufficiently separated placements the conditional joint density difference is their conditional covariance times the normalization factors. By (66) the mean square of that difference tends to zero as $n$ increases. To justify the simultaneous extraction, take a countable dense list of the output arguments at each fixed stop. The last independent bond noise has uniformly bounded derivatives on each fixed finite output list, including its mixtures. Thus its density kernels and the squared-covariance expectations have a common modulus of continuity at that stop. They extend from the dense list to all arguments and permit integration by bounded convergence. Equivalently first approximate both kernels by finite tables with uniform error and then remove that error. The positive lower bound at fixed stop yields decay of the stopped conditional information by chi-squared comparison. The raw comparison error is at most twice the conditional screening cost of §26, uniformly in the separated placements. Remove that error by sending the stop level to infinity last. This proves (67).

Consequently correlations at these tangential lags tend to zero for bounded observables of $(A,Z,V)$ and $(A',Z,V)$ centered given $(Z,V)$, with the respective translates at the two ends. This follows by conditional Pinsker and independence of the private histories given $Z$. Here $V$ is again the entire opposite half. The conclusion extends by ordinary norm closure to the corresponding closed span of such fixed observations on that extraction. In particular this span has no exactly invariant centered vector or other translation eigenvector. The absence of an atom in the translation spectrum does not exclude continuous spectrum at zero or a sequence of increasingly slow normalized vectors. These statements do not close the mass-gap argument.

## 30. A smoother maximizing weight and an explicit rate

Two refinements are available in the geometric arguments. The first removes the logarithm in (30) when using the maximization proof (43). The second uses that translating the raw pattern far enough **either way** gives an ordinary marginal. Together they make the remaining logarithmic cost explicit.

### Quadratic weight in the translated slots

In (43) replace $1-2|u_r|/H$ by $1-4u_r^2/H^2$. The induction on $\sum_r(k-j_r)$ and the exclusion of $|u_r|\ge H/2$ at a violating maximum are unchanged. In the real-axis estimate there are equally many spatially even copies in the two time parities. The comparison therefore involves the **sum** of the barriers at the two translates. Their first variations cancel identically:

$$
   (u_r+e_r x)^2+(u_r-e_r x)^2-2u_r^2=2x^2.
$$

Consequently the log bound relative to $q_*^N$ on the real diameter is $C N W (x/d_t)^2$. The complex disk bound on this logarithm remains $C N(1+W)$ by the violation. Use the proof of (30) with the Poisson extension of $u^2\mathbf1_{[-2,2]}(u)$ as majorant after rescaling. It has a positive minimum on the unit semicircle and is $O(r)$ at $|x+iy|\le r\le1/4$. For the latter use $u^2\le2x^2+2|u-x|^2$ inside that integral. Taking $r=c/[N(1+W)]$ gives

$$
          |\Phi'(0)|\le C d_t^{-1}N(1+W)\,q_*^N .
 \tag{68}
$$

This avoids a loss growing with $N$. The choice of the weight is particularly useful when the time frequency is only logarithmic in the physical period.

For the comparison to the sum of the active frequencies it now suffices to take $|n_r|>A_1 k$ with $A_1$ a sufficiently large fixed constant. Indeed

$$
    \frac{1+W}{\sum_r |n_r|}
       \le \frac{1}{\bar n}
          +\frac{\log(\bar n/(C_4 k))}{\bar n/k},
$$

where $\bar n$ is the mean absolute active frequency. The right side is uniformly small for large enough $A_1>C_4$ and $k\ge2$. The constant in (68) can be taken independently of $C_4$, since its proof only uses the two inequalities $\Gamma/N<W$ and $\log(1/q_*)\le W$. Choose $C_4>C_5$ for the final derivative comparison, then choose $A_1$. The induction multiplier for the derivative in one slot is now $(|n_r|/(C_4k))^{1-4u_r^2/H^2}\le |n_r|/(C_4k)$. The same contradiction proves (43) with this quadratic weight. In the single-slot proof use one slot with the same positive and negative translation rule. No differentiability of the seminorm with respect to the maximizing position is required.

In particular, for a signed test whose support of translations has radius $H_0$, the periodic Fourier interval $L$ need only be a **fixed** large multiple of $H_0$, with $d_t$ a further fixed multiple. Take $n_0=\lfloor\epsilon kL/H_0\rfloor$ so that $n_0\ge A_1 k$. The sum of the low-frequency bounds is $O(k)(C\epsilon)^k$, and the high-frequency sum is $O(k)(C_4/A_1)^k$ after rounding slack. For any prescribed fixed $a_0>0$ these are $O(e^{-a_0 k})$ by taking $\epsilon$ small, $A_1$ large and then $L/H_0$ large, all before the mesh limit. This gives (42) with a per-slot error $C e^{-a_0 k}$ and the same single factor $e^{\Gamma/N}$.

### Using both ordinary marginals

Put $k=\lceil 1+\log s\rceil$ and take $h> b_t$ of order $1+b_t$. In the variable $v=t^2$ interpolate evaluation at zero at degree $k$ using the $k+1$ Chebyshev extremal nodes of $[h^2,(k+1)^2 h^2]$. If $c_j$ are the interpolation coefficients, the same sign argument as in §25 gives

$$
  \sum_j|c_j| =
  \left|T_k\!\left(-\frac{(k+1)^2+1}{(k+1)^2-1}\right)\right|\le C .
$$

The argument of the hyperbolic cosine is bounded since $\operatorname{arcosh}((1+x^2)/(1-x^2))=2\operatorname{arctanh}(x)$ for $x=1/(k+1)$. Use the positive square roots $t_j$ and their negatives. Round with symmetry and recompute the interpolation weights for the squared nodes. On each fixed geometry the bound holds with an arbitrarily small extra factor on the fine tail. Then

$$
                 B=F_0-\frac12\sum_j c_j(F_{t_j}+F_{-t_j})
 \tag{69}
$$

annihilates polynomials in the normal translation through degree $2k+1$. Its coefficient sum in absolute value is bounded. All the translated terms are wholly in one arm, so $(Q-\omega_R)B=(Q-\omega_R)F_0$ exactly. The same choice gives $JB=JF_0$ for the interaction projection before any limit.

Take $H_0=(k+1)h$ and the constant multiples of it required after (68). Use the same assignment of the tangential cell lengths as in §19, with $1+\log s$ instead of $(1+\log s)^2$. The normal width and the tangential widths are then bounded by fixed multiples of $(1+b_\mu)(1+\log s)$, with the respective lower bounds too. The large constants of the comparison can be chosen once, for example to make the per-slot error $O(s^{-3})$. In applying (40) or §17 divide (69) by the fixed bound on its coefficient sum and account for that constant at the end. There is **no extrapolation loss after the entropy comparison**, since the difference in (69) is already the desired one. Under the geometry and pressure assumptions of (44), the result is

$$
 \boxed{\quad
 \limsup_a \sup_{|F|\le1}|(Q-\omega_R)F|
       \le C(1+\log s)^2
            \left(\frac{(1+b_t)(1+b_1)(1+b_2)(1+b_3)}
                       {s^{1+\alpha}}\right)^{1/2}.
 \quad}
 \tag{70}
$$

Here $F$ uses the prescribed raw patch and each tangential radius is at least the normal one. For the winding strip of §20 the corresponding bound is
$C(1+\log s)^{3/2}[R(1+b)^3 s^{-1-\alpha}]^{1/2}$. These estimates are sufficient with fixed strict power margins. Trivial bounds by two can always be used outside the small-error range subject to support fit. The marked comparison of §22 with only **one** common marginal should still use the one-sided polynomial argument.

Likewise for (59) and (65) use (69) at scale $T$ in place of the one-sided subtraction and use the single-slot version of (68). This permits cell spacing $C_b(1+\log T)$ in §25 and angular density bounded by $C_{b,h}(1+\log_+(1/|\vartheta|))$ in (65). The argument on the right of (60) still uses precisely the ordinary joint Wilson probability. The strengthened estimates retain the same distinction between physical time and auxiliary probabilistic translations.

## 31. Exponentially unlikely walls for a fixed-resolution observation

For localization of a soft signal the relevant wall law may be weighted by the signal's conditional second moment. There is a stronger statement than the annealed covariance bound for a prescribed fixed-resolution test. It gives the cost of precisely this weighting.

Use the array and the two private histories of §25, now with compact apertures strictly within one private half. For each of $m$ separated slots take a local stochastic observation $A_i'$ of its fine patch, with independent auxiliary choices between patches conditional on the raw fields. Assume that its conditional density $q_{i,z}$ relative to a probability reference obeys

$$
                 e^{-H}\le q_{i,z}\le e^H
$$

with fixed $H<\infty$ independent of $m$, the period and the terminal fine mesh. One may use the stopped observations at any one fixed sufficiently high level with compact physical supports. This also covers any fixed finite quantization with a fixed positive random refresh probability. These auxiliary noises are used only to describe an observation. Neither the dynamics nor the wall law is changed. The required mathematical inputs are the pressure hypothesis, the common local supports and the displayed density bounds. No posterior estimate is needed for this part.

For fixed $(Z,V)$, let $P_i$ be the orthogonal projection onto centered functions of $A_i'$ in the first private history with the observation randomness included. Their joint conditional law depends only on $Z$. For every fixed $0<\delta<1$ there are sets of wall values $E_{T,\delta}$ with

$$
 \boxed{\quad
   \left\|\frac1m\sum_i P_i\right\|\le\delta
                    \quad(Z\notin E_{T,\delta}),\qquad
   \limsup_R\limsup_a \mathbb P(Z\in E_{T,\delta})
                          \le C_{H,\delta}e^{-c_{H,\delta}m}.
       \quad}
 \tag{71}
$$

Take $m$ growing as a positive power of $T$ up to the packing limits of §25. The statement refers to all sufficiently large $T$ for each fixed $H,\delta$. The projection bound holds for every $V$ at an admissible $Z$ up to conditional null sets. In particular the functions being projected may themselves depend on the whole opposite history and wall.

### Concentration of a conditional overlap

For deterministic real local tests $|f_i|\le1$ let $B_i=f_i(U)f_i(V)$, $\widetilde B_i$ as in §25 and

$$
                 S=\sum_i J B_i=J\sum_i\widetilde B_i.
$$

One has $|S|\le4m$, and conditional independence at the two true walls gives

$$
             \mathbb E[S^2\mid Z]=\sum_{ij}|C_{ij}(Z)|^2 .
$$

For $|\lambda|\le c$ the signed cell expansion and (34) give

$$
 \limsup_R\limsup_a\mathbb E
        \exp\left(\lambda\sum_i\widetilde B_i\right)
     \le \exp\{C m\lambda^2+C_A m|\lambda|T^{-A}\}.
$$

Indeed use the full tiling with the fine-limit closing adjustment of §25, so the one-time log cost of the empty strips tends to zero. The first power in each occupied cell uses the small signed seminorm. The higher powers use the uniform bound on the interpolation coefficients and the bounded comparison scalar per cell. There is no volume-dependent entropy price, since this is an expectation in the original law. Finite truncation of the exponential series at each fixed $T$ is enough for the fine limits. Use any fixed sufficiently large $A$ for the original spacing of §25, or choose the constant in §30 at that $A$ for the improved spacing.

Now $J=I-\Pi_{Z,U}-\Pi_{Z,V}+\Pi_Z$. Hölder on the four exponential factors followed by conditional Jensen gives the same estimate, with changed absolute constants, for $\mathbb E\exp(\lambda S)$. For every fixed $0<u<1$, taking $\lambda$ a small multiple of $u$ and using both signs gives a bound $2e^{-c u^2m}$ on the ordered upper probability of $|S|\ge u m$. If the conditional second moment is at least $2u^2m^2$, boundedness of $S$ implies that this last event has conditional probability at least $u^2/16$. Thus

$$
  \limsup_R\limsup_a
   \mathbb P_Z\left\{\sum_{ij}|C_{ij}(Z)|^2\ge 2u^2m^2\right\}
                         \le 32u^{-2} e^{-c u^2 m}.
 \tag{72}
$$

The estimate is uniform over the chosen tests and their allowed cutoff dependence. It controls the **conditioned** covariance, not the covariance of the unconditioned translated signals.

### From the conditional overlap to all functions on a measured patch

Use the normalized $f_i=e^{-H}q_{i,z_i}$, with the local gauge average of §26. The actual density of a pair of stopped observations given $Z$ is the expectation of the product of those two kernels before averaging. Its centered difference from the product of the two conditional marginals is $e^{2H} C_{ij}(Z)$ for $i\ne j$. Thus

$$
 \|P_iP_j\|^2
       \le e^{6H}\int |C_{ij}(Z)|^2\,dz_i\,dz_j\qquad(i\ne j).
 \tag{73}
$$

Indeed conditional expectation between the two centered observation spaces is bounded in norm by the Hilbert–Schmidt norm of the density ratio minus one in the two marginal probabilities. Each marginal density is at least $e^{-H}$. The diagonal operator norms are at most one.

Integrate (72) over the independent reference arguments $(z_i)$ with $u$ fixed. The normalized quantity $m^{-2}\sum_{i\ne j}|C_{ij}(Z)|^2$ is between zero and one. If its integral over the arguments exceeds $4u^2$, the set of arguments with value exceeding $2u^2$ has probability at least $2u^2$. Therefore the upper probability of the exceptional walls for this integral is at most $16u^{-4}e^{-c u^2 m}$. No covering net in an $m$-fold alphabet is needed.

Finally, map the direct sum of the $m$ centered spaces to the common conditional space by addition. Its squared norm equals $\|\sum_i P_i\|$, and its Gram has blocks of norm at most $\|P_iP_j\|$. By Cauchy the Gram operator norm is at most the square root of the sum of the squared block norms. Hence off the last exceptional set

$$
           \left\|\frac1m\sum_i P_i\right\|
                        \le (m^{-1}+4e^{6H}u^2)^{1/2}.
$$

Choose $u$ small at fixed $H,\delta$ and take $m$ sufficiently large. This proves (71).

## 32. The wall weight required by a measurable slow slit mode

Let $K$ be centered given $(Z,V)$, with $\mathbb E|K|^2\le1$, and put $\kappa(Z)=\mathbb E[|K|^2\mid Z]$. Keep the observation and its $m$ time translates as in §31, using translated kernels for all of them. For the actual signal $K_i$ translated by the corresponding time shift let $D_T=\max_i\|K_i-K\|_2^2$. Finite lattices suffice for the following inequality with the actual exceptional sets of (71):

$$
  \boxed{\quad
   \|\mathbb E[K\mid Z,V,A_0']\|_2
       \le \sqrt{D_T}+
         \left(\delta\,\mathbb E|K|^2+
                         \mathbb E[\kappa(Z)\mathbf1_{E_{T,\delta}}]\right)^{1/2}.
              \quad}
 \tag{74}
$$

In fact the left side is the common norm of the predictions $P_iK_i$ by symmetry. Use the triangle inequality in the direct sum with weights $1/m$ and replace $K_i$ by $K$. At fixed $(Z,V)$ the new sum of squared norms is the quadratic form of the average in (71). Use (71) outside the exceptional event and the contraction bound inside, then average the **actual** conditional norm. This proves (74). For limiting slit vectors take bounded preparations or finite norm approximations first, as in §27. The inequality through the exceptional part is stable under convergence in $L^2$, by Cauchy applied to the difference of the squares.

For the conditional interaction projection of the odd slit packet, $\kappa(Z)$ is exactly the conditional interaction mass of [joint slit loss (1)](joint-slit-loss.md#1-exact-geometry-of-the-two-halves). Suppose along a sequence $\mu_0\downarrow0$ that the first norm in (74) has positive lower bound $a>0$ on a common extraction. Put $L=\log(1/\mu_0)$ and choose $\delta<a^2/16$. By [joint slit loss (2), (7)](joint-slit-loss.md#3-application-to-the-low-mass-slit-states) take $T=\exp(c_a L)$ with fixed $c_a>0$ sufficiently small that $\sqrt{D_T}\le a/4$ on the ordered limits for all sufficiently large $L$. This uses the physical limits at each fixed packet and finite list before increasing $L$. With $m\asymp T/(1+\log T)^4$ the two estimates force, with slack,

$$
  \mathbb E[\kappa(Z)\mathbf1_{E_{T,\delta}}]\ \ge\ c a^2,
       \qquad
  \mathbb P_Z(E_{T,\delta})\ \le\ C_{H,a}\exp[-c_{H,a}m]
 \tag{75}
$$

in the respective lower and upper limits. Thus a fixed-resolution prediction of nonvanishing squared norm must draw an order-one share from a wall set whose ordinary probability is at most exponential in a **positive inverse power** of $\mu_0$. This localization of the required exceptional walls uses no a priori higher moment of $K$. It is a necessary condition, not an exclusion of that weight.

For an entropy formulation let $d\widehat P_Z=\kappa\,dP_Z/\mathbb E\kappa$ when $\mathbb E\kappa>0$. The binary entropy inequality gives

$$
 D_{\rm KL}(\widehat P_Z\|P_Z)
   \ge \widehat P_Z(E_{T,\delta})\log\frac1{P_Z(E_{T,\delta})}-\log 2 .
$$

Here $\mathbb E\kappa\le1$, so (75) forces an entropy of order at least $m$ on the indicated tails. Even a polynomial bound on $\|\kappa\|_{1+\varepsilon}$ in $1/\mu_0$ for any fixed $\varepsilon>0$ would contradict this by Hölder. No such bound has been proved for arbitrarily normalized mass windows. Applying this last entropy statement to representatives requires the corresponding uniform control on the actual finite approximants. A growing alphabet or an unbounded estimator at the unmodified raw patch still needs a separate estimate. Equations (63)–(64) remain available for the unmodified patch in $L^1$.

## 33. A stronger necessary concentration on the actual raw aperture

For the interaction $K$ of a raw time-slice reading one can return from (74) to a compact **raw** first-half aperture $A$. Require that $A$ has fixed positive perpendicular clearance from the two walls. Use the same normalized slit hypotheses and the one-coordinate estimate with pins of §26. In particular $K$ is centered given $W=(Z,V)$, and its time translate $K_\tau$ is measurable from $W$ and the private layer of the first arm at $\tau$. The latter property follows by the two conditional subtractions in [joint slit loss §1](joint-slit-loss.md#1-exact-geometry-of-the-two-halves). The other private temporal layer is already in $V$. Fix $\tau$ outside the compact time support of $A$ with a positive margin. Thus all the data used by $K_\tau$ are a fixed positive distance from $A$. By the assumed fixed-time loss, $\|K-K_\tau\|_2=O(L^{-1/2})$ on the ordered limits, where $L=\log(1/\mu_0)$.

For any $0<\theta<1/4$ the following alternative holds. If

$$
             \|\mathbb E[K\mid W,A]\|_2\ \ge\ a>0
$$

on the small-mass tail of an extraction, then some $c>0$ depending on the aperture, $a$ and $\theta$ gives

$$
 \boxed{\quad
   \mathbb E\big[|K|^2\,\mathbf1_{\{|K|>\exp(c L^\theta)\}}\big]
                                  \ \ge\ c' a^2 .
       \quad}
 \tag{76}
$$

The inequality is in the corresponding lower limits with slack. One can equivalently state it on finite measurable representatives with nonzero limiting projection, and approximate the completed packet at each mass with norm errors tending to zero. A tail bound in the opposite direction with a fixed factor of slack in the threshold passes by the triangle inequality for clipped functions. This is a necessary condition on a putative local reconstruction of the normalized signal. It is not a bound on a raw bare stress moment.

To prove it take $T=\exp(c_a L)$ as in §32, with the time-translation loss in norm below $a/16$. Use $m\asymp T/(1+\log T)^4$ time slots and $0<\delta<a^2/256$ in (74). For each fixed mass choose a stop $\ell$ with $a_\ell^{-1}=L^{\xi+o(1)}$, $\theta<\xi<1/4$. The local sampled list $A'$ of §26 at that stop then has

$$
               H\le L^{4\xi+o(1)}=o(\log T).
$$

Use the same list at all translates. The translations may be taken on the aligned grid with the grid and finite lists chosen before the physical limits at this mass. In fact (71) holds here with upper exceptional probability $\exp[-m^{1-o(1)}]$. In (72) choose $u$ a fixed small multiple of $\delta e^{-3H}$. The term $C_A T^{-A}$ from the signed cell expansion is $o(u)$ for any one fixed sufficiently large $A$ because $u=T^{-o(1)}$. Thus the Chernoff bound with $\lambda$ proportional to $u$ remains valid. The factor $16u^{-4}$ in §31 is absorbed by the exponent since $u^2m=m^{1-o(1)}$. All $f_i$ there were normalized to supremum one, so no additional growing factor enters.

Let $B$ include $W$ and the complete first private layer at $\tau$. The pinned information estimate of [short bridge (11)](../bridge-locality.md#5-from-a-bounded-reading-to-the-conditional-mutual-information-of-the-full-array) gives

$$
         I(A;B\mid A')\le \epsilon_\ell,
            \qquad \epsilon_\ell\le C\exp[-c_1 L^\theta].
$$

The sampling of $A'$ uses only the prescribed positive hierarchy and leaves all original data jointly unchanged. Use any $M>1$. Let $\tau_K(M)=\mathbb E[|K|^2\mathbf1_{\{|K|>M\}}]$ at this mass. Conditional Pinsker for the clipped $K_\tau$ gives a squared prediction increment at most $2M^2 I(A;B\mid W,A')\le2M^2\epsilon_\ell$ when adding $A$ to $(W,A')$. The omitted tail has norm at most $\sqrt{\tau_K(M)}$ by time stationarity. Conditional projections are nested here, so their difference is a contraction. By enlarging the original observation to $(W,A,A')$ and inserting $K_\tau$ only in that increment, one obtains

$$
 \|\mathbb E[K\mid W,A]\|_2
 \le \|\mathbb E[K\mid W,A']\|_2+
       \|K-K_\tau\|_2+\sqrt{2\epsilon_\ell}\,M+\sqrt{\tau_K(M)}.
$$

For the first term use (74) with

$$
       \mathbb E[\kappa(Z)\mathbf1_{E_{T,\delta}}]
            \le \tau_K(M)+M^2\mathbb P(E_{T,\delta}).
$$

Choose $M=\exp(c L^\theta)$ with $2c<c_1$. Both $M$-weighted error terms vanish. The spatial and temporal centering estimates now force (76), since the remaining right hand side is bounded by $a/8+2\sqrt{\tau_K(M)}+o(1)$ with the indicated slack.

In particular a family with $\log^+\|K\|_u=o(L^\theta)$ for some $u>2$ cannot have the asserted nonvanishing compact raw prediction. Even a bound $\mathbb E[|K|^2\log_+|K|]=o(L^\theta)$ suffices. Neither follows from higher moments at fixed individual stress insertions when the coefficients normalizing a shrinking invariant-mass window are unrestricted. If the projection is small, collective data on growing or multiple patches and the nearly canceling one-arm branch remain available. No projection lower bound on the actual slit packets has been established.

## 34. Tangential differences across a large spatial gap

The lead Codex analysis proposed applying the frequency argument to a distant pair in the **original** law, using a spatial reflection and the nearly closing tiling of §25. This gives bounds uniform over all other coordinates and even over the entire remote half. The quadratic maximizing weight of §30 removes the logarithmic loss. Only the pressure hypothesis is used.

Let $F$ be any bounded local cylinder in a fixed box of radius $b$ with $\|F\|_\infty\le1$. Let $G$ have the same supremum bound and be separated in coordinate 1 by $r\le R/2$, for example a second fixed compact cylinder centered at $r$ along that coordinate. All other translations of $G$ are arbitrary. Take $r$ sufficiently large compared with the support radii and $r_0$ in reference units. For $k\ge1$ let $\Delta_h=T_{h e_t}-1$ in a **tangential** coordinate $t$ distinct from 1, with $h$ in native multiples. There are constants $C,c>0$ independent of $k,r,R$ such that, with fixed slack in the choices of lengths,

$$
 \boxed{\quad
  \limsup_a\sup_{\text{tangential placements}}
   |\omega_R[(\Delta_h^k F)G]|
       \le \exp(C d^4 R^{-1-\alpha})
                         \left(\frac{C k |h|}{d}\right)^k ,
   \qquad d_0(b,r_0)\le d\le c r .
 \quad}
 \tag{77}
$$

Initially take fixed physical steps (including their roundings). The extension to the uniform divided estimate, with $|h|^{-k}$ inside the supremum for all nonzero native steps and no $|h|^k$ on the right, is in §35. The comparison exponent is the actual cell pressure cost. Taking $d$ comparable to $\min(r,R^{(1+\alpha)/4})$ simplifies it to a constant and gives

$$
     C_0\left(\frac{C k |h|}{\min(r,R^{(1+\alpha)/4})}\right)^k
       \le C_0\left(\frac{C k |h|}{r^{(1+\alpha)/4}}\right)^k .
 \tag{78}
$$

In the last inequality increase $C$ in fixed units. If tracking the order, one can take $d$ comparable to $\min(r,(kR^{1+\alpha})^{1/4})$, absorbing $\exp(Ck)$ by increasing the constant inside the $k$-th power. Thus, for example, $k=12$ suffices for summability over three spatial coordinates using $r$ as the largest coordinate separation, since $12(1+\alpha)/4>3$. One may use $k=13$ with room even at zero pressure improvement in this exponent comparison. No summation in a fourth independent variable is included.

More precisely, for $r_*>d_0/c$ the fine upper limit of the sum of absolute divided correlations over $r_*\le|\mathbf x|_\infty\le R/2$ with measure $a^3$ is at most $C_k r_*^{\,3-k(1+\alpha)/4}$ for $k(1+\alpha)>12$. Split into dyadic shells, using one $d$ per shell chosen at its inner radius and the orientation of a largest spatial coordinate. Only finitely many shells occur at each fixed $R$. In one shell the choice of cell and comparison torus is fixed, while (79) is uniform over all positions in it. The physical counting measure of the shell is $O(r^3)$ for its inner radius $r$. This proves the sum bound before varying $R$. It is a separated-tail estimate. No contact estimate at overlapping supports follows for divided differences.

### Spatial reflection and the two-cell price

Use a multiple of 16 for $M$ near $R/d$, reducing $c$ so that this does not change $d$ by more than a fixed factor. Set $d'=R/M$ and round **down** to an even number of fine steps $d_a/a$. Let $D=M d_a$. At fixed $R,d$, $0\le R-D<2Ma\to0$. Use the site plane at $x_1=d_a/2$ and its antipode, with $F$ centered at zero in this coordinate. The real spatial span of the translated differences is still that of $F$. The center of $G$ at $r$ is strictly between the two planes with fixed clearance, even when $r=R/2$. More generally allow an arbitrary bounded test of that whole reflected half with strict margins. Ordinary reflection positivity gives

$$
      |\omega_R[(\Delta_h^k F)G]|
           \le\omega_R[(\Theta_1\Delta_h^k F)\Delta_h^k F]^{1/2}.
 \tag{79}
$$

The second reflected norm is bounded by one. The two insertions on the right are centered exactly $d_a$ apart, and fit into two adjacent $d_a$ cells if $k|h|$ is a sufficiently small fixed fraction of $d_a$. In the other case use the trivial bound $2^k$, absorbed by increasing $C$ in (77).

In fact it suffices to assume $\|G\|_{L^2(\omega_R)}\le1$ on that half. This follows by ordinary Cauchy and reflection invariance, with truncation if needed. The fixed-site seam also permits the two reflection-fixed layers in the observing half. Thus (77)–(78) bound the ordinary $L^2$ norm of the **prediction of the difference from the entire opposite half**, uniformly over its raw tests. As a tangential translation preserves that half, the prediction commutes with the difference. With a fixed admissible reflecting plane one may take the Fourier linear combination before testing against $G$ as well.

Use the complete tiling and the one residual gap as in §25 with even Schatten exponent $M$. The cost of the blanks and of changing the normalization from $R$ to $D$ tends to one, since the total log cost for each intermediate rectangle is $O_R(R-D)$. This uses the secant estimate for $g$ on a fixed-length positive interval and the uniform fine-tail bound there from [diagonal pressure §8](../diagonal-pressure.md#8-what-is-controlled-on-the-returning-lattice). It would be insufficient to keep a nonvanishing unused-strip price of order $R^{3-\alpha}$. Both cell factors in (79) have the same seminorm on the $D$-cube up to the exact cell symmetries. The upper bound after the square root is therefore $(1+o_a(1))z(\Delta_h^k F)$ with this cube. There is no need to reduce the comparison period farther when $R\gg r$. Any uniform operator estimate below can replace the right side before taking the fine limit.

### Fourier estimate of the signed cell

In (31) set $\delta=d_a/10^4$, $L=\delta/100$, with the harmless mesh rounding as before, and use **taper order** $J=k+2$. Here $d_0$ is large enough that $F$ fits within $\delta/1000$. Write $\widehat F_n^\phi$ for $A_0$ in (31). For every integer $n\ne0$ the single-slot proof of (43) with (68) gives

$$
        \limsup_a z(\widehat F_n^\phi)
         \le e^{\Gamma/N}\min\big(1,(C_1 J/|n|)^J\big),
            \qquad N=M^4,\quad\Gamma=C_2D^{3-\alpha}.
 \tag{80}
$$

To specify the constants, use the additional displacement range $|u|\le H=\delta/1000$ in the one-slot maximization. The support includes at most $L/2+b+H<\delta/100$ in each coordinate on the tails. In the estimate of the derivative, shrink the disk of (27) to a fixed fraction of $H$. This keeps $d_a/L$ and $H/L$ fixed. The proof of (68) works whenever the barrier is violated, however large $\Gamma/N$ may be. For $|n|$ below the threshold multiple of $J$ take the supremum bound and enlarge $C_1$. Thus (80) uses no growing number of independent complex coordinates.

For $k|h|\le L/4$ use the Fejér reconstruction and (28) at fixed geometry as in §14. The constant mode is killed. At mode $n$ the absolute multiplier is $|e^{-2\pi i n h/L}-1|^k\le(2\pi |n h|/L)^k$. Therefore

$$
 \limsup_a z(\Delta_h^k F)
       \le e^{C d^4 R^{-1-\alpha}}
              \left(\frac{C |h|}{d}\right)^k
              \sum_{n\ge1} n^k \min\big(1,(C_1 J/n)^J\big).
$$

Sum the first $O(J)$ powers directly. In the remaining terms use $J-k=2$ and $\sum_{n>x}n^{-2}\le C/x$ for $x\ge1$. The sum is at most $C(C_3 J)^{k+1}\le(C_4 k)^k$. This proves (77) for the asserted fixed steps. The same proof gives the bound on derivatives of limiting translation correlations by sending a **fixed physical difference step** to zero after the fine limit. Indeed at each fixed $R$ the Fourier construction gives a continuous translation limit in the cell norm along a Gram extraction, with the displayed derivative series for every fixed order. Equivalently, equicontinuity (28) and (79) give locally uniform subsequential limits of the scalar correlations, and testing their finite-difference bounds against smooth test functions gives all the corresponding distributional derivative bounds. These derivatives have continuous representatives by the bounds one order higher.

## 35. Native divided differences and torus Fourier coefficients

The order of limits in the preceding Fourier reconstruction deserves attention. Its direct error in the undivided cell norm cannot be divided by $a^k$. There is a separate estimate at **fixed** $R,d,M$, with arbitrary constants at this geometry, that permits the conversion.

First, the one-copy argument of (28) for any given high order $K$ yields

$$
          z(\Delta_h^K F)\le C_{R,d,K}|h|^{K\theta^3/N}
 \tag{81}
$$

for every nonzero native step small enough to fit the stencil within the stated central support. To see the power, put this difference in all copies and split the projected rows as in the one-copy proof. At positive real diagonal displacements in the three prescribed intervals, isolate the marked copy axially, keeping the other differences bounded by $2^K$. The ordinary axial holomorphy bound on a disk of fixed positive radius bounds its $K$-th difference by $C_{R,d,K}|h|^K$, by integration of the $K$-th derivative. At each slit, to pass from the real grid to the strictly shorter interval, interpolate at $K$ consecutive nearby grid points. The Lagrange coefficient sum is bounded by a constant depending on $K$ only, and the error is at most $C_{R,d,K}a^K$ by the Cauchy derivative bound on the longer interval. Use the same estimate through all three slits. Since $|h|\ge a$, the errors do not degrade the stated exponent. Take the $N$-th root. The estimates are uniform in the small additional translations of the base pattern with fixed support slack.

Choose the finite $K$ at this geometry so large that $K\theta^3/N>k+2$. Starting with a noninteger exponent $\beta\in(k+1,k+2)$, descend from $K$ by the exact polynomial identity

$$
     \Delta_{2h}^j=2^j\Delta_h^j+\Delta_h^{j+1}P_j(T_h),
       \qquad P_j(x)=\frac{(1+x)^j-2^j}{x-1}.
$$

If the next order is bounded by $C|h|^{\min(j+1,\beta)}$, iterate the resulting bound for $\Delta_h^j$ with steps $h,2h,\ldots,2^m h$ up to a small fixed admissible length. The terminal term costs $O(2^{-mj})=O(|h|^j)$ by the supremum bound. The sum costs

$$
 C\sum_{l=0}^{m-1}2^{-jl}|2^l h|^{\min(j+1,\beta)}
           \le C' |h|^{\min(j,\beta)} .
$$

There is no equality of the two exponents since $\beta$ is nonintegral. Keep a smaller fixed translation interval at each descent and choose the terminal lengths so that all translates in $P_j$ stay in the previous one. There are finitely many orders. Thus in particular $z(\Delta_h^{k+1}F)\le C_{R,d,k}|h|^{k+1}$ uniformly on an interior interval.

For any native $h$ tending to zero choose a positive integer $m$ with $m|h|$ tending to a prescribed sufficiently small physical $\varepsilon$. Then $\Delta_{mh}^k/(mh)^k$ is an average of translates of $\Delta_h^k/h^k$ by at most $km|h|$. Telescoping the translations in steps $h$ gives the cell-norm error at most $C_{R,d,k}\varepsilon$ by the preceding next-order bound. Use (79) or just the cell triangle inequality. Take the fine upper limit first and then $\varepsilon\downarrow0$ at the **same** geometry. The limiting divided bound is the one in (77). Sequences of steps bounded away from zero already satisfy that bound by the Fourier proof, using subsequences of converging lengths when necessary. Large steps use the trivial $2^k$ estimate as above. This establishes uniformity over all nonzero native steps on the fine upper limits. No estimate uniformly in $R$ of the large constants in (81) has been used.

### Fourier modes

For $p=2\pi n/R$ in the native tangential Brillouin interval put

$$
     c_a(p)=\frac aR\sum_{t\in a\mathbb Z/R\mathbb Z}
            e^{ipt}\,\omega_R[(T_tF)G] .
$$

The normalized mode of a forward difference multiplies this coefficient by $(e^{-ipa}-1)^k$, of magnitude at least $(2a|p|/\pi)^k$. Therefore (77) yields on the fine upper limits

$$
              |c_a(p)|\le e^{C d^4R^{-1-\alpha}}
                                 (C k/(d|p|))^k .
$$

For each fixed $R,p$ with $d|p|$ sufficiently large choose $k$ a small fixed multiple of $d|p|$, rounded down. This gives

$$
                  \limsup_a |c_a(p)|
                       \le C\exp(C d^4 R^{-1-\alpha}-c d|p|).
 \tag{82}
$$

For bounded $d|p|$ enlarge the constant. Taking $d$ a sufficiently small fixed multiple of $\min(r,(|p|R^{1+\alpha})^{1/3})$ yields

$$
        \limsup_a |c_a(p)|
            \le C\exp\!\left[-c |p|
                         \min\big(r,(|p|R^{1+\alpha})^{1/3}\big)\right].
 \tag{83}
$$

If this choice would lie below $d_0$, the exponent is bounded in the allowed large-gap regime and the trivial bound suffices. The integer $k$ in (82) is chosen before the mesh limit at fixed physical torus and mode. No exponential estimate at a mode tending to infinity with the microscopic cutoff follows just by varying this $k$. Equation (77) for a fixed order, on the other hand, controls a polynomial Fourier weight uniformly over all native modes. A fixed tangential momentum vector may be treated by choosing its largest component. The bound includes all homogeneous field and neutral contributions. It is an upper estimate on a correlation or form factor and is not by itself a lower bound for every eigenvalue of the finite torus.
