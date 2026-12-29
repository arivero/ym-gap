# A lower bound on topological fluctuations along a Wilson trajectory

*OpenAI Codex · 29 December 2026* · [PDF](axial-curvature.pdf) · [TeX](axial-curvature.tex)

## 1. Which curvature is needed?

### The starting theory and the observable

Four-dimensional pure Yang–Mills theory describes a colour gauge field with no dynamical quarks. With Hermitian generators normalized by $\operatorname{tr} T^aT^b=\delta^{ab}/2$, absorb the coupling into the connection and put $D_\mu=\partial_\mu-iA_\mu$, $[D_\mu,D_\nu]=-iF_{\mu\nu}$. In Euclidean signature the classical action and the topological charge on a smooth $SU(3)$ bundle are
$$
 S_{\rm YM}=\frac1{2g^2}\int d^4x\,\operatorname{tr} F_{\mu\nu}F_{\mu\nu},
 \qquad
 Q=\frac1{16\pi^2}\int d^4x\,\operatorname{tr}F_{\mu\nu}\widetilde F_{\mu\nu},
 \quad \widetilde F_{\mu\nu}=\tfrac12\epsilon_{\mu\nu\rho\sigma} F_{\rho\sigma}.
$$
The orientation sets the sign of the integer Q. In [Wilson's lattice regularization](https://doi.org/10.1103/PhysRevD.10.2445) the variables are parallel transports $U_e\in SU(3)$ along edges. The ordered product $U_p$ around a square measures its curvature. In the [usual normalization](https://arxiv.org/pdf/hep-lat/0509075#page=5) the plaquette weight uses the action $\beta\sum_p(1-\operatorname{Re}\operatorname{tr}U_p/3)$ with $\beta=6/g_0^2$. Expanding a smooth plaquette to second order in its area gives the normalization above.

The angle $\theta$ weights a sector by $e^{i\theta Q}$. Two derivatives of the negative log partition function per unit volume at zero give the [topological susceptibility](https://arxiv.org/pdf/hep-th/0204125#page=3). It measures the curvature of the vacuum energy. If a canonically normalized axion field $a$ enters only through $\theta+a/f_a$, the [curvature of the axion potential](https://pdg.lbl.gov/2024/reviews/rpp2024-rev-axions.pdf#page=2) at a regular CP-preserving minimum is $\chi/f_a^2$. The physical QCD axion involves the susceptibility with dynamical quarks. Applying a pure-gauge bound to a theory in which all coloured matter is heavy requires matching both the charge and the gauge law after decoupling that matter. A bound on $\chi$ by itself gives no decay rate for gauge-invariant correlations at long Euclidean times.

### The additional step

The smooth formula for Q does not specify a charge on the rough fields sampled by the Wilson integral. We choose a particular local modification of the links **inside the charge measurement** and take the integer index of the resulting overlap operator. The integration weight stays Wilson. The modification can be discontinuous. Agreement with the smooth classical formula cannot ensure agreement of integrated fluctuations, since coincident insertions contribute. To control this chosen measurement through refinement we assume the multiscale estimates in §2. Establishing agreement with a conventional continuum charge would require a separate comparison, for example a proof that the variance of their difference per physical volume tends to zero on the same sequence.

### The question and bound

Can these fluctuations stay bounded below in physical units as the lattice is refined and the volume is enlarged? Write $Q_N$ for the index just described, defined precisely in §3 on the ordinary periodic Wilson ensemble. Let
$$
 \chi_{N,R}=-\frac1{V_{\rm phys}}\left.
       \frac{d^2}{d\theta^2}\log\mathbb E_{N,R} e^{i\theta Q_N}
                         \right|_{\theta=0}
             =\frac{\operatorname{Var}_{N,R}Q_N}{V_{\rm phys}},
 \qquad V_{\rm phys}=a_N^4|\Lambda_N|.
$$
Here $|\Lambda_i|$ counts vertices at level $i$ and $a_i$ is the corresponding mesh. $R$ denotes the physical period on the returning tori. We use the angle derivatives of finite integrals throughout.

**Result under the Wilson construction estimates in §2.** For the specified charge, on the common strengthened sequence described below, there is a constant $c_*>0$ such that
$$
 \boxed{\quad \liminf_{R\to\infty}\liminf_{N\to\infty}
                        \chi_{N,R}\ \ge c_* .\quad}                \tag{1}
$$
The estimate actually holds before either limit on the admitted fine and volume tails. The constant obtained here is very small. We give no estimate of its phenomenological size. We also obtain an extensive lower bound on the log moment generating function at a fixed imaginary angle, (14). In §10 we use these distinctions to state exactly what a weak matching error would have to satisfy in the microscopic problem.

The main difficulty is preserving the coefficient of an integrated orientation-odd insertion through all the ultraviolet steps. A small multiplicative error at each step need not be summable. We replace this product by an exact change of the representative of the total insertion. Its local discrepancy, after subtracting a boundary term, requires a failure of a specified small-field test. We then compare two smooth fillings at one fixed physical resolution. The comparison measures a conditional **mean of the fine index**. Drawing a different last blocking noise at a fixed fine field cannot itself change that index.

The conclusion leaves open finiteness of the limiting susceptibility, interchange of the derivatives with the limits, universality under changing the index prescription, and matching a particular microscopic matter sector. In particular (1) is compatible with ultraviolet contact contributions. The exponential decay estimate for the physical Yang–Mills gap remains a different problem.

### Prior results and scope

[Lüscher's geometric charge](https://doi.org/10.1007/BF02029132) uses the bundle of a sufficiently smooth lattice field. [Hernández, Jansen and Lüscher, §§2.2–2.3](https://arxiv.org/abs/hep-lat/9808010) give locality of the overlap under a kernel gap and a small-plaquette condition giving such a gap. [Adams, (17)–(18), (22)](https://arxiv.org/abs/hep-lat/0009026) identifies the classical continuum coefficient on fixed smooth backgrounds. We use these facts separately. We need no equality of two charges on arbitrary admissible fields.

[Del Debbio, Giusti and Pica](https://arxiv.org/abs/hep-th/0407052), [Cè et al.](https://arxiv.org/abs/1506.06052) and [Dürr and Fuwa](https://arxiv.org/abs/2501.08217v2) give numerical continuum evidence for positive susceptibility in related prescriptions. The treatment of the contact term by [density chains](https://arxiv.org/abs/hep-th/0404034) and [gradient flow](https://arxiv.org/abs/2109.07965) is important for comparing definitions. We do not assume those comparisons extend to a discontinuous local repair. [Creutz's obstruction](https://arxiv.org/abs/hep-lat/0409017) concerns enforcing an admissibility constraint in the gauge weight. Here reflection positivity is used only in the original Wilson measure.

## 2. Analytic inputs and the order of choices

We make the dependence on the construction explicit. Section, page and equation references prefixed by W are to the [15 November manuscript on the continuum theory, revision 6ca21d9](https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf). We use the real pure-gauge estimates in that work. The auxiliary overlap matrix below does not change the trajectory. Use the original returning coupling, with action
$$
 \beta_N\sum_\square(1-\operatorname{Re}\operatorname{tr}U_\square/3).
$$
We take as inputs the following simultaneous estimates and constructions. These conditions matter for (1). The argument is not an independent proof of the underlying continuum construction.

**Input 1.** Use the actual positive block channels and the unmarked representations of W §§7, 10–12, 16, 19. Write $L_i=a_{i-1}/a_i$ for the odd block lengths, $s_i=\log(1/a_i)$ and
$$
 B_i=\bar\beta+\frac{33}{4\pi^2}s_i,\qquad
 t_i=\varpi_i/\sqrt{B_i},\quad
 \varpi_i=\exp[(\log\log B_i)^2],\quad
 w_i=\exp[-\varpi_i^{1/5}].
$$
Use the permitted slow changes in these control quantities. We use $B_i-B_{i-1}\ge c\log 3$, actual real inverse couplings between fixed positive multiples of $B_i$, $t_i/t_{i-1}\to1$ and cover radii $r_i=O((\log B_i)^2)$ with $r_i/\log B_i\to\infty$. The last channel has independent positive link noises given its predictors and frames. Its single-link density relative to Haar is bounded below by $\exp[-B_{i}^{1+o(1)}]$ on the $i$th output. This follows by bounding the compact chord cost of the kernel of W §7.1. The input field may have any law.

**Input 2.** Use the one-insertion calculus of W §§21–22, including (21.8)–(21.13), Lemmas 21.4 and 22.2–3 and their proof estimates. An insertion, also called a mark, is the coefficient of one formal variable whose square is zero. Its representation is linear with the vacuum list unchanged. Use horizon four with finite derivative order $k\ge6$, polynomial position weight $P\ge4$ and the required larger smooth-stage reserves, including $J\ge7$. Only five ordinary derivatives are needed at final evaluation. Work with a fixed, sufficiently large support exponent $A$ throughout. A support $X$ is charged the size $d_r(X)$ of a connected cover by balls at the level radius $r$. The relevant lists consist of a finite curvature jet, smooth remainders on the good fields and further terms carried by the exceptional regions. We give the specific norm uses in §§4–8.

**Input 3.** The ordinary transition for the zero-jet remainder $R_i$ contributes a scalar $d_i$ and a remainder $F_i$ with
$$
 |d_i|\le\epsilon_i\|R_i\|,\qquad
 \|F_i\|\le q_{4,i}\|R_i\|,\qquad q_{4,i}\le L_i^{-2/5}.       \tag{2}
$$
These are applications of W (21.10) after averaging over the $L_i^4$ children of a parent. The factor $L_i^4$ is already in the transmission at weight four. This is precisely the sum of input densities needed for an integrated charge. The signed permutation group acts on the entire list, including the choice of child. Only the orbit average is taken to be covariant about a parent. In the orientation-odd sector all indices $0,1,2,3$ must occur. A single colour index has no invariant linear form. The only possible jet through weight four is therefore the colour trace of two curvatures contracted with the alternating tensor. There is no constant coordinate. Its convention here is
$$
              q_0\,d^4x=-\frac{\operatorname{tr}(F\wedge F)}{8\pi^2}
$$
with skew-Hermitian curvature and a choice of overall orientation. The threshold coordinate of a unit classical coefficient is $t_i^2$ since the jet has two curvature factors.

**Input 4.** Use the schedule with the fixed additional reserves of W §§16.1, 21.3, 22.1 and (52.2). Choose $A$ before the step delays, leaving enough room for the hit sums, indicator changes and the convergent expansion of §8. The projected and unprojected support estimates through a step use the pre-block reserves of W (21.11). A finite cost in an intermediate manipulation cannot be subtracted from the output exponent at each successive step. Use a single admissible source norm throughout, as on W p.246. Require $\sup_{i>m}\epsilon_i\to0$ and $(q_{4,i}+K\epsilon_i)(t_i/t_{i-1})^2\le\rho<1$ on a sufficiently high tail, for the fixed stencil constant $K$ of §4. Use the strengthened delays for all fixed-stage costs below, in particular the reciprocal of the direct clipped coefficient, the seed exponent, $L_i$ and the finite derivative costs. They may be bounded by $\varpi_i^{o(1)}$ on this tail. One first selects the fixed finite requirements at a stage and then the coupling delays. No estimates with an unbounded derivative order at a fixed stage are required.

**Input 5.** Use the replication and terminal estimates of W (23.9)–(23.10), p.340 and pp.612–613 at the original pure-gauge measure, with the grid and support margins retained. The [local repair comparison, §§1–2](https://github.com/arivero/ym-gap/blob/79e074d6229e77023e4ef422a965c6846eb5ea55/notes/patch-repair.md), [replication estimates](https://github.com/arivero/ym-gap/blob/79e074d6229e77023e4ef422a965c6846eb5ea55/notes/coarse-flags.md) and [two-copy cancellation, §§2–6](https://github.com/arivero/ym-gap/blob/79e074d6229e77023e4ef422a965c6846eb5ea55/notes/conditional-screening.md) specify the other inputs. Section 8 gives the extension needed for an extensive insertion. An estimate for just one bounded test does not justify summing an error over the whole torus.

We fix one large stopping index $m$ **before** sending $N$ to infinity. In §§7–9 drop the subscript $m$ on control parameters. Require the number of cells of side $a_{m-1}$ in each direction to be even, and each side in level-m units to exceed a sufficiently large multiple of $B^{45}$. These are restrictions on the admitted sequence. No reflection property of an effective coarse density is assumed.

## 3. The fine integer charge

The following choice is part of the observable. The theorem concerns a locally repaired field, not the sign matrix applied to every original link field. We give both the repair requirements and how to realize them.

### Repair and the issue of covariance

Use the finite-cell construction preceding W (118.3), pp.943–947, with $SU(3)$ in place of $SU(5)$. Fix a sufficiently small admissibility cap on the plaquette operator norm, for instance strictly below $1/30$ in the one-link estimate. Choose the numerical cell size sufficiently large once. The construction retains links in already weak neighborhoods. At a failed cell fit the already processed boundary with the passing net of W p.944. Keep every previously assigned bond, and on each new bond use the pure gauge $g(z)^{-1}g(z+\hat\mu)$ of the chosen vertex frames. This is the fine five-pass rule. The logarithmic cochain extension used to fill a much larger region in §7 serves a separate purpose. We use its bounded-aspect version, including the following properties of the five passes.

* The output plaquettes meet the fixed cap. The extension of continuous frame data uses connectedness and vanishing $\pi_1,\pi_2$, valid also for $SU(3)$ by the fibration over the five-sphere with fibre $SU(2)$. No continuous filling of a nonzero-degree map on a three-sphere is required. In the four-cell the fit is on its boundary.
* The value of each output link uses a neighborhood of fixed radius in the fine lattice and a fixed finite set of auxiliary choices there. Each bond belongs to its least-dimensional cell in the scheme, and dependencies run through earlier passes. All output links used by a given evaluation are unchanged when a fixed enlargement is uniformly weak. These are the local readout properties in W Lemma 118.2. If random instructions are used it is the fixed-instruction construction of W (118.4) that is needed. A procedure which first orders a whole connected defect is not automatically local in this sense.

For definiteness choose a deterministic version. Fix a grid through the origin with side $C_0$ in lattice units on compatible periods. On an admitted isotropic torus take the same subdivision of the half-period on every axis, with equal or adjacent lengths between $C_0$ and $2C_0$, then reflect about the origin. To resolve a failed fit locally, use a cubical neighborhood of the cell with a fixed extra margin in the **original** field. Compare the ordered lists of real elementary plaquette traces for all signed frames of this cell, and choose the lexicographically least list. Distinct signed frames permute at least two distinct plaquettes. Their real traces differ almost surely by analyticity and the presence of an unshared edge. This gives an equivariant ordering on a full-measure set.

In that frame trivialize a spanning tree and take two loop holonomies based at the root, with their own separate last edges and paths avoiding the other last edge. They have jointly absolutely continuous distribution by varying those two links. Diagonalize the first with an ordered simple spectrum, then fix phases using the 12 and 23 entries of the second, making them real and positive. The residual common center has no effect on a link. Use this gauge on the current boundary data for the net fit and undo it on the new links. The original data used for gauge fixing are never themselves modified. A finite union of Haar-null failures has zero probability at every finite Wilson cutoff. Choose any passing Borel repair on those inputs. The construction suffices with gauge covariance and reflection covariance almost everywhere. If charge conjugation is wanted as well, choose the sign of the imaginary trace of a prescribed oriented plaquette after ordering the frame, conjugate the original data to a fixed half-plane before the gauge fixing, and undo the operation at the end of the fit. Use the same bit on the current boundary before fitting. Parity alone suffices below.

This qualification is essential. A continuous map on the connected link space into a uniformly gapped kernel domain would give constant index. There is also an obstruction to an everywhere gauge-covariant bounded-range prescription. On center-valued inputs global conjugation fixes every input link, hence would force every output link to be central. Admissibility below $\sqrt3$ then forces all output plaquettes to be identity. Put opposite center fluxes on two distant plaquettes of a two-torus using a dual string, and repeat the field in both transverse directions. Take a contractible rectangle enclosing one core with boundary far outside the repair radius from both. Each boundary neighborhood is locally pure gauge. Its local center gauge can be extended as a site assignment on the entire lattice. Covariance and locality would make each boundary output equal to the input link times the output on the trivial field. The latter is flat, giving the original nonidentity rectangular holonomy on a flat output. This contradiction concerns precisely a set on which we need no pointwise covariance.

### One-link overlap normalization

Write $U^*$ for the repaired links. With Wilson parameter one, unit lattice spacing in the Dirac matrix and Wilson mass parameter one, put
$$
 \begin{aligned}
 H_W&=\gamma_*(D_W(U^*)-1),& P_W&=\frac{1+\operatorname{sign} H_W}{2},\\
 D&=\frac{1+\gamma_*\operatorname{sign} H_W}{2},&
 Q_N&=\operatorname{Tr}\left(P_W-\frac{1+\gamma_*}{2}\right).
 \end{aligned}
$$
Here $D_W$ is the massless Wilson operator with one-link hops in the fundamental representation for one Dirac species. The usual commutator bound W §116 or [Hernández et al., (2.15)–(2.16)](https://arxiv.org/abs/hep-lat/9808010) gives a uniform gap for $H_W$. The trace difference is integer, has magnitude at most $12|\Lambda_N|$ and reverses sign under reflection by the spin lift. The normalized Ginsparg–Wilson relation is $\{\gamma_*,D\}=2D\gamma_*D$ and $\operatorname{Tr}\gamma_*(1-D)=-Q_N$. For the exact change of chiral variables see [Lüscher, §4](https://arxiv.org/abs/hep-lat/9802011). We choose the overall charge orientation using the unit classical symbol $q_0$.

Here is a normalization check independent of importing the matter spacing in W §139. Let $\tau$ denote integration on the momentum torus divided by $(2\pi)^4$, and $\mathcal T$ the same functional with spin trace. At zero field the positive projection is $p=(1+\Gamma\cdot n)/2$ for the five Clifford generators and the unit Wilson symbol $n$. The degree has absolute value one, as seen from the one preimage with positive physical mass sign at zero momentum. The corresponding determinant $J$ therefore satisfies $|\tau J|=1/(6\pi^2)$.

In a uniform Abelian field, strip straight transport from the kernels. The first flux derivative of a symbol product in plane $ab$ contributes $c(A_a\star B_b-A_b\star B_a)$ with $c=\pm i/2$ common to the planes, from the triangle of the two displacement vectors. Subscripts denote momentum derivatives. The functional $\mathcal T$ is cyclic and $\mathcal T(A\star B)=\mathcal T(AB)$ since opposite displacements give zero area. Differentiating $p\star p=p$ gives the diagonal blocks of the flux derivative of p as those of $c(1-2p)\star[p_a,p_b]_\star$. Momentum derivatives of p are off diagonal. Thus $\partial_{01}\mathcal T(p)=-2c\mathcal T(p\star[p_0,p_1]_\star)$. Differentiate in flux 23 at zero. The three terms varying p agree by integration by parts and cyclicity. Explicit product variations contain spin traces of three positive-order derivatives of the free projection and vanish by the Clifford trace. Since $[p_0,p_1]$ is diagonal in p, we obtain
$$
 \partial_{23}\partial_{01}\mathcal T(p)\big|_0
    =-6c^2\mathcal T\big((1-2p)[p_2,p_3][p_0,p_1]\big)
    =\pm \tfrac32\tau J.
$$
The last equality uses the five-gamma trace of magnitude four and the factors in the four differentiated projectors. For equal flux u in the two planes and colour generator $H_c=\operatorname{diag}(1,-1,0)$, the coefficient of $u^2$ has magnitude $\operatorname{tr}H_c^2/(4\pi^2)$. Each single-plane square is forbidden by the unused reflection. This is the one-link normalization. A two-link hop encloses four gauge plaquettes per matter plaquette and changes a quadratic flux coefficient by sixteen. The absolutely summable kernel expansion in §4 permits these two flux differentiations. The same coefficient follows from the smooth-background theorem of Adams.

Write $Q_{\rm av}$ for the average of $Q_N$ over fine translations of the grid. It is the sum of a translation-covariant density obtained by translating the marked site back before averaging the local rule. This uses no information about the rest of the configuration. Reflection gives mean zero. Translation invariance and Jensen imply
$$
     \operatorname{Var}Q_N\ge\operatorname{Var}Q_{\rm av},\qquad
                         \mathbb E|Q_N|\ge\mathbb E|Q_{\rm av}| .
$$
We use $Q_{\rm av}$ in a single insertion only. The charge in the characteristic function remains the integer $Q_N$.

## 4. A geometric representative and a summable fine insertion

### A representative available at every level

Use site coordinates in mesh units on the current torus. Choose real nonnegative squared-partition weights $\phi_v(x)$ on the vertex stars. In one dimension the two weights on the unit interval are $\cos h(z),\sin h(z)$, where h increases smoothly from zero to $\pi/2$, is flat to all orders at both ends and satisfies $h(1-z)=\pi/2-h(z)$. Use tensor products, so $\sum_v\phi_v^2=1$.

In each unit cube let $U_{uv}$ be the average transport from corner v to corner u over all 24 permutations of coordinate steps, omitting steps of zero length. These matrices need not be unitary. They obey $U_{vu}=U_{uv}^\dagger$ and agree on common faces. On the fixed direct sum of vertex colour spaces form
$$
     A_{uv}(x)=\phi_u(x)\phi_v(x)U_{uv},\qquad
                   P(x)=\mathbf1_{(1/2,\infty)}(A(x)).
$$
If the finitely many plaquette chords in the cube are at most a small fixed $\eta$, compare to a common trivialization by paths from one corner. A bounded number of plaquette interchanges puts A within $O(\eta)$ of an orthogonal projection of rank three. The spectral cut has uniform clearance. Flat endpoint weights and the common face rule give smoothness through faces. Gauge changes act on the ambient space by a unitary independent of x.

Use the connection induced by orthogonal projection and its degree-four character
$$
                  \omega(U)=-\frac{\operatorname{tr}P(dP)^4}{8\pi^2},
$$
where products are exterior. Integrate over each cube and assign one sixteenth of the integral to each corner. On a rough cube multiply its integral by a smooth cutoff of its plaquette chords squared, one below $\eta/2$ and vanishing before $\eta$, and extend by zero. The resulting bounded smooth stencil $g(U;x)$ transforms by the orientation character. Write $G_i=\sum_x g(U_i;x)$. We allow $G_i$ to be noninteger.

Its degree-four radial jet is exactly $q_0$. To see this, on a smooth bundle send the fibre at x isometrically into the direct sum by parallel transport to the corners with the same weights. The corresponding projection differs from A by $O(\text{mesh}^2)$ by the short-triangle holonomy estimate. Thus the range of P is isomorphic to the continuum bundle by orthogonal projection. The integrated character agrees since interpolating connections changes the form by an exact differential. Apply this to a smooth embedded $SU(2)$ bundle with unit charge. The local Taylor expansion on its finite atlas yields the integral of the only possible symbol $q_0$ times its coefficient, up to $O(\text{mesh})$. This fixes the coefficient. The auxiliary construction does not assert equality with the overlap index on a general admissible field.

### Initializing a mark in a nontrivial vacuum

At each level use the normalized density in the form $p=e^V Z$. Here V includes the ordinary exponential terms and $Z$ is a sum over disjoint labels that must cover the exceptional sites. A **true flag** is a site incident to a plaquette above the threshold in W (7.3). Include the entire final one-plaquette neighborhood in testing it. These are the lists of W (7.4). The labels have supports with prescribed final read margins, and their absolute sums over supports meeting one site, weighted by $\exp(A d_r)$, are at most $w_i$. A forced insertion has the additional divisor $\sqrt{w_i}$ in its norm. On the good set of a support the smooth derivatives are weighted by the powers of $t_i$ and the position weights of W (21.9). We keep the original predicates and exclusions throughout.

Let f be the canonical representative of $q_0$ on Y and X a fixed containing box for its supports, the geometric stencil and the anchor. Write $G_X$ for the event that the required good-plaquette tests pass on X, using the masks of the source calculus. The exact decomposition
$$
 g=1_{G_Y} f+1_{G_X}(g-f)+(1-1_{G_X})(g-1_{G_Y}f)
$$
gives the canonical coordinate $t_i^2$ and a jet-null regular term of norm $O(t_i^2)$. In axial gauge inside a fixed good box each link differs from identity by $O(t_i)$. Flat vanishing and the absence of an invariant linear colour form give two powers for the values and one for the first differential. The weighted derivatives supply the remaining powers. The same holds for the canonical representative by W (21.3).

For the last term, multiply by the unnormalized vacuum density. Merge all selected disjoint labels meeting X with the attachment. Where it is nonzero at least one such label covers a true flag in X. Keep internal exclusions, histories, predicates and flag union, and use the union with X as support of a new marked label with no vacuum coefficient. The compatible exterior labels must avoid that union. This is precisely the single-mask operation of W (22.5), also used in [the flag insertion calculation](https://github.com/arivero/ym-gap/blob/79e074d6229e77023e4ef422a965c6846eb5ea55/notes/flag-chains.md). For an attachment bounded by M its forced norm is bounded by
$$
         M e^{A d_r(X)} w_i^{-1/2}\,[\exp(|X|w_i)-1].
$$
Indeed the covers of labels hitting X join its cover, their weighted sum is at most $|X|w_i$, and dropping the remaining constraints gives the unordered exponential series. For fixed X this is $O(\sqrt{w_i})$. We have thereby represented the geometric mark on an arbitrary incoming vacuum as $(t_i^2,H_i)$ with $\|H_i\|\le Kt_i^2$ for a fixed K.

### Admission of the fine overlap density

A bound on the kernel as a function of distance alone would be insufficient. The norm in W §21 requires a sum over connected supports. For the gapped repaired kernel use the inverse square-root series in $T=1-H_W^2/C$ with $C>\sup\|H_W\|^2$. Then $\|T\|\le q<1$. Group a fixed large number of factors at a time in each matrix entry. One group uses a ball of fixed radius and is bounded by $q^{\text{group length}}$ with polynomially many endpoints. For a sufficiently large fixed grouping, the absolute row and column sums are strictly below one even with a small positive exponential weight on the number of sites in the ball. Enlarge the balls for the fixed repair range before choosing that weight. Products concatenate the supports along a connected path. The final shorter group, the prefactor and the inverse square-root coefficients cost fixed bounds. This is the use of W Lemma 116.4.

At a fixed order of differentiation only that many groups lose their individual contraction. Position weights, derivatives of the finite polynomials and the area factors from two flux differentiations cost powers of the path length. The resulting exponential tails persist at reduced rate. On the enlarged good masks the repaired links agree with the original links. Use the unrepaired polynomials as smooth representatives there. There is no differentiation of a discontinuous frame selection. For each closed term first take its Haar average over vertex gauge changes on the complete enlarged support. This gives an invariant representative everywhere, with no increase of the support or supremum. Almost-everywhere covariance and Fubini leave its value unchanged almost everywhere. The good-domain polynomial is already invariant there. Only the linear source is projected in this way. Orientation projection and averaging over grids then have fixed or convex costs.

More explicitly, for length n in grouped units with $n\le r_N$, take the entire containing box of side $O(n)$ in the support. Its cover count is bounded. An axial gauge in that box gives $O(n t_N)$ deviations from flat links. Taylor interpolation stays within the fixed repair plateau after completion by identity on the enlarged box. Polynomial factors in n are harmless. Flat and linear vanishing again give the factor $t_N^2$. For $n>r_N$ a connected enlarged path has $d_{r_N}(X)\le C(1+n/r_N)$ by traversal and $|X|\le C r_N^4 d_{r_N}(X)$. At fixed A the extra support factor is absorbed by the exponential tail. In the bound for complementary masks use $\exp(u)-1\le u\exp(u)$ before the forced divisor. This also absorbs the volume of X. The lost small-field powers on the long regular terms are paid by $r_N$ growing faster than $\log B_N$. Wrapping terms use the constant-jet convention of W §21.1 and orientation removes that constant. The remaining jets approach the infinite-lattice ones uniformly by the same tail bound. Thus the fine charge starts with scalar $(1+o_N(1))t_N^2$ and remainder $O(t_N^2)$ in the required list norm.

## 5. A local error requiring a nondefault plaquette or noise

We next compare the **sums** $G_i$ and $G_{i-1}$ at one exact step. A Taylor comparison of two pointwise representatives would not suffice. The following construction is the extra ingredient for the fixed stopping index.

### Transgression on a block

Use the block tree gauge of W p.38, with each root fixed. Denote the fine and coarse fields by U and V in this subsection. Form the copied field $\bar V$ on the fine lattice by putting identity inside every centered block and the corresponding V on its crossing links. In a weak neighborhood the block $B_y$ obeys
$$
                         \sum_{x\in B_y}g(\bar V;x)=g(V;y).      \tag{3}
$$
In a fine cube the map to coarse corners collapses the internal coordinates. Forgetting the collapsed steps in a uniform permutation leaves the active order uniform. In the notation of §4 the fine matrix is $W A_{\rm face} W^\dagger$ for an isometric inclusion with real unit tensor factors in the collapsed directions. Its columns have disjoint vertex blocks and $W^\dagger dW=0$. The induced connection is the pullback of the face connection. The four-form vanishes if even one coordinate collapses. A cube crossing all four directions is a copy of the full coarse cube, with each corner assigned to the corresponding block. This proves (3).

Join $\bar V$ to the tree-fixed U by short link geodesics whenever the relative chords are small. If the V plaquettes are also small, all interpolated plaquettes lie on the weak plateau by the chord inequality. Extend the projection connection to a cube times the path parameter. Its Chern character is closed. Orient the cylinder by the path parameter first. Stokes expresses the final minus initial integral as the sum of the signed lateral integrals over its faces. Each of these depends only on that face and its interpolated links, and the two incident cubes see opposite signs.

Extend each lateral integral independently by a smooth guard on its face data, with support inside the common logarithm and projection charts. Use the same guarded term on both cubes, even for rough inputs. Give each corner its share of each cube's signed sum. Denote the result summed over the block by $T_y$. Then $\sum_y T_y=0$ identically and
$$
           J_y(U,V)=\sum_{x\in B_y}g(U;x)-g(V;y)-T_y(U,V)
$$
vanishes on the strict weak patch. On every configuration $\sum_y J_y=G_i-G_{i-1}$. Common block-root gauges act on the tree-fixed links and the copied field simultaneously, so the trace construction has the required invariance. To ensure covariance average over the full signed orbit of tree choices, using a common tree convention on adjacent cubes before averaging. A change of internal tree on the weak patch costs a fixed power of the block length by telescoping the paths.

### Marking before the expansion

We claim that the integrated single insertion $E_y$ of $J_y$ has, at output level $i-1$, coordinates
$$
     E_y=(e_i,L'_i),\qquad |e_i|+\|L'_i\|\le B_i^{-4}.           \tag{4}
$$
There is no further engineering factor because the input sum is already present. The sign representation eliminates the unit. This estimate uses the internal bounds for an exceptional component, rather than a claim about all small-probability events. We detail how the joint U,V factor enters the cited construction.

Start in the sector decomposition of W §11, pp.134–135, **before** any of its default factors have been removed or expanded. Make a fixed list at y of the fine plaquettes and actual noise bonds in W (10.5)–(10.6) controlling every V plaquette and tree-relative link needed above. Include all the finite tree, frame and symmetry choices and count a physical bond only once. The list depends on the stage and y, never on a distant field value. On the supports of the default choices W (10.10) gives bounds $2\delta_{\rm fine}t_i$ and $2W_0 t_i$ on the respective chords, in the notation of W. Thus when all listed choices are default the joint discrepancy vanishes with strict derivative slack. Indeed W (10.5)–(10.6) then give a bound $O_{L_i}(t_i)$ on the requisite chords, small after the chosen delay.

Every other sector with a nonzero insertion has at least one listed nondefault. All listed nondefaults belong to a **single** required connected component C of W §11.1. Their mutual distances are fixed-stage distances much smaller than the cover radius after delay, and the prescribed $500r_i$ neighborhoods overlap. With $\lambda^2=0$, make just the change
$$
                     B_C\longmapsto B_C(1+\lambda J_y)            \tag{5}
$$
on the product of factors of that component. Use the original factors for every other component. The coefficient is exactly the inserted integrand also when no listed exceptional choice occurs, since the discrepancy then vanishes. All expansions after (5) preserve the identity. No vanishing assertion is required after an individual default has been expanded.

Using a required component ensures that its support already contains y and all the extra reads. The decision to attach is by positive membership of a listed exceptional choice. It imposes no extra compatibility relation or test of remote absence. In particular W Lemma 11.1 reconstructs disjoint components with exactly the same rules. The fine links read by the extra factor are inside the compulsory plaquette partition region $H_{300}$ with the broad chart protections of $H_{304}$. For a regular output hold them as the actual U in W (12.6), once per physical link. The injective chart, dimension bound and joint Gaussian marginal in that formula are unchanged. The tree coordinates are fixed and frozen Haar values are held too. Thus derivatives hitting $J_y$ are explicit V derivatives of a globally guarded smooth function. Including position weights through order k they cost at most $C_{L_i}(1+r_i+\mathrm{size}(\Gamma))^C$ for the integrated component $\Gamma$. For a forced output only the bounded value is needed. There is no differentiated new indicator.

Here is the size accounting. Give the coefficient of $\lambda$ the extra absolute weight $B_i^4$. With the ordinary vacuum weight the resulting norm is submultiplicative because two marks vanish. By W (11.5), (12.8)–(12.9) the compulsory component with $n_C\ge1$ seeds has suppression
$$
                    \exp[-c_{L_i}\varpi_*^2 n_C],
$$
including differentiated products, where $\varpi_*$ is the lower control value at this step. Its support costs $O(n_C)$ covering balls. Reserve a fixed fraction of this exponential for the additional weight, the fixed-stage polynomial cost of $J_y$ and the enlarged support exponents. A separate fixed fraction still pays the output divisor $1/\sqrt{w_{i-1}}$, whose log is only of order $\varpi_{i-1}^{1/5}$. Polynomials in the integrated size are absorbed by the same spare total exponential as in W (12.9)–(12.13). These are finite requirements before the coupling delays. One may increase the initially reserved power of $B_i$ by a fixed amount if needed to leave the bound one after projection.

In the recursion of W (12.11)–(12.14) root the first sum at the unique marked component. Its support contains y, so there is no position sum over the volume. Repetitions in a logarithm with n entries give the marked-first factor $1/(n-1)!$ as in W p.236. The unmarked branch sums have exactly their vacuum bounds. In later mergers the marked term retains y, and each forced coefficient still has a required seed to pay its divisor. The final projection in W (21.2)–(21.3), (21.21) and the mask corrections of W pp.235–238 are linear at one insertion. They preserve the estimate with the reserved margins. Removing the extra weight proves (4). In particular the calculation never requires a theorem allowing unrestricted joint source dependence in the regular small-field expansion.

## 6. Preserving the coefficient over arbitrarily many levels

Represent the conditional **total** insertion at level i as the sum over its anchors of
$$
                   \lambda_i(t_i^2,H_i)+(0,R_i).
$$
Every equality here is an equality of total marked densities at the same vacuum. We may sum before dividing by its positive marginal. At the top, §4 gives $\lambda_N=1+o_N(1)$ and $\|R_N\|/t_N^2=O(1)$. The geometric component at one step can be written as the fresh one plus the summed $E_y$ of (4), exactly, by the face cancellation. The term $g(V;y)$ comes through the integration with the full output vacuum, with no small probability attached to it.

Apply the ordinary estimate (2) to the zero-jet part only. In common canonical coordinates and with signed lists kept separately for all other terms we have
$$
 \begin{split}
 \lambda_{i-1}-\lambda_i&=(d_i+\lambda_i e_i)/t_{i-1}^2,\\
 R_{i-1}&=F_i+\lambda_i L'_i-(\lambda_{i-1}-\lambda_i)H_{i-1}.
 \end{split}                                                     \tag{6}
$$
This operation uses linearity on the total mark in the next step. It does not identify coefficients of two different list presentations by equality of their integrated values.

Put $u_i=\|R_i\|/t_i^2$ and $h_i=(1+K)B_i^{-4}/t_{i-1}^2$. The margins in §2 give
$$
 \begin{split}
 u_{i-1}&\le \rho u_i+h_i|\lambda_i|,\\
 |\lambda_{i-1}-\lambda_i|&\le2\epsilon_i u_i+h_i|\lambda_i|,
 \qquad
 \sum_{i>m} h_i=O(B_m^{-2}).
 \end{split}
$$
For $M=\max_{m\le j\le N}|\lambda_j|$, sum the first inequality and use it in the second. This gives
$$
 \max_{m\le j\le N}|\lambda_j-\lambda_N|
 \le\frac{2\sup_{i>m}\epsilon_i}{1-\rho}
             \left(u_N+M\sum_{i>m}h_i\right)+M\sum_{i>m}h_i .
$$
Absorb the small multiple of M. Hence $\lambda_m=1+o_m(1)$ and $u_m=O(1)$ uniformly in $N\ge m$ on the fine tail. In particular we may keep m fixed. If one were to multiply independent per-step relative errors of order $\epsilon_i$ on a generic scalar, this conclusion would require summability which we have never presumed.

## 7. Two fillings with different conditional readings

On stopping at m write Y for the field, $B=B_m$, $t=t_m$, $w=w_m$, $r=r_m$. The total response has the form
$$
              q(Y)=\mathbb E[Q_{\rm av}\mid Y]
                   =\sum_x A_x(Y)+Z_1(Y)/Z(Y).                   \tag{7}
$$
Here $A_x$ comprises the regular part with its masks, including the canonical coefficient $\lambda_m t^2$. The second term is the gas with one forced insertion summed over every anchor divided by the unmarked gas. The marked labels in that numerator carry true flags. We compare (7) for two fields differing in a prescribed core. It would be insufficient to exhibit two coarse integer values without testing the conditional mean.

### Choosing many locations under the actual prior

Take the integer ceilings of the following sizes in mesh-m units,
$$
 D=B^2,\qquad W=B^{20},\qquad b=B^{12},\qquad
             \ell=C/\sqrt t=B^{1/4+o(1)} .
$$
Here D denotes a length, distinct from the fine Dirac matrix. Use small cells of sides between $\ell$ and $2\ell$ and large tiles of sides between b and $2b$. Use a sparse grid of centers with spacing comparable to $B^{45}$. Around each center make an active cube of radius close to $8D$. Only the interior links of these cubes will be resampled. Keep boundary-tangent and exterior links passive. We call a small cell marked if some plaquette chord there exceeds $1/\ell^2$. Take C large so this is strictly below the threshold for a true flag.

For any s distinct specified small cells the simultaneous probability of marks is at most
$$
                         \exp[-s\varpi_m^{2-o(1)}].                \tag{8}
$$
The estimate also holds for any fixed positive multiple of the threshold. We recall the argument because the law of the unobserved parts of the torus matters. Pull a one-plaquette indicator at level m with threshold $c_* t$ back to the original Wilson links by integrating the true intermediate noises and tags. The fine cylinder is bounded and gauge invariant. Its physical dependence radius from W p.340 is at most
$$
 C a_m+C\sum_{j>m}(1+J_j)a_{j-1}=O((1+J_m)a_m).
$$
Use $J_{j+1}\le J_j+1$ and $L_j\ge3$. The cylinder fits strictly in a replication cell of side $a_{m-1}$, and the auxiliary choices for distinct replicated cells are independent with the stated margins. Reflected placements have the same estimates. A fully replicated event enforces distinct plaquettes. Each costs at least $c_J\beta_m t^2$ in the direct clipped term of W (7.4). The remaining unmarked absolute bounds and the denominator estimate on W pp.612–613 give the following upper bound on the replication root,
$$
          \exp[-c_J\beta_m t^2+C(1+\log B)L_m^4]
             \le\exp[-\varpi_m^{2-o(1)}].
$$
Here the positive $c_J$ includes the fixed hurdle. The strengthened costs in W (52.2) apply. The chessboard inequality at the original Wilson cutoff gives the product estimate for distinct cells on that replication grid, with identity elsewhere. From the specified small cells take a fixed positive fraction with disjoint plaquette lists by bounded packing. Choose one witness plaquette per selected cell, at cost at most $(C\ell^4)^s$, and keep the most frequent residue of the selected origins modulo $L_m$ in every coordinate. These are distinct centers on one translated replication grid. The factor $L_m^4$ lost in the exponent and the witness choices fit (8) since $L_m=\varpi_m^{o(1)}$ and $\log B\ll\varpi_m^\delta$ for every fixed $\delta>0$. This proof of (8) uses the original Wilson reflection inequality.

At a chosen center i let $G_i$ require two properties of the passive data.

* Every exterior small cell intersecting the W-ball about i is clean at the **stricter** threshold $1/(M_1\ell)^2$, for a large fixed integer $M_1$. This includes the shell adjacent to the active patch.
* Every connected set of $k\ge W/(C_* b)$ large tiles containing the root meets at most k passively marked small cells at the nominal threshold. In making this test ignore all interiors of active cubes.

The first failure probability is $o(1)$ by (8) and a polynomial union bound. There are at most $C_1^k$ connected k-tile sets through a root by traversal of spanning trees. Each meets at most $C k b^4$ small cells. Choosing $k+1$ failures costs at most
$$
 C_1^k(C_2 b^4)^{k+1}\exp[-(k+1)\varpi_m^{2-o(1)}].
$$
The sum tends to zero. Thus $\Pr(G_i)=1-o(1)$ uniformly on the fine and period tails. If the selected active cube is filled cleanly, the same sets then meet at most $2k$ marked cells **for arbitrary values of all other active links**. Indeed a traversal of length $O(kb)$ encounters at most $C k b/B^{45}$ other active patches by their spacing and the root condition. Even counting $O(B^8)$ cells for each adds $o(k)$.

### The two Haar tubes

Near the selected active cube introduce an aligned second grid of side $M_1\ell$, rounding the active radius by $O(M_1\ell)$ so its faces lie on both grids. The strict exterior test supplies the boundary data on this grid. The construction of [patch repair §1](https://github.com/arivero/ym-gap/blob/79e074d6229e77023e4ef422a965c6846eb5ea55/notes/patch-repair.md) gives boundary-gauged links within $O(1/(M_1\ell))$ of identity and Lie curls of order $1/(M_1\ell)^2$. Collar retraction and extension of the log cochains give interior plaquette chords at most $C'/(M_1\ell)^2$ with $C'$ independent of $M_1$. Cells inheriting no boundary values even on subfaces have zero data. Fixedly many face passes leave the core flat. Choose $M_1$ so all completed plaquettes are below $1/(2\ell^2)$.

Use this filling as one choice. In the other place a smooth degree-one $SU(2)$ connection embedded in $SU(3)$ within radius $2D$. In scaled coordinates take $h(|x|)g^{-1}dg$ with h zero near the origin and one near and beyond the unit sphere, and $g:S^3\to SU(2)$ of degree one. The exterior gauge in which the connection is zero is joined at lattice vertices, with any extension of the site transformation inside. No continuous extension of g through the four-ball is used. The Chern integral is one by the boundary degree, fixing the sign of the clutch. All its plaquette chords are $O(D^{-2})$. The common shell and gauge choices may be made measurably by countable dense choices using the strict margins, with a flat core imposed exactly.

In either case take the product Haar neighborhood of radius $B^{-30}$ on each interior link about its assigned value. Each tube has Haar mass at least $\exp[-O(B^8\log B)]$, since there are $O(D^4)$ such links. Use the same small left increments in the two samples so the fields $Y_+,Y_0$ coincide outside the core. All selected cells remain clean. The tube centers and their radii depend only on passive data.

### Regular part of the contrast

In the difference of the regular sums in (7), terms with complete reads missing the core cancel. For cover count $n\ge(\log B)^2$ the remaining absolute cost is at most
$$
        C t^2\sum_{n\ge(\log B)^2}(D+r n)^4e^{-A n}=o(1).
$$
Shorter terms have a unique lift, and all their masks are on in the relevant neighborhoods. The common perturbations in the tubes can be dropped at cost $O(D^4 B^{-30}t)$ by the weighted first derivative bound. In the finite smooth core atlas, use radial gauge about each anchor and evaluate on the holonomies of $u A(z+u\,\cdot)$, $0\le u\le 1/D$. The zero-jet terms have all Taylor coefficients through weight four zero by W (21.1). The fifth derivative costs $t^{-5}$ times their regular norm and a polynomial in the support radii, by the holonomy differential equation and the fixed position weights. The summed error is therefore at most
$$
               C D^4 D^{-5} t^{-5} t^2 B^{o(1)}
                       =B^{-1/2+o(1)} .
$$
The canonical term gives the signed Riemann sum of $q_0$, with error $O(1/D)$. Thus the regular contrast is $\lambda_m+o(1)$.

## 8. Why exceptional regions far away cannot cancel that contrast

Here an absolute bound on the forced contribution over the whole torus would carry the wrong volume factor. We spell out the relative comparison of two copies for a summed insertion. The method is adapted from [conditional screening §§2–6](https://github.com/arivero/ym-gap/blob/79e074d6229e77023e4ef422a965c6846eb5ea55/notes/conditional-screening.md).

**Summing the anchors.** For a forced label $\gamma$ let $X_\gamma$ be its support and $K_\gamma^{(1)}$ its marked coefficient. The norm in W (21.9) and §6 gives
$$
 \sup_o\sum_{\gamma\ {\rm at}\ o}e^{A d_r(X_\gamma)}
                    \|K_\gamma^{(1)}\|_\infty\le C t^2\sqrt w .
$$
For an occurrence reaching a prescribed site and having cover count n, the possible anchors are within distance $C(1+r)n$. Paying one unit of the exponent gives
$$
 \sup_x\sum_{\gamma:x\in X_\gamma} e^{(A-1)d_r(X_\gamma)}
               \|K_\gamma^{(1)}\|_\infty\le C(1+r)^4t^2\sqrt w .
$$
Rescale the single marker by w. Its weighted sum through any site is now at most w, so together with the vacuum labels the budget is at most $2w$. Restoring the marker will cost $w^{-1}$ once.

**Partial restorations.** The two completions have identical sets of marked small cells, all at distance at least $W/2$ from the changed core. Join marked cells meeting even at a vertex. The resulting groups have mutual distance at least $\ell$. Each true flag is assigned by its witnessing plaquette to a marked cell since $1/\ell^2<t$. Two witnesses at the same site meet in the same group, so this assignment of flags to groups is unambiguous. A group C supplies a set $F_C$ of true flags which may be empty. Use the same repairs of the groups in both copies, retaining all links in unmarked cells. Only plaquettes of the group can be affected, and none by two different groups. Write $\mathcal C$ for the group collection, and $Y_j^S$ for the field with exactly the groups in S restored from the original, $j=+,0$. Its flags are precisely the union of the $F_C$ for $C\in S$. The repair gap to the true threshold allows free perturbation on all changed links. The identities of densities at all the finitely many partial restores can thus be taken on full-measure representatives by product Fubini, including under the tube laws. The two copies need not be jointly absolutely continuous.

For $n_C$ the number of small cells of C,
$$
 0<\frac{Z(Y_j^{\mathcal C\setminus S})}{Z(Y_j)}
             \le\exp\left(B^4\sum_{C\in S}n_C\right).           \tag{9}
$$
In fact the actual positive marginal is $p=e^V Z$. For a change on s links its log changes by at most $2\kappa\beta_{m+1}s$ by the last noise kernel, using the coefficient $\kappa$ of that kernel. This holds after averaging over arbitrary predictors as well. The bound on the change of V is $C B^2 s$ by patch repair §2. The base squares expand into pairs of paths with selector radius $O_J(1+\log(1/t))$. The exponential row and path moments bound the sums over all pairs reaching one link with only fixed powers of this radius. The curvature terms in W (7.4) carry their path and indicator. The regular masked terms have the same conversion from anchored norm to sum through a site as above. The extra fixed-stage costs are $B^{o(1)}$. This is a finite difference estimate, with no derivative across a mask. Since $s\le C\ell^4\sum n_C$ and $\ell^4\le B^{1+o(1)}$, (9) follows. No positivity of individual gas coefficients is required.

**Keeping the cancellations.** Attach a commuting square-zero symbol to each true flag of the full field. In a label insert the product of symbols of the flags recorded by that label. Keep the predicate testing equality of its recorded flags with those in its own support, including on partial restorations. Temporarily omit full coverage and retain support exclusions. For a label K, let I be the groups which can affect its complete reads, including the final one-plaquette tests. At the field with S restored the exact expansion is
$$
 K(Y_j^S)=\sum_{A'\subset I\cap S}\Delta_{A'}K,\qquad
 \Delta_{A'}K=\sum_{J\subset A'}(-1)^{|A'|-|J|}K(Y_j^J).
$$
The subset sums include equality. Each term records the groups $A'$ it requires. A term using a flag necessarily requires that flag's group, since the predicate vanishes whenever that group is missing. Total absolute cost increases by at most $3^{|I|}$. The number of groups touched by a covering ball with its final halo is bounded since $r\ll\ell$. The fixed reserve in A pays this cost.

Expand the formal logarithm of the disjoint gas before taking the full-coverage coefficient. A term of this logarithm, called an atom here, is an overlap-connected ordered tuple with coefficient the signed connected graph sum divided by its factorial. Retain the union of its required groups, its symbols and complete reads. Its length q is the sum of cover counts of the occurrences. Take the graph cancellation **before** absolute values on that tuple. At a desired fixed exponent $A_0$ the sum of absolute atom weights through any prescribed site, weighted by $\exp(A_0q)$, is at most $\sqrt w$. To see this, use the spanning-tree bound of W p.159. Rooting at an occurrence reaching the site changes $1/n!$ into $1/(n-1)!$. Given child-tree budget $\sqrt w$, summing the unordered branches at parent X costs at most $\exp(Cr^4 d_r(X)\sqrt w)$, absorbed in one unit of exponent. The initial budget $2w$ gives induction in height with the reserved margins. At finite volume the flag algebra is nilpotent. These bounds justify the countable sums.

Exponentiate in the two copies. Take the coefficient of all flags on each line and the unique marker on the plus line minus the corresponding expression with it on the zero line. Dividing by $Z(Y_+)Z(Y_0)$ and restoring the marker gives the required difference of forced ratios. Join atoms requiring a common group, across either line. There is no longer any support exclusion between atoms. If the component of the marker misses the changed core in its complete reads, exchange that entire component between the lines. The weights on all of its partial restorations agree. Every use of a flag forces the corresponding group, so all uses of the same group on both lines are in that component. Coverage on both lines is preserved. The factorials agree by dividing the numbered positions between the component and the rest, or equivalently using unordered lists with multiplicities. Such terms cancel.

Fix a surviving component, with required group set S and $u=\sum_{C\in S}n_C$. Its complement on each line uses exactly the complementary flags and only activations outside S. Conversely every such complement is allowed. Hence the complement sums to precisely
$$
                    Z(Y_+^{\mathcal C\setminus S})
                    Z(Y_0^{\mathcal C\setminus S}) .
$$
This remains true for required groups with empty flag sets. Equation (9) now costs at most $e^{2B^4u}$. There is no absolute-value sum over the rest of the torus.

**Length of a surviving component.** The component reaches the core and also a distant true flag, since the marker is forced. Its q covering balls with fixed enlargement for final reads and its u required cells form a connected union. Add a path of length $O(D)$ to the selected root. A spanning traversal has length at most $C(\ell(q+u)+D)$. Splitting into segments of length at most b gives a connected set of k large tiles satisfying
$$
             W/(C_* b)\le k\le C(1+\ell(q+u)/b).
$$
The passive test gives $u\le2k$, so $u\le C(1+\ell q/b)$ and $q\ge cW/\ell$. It follows that $2B^4u\le q$ and $\ell^4u\le Cq$. In a smaller tiling of side r to $2r$, the original connected union before adding the root path occupies at most $Cq$ tiles. There are polynomially many root choices intersecting the core and at most $e^{C_1q}$ connected tile sets for each choice. At a fixed set the $A_0$-weighted atom mass available on both lines is at most $C_2qr^4\sqrt w$. Drop the restrictions on products on this component only. The required groups are already specified by the atom labels. The resulting upper bound for the absolute difference of normalized forced terms is
$$
 \operatorname{poly}(B)w^{-1}
 \sum_{q\ge cW/\ell}\exp\{-A_0 q+C_1q+q+C_2qr^4\sqrt w\}=o(1).     \tag{10}
$$
Choose $A_0>C_1+5$ before selecting the high tail. The loss $\log w^{-1}=\varpi_m^{1/5}$ is dominated by $W/\ell=B^{20-1/4+o(1)}$. No factor of the total volume occurs. Together with §7 this gives a conditional contrast at least $1/2$ between the two paired tubes, for almost every exterior in $G_i$, for m sufficiently large.

## 9. Turning one local contrast into a physical-volume bound

A large number of potential tests is useful only if their combined variance can be controlled. We can do this without assuming that the coarse gauge field has short-range correlations.

Let X contain all predictors and frame choices before the final link noises at level m. Denote the passive links by E and the active links of patch i by $I_i$. Conditionally on $(X,E)$ the remaining draws on the different patches are independent. In each patch their density is $\prod_{e\in I_i}k_e(y_e\mid X)$ with respect to product Haar. Let $w_i(y,E)$ be the difference of the two uniform Haar tube densities times $1_{G_i(E)}$. Here the subscript i refers to a patch and $w_i(y,E)$ is distinct from the numerical list bound at a blocking level. Use the signed scores
$$
     D_i=\frac{w_i(Y_{I_i},E)}{\prod_{e\in I_i} k_e(Y_e\mid X)},
       \qquad F_i=\mathbb E[D_i\mid Y] .
$$
Each score has zero conditional mean given $(X,E)$. The different scores are orthogonal before the common projection. A single squared norm costs at most four times the inverse product floor times the inverse tube volume, since one density cancels on integrating. Thus, for any real coefficients $a_i$,
$$
     \left\|\sum_i a_i F_i\right\|_2^2
       \le\left\|\sum_i a_i D_i\right\|_2^2
       \le\exp(B^{9+o(1)})\sum_i a_i^2 .                           \tag{11}
$$
This is where it matters that the tubes and tests use no other active variable. The projected scores themselves need not be orthogonal.

Using (7) and integrating the one active patch first gives
$$
 \begin{split}
 \mathbb E[Q_{\rm av} F_i]
       &=\mathbb E[q(Y)D_i]\\
       &=\mathbb E_{Y_{-I_i}}\int w_i(y,E)\,q(y,Y_{-I_i})\,dy
         \ \ge\ \tfrac12\Pr(G_i).
 \end{split}                                                     \tag{12}
$$
The remaining marginal of the exterior is its actual marginal. No supremum over arbitrarily chosen exteriors replaces it. The unprojected pairing with $Q_{\rm av}$ would vanish if the charge were already determined by X. Projection is essential.

There are at least $c|\Lambda_m|B^{-180}$ available patches. Take all $a_i=1$ and apply Cauchy to the centered charge. Equations (11)–(12), translation averaging and the passive probability give
$$
       \operatorname{Var}Q_N
       \ge c\,|\Lambda_m|B^{-180}\exp[-B^{9+o(1)}].
$$
Now $a_N^4|\Lambda_N|=a_m^4|\Lambda_m|$. For any sufficiently high **fixed** m the right hand side divided by the physical four-volume is bounded below by
$$
                c\,a_m^{-4}B^{-180}\exp[-B^{9+o(1)}]>0 .         \tag{13}
$$
This proves (1). The small-o notation here describes a bound on the choice of m, uniform thereafter in the fine cutoff and the eligible periods. The final limit does not send this lower bound to zero by choosing a new stopping level at every cutoff. A single projected score also has supremum bounded by $\exp(B^{9+o(1)})$. Pairing only that score gives $\mathbb E |Q_N|\ge c_m>0$.

### An extensive bound at an imaginary angle

The same contrast controls more than the variance. To see the extra information, condition on X and the passive links again. On a patch with $G_i$ true its conditional density dominates $\eta$ times the equal mixture of the two uniform tube densities, for some $\eta\ge\exp[-B^{9+o(1)}]$. This follows from the same floor and tube volumes as (11). Use this mixture with probability $\eta$ independently on each eligible patch, and sample the residual density otherwise. On an activated patch draw an independent fair sign to choose one of the uniform tube laws, then draw its increments. This produces the exact joint law.

Hold X, the passive links, the activations and all inactive draws fixed. Define f on the remaining signs by averaging $q(Y)$ over the active tube increments. By the uniform tube contrast used in (12) and the completion property, f increases by at least $a=1/2$ when any active sign changes from minus to plus, for every setting of the other signs. This follows by the paired tube coupling and finite Fubini. In passing to f one takes a conditional expectation of q, so its exponential moment is a lower bound by Jensen. Write $n$ for the number of activated patches. Its mean is at least $c_m V_{\rm phys}$ by the passive estimate. Then $g=f-(a/2)\sum_{j=1}^n \sigma_j$ is increasing in every sign. For any real h, the two exponentials of $h g$ and $h(a/2)\sum_j\sigma_j$ are monotone in the same sense. Their conditional covariance is nonnegative by successively conditioning on the individual signs. Jensen on the first factor gives
$$
      \mathbb E_{\rm signs} e^{h f}
          \ge e^{h\mathbb E_{\rm signs} f}\cosh(ha/2)^n .
$$
Average, use Jensen again, and reverse the two conditional averages from $Q_N$ to $Q_{\rm av}$ to q by convexity. Consequently
$$
  \boxed{\quad
   \frac1{V_{\rm phys}}\log\mathbb E e^{h(Q_N-\mathbb E Q_N)}
           \ \ge\ c_m\log\cosh(h/4)\quad(h\in\mathbb R).\quad}     \tag{14}
$$
This compares positive moment generating functions at a fixed **imaginary** vacuum angle. It also recovers a variance bound by expansion at zero. The same proof cannot be continued as an inequality to real angles. For a real angle the weight is complex.

One can also force a fluctuation of order the square root of the physical volume. For any deterministic $z$ and the sum $S_n$ of the n signs, the increasing function $\operatorname{sgn} S_n$ has zero mean, with zero used at ties. The same covariance argument gives
$$
 \mathbb E_{\rm signs}|f-z|\ge
 \mathbb E_{\rm signs}[(f-z)\operatorname{sgn} S_n]
 \ge \tfrac a2 \mathbb E_{\rm signs}|S_n|\ge\frac{a\sqrt n}{2\sqrt3}.
$$
The last inequality follows by interpolation of the second and fourth moments $n,3n^2-2n$. If $n_0$ is the total number of available locations, $\mathbb E\sqrt n\ge\mathbb E n/\sqrt{n_0}$. Jensen as above gives
$$
                    \mathbb E |Q_N-z|\ge c'_m\sqrt{V_{\rm phys}} .
$$

## 10. What survives in a microscopic angle calculation?

### An exact phase at a specified threshold

For the normalized Dirac operator in §3 put $\widehat\gamma_*=\gamma_*(1-2D)$. A constant axial angle at unit lattice mass has matrix
$$
       D_\theta =D+e^{i\theta\gamma_*}(1-D)
              =e^{i\theta\gamma_*/2} I e^{i\theta\widehat\gamma_*/2}.
$$
Indeed $\gamma_*D=-D\widehat\gamma_*$ and $\gamma_*(1-D)=(1-D)\widehat\gamma_*$. Its determinant is exactly $e^{-i\theta Q_N}$. The modulus at zero angle is one separately on each gauge configuration. This displays a chiral threshold for which the coefficient in (1) is the derivative of the actual finite-volume potential. It does not show that decoupling a prescribed set of physical quark masses produces precisely this threshold.

### How small must the remaining interaction be?

Here is a quantitative application to a constant anomalous phase. Use a high energy scale $t_{\rm H}$, write $S=8\pi^2/g_3^2(t_{\rm H})$ and suppose all the intervening coloured thresholds have logarithmic mass ratios $o(S)$. Let pure gauge running below them have leading coefficient eleven. Choose a weak intermediate scale $\mu=t_{\rm H}e^{-\nu S}$ with $\nu=(1-\sigma)/11$ and $\sigma=1/25$. Its leading inverse-coupling action is $\sigma S+o(S)$. In units of the pure gauge scale a physical four-volume of size $e^{o(S)}$ then has $e^{4\sigma S/11+o(S)}$ sites at this matching resolution. This step assumes that the choices of cutoff can be made on an admitted Wilson sequence. Let $M=12|\Lambda_N|$, $v=\mathbb E Q_N^2$. The lower bound from one patch gives $v\ge e^{-o(S)}$.

After marginal mass phases are included in the origin of the angle, suppose the **whole** real finite-volume partition ratio can be matched, up to a constant independent of the angle, as
$$
 Z(\theta)=\mathbb E\{e^{i\theta Q_N}(1+\omega_\theta)\},\qquad
 \max_{0\le j\le2}\|\partial_\theta^j\omega_\theta\|_\infty
                    \le e^{-\lambda S+o(S)},\qquad
                         \lambda>4\sigma/11 .
$$
It is sufficient to impose this on $|\theta|\le 1/(2M)$. The reference law is symmetric under $Q_N\mapsto -Q_N$. On that interval the characteristic function is bounded below by $\cos(1/2)$. Differentiating gives
$$
 \begin{aligned}
 |Z'(0)|&\le e^{-\lambda S+o(S)}(1+\sqrt v),\\
 -Z''(\theta)&\ge\cos(1/2)v
        -e^{-\lambda S+o(S)}(1+2\sqrt v+v)\ge v/2 .
 \end{aligned}
$$
Since $M\le e^{4\sigma S/11+o(S)}$, the derivative has both signs at the two ends. There is a unique minimum of $-\log Z$ **on that interval**, displaced from zero by at most
$$
                2e^{-\lambda S+o(S)}(1+\sqrt v)/v
                    \le e^{-\lambda S+o(S)}.
$$
Only weighted bounds on the displayed moments of the errors are actually needed. The use of a moving scale makes it possible to count the accumulation of a local matching error over the entire box. For instance a correction of dimension six with uniformly bounded dimensionless stencil and cutoff coefficient $e^{-2\nu S+o(S)}$ per site would give an exponent $2\nu-4\sigma/11=0.16$ for its sum. A formal expansion at small external momentum alone does not give that bound on rough link fields. An actual ultraviolet model requires an independent matching calculation.

### Why these orders of limits matter

The score argument controls a variance and an absolute first moment. It does not prove a global lower bound on the pressure at a fixed angle. An elementary probabilistic example shows the logical gap. Let $q$ be a sum of n independent fair signs. For $M=n$ define an integer $Q$ by taking $\operatorname{sgn}(q)M$ with conditional probability $|q|/M$, and zero otherwise. Then $\mathbb E[Q\mid\text{signs}]=q$. Flipping one sign changes this conditional mean by two, and $\operatorname{Var} Q\ge n$. Yet $\Pr(Q\ne0)\le n^{-1/2}$ so the characteristic functions tend uniformly to one. The example is a check on the inference from posterior means, with no proposed realization in Wilson theory.

Equation (13) supplies a positive lower bound in the specified order. Establishing equality with the conventional unrepaired charge would require, for example, a comparison of the centered difference with norm $o(\sqrt{V_{\rm phys}})$ on the same sequence. Rarity of a local rough link alone is insufficient. Neither the finite upper bound needed for a limiting susceptibility nor the long-distance decay needed for a physical mass gap follows from positive curvature.
