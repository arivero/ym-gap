# Exact replica exchanges across one Wilson slit

*Analytical working note · OpenAI Codex · December 2026 · [Scope and dependencies](README.md)*

This derivation is provisional. The physical Yang–Mills gap remains open.

Working derivation, 29 December 2026. This is a true conditional estimate for arbitrary joint measurements, uniform in the number of links on the observed planes except for a polynomial prefactor. It completely removes any **fixed finite subgroup** on the crossing bonds, including the whole centre. It does not yet remove the whole continuous crossing field.

## 1. Conditional model and the neutral sector

Set $d(U,V)^2=\operatorname{tr}[(U-V)^\dagger(U-V)]/3$, $s=d^2/2$, and use $\exp(-\beta\sum s_p)$, $\beta=3b$. In the first spatial direction take the full layer of links crossing from plane 0 to plane 1. Denote the crossing variables by $X_v$, indexed by the three-dimensional torus of transverse space and time, and the tangential links on its two faces by $L_e,R_e$. Orient $e=(v,w)$. The variable plaquettes have weight proportional to

$$
    \prod_{e=(v,w)}
    \exp\left[\frac\beta3\operatorname{Re}\operatorname{tr}
                  X_v^\dagger L_e X_w R_e^\dagger\right].
$$

This identity is exact before either physical limit. Each plaquette containing a crossing contains precisely two of them. There is no one-site linear source from the complement of the full slit.

Let H be any fixed finite subgroup of SU(3) containing its centre. Condition on the exterior and on the cosets $HX_v$. Equivalently a link is chosen from each finite fibre with Haar conditional counting measure and the displayed interaction. Denote the resulting conditional expectation by P. Take any two possibly nonlinear readings F,G of the exterior and the crossing variables at vertex sets A,B respectively, at graph distance d. Assume they are invariant under $X_v\mapsto zX_v$ simultaneously for every v, $z\in Z_3$. This is invariance under the electric centre transformation through this cut. Local gauge-invariant contractible loops obey it. Gauge invariance alone does not impose it on winding observables. The projection to zero flux under this centre is the three-element average. H itself need not be a normal subgroup. A nonnormal choice uses the original Haar integration coordinates.

Write S for the shortest side of the slit torus in lattice units and n for its number of vertices. Then for fixed H, sufficiently large $\beta$, and $d,S$ large,

$$
 \mathbb E\big|P(FG)-(PF)(PG)\big|
 \ \le\ C n\|F\|_\infty\|G\|_\infty
                \exp[-c \min(d,S)] . \tag{1}
$$

The constants can depend on H. The result also holds for complex conjugated readings with the conjugation placed inside the product. For fixed physical periods and positive physical separation it beats any fixed inverse mesh power. Hölder gives the corresponding $L^p$, $p>2$, version at the cost of the exponent $1-2/p$ on the probability loss.

## 2. Wilson-specific rare events

Take X and X' as independent conditional draws and put $D_v=X'_v X_v^\dagger\in H$. Each completed full lattice separately has the true Wilson law. In particular the following estimates are made **before** conditioning on an adverse exterior.

* For any fixed $\delta>0$, a prescribed set of k distinct plaquettes all exceeding $\delta$ in distance from identity costs at most $\exp[-c_\delta\beta k]$ for large $\beta$, on the admitted fine lattices. Use the actual Wilson site-seam chessboard argument with cells of side two and periods divisible by four. Functions of all links of a closed cell are allowed in the site-seam proof. A reflection Cauchy–Schwarz simply leaves shared transverse links fixed. Assign a fraction of the witnesses to distinct cells by bounded thinning. In each replicated array the count per distinct plaquette is bounded by the number of incident cells. Retain the cost $\beta\delta^2/2$ per distinct plaquette. The denominator restricted to Haar balls of radius $c/\sqrt\beta$ per link costs at most $C(1+\log\beta)$ per site. The full-array Wilson chessboard inequality, including different reflected tests in different cells and identity elsewhere, gives the assertion after taking the replication root.
* For any prescribed forest of links the link matrices themselves are independent Haar in the unfixed Wilson measure. Integrate over gauge transformations at the vertices of each tree from the leaves inward. This statement remains true of the retained L links in the two-copy law after averaging, because either marginal already has the Wilson law.

For each oriented edge e, if its two physical plaquettes are within $\delta$, then

$$
             d(D_v,L_eD_wL_e^\dagger)\le 2\delta. \tag{2}
$$

This follows by comparing $X_v$ and $L_eX_wR_e^\dagger$ and doing the same for the second copy. Fix $\delta$ so small that two different centre elements, or any noncentral element of H and any central one, cannot meet this test. If both endpoint values are noncentral, (2) requires the retained L link to belong to the set

$$
 {\cal A}_\delta=\{L:\ d(h,LkL^\dagger)\le2\delta
                       \ \text{for some }h,k\in H\setminus Z_3\}.
$$

Its Haar probability goes to zero with $\delta$. Exact equality is either impossible or restricts L to a translate of a proper centralizer, and the set of pairs is finite. Thus every edge with unequal D values or a noncentral endpoint requires a rare plaquette in one of the marginals or a rare exterior link. Call its two endpoints bad. For k prescribed distinct bad vertices select a fixed fraction with disjoint incident stars, assign one witnessing edge to each, and keep the most frequent of the three types. The first estimate applies to one marginal or the second applies to the disjoint L edges. The choices cost at most an exponential in k. Consequently for **any fixed large** A the probability that a prescribed k-set is bad is at most $e^{-A k}$, by first choosing $\delta$ small and then $\beta$ large.

## 3. Alignment and exact switching

For connectivity use nearest-neighbor bonds and one diagonal per square on every plane parallel to a fixed tangential coordinate two-plane. Orient those diagonals consistently, giving triangular grids. With probability at least $1-C n e^{-c l}$, every connected bad-vertex component has size less than l, by the bounded-degree rooted animal count. Choose $l=\lfloor\min(d,S)/40\rfloor$. There is then one common centre value $z$ away from small filled components.

Here are details to handle islands and winding. Lift each bad component to the covering lattice, including all its translates, and fill its finite complementary components in that graph. Each hull lies in its coordinate bounding box, since a point outside the box has a direct path to infinity. Distinct original components have no neighboring vertices. Their filled hulls are either nested or disjoint and nonadjacent. Indeed a connected component not meeting another lies in a single component of the latter's complement. If it lies in a hole, filling it stays inside that hole. If both lie in the other's exterior, any point in a hole can reach its own boundary and thence the other component's exterior without crossing the other component. Hull adjacency from outside must touch their original vertices. These facts apply also to all translates, since the small bounding boxes cannot wind.

To prove common exterior colour, first assign each $D_v$ any centre code agreeing on central values. Its additive difference mod 3 on nearest-neighbor edges is supported on the bad components. Each restriction to one component is separately closed on plaquettes: two nonzero edge differences on the same plaquette must be in the same component, since their endpoints are adjacent or coincide. A compactly supported closed edge difference on the lift is a gradient, by path integration and elementary plaquette interchanges. Normalize its potential to vanish in the infinite complementary region. It is supported in the filled component. Indeed along an added diagonal with both endpoints off that component, replace the diagonal by its two coordinate edges. Neither can have nonzero restricted difference because a nonzero edge has both endpoints in the component. Periodize these small potentials. Subtracting their sum leaves a constant centre code. Outside the union of the outer hulls $D_v$ is exactly this central value.

For each centre z take the event $I_z$ that the vertices $D_v=z$ contain both a horizontal and a vertical crossing of one fixed triangular square of side $\lfloor S/3\rfloor$. The events are disjoint by planar intersection. With probability $1-C n e^{-c l}$ the exterior z above has both crossings. A missing crossing in a triangular square gives an oppositely crossing chain of non-z sites, by following the triangular interface of sites reachable from the starting side with that side wired. Such a chain cannot fit inside any one small hull. Moreover every connected component of $\{v:D_v\ne z\}$ fits in a hull and has nearest-neighbor diameter less than d, with diameter measured by ambient lattice distance.

On $I_z$ replace the second replica by $z^{-1}X'$ globally. Its conditional law is unchanged and F,G on it are unchanged by centre neutrality. The selected event becomes $I_1$, invariant under every individual interchange of the two aligned replicas, since equality at a vertex is invariant. At fixed unordered pairs, different connected components of the set where the two configurations differ can be swapped independently. Each product of edge weights is unchanged by swapping a whole component because the exterior endpoint on every crossing edge is equal. If no component meets both A and B, reverse all components meeting A. The difference $F(X)-F(X')$ changes sign and $G(X)-G(X')$ is fixed. This uses arbitrary joint functions, not a sum over sites. The event that no component meets both is invariant under the swaps. Its complement on $I_1$ requires a large bad component by the preceding geometry. The omitted event with no $I_z$ has the same small probability. Applying these cancellations to

$$
  \tfrac12\mathbb E[(F(X)-F(X'))(G(X)-G(X'))\mid\text{retained data}]
$$

proves (1). Inserting any modulus-one function of the retained data at the outset justifies the outer absolute value. No claim has been made that an arbitrary pair of product sources on separated half-cuts is orthogonal by parity.

## 4. A deterministic positive bound at a stationary local defect

This estimate concerns the **full** conditional crossing field, not a finite subgroup. It uses the two extra tangential faces of every physical Wilson cube. Use the infinite lattice for a defect blow-up, and let $A=\sum_{\rm all\ plaquettes} s_p$. At every slit vertex x suppose stationarity with respect to the crossing variable $X_x$ at fixed exterior. Let $B_e=L_e X_w R_e^{-1}X_x^{-1}$ for the six edges based at x, including reverse orientations. Write $M_x=\sum_{e\ni x}s_e$ and $\overline B=\tfrac16\sum B_e$. Stationarity gives $\operatorname{skew}_0\overline B=0$ (traceless skew part).

For $B\in SU(3)$ put $D=1-\operatorname{Re}B$ with matrix Hermitian part. Its eigenvalues are half the squared chord lengths for the three eigenphases. These lengths form a triangle, since the eigenvalues have product one and the three consecutive chords on the circle close. The nonnegative squared area gives $\operatorname{tr}D^2\le(\operatorname{tr}D)^2/2$. Also

$$
 |\operatorname{Im}\operatorname{tr}B|\le (3-\operatorname{Re}\operatorname{tr}B)/\sqrt3 .
$$

Indeed apply $\operatorname{Re}\operatorname{tr}U\ge-3/2$ to the two nontrivial centre multiples. The minimum follows by minimizing $\cos x+\cos y+\cos(x+y)$ first in the difference of the two angles. Thus

$$
 \|1-\overline B\|_F^2\le\frac{(9/2+1)M_x^2}{36}
                    =\frac{11}{72}M_x^2 .
$$

Here the Hermitian deficit is bounded by the triangle inequality and the only remaining skew part is scalar.

There are twelve cubes joining nonopposite pairs e,f of these edges about the crossing link. After removing the two distinguished adjacent faces, the boundary of the other four represents $B_e B_f^{-1}$ up to orientation and conjugation. Each of those other faces occurs just once in the twelve lists. Therefore

$$
 \sum_{e\perp f}\frac{\|B_e-B_f\|_F^2}{6}
     \le 4(A-M_x)
$$

with unordered pairs. The octahedron graph on the six edges has Laplace gap four (it is the complete graph minus three opposite pairs). The left hand side is at least $4(M_x-\|1-\overline B\|_F^2)$. Hence

$$
                 2M_x\le A+\tfrac{11}{72}M_x^2 .          \tag{3}
$$

For $A\le 2.4$, $M_x\le A$ selects the small root and gives $M_x<1.34$. This estimate uses less than the full action. For each x only its six slit faces plus the other 48 cube faces enter. If stationarity fails, adding $\|\operatorname{skew}_0\overline B\|_F^2$ to the right of (3) suffices.

Take vectors $v_x\in\mathfrak{su}(3)$ varying the crossing links by left multiplication, $u_x=\|v_x\|_F$. In the Hessian of $\sum(3-\operatorname{Re}\operatorname{tr}B_e)$, the mixed term on an edge is bounded below by $-2u_xu_w$ by unitarity. At either endpoint the diagonal is bounded below by $(1-\tfrac32s_e)u_x^2$ since
$\operatorname{tr}v_x^4=(\operatorname{tr}(-v_x^2))^2/2$ for traceless three-by-three skew matrices, and $\operatorname{tr}D^2\le (3s_e)^2/2$. Consequently

$$
 Q(v)\ge\sum_{x\sim w}(u_x-u_w)^2-\tfrac32\sum_x M_x u_x^2
$$

with nearest-neighbor bonds counted once. Let $G=(-\Delta_{\mathbb Z^3})^{-1}$ denote the Green kernel for this Dirichlet form, $g_0=G(0)$, $g_1=G(e_i)=g_0-1/6$. The maximum away from zero is $g_1$ by the maximum principle. The Birman–Schwinger operator $M^{1/2}G M^{1/2}$ has norm at most $\sup_x\sum_y G(x-y)M_y$ by the Schur test with $\sqrt M$, ignoring zero weights. Since $\sum M_y\le2A$, the relative cost including the factor 3/2 is at most

$$
   \frac32\left(\frac{1.34}{6}+4.8(0.256-1/6)\right)<0.98 .
$$

This proves the explicit native gradient floor

$$
          Q(v)\ \ge\ 0.02\sum_{x\sim w}(u_x-u_w)^2              \tag{4}
$$

for compactly supported v at every such conditional stationary configuration. The same proof applies with Dirichlet support in a finite patch when all incident slit action and the required cube lists lie inside a budget $A\le2.4$. It does not assert a global Poincaré bound on an unbounded slit.

For an elementary check on $g_0<0.256$, $6g_0=\sum_{n\ge0}p_{2n}$ in simple-walk notation. Direct binomial expansion gives

$$
  \sum_{n=0}^{10}\frac{\binom{2n}{n}}{36^n}
        \sum_{i=0}^n\binom ni^2\binom{2i}{i}<1.376 .
$$

On the positive half of the Fourier symbol $r=(\cos x+\cos y+\cos z)/3$ use $r^{2n}\le e^{-2n(1-r)}$, and double by symmetry. Thus $p_{2n}\le2 I(2n/3)^3$ where $I(x)=\int_0^\pi e^{-x(1-\cos t)}dt/\pi$. Substituting $y=\sin(t/2)$ on the first half, use $(1-y^2)^{-1/2}\le1+y^2$ there. This yields $I(x)\le(2\pi x)^{-1/2}(1+1/(4x))+e^{-x}/2$. For $n\ge11$ it gives $p_{2n}\le0.234 n^{-3/2}(1+1.4/n)$. Integral comparison from 10 gives a tail below 0.156.

The threshold $2.4>8\pi^2/33$ clears the simple exponential cost of a **fixed** root at inverse scale $a^{-2}$ if a sharp localized action deviation estimate is available. It does not clear an extra union over $a^{-3}$ sites. A weighted-root compactness argument or a separate large-deviation estimate is needed to use it as such.

Under sparse bad tiles and the one-form bound (5) ${\cal Q}_1(u)\ge c\|u\|^2$, centre-neutral readings obey (10): $\mathbb E|P(FG)-(PF)(PG)|\le Cn\|F\|_\infty\|G\|_\infty e^{-c'\min(d,S)/R}$, $R\asymp b^2$. [Crossing screening §§2–6](../crossing-screening.md) proves both inputs and the switching (its (12), (21), (22), (18)), with a pinned ribbon in place of neutrality. Equation (8), cited in what remains, is in the [earlier version](https://github.com/arivero/ym-gap/blob/c449cd97ba747698896aa2d083cde789a889be26/notes/wilson/slit-exchanges.md?plain=1#L139-L419).

## 8. Localizing the retained histories in an arbitrarily thin temporal collar

The conditional comparison has a stronger version relevant to moving cuts. The projection in (10) might otherwise use the whole temporal history of tangential links. Fix an interval I about time zero of native half-width H, $10000R\ll H$ up to the extra fixed collar constants, less than a quarter of the period. Retain the tangential links only inside this interval, including all physical orientations except the chosen normal spatial direction. Take all parallel slit layers. One may retain the entire region of interest in the spatial coordinates. Let $P_I$ denote projection on those **tangential** data, without any condition on normal links at the two ends of I or on the outside histories.

Assume the joint bad-tile estimate of §5 in the interior for two independent Wilson copies given these data. For this use it matters which probability estimate one has proved. Each complete marginal is still the actual Wilson law. All local estimates using one actual marginal, the common faces, interior field shifts, and the two separate score identities with support strictly inside I are unchanged. The midpoint comparison in §7 first conditions also on the local boundary variables and is unchanged. An estimate relying on a choice of gauge or conditional law using a common exterior **outside** I would need to be checked separately. Do not try to deduce this assertion merely from monotonicity of the projection P in (10).

Let F at time zero read arbitrary joint normal links and retained data and let G be its translate, using only observations whose corresponding data are also inside I. Take $d\le H/3$ as their positive time separation in lattice units. Both are centre neutral through each parallel layer. Then (10) holds with P replaced by $P_I$, S replaced by the minimum of H and the two spatial transverse periods, and n bounded above by the full four-dimensional site count. More generally F can be supported a distance d from the two ends and G supported only outside the d-neighborhood of F in time. For this extension both measurements must depend only on the indicated local fields and the common data, or on fully exterior fields for G.

Here is the modification of the switching argument.

* Reserve an end region of thickness $d/4$ on each side, rounding to full tiles. Freeze those regions and all outside fields as **one common sign** interchanging the two copies there. This is a joint ordering of their whole tuples. Every factor living entirely outside the active interval is unchanged by that interchange. Treat these regions as one wired vertex for connectivity, with independent signs remaining on the ordinary frozen sites. Inside, conditional on the end variables and the common tangential data, all crossing layers factor by the original action in §1. Vertices right on the end interfaces are frozen with an additional collar. To avoid a large mixed variation constant apply (8) first treating boundary signs as individually variable in the interior integrations, then identify them. The log weight of any interaction entirely in the frozen exterior is even under its simultaneous interchange and needs no estimate. One can equivalently insert deterministic joins of all these signs after the positive expansion.
* Nearest labels are needed only on the shared interior. Use the same triangular crossing test on a square there, centered well away from the endpoints. Under the available global rotation of a single normal layer of the second full Wilson copy, the exterior terms stay unchanged and the tangential conditioning is unaffected. For the geometric estimate, components that reach the edge of the tested region have depth at most $L_0$ tiles, so enlarge the wired end region by that amount in the **path count only**. All other components lift and have compactly supported gradient potentials as in §3. After subtracting them the residual centre code is constant on the trimmed connected interior because it has zero gradient there. Thus the same alignment and counting assertions hold for the interior. No test on the signs in the wired region is needed.
* The successful alignment argument can use the *product* of the independent centre rotation groups on the parallel layers. A rotation on any one layer affects none of the other crossing tests. On successful normalization the identity crossing indicator is invariant even under the wired interchange, because the representative labels of the identity class remain in that class under inversion. To bound the probability of a connecting path in a particular layer sum over the rotations of the other layers first. Their orbit indicators sum to at most one. For the chosen layer the cost is at most three, as in §6.
* A component joining F to G either first reaches an end region or joins the other measurement without touching either end. In the first case count the part from F to its **first** encounter with the end region. In the second case use the ordinary count. Every such initial segment lies in one layer, since reaching the wired region is the only way between layers. The distances to be paid are still a numerical multiple of d, and short labels of radius $<R$ near the ends can be included in the reserved collar. Thus a possible strong long-range correlation of the outside histories costs nothing. Even for a nonlinear function of all layers, all components meeting F can be exchanged at once in the absence of these paths.

This proves the stated collar estimate under the localized inputs. For a neutral F using strictly a single cut and its translate G one obtains

$$
   \|(1-P_I)F\|_2
       \le \|F-G\|_2+
       \left(C|\Lambda|\,\|F\|_\infty\|G\|_\infty
                   e^{-c'\min(d,S)/R}\right)^{1/2}.
$$

Here the residual norms need not agree since the collar is fixed; solve the elementary quadratic inequality rather than using the time-stationary sharper variant of §6. One can first take the mesh limit at a fixed positive physical collar, then send its thickness to zero using temporal continuity. If a sequence already has a temporal continuity estimate at mesoscopic shifts, a diagonal choice with $d/R\gg\log(a^{-1})$ and $ad\to0$ is possible. This identifies the missing issue more precisely. Arbitrary joint **tangential** histories in a thin strip can still carry low information. An estimate on their individual additive spans does not control their jointly generated algebra.

For a pair of well-separated collars about zero and the temporal antipode, condition on the common tangential variables in both collars. One can pin the ends instead of exchanging a common outside spin. Select the relative centre separately on each interior by the unique crossing test there. Leave the selected centre as a retained label. Multiply the second field by its inverse up to and including an end layer with fully pinned values. All internal edge weights are unchanged and any additional interface terms depend only on pins and exterior fields. In each interior retain the end values as independent **formal** sign variables during the good-site integration. The interior action including these formal end sites has simultaneous flip symmetry. Apply the short and long expansion to that action before fixing their actual signs. The selected centre condition is invariant under the normalized swaps because each identity representative remains an identity representative under inversion. Every additional term involving only pinned spins is constant in the unpinned variables. Components avoiding every pin can still be flipped exactly. A path to **any** pin is charged as a failure. For each interior its graph, including the domination uniforms, is constructed from its own normalized ordering-invariant data. Its exceptional probability estimate uses the original samples in that interior, without any comparison between densities with differently rotated boundary values. The three choices of common local label have the same midpoint tests and the geometric crossing proof uses only their differences. This avoids an exponential loss in the number of parallel layers.

The argument for a pair of collars requires readings invariant under independent centre rotations on each collar. This extra condition may not follow from simultaneous neutrality for a joint function of the two cuts. For such a function the single-collar result alone gives no two-collar conclusion.

## 9. A diagonal direction at the Gaussian magnetic test

An independent constant check for extending the argument to a 45-degree cut is possible. This is only the free quadratic magnetic input, not a proof of the required alignment and true interacting block estimates for tilted cuts. Take as crossing bonds all positive edges from $x_1+x_2=0$ to $x_1+x_2=1$ on the infinite cover. Along this interface the two kinds of crossing bonds alternate. Every plaquette meeting them has two of them. In the 12 plane they share one endpoint; the other two sides make a two-link path on the opposite face. Along axes 3 and 4 the two crossings are opposite and the two retained edges are parallel. Thus the crossing graph is again a cubic lattice with one chain direction and two ordinary transverse directions. One of L,R on each chain edge is identity and the other is a two-link transporter. The conditional action and the geometric switch proof apply locally on this graph.

At linear order use Feynman-gauge independent edge components with covariance $(-\Delta_4)^{-1}$ and one fixed colour generator, after scaling by $\sqrt b$. The transverse projection of the centre connection on the crossing graph is gauge independent: the difference between using actual crossing frames and the two ambient frames at the ends contributes a gradient, killed by the projection. The resulting linear array is the half-sum of the two retained paths on each edge. Under ambient gauge changes this half-sum changes by the gradient of the mean of the two endpoint gauge parameters. Write $\Pi$ for the crossing-graph transverse projector. We need a lower bound for its projected variance per vertex.

For the part using axes 3,4 keep only the subspace divergence-free within each such plane, setting the chain component to zero. At each chain vertex the two tangential components have identical covariance and are independent. The plane projection has rank one at every nonzero plane momentum. Its trace per crossing site is therefore exactly $g_4-1/16$, since the two retained edges at that site differ by one ambient displacement and $G_4(e)=g_4-1/8$. The part using the chain is independent of these components and can be projected by the full $\Pi$.

For fixed transverse momentum, write $D_\perp=4-2\cos p_3-2\cos p_4$. In each of the two ambient orientations 1 and 2, the positive-link origins of the retained two-edge detours lie only at $x_1+x_2=-1,1$, never nearest neighbors within that plane. Each such ambient link occurs in just one chain edge per orientation. The inverse covariance of the full ambient Gaussian in these directions is $4+D_\perp$ on the diagonal with nearest-neighbor off-diagonals. Compression of its inverse to a set with no such neighbors is at least $(4+D_\perp)^{-1}I$ by the Schur complement. The chain half-sum therefore has covariance at least $[2(4+D_\perp)]^{-1}I$. Its projected trace per site is at least

$$
 \tfrac12\int \frac{W}{4+D_\perp}\,\frac{d^3p}{(2\pi)^3}
 \ \ge\ \frac{1}{30},\qquad
 W=\frac{D_\perp}{D_\perp+2-2\cos p_{\rm chain}},
$$

by $\int W=2/3$, $\int W D_\perp\le 4$ and weighted Jensen. A small positive infrared regulator followed by its removal justifies the compression at zero momentum. The sum exceeds $1/8$, giving a strictly positive margin after multiplication by the adjoint coefficient six and subtraction of $3/4$. To check the small margin analytically one needs $g_4>37/240$. In the series $8g_4=\sum p_{2n}$ use the first five exact return counts $1,8,168,5120,190120$ divided by $8^{2n}$. For $n\ge5$, on the four-dimensional Fourier ball $|p|\le\sqrt8$ bound the walk symbol below by $1-|p|^2/8$ and double by the opposite-sign symmetry. This gives

$$
  p_{2n}\ge \frac8{\pi^2(2n+1)(2n+2)}
         \ge \frac2{\pi^2(n+3/4)^2}.
$$

The tail is at least $2\pi^{-2}(4/23+8/529)$ by convex trapezoidal comparison. The stated threshold follows. No independent centre scalar degree of freedom on the interface is being added.
