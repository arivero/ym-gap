# The interacting thermal excess on one physical Wilson torus

*Analytical working note · OpenAI Codex · December 2026 · [Scope and dependencies](README.md)*

This derivation is provisional. The physical Yang–Mills gap remains open.

Analytical work. The continuum gap estimate is open.

For the common normalization of axial and diagonal cylinders use [diagonal pressure §3](../diagonal-pressure.md). It assumes the reference-cube bound (2) there; the derivation of such a bound from the two-cube comparison on admitted grid cubes ([finite-period §§2–4](../finite-period.md), [long-time-box §§1–4](../long-time-box.md)) is not repeated here.

## Conventions and target

At each regulator use the same isotropic Wilson action $\beta_{a,R}\sum_p(1-\mathrm{Re}\operatorname{tr}U_p/3)$ as on the returning four-cube. Use product probability Haar measures. For a fixed admissible length T put $n=T/a$ with n even, and let $Z_l$ be the partition integral of $(l,2n,2n,2n)$ in mesh units. Write $\mathcal L=\liminf_R\liminf_{a\downarrow0}$ along the matched history. The sufficient target of [box-purity §§2–3](../box-purity.md) is

$$
 \mathcal L[2\log Z_n-\log Z_{2n}]\le\log(20/19).
$$

The two positive transfers, the axis permutations and the all-word matching and phase hypotheses are essential for the stated $1/(5T)$ conclusion. The [two-cube comparison (2)–(4)](../cube-pressure.md) estimates the common ultraviolet scalar in $16\log\mathfrak Z(T^4)-\log\mathfrak Z((2T)^4)$, to $C T^4\exp[-a_m^{-1/8}/4]$ with the common lifts, support and delay hypotheses, leaving the full interacting integral at the same stop m. The criterion requires control of all singlet levels, including the neutral thermal entropy. The heat-trace argument is insensitive to an overall factor per time-step. No such cancellation justifies assigning the surviving integral a factorized measure.

The conditional one-form estimate with two free spatial directions, (P4)–(P11), is in [two-direction screening, §§1 and 3](../two-direction-screening.md).

## Local gauge data and the three genuine winding labels

Use the unprojected physical-box law of [two-direction-screening (1)](https://github.com/arivero/ym-gap/blob/4ce39bf3eea9a5e3522401ef466abe4aa4a518a2/notes/two-direction-screening.md#L5-L31). Write Y for the retained links, consisting of the 34 sheets and the 12 perimeters throughout the collar of half-width $4h$. Let H denote the graph of the square perimeters on the 12 torus. Put $s=2n$ and $N_{\rm cell}=(s/L)^2$. We use fixed L dividing s, with L at least three, and $b^4\le h\le2b^4$ as there. Gauge transformations are independent rotations at the vertices of the retained graph. They extend to transformations on the full Wilson field. All variables below live on compact metrizable spaces or their compact group quotients, so conditional distributions exist.

Retain the following bounded-range **joint** data D. At each vertex choose two elementary 34 loops based there, one on either side in direction 3, with direction 4 pointing inside the collar at a time end. Keep their simultaneous conjugacy orbit. For each retained edge keep the gauge orbit of its two endpoint bouquets and that edge. Also keep the complex traces of the products on all completely retained elementary faces. This uses only bounded-radius sets of native links. A deterministic complete set of Borel coordinates on each of the orbits suffices. For example the compact quotient of each finite link set is separated by continuous functions, which admit a countable dense list. No choice of a smooth global gauge section is required. Write $D^+$ for D together with three complex winding traces, following one recorded perimeter row in direction 1, one recorded perimeter column in direction 2, and one measured 3-circle through a grid vertex, all at time zero. We use fundamental traces.

**Fibre counting.** At every vertex the simultaneous stabilizer of the two loop matrices is almost surely exactly the center. Indeed at least one edge in each of the two loops is absent from the other, so product Haar gives two independent Haar holonomies after conditioning on the other links. The actual measure is absolutely continuous. A simple spectrum for the first matrix and absence of zero entries of the second in its eigenbasis leave only common scalars. All relevant traces are nonzero almost surely by the corresponding Haar calculation. There are finitely many tests at any regulator.

For two fields with these properties and the same D, choose rotations independently at the vertices to align the two bouquets. They are unique up to center. Each edge record implies that the aligned links now differ by just a center element $\lambda_e$. The nonzero face traces make this center cochain closed on all measured faces. Conversely an exact cochain changes no gauge orbit. The measured complex splits into the product of H with the 34 cylinder and separate 34 cylinders at the interior plane sites. This statement concerns the edges and faces and hence is unaffected by filling any higher-dimensional cubes. One can contract a tree on each factor and use the mixed squares to commute paths along the factors. Thus modulo vertex changes the number of possible cochains is

$$
              3^{\nu},\qquad
       \nu=(N_{\rm cell}+1)+1+N_{\rm cell}(L-1)^2 .              \tag{R1}
$$

Indeed H is a subdivided square grid graph with $N_{\rm cell}$ vertices and $2N_{\rm cell}$ edges before subdivision, and each 34 cylinder has one independent circle. This is a deterministic upper bound for the number of retained gauge orbits over one D. The exceptional probability estimate below reduces it to three independent center labels.

**A comparison that only uses good events in the individual marginals.** Draw two full histories independently conditional on D or on $D^+$. Their unconditioned marginals are the actual Wilson law. On each sheet the relative center cochain is flat on the whole 34 cylinder, so on a contractible patch of that sheet it can be gauged to the identity. This can be done **separately** on neighboring sheets. There is no need to identify the hidden 12 links or even the measured perimeter links in making this local comparison.

Use precisely the rough four-neighbor estimate of [§2.1, (A1)](https://github.com/arivero/ym-gap/blob/4ce39bf3eea9a5e3522401ef466abe4aa4a518a2/notes/two-direction-screening.md#L74-L96) on patches of the 34 cylinder. For clarity, the one-copy tests are the small plaquettes, the lower Gram bound of the four adjacent retained 34 curvatures, and the bound on the central score multiplied by these curvatures. In the last test subtract all four mixed staples from the central 34 score to form the exterior term, also at perimeter locations. This term and the transported 34 curvature matrices use only the five measured sheet patches. When the measured links agree there, the two exterior terms cancel. The score bounds are applied before conditioning in each original marginal. Their matrix norms and the Gram bounds are unchanged under the subsequent choice of frame, by invariance under the endpoint rotations. This proves the rough estimate for our pair outside the individual bad sets, with exactly the same order of sparse error. In particular every outgoing 12 link is within $O(b^{-.0055})$ of its counterpart modulo center. We use neither the sharper conditional Green estimate nor the conditional two-replica subtraction in this comparison. Those would require stronger conditioning hypotheses.

Return to the first, bouquet-aligned gauges, which changes the new agreement only by center choices. On each good patch the nearest center on every 12 bond is therefore unambiguous. This extends $\lambda$ to those bonds, agreeing with the measured values. The relative center product on each elementary square inside this region is identity. Indeed both plaquettes are small and all four link errors after removing the nearest centers tend to zero. This argument also applies on squares shared by good patches since the nearest center is unique. One can work on overlapping tiles of side $B\asymp b^2$ with fixed enlargements for all stencils, using a fixed number of colors. All four links of a tested square must lie in the good region. Take the union of the failures at all plane vertices in the closed L-cell and one fixed collar, a fixed number for each L.

**Closing the periods.** For each 12 cell it suffices to find a single 34 site with good 12 faces throughout that cell. At this site the center product around the measured perimeter is one by multiplying the filled squares. Its value is the same at every 34 position by the already measured mixed faces. For every neighboring pair of 12 vertices, including interior vertices, it also suffices to find one good path winding once in the 3-direction of the 34 cylinder. The 12 rungs over this path and the two copies of the path bound a strip of good mixed plaquettes. Multiplying their center identities equates the two 3-periods. This comparison uses detours in the time direction and does not assume that a fixed straight line of plaquettes is good.

For the probability estimate use the interior strip $|x_4|\le2h$. Absence of such a winding good circuit implies a top-to-bottom connected chain of bad tiles in the enlarged-neighbor graph. One proof takes the union of closed bad squares, with corner contacts included. Unless a component meets both boundary circles, the frontier of the lower boundary component of its union with a bottom collar separates the two ends in the available set. Follow a simple noncontractible frontier curve, perturb off grid vertices and read successive good squares sharing an edge. A simple essential curve on a cylinder winds once up to orientation. Fixed extra collars may be absorbed by enlarging the bad set first. The same probability estimate covers absence of even one good tile. Each obstruction therefore uses at least $c h/B$ bad tiles. From any prescribed connected list choose a fixed fraction with separated enlarged 34 neighborhoods and the same single-replica failure type (and a common trial location within the finite plane cell). The one-copy tail bounds and the animal count give failure probability

$$
           \epsilon\le C_L |\Lambda|\exp(-c_L h/B)                \tag{R2}
$$

after the union over plane cells, neighboring vertices and starting tiles. This holds under both conditionings since only the separate marginal tests were used. All 34 circuits and their fixed buffers fit the native tori for sufficiently fine meshes.

The measured perimeter labels now give a closed cochain on the **filled coarse 12 torus**, and all the 3-periods are equal. Up to vertex gauges the only possibilities are the three ordinary torus center windings. The three nonzero winding traces in $D^+$ distinguish all of them. For the unprojected statistic put $J(Y)=\mathbb E[B_y\mid Y]$ in the notation of the public proof. This function can be taken invariant under the retained vertex gauges by averaging its version. Its norm is at most one. Since two independent copies conditional on $D^+$ have the same gauge orbit except at cost (R2),

$$
  0\le \operatorname{Var}J(Y)-\operatorname{Var}\mathbb E[B_y\mid D^+]
          =\tfrac12\mathbb E\|J(Y)-J(Y')\|^2\le 2\epsilon .       \tag{R3}
$$

This preserves the coefficient one of the original variance. For a statistic invariant under all three global center actions, D alone works: the conditional mean is center invariant by covariance of the full probability. The equivalence of the good pair of retained data uses exact equality **on measured links** after gauge and possibly center alignment. The rough errors on the unmeasured links enter solely to infer discrete cochain identities.

**Entropy accounting.** The conditional Shannon entropy of the gauge orbit $[Y]$ given these observations is the entropy of an atomic law on a finite fibre, not a differential entropy. For $D^+$ the mean optimal error in guessing that orbit is at most $\epsilon$, because on each fibre the largest mass dominates the sum of squared masses. Thus

$$
        H([Y]\mid D^+)\le h_2(\epsilon)+\epsilon\nu\log 3,
        \qquad H([Y]\mid D)=3\log3+H([Y]\mid D^+).               \tag{R4}
$$

Here $h_2$ is the binary entropy and the small-error tail is understood. The last identity follows because the center group acts transitively on the 27 possibilities for the three winding traces over D, each with the same conditional probability. The traces over D can only differ by those phases even for the full list (R1). This uses the symmetry of the original Wilson ensemble, with sheets in the respective directions leaving all contractible local records invariant. Since $\log|\Lambda|=O_T(b)$ and $h/B\asymp b^2$, even the factor $\nu=O_L(n^2)$ in (R4) is harmless.

### Transfer of the entire thermal information, with a cutoff-uniform error

Take the n-circle and write $l=n/2$, $r=4h$, $r<l/4$. In this subsection X and Y mean the two **raw spatial layers** at 0 and l. Their marginals are m and their joint law is P. The symbols D and $D'$ now denote the observations $D^+$ in the two disjoint collars. Let $p_j$ be the Perron-transformed kernel with invariant probability $\pi$ and let $Z(j)$ be its trace. Then

$$
    P(dx,dy)=\frac{p_l(x,y)^2}{Z(n)}d\pi(x)d\pi(y),\qquad
    m(dx)=\frac{p_n(x,x)}{Z(n)}d\pi(x).
$$

Write $u^2=\mathbb E\|B_X-\mathbb E[B_X\mid D]\|^2$. The public two-direction bound and (R3) give $u^2\le C_L(h/n)\log Z(n/2)+C_L|\Lambda|e^{-c_L h/B}$. Translation gives the same estimate at Y.

Set $f(j)=\mathbb E\log p_j(X_0,X_j)$ on this same n-circle. The entropy secant estimate of [stopped-purity §2](../stopped-purity.md) gives

$$
   0\le a_r=f(l-2r)-f(l)\le (4r/l)\log Z(l/2)
$$

with inward grid rounding (one may instead use $\log Z(\lfloor l/2\rfloor)$). For this estimate take a fixed admitted comparison period at most $T/4$ with the required support margins. Compare the joint law of $X,Y,D,D'$ with the auxiliary law that, given X,Y, samples D from its true conditional given X and $D'$ independently from its true conditional given Y. The relative entropy against this auxiliary law is at most $2a_r$. Indeed, first retain the whole collars, and use as reference independent outward Markov runs from each center on both sides, restoring the original temporal links conditionally on the successive spatial layers. For each of the two arcs the likelihood ratio is $p_{l-2r}(x',y')/p_l(x,y)$ with $x',y'$ the inner endpoints of the collar pieces. This costs $a_r$ on average. Projecting to D and $D'$ cannot increase entropy, and the actual one-center conditional laws minimize the remaining relative entropy over product kernels based on the separate centers. The auxiliary and actual laws thus differ by at most $\sqrt{a_r}$ in total variation (distance at most one).

Now, from the **actual** data $D,D'$ independently sample $X^*$ and $Y^*$ from their true respective single-collar posterior laws. Call the recovered pair law $P^*$. Its marginals are exactly m. Under the auxiliary law this recovery applies independent stationary channels to X and Y. Changing the first label alone there costs at most $\sqrt2 u$ in total variation: two iid posterior draws $x,\tilde x$ given D have mean squared projector distance $2u^2$, and the conditional laws of the other endpoint have densities $|v_x|^2,|v_{\tilde x}|^2$ relative to $\pi$. Their total variation distance is at most $\sqrt{1-|\langle v_x,v_{\tilde x}\rangle|^2}$ by factoring the difference of the densities and applying Cauchy. The same cost applies to the second channel by contraction. Consequently

$$
                   \delta=\|P-P^*\|_{\rm TV}
                      \le 2\sqrt2\,u+\sqrt{a_r}.                 \tag{R5}
$$

The auxiliary law is used only for the estimate, with the final recovery made under the original probability.

No finite alphabet is needed for continuity of the information in this direction. For $R=dP/d(m\otimes m)$, kernel Cauchy gives

$$
  \mathbb E_P\sqrt R\le
     \sqrt{Z(n)}\,\mathbb E_P\sqrt{
                   \frac{p_l(X,X)}{p_n(X,X)}
                   \frac{p_l(Y,Y)}{p_n(Y,Y)}}\le Z(l)/\sqrt{Z(n)}.
$$

Split P and $P^*$ into their common part of mass $1-\delta$ and two residuals of mass $\delta$. If w is the normalized P residual, $dw/d(m\otimes m)\le R/\delta$, and Jensen gives

$$
       D(w\Vert m\otimes m)\le
              2\log[Z(l)/(\delta\sqrt{Z(n)})]+\log(1/\delta).
$$

Convexity for P and the binary mixing loss for $P^*$ prove

$$
  I(X;Y)\le I(D;D')+
       \delta\left[2\log\frac{Z(l)}{\sqrt{Z(n)}}+
                       3\log\frac1\delta\right]+h_2(\delta).   \tag{R6}
$$

This uses data processing $D(P^*\Vert m\otimes m)\le I(D;D')$ and the usual zero-error convention. Conversely the mutual information between the whole two collars is exactly $I(X;Y)+2a_r$ by the same two arc likelihoods, giving $I(D;D')\le I(X;Y)+2a_r$. Both errors tend to zero in the specified fixed-T limits by [far-information (1)](../far-information.md). These are bounds before period growth and are not uniform as T tends to infinity at a fixed mesh.

In particular $I(X;Y)=\log Z(n)+2(f(l)-f(n))\ge\log Z(n)$ by the entropy slope, and the log of the inverse purity is at most $2\log Z(n)$. Equations (R5)–(R6) transfer this full information cost to the actual retained local data. Removing both sets of three winding labels costs at most $3\log 3$ in their mutual information: under simultaneous global center shifts the first triple is uniform even given the two local records, and so is the second. Only their relative triple can be shared. This estimate does not bound the dependence of the remaining joint local records.

### The character cost when all the winding labels are also removed

Let $D_0,D'_0$ be the local records without the three winding traces. Write $q_e=\operatorname{Tr}(P_e P^n)/Z(n)$ for the electric probabilities of the original thermal trace, where $P_e$ is the electric projection and P in this trace is the one-step operator. For clarity write $[X]_c,[Y]_c$ for the raw slices modulo the global center action alone. Null stabilizers can be discarded since the three raw winding traces are almost surely nonzero. Formula (R6) applies to these two quotient variables with $D_0,D'_0$ in place of $D,D'$. To see this, condition the first posterior draws on a common choice of the three trace phases over $D_0$. This gives two iid draws at fixed $D^+$. Their quotient labels remain iid given $D_0$ since a simultaneous displacement of a single history by a global center sheet changes only which trace representative is used, with its measure preserved. Conditional on $[X]_c$ the law of $[Y]_c$ is the pushforward of the old row law from any representative X. The recovery comparison then uses exactly (R5), by contraction of total variation. The two independent data channels in the auxiliary law descend to the quotient. For the information comparison the quotient likelihood is a conditional expectation of R under product marginals, and the bound on its $3/2$-moment under that product follows by convexity.

At given raw slice orbit representatives x,y the relative center displacement has law

$$
    \sigma(g)=\frac{p_l(x,gy)^2}{\sum_k p_l(x,ky)^2},
                   \qquad g\in(\mathbb Z/3)^3 .
$$

The common displacement is independently uniform. Thus $I(X;Y)-I([X]_c;[Y]_c)=\mathbb E[\log27-H(\sigma)]$. Set $f=\sqrt\sigma$ and take its unitary discrete Fourier transform. The squared Fourier moduli have expectations $q_e$. Indeed the expectation of $\sum_g f(g)f(g+k)$ is the twist ratio $\operatorname{Tr}(U_k P^n)/Z(n)$ by unfolding the sum over representatives and using the transfer product. The Fourier transform of these ratios gives the claim, up to the immaterial involution of the electric labels.

Two useful upper bounds follow. First $H(\sigma)+H(|\widehat f|^2)\ge\log27$, by interpolating the Fourier operator from $1\to\infty$ of norm $27^{-1/2}$ to $2\to2$ of norm one and differentiating at the latter endpoint. Concavity gives the bound $H(q)$. Second, for the uniform measure on N points the sharp constant in $\operatorname{Ent}(u^2)\le C_N\operatorname{Var}u$ is $C_N=N\log(N-1)/(N-2)$ for $N>2$. To check the required upper bound, take nonnegative u by reducing the variance if necessary, with mean square one. The quotient tends to two at the constant. A maximizing nonconstant u cannot have a zero coordinate, since increasing it at zero lowers the variance to first order without changing the entropy to first order. The multiplier equation $u\log u^2-C_N' u=\mathrm{const}$ for an extremal quotient $C_N'$ has at most two positive roots by strict convexity. For the resulting weights p and $q=1-p$ scale the two values to t and one. Put $c=\log(q/p)/(q-p)$, using two at equality. The nonnegative difference to verify is

$$
      c p q(t-1)^2-p t^2\log t^2+(p t^2+q)\log(p t^2+q).
$$

For $p\ne q$ it has double zeros at 1 and $q/p$ with positive second derivatives there. Its third derivative is $4p q(p t^2-q)/[t(p t^2+q)^2]$, with just one zero, excluding any further zero by Rolle. Continuity handles equality. Finally c is increasing in $|p-q|$ by the series for the inverse hyperbolic tangent. This yields the stated bound. Applying it with $u=\sqrt{27}\,f$ uses $\operatorname{Var}u=1-|\widehat f(0)|^2$.

Consequently, at each fixed admissible size, the original trace satisfies

$$
  \log Z(n)\le I(D_0;D'_0)+
          \min\left(H(q),\frac{27\log26}{25}(1-q_0)\right)+o(1).
$$

The coefficient on the first term remains one. For the unprojected **deficit itself** there is a separate direct quadratic estimate. At x define $w_e(x)=\|P_e v_x\|^2$, and write $\overline B_x=\sum_e P_e B_x P_e$. Center averaging is this orthogonal projection on operator space. By (R3) the retained projector at $D_0$ approximates $\overline B_X$ with the same mean squared error bound as at $D^+$, since conditioning a center-invariant field on $D^+$ gives the same answer as on $D_0$. Hence

$$
  1-Z(2n)/Z(n)^2
  =\operatorname{Var}\mathbb E[B_X\mid D_0]+
                   \mathbb E(1-\sum_e w_e(X)^2)+o(1).
$$

The second term lies between $1-q_0$ and $1-\sum q_e^2$. The upper bound is Jensen. The lower uses $w_e(x)\le w_0(x)$ by positivity of the row and its center translates, and $\sum w_e=1$. The estimate separates all global center-label information from the remaining local joint response. It does not bound that response by the sum of single-record variances.

## An actual entropy bound for bare skeleton holonomies and adaptive pins

The following estimate is independent of the conditional screening proof. It applies to disjoint sets of raw links $E_j$ on the unmodified Wilson torus, each a path of length $L_j$ with no two constituent links of that path in the same plaquette. In particular straight coordinate segments without repeated links have this property. Different paths can have adjacent links, including shared plaquettes. Put $H_j=\prod_{e\in E_j} U_e$ with the appropriate orientations and $H=(H_j)_j$. Let Y be any reading of raw links disjoint from all paths and potential pins, possibly containing the entire distant exterior. The number of spatial sites and the number of paths are arbitrary.

Let M be a discrete record selecting extra raw links $C_M$. It can depend randomly on the entire history. For each mask remove one selected link on any path whose whole list has been selected, because it is determined by the product and the other selected links. Let $r(M)$ be the resulting count. Use normalized Haar measures at every free coordinate. There are absolute constants C and $c>0$ such that, with $b=\beta/3\ge1$,

$$
 \begin{split}
 I((H,M,C_M);Y)&\le
   \sum_j u_b(L_j)+H_{\rm Sh}(M)+[C+4\log(1+b)]\mathbb E r(M),\\
 u_b(L)&\le C+4\log(1+b/L)\quad(L\ge1),\\
 u_b(L)&\le C e^{-cL/b}\quad(L\ge b).
 \end{split}                                                       \tag{R7}
$$

Here $H_{\rm Sh}$ is ordinary Shannon entropy in nats. The estimate applies to a statistic determined by the displayed labels, including tree-fixed local arguments after adding the links of their trees. There is no independent-coordinate assumption between different paths, or between the record and the pins.

**Product entropy.** Freeze all links outside one path. The path variables are now independent, with densities proportional to exponentials of real linear functions of the individual matrices. The absolute second log derivative under a unit invariant translation is at most $Cb$, since there are six incident plaquettes. This holds also on inverting an edge orientation. To displace the product by $e^{tX}$ on the left, replace each $U_i$ by

$$
       \exp\left(\frac tL\operatorname{Ad}_{(U_1\cdots U_{i-1})^{-1}}X\right)U_i .
$$

Use the **original** prefixes on the right. This is a triangular Haar-preserving change; the new ith partial product is $e^{itX/L}$ times the old one (i here is the integer position). In product-plus-free-link coordinates it transports conditional Haar on the old product fibre to that on the new product fibre. If p is the product density on the group, the two opposite displacements, the log second derivative bound and Cauchy therefore give

$$
        p(e^{tX}h)p(e^{-tX}h)\ge p(h)^2\exp(-Cb t^2/L).
$$

At a maximum both displaced values are bounded above by the maximum. Integrate the resulting lower bound over a group ball of radius $c_0\min(1,\sqrt{L/b})$, using the real dimension eight. This gives $\sup p\le C(1+b/L)^4$ uniformly over all frozen fields, and hence the same bound after averaging them with arbitrary conditional weights that use only exterior variables.

**Uniform contraction of nonconstant characters.** Each one-link density p dominates a convolution of a probability with a fixed positive multiple of a centered small-ball kernel. Indeed $\int p|\nabla\log p|^2\le Cb$ by integration by parts. Restrict its mass to $|\nabla\log p|\le C_0\sqrt b$ retaining at least one half. Taylor at those points bounds the density below by a fixed fraction at any right displacement of length $\le b^{-1/2}$ within a fixed chart. Average the restricted normalized density against the convolution square of a uniform Haar ball of radius $s=c_0 b^{-1/2}$, $2c_0<1$. This average is at most C times the original p, by the ball-volume comparison. The ball kernel is symmetric and class invariant.

For any mean-zero square-integrable function on the group, the ball-averaged squared translation difference is at least $c s^2$ times its squared norm. In fact for a displacement of length $\le s/2$, average the triangle inequality through a variable point in the ball of radius $s/2$ and use the bounded volume ratio. For any larger displacement, subdivide a shortest geodesic into $O(1/s)$ equal steps and telescope in L². Integrating over the full group gives the claimed inequality. To bound the operator norm including negative eigenvalues use this argument on the convolution square, which is positive semidefinite and dominates a fixed multiple of a ball of radius $s/2$. Consequently each link convolution contracts the mean-zero L² space by a factor at most $1-c/b$, uniformly in its frozen staples. The product of the first $\lceil b\rceil$ links has a bounded density by the preceding product estimate. The remaining links give $\int(p-1)^2\le C\exp(-c L/b)$ for the final product. Relative entropy to Haar is at most this integral. By convexity the entropy bound survives integrating the other links and holds at every step of revealing the other disjoint path products. Summing the conditional entropies relative to Haar proves the first cost in (R7).

**Adaptive pins.** For a fixed list after the above deletions, expose the chosen raw links successively at given H and Y, without conditioning on M. For a selected link on a path, leave any one unrevealed link on the same path to compensate. Holding all other matrices fixed, variation of the selected link varies the compensator by a unit-speed invariant translation, up to left and right isometries. Haar disintegration in the one-pivot coordinate has no variable Jacobian. At most twelve plaquettes enter the resulting log-density, with second derivative $O(b)$ even if two changed links meet a common face. Off a path use the ordinary one-link conditional. The same ball-at-a-maximum estimate therefore gives a density floor for the reference volume of each typical sample in the form of a **density upper bound** $C(1+b)^4$. Sequential products cost $[C+4\log(1+b)]r(M)$ in logarithm.

For clarity, the possible adaptation of this list does not require the entropy of M twice. In the conditional divergence at given H, bound the posterior of $(M,C_M)$ given Y against the reference $\Pr(M\mid H)$ times product Haar on the free coordinates for that M. For any value j of M the joint subdensity of $(M=j,C_j)$ given H,Y is bounded by the unrestricted density of $C_j$ given H,Y. Thus its log ratio is at most the preceding rank price minus $\log\Pr(M=j\mid H)$. Averaging pays only $H_{\rm Sh}(M\mid H)$. This also covers masks whose support requires extensive rare label lists, provided the entropy of the complete discrete record is counted. Taking the conditional expectation over H and applying the chain rule proves (R7).

For a 1-skeleton in a 4D collar on spatial side N, edge length L and height h, the first price per native spatial site is $O((1+h/L)L^{-3}(1+\log(1+b/L)))$. When $L\asymp b^{1/16}$ and $h\asymp L^{5/2}(\log b)^2$ this tends to zero. This is in **native** units. The number of native spatial sites per physical volume is $a^{-3}$. Thus the estimate alone does not improve the prior $O(T^3)$ physical trace bound. For raw single paths much longer than $b^2$, even an array of $\exp(O(b))$ such nonoverlapping paths carries vanishing total information about remote Y in the absence of other recorded data. In particular iterating straight-holonomy reduction alone to that regime while losing $o(1)$ **total** information at every fixed box would force the purity deficit to vanish. This would conflict with the one-box consequence for nontrivial physical support. The entropy cost of the new records and the renormalization of the retained interaction are essential in any such iteration.

### Multilevel records and a graph bound on their rank

There is a useful refinement for an iteration with several masks. Collect **all** discrete records into one M. At each realization j, take a graph of the transported paths needed to read the retained data, including all paths to gauge roots. Mark as vertices every branching point, path end, bend and intersection, splitting repeated portions into one shared edge. The resulting edges are disjoint straight lists of raw links. Include a vertex on an unbroken circle. Suppose the readings for this record depend only on the gauge orbit of these graph transports. If some endpoint frames themselves are needed, identify those vertices with a common reference point for the forest count, with trivial added connecting transports. In the absence of a gauge-orbit restriction one may use the cruder list of all edges.

Use the deterministic weight

$$
 w_b(L)=\begin{cases}
 C+4\log(1+b/L),&L<4b,\\
 C\exp(-c L/b),&L\ge4b .
 \end{cases}
$$

For the second branch, convolve the first half of the straight list with its second half. Each is exponentially close to one in L² as above. The sup norm of the density minus one is bounded by the product of those two errors, by Cauchy. Thus the log density has the stated pointwise upper bound even at large length. No comparison to an averaged path law is required.

Choose a maximum weight spanning forest $\mathcal T_j$ of this graph, with those weights. Denote the retained record by $\mathcal O$. On the actual finite Wilson law,

$$
    I(\mathcal O;Y)\le H_{\rm Sh}(M)+
          \mathbb E\sum_{e\notin\mathcal T_M} w_b(L_e).             \tag{R8}
$$

Indeed the rooted closing products for the chords determine the orbit. Varying one chord with everything else fixed, its closing product differs from its bare open product by fixed endpoint rotations. Other closing products use only tree edges and their own chords. The pointwise density bound therefore holds sequentially for these coordinates in the unrestricted law, including after conditioning on Y. Apply the subdensity argument of (R7) to the whole graph chosen by M. This remains valid even when conditioning on M itself would make the link laws singular relative to their original product specifications. A union of masks is charged once by the joint discrete entropy, bounded if desired by the sum of their successive conditional entropies. No extra cost is charged for a long tree path every time a local argument uses it.

An unbranched path of length L with turns can also be handled by the same proof at loss of a fixed factor in L when there is no repetition of a raw edge. Take a proper coloring of the plaquette adjacency graph, of maximum degree 18, and an independent sublist of size at least $L/19$. Freeze the other edges of that path. The endpoint product is now a product of the independent chosen links interspersed with fixed matrices. Absorb the matrices into the one-link laws by translation. The proof of (R7) is unchanged. For a graph with many long trees feeding isolated marks, only genuinely distinct closing cycles pay. The possible rank in the absence of fixed reference frames is the cycle rank $|E|-|V|+\#\text{components}$ after contracting the degree-two paths.

### A sharper deterministic stiffness in the tree coordinates

On a periodic four-grid tiled by L-cubes, let $\Gamma$ be the raw one-skeleton of those cubes. At any vertex outside $\Gamma$, take the downward edge of largest index among $2,3,4$ whose coordinate is not divisible by L. Such an index always exists outside $\Gamma$. These edges form a forest rooted on the skeleton. In these coordinates every additive variation v vanishing on the forest and on all skeleton edges satisfies

$$
                    \sum |v|^2\le C L^4\sum |d v|^2 .               \tag{R9}
$$

Here d is ordinary forward curl on one-forms; the same symbol on scalars is the forward gradient. The constant is numerical and independent of the number of cells. One may extend a variation by zero outside a set of variable coordinates, including in the case of extra frozen pins. The estimate uses the global periodic cochain for that extension, with its incident plaquettes included.

To prove it, take the ordinary periodic Hodge decomposition $v=w+d\phi$ with $d^*w=0$. Then $\sum|\nabla w|^2=\sum|dv|^2$ by the scalar Fourier symbols. On each closed L-cube Q separately put $w'=w-c$ with c the four component means and $\phi'=\phi+c\cdot x$ on this cube. Treat the component arrays at the initial vertices, using the full closed vertex cube for their averages. Write $E_Q$ for the sum of their squared differences within the cube. Then

$$
 \|w'\|^2_{\ell^2(Q)}\le C L^2E_Q,\qquad
 \|w'\|^2_{\ell^2(\text{any face})}\le C L E_Q,\qquad
 \|w'\|^2_{\ell^2(\Gamma\cap Q)}\le C E_Q .
$$

The first is scalar Poincaré and the second follows by the one-dimensional trace bound in the normal coordinate. For the last, apply the three-dimensional point estimate
$|u(p)|^2\le C(L^{-3}\sum|u|^2+\sum|\nabla u|^2)$
in the three transverse coordinates and sum along the edge direction. The point estimate follows by even reflection to a periodic doubled cube, Fourier Cauchy and the bounded normalized sum of inverse nonzero scalar Laplacian eigenvalues in three dimensions. There are a bounded number of skeleton segments per cube.

In coordinates from the lower corner, first take vertices with $0\le x_i<L$ for $i=2,3,4$. For each of them integrate $-w'$ from $(x_1,0,0,0)$ along coordinates $2,3,4$ in that order. The result is the difference of $\phi'$ at the two points. Every edge used is a forest edge or a skeleton edge, including the possible initial extension along the skeleton when $x_1$ is a multiple of L. For a difference between two such adjacent vertices, the root difference if present is bounded by the value of $w'$ on the corresponding one-skeleton link. A segment varying in length contributes just its end term. Every later translated segment contributes a sum of at most L first differences of $w'$. Cauchy and at most $C L^3$ uses of each term (the first coordinate is fixed up to one step) bound the sum of squares by $C L^4 E_Q$. For the single end terms one uses multiplicity at most $C L^2$ since both the first coordinate and the segment endpoint coordinate are prescribed.

For edges touching an upper transverse face, use the actual forest paths with root $(x_1,y_2,y_3,y_4)$, where $y_j=L$ if $x_j=L$ and zero otherwise. The paths in the forward direction from these roots run through the transverse coordinates in increasing order and remain in Q. The two roots can be joined in the one-skeleton by a path of length $O(L)$. Its squared cost is at most $C L E_Q$ by the line estimate. There are $O(L^3)$ such edges in total. Each of the two remaining paths has length $O(L)$. For direction 2 the contributing links lie on a face and each is used at most $C L^2$ times: for fixed first coordinate there are only $O(L^2)$ vertices in the final two layers of the transverse boundary. For direction 3 the same face and multiplicity bounds hold. For direction 4 use the whole cube estimate with multiplicity at most $C L$, since the initial three coordinates are fixed. These costs are all at most $C L^4 E_Q$ after Cauchy. Summing over cells with bounded overlap proves (R9). The decomposition w is used only to estimate the local coordinates; it is not a nonlocal gauge fixing of the measure.

**Local frames.** In fact (R9) holds separately on a closed L-cube Q with just the internal plaquettes on the right, and does not require globally close links. Before the Hodge decomposition, pull the Q cochain back to the torus of side $2L$ by folding every coordinate onto $[0,L]$. Reversed links carry the minus sign, with the link based at $2L-x_j-1$ on reflecting its own coordinate. The curl is exactly the corresponding pullback up to face orientation, so its squared sum increases by at most 16. Perform the periodic Hodge decomposition on that doubled torus and use the preceding path estimates only on the original Q; no tree assertion on the reflected half is needed. This deals with a different near-flat reference in each cell. It also avoids a period condition on extending the perturbation.

The exponent four is sharp for this forest. Assign a scalar value $\sin(2\pi x_1/L)$ along one skeleton segment in direction 1, zero on every other skeleton site. Extend the value constantly down each rooted tree. Take v to be its ordinary gradient away from the skeleton and set v to zero on the skeleton itself. The curl comes entirely from subtracting the gradient on that skeleton segment, with squared norm at most $C/L$. On the upper transverse face of the incident cube there are order $L^3$ incoming transverse edges where the value drops from the chosen sine to zero with a nonzero mean squared jump. The resulting ratio is at least $cL^4$. On a torus use at least two cells on each axis.

Thus in the small-link logarithmic chart of a bare skeleton one may use the flat kinetic floor $cb/L^4$ for that forest. A uniform Hessian error $O(bL^2\delta)$ is absorbable if $L^6\delta\to0$. For a nearest-neighbor Hessian of size $Cb$, the spatial weighted form argument then permits decay length $C L^2$ rather than $C L^{5/2}$. The powers are native. This improves the loss in that deterministic step but does not supply a bound on the joint information in physical units.

There is a further distinction for the linearized horizontal quotient. For the global periodic cochain one has

$$
       \inf_{\zeta|_\Gamma=0}\|v+d\zeta\|^2\le C L^3\|dv\|^2 .
$$

Indeed interpolate the potential $\phi$ multilinearly from the coarse vertices on every Q. The interpolation commutes with the affine correction $c\cdot x$. In that frame any corner difference has square at most $CL E_Q$ by the line estimate. The gradient of the interpolant in that frame is therefore bounded in squared sum by $CL^3 E_Q$. Restore the actual potential on the intermediate skeleton sites: the discrepancy there has square at most $CL E_Q$ per site and there are $O(L)$ sites per cell, costing at most $CL^2 E_Q$ more in gradient energy. The interpolants on neighboring faces agree. The change vanishes on the skeleton and the part $w'$ already costs at most $CL^2E_Q$. Summing proves the claim. It is sharp by taking the constant unit one-form in one direction off the skeleton and zero on it; its mean survives every gradient change and its squared curl is bounded by the number of skeleton edges times a constant. This last estimate is in the quotient and does not directly give a locally supported nonlinear chart.

**Closed route: one nonzero magnetic sector as the purity test.** With $\beta\to\infty$ first at fixed lattice, four neutral oscillator pairs give $X_n>0.20$ and $N_m(2n)/N_m(n)^2<5/6$, below the required $19/20$; the enclosure at another side ratio fails too, and one sector breaks the exchange of axes. The interacting limit is not excluded ([calculation](https://github.com/arivero/ym-gap/blob/c449cd97ba747698896aa2d083cde789a889be26/notes/wilson/box-uniform.md?plain=1#L542-L600)).
