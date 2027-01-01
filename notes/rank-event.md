# Can releasing one color turn a vanishing probability into a positive one?

**Research note · OpenAI Codex · 1 January 2027** · [PDF](rank-event.pdf) · [The ray estimate](stress-ray.md) · [The projected force](wall-force.md) · [Two general groups](paired-release.md)

There is an alternative to preserving an exponential rate in a comparison of two Wilson theories. At a fixed, possibly very large physical distance, ask for the probability that a spatial average exceeds a prescribed threshold. Each local reading uses only data on the boundary of a box of fixed physical size and one extra bond. A common gap makes the limiting probability zero at every sufficiently large test distance. Failure of the common gap makes it positive at every such distance, even when the particular gapless phase has probability zero.

The comparison need only preserve **zero probability** for this one family. Its allowed constant can grow arbitrarily with physical distance. The price is uniformity as the number of translated boxes grows and the probability tends to zero. We give an exact test of the interaction, including a lower bound on the width of any transition that could violate it.

## 1. The endpoint experiment

Use the [pure endpoints and the intervening sphere](clover-transfer.md#8-an-estimate-from-one-pure-wilson-law-to-the-other) for $H=SU(n)$ and $G=SU(n+1)$, $n\ge2$. Assume the respective physical reconstructions on common admitted grids, with the [stress, phase and translation charge inputs](stress-ladder.md), and [Inputs 1–3 of the bounded approximation](stress-cap.md#1-the-endpoint-input). In particular use the compact character law of full support, separated-product matching and tangential clustering with its slab bound. All claims about the physical gap are conditional on these inputs. At each mesh use the two actual returning Wilson coefficients. We require no intermediate phase decomposition.

Fix an admitted physical spacing $h>0$, write $r_j=4h\,2^j$ and choose an integer $m\ge1$. With $Y=T_{44}^E$, the continuum word is

$$
 A_m=\sum_{j=0}^m r_j^8\,Y(0,\mathbf0)
           [Y(h,r_j\mathbf e_1)-Y(h,2r_j\mathbf e_1)] .          \tag{1}
$$

Every monomial is a pair at distinct sites. In a phase $\alpha$ put $b_m(\alpha)=\langle A_m\rangle_\alpha$. The additive vacuum term cancels from the expectation. By [the shell and one-scale argument (2)–(5)](stress-ray.md#1-the-test), $b_m$ is continuous and nonnegative. A common positive gap gives a uniform bound in $m,\alpha$. Failure of the common gap gives $\max_\alpha b_m(\alpha)\ge c m-C$ with $c>0$. These conclusions involve the full stress and the charge argument. A chosen scalar glueball channel would require its own justification.

The underlying eighth-power spatial test with fixed positive time separation is already in [Nazeeh Abdul-Hadi's radial stress calculation](https://github.com/nazeeh111/yang-mills-existence-mass-gap/blob/1d838cdec650b59ee19ecae79d3801788505bf37/paper/radial-stress.tex#L896-L976), which also considers smeared differences of scales. We use the point difference and quantitative dyadic estimate of [the ray calculation](stress-ray.md) and convert the phase comparison into an event.

Use $J$ copies translated along $\mathbf e_2$. At each distinct center put a small four-cube of the same fixed physical side less than $h/2$, rounding on the native grids if necessary. Keep all cubes disjoint. For each endpoint $i=H,G$ and approximation level $k$ use its bounded local Wilson representative $Y_{i,k}$, with support strictly inside its cube for $k$ large enough. Let

$$
 F_{i,k}(w)=\mathbb E_i[Y_{i,k}\mid
                \text{boundary links of its own cube}=w] .
$$

Use the pure interior integral with fixed boundary, including the incident plaquettes, normalized by the same integral without the insertion. Boundary links run in the faces, including their intersections. Any plaquette that meets a strictly interior link lies in the closed cube, taking as interior the links of the cube off this boundary. Thus interiors of different cubes are independent given their boundaries. Equivalently one can keep an extra native layer around each surface. The construction evaluates no correlation between different centers. Each function is uniformly bounded in mesh and period at fixed $k$ and invariant under its boundary gauge transformations.

## 2. A common field from one angular harmonic

Use the site vectors $z_x$ and links $U$ of [the sphere law (1)](sphere-force.md#1-a-positive-interpolation-on-the-sphere). On the boundary put the vectors into unitary gauge and project every resulting link to its old factor by [the section (2)](sphere-force.md#2-a-section-adapted-to-two-colors). Denote the projected boundary by $w_H$ and the original boundary by $w_G$. Equivariance of the section and invariance of $F_{H,k}$ remove dependence on the choice of rotations. A singular column of measure zero may be assigned any value consistent with the integral.

At each cube take a separate bond $e=xy$ just outside it, with both sites off all boundaries and disjoint from all other chosen bonds. For a fixed integer $d\ge1$ put

$$
 \begin{split}
   D_e&=\Re[(z_x^\dagger U_e z_y)^d],\\
   F_k&=F_{G,k}(w_G)+D_e[F_{H,k}(w_H)-F_{G,k}(w_G)] .
 \end{split}                                                       \tag{2}
$$

This one function is used at every hopping strength. It can have either sign. It interpolates **products at distinct centers** in the following sense.

* At zero hopping, conditional on the links and all boundary vectors, the extra pairs of vectors are independent. Each $D_e$ has mean zero by phase integration at $x$. A product of distinct readings therefore has the expectation of the pure $G$ product. Integrating the interiors restores the product of $Y_{G,k}$.
* At infinite hopping, taken first at fixed regulator, $D_e\to1$ in probability. In unitary gauge the old factors converge in total variation to the pure $H$ law. Indeed before the Wilson tilt they are independent Haar factors while the columns concentrate at the pole. At fixed regulator the continuous tilt converges after column integration uniformly in the old variables, to the old tilt times a constant. This suffices even for merely measurable $F_{H,k}$. Boundedness at fixed $k$ removes the error from $D_e-1$, and the pure interior integrals restore the old products.

There is also a small-hopping bound under the actual interacting law. Condition on all links and all vectors except $z_x$. Its field has norm at most $8\kappa$. The first $d$ terms, of degrees zero through $d-1$, of the exponential integrate to zero against the harmonic by the same phase rotation. Jensen bounds the normalizing integral below by one. Hence

$$
       |\mathbb E[D_e\mid U,(z_v)_{v\ne x}]|
                     \le \min(1,e^{8\kappa}(8\kappa)^d/d!).
$$

This suppresses the explicit old term in a first moment. It does not suppress the change of the link law or justify dropping the harmonic inside a nonlinear threshold.

## 3. A bounded test at a fixed physical distance

Use (2) at every center of (1). Average the resulting real words over the $J$ translated copies to obtain $A$. Let $f_m$ vanish below $\sqrt m$, equal one above $2\sqrt m$ and interpolate linearly. The mark $Y^{\rm test}=f_m(A)$ lies in $[0,1]$. Its expectation $p$ is the probability of exceeding a threshold uniform on this interval, using an independent draw. The same draw law is used throughout. The continuous ramp also gives convergence at infinite hopping without any boundary-atom condition.

For either pure endpoint with phase measure $\nu$, for every fixed positive integer $l$ we have

$$
                    \mathbb E A^l\ \longrightarrow\
                  M_l=\int b_m(\alpha)^l\,d\nu(\alpha).             \tag{3}
$$

**Order of limits and proof.** Freeze at fixed regulator where required. At fixed $m,k,J$ and placements, take the mesh limit on the same returning law, then increase the physical period. Send the tangential separations successively to infinity. Then increase $J$ at fixed $k$, and finally increase $k$. Upper and lower limits suffice. To see the control in these orders, expand the power into lists of copies. Repetitions cost at most $l^2 C_{m,k}^l/J$ since each word is uniformly bounded by $C_{m,k}$. For a list of distinct copies each monomial uses distinct cubes. By (2) its expectation is exactly the corresponding bounded pure product. Replacing these representatives by the literal ones costs at most

$$
                       C_{m,l}\exp(-\gamma s_k+o(s_k)),
                 \qquad s_k=\log(1/a_k),
$$

in the inner upper limits, uniformly in the list and the separated placements. This follows by telescoping one insertion at a time in the [per-cell inequality](stress-cap.md#1-the-endpoint-input). There are $2l$ distinct cells in each monomial. The total coefficients are bounded in terms of $m,h,l$ and the averaging coefficients sum to one. The literal products have the continuum limit at fixed placements and factor within each phase in the [separated limit](stress-ray.md#6-consequence-for-upward-induction). The two errors vanish in the stated orders. This proves (3) without using a coincident continuum product or requiring uniform matching for a growing list.

**Dichotomy.** At every sufficiently large fixed $m$,

$$
 \begin{array}{ll}
 \text{common positive gap}       &\Longrightarrow\quad \lim p=0,\\
 \text{no common positive gap}    &\Longrightarrow\quad \liminf p>0 .
 \end{array}                                                         \tag{4}
$$

Indeed if $0\le b_m\le C$ uniformly, use $\limsup p\le M_{2l}/m^l\le(C^2/m)^l$ for every fixed $l$ and then let $l$ increase. In the other case an open set has $b_m>3\sqrt m$ for each large fixed $m$. Full support gives it positive measure. Some fixed odd $l$ therefore satisfies $M_l>(2\sqrt m)^l$. On $A\le2\sqrt m$ use the odd power upper bound, and above it use Cauchy. This gives

$$
             \liminf p\ge
          \frac{[M_l-(2\sqrt m)^l]^2}{M_{2l}}>0 .
$$

No lower bound independent of $m$ on the probability of that open set is needed. The comparison can lose an arbitrarily large finite factor at any one distance.

## 4. A sufficient estimate with arbitrary distance dependence

Orient the comparison upward, $dt=-d\kappa$. On $[0,B]$ the coefficient $b$ of the unnormalized Wilson trace joins $b_G$ at zero to $b_H$ at $B$ affinely. Both are comparable with $B\asymp\log L$ for native side $L$. For $\kappa\ge B$ keep $b=b_H$. With Wilson and vector defects $S,V$, let

$$
 \mathcal V=L^4,\qquad X=(V+b'(\kappa)S)/\mathcal V,\qquad
 X_{\mathcal C}=\mathbb E_t[X\mid\mathcal C],
 \qquad w=1+\min(\kappa,B).
$$

Here $\mathcal C$ is the list of boundary links, their site vectors and the extra bonds and their endpoint vectors in (2). The values of $p$ refer to the current law. For $0<\epsilon<1$ put

$$
 z=\log\frac{1+\epsilon}{p+\epsilon},\qquad
 D_\epsilon=\log\frac{1+\epsilon}{\epsilon}.
$$

Since the same bounded mark is used throughout, differentiation on each smooth segment gives

$$
 -\partial_t\log(1+z)=
  \frac{\mathcal V\operatorname{Cov}_t(X_{\mathcal C},Y^{\rm test})}
       {(p+\epsilon)(1+z)} .                                      \tag{5}
$$

Let $C_m(\epsilon)$ be the ordered upper limits of the integral of the positive part of (5). One may first integrate over subintervals before taking positive parts to allow for recovery. In all cases take the infinite multiplier limit at fixed regulator. The floor is held fixed through (3).

**Conditional induction theorem.** Assume the endpoint hypotheses and a common positive gap at $H$. It suffices that, for an unbounded sequence of $m$,

$$
 \boxed{\quad\liminf_{\epsilon\downarrow0}
       \big[C_m(\epsilon)-\log(1+D_\epsilon)\big]=-\infty .\quad}     \tag{6}
$$

Indeed by (4) a gapless output would require a fall of $\log(1+z)$ from $\log(1+D_\epsilon)$ to at most a finite number depending on $m$ alone. The comparison would then violate (6) at every sufficiently large $m$. In particular **any finite bound at fixed $m$ uniform in the floor suffices**, with no growth restriction as $m$ increases. This is a one-sided test of loss of a null event. It imposes no absolute continuity between the two full gauge laws.

A concrete sufficient interaction estimate is

$$
 \operatorname{Cov}_t(X_{\mathcal C},Y^{\rm test})
 \le K_m\,w\,\operatorname{Var}_t X_{\mathcal C}
                      \ p(1+\log(1/p)) .                           \tag{7}
$$

Use the continuous zero value at $p=0$. Require uniformity in all inner limits. For the conclusion it is enough on the rare range $p\le p_m$ if $p_m>0$ is fixed at each $m$. To see this, stop at first passage to $p_m$, or to the final probability if smaller. This bounds the fall to that first passage. The remaining net fall is bounded by a constant depending on $p_m$ alone. This argument uses a single final subinterval for any subsequent oscillations. For fixed $p$ the denominator in (5) is at least $p(1+\log(1/p))$, by integrating the nonnegative derivative of $x(1+\log((1+\epsilon)/x))$ up to $p+\epsilon$. The remaining integral is bounded by the following estimate in the unweighted law.

**Variance budget.** For any fixed nonnegative weight $W$ on $\mathcal C$ of finite positive integral independent of hopping, write $Q^W_t$ for the weighted law. The conditional force is the same function of $\mathcal C$. In the ordered upper limits,

$$
 \int_0^\infty w\,\mathcal V
       \operatorname{Var}_{Q^W_t} X_{\mathcal C}\,d\kappa \le C .     \tag{8}
$$

The constant is uniform in the number of copies in this order. Indeed at fixed $m,J$ the data lie in $P=O(J(m+2))$ native coordinate planes with a bounded number of extra layers, in any orientations. Apply [the weighted plane proof (5)](stress-cap.md#4-the-conditional-force-also-has-a-power-saving-in-the-marked-law). Deleting terms incident on these planes costs $O(PB/L)$ per site even at half coupling. A comparison box of side $O(K^{1/100})$ may be discarded if it meets any plane. The discarded fraction is $O(PK^{1/100}/L)$. All remaining interior integrations are unchanged. Thus for $[K,2K]\cap[1,B]$ the contribution including $w$ is bounded by

$$
              C\left(\frac{\log(2K)}{K^{1/100}}+\frac{P B}L\right).
$$

At the last endpoint extend the affine coefficient over the short comparison collar as in [the sparse proof (5)](sparse-stress.md#4-a-force-estimate-uniform-in-the-positive-measurement). The boundary terms sum to $O(P B\log(2B)/L)$ and disappear in the mesh limit before any increase of $P$. Near zero integrate the full variance using boundedness of $X$ and $\partial_\kappa\mathbb E_{Q_t^W}X=-\mathcal V\operatorname{Var}_{Q_t^W}X$. On the constant-coefficient tail use nonnegativity of $V$ and its weighted mean per site at $B$, bounded by $C/B+CP/L$ by the same pressure deletion and half-coupling bound. This proves (8).

The factor in (7) permits the excess conditional mean of the force on a rare outcome to grow like the logarithm of its inverse probability. The much weaker square-root dependence from Cauchy does not suffice. For instance a scalar trajectory $p(t)=t^2$ leaves zero with $p'=2\sqrt p$. Equation (7) concerns the response of the measured event under the **actual** law. No such inequality is obtained here from angular decay alone.

### Allowing an integrable change of scale

**Revised target.** Use the signed integral test (6). A sufficient local version, weaker than (7), replaces its right side by

$$
 \left(K_m w\operatorname{Var}_t X_{\mathcal C}
                      +\frac{\rho_m(t)}{\mathcal V}\right)
                 p(1+\log(1/p)),\qquad
                  \rho_m\ge0,\quad\int\rho_m\,dt\le C_m^{\rm add}.
                                                                    \tag{7a}
$$

The integral bound must survive all inner limits and may depend on $m$. The volume denominator matters because $X$ is intensive. The denominator in (5) dominates $p(1+\log(1/p))$. Thus (8) bounds the integrated positive fall by $C K_m+C_m^{\rm add}$, enough for (6). As before one can stop at first passage on the rare range.

There is a specific reason to allow the extra term. On a fixed interval covered by [the weighted angular bound (1)](weighted-bounded.md#1-statement) the integrated variance budget for a fixed list of boxes is $O(B^{-1-1/210})$. Hence (7), imposed there, would allow **no limiting positive fall at fixed floor**. A finite change in the physical calibration could still be compatible with preserving a zero probability. The [frozen-side example](scale-shoot.md) concerns different marks and extra assumptions. It does not show that the present probability actually changes. In particular a finite change of units alone need not make a rare event typical.

**Separate the plaquette response without a fitted mass.** At fixed cutoff let $S_{\mathcal C}=\mathbb E_t[S/\mathcal V\mid\mathcal C]$. In the unweighted law set

$$
 \lambda=\frac{\operatorname{Cov}(X_{\mathcal C},S_{\mathcal C})}
                     {\operatorname{Var} S_{\mathcal C}},
 \qquad X^\perp=X_{\mathcal C}-\lambda S_{\mathcal C},
                                                                    \tag{7b}
$$

taking $\lambda=0$ at zero variance. Hold the functions in (2) fixed also when differentiating in the bare coefficient $b$ at fixed $\kappa$. Then, exactly,

$$
 \dot p=\mathcal V\operatorname{Cov}(X^\perp,Y^{\rm test})
                     -\lambda\,\partial_b p,\qquad
 \operatorname{Var}X^\perp+
      \lambda^2\operatorname{Var}S_{\mathcal C}
                         =\operatorname{Var}X_{\mathcal C}.         \tag{7c}
$$

This follows by conditioning the two derivatives separately. In particular the residual inherits (8) with unit weight. At $\kappa=0$ the recorded spins are independent of all links. Given all links, the conditional vector energy averaged over those recorded spins is constant, since every vector bond has zero mean alignment. Here $S_{\mathcal C}$ is a function only of recorded links. Hence $\lambda=b'(0)$ if the denominator is nonzero. This is the unmarked plaquette direction of the path at the parent endpoint, irrespective of the mass spectrum.

One option is now to prove (7) for the residual with its own variance and bound the integral of $[-\lambda\partial_b p]_+/[p(1+\log(1/p))]$ on the rare range. Where $p=0$ the derivative of this fixed nonnegative mark is zero. Another option retains the signed response in (7c) across a finite excursion before applying (6). Projection isolates a measurable direction. It does not identify a renormalized coupling or bound the new susceptibility. Both estimates remain open.

### What would constitute inheritance?

Equation (4) uses the smaller theory's gap only to give the initial zero. Under the physical endpoint assumptions, existence of unboundedly many tests with limiting probability zero at the **target** is already equivalent to its having a common gap. If one charges only the net change over the entire path in (6), the resulting criterion with a gapped seed is also equivalent to the target gap. Indeed a gapped target gives zero net limiting change for all sufficiently large $m$ at every fixed floor. The interval and pointwise bounds add independent requirements. We have no converse for them.

A genuinely dynamical induction would estimate (7c) using an independently controlled response of the smaller theory, with quantified errors as the new degrees of freedom are released. For example, a trivial starting group with a zero mark would also supply the initial zero in the scalar comparison. It would supply no such estimate. This example does not extend the endpoint hypotheses to $n=1$. A further check on any proposed argument is a path with a massive start and a gapless Coulomb endpoint. Wherever (4) and the response identity apply, its cost must diverge as in (6). A proof from positivity and angular damping alone must explain why it would fail this check.

## 5. How wide must the failure be?

Write $d\tau=d\kappa/w$ for a positive width, independent of orientation. The same force estimate gives two bounds without assuming (7). For any $0\le a<b\le D_\epsilon$,

$$
 \begin{split}
 \int_{\{a\le z\le b\}} w|\partial_t z|^2\,d\kappa
                &\le C\mathcal V(2+b-a),\\
 \int_0^\infty w|\partial_t\log(1+z)|^2\,d\kappa
                &\le C\mathcal V .
 \end{split}                                                       \tag{9}
$$

Here and below use fine enough meshes at each fixed list as in (8), with constants uniform on those tails. For every real $s$ apply (8) with

$$
                 W_s=1+e^s\frac{Y^{\rm test}+\epsilon}{1+\epsilon}.
$$

This mixes the unweighted law with the law marked by $Y^{\rm test}+\epsilon$. Their means of the conditional force differ by $-\partial_t z/\mathcal V$. The product of the mixture fractions is $g(s-z)$ with $g(x)=e^x/(1+e^x)^2$. Keeping the variance of just the two means gives

$$
           \int_0^\infty w\,g(s-z)|\partial_t z|^2\,d\kappa
                            \le C\mathcal V .
$$

Integrate in $s$ from $a-1$ to $b+1$. The mass of $g$ on $[-1,1]$ is positive. This proves the first inequality. Sum it over unit intervals in $z$ with weights $(1+\lfloor z\rfloor)^{-2}$ to prove the second. This use of [the mixture identity](stress-cap.md#5-a-bound-on-concentration-of-the-marked-response) charges only the part of the trajectory in the tested probability range.

In particular, any traversal from $z=b$ to $z=a$ spends width at least

$$
       \int_{\{a\le z\le b\}} d\tau
               \ \ge\ \frac{(b-a)^2}{C\mathcal V(2+b-a)} .         \tag{10}
$$

Indeed the integral of $|\partial_t z|$ on that set is at least $b-a$ by truncation. For a gapped seed and gapless output, at each sufficiently large fixed $m$ the path must traverse **every** band $[a,2a]$ above a finite level depending on $m$ and below $D_\epsilon-1$, in the ordered tails. Each such band for $a\ge1$ costs at least $c a$ inverse-volume units. The corresponding sets for dyadic $a$ have disjoint interiors in the value variable.

More generally, (7) may fail on sets of total width $O_m(1/\mathcal V)$ wherever they occur. By the second inequality of (9) their entire contribution to (5) in absolute value is bounded by a constant depending on $m$ alone. Even $o_m(\log^2(1+D_\epsilon)/\mathcal V)$ suffices with the little-oh taken as the floor is removed. Thus a single sharp jump of bounded width in inverse-volume units cannot by itself destroy this comparison. The critical question is the wider evolution of rare probabilities. The mesh limit comes first, so (10) gives no positive lower bound in physical units.

**Where the rank distinction enters the probability test.** On the bounded hopping interval of [the weighted angular estimate (1)](weighted-bounded.md#1-statement) one can replace the variance budget in the mixture proof of (9) by $C_P B^{-1-1/210}$. Each fixed list of cube boundaries and extra bonds fits in a finite union of $P$ thin coordinate collars. The same proof applies with different normal directions since the volume of every enlarged union is bounded by the sum of the individual volumes. For a traversal of the rescaled probability $(p+\epsilon)/(1+\epsilon)$ from $e^{-2a}$ to $e^{-a}$ entirely inside that interval, $a\ge1$, the ordinary hopping width must therefore be at least

$$
                 c_P\,a\,B^{1+1/210}/\mathcal V ,
                 \qquad B\asymp\log L,\quad \mathcal V=L^4.
$$

Indeed the integral of the squared log derivative in the band is at most $C_P\mathcal V(2+a)B^{-1-1/210}$, and the total log change is $a$. The constant can depend on the fixed list. In particular any sets there of total width $O(B/\mathcal V)$ contribute vanishing variation of the double logarithm by Cauchy and the second estimate of (9), already in the mesh limit. **This stronger exclusion covers unit hopping at four colors and above. At three colors the proven interval reaches just beyond three quarters.** Both bounds shrink in coupling units as the mesh goes to zero. At three colors the loss of this stronger estimate at one does not prove a transition.

**A larger exceptional set when the remaining cost is bounded.** Write $D=D_\epsilon$ and let $E$ be the exceptional part of the path. Suppose the integrated positive fall of $\log(1+z)$ off $E$ is at most $C_m$ independently of the floor. On $E$, the first bound of (9) on the full band and Cauchy give total variation of $z$ at most $[C\mathcal V(2+D)\tau(E)]^{1/2}$. Integrate the differential inequality for $1+z$ with this additive error on $E$ and the multiplicative loss elsewhere. The final value is at least the initial value times $e^{-C_m}$ minus that error. Since the initial value tends to $1+D$ at a gapped seed, even $\mathcal V\tau(E)=o(D)$ suffices as the floor is removed after the inner limits. This still requires the bound away from the exceptional set.

## 6. Other pairs of groups

The same experiment applies to [the common product law](paired-release.md#1-one-common-law-and-two-readings-of-the-same-data) for any two groups admitted there. One simple implementation uses only the boundary links of each fixed cube. Choose the nearer embedded group at one boundary bond, separately in each cube, and evaluate the corresponding pure interior function on the projected links. Use a spatial boundary bond for the choice, since a temporal bond may be fixed. At a frozen endpoint the spatial bond is Haar in the selected subgroup even in column gauge. Independent subgroup transformations at the two spatial vertices remain free, constant down their respective columns within that interval. Ties then have probability zero. The subgroup links converge in total variation after projection at fixed regulator, and convergence of the choice follows by first excluding a neighborhood of the intersection. The pure boundary functions are gauge invariant under the selected group. Their products thus have the same expectation as before fixing the columns. Apply the interior integral identity in the original ungauged pure law. This gives (3) at both endpoints.

For this version only the **full** force is needed. The unweighted integral on each arm of $\mathcal V\operatorname{Var}X_i$ is $O(B^{-p_0})$ by [the power constraint estimate](paired-release.md#2-a-sharp-variance-estimate-even-with-weights), with power $p_0$. The same bound holds for fixed weights on any fixed finite list of native planes. Indeed in (2)–(3) there, delete the terms meeting all these planes, at cost $O(P B L^3)$ in log density. In column coordinates deleting the local action terms suffices for comparison with the unweighted law in the same coordinates. Discard the incident faces at cost $O(P/L)$ per site. The remaining gauge-invariant face defects in the unweighted law have the original probabilities. The mean at infinite multiplier can be dropped for the upper bound. So (8)–(10) apply to the two arms together with $w=B^{p_0}$ and full force, changing the sign of the force on the freezing arm. Here (9)–(10) use the original widths $d\lambda/B^{p_0}$ on each arm. Separately one can pair the signed log changes at equal fractions of the unweighted mean constraint as in the paired comparison. The same conditional test (6) results. No intermediate continuum theory is needed.

This extension and the single harmonic in the unitary comparison identify different ways to measure the same limiting alternatives. The integrated bound in (6) is still open, even between two and three colors.
