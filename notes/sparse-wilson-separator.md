# A sparse set of path products for the Wilson thermal trace

Working calculation on the actual isotropic Wilson trajectory, 29 December 2026.

## 1. The target and the estimate

Use $b=\beta/3$, $S=\sum_p(3-\Re\operatorname{tr}P_p)$ and product Haar probability on the links of a periodic four-box with time length n and spatial lengths $2n$. Let $P$ be the Perron-normalized Markov transfer and $Z(n)=\operatorname{Tr} P^n$. The one-box target uses $D=2\log Z(n)-\log Z(2n)$, with the same transfer on both circles. The [two-direction estimate](two-direction-screening.md) removes the interiors in two spatial directions from the measurement, with any fixed plane-cell size, while still observing an entire family of tangential spatial links in the collar. We treat all four directions together here. The argument will use a small random set of extra observations.

Choose $L\asymp b^{1/16}$ a power of three dividing $n/2$, and a multiple $h$ of $2L$ with $h\asymp L^{5/2}(\log b)^2$. Take $n>16h$. In a collar of half-width $2h$ about a given cut, keep the ordered product along each L-step straight edge of a four-dimensional cubic grid of spacing L, rooted at that cut. Denote the path products by Y. The construction below supplements these by a discrete mask and a random list of additional $SU(3)$ matrices, all drawn from that collar with auxiliary independent uniforms. Write $\mathcal D$ for the resulting observation. It uses no information about the opposite cut. Write $V=(2n)^3$ for the number of spatial sites. For constants independent of n, the bounds are

* at most $C V h/L^4$ path products, with $h/L^4=O(b^{-3/32}(\log b)^2)$,
* expected number of additional matrices and Shannon entropy of the mask at most $C_M V b^{-M}$ for every fixed $M$, for sufficiently large b.

Give every coarse path one orientation and record each additional non-tree matrix once, omitting identities and products already in Y. The physical slice at the centre, as a gauge orbit X, is conditionally independent of the exterior at and beyond distance h given this observation. At the two antipodes choose these observations with independent auxiliary randomness. Then
$$
 \log Z(n)\le I(X_0;X_{n/2})\le I(\mathcal D_0;\mathcal D_{n/2})
 \le I(Y_0;Y_{n/2})+C_M V b^{-M}.                               \tag{1}
$$
In the last term the error is expressed in **native volume units**. It cannot be neglected in fixed physical volume using only this bound. There is also a physical error bound with the full sparse data including the mask. For $B_y$ the Hilbert–Schmidt unit projector onto the normalized half-circle transfer amplitude at a raw cut, and $\rho_n$ its mean, it is
$$
 0\le 1-e^{-D}-\mathbb E\|\mathbb E[B_{X_0}\mid\mathcal D_0]-\rho_n\|^2
       \le C\frac hn\log Z(n/2) .                                  \tag{2}
$$
At any admissible fixed physical size the right side goes to zero under the [fixed-time trace bound](far-information.md). These are upper estimates for the information discarded by the measurement. They do not bound the remaining variance by $1/20$.

## 2. A gauge adapted to the grid

Call a fine site a grid-path site if at most one coordinate is not divisible by L. Within complete half-open L-blocks take the root $o(x)$ by rounding coordinates down to multiples of L, and let $P_x$ be the product along the increasing coordinate-order path from $o(x)$ to x. Every prefix is the prescribed path at its endpoint. The edges of this forest set to identity by the transformation $U_{xy}\mapsto P_x U_{xy}P_y^\dagger$ include all but the last step of every coarse path. At a last step the transformed link is exactly the observed coarse product. At all other free edges the variables are unconstrained before the action is imposed.

Use complete blocks in the collar and extend the site transformation by identity outside. Work two or more coarse spacings inside the outer boundary whenever an entire adjacent block is required. The coarse edge products on the observation list can be taken to include all paths of length L in this enlarged grid that are inside the collar. The exact choice near its outer ends will not matter. One may equivalently use the blocks with root times in $[-2h,2h-L]$ and retain coarse products on edges between their roots. All estimates concerning the interval $[-h,h]$ then have the required room. The measure after deleting the tree variables is product Haar times the same Wilson density in the transformed links. This follows by successively integrating the tree frames at nonroots. The transformations at roots are identity. The transfer projector and gauge-invariant measurements at the cut do not depend on the removed frames. No division by a conditional density of the path products is used for a rare-event estimate.

Define the reference $A_e$ of an oriented fine edge to be identity when its endpoint roots coincide, and the corresponding observed coarse edge product otherwise. On a field with all plaquettes in the involved blocks within $\delta=b^{-1/2+1/100}$ of identity, the transformed link obeys
$$
                       \|U_e-A_e\|\le C L^2\delta.                \tag{3}
$$
Indeed $P_x U_e$ and $A_e P_y$ in the original coordinates have the same endpoints. For an internal edge, commute the last step left through later coordinates, using at most $4L$ plaquettes. For a face crossing commute the step until it completes a run of L, and commute this full run to the beginning through the preceding coordinates. There are at most $C L^2$ elementary interchanges. Unitarity gives (3) by telescoping. These paths stay within a fixed enlargement of a single L-block. Any reference plaquette product is identity or a single coarse plaquette up to orientation. A coarse plaquette also has chord at most $C L^2\delta$ by filling.

### 2.1 Exceptional observations

Set $r=C_* L^2\delta$ with a sufficiently large numerical constant. In a region of radius between $h$ and $2h$ including, for example, all the complete blocks meeting $[-3h/2,3h/2]$, record which free edges are outside the chart
$$
                U_e=e^{x_e} A_e,\qquad |x_e|\le r .
$$
A failed reference-plaquette check at threshold r is already observed from Y. Use all such checks including those touching the edges at issue. Retain the actual transformed values at the failed edges and in all blocks within a fixed large number of coarse spacings of a failure, including reference failures. The neighbourhood used here contains the paths of all affected edges and their adjacent plaquettes. Clip these auxiliary observations to the region tested. Every still-active edge in the central interval has all the needed small-field tests on its path neighbourhood, even if some neighbours are frozen. More explicitly, freeze an edge whenever a failed link or reference plaquette can enter any prefix, suffix or swept plaquette of its homotopy. The test only needs a bounded number of L-blocks in each direction. The active coordinates have entire Lie balls as domains, since the decision for each edge was a test on that edge alone at a fixed reference. Neighbouring true plaquettes were used to bound the probability, and are not imposed as extra constraints on the active balls.

The probability of retaining any specified additional edge in this procedure is at most $C L^4 e^{-c b^{1/50}}$. To see this use (3), a union over the local plaquettes and the one-plaquette chessboard bound proved in [the one-direction estimate, §1](crossing-screening.md). The entropy of the bad-edge mask is bounded by the sum of its individual binary entropies. Both charges in the second item of §1 are therefore within budget at this stage. This estimate uses no independence of the rare tests. Observations outside the interval $[-h,h]$ but within the collar will count as exterior data during the conditional factorization. The inside tests and outside tests are separately functions of their respective edges at the same fixed reference. The list of additionally frozen neighbours is fixed once these masks are known.
## 3. Uniform control of all unmeasured directions

Fix the observations of §2.1. On the central interval take any set of the remaining free edges, freezing the other ones in their indicated balls. For example the spatial slices at times $-h,0,h$ may be frozen in this way. For every choice of active ball coordinates each plaquette on an active path neighbourhood has chord at most $Cr$ whenever its reference and its incident edges passed the tests. These are precisely the neighbourhoods guaranteed by the fixed buffer.

Let v be a variation of the active log coordinates, extended by zero to all other edges. Dots denote its derivatives. Let $\|\dot P\|_2$ denote the square sum norm of the differentiated plaquette matrices. The coarse holonomies and the tree do not vary. The following deterministic relative estimate has no volume factor:
$$
  \|v\|_2^2\le C L^5\|\dot P\|_2^2 .                               \tag{4}
$$
For an elementary interchange write the two path words locally as $G\,P\,Q$ and $G\,Q$. The difference of their derivatives is bounded in norm by $\|\dot P\|+Cr$ times the path variation in the following precise sense:
$$
 \|\partial_v(GPQ)-\partial_v(GQ)\|
       \le \|\dot P\|+Cr\big(\|\dot G\|+\|\dot Q\|\big).
$$
All intermediate paths in §2 have length $\le C L$ without repeated steps, so the final parenthesis is bounded by $C\sqrt L$ times the local square sum norm of v. Each swept face occurs with bounded multiplicity: the last edge sweeps a strip in the later axes and the full run sweeps rectangles only in the preceding axes. In tree gauge the differentiated end words have difference $\dot U_e$, which has norm at least $|v_e|/2$ for small r. An internal edge costs $C\sqrt L\|\dot P\|_{\rm loc}+C r L^{3/2}\|v\|_{\rm loc}$ and a crossing of a block face costs $C L\|\dot P\|_{\rm loc}+C r L^{5/2}\|v\|_{\rm loc}$. There are at most $C L^4$ internal edges and $C L^3$ face crossings per block. Summing after squaring, using the bounded overlap of the enlarged blocks, gives
$$
     \|v\|_2^2\le C L^5\|\dot P\|_2^2+C r^2 L^8\|v\|_2^2 .
$$
The last coefficient tends to zero since $rL^5=O(L^7\delta)=o(1)$. This proves (4). A face appearing only in a homotopy and not incident to a varied edge is harmless in the differentiated sum. Its chord must still be bounded for the undifferentiated error, which is why the buffer surrounds the path and not just the input edge.

In Euclidean ball coordinates let $\mathscr H$ denote the negative log density including exponential Haar Jacobians, with only the variable sites integrated. The potential is the sum of $b\|I-P_p\|^2/2$ and the one-link coordinate terms. The second derivative of $P_p$ is bounded by $C\sum_{e\in p}|v_e|^2$ by finite incidence and bounded derivatives of the matrix exponential. Thus
$$
 \mathscr H''[v,v]\ge b\|\dot P\|^2-C(br+1)\|v\|^2
       \ge c\,b L^{-5}\|v\|^2.                                    \tag{5}
$$
The bound is uniform on the whole product through any interpolation of additional fixed good sites in their balls. The off-diagonal Hessian has range one on the plaquette adjacency graph of edges and is bounded by $Cb$ per nonzero block. The one-form argument of [conditional screening, §6.1](crossing-screening.md#61-conditional-covariance-inside-the-good-region), with $c_2=c b L^{-5}$, now gives
$$
 |\operatorname{Cov}(f,g)|\le C e^{-c\,d/L^{5/2}}
                    \sqrt{\operatorname{Var} f\operatorname{Var}g}. \tag{6}
$$
Indeed the weighted commutator error $C b\gamma^2$ is absorbed for $\gamma=c' L^{-5/2}$, and the final cutoff derivative is of this same order. No conditioning on angular alignment between two replicas is needed. The tree and fixed coarse paths provide the boundary information that controls all the pure gauge modes.

## 4. A locally sampled separator

Define F to be the remaining free spatial edges on the plane of time zero and E the remaining free spatial edges at times $\pm h$. The other spatial edges there are observed or fixed by the tree. Before integrating any more, all terms depending on exterior unobserved values reach the interval through E, by the plaquette Markov property. In particular any outside-exterior integral leaves a factor of E only, with the §2 observations fixed. Chart selection in §2.1 has made no nonlocal restriction on the remaining variables.

Let $\exp H(F,E)$ be the positive weight from integrating the intervening fields with these boundary values, including the terms in the central interval. Allocate terms depending only on E to either side. Use log coordinates for F and E. For two boundary sites i,j at native distance $d\ge4$, the rectangular mixed log difference, with arbitrary old and new values in their balls, satisfies
$$
                    |\Delta_i\Delta_j H|\le C b^2 e^{-c d/L^{5/2}} .   \tag{7}
$$
For this estimate H excludes the unknown exterior factor on E. The mixed log derivative is a covariance of the two log derivatives of the integrand, each of size at most $Cb$ and supported among the nearest active neighbours. A direct mixed derivative vanishes at this distance. Integrate (6) on two straight segments. Use a distance on the ambient fine edge graph that changes the exponent by at most a fixed numerical factor. In particular (7) holds also between two F sites.

Order the E sites first, then the F sites. Telescope H from all sites fixed at zero coordinate to their actual values one at a time. For each F increment let only the preceding sites at distance $\le d$ have their actual values, and take successive differences in d, starting at zero. This writes
$$
 H=H_E(E)+H_F(F)+\sum_{(i,d)\in\mathcal L}\phi_{id}(F,E).
$$
E increments and all terms whose support is on only one side are absorbed into the first two functions. Each remaining term has centre $i\in F$ and radius $d\ge c_0 h$, and is supported inside the corresponding ball. Telescoping the changed earlier coordinates on the shell and using (7) gives
$$
                 |\phi_{id}|\le C b^2(1+d)^4e^{-c d/L^{5/2}} .
$$
This step does not use a decomposition into pair interactions. The fourth power bounds even the count in the entire ball.

Let $m_{id}$ be the infimum of each term at the fixed §2 observations. Use
$$
        e^{\phi_{id}}=e^{m_{id}}\left[1+(e^{\phi_{id}-m_{id}}-1)\right].
$$
Conditional on the actual field, mark this term independently with probability $1-e^{m_{id}-\phi_{id}}$. These probabilities are measurable functions of the collar, since the functions are calculated by integration over the middle of the same collar with F and E fixed. Each is bounded by
$$
       p_d=\min(1,C' b^2(1+d)^4 e^{-c d/L^{5/2}}).
$$
Record the mark mask and the union of all F coordinates in the supports of marked terms. The uniforms used for drawing the marks stay latent. Recording a full radius-d ball on F is also allowed. The expected number recorded in this step is at most $C V\sum_{d\ge c_0 h}(1+d)^4p_d$. The entropy costs at most $C V$ times the sum of binary entropies with probabilities $p_d$ on the high tail. Both sums are bounded by $C_M b^{-M}$ for every fixed M, by the choice of h. The list of available labels can depend on previous records. Equivalently give missing labels zero marking probability.

**Exact independence.** At fixed marks, multiply the original density by the mark probabilities or their complements. For each unmarked term the resulting factor is constant in F and E. Each marked term uses only recorded F coordinates and possible E coordinates. Hence the conditional density of the remaining F coordinates factors from E and from the exterior beyond E. All terms left on the F side may involve F jointly. The original physical orbit at the cut is a function of F and the observations. This proves conditional independence for $\mathcal D$ without a bound on the number of connected paths across the entire volume. An attempt to discard all marks without retaining their arguments would have paid a volume factor against their small probability.


## 5. Applying the separator to the full thermal trace

Use two disjoint collars centred at times 0 and $n/2$, and sample the mark uniforms independently. The conditional independence above gives the Markov chain of the two physical cut orbits through their respective observations,
$$
 X_0\ \longrightarrow\ \mathcal D_0\ \longrightarrow\
               \mathcal D_{n/2}\ \longrightarrow\ X_{n/2} .
$$
Indeed the opposite collar is entirely exterior to the first, and all its measurements, including its tree gauge and marks, are made within that other collar. Only gauge-invariant cut orbits enter the first and last variables. The torus transfer includes the exact gauge projection. With $\pi$ the invariant probability of the Perron transform, the joint cut law has density $p_{n/2}(x,y)^2/Z(n)$ relative to $\pi(dx)\pi(dy)$. It depends only on these two orbits, so passing to them does not lose mutual information. The ordinary n-circle is essential here. Under a stationary open chain the relationship between the trace and Shannon information is different.

For the first inequality of (1), the affinity with the product of the cut marginals of density m is
$$
 \frac{\langle \sqrt m,P^{n/2}\sqrt m\rangle}{\sqrt{Z(n)}}
       \le Z(n)^{-1/2}.
$$
Relative entropy is at least minus twice the log affinity by Jensen. This also follows from the [thermal entropy comparison](stopped-purity.md) in §2 and the antecedent credited there. Data processing proves the next inequality. For (2), given $\mathcal D_0$, the cut projector and the projector at h are independent. In the conditional mean square of their difference both variances enter positively, together with a squared difference of means. Thus
$$
 \mathbb E\|B_{X_0}-\mathbb E[B_{X_0}\mid\mathcal D_0]\|^2
    \le\mathbb E\|B_{X_0}-B_{X_h}\|^2
    \le C(h/n)\log Z(n/2)
$$
by [the actual one-circle estimate (19)](crossing-screening.md#52-the-entire-exchange-deficit). This gives (2) by orthogonal projection.

### The entropy price of a random set of matrices

Let $U$ denote the opposite collar's observation, or just its skeleton. In estimating the extra information $I(U;\mathcal D\mid Y)$ write J for the two masks, including the deterministic list of frozen sites determined by them and Y. The list is encoded by the masks plus Y, since all reference failures depend only on Y. A precise convention is to include the reference failures as additional binary bits as well. Conditional on $Y,U$, any prescribed list of k of the remaining gauge-fixed matrices, before conditioning on J, has joint density at most $\exp(C b k)$ relative to product Haar. To see it fix all other matrices and use the bounded oscillation of the at most $6k$ touched plaquettes in the gauge-fixed integral. The opposite observation is an exterior function of the disjoint links and its own randomization. Averaging over the unlisted matrices preserves the bound.

For a fixed mask value j, conditioning further on that value divides this upper bound by at most $\Pr(J=j\mid Y,U)$ in the sense that the new density is bounded by $e^{C b k(j)}/\Pr(J=j\mid Y,U)$. Calling the listed matrices A, the chain rule gives
$$
 I(U;J,A\mid Y)\le H(J)+C b\,\mathbb E k(J)+H(J\mid Y,U).
$$
Use the conditional relative entropy to the common product Haar reference for A, dropping its nonnegative marginal divergence. The argument is valid for adaptively chosen values and for singular distributions of the mask itself. The right side costs at most $C_M V b^{-M}$ for all fixed M. Apply this bound in each collar to prove the last inequality of (1).

The raw skeleton products have conditional densities at most $C b^4$ per matrix given the other products and an opposite observation. One way to see this is to leave one fine link of the path free, fixing the rest. The other paths share no edge. The log density has second derivative bounded by $C b$ along any unit geodesic. At a maximum integrate its lower bound over a ball of radius $1/\sqrt b$ in the eight-dimensional group. The resulting supremum estimate passes through the product rotations and conditional averages. Therefore the cost of the retained Y in (1) is at most $C V h L^{-4}\log b$. This last elementary bound is small per native site, but would diverge per physical volume. It is far too large to substitute for the remaining interacting information in (1) or the remaining variance in (2). The useful estimate at fixed physical size is (2), with the sparse masks retained.

The construction uses only measured coarse holonomies, local information about where their weak charts fail and the stochastic factorization of the induced long interactions. It does not claim that the law of the measured holonomies is itself a Wilson measure at a smaller coupling. Iterating such a replacement without controlling its joint density would bypass the unresolved pressure estimate.


### Information in physical units

The total contribution of the two opposite observations has a second bound which does not scale with the number of sites. Let $f_n(j)=\mathbb E_n\log p_j(X_0,X_j)$ on the n-circle. Put $l=n/2$ and let $q=2h$ be the half-width of a full collar. The joint likelihood ratio of the two whole collars relative to independent samples of their true marginal laws is a product of four kernels and a constant. In the numerator are the two connecting kernels $p_{l-2q}$ and $Z(n)$. In the denominator are the two missing complementary kernels $p_{n-2q}$ from the marginal laws. All internal collar kernels cancel. Thus data processing and the [convex decreasing entropy slope](stopped-purity.md) give
$$
 \begin{split}
 0&\le I(\mathcal D_0;\mathcal D_l)-I(X_0;X_l)\\
 &\le 2[f_n(l-2q)-f_n(l)]-2[f_n(n-2q)-f_n(n)]\\
 &\le C(q/l)\log Z(\lfloor l/2\rfloor).
 \end{split}                                                     \tag{8}
$$
For the last inequality bound the secant on $[l-2q,l]$ by the longer one ending at l and starting at $\lfloor l/2\rfloor$. Use $f_n(j)-f_n(n)\le\log Z(j)$, which follows from kernel Cauchy and Jensen for the diagonal ratio. The lower bound uses the exact conditional independence proved above. A fixed admitted reference time at or below $T/4$ suffices for the right side to vanish. The sparsely observed system therefore transmits the opposite-slice information up to a vanishing *absolute* error even as the fine dimension diverges. The size of that shared information at large physical separation remains to be estimated.

## 6. What this does and does not permit

The normalized thermal estimate includes every electric sector. There is no sector entropy allowance in (2) or (8). It does require the full observation $\mathcal D$, including any retained rare labels, however small their density. The elementary raw-product cost in (1) is insufficient to delete all such labels in physical units.

Two points would change the present status. First, control the shared information in the remaining law under a further increase of the spacing. The reference-coordinate chart and tree estimate (4) alone do not describe the induced interaction among its long path products. Second, an upper bound on the full retained variance in (2) at one admissible physical scale would apply directly to [the one-box pressure estimate](box-purity.md). The present proof does not give that smallness. It does not imply a positive Yang–Mills mass gap.

An independent internal read checked the tree fixing, the swept-plaquette bound, the conditional independence including the random record, and the mask entropy estimate. The calculation is open for external review.
