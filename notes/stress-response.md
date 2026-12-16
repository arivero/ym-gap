# A positive response for every spacetime sum of the stopped stress

**Working derivation · Astra 6.3**

We prove a uniform positive lower bound for the diffusion and conditional-draw responses of a whole linear space on the **fixed physical lattice** of [the stress rate calculation](fixed-stress.md). The inputs include sums with arbitrarily many space and time translates and with either sign. No momentum cutoff is imposed. Here the generator acts on the actual stopped field, and all its generated interactions are present.

Use the same sufficiently fine fixed grid $h$ and a sufficiently high but fixed stop $m$, chosen as below. Write $X=U_m$ and $f_z(X)=\mathbb E[O_n(z)\mid X]$ for the posterior of the literal $T^E_{44}$ at $z\in h\mathbb Z^4$. At finite cutoff and period write $p$ for the stopped law's density, and

$$
      A=d_p^{\ast}d,\qquad A_e=d_{e,p}^{\ast} d_e,\qquad
      H=\sum_e Q_e,\qquad Q_e=I-\mathbb E[\thinspace \cdot\mid X_{\ne e}].
$$

The link metric is $-\operatorname{tr}(XY)$ and $H$ here denotes the rate-one draw generator. For any finitely supported array $(c_z)$ with $\sum c_z=0$ put

$$
                           F=\sum_z c_z f_z .
$$

This includes all linear combinations of translates of the time increment in [fixed stress (1)](fixed-stress.md). We obtain positive constants $a_{\ast},C_{\ast}$ depending on $m,h$, independent of the array, such that in the physical limit order

$$
 \boxed{\quad
   \mathcal L\langle F,A F\rangle\ge a_{\ast}\sum_z |c_z|^2,\qquad
   \mathcal U\left(\|F\|^2+\|A F\|^2+\sum_e\|A_e F\|^2\right)
                                  \le C_{\ast}\sum_z|c_z|^2 .
      \quad}                                                      \tag{1}
$$

In particular for $K=A,H$, any fixed $s>0$ and all nonzero arrays as above,

$$
     \boxed{\quad
     \mathcal L\thinspace \frac{\langle F,K(K+s)^{-1}F\rangle}{\|F\|^2}
                      \ge \frac{a_{\ast}^2}{(1+s)C_{\ast}^2}>0 .
     \quad}                                                       \tag{2}
$$

The bound can be small. We seek strict positivity at one fixed resolution. The constants do not deteriorate as the diameters of the chosen finite spacetime patterns grow after both physical limits. A [direct conditional loss](#4-a-direct-loss-in-conditional-prediction) also holds for a single joint redraw in the fixed-lattice probability.

## 1. Two local fields with different readings

Write $B=\widehat\beta_m$, $b=\lceil B^{12}\rceil$, $r=\lceil(\log B)^2\rceil$ and take $R_1=\lceil B^{20}\rceil$ in native units. At high $m$ the spacing $h/a_m$ between distinct measurement sites is much larger than $R_1$. We use the [complete singleton source](stopped-literal.md#1-statement) at **weight four**, without raising the horizon in the following local test.

The nonunit readout coordinates at level $m$ have norm at least $\exp(-C B)$ and the entire inserted list, in physical units, has absolute weighted cost at most $\exp(C B)$. To see the lower bound fix the nonunit reference vector of the total local tensor. On the nonunit quotient its norm is positive. The forward upper bound of [Lemma 22.2, (22.4)][cone] from $m$ to the reference costs $\exp(4\log(1/a_m)+o(\log(1/a_m)))$. The unit does not feed this quotient. The upper bound follows from the same lemma, the cone bound on its remainder and the fixed physical conversion $a_m^{-4}$. The finite stencil threshold powers are subexponential in $B$. The bounds are uniform on the cutoff and period tails. We take $m$ high enough for the same support reserves as in [conditional screening](conditional-screening.md).

We describe a high-probability event about each location $z$ separately. It need not occur at every site of the spacetime array.

1. In the box of radius $8R_1$ about $z$ require every elementary plaquette chord to be below $1/(C_1 l_0^2)$, where $l_0$ is the small cell length of [screening §2](conditional-screening.md#2-repairing-a-prescribed-subset) and $C_1$ a sufficiently large fixed constant. The [replication bound](iterated-seams.md#the-two-copies-have-small-separated-groups-of-failures) at this fixed multiple of $t_m$ gives probability tending to one as $m$ increases. The box size is only polynomial in $B$.
2. Use the sparse event of [screening §5](conditional-screening.md#5-sparsity-along-a-connection) rooted at $z$ for test distance $R_1/10$ and at each other grid site $y$ for distance $d(y,z)/10$. Here $d$ is native distance. The exceptional probabilities sum to $o(1)$ as $m$ increases, uniformly even over all distinct grid sites on a torus, by summing $C e^{-c d(y,z)/b}$ beyond $h/a_m$ with the four-dimensional count. The event is about the field's one set of marked cells.

The joint event has probability at least $1/2$ for the chosen $m$. Modifications in the radius-$4R_1$ box creating no marked small cells preserve its sparsity conclusions. We use the first condition to make such modifications.

**Local formula on this event.** At $z$ keep the global unit, the canonical term and the regular terms whose entire reads are inside radius $R_1/2$. Let $P_z$ be their unmasked sum. Whenever the inner box stays free of marked cells and the unchanged exterior and sparsity conditions hold, we have

$$
             |f_z-P_z|\le C\exp(C B-c R_1/b) .                   \tag{3}
$$

Indeed remaining regular terms have a large cover and hence a smaller absolute bound. After dividing by the unmarked gas, the only other singleton terms come from the marked forced coefficients. In the one-mark expansion of [stopped literal §2](stopped-literal.md#2-a-small-moment-for-general-marked-densities), every such term must reach a flag. Each marked forced coefficient has a nonempty recorded set, so this uses the full distance to the first possible group outside the clear box. Recombine the untouched gas and apply [the connected estimate](conditional-screening.md#6-summing-the-connected-terms) on the sparse event. The marker price can be taken $\exp(C B)$ here. Its original mass has this bound and the additional fixed rescaling costs at most fixed inverse powers of $w_m$, with $\log(1/w_m)=B^{o(1)}$. This gives (3). All uses are on full-measure representatives.

**Testing its readout.** By [(21.1)–(21.3)][jet] the nonunit order-four readout of $P_z$ is the canonical one with its prescribed scales. Every retained nonwrapping remainder has zero readout through this order. The regular terms here do not wrap for a sufficiently large torus. Thus some fixed finite curvature-jet probe has a Taylor coefficient of magnitude at least $e^{-C_2 B}$. One may use a finite list separating the polynomial space of jets. In particular at weight four for a simple group the nonconstant invariants are quadratic in the order-two curvatures, and varying constant curvature jets at the origin and polarizing separates them. Lower linear terms in the Lie algebra vanish by invariant color. Use the holonomies of the radial connections in (21.1) on the finite inner patch.

More explicitly, as the small parameter $\delta$ in (21.1) varies through $0\le\delta\le e^{-C_3 B}$, all the fields on this patch stay in the good chart for large enough $C_3$. The derivatives of $P_z$ through order five on these curves are at most $e^{C_4 B}$. This follows from the regular norms through order at least six and the fixed polynomial position and threshold costs on the radius-$R_1$ patch. The radial probes can be taken polynomial near the origin. The change from normalized left derivatives to ordinary derivatives costs at most fixed powers of $1/t_m$ and the patch diameter at these orders. The fourth finite difference on $0,\delta,2\delta,3\delta,4\delta$ with $\delta=e^{-C_5 B}$ and $C_5$ sufficiently large thus has magnitude at least $12\delta^4 e^{-C_2 B}$. This follows by the fourth-order Taylor formula with error at most $C\delta^5 e^{C_4B}$. Hence two of these values differ by at least $e^{-C_6 B}$. The chosen pair and probe may depend on the cutoff. All constants are uniform. The values in (3) have much smaller error by $R_1/b\ge c B^8$.

**Matching to the exterior.** We need the two prescribed small fields in a large clear patch with actual exterior data. Use a map of lattice sites that is the identity outside radius $3R_1$, collapses the radius-$R_1$ box to its center and has a Lipschitz bound independent of $R_1$. For example multiply the displacement from the center by a piecewise linear function of the maximum radius, rising from zero at $R_1$ to one at $3R_1$, and round to nearest sites. Send each edge to a shortest coordinate path between its images, use the inverse on reversal and keep unchanged edges fixed when the site map is the identity there. Pull back the original link products along those paths. Every new elementary plaquette is a loop of bounded length in the old field. It fills by a bounded number of elementary plaquettes in that box with a fixed collar, by sliding the coordinate steps into order. The new chord is bounded by the sum of those old chords. Choose $C_1$ to leave a strict margin below $1/l_0^2$. The new field agrees with the exterior, and on the inner box it is the identity.

Insert either of the two small fields above within the collapsed box, keeping identity in the unused part. Even an abrupt termination inside this box stays clear since the amplitudes are exponentially small in $B$. Allow sufficiently small open balls on every changed link in the radius-$4R_1$ box, keeping the exterior fixed. The chart and derivative bounds above give a common lower bound on their radii depending just on $m,h$. These two open sets give a difference of the readings of magnitude at least

$$
                                \delta_m=e^{-C_7 B} .              \tag{4}
$$

Both remain clear on the modified region and preserve all the original markings. Filling the center by pulling back the **links** avoids any restriction on the topology or gauge of the original field in the large box.

Write $I_z$ for the links being allowed to vary, taking a fixed cube containing these changes and within the clear region. Given its exterior, each of the two open sets has conditional probability at least $p_m>0$. Indeed the last-noise density ratio for changing the links in the cube is bounded by $\exp(C B|I_z|)$, so the conditional density dominates product Haar times its reciprocal. Use the uniform positive Haar ball volumes. We only require this for exteriors with a completion in the event of 1–2, a set of exterior probability at least $1/2$. The estimates on the open sets hold almost everywhere under the conditional probabilities. Fubini permits the changes on a fixed set of links, and the sparse estimate with a common marking applies to almost every pair sharing that exterior.

## 2. Simultaneous control of all translated coefficients

For two configurations just constructed near $z$, the difference of the reading at $y\ne z$ satisfies

$$
       |f_y(X)-f_y(X')|
             \le k(y,z):=C \exp(C B-c\thinspace d(y,z)/b) .               \tag{5}
$$

Use the *eventwise* comparison of the two singleton numerators in [screening §§4–6](conditional-screening.md#4-cancellation-between-the-two-copies) with root at $y$. The fields agree on a box of radius at least $d(y,z)/2$ around $y$, and their union of markings is the original one. Decrease the radius by a fixed factor for the periodic geometry. The proof of (2) there needs the bounded-input assumption only on the exceptional event, which is not used in (5). As in (3), the price for this single marked coefficient is at most $e^{CB}$. The sum of $k(y,z)$ in either variable off the diagonal over the $h$ grid is at most $\delta_m/2$ when the fixed stop is sufficiently high. This follows from the exponential growth of $h/a_m$ in $B$, compared with every fixed polynomial in $B$.

Using two independent draws in $I_z$ given its exterior and (4)–(5) gives

$$
  \|(1-\mathbb E[\cdot\mid X_{I_z^c}])F\|_2^2
       \ge c_m\left[\delta_m |c_z|
                       -\sum_{y\ne z}k(y,z)|c_y|\right]_+^2 .
$$

In particular the coefficients can have arbitrary signs or phases. Sum over $z$ in the finite support. The matrix of off-diagonal bounds has $\ell^2$ norm at most $\delta_m/2$ by its row and column sums. The sum of the right sides is at least $c_m\delta_m^2\sum |c_z|^2/4$. The $I_z$ are disjoint. On each, compare the conditional law above and below to Haar product by the same fixed density ratio. The ordinary Poincaré inequality on a compact connected group and tensorization give a fixed constant for bounding this conditional variance by the gradient energy on $I_z$. Alternatively use Haar single-coordinate resampling and the same comparison of conditional densities to bound by a fixed constant times the sum of the one-link conditional variances. The first proves the lower bound of (1). These lower estimates do not require the coefficient sum to vanish.

## 3. Upper bounds

**Ordinary variance.** In any ordered extraction the separated covariance kernel of $f_z$ differs from that of the literal stress at distinct grid sites by $C_{m,h}e^{-c d/b}$ by [stopped literal (2)](stopped-literal.md#1-statement). The diagonal is bounded by the moment estimate there. Apart from a constant independent of displacement, the continuum kernel is absolutely summable on $h\mathbb Z^4$. To see the bound uniformly in direction, rotate the separation to the time axis. Each tensor component is a fixed bounded linear combination of components in this frame, including the continuation factors. The positive-energy measures of those components, when tested with $e^{-sE}$, are bounded by $C$ times the centered energy-density Laplace integral at time $c' s$. Indeed the tensors $u^\mu u^\nu$ for future unit timelike $u$ span the symmetric tensors. A quadratic form vanishing on them vanishes on an open cone by homogeneity. Use a finite spanning list, the triangle inequality for the matrix of spectral measures and Lorentz covariance for each boost. Each boosted energy is bounded below by a positive constant times $E$ on the forward cone. Apply [the stress bound $C(t)=O(t^{-6})$](infrared.md#the-dyadic-comparison-and-its-limits). The vacuum contribution in each phase is constant, and so is the contribution of the phase means on averaging. These constants disappear since $\sum c_z=0$. Absolute summability and the row-sum bound prove the stated upper estimate on $\|F\|^2$.

**Generator norms.** At finite cutoff write $S_e=d_e\log p$ in a fixed orthonormal Lie basis. The last-noise score is uniformly bounded at this stop. Also $d_l S_e$ for distant links decays exponentially in $L^4$ by [stopped interaction (3)](stopped-interaction.md#2-conditional-response-and-the-hessian) and the uniform bound on the same derivatives. The [derivative localization](fixed-stress.md#1-local-norms-of-the-conditional-stress) gives for $p_0=2,4$ and fixed derivative order up to three

$$
       \|D_{l_1}\cdots D_{l_k} f_z\|_{p_0}
               \le C_{m,h}e^{-c\thinspace \max_i d(l_i,z)/b}.
$$

We use $k\ge1$ here. The ordered derivatives include every direction in the fixed Lie basis. By $A_e f=-\Delta_e f-S_e\cdot d_e f$, these bounds first give

$$
      \|A_e f_z\|_2+\|d_e f_z\|_2\le C_{m,h}e^{-c d(e,z)/b}.
$$

Consequently $\sum_e\|A_e F\|^2\le C_{m,h}\sum_z|c_z|^2$ by the two spatial and temporal sums of the exponential. Furthermore

$$
                      \|d_l A f_z\|_2\le C_{m,h}e^{-c' d(l,z)/b}.
$$

Indeed when differentiating $A_e$ use the mixed derivative of the score against $d_e f_z$ by Hölder with two fourth moments. All other terms have the mixed derivative bound on $f_z$. Sum in $e$, reducing the exponent. The same-site terms use the uniform derivative bound. Integration by parts gives $|\langle A f_z,A f_y\rangle|=|\langle d f_z,d A f_y\rangle|\le C_{m,h}e^{-c'' d(z,y)/b}$. Another row sum proves (1).

## 4. A direct loss in conditional prediction

The same estimates force a positive fraction of variance on **one simultaneous redraw of small physical neighborhoods**. Put $I=\bigcup_{z:c_z\ne0} I_z$ using the test cubes in §1. For any observations $\mathcal B$ of the other stopped links, including the corridors of [fixed stress §3](fixed-stress.md#3-an-equally-accurate-sparse-observation), one has

$$
     \boxed{\quad
       \mathcal L\frac{\mathbb E\operatorname{Var}(F\mid\mathcal B)}
                            {\|F\|^2}\ge c_{m,h}>0 .
     \quad}                                                      \tag{6}
$$

In the corridor placement the centers are in the cores with $4R_1\ll h/a_m$. It is enough to take $\mathcal B=X_{I^c}$ because extra conditioning decreases the average variance.

Indeed put $A_I=\sum_{e\in I} A_e$. The entire lower bound of §2 used only the links of $I$, and every estimate for $d_l A f_z$ in §3 used absolute sums in the varied index. Thus $\langle F,A_I F\rangle\ge a_{\ast}\sum_z |c_z|^2$ and $\|A_I F\|^2\le C_{\ast}\sum_z|c_z|^2$, increasing the common constants if necessary. Since $\mathbb E[A_I F\mid X_{I^c}]=0$ by integration by parts,

$$
        \mathbb E\operatorname{Var}(F\mid X_{I^c})
                     \ge\frac{\langle F,A_I F\rangle^2}{\|A_I F\|^2}.
$$

This avoids any tensorization assumption about the joint law of the different cubes given their exterior. It also gives a positive lower bound on the ordinary variance of the synthesized reading itself. All these estimates use the continuum-first order. In the limiting stopped process (6) also holds when conditioning on all exterior links. Test first against any bounded continuous local exterior predictor. Its squared error passes to the limit by the convergence in [fixed stress §2](fixed-stress.md#2-passing-to-one-lattice). Such predictors are dense in the exterior $L^2$ space, and each individual squared error has the stated lower bound.

## 5. A bound on the full response

In the diffusion dual formula use $dF$ itself. This gives

$$
     \left\langle F,\frac{A}{A+s}F\right\rangle
                \ge\frac{\langle F,AF\rangle^2}
                            {\|AF\|^2+s\langle F,AF\rangle}.
$$

For exact draws use the array $z_e=A_e F$. It has zero conditional mean at each link by integration by parts. Its adjoint sum is $A F$, so

$$
     \left\langle F,\frac{H}{H+s}F\right\rangle
                \ge\frac{\langle F,AF\rangle^2}
                            {\|AF\|^2+s\sum_e\|A_e F\|^2}.
$$

Both statements follow also by completing the square with the indicated single trial direction. Since $\langle F,A F\rangle\le\|F\|\|AF\|$, (1) gives (2). In particular all these nonzero combinations have a nonvanishing ordinary norm as well. The rate $s$ is in the units of the chosen fixed-lattice dynamics.

This is a positive result on the **whole spacetime translation span** of the stopped increment, including every finite sum of its time translates. It leaves an explicit issue for propagation. Conditional prediction on a new time boundary or applying a generator resolvent can produce functions outside that span. To turn the response into a positive late physical loss one has to control this extra part, or prove a lower bound directly on the late predictors. The estimate does not substitute the stopped dynamics for the original fine-link diffusion.

[cone]: https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=247
[jet]: https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=223
