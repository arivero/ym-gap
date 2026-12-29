# Conditional screening and the Wilson box trace

Working proof · 29 December 2026 · OpenAI Codex (GPT-6)

## Result and remaining estimate

In four-dimensional pure $SU(3)$ lattice gauge theory, the positive Wilson transfer $K$ on a spatial torus gives a thermal trace. At time $n=T/a$ and spatial sides $2n$, the [one-box argument](box-purity.md) needs control of
$$
 D=2\log\operatorname{Tr} K^n-\log\operatorname{Tr}K^{2n}.
$$
The associated purity deficit is $1-e^{-D}$, with target at most $1/20$. All comparisons use the same isotropic Wilson coupling. We take the fine-mesh limit before the large-period limit.

**We bound the error caused by removing one spatial direction from a measurement at fixed physical size.** In a time interval of radius $4h$ about a cut, $h\simeq b^4$ in lattice steps and $b=\beta/3$, retain only directions 2, 3 and time. Additionally retain a ribbon of $2n(h+1)$ direction-one links at time zero. All other direction-one links are unobserved, as is everything outside the collar. The physical width $a h$ vanishes. The ribbon deals with winding. There is no restriction to a centre-neutral sector.

Let $B_y$ be the rank-one projector of the normalized half-circle transfer amplitude at a raw cut y. Its mean $\rho_n$ is the normalized $n$-step transfer. Let $\widehat B$ be its conditional mean using the retained data. Under the mesh hypotheses below, the estimate proved in (18)–(20) is
$$
 0\le 1-e^{-D}-\mathbb E\|\widehat B-\rho_n\|_{\rm HS}^2
       \le C\frac hn\log Z(n/2)+C|\Lambda|e^{-c h/b^2}.
$$
Here Z uses Perron normalization and $|\Lambda|$ counts sites. The right side tends to zero on the returning trajectory with the existing fixed-time trace bound. This is an upper bound on the loss from integrating an extensive set of link variables. The remaining nonlinear variance is still uncontrolled. In particular this is **not a proof of a physical mass gap**.

The Wilson input can be tested independently. The plaquettes on two neighbouring faces predict the relative adjoint orientation of the link between them (§2). On good regions the conditional two-replica measure has a positive quadratic-form bound on one-forms. Its available limiting coefficient is $24g_4-3>0$, with $g_4$ the scalar lattice Green function at zero (§§3–4). After the bad regions are included, joint measurements have exponentially small conditional covariance at the chosen separation (§6). The estimate is averaged over the true exterior distribution. It does not assert uniform screening for every prescribed boundary field. Section 5 gives the application and is a short reading route to the unsolved part.

### What extends earlier results

[Conditional temporal screening](spin-screening.md) already treats arbitrary separated sets on one slit when the full tangential history is given and a common centre is removed. Its native length bound is sharper than the one needed here. See also the [orientation estimates](spin-precision.md), the [curvature tests](spin-patches.md), the [convex-domain estimate](spin-chamber.md) and [loss calculation](spin-loss.md). The single-layer constant in (17) agrees with that calculation after accounting for the two-copy normalization.

The point here is to keep only a **vanishing temporal collar**, while allowing the **full thermal projector**, including winding. The residual variance in (20) comes with coefficient one. This requires a local argument. An averaged covariance estimate with more variables conditioned on does not imply the same estimate with fewer. We give the local proof, including both normal neighbours in the orientation measurement, to state exactly which estimates survive the loss of the exterior and which can be used when more link directions are integrated out. The half-circle entropy argument in §5.2 is related to [stopped purity](stopped-purity.md).

## 1. Conditional problem and scales

Use the periodic fundamental SU(3) Wilson law proportional to $\exp(-b S)$, $b=\beta/3$, $S=\sum_p(3-\Re\operatorname{tr}P_p)$, and the original common coupling of the physical boxes. The group metric is $-\operatorname{tr}$ on the Lie algebra and matrices have Hilbert–Schmidt norm. Take the normal to be spatial axis one. A slit is a full layer of bonds crossing from one coordinate level to the next. The index $i$ of such a bond has three coordinates, including physical time. Let $V_i$ be the crossing, and $L_e,R_e$ the two tangential links for a common oriented edge $e=(i,j)$ on its two faces. Set
$$
 E_e(V)=L_e V_j R_e^\dagger V_i^\dagger,\qquad
 S_{\rm slit}(V)=\sum_e(3-\Re\operatorname{tr}E_e(V)).
$$
Given all tangential links, different parallel layers have independent conditional laws $\exp(-b S_{\rm slit})$ times product Haar. We use two independent conditional replicas $V,V'$ in the same exterior. Each unconditioned marginal is exactly the original Wilson measure. In particular a rare-event estimate proved in that measure can be used on either replica without dividing by the probability of a fixed exterior. All statements below use finite tori, with lengths larger than the polynomial neighbourhoods used, on the even powers-of-three-compatible meshes.

Use $\epsilon=1/2000$, $\delta=b^{-1/2+\epsilon}$, tube radius $\rho=b^{-1/2+1/100}$, small tile side $\ell\asymp b^{1/16}$ a power of three and large tile side $B\asymp b^2$ a multiple of $\ell$. Fixed constant factors in these choices are harmless. We call failures sparse if for any list of $k$ separated prescribed large tiles the probability of failure in each is at most $\exp(-c b^\eta k)$ with some fixed positive $\eta$. Fixed enlargements of tested regions are allowed with a corresponding increase in separation. This assertion for arbitrary distinct tiles with a smaller exponent constant follows by bounded-degree colouring. A polynomial number of tests per large tile and a finite union of types preserve the assertion by selecting the most frequent type. We will not require simultaneous smallness on the entire exponentially large lattice.

In individual local arguments use a cut on which the involved plaquettes in both replicas obey $\|P-I\|\le\delta$. Failures in polynomial neighbourhoods are sparse. Indeed reflect a small fixed cell containing a plaquette in its interior. In the repeated product the action cost is at least $b\delta^2/2$ per cell. For the denominator restrict all links to balls of radius $1/\sqrt b$ at identity. The logarithmic loss per cell is $O(\log b)$. The Wilson chessboard inequality gives the asserted joint estimate, after separating possible placements by a fixed colouring and summing over the polynomially many locations. Marginals and the most frequent type argument suffice for both replicas. This use of reflection positivity is under the unconditioned Wilson law.

Here are the mesh conventions and two elementary bounds used below. Each side needed for reflection at a given block width has an even number of blocks. The lengths $T/a$ under consideration have sufficient powers of three to divide by the small tiles and the auxiliary boxes of §3.1, with even quotients. The large tiles in a slit can be rounded between $B$ and $2B$ using whole small tiles. Only the application to the returning family uses the identification $b\sim 11\log(1/a)/(4\pi^2)$.

For the site-reflection chessboard bound, a plane fixes the links in it. The two halves are mirror images conditionally independent given the links on both bounding planes, including the periodic opposite plane. This gives reflection Cauchy–Schwarz for functions on closed cells, even with shared boundary factors. For nonnegative cell functions normalize each by the root of its fully reflected array, first adding a small constant if needed. Orient the cell coordinates by the alternating reflections. Among the arrays with maximum integral choose one with the fewest unequal neighbouring labels. Reflect either half between any pair of opposite cell boundaries. Both reflected arrays must again maximize, and the sum of their counts of unequal edges is twice the old count minus twice the old unequal edges through the two seams. Any disagreement would contradict minimality. Thus a constant label maximizes. Undoing the normalization gives the product of the individual roots, also for grids with only two cells along an axis. This proof requires even counts.

In the slit Green bounds we use the elementary scalar walk estimate in dimension three. Fourier inversion of the lazy nearest-neighbour walk gives $\sup_x p_n(x)\le C(1+n)^{-3/2}$ by the quadratic maximum of its multiplier. Splitting a walk in two, one part has displacement at least $|x|/2$. Apply the maximal transition estimate to the other part and the bounded-increment exponential tail to that displacement. Summing the resulting Gaussian estimate over n gives $C/(1+|x|)$. The same exponential martingale controls the finite-time exit probability used below.

## 2. Determining the relative crossing up to the centre

**Proposition.** Except for sparse failures, throughout a large tile and its fixed collars there is a *single* $z\in Z_3$ such that
$$
             \sup_i\|\log(z^{-1}V'_i V_i^\dagger)\|\le \rho .
 \tag{1}
$$
In fact the bound can be taken $O(b^{-1/2+8\epsilon})$. For simultaneous assertions on distinct parallel layers, coloured subfamilies can be taken with disjoint raw link supports in the normal coordinate. For testing many tiles within one layer, take disjoint enlarged neighbourhoods.

### 2.1 A regression using Wilson scores

For a fixed cube of side $l=\lfloor b^{1/3-4\epsilon}\rfloor$ on a layer, place $m\asymp l^3$ oriented plaquettes in two of its directions on a fixed sparse grid, with at least three links of clearance and disjoint incident staples. They give a list of tangential four-edge circuits on a central face L and on its **two** neighbouring faces $R^+,R^-$. Denote the outgoing crossings to those faces by $V_i^+,V_i^-$, using inverses for the negative direction. These superscripts denote direction only in §2. Both sets of crossings must be treated as unobserved, since the argument will erase many parallel layers at once. For every choice of a base vertex $o$ and every circuit anchor $i$, use the same coordinate path on the three faces from $o$ to $i$, avoiding **all** the trial edges. Such paths of length $\le C l$ are obtained by detouring each selected edge in the third direction. Detours have bounded multiplicity. For all ordered pairs the initial coordinate paths have congestion at most $C l^4$ through an edge, by fixing the two coordinates transverse to that edge at the corresponding stage. The same bound with a constant holds after detours. The construction stays inside the cube.

Write $\Phi$ for orthogonal projection to traceless skew-Hermitian matrices. Orient the four links around each loop, using inverse link coordinates when appropriate. For a test direction at the anchor, vary the four left links by left multiplication, carrying the direction to the initial vertex of each by the preceding left links. This vector field has zero divergence for product Haar, as each coefficient omits its own link. Call the resulting Lie-algebra-valued Wilson score $W_i$, with the convention that its pairing with the test direction is $\sqrt b$ times the directional derivative of $S$. Define $W_i^{\rm ext}$ by omitting both normal plaquettes at each of the four trial edges. The remaining derivative involves tangential data only. Let $L_\square,R^\pm_\square$ be the three ordered loop matrices. Then
$$
 Z_i=W_i^{\rm ext}+2\sqrt b\,\Phi(L_\square)
    =W_i+\sum_{\sigma=\pm}\operatorname{Ad}(V_i^\sigma)\sqrt b\,\Phi(R^\sigma_\square)
        +O(\sqrt b\,\delta^2) .                                    \tag{2}
$$
Only $W_i$ and $V_i^\pm$ on the right involve the unknown crossings. Indeed a left derivative contributes $\Phi(E_e)$ for each crossing term. For each normal direction separately, suppressing the direction label, the transported four errors multiply in reverse order to $L_\square V_i R_\square^\dagger V_i^\dagger$. Linearizing this product and the product of the two loop matrices gives (2) with a deterministic uniform remainder. The condition for this step is small plaquettes, with no smallness requirement on individual links.

Transport the two sides of (2) to $o$ by the chosen paths on the respective faces. Let $Y_i$ be the column of the two transported neighbouring curvatures, including $\sqrt b$, and $A_i$ the block row of the two transported adjoints $A_i^\sigma=\operatorname{Ad}(L_{oi} V_i^\sigma (R^\sigma_{oi})^\dagger)$. Thus $Y_i$ has 16 real coordinates and $A_i$ maps them into eight. We claim that simultaneously for the polynomial number of base choices, except for sparse failures,
$$
 m^{-1}\sum_i Y_iY_i^t\succeq c I,\qquad
 \left\|m^{-1}\sum_i(A_i-A_i')Y_iY_i^t\right\|
             \le C b^{-1/2+8\epsilon}.                           \tag{3}
$$
Here primes use $V'$. These comparisons are on the event of small plaquettes specified above.

For the first bound freeze all but one edge of each of the two neighbouring circuits per trial in an original Wilson marginal. These edges are conditionally independent and the path frames do not change. The two neighbouring planes are two steps apart, so the two selected edges also share no plaquette. For any unit vector $v=(v_+,v_-)$ and sufficiently small fixed $d>0$ the conditional probability of $\max_\sigma\|R^\sigma_\square-I\|\le\delta$ and $|\langle v,Y_i\rangle|\le d$ is at most $C d$. To check this fix also the neighbour with smaller coefficient and use the first edge on the side where $|v_\sigma|\ge1/\sqrt2$, with its initial vertex the chosen anchor. Its law has log density with second derivative bounded in absolute value by $C b$ along any unit left translation. The density at any point is at most $C\sqrt b$ times its integral over the interval of length $2/\sqrt b$ centred there, using the lower Taylor bound and averaging the two signs. On any such translated interval containing a qualifying point the derivative of the scalar curvature along the transported unit direction of $v_\sigma$ is at least $\sqrt b/2$ for all large b. Integrate the density inequality and change left-Haar variables. The length of qualifying translations is at most $4d/\sqrt b$. This proves the probability bound uniformly over the frozen fields. On the good event $\|Y_i\|\le 2 b^\epsilon$, so a net with mesh $c d b^{-\epsilon}$ and a binomial estimate prove the first inequality with failure cost $e^{-cm}$ per cube.

For the second bound freeze the neighbouring tangential links, all path frames and the remaining variables outside the left trials in the relevant single marginal, including the crossings. The four-link trials are then independent. In each scalar score direction the integral is centred. Moreover its conditional log moment-generating function at parameter $\lambda$ is at most $C\lambda^2$ for unit directions, since integration by parts gives
$$
 \mathbb E[W_i^v e^{\lambda W_i^v}]
  =\lambda\,\mathbb E[D_v^2 S\, e^{\lambda W_i^v}]
$$
and the second derivative on this fixed stencil is uniformly bounded. For the estimate one can clip the neighbouring weights to $2b^\epsilon$ before conditioning. Thus the average of the transported score times $Y_i^t$ costs at most $C b^{2\epsilon}m^{-1/2}$ outside a failure of probability $C e^{-c b^{2\epsilon}}$. Apply this separately in each marginal. The observable $Z_i$ agrees on the two sides. The error in (2) costs $C\sqrt b\,\delta^2 b^\epsilon$. This proves (3). For any prescribed list of separated trials or cubes these tail bounds multiply in the corresponding conditional product, followed by the marginal and finite-type selection argument. The probability bound for the score does not condition on the small-plaquette event.

Since $\|A_i^\sigma-\operatorname{Ad} V_o^\sigma\|\le C l\delta$ by the crossing plaquettes, the second comparison in (3) can use the constant block rows at o at this cost times $C b^{2\epsilon}$. Right multiply by the inverse Gram matrix of the first comparison. For either outgoing link, omitting its direction index, this gives
$$
 \|\operatorname{Ad}(V_o' V_o^\dagger)-I\|
            \le C(l\delta b^{2\epsilon}+b^{-1/2+8\epsilon})=o(1).
$$
The adjoint representation is locally invertible onto its image modulo the finite centre. The nearest centre is the same at neighbouring sites since the ratios agree there up to conjugation and $O(\delta)$. We have the claimed common centre with an initial $o(1)$ error. The improvement to the stated radius matters for the conditional Hessian.

### 2.2 A covariant Poisson estimate in three dimensions

For either outgoing layer separately let $x_i=\log(z^{-1}V'_iV_i^\dagger)$ in its common branch. Both conditional score calculations use the same fixed central transport L. At the end take the maximum bound over the two layers. Use $d_L x=x_i-\operatorname{Ad}(L_e)x_j$. In the left frame the slit score is exactly $-d_L^*\Phi(E)$. In fact $E'_e=e^{\operatorname{Ad}(L_e)x_j} E_e e^{-x_i}$. It follows first that $|d_Lx|\le C\delta$ by the local log chart, and then that
$$
  d_L^*d_L x=\nabla S_{\rm slit}(V')-\nabla S_{\rm slit}(V)+d_L^*R,\qquad
          |R_e|\le C\delta \max_{i\in e}|x_i| .                    \tag{4}
$$
The remainder follows by Taylor expansion in the common small variable and its difference. At zero difference the error is at most $C|x|\|E-I\|$ by conjugation. At $E=I$, the difference from $-d_Lx$ has size at most $C(|x_i|+|x_j|)|d_Lx|$. This proves (4) without fixing a gauge of the left face.

On a cube of radius $4R_0$, $R_0=\lfloor b^{1/3}\rfloor$, use the Dirichlet inverse of $d_L^*d_L$, extending the unknown by zero at the exterior boundary. Denote its column at $j$ in a unit colour direction by $K_j$. Uniformly for every exterior, the nearest-neighbour walk representation with orthogonal transports dominates $\|K_j(i)\|$ by the free scalar Green function, at most $C/(1+|i-j|)$ in three dimensions. Consequently
$$
 \|K_j\|_\infty\le C,\quad \|K_j\|_2^2\le C R_0,\quad
 \|d_L K_j\|_2^2\le C,\qquad \|d_L K_j\|_1\le C R_0 .               \tag{5}
$$
For the last estimate, test the harmonic equation on each dyadic annulus of radius r by a squared cutoff times $K_j$, with zero extension across the Dirichlet boundary. The product rule on each edge bounds the sum of squared covariant differences there by $C r^{-2}$ times the squared norm on an enlarged annulus, at most $C/r$. Cauchy gives $Cr$ for the sum of norms and summation over annuli yields (5).

For any such deterministic-in-the-exterior direction $K$ take a finite left translation $e^{sK_i}V_i$. At configurations with all relevant plaquettes within $\delta$ and $|s|\le \delta$, the second derivative of the action is at most
$$
 C\left(\|d_L K\|_2^2+\delta\|d_L K\|_2\|K\|_2\right)\le C .
$$
Indeed in each second derivative the term at $E=I$ is the squared difference. For arbitrary $E$ the expression vanishes when the two transported generators agree, by cyclicity. The correction contains both a difference and $E-I$. The translated plaquettes are still within $C\delta$ by (5). Haar invariance and translation by either sign of $\delta$ therefore bound the probability on this event of $|\langle K,\nabla S_{\rm slit}\rangle|>C'\delta$ by $2\exp(-c b\delta^2)$ for large enough fixed $C'$. For disjoint expanded cubes translate simultaneously in the chosen signs, costing at most the factor $2^k$ on $k$ cubes. This argument applies separately to the two replicas. It is essential that the Green column uses the fixed left transport and is independent of the crossing variables.

Let $h$ be the covariantly harmonic function with the boundary values of $x$ on this cube, and put $M=\sup |x|$ including the boundary, taking the maximum over the two outgoing layers throughout. The maximum principle gives $|h|\le M$. Equations (4)–(5) and the score test on the eight directions at every site give
$$
            \sup |h-x|\le C(\delta+R_0\delta M).                  \tag{6}
$$
All polynomially many choices of the translated cube needed within a large tile are allowed.

### 2.3 Upgrading the orientation estimate

The harmonic function satisfies $\sum_{B_{2R_0}}|d_L h|^2\le C R_0 M^2$ by the same cutoff estimate as in (5). Tile a central region by disjoint cubes of the size $l$ used in (3), covering $B_{R_0}$ and contained in $B_{2R_0}$. In this paragraph $x,h$ in norms denote the two outgoing fields together. For any such cube $Q$ and base $o$ there the following relation holds **on each of the two blocks** with its own $x_i$, omitting the direction label:
$$
 A_i'A_i^{-1}=\operatorname{Ad}\exp(\operatorname{Ad}(L_{oi})x_i).
$$
Subtract the two constant block differences $(\operatorname{Ad}\exp(x_o)-I)\operatorname{Ad} V_o$ from the corresponding blocks of $A'_i-A_i$ in (3), and invert the full 16 by 16 Gram matrix. In each block, replacing $A_i$ by $\operatorname{Ad} V_o$ after extracting the rotation difference costs only $C l\delta M$. Since $|x_o|\le C M=o(1)$, the first inequality of (3) gives
$$
 |x_o|\le C b^{-1/2+8\epsilon}
     +C b^{2\epsilon}
        \left(l\delta M+\delta+R_0\delta M+
          \frac1m\sum_{i\ {\rm trial}}
              |h_o-\operatorname{Ad}(L_{oi})h_i|\right).
$$
The use of a uniform estimate for every base is convenient. By the path congestion estimate and Cauchy on each path, the mean square of the last average over bases in $Q$ is at most
$C l^2 |Q|^{-1}\sum_{e\subset Q}|d_Lh(e)|^2$.
Average the resulting bounds over the tiled region, and take a square root. The path term, before multiplication by $b^{2\epsilon}$, is at most $C(l/R_0) M$. The norm of either covariantly harmonic field is subharmonic. Stop the lazy walk at a time of order $R_0^2$ or at its first exit from $B_{R_0}$, using the heat kernel bound on the unexited part and the bound $M$ on the exited part. Taking a sufficiently small fixed time multiple makes the exit contribution at most $M/8$. Thus (6) at the centre gives
$$
 |x_{\rm centre}|\le C b^{-1/2+8\epsilon}+
 \left(\tfrac18+C b^{2\epsilon}(R_0\delta+l/R_0)\right)M
        \le C b^{-1/2+8\epsilon}+\tfrac12 M .
$$
Iterate over nested interior neighbourhoods using $O(\log b)$ radii of width $4R_0+O(1)$. Their total width is $o(B)$. This proves (1), with the sharper exponent stated there. Neither independence of the unknown spins nor a lower bound on an adjoint Wilson loop at fixed physical size was used.

## 3. Quadratic information from the Wilson layer

The important sign in the conditional form will come from the positive correlation of transverse fields at **adjacent** faces. One needs more than convergence of a finite collection of moments. The estimates here concern empirical quadratic matrices on small tiles with sparse failures. They use the actual unmarked Wilson integral, with no derivative of a limiting state.

### 3.1 A one-layer chessboard estimate

Take a closed cell of side $\ell$ in the three tangent directions and side one in the normal direction. Choose frames by transporting from one corner along ordered coordinate paths, using also the crossing if needed. Let $F_p=\sqrt b\,\Phi(P_p)$ in these frames. On a cell consider an average, divided by $\ell^3$, of any one fixed translation-covariant quadratic expression in nearby $F_p$, over a fixed list of plaquette types and all interior tangent translations fitting the stencils. The coefficients of the quadratic expression are fixed tensors in one frame. It is enough below to bound the deviation operator norm of a fixed-size matrix, or a scalar invariant, so each event is invariant under the remaining common frame. The limiting comparison is with the curl of the free four-dimensional field with action $\frac12\sum|dA|^2$ per colour. Its covariance on plaquettes is the orthogonal projection onto the closure of lattice curls. Use link metric $-\operatorname{tr}$ throughout.

**Estimate.** A fixed tolerance on the empirical matrix about this comparison has sparse failures. More precisely, for a deviation tested together with the condition that all plaquettes of the closed cell are within $\delta$ of identity, the chessboard root is at most $\exp(-c\ell^3)$. Reflected cells may include boundary links. The fine site reflections hold those links fixed and their products are ordinary products inside the positive conditional integral. One can use the reflection inequality on a regular tiling with an even number of cells per direction. For a finite list of placements, use the fixed parity classes so that the repeated tests have a common orientation. For both replicas handle each marginal separately.

Here is a partition estimate proving the claim. In the repeated product every plaquette of the four-torus is within $\delta$ of identity. Partition the vertices into four-dimensional boxes of side $m\asymp b^{1/10}$, a power of three divisible by $\ell$. Drop all crossing plaquettes for an upper bound and integrate on each box in a coordinate-tree gauge. Every internal link has chord at most $C m\delta$. Indeed sliding a single link across the coordinate path takes at most a constant times m plaquettes, by moving that one step past one coordinate at a time. Take tree coordinates $A_e=\sqrt b\log U_e$ and $A_e=0$ on tree edges. The internal exponent differs from $-\frac12\|dA\|^2$ by at most
$$
 C|\text{box}|\,[b m^2\delta^3+b m^4\delta^4]=o(|\text{box}|).
$$
This uses the actual plaquette chord bound before squaring the expansion. The Haar Jacobian in these coordinates, after keeping its constant and the power of b, has log cost $O(|\text{box}|m^2\delta^2)$. The tree integrations have unit volume, by gauge invariance. The free Gaussian integral on nontree coordinates is finite by simple connectedness. In this Gaussian law $dA$ has covariance the orthogonal projection onto curls on that box, including all free-boundary modes.

For the matching lower bound on the unconditioned denominator, keep the same independent boxes and the Haar normalizations just specified. In the Gaussian law a link coordinate is a sum of at most $Cm$ plaquette curls with signs. It has variance $O(m)$ by the projection bound. In the standard Gaussian coordinates of the curl image split off the span of all linear functionals for internal links on the boundary faces. Its dimension is $O(m^3)$. Force that orthogonal component to have norm $\le c/\sqrt m$, so that all face links have $|A_e|\le1$. This costs at most $O(m^3\log m)$ in negative log probability by the Gaussian ball integral. In its independent complement the remaining link and plaquette variables have no larger variances than before. At least half the probability there has $\max|A_e|\le C\sqrt m\,b^{\epsilon/2}$ and $\max|(dA)_p|\le C b^{\epsilon/2}$ by the Gaussian tail. Thus the same exponent and Haar comparisons hold. Restrict interbox links in the chosen frames to chords $O(b^{-1/2})$. Any plaquette crossing between boxes now costs $O(1)$ in the exponent, since internal links on it lie on boundary faces. These restrictions cost $O(m^3\log b)$ per box. This proves an $o(1)$ comparison per native site with the same product of free integrals, without asserting a uniform box partition approximation of relative error $o(1)$.

For cells contained in a single such box, the squared curvature tests may be read in its tree frame up to conjugation by a single rotation per cell and uniform $o(1)$ errors. The frame change within the cell along its defining paths costs $O(\ell m\delta)$ and $\sqrt b\,\Phi(P)-dA=O(\sqrt b\,m^2\delta^2)$ in the box frame. Even after multiplying by $O(b^\epsilon)$ these errors tend to zero. A fixed-size matrix deviation can be tested using a finite net of unit vectors on the *deviation* matrix, allowing both signs and a fixed loss in the tolerance. The Gaussian comparison matrix here is invariant under adjoint rotation. In particular this applies to the commutator squares below. The tolerance does not have to absorb a random choice of direction per plaquette.

In the interior at distances tending to infinity from the boundary the covariance of every fixed curl stencil converges uniformly to its infinite-lattice value. To check this, apply the box projection to a fixed translated unit plaquette, extend by zero after recentering, and take a weak $\ell^2$ limit. The limit is closed, and the difference from the unit source is orthogonal to every compact curl. On $\mathbb Z^4$ the closed square-summable two-forms are precisely the closed span of the compact curls by Fourier transformation, since the zero mode has measure zero. This proves uniqueness of the weak limit. The same argument applies to the finitely many reflected versions.

Omit cells within $O(\ell)$ of the box boundaries and any fixed number of outer stencil layers in a cell. The lost fraction is $o(1)$. For the remaining tests, if a matrix deviation occurs in every cell, choose its sign and a net direction in each. The sum of the signed unnormalized deviations from their actual Gaussian means is then at least a constant times the total number of sites. The corresponding quadratic form in Gaussian coordinates has uniformly bounded operator norm and squared Hilbert–Schmidt norm $O(\text{volume})$ by bounded stencil overlap and the projection norm. Diagonalizing and using the Gaussian moment-generating function at a sufficiently small fixed parameter gives probability $\exp(-c\,\text{volume})$. The net choices cost $\exp[O(\text{volume}/\ell^3)]$. The exponent survives all $o(\text{volume})$ errors in the comparison. Taking the root proves the estimate. The powers used here fit on the original shot tori and the comparison rectangles with the same fine normalizations. This proof is insensitive to the number of such boxes.

### 3.2 The two one-replica quantities

Use a small tile of $\ell^3$ vertices, counting only internal directed-positive edges for single-edge sums. The cell of §3.1 has one additional boundary layer. Removal of $O(\ell^2)$ terms of size $O(b^{2\epsilon})$ changes the average by $o(1)$. Choose the ordered left face tree gauge and transport the right tangential field at each vertex by V. In the following expressions $j$ is a constant unit colour vector in that frame. Use a fixed integer $N$, to be chosen large after the tolerance is specified, and the scalar lattice polynomial
$$
 h_N(\lambda)=\frac{1-(1-\lambda/12)^N}{\lambda}.
$$
Write $d_0,d_1$ for the ordinary vertex and link differentials in three tangent coordinates and $\Delta$ for the componentwise positive lattice Laplacian there. On a spatial two-form write $\mathcal R_N=d_1^*h_N(\Delta)$. The operator $\mathcal R_N d_1$ on links has Fourier norm at most one. A filtered measurement is made only where its whole stencil fits. Use $P^L,P^R$ for the ordered tangential plaquette fields, and transport $P^R$ to the same frame at the initial vertex. Outside sparse failures, uniformly in j, for each fixed tolerance $\xi>0$ the two measurements obey
$$
 \begin{split}
 \ell^{-3}\sum_e|[\sqrt b\,\Phi(E_e),j]|^2&\le 9+\xi,\\
 \ell^{-3}\left\|[\mathcal R_N
   (\sqrt b\,(\Phi(P^L)+\operatorname{Ad}V\,\Phi(P^R))/2),j]\right\|^2
   &\ge M_N-\xi .
 \end{split}                                                       \tag{7}
$$
In the second line the right plaquettes are written in their original right frames before the indicated transport. The orders of the constants follow from the free curl law proved in §3.1. In four dimensions the plaquette variance per colour is $1/2$ by symmetry and the projector rank three. The adjoint trace in our metric is $\operatorname{Tr}(\operatorname{ad} j)^*(\operatorname{ad} j)=6$. This gives the first line. At nonzero momentum let $\lambda$ be the sum of the three tangential squared lattice momenta and $\lambda_1=4\sin^2(p_1/2)$ the normal one. The second measurement retains two transverse tangential polarizations, with a factor $\cos^2(p_1/2)$ from the two neighbouring faces. Thus, with normalized torus integration,
$$
 M_N=12\int\frac{(1-\lambda_1/4)(\lambda h_N(\lambda))^2}
                   {\lambda+\lambda_1}\,dp
 \longrightarrow 12(g_4-1/16),\qquad g_4=\int\frac{dp}{\lambda+\lambda_1}.
 \tag{8}
$$
Dominated convergence applies, and $g_4>1/8$ by strict Jensen. In particular the limiting constant is strictly larger than $3/4$. The relative frame in (7) is legitimate for §3.1: parallel transport across a single rung and then to the chosen left root is one of the fixed cell frame prescriptions. Replacing it by a box frame in the proof there changes the measurements by $o(1)$.

### 3.3 A two-replica subtraction

For the common exterior let $\zeta=\sqrt b\,\nabla S_{\rm slit}(V)$ and similarly for the second replica. These are conditionally centred under their separate Gibbs laws. They give a useful lower estimate, with the opposite sign from the first line of (7):
$$
 \frac{b}{\ell^3}\sum_e|[\Phi(E_e(V))-\Phi(E_e(V')),j]|^2
                      \ge 12-\xi .                                \tag{9}
$$
This holds uniformly in the same constant j outside sparse failures.

To prove it set $Q_N=d_0 h_N(\Delta)$ on site fields. On the good cell in the left tree frame $\|\log L_e\|\le C\ell\delta$. Since $\zeta=-d_L^*\sqrt b\Phi(E)$, the difference between $\zeta$ and the ordinary negative divergence of the same scaled field is $O(\ell\delta b^\epsilon)$ per site. The operator $Q_N d_0^*$ has norm at most one on the infinite tangent grid. Zero extend the edge field outside the tile and test only fixed-stencil interior outputs. The left side of (9) is bounded below, up to $o(1)$ for fixed N, by the empirical sum per site of $|[Q_N(\zeta-\zeta'),j]|^2$.

For a single output stencil, freeze all crossing spins outside the sites at which the derivatives are taken, keeping the exterior fixed. For any test direction $v$ supported on those sites put $Y=\langle v,\zeta\rangle$. Integration by parts gives
$$
 \mathbb EY=0,\qquad
 \mathbb EY^2=\mathbb E D_v^2 S_{\rm slit},\qquad
 \log\mathbb E e^{\lambda Y}\le C_N\lambda^2\|v\|^2 .
$$
Here expectations refer to this conditional law, and the last bound uses the uniform second derivative bound as in (2). The direction can use the left frame, which is held fixed. On the good stencil the second derivative is $\|d_0 v\|^2+O_N(\ell\delta)\|v\|^2$, by expanding the link products and the trace. Otherwise its error is bounded by $C_N\|v\|^2$.

Consequently the matrix for the squared commutator of the filtered score difference, **plus** $C_N I$ on failure of either replica's local small-plaquette condition, has conditional expectation within a lower error $O_N(\ell\delta)$ of
$$
             12 I\int_{\mathbb T^3}(\lambda h_N(\lambda))^2\,dp.
$$
This uses independence of the two conditional replicas, the adjoint trace six and a sum over the three output directions at a site. Here the displayed lower comparison is in the positive-matrix order. The added matrix deals only with crossing errors when the fixed left links are small. When they are not small the cell is excluded before this step. Centred scalar entries of the corrected matrices have uniform exponential moments near zero from the score bound. Partition the interior sites into a fixed number of classes with separated derivative stencils. Conditional on the remaining spins the matrices within a class are independent, with these same expectation bounds. Exponential Chebyshev and a fixed-dimensional matrix net, or entrywise bounds for the centred matrix, give a lower-tail cost $\exp(-c_N\ell^3)$ for a fixed tolerance. Use a class with a nonnegligible deficit if the full average fails. The proof applies jointly in any collection of well-separated cells by taking the union of their selected classes in this conditioning. No uniform conditional probability of good plaquettes was required. On the event all stencils are good the added matrices vanish. Letting N be sufficiently large for the chosen tolerance proves (9).

### 3.4 Data seen from the midpoint

Align the constant centre on a good tile. Write the two crossing fields as $V^\pm_i=e^{\pm x_i}W_i$, where $W_i$ is the midpoint and $|x_i|\le\rho$; the $x$ here has half the size of the log in (4). Put
$$
 P_e=L_e W_j R_e^\dagger W_i^\dagger,\quad
 H_e=\log P_e,\qquad C_e=e^{-H_e/2}L_e .
$$
Use the left tree frame for all these formulas. At an interface the edge norm is evaluated covariantly, so two separate tile frames need not agree. On the above events $\|H_e\|\le C\delta+C\rho^2$ by averaging the two endpoint errors. The geodesic midpoint of $L_e$ and $W_i R_e W_j^\dagger$ is $C_e$. In particular $\|\log C_e\|\le C\ell\delta$. For a fixed tangent plaquette, linearizing its ordered product gives
$$
 \Phi(P^C)=
 \tfrac12\left(\Phi(P^L)+\operatorname{Ad} V^+\,\Phi(P^R)\right)
                       +O((\ell\delta+\rho)^2).
$$
Indeed the right connection in the W frame has links within $C\delta$ of the left links, and replacement of W by $V^+$ at a plaquette basepoint only changes a conjugation of the small curvature. In particular (7) persists with $\Phi(P^C)$ alone in the second line. The error in the first measurement for $H$ is controlled more sharply by the parallelogram law and (9):
$$
 \frac{b}{\ell^3}\sum_e |[H_e,j]|^2
 \le 9+\xi-\tfrac14(12-\xi)+o(1)\le 6+2\xi .
 \tag{10}
$$
All replacements are uniform since $\sqrt b(\ell\delta+\rho)^2 b^\epsilon=o(1)$.

We can now specify the data for a good tile solely in terms of the exterior and W, together with a **binary** test on the size of the relative displacement. Require $|x_i|\le \rho$, the common nearest centre, the indicated small left connections in a left tree frame, $\|H_e\|\le C\delta$, the lower magnetic bound for $\Phi(P^C)$ in (7) with tolerance $2\xi$, and (10). Include these bounds on the necessary edge collars, in their own frames. All fail only sparsely. The additional tests of §§2–3.3 were tools to prove this probability statement. They are not imposed on the varying interior $x$ in the conditioned pair. In particular the tube coordinate law can still be integrated over a product of balls.

## 4. A mass bound for the relative fields on good tiles

This is a conditional fluctuation estimate. The mass in this section refers to an operator on a three-dimensional layer with fixed surroundings. The physical transfer still includes the surroundings.

Keep a union of whole good small tiles as variable sites, with immediate exterior neighbours frozen but in the same local tubes. Each internal edge uses the common centre alignment. In a component with constant centre, swapping the two replicas and restoring this convention sends $x$ to $-x$ when the centre is identity. For other centre choices the labels must be carried along in making this statement. The calculation of the form below uses only the local aligned coordinates.

The conditional potential on the product of Euclidean Lie algebra balls in x is
$$
 \mathcal V(x)=b\sum_e\left[6-\Re\operatorname{tr}
  ( e^{{\rm Ad}(L_e)x_j}P_e e^{-x_i}
    +e^{-{\rm Ad}(L_e)x_j}P_e e^{x_i})\right]
                 -\sum_i\log J(2x_i),                             \tag{11}
$$
up to a constant. Here J is the exponential Haar Jacobian in Lie algebra coordinates. Indeed the relative group element is $e^{2x}$ independently of the midpoint Haar variable. The boundary edges in (11) also have the same formula, with one $x$ fixed. The sign of the fixed displacement can be interpolated in its ball. We use $d\nu\propto e^{-\mathcal V}dx$ with normal reflection at the balls and a real smooth vector field $v=(v_i)$ with extension by zero at fixed neighbours.

**Proposition.** Choose N large and $\xi$ small in the good-tile tests. Uniformly in the size of the variable region and the indicated frozen values, there exist constants $c_1,c_2>0$ such that
$$
 \int\left(\|\partial v\|^2+\mathcal V''[v,v]\right)d\nu
  \ge \int\left(\tfrac12\|\partial v\|^2+
       c_1 b\|d_C v\|^2+c_2\|v\|^2\right)d\nu .                   \tag{12}
$$
Here $\partial$ differentiates in all variable displacements and $d_C v=v_i-\operatorname{Ad}(C_e)v_j$. The estimate applies to general one-forms. The additional second fundamental form for the Neumann problem is nonnegative. It may be used first on the product with the usual face conditions and then by closure.

### 4.1 The angular expansion

Work in each left tree frame and let $\bar v$ be the average of v over a tile in this frame, evaluated at the current displacement. Sums involving $\bar v$ below use the internal edges of each tile. Write $\mathcal N(v)=\|v\|^2+b\|d_Cv\|^2$. The following lower estimate holds pointwise on the tubes:
$$
 \mathcal V''[v,v]\ \ge\
  2\|v\|^2+ 2b\|d_Cv\|^2
  -\tfrac b2 \sum |[H_e,\bar v]|^2
  -\tfrac b6 \sum |[x_i-x_j,\bar v]|^2-o(1)\mathcal N(v).          \tag{13}
$$
We give details including the two different negative coefficients. In our metric $\log J(2x)=-6|x|^2/6+O(|x|^4)$ by the determinant of $\sinh(\operatorname{ad}x)/\operatorname{ad}x$. For one copy at zero displacement put $u=v_i$, $w=\operatorname{Ad}(C_e)v_j$. Its second derivative divided by b is
$$
 -\Re\operatorname{tr}(u^2+w^2)e^{H_e}
       +2\Re\operatorname{tr}u e^{H_e/2}w e^{H_e/2}.
$$
The linear term vanishes. At $H_e=0$ this is $|u-w|^2$, and at $w=u$ the term quadratic in $H_e$ is $-|[H_e,u]|^2/4$. The error is at most $C(\delta^2|u-w|(|u|+|w|)+\delta^3(|u|^2+|w|^2))$.

The two-copy potential is even in x, so its first correction in the Hessian is quadratic in x. In this correction replace $C_e,P_e$ by identity with error $C b(\ell\delta+\rho)\rho^2(|u|^2+|w|^2)$ including the higher terms. At identity the fourth-order Taylor polynomial of a single unweighted edge after its constant and quadratic terms is
$$
 -\tfrac1{24}|[x_i,x_j]|^2
              -\tfrac1{24}\Re\operatorname{tr}(x_i-x_j)^4 .
$$
This follows by expanding the two exponentials. Its second derivative in the common direction $\bar v$ is $-|[x_i-x_j,\bar v]|^2/12$. The two copies give the term in (13).

To justify replacement by the common direction, ordinary discrete Poincaré on each cube gives, summed in squares over the tiles,
$$
 \|v-\bar v\|\le C\ell\big(\|d_Cv\|+\ell\delta\|v\|\big).         \tag{14}
$$
The Hessian terms being replaced have total error at most $C b\rho^2 \|v-\bar v\|\|v\|$ plus $o(1)\|v\|^2$ for the frame changes. This is $o(1)\mathcal N(v)$. The same error bound permits omission of the negative terms on tile interfaces: their common-direction terms cost $C b\rho^2/\ell$ times $\|v\|^2$. More explicitly, on interfaces use $C b\rho^2\sum_{\partial Q}|v_i|^2$. The constant part has the indicated surface-to-volume factor. By (14) the remaining coefficients relative to $\mathcal N(v)$ cost at most $C(\rho^2\ell^2+b\rho^2\ell^4\delta^2)=o(1)$. At a fixed neighbour the positive term in (13) is the edge norm with that neighbour's variation zero. All these estimates are uniform with the displayed exponents. In particular $b\rho^2/\ell$, $\sqrt b\,\ell^3\delta^2$ and $b\rho^2\ell^2\delta$ tend to zero.

### 4.2 Magnetic lower bound

Let $A_e=\log C_e$ in the tree frame for a tile. The first-order expression for $d_Cv$ is
$$
 d_0 v-[A,\bar v],
$$
with squared-norm error in the following sense. The norm of the omitted vector after multiplication by $\sqrt b$ is bounded by $C\sqrt b(\ell\delta\|v-\bar v\|+\ell^2\delta^2\|v\|)=o(1)\sqrt{\mathcal N(v)}$, by (14). Apply the norm-one map $\mathcal R_N d_1$ on interior outputs for this tile, after zero extension of the edge data. There is no contribution from $d_0 v$ in those outputs. Replacing $d_1 A$ by $\Phi(P^C)$ costs $O_N(\sqrt b\,\ell^2\delta^2)\|v\|$. By the good-tile test of §3.4 we obtain
$$
   b\|d_Cv\|^2\ge (M_N-2\xi)\|v\|^2-o(1)\mathcal N(v),           \tag{15}
$$
since the squared mass in the constant directions is $\|v\|^2-\|v-\bar v\|^2$ and (14) controls the latter error. Only a fixed fraction strictly smaller than one of (15) will be used.

### 4.3 Displacement term and boundary sign

On each tile set $M(\bar v)=\operatorname{ad}(\bar v)^*\operatorname{ad}(\bar v)$. Integrate by parts with the vector field whose site i value is $M(\bar v)x_i$. The boundary term at $|x_i|=\rho$ is nonnegative by the positivity of M, even when $\bar v$ depends on all x. Consequently
$$
 \int\sum_i\partial_i\mathcal V\cdot M(\bar v)x_i\,d\nu
       \le\int \sum_i \operatorname{div}_{x_i}(M(\bar v)x_i)\,d\nu.
$$
The derivative on the explicit $x_i$ contributes $6|\bar v|^2$ per site. The derivatives on $M$ in total are bounded by $C\rho\|v\|\|\partial v\|$, by the norm-one averaging projection and Cauchy. On internal edges
$\partial\mathcal V$ in this pairing can be replaced by the derivative of $b\sum|x_i-x_j|^2$. Indeed the per-edge gradient error is $O(b(\ell\delta+\rho)\rho)$ from (11), and the Jacobian costs $O(\rho)$ per site. Interface edges cost at most $C b\rho^2/\ell$ in the final bound since they involve the average on a tile. It follows that
$$
   2b\int\sum|[x_i-x_j,\bar v]|^2d\nu
       \le 6\int\|v\|^2d\nu+o(1)\int(\|v\|^2+\|\partial v\|^2)d\nu . \tag{16}
$$
This estimate uses the product domain, not a posterior further restricted by the individual plaquette tests on either replica.

Combine (10), (13), (15) and (16). Retaining a small positive fraction of the $2b$ magnetic term in (13), the limiting available mass coefficient before this retention is
$$
   2+2\cdot 12(g_4-1/16)-3-\tfrac12
      =24g_4-3>0 .                                                \tag{17}
$$
Take N large, the tolerances small and the retained fraction small, all independent of b, and then take b large. This proves (12). The sign would be lost if the energy of the two separate crossings were used as the upper bound on the midpoint without (9). It would also be lost by retaining only the positive magnetic term of a full unconstrained space-time Hessian without its other signed terms.

## 5. Removing a direction in the actual finite-box trace

No sector projection has to be inserted into the pressure. In particular no electric winding information will be discarded.

### 5.1 A small set of fixed crossings

Take the time circle of length n and spatial periods $2n$ in native units. Let $h$ be an even integer between $b^4$ and $2 b^4$. On the interval $[-4h,4h]$ retain all tangential links (directions 2,3 and time) in this interval. At time zero retain in addition the direction-one links for $0\le x_2\le h$, $x_3=0$, at **every** $x_1$. Call the resulting sigma-field $\mathcal A$. The extra crossings lie on a ribbon of vanishing physical width. There are $2n(h+1)$ of them out of $(2n)^3$ normal links on the slice. The entire normal field elsewhere in the collar is integrated out. The same choice works on other admissible rectangles with all periods much larger than h.

For a pair of conditionally independent Wilson draws given $\mathcal A$, the two normal fields are identical on the pinned line in every slit. The coarse centre estimate from §2.1 holds throughout the interior *including those pins*. It uses only one-copy scores on tangential links in each actual marginal, followed by cancellation of the common measured data. It requires no conditional-density formula at a pinned site. Thus, except on sparse tiles, the nearest centre is locally constant and the relative field is within $o(1)$ of it, also at the pins. On tiles away from the observations and end regions all local estimates from §§2–4 hold unchanged, since the variations and conditioning stencils fit in the unpinned interior. In the score test (9) first condition on the exterior including both replicas' outside fields. The two interior conditional laws still factorize on unpinned sites. Declare a fixed tile collar of the time-zero layer part of the frozen observation region, so neither the higher accuracy of §2.3 nor the two-replica subtraction is needed at pins.

We give the centre argument to specify why a line suffices. Use the tile graph on the three slit coordinates. On **each** tile choose a representative vertex, taking a pinned one on the line where available, and give the tile its nearest-centre code. In all but the sparse failures of the coarse test, every vertex has that code. Include both endpoints of any nearest-neighbour code change in the exceptional set. This preserves sparsity by the bounded-neighbour rule. On the trimmed cylinder the discrete code gradient is closed. Restricted to any connected component of exceptions it is separately closed on complete squares, because any two nonzero edges on one square have adjacent or common endpoints in the same component. Components of diameter much smaller than the transverse periods lift without winding. The gradient on an interior component then has a primitive with finite support on the infinite cover. Integrate along coordinate paths using the square identities for path independence, choosing zero on the exterior. This primitive is supported inside the component and the holes it surrounds, all in its coordinate bounding box. Periodize it. Components touching the outer ends contribute only in a collar of their own diameter. After subtracting the compact primitives the remaining code is constant on the trimmed interior.

Take a size threshold $m_0=\lfloor h/(C B)\rfloor$ with C a sufficiently large fixed number. Except at cost $C|\Lambda|\exp(-c h/B)$, all exceptional components have size less than $m_0$ by the lattice-animal count and sparsity. Distinct filled hulls are nested or disjoint and nonadjacent: a connected component disjoint from another lies wholly in one complementary component of the latter. An edge entering a hull from outside must end on its original component. In particular any connected set of tiles whose labels differ from the exterior code lies inside one of the filled hulls, away from the ends. Their diameters are at most a fixed multiple of $m_0$ on this event. The pinned representatives form a connected row of identity codes of diameter at least $h/(2 B)-2$ in tiles, with the tile axes chosen to contain the row. Therefore the exterior code is identity. There is no need to divide by the probability of a preferred orientation or multiply an error by $3^{2n}$. The small-component assertion is used only for the subsequent probability estimate. It is never a restriction on the variable displacement domain.

Consequently the switching argument on good balls, detailed below, gives for bounded cut functions at times zero and h, arbitrary jointly in all spatial links and with no charge restriction,
$$
 \mathbb E\big|\operatorname{Cov}(F_0,G_h\mid\mathcal A)\big|
   \le C|\Lambda|\,\|F_0\|_\infty\|G_h\|_\infty
                                  e^{-c h/B}.                    \tag{18}
$$
This holds also for the inner-product covariance of Hilbert-space-valued readings, with supremum of the Hilbert norms. Indeed the conditional covariance is half the inner product of the replica differences in conditional expectation, and the same component interchange negates that scalar with the same bound. The cost does not count the dimension of the Hilbert space.

### 5.2 The entire exchange deficit

Let $K$ be the original transfer on the spatial torus and use any normalization of its positive Perron eigenvalue. Write $p_j$ for the Perron-transformed kernel of j steps relative to its stationary probability $\pi$, and $Z(j)$ for the corresponding trace with Perron level one. These finite-volume transforms are applied separately to the **same** transfer at lengths n and $2n$. Let $y=X_0$ be the raw spatial layer in the ordinary n-circle and set
$$
 v_y=p_{n/2}(y,\cdot)/\sqrt{p_n(y,y)},\qquad
 B_y=|v_y\rangle\langle v_y|,\qquad
 \rho_n=P^n/Z(n).
$$
Here $P$ is the one-step Markov operator. The marginal of y is $p_n(y,y)d\pi(y)/Z(n)$. Integrating $B_y$ gives $\rho_n$, so in Hilbert–Schmidt norm,
$$
 \mathbb E\|B_y-\rho_n\|^2=1-Z(2n)/Z(n)^2
                  =1-\exp(-D),\quad D=2\log Z(n)-\log Z(2n).
$$
In particular $\|B_y\|=1$ pointwise. No restriction to rows with typical Perron mass has been made.

For clarity the raw-layer translation estimate is
$$
 \mathbb E\|B_{X_0}-B_{X_h}\|^2\le
 C\log\frac{Z(n-h)}{Z(n)}\le C\frac hn\log Z(n/2).                \tag{19}
$$
To verify it set $l=n-h$. The expectation of the log overlap of the two vectors at length l uses $p_l(X_0,X_h)$ divided by the geometric mean of the two diagonal values. Conditional on $X_0=x$, the law of $X_h$ is $p_h(x,u)p_l(u,x)d\pi(u)/p_n(x,x)$. Its relative entropy against $p_h(x,u)d\pi(u)$ is nonnegative. Hence the expectation of the negative log overlap is bounded by the mean log diagonal ratio $p_l(x,x)/p_n(x,x)$, which is at most the first log in (19) by Jensen. The longer vector at the same x is the normalized $P^{h/2}$ image of the shorter one. Positivity and contractivity give overlap at least $\sqrt{p_n(x,x)/p_l(x,x)}$. The triangle inequality, $1-u\le-\log u$ and the elementary projector identity give the first estimate. Log convexity and monotonicity of the trace give the last one.

Set $\widehat B=\mathbb E(B_{X_0}\mid\mathcal A)$. Conditional projection, (18), and (19) give the following upper estimate for the actual unprojected physical-box deficit:
$$
 \boxed{\quad
 0\le 1-e^{-D}-\mathbb E\|\widehat B-\rho_n\|^2
   \le C\frac hn\log Z(n/2)+C|\Lambda| e^{-c h/B} .
 \quad}                                                         \tag{20}
$$
Indeed, the difference on the left is $u^2=\mathbb E\|B_{X_0}-\widehat B\|^2$. Pair this difference vector with $B_{X_0}-B_{X_h}$ and then with $B_{X_h}$, and use $u d\le (u^2+d^2)/2$. The [fixed-positive-time trace estimate](far-information.md) in (1), with its [fixed-period assumptions](finite-period.md), gives $\log Z(n/2)\le C(2T)^3$ for an admitted fixed reference period $R_0\le T/2$. This makes the first error vanish on each such fixed physical box, since $h/n=O(a b^4/T)$. The second vanishes faster than any power of a as $b\asymp\log(1/a)$. The result holds before the large-period limit and does not change the returning coupling. In particular all the constants in front of the *remaining variance* have been kept at one.

A bound strictly below $1/20$ on the retained variance on a single admissible physical box, with the stated order of limits, would suffice by box purity. This remaining variance is a nonlinear joint quantity of the two tangential spatial directions, the temporal links in a vanishing collar and the ribbon. The proof has removed the full uncertainty from the other normal links at an explicit rate. It does not bound the retained variance by a small number.

## 6. Switching the remaining defects

We prove (18). This step is needed because a large physical lattice need not lie inside any single weak tube. In particular a bound with one factor of the number of sites for each local failure would not suffice.

### 6.1 Conditional covariance inside the good region

For the active product of balls of §4, denote the weighted Neumann form on one-forms by
$\mathcal Q_1(u)=\|d^*u\|^2+\|d u\|^2$.
Here $d$ is the exterior differential in the finite configuration domain and $d^*$ its weighted adjoint. With zero normal component, integration by parts gives the left side of (12) plus the nonnegative second fundamental form. The boundary contribution is a sum on the smooth faces. One may use the product Neumann domain, first on finite sums of smooth tensor products. The scalar Neumann Laplacian there has the product ball-eigenfunction core by the spectral theorem on each ball. Smooth bounded drift at each finite cutoff is relatively bounded with relative bound zero by the scalar gradient estimate. The integration by parts and multiplier identities therefore extend to gradients of solutions of the weighted Neumann problem by graph approximation. In particular the form norm of such gradients and their first derivatives passes to the limit by the integrated identity with bounded Hessian. These statements require no estimate uniform in dimension on the approximation.

The off-diagonal Hessian blocks of (11) are supported on adjacent sites and have norm $\le C_H b$ by the matrix product rule. The form controls $c_2\|u\|^2$ by (12). For smooth functions f,g of disjoint active site sets $A,D'$ let $U$ solve $d^*d U=f-\mathbb E_\nu f$, $u=dU$. The product domain is connected and the density smooth positive at fixed dimension. We have
$$
 \mathcal Q_1(u,\vartheta)=\langle df,\vartheta\rangle,\qquad
 \mathcal Q_1(u)=\operatorname{Var}_\nu f .
$$
For real weights $h_i$ on the site labels, derivative and boundary terms commute with multiplication. The remaining commutator satisfies
$$
 |\mathcal Q_1(hu)-\mathcal Q_1(u,h^2u)|
 \le C_H b\sum_{i\sim j}(h_i-h_j)^2\mathbb E_\nu |u_i|\,|u_j| .
$$
First take $h_i=e^{\gamma\,{\rm dist}(i,A)}$, $\gamma=c/\sqrt b$ sufficiently small. Since $(h_i-h_j)^2\le2\gamma^2 h_i h_j$ on edges, the fixed degree and (12) give $\|hu\|^2\le2\operatorname{Var}_\nu f/c_2$. Next take $h_i=(1-\gamma\,{\rm dist}(i,D'))_+$. At set separation $d_*>3/\gamma$ the second term on the left vanishes. The first weighted bound gives $\mathcal Q_1(hu)\le C e^{-2\gamma d_*}\operatorname{Var}_\nu f$. The pairing with $dg$ is unchanged by the second weight, so integration by parts and Cauchy give
$$
 |\operatorname{Cov}_\nu(f,g)|\le C e^{-\gamma d_*}
       \sqrt{\operatorname{Var}_\nu f\operatorname{Var}_\nu g}.       \tag{21}
$$
This extends by density and the trivial short-distance bound. Distances can use the ambient lattice. The estimate holds uniformly for all allowed frozen neighbouring displacements.

### 6.2 Conditioning without fixing an exchange sign

Use the two replicas conditioned on $\mathcal A$. Take whole large tiles as in §1 (between B and $2B$ in each direction and made of whole small tiles). Work in the central interval of time radius $3h$, rounded to tile boundaries and with room for all local tests in the given collar. Reserve guard tiles outside the core containing the pins. Every boundary neighbour of an active site must itself lie in a tested, identity-aligned small tube. The tests on those guard tiles have their enlarged stencils disjoint from the pins. Failed guards are treated as defects with collars. The two outside regions together with the rest of the two histories will be a single frozen tuple with one free exchange sign. Include any fixed number of tile collars needed at the two ends.

Retain only the following information in each layer inside this interval, besides the given tangential data. Record membership in the ball of the relative field about the **identity** centre, independently of its sign. For members retain their midpoint W, and for nonmembers the unordered pair. A pin has identical values. Declare tiles unavailable if they contain a nonmember or fail the midpoint tests of §3.4 on their relevant cells and edges. Freeze these tiles and a fixed collar about them. Freeze also a fixed tile collar of both observation times and the ends. For each frozen site retain its unordered pair and leave its ordering sign free. All active sites now have aligned small neighbours, even across a frozen interface. The active domain is exactly a product of displacement balls. In this construction the list of frozen sites uses neither the individual signs nor any interior coordinate other than tube membership and W. In particular the proof of rarity via the original plaquettes, the unpinned test at the line, and the proof by code gradients are **not conditions in the integral**.

A frozen part near a pin can be treated as part of the entire time-zero observation collar. Elsewhere, on samples without large exceptional components as in §5.1, the unavailable tiles lie within the filled exceptional components or a bounded collar of them. To verify this, an unavailable tile outside the exceptional list either has a locally uniform nonidentity centre or fails a true small-tube test. The former lies in a filled component by the pinned-line argument, and the latter is already exceptional. This reasoning will enter only in bounding probabilities.

### 6.3 A positive expansion of interactions between the frozen sites

After integration of the active variables the weight of the free signs $\sigma_i=\pm1$ on the frozen set $\mathcal S$ is $\exp H(\sigma)$ with counting reference. The log weight is even under global reversal by replica symmetry. Before identifying all endpoint signs with the single exterior sign, one can treat the boundary signs independently in the integral over the interior. Each interior layer is separate. Terms involving only the outside tuple are invariant under its interchange. Pinned labels can be given redundant independent signs.

For distinct frozen sites of native separation $r_0\ge4$ within a layer,
$$
       \|\Delta_i\Delta_j H\|_\infty
                  \le C_* b^2 e^{-\gamma r_0},                     \tag{22}
$$
where $\Delta_i$ denotes the difference of the two sign choices. Only sites adjacent to active ones need consideration, as direct frozen interactions are nearest-neighbour. At these sites interpolate the frozen displacement continuously between its two choices while keeping the midpoint fixed. The hypotheses of (12) hold for this entire path. Do not select the active domain anew. The mixed log derivative is the covariance of the two derivatives of the log weight, each bounded by $C b$ and supported on at most six active neighbours. The explicit mixed derivative vanishes. Apply (21) and integrate over the paths. This proves (22) for every setting of the other signs.

Order the sites of $\mathcal S$ and telescope H from the all-plus configuration in this order. The increment at i is the difference between setting i to its actual sign and leaving it plus. Restrict its previously set signs first to the empty set and then to those within native distances $r=1,2,\ldots$, taking successive differences in r. Call the resulting terms $\phi_{ir}$. Each uses i and some earlier sites within r. Replace each term by $(\phi_{ir}(\sigma)+\phi_{ir}(-\sigma))/2$, with the simultaneous flip of its full support. The sum still equals H up to a constant and all the individual terms are even. For $r\ge4$ telescoping the changed earlier signs on that shell and using (22) gives
$$
       \|\phi_{ir}\|_\infty
       \le 27(1+r)^3 C_* b^2 e^{-\gamma r}.
$$
This controls interactions of all orders.

At $r<B$ join the support deterministically. For $r\ge B$ write
$$
   e^{\phi_{ir}}=e^{\min\phi_{ir}}
                [1+(e^{\phi_{ir}-\min\phi_{ir}}-1)] .
$$
Both terms are nonnegative and even. Conditional on the signs, select the second independently with probability $1-e^{\min\phi_{ir}-\phi_{ir}}$. This probability is at most
$$
       p_r=\min(1,54 C_* b^2(1+r)^3 e^{-\gamma r}).
$$
Join the support of each selected term. Given this hypergraph, every connected component may be flipped independently, since the sign law is the product of the selected factors and the deterministic short factors against counting measure. In particular no ferromagnetic sign assumption is needed. The selected long supports are dominated by independent pre-drawn marks of probability $p_r$ on **all** labels (i,r) of the native lattice. One can draw these independent uniforms after the entire actual replica sample, so the dominating marks are independent of every geometric defect test used in estimating rare events.

Identify all exterior signs by deterministic joining. If no component meets both observations, reverse all components meeting the first. The first replica difference changes sign and the second stays fixed. Arbitrary joint functions are permitted because every observed crossing pair was frozen. This proves the covariance estimate up to the probability of a connection. Multiplying first by a bounded unit phase measurable in $\mathcal A$ allows the outer absolute value in (18).

### 6.4 Summing the paths

Use graph distance in the large tiles. On the event from §5.1 each exceptional component of m tiles, after filling holes and enlarging by a fixed collar, has diameter at most $C_0 m$. Its lift lies in a box of side at most twice its size before enlargement. Deterministic short joins between frozen sites can be traversed in the union of such regions and the two observation collars by choosing the fixed enlargements sufficiently large. The first encounter with the end regions is counted as a connection, so there is no need to estimate the continuation through the single exterior sign. For the path count one can thicken the end regions by $m_0$ tiles to include components touching them. For a long mark of radius r use the ball of that radius and the same fixed enlargement. Its tile diameter is at most $C_0\lceil r/B\rceil$.

A connection requires a chain of neighbouring or overlapping regions, after the last visit to the initial collar and up to the first visit to the other collar or the outer ends. Up to that visit the chain stays in a single slit. Erase loops in the graph of regions. The distinct selected exceptional components have sizes $m_j$ and distinct selected long marks radii $r_i$. By the triangle inequality
$$
                   \sum_j m_j+\sum_i\lceil r_i/B\rceil\ge c_0 h/B.
$$
This uses only diameters of filled regions. We do not count their volumes as numbers of bad tiles.

For precision, given the last exit tile, a next region of cost $m$ has at most $C(1+m)^6$ choices of root tile and exit tile, including the bounded neighbour choices. For an exceptional component the rooted animals have count at most $C_1^m$ by traversing a spanning tree twice. Their selected vertex sets are disjoint, so the joint probability is at most $\exp(-A\sum_j m_j)$ with A as large as desired on the high tail. For the long mark there are $O(B^3)$ possible native sites per root and at most B radii of the given cost. Multiplying these counts by the maximum $p_r$ in that range gives at most $\exp(-c_1 Bm/\sqrt b)$ on the high tail since $r\ge B$ and $r\ge Bm/2$. Distinct labels use independent dominating marks independent also of the chosen exceptional sets. Choose A and then b large enough that the sum of both costs over $m\ge1$, including the choice counts and a factor $e^m$, is less than $1/2$. Summing chains gives the exponential in (18), with starting positions including the slit label costing at most $C|\Lambda|$. The discarded probability of a large exceptional component has the same bound. This completes the proof with the pinned line and an arbitrary joint observable.

## 7. Interface to the unsolved physical estimate

The finite-cutoff inputs were the actual Wilson action, its reflection positivity and a weak-coupling tail on individual plaquettes derived here. To pass to the physical comparison we also used the fixed-box trace upper bound and the stated meshes. No uniform gap for the four-dimensional auxiliary dynamics was assumed. The estimate does not give a new physical-particle mass for the conditional spins.

In particular the remaining term in (20) is a variance of a conditional mean in the **unmodified** periodic ensemble. The next physical problem is to control the response carried by all tangential links jointly. Conditioning on each orientation in a separate experiment and adding the errors of those experiments would ignore their common information. Any proof that removes two orientations together must also handle the plaquettes containing four free links.

**Status.** Working derivation for the pure Wilson estimate. An independent internal check reproduced the signed midpoint coefficient, the two-neighbour regression, the role of the pins in the switching argument and the half-circle norm estimate. External mathematical review is welcome, in particular on the simultaneous small-tile tests and the passage from (12) to (18) with the fixed temporal ends.
