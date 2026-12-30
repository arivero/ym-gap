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

## 5. Continuous slit with sparse defects

The following argument reduces continuous erasure to local estimates supplied separately. It allows arbitrarily strong interactions and arbitrary phase coexistence *within* defect clusters. Below P conditions just on the exterior, and X,X' are two independent full conditional crossing fields. The action and b are as in §1. All comparisons are within the actual two-copy measure, without pointwise assumptions on every exterior.

### Exact hypotheses at the block level

Use small cubical blocks of side $\ell=\lceil b^{.06}\rceil$ up to a factor two and a coordinate tube radius $r=b^{-1/2+.005}$ in Frobenius Lie norm. Use larger tiles of side between $R=\lceil b^2\rceil$ and $2R$, aligned with the blocks. Any fixed larger power of b works if the exterior tests have larger polynomial read ranges. Periodic tilings can be rounded within these factors at fixed physical periods for small mesh. The uses of the exponents are $b r^2/\ell=o(1)$, $\ell^3 r^2=o(1)$, and $R/\sqrt b\gg\log b$.

At each site take the nearest centre $c_i$ of $X'_i X_i^\dagger$, with ties on sets of measure zero. Where possible write

$$
            X_i=e^{x_i}W_i,\qquad c_i^{-1}X'_i=e^{-x_i}W_i ,
                  \qquad |x_i|<r .
$$

The midpoint is unique on this tube and unchanged by multiplying the second field everywhere by a fixed centre if the nearest label is changed accordingly. On a domain with the same label the two-copy action is independent of that common label.

Call a tile exceptional for one or more of the following reasons, taking a fixed collar when needed.

1. Some site is outside the indicated small tube about **every** centre.
2. There is a nearest-neighbor bond with different nearest labels.
3. On a locally consistent region the tests on the midpoint and the retained links for the following one-form estimate fail. Include all required small blocks, their edge crossings and the checks of their small curvature. In particular cover the interface to any omitted neighboring small block.

The required probability input is that a prescribed k-set of exceptional tiles has probability ≤$e^{-A k}$, with A as large a **fixed numerical** constant as needed on the high tail. It suffices to obtain this separately for each failure type on pairwise separated families, provided the separation is a fixed number of tiles and the exponent before thinning can be made arbitrarily large. Choosing one of finitely many types at each tile and a most frequent color of the bounded-degree proximity graph loses a constant in A. A polynomial choice of a witness block, site or bond per tile costs $O(\log b)$ per tile before that union bound. There is no request for a bound conditional on the complement of the failed set, and no requirement that the entire slit be good. For type 2 in a pair of small tubes at distinct labels, (2) forces a fixed-size physical plaquette in one copy. Otherwise include the endpoint in type 1.

The deterministic one-form input is as follows. On the active small blocks use the *product* of the balls $|x_i|\le r$ with the normalized density from the original pair at fixed W, L,R, including the Jacobian $j(2x_i)$ of the exponential map. Indeed changing $(X_i,X'_i)$ to the relative product and one Haar variable gives precisely this factor, up to a constant. The conditioned small blocks form any union of complete blocks. Any fixed neighboring sites are in the same small tube (with aligned label) and satisfy the stated edge checks. The fixed sites can have either exchange sign. Denote the negative log density in these Euclidean coordinates by V. For one-forms with zero normal component impose

$$
 {\cal Q}_1(u)=\|d^*u\|^2+\|d u\|^2\ \ge\ c\|u\|^2
                                                        \tag{5}
$$

for some fixed $c>0$. Here $d$ is the configuration exterior differential and $d^*$ its weighted adjoint. The integration by parts formula gives the ordinary squared gradient plus the Hessian of V and the nonnegative second fundamental form at each sphere. One can first use smooth forms and product integration by parts on faces (corners have zero surface measure) and then close the form. A gradient-only inequality is insufficient for the spatial multiplication below. A polynomially smaller c is possible if $R\sqrt{c/b}\gg\log b$. Take the off-diagonal Hessian block bound $C_H b$ on nearest-neighbor edges and zero elsewhere. For the Wilson pair $C_H=16$ suffices for small r by unitarity, $\|d\exp_x\|\le1$ for skew x and the trace pairing in the Frobenius norm. Each derivative hits one matrix at each endpoint in each copy. Neither the Jacobian nor boundary curvature has off-site terms.

Only W, L,R and the binary tube membership and centre classes, suitably symmetrized below, can be used to *select* the active blocks. Direct tests on the two individual moving fields inside their balls may be used to prove rarity of failures of the W tests, but must not be imposed as extra constraints on V. Such constraints would invalidate (5).

### Spatial bound from (5)

For arbitrary smooth real observables F,G on separated active sets A,B at native graph distance d, let $U$ solve the weighted Neumann equation $d^*d U=F-\mathbb E F$. The bounded product domain is connected and the finite-dimensional density is smooth and positive. Write $u=dU$, so

$$
            {\cal Q}_1(u,\xi)=\langle dF,\xi\rangle,\qquad
               {\cal Q}_1(u)=\operatorname{Var}F .
$$

For the corner regularity needed here, at fixed finite volume the weak weighted Neumann equation gives an unweighted Neumann Laplacian with right side $F-\mathbb E F-\nabla V\cdot\nabla U\in L^2$. Expand in tensor products of Neumann eigenfunctions of the individual balls and truncate in the graph norm of that Laplacian. For the smooth finite sums the unweighted face identity on the convex product gives $\|\nabla^2 U\|_2^2\le\|\Delta U\|_2^2$, so the truncations converge in $H^2$. Hence their gradients and the site-weighted versions converge in $H^1$ and in form norm. The weighted density and its first derivatives are bounded and its infimum is positive at this fixed volume. These volume-dependent bounds are used only for the core justification; the constants in (6) and (7) are the uniform ones derived below.
Let $\chi_i=e^{\gamma d(i,A)}$, where

$$
       \gamma=\min\{1,\sqrt{c/(100 C_H b)}\}.
$$

Use ambient lattice distance. Since the weights are functions of the site label alone, all derivative and boundary terms commute with them. Only nearest-neighbor Hessian blocks give an error. For any real weights h,

$$
 \left|{\cal Q}_1(hu)-{\cal Q}_1(u,h^2u)\right|
    \le C_H b\sum_{i\sim j}(h_i-h_j)^2
                      \mathbb E (|u_i|\,|u_j|) .                 \tag{6}
$$

For $\chi$, $(\chi_i-\chi_j)^2\le 2\gamma^2\chi_i\chi_j$, and the degree is six. Since $\chi=1$ on A, (5) gives $\|\chi u\|^2\le 2\operatorname{Var}F/c$. For $d>3/\gamma$ use $h_i=(1-\gamma d(i,B))_+$. It has gradient bounded by γ, is one on B, and vanishes on A. The second term of (6) on the left is zero. Every contributing endpoint is within $1+1/\gamma$ of B. Hence

$$
 {\cal Q}_1(hu)\le 6 C_H b\gamma^2 c^{-1}
                       e^{4-2\gamma d}\operatorname{Var}F .
$$

Now $\operatorname{Cov}(F,G)=\langle hu,dG\rangle=\langle d^*(hu),G-\mathbb EG\rangle$. Cauchy also covers shorter distances with a larger constant, giving

$$
    |\operatorname{Cov}(F,G)|\le 32e^{-\gamma d}
                         \sqrt{\operatorname{Var}F\operatorname{Var}G}.
                                                              \tag{7}
$$

The bound extends by density to arbitrary L² functions. It is independent of the number of active sites and holds with the same constants for every boundary sign assignment. Below it is needed only for single-site functions adjoining fixed sites.

### Relative centre normalization and conditioning

Use triangular connectivity of §3 on the *large tile graph*, and enlarge the exceptional list by one tile in every direction to include both endpoints of any transition. Directly bounding the enlarged list at prescribed sets costs only another fixed factor in A. Give each tile the nearest-label colour at one representative site. On nonexceptional tiles all sites have that colour. Two distinct colors on adjacent tiles require an exceptional endpoint. Enlarge the exceptional list once more by one graph step so that both endpoints are exceptional. This enlargement will be understood in A. Include diagonal adjacency for the crossing test but use coordinate edges for the gradient decomposition.

Let $L_0=\lfloor\min(d,S)/(1000R)\rfloor$ where now d is the separation of the two measurement supports in the slit, and assume $L_0\ge10$. Except for probability $C n e^{-c_1 L_0}$, all exceptional components have fewer than $L_0$ tiles by the animal bound. The filled-component and triangular-crossing argument of §3 gives a unique label z with both crossings of a fixed tangential tile square of side one-third of the shortest tile period. All tiles of other colours are contained in the filled exceptional components. As before decompose the integral over the disjoint crossing events and transform the second replica by $z^{-1}$. The event now required is a double crossing of **identity** labels. It is invariant under every independent site interchange because nearest-centre identity membership is invariant under inversion. Discard only the missing-crossing event at this normalization step. The small-component property used to bound its probability need not be imposed as a constraint during integration.

After normalization record for each site only whether it lies in the *identity* tube. This event is invariant under local swaps. For such sites retain their midpoint W but integrate x over its full ball. For sites outside it retain their unordered pair of field values. Declare a tile unavailable if any site in it is outside the identity tube or any necessary midpoint or edge check there fails. A midpoint failure criterion here must be a function of precisely the retained W,L,R and tube membership. In addition freeze one complete tile collar about these unavailable tiles, and freeze the tiles containing A or B with a collar. For each frozen site retain the unordered pair, leaving its swap sign free. The collar guarantees all active-to-frozen edges have two small, identity-aligned endpoints. A fixed thicker collar is permitted. The active domain remains a product since on the open identity tube every value of x has the same selection answers. The triangular crossing event itself is read from the frozen unordered data or from the tube membership. No test of the signs or of the remaining interior ball coordinates has been added.

On a sample with small exceptional components and the required identity crossing, every unavailable or collar-frozen tile away from the observations belongs to a bounded enlargement of a filled exceptional component. To see the claim for an unavailable tile outside the exceptional list, all its sites have one common nonidentity label. The normalized identity crossing fixes the exterior colour to be one. Such a tile must lie in a hole. A failure of the midpoint test on a locally uniform identity tile is already included by type 3. This reasoning will be used *only in estimating the annealed probability of connections*, not to condition the active density. A hole can have large volume relative to its boundary; it is not counted by its volume.

## 6. Switching after integration of the entire good domain

### A positive expansion for the remaining signs

Let $\mathcal S$ be the frozen sites, $\sigma_i=\pm1$ their ordering signs, and $\exp H(\sigma)$ their positive unnormalized weight after integration over the active balls. Its reference law is counting measure. The global exchange of copies gives $H(-\sigma)=H(\sigma)$. In particular no random field breaking this symmetry may be added when freezing the data.

For two frozen sites i,j of native distance $r_0\ge4$, the logarithmic mixed variation is bounded uniformly in every other sign by

$$
     \|\Delta_i\Delta_j H\|_\infty
           \le C_* b^2 \exp(-\gamma r_0).                     \tag{8}
$$

Here $\Delta_i$ is the difference of the two evaluations in coordinate i. Interpolate the incident active-edge log weights linearly between their two choices at each site. This is a convex combination of the endpoint potentials at fixed interior data. To justify (7) throughout this interpolation one can avoid any assertion that a form inequality is preserved by mixing densities. All incident mixed edges have one fixed small endpoint on the aligned collar. Their Hessians in the free coordinate are positive, equal to $2b I+O(br)$ in pair coordinates. In proving (5) one can drop these terms or keep a fixed common lower bound. The only other use of them in the block integration by parts is their bounded first derivative $O(br)$, which also holds for convex combinations. Thus the same deterministic estimates proving (5) must include these interpolations. Alternatively, without any interpolation, the following observation suffices. Change each frozen endpoint continuously between its two values inside the genuine small ball with midpoint fixed. The sign-independent selection of the active set need not be re-run along this path. All active tests, including their edge hypotheses, still hold by the uniform small-neighbor condition of §5. This uses (5) for arbitrary **values** of the small boundary displacements, not only their two signs. This latter version suffices and will be assumed.

Along the two straight displacement paths no edge depends on both parameters, and the mixed derivative of log partition is the covariance of the two single-parameter derivatives of the log integrand. The pieces on frozen-frozen edges are constant in the active fields and drop out. Each remaining derivative is supported among at most six neighboring sites and is bounded by $100 b$ using $r\le1$ and unitarity. The distance between these supports is at least $r_0-2$. Apply (7) and integrate the two parameters over $[0,1]^2$. For example $C_*=10^7$ suffices. No estimate on H or its pure one-coordinate terms is needed.

Order the sites of $\mathcal S$ and telescope H from the all-plus configuration in this order. The increment at i is the difference between setting i to its actual sign and leaving it plus. Restrict its previously set signs first to the empty set and then to those within native distances $r=1,2,\ldots$, taking successive differences in r. Call the resulting terms $\phi_{ir}$. Each uses i and some earlier sites within r. Replace each term by $(\phi_{ir}(\sigma)+\phi_{ir}(-\sigma))/2$, with the simultaneous flip of its full support. The sum still equals H up to a constant and all the individual terms are even. For $r\ge4$ telescoping the changed earlier signs on that shell and using (8) gives

$$
       \|\phi_{ir}\|_\infty
       \le 27(1+r)^3 C_* b^2 e^{-\gamma r}.
$$

This formula is valid for interactions of all orders, not only pair potentials.

At $r<R$ join the support deterministically. For $r\ge R$ write

$$
   e^{\phi_{ir}}=e^{\min\phi_{ir}}
                [1+(e^{\phi_{ir}-\min\phi_{ir}}-1)] .
$$

Both terms are nonnegative and even. Conditional on the signs, select the second independently with probability $1-e^{\min\phi_{ir}-\phi_{ir}}$. This probability is at most

$$
       p_r=\min(1,54 C_* b^2(1+r)^3 e^{-\gamma r}).
$$

Join the support of each selected term. Given this hypergraph, every connected component may be flipped independently, since the sign law is the product of the selected factors and the deterministic short factors against counting measure. In particular no ferromagnetic sign assumption is needed. The selected long supports are dominated by independent pre-drawn marks of probability $p_r$ on **all** labels (i,r) of the native lattice. One can draw these independent uniforms after the entire actual replica sample, so the dominating marks are independent of every geometric defect test used in estimating rare events.

Whenever there is no connection between A and B, reverse all components meeting A. This is legal even if each reading is an arbitrary nonlinear function of all its input sites. The product of replica differences reverses sign. Every measurement site's pair was frozen, so no additional conditioning of an active-ball function is needed. The entire expectation reduces to the probability of a connection, with the original suprema of the readings. Neither the unnormalized partition of the remaining signs nor the large bulk density enters this estimate.

### Counting a connecting path without charging the volume of holes

Here are details of the coarse count, to specify the constants that matter for the rarity hypothesis. Distances in this paragraph use the large tile graph, with nearest-neighbor and the selected diagonal edges. Deterministic short factors of native radius $<R$ join frozen sites at tile distances at most 12. Enlarge the filled components and the A,B tiles by a fixed collar h, for example $h=30$ for the one-tile freezing convention. Increase h once if a wider testing collar is used. Consecutive short factors can be traversed inside the union of those enlarged regions. A filled component of m original exceptional tiles has ambient tile diameter at most $4m$, since it lies in the coordinate bounding box of its original connected lift. Its h-enlargement has diameter at most $4m+2h$. When working with paths one may replace a traversal through this region by a direct jump of that length, regardless of how many interior tiles the region contains.

For each long mark (i,r), allow a whole native ball of radius r as an additional traversable region, thickened by h tiles. Its tile diameter is at most $20(1+h+r/R)$. A connection implies a finite chain of overlapping or neighboring regions of the two types from the A collar to the B collar. Erase loops in the graph of regions, and take only the part between the last A collar and first B collar. Thus each exceptional component and each long mark is used at most once. Before this count discard samples with a component of size $\ge L_0$ at the stated cost. If the total sizes of the selected exceptional components are $m_i$, and the selected long radii $r_j$, then

$$
       \sum_i m_i + \sum_j \lceil r_j/R\rceil
         \ge \frac{\min(d,S)}{C_h R}                        \tag{9}
$$

provided $\min(d,S)/R$ is larger than a fixed constant depending on h. This follows by the triangle inequality and the fact that a tile-graph path of length k spans native distance at most $12R(k+1)$. One may take $C_h=2000(1+h)$.

For explicit enumeration, start at any A tile including its collar, at cost $C_h' n$, and choose an entry and an exit tile of each region. At the previous exit the next entry has at most nine choices in the chosen graph, including staying put. For a region of cost $m\ge1$ put $s_m=50(1+h)(1+m)$. The original exceptional root or the tile of the native long label lies within $s_m$ coordinate steps of the entry. There are at most $(2s_m+1)^3$ choices for this root and the same bound on exit choices. The possible rooted m-animals in a graph of degree eight number at most $8^{2m}$ by traversing a spanning tree. For a fixed collection of distinct disjoint selected animals, their requirement costs at most $e^{-A\sum m_i}$, since all their vertices must be exceptional. No count for every possible state of a hole is made.

For the long mark cost $m=\lceil r/R\rceil$ there are at most $8R^3$ choices of native site in its root tile and R radii to consider, with activation cost bounded by the maximum $p_r$ on these radii. Since $r\ge R$ and $r\ge mR/2$, the factor including these native counts is at most $\exp(-\gamma Rm/4)$ for sufficiently large b. Distinct selected long labels have independent dominating marks. Their occurrence probability is therefore paid in product, independently of the selected exceptional animals. In bounding this sum it is important to use the original two-replica samples for the counts, after alignment on $I_1$, without conditioning on a rare sign assignment. The dominant uniforms are independent even of the signs.

For example choose A to make

$$
    \sum_{m\ge1} 9(2s_m+1)^6\, 8^{2m} e^{-(A-1)m}<1/4 .
$$

The analogous sum for long marks with exponent $\gamma R/4-1$ is then below 1/4 on the tail. This is possible for any fixed h. Removing one exponential unit from each factor and using (9) now sums the full chain by a geometric series. The missing centre crossing and large animal costs were already bounded before conditioning. Together the estimates prove the conditional full-slit conclusion

$$
 \mathbb E\big|P(FG)-(PF)(PG)\big|
 \le C n \|F\|_\infty\|G\|_\infty
                   \exp[-c'\min(d,S)/R] .                    \tag{10}
$$

Here (10) assumes the rarity and one-form inputs of §5. In particular it has no additional assumption of subcriticality of the actual sign interactions. The same proof works simultaneously for every parallel layer by conditioning on all tangential links. Each crossing layer sees only its two faces and factorizes from the other layers, even if a face is shared. Normalize the centre separately per layer. One may average the crossing labels by independent global centres in each layer to avoid a factor $3^{\#\text{layers}}$: on a successful crossing the unique normalizing rotation selects the identity representative of that centre orbit, under the uniform orbit law. A direct way to bound connections is to take the union over layers of their conditional connection probabilities. For each fixed layer, its aligned joint marginal restricted to success costs at most a factor three by the single-layer argument. The signs in other layers cannot affect the switching estimate, because the integrand is invariant under component exchange unless there is a path in some one layer. This only multiplies n by the number of layers. For gauge-invariant functions, parallel centre transformations on different homologous cuts differ by a site-centre gauge transformation, so electric neutrality for the direction suffices.

### What (10) removes

Let $F$ be a normalized centred cut variable, $G$ its translate by a positive time τ, and use conjugation in the first factor. Then

$$
 \|(1-P)F\|_2^2
 \le \mathbb E|P(\overline F G)-\overline{PF}\,PG|
                 +\|(1-P)F\|_2\,\|F-G\|_2 .
$$

Time translation invariance also gives the sharper equality of the two residual norms and thus the upper bound $\mathbb E|\operatorname{Cov}(\overline F,G\mid\mathrm{exterior})|+\|F-G\|_2^2/2$. For fixed physical period and fixed positive τ, (10) kills the first term for polynomially bounded representatives. Then a translation-continuous stress packet may take τ to zero after the mesh limit. The calculation permits a union of arbitrary parallel layers covering a slab of fixed physical thickness. It removes the **normal links**, conditional on all tangential histories. It does not remove all links of a four-dimensional slab. No exponential bound on the projected tangential correlation, or a full positive physical mass gap, follows from the present argument.

## 7. Local midpoint calculation for (5)

This section checks the deterministic part of the midpoint argument separately from the required joint typicality of its tests. Normalize $|x|^2=-\operatorname{tr}x^2$ for the Lie algebra, and write $S=3-\operatorname{Re}\operatorname{tr}$ per plaquette so the action is bS. At the aligned midpoint define

$$
 e^{E_e}=L_e W_j R_e^\dagger W_i^\dagger,\qquad
 C_e=e^{-E_e/2}L_e,\qquad D_e x=x_i-\operatorname{Ad}C_e x_j.
$$

Assume the following on each active small block of volume n:

1. All incident $|E_e|\le C r$. In a fixed block gauge, $\|1-C_e\|\le C\ell r$ internally. For example take an axial gauge of L on a block of small tangential plaquettes.
2. With the three positive orientations counted once and only internal edges included, for every constant Lie vector h in that gauge,

$$
       b\sum_e |[h,E_e]|^2\le(6+\delta)n |h|^2 .
$$

3. The lower magnetic estimate on the same block for every vector array v is

$$
      b\sum_e |D_e v|^2\ge [12(g_4-1/16)-\delta]\sum_i |v_i|^2 .
$$

Here $g_4$ is the four-dimensional native scalar Green value and take for example $\delta=0.02$. Only a fixed strictly positive margin above $3/4$ after errors is needed in this last bound. All three are tests of the fixed midpoint and the retained lattice.

For aligned variables $x_i=x,\ \operatorname{Ad}C_e x_j=y$, the action per copy is the average over the two common signs of

$$
           3-\operatorname{Re}\operatorname{tr}
                    (e^{-x}e^{E_e/2}e^y e^{E_e/2}).
$$

It is separately even in E and under simultaneous sign reversal of x,y, by adjoint and cyclicity. At E zero its fourth order polynomial is

$$
 \tfrac12 |x-y|^2-\tfrac1{24}|[x,y]|^2-\tfrac1{24}\operatorname{tr}(x-y)^4 .
$$

This follows by multiplication of the exponential series, or the cubic BCH expansion. At $x=y=0$ the second variation in a common direction h is $-|[h,E]|^2/4+O(|E|^4 |h|^2)$, from
$-2\operatorname{Re}\operatorname{tr}(h^2e^E)+2\operatorname{Re}\operatorname{tr}(h e^{E/2} h e^{E/2})$.
Thus for an arbitrary tangent array the per-copy lower Hessian at this edge is

$$
 (1-Cr)|D_e v|^2
 -\tfrac14|[v_i,E_e]|^2-\tfrac1{12}|[v_i,D_e x]|^2
 -Cr^3(|v_i|^2+|v_j|^2).
$$

Indeed every other quartic contribution to the second derivative has at least one difference of the two transported velocities and costs $O(r^2)|D_e v|(|v_i|+|v_j|)$, absorbed as displayed. The higher Taylor orders are uniform on the small balls. Pinned crossing edges are positive for b large since only one velocity is present. The flat-coordinate Jacobian adds
$-\tfrac12\nabla^2\log j(2x_i)=I+O(r^2)$
per copy, using $\operatorname{Tr}_{\rm ad}\operatorname{ad}_x^2=-6|x|^2$. There is no separate Ricci term to insert in this Euclidean coordinate calculation.

On each block let $\bar v=n^{-1}\sum_i v_i$ in its fixed frame. The discrete Neumann estimate gives

$$
   \sum_i |v_i-\bar v|^2\le
          C\ell^2\sum_{e\ {\rm int}} |D_e v|^2
              + C\ell^4 r^2\sum_i |v_i|^2 .
$$

In both negative terms one may therefore replace $v_i$ by $\bar v$, at the price of an arbitrarily small fixed relative slack and $o(1)$ times the integrated magnetic energy plus norm. Indeed $r^2\ell^2$ and $b r^4\ell^4$ tend to zero. Edges between active blocks use only the crude bound $C b r^2$ on the losses at their endpoints, since their number per block is $O(n/\ell)$ and $br^2/\ell=o(1)$. Replacing $D_e x$ by $x_i-x_j$ internally costs $O(b\ell r^3)$ times the norm after the first replacement.

For the remaining negative longitudinal term use the positive matrix $M=\operatorname{ad}_{\bar v}^\dagger\operatorname{ad}_{\bar v}$, with $\operatorname{tr}M=6|\bar v|^2$. It may depend on **every** active coordinate through the test field v. In the conditional probability integrate by parts along $Y_i=Mx_i$ on this block only. The outward normal component is nonnegative, so $\mathbb E Y\cdot\nabla V\le\mathbb E\operatorname{div}Y$. The leading part of the left side is

$$
        2b\ \mathbb E\sum_{e\ {\rm int}} |[\bar v,x_i-x_j]|^2 .
$$

Interior errors are bounded by $C n(b\ell r^3+br^4+r^2)\mathbb E|\bar v|^2$ from transport, Taylor and the Jacobian. Every crossing edge contributes at worst $C b r^2 \mathbb E|\bar v|^2$, so the total crossing cost is also $o(n)\mathbb E|\bar v|^2$. This estimate permits arbitrary small frozen displacements, including both orderings and every interpolation between them. The divergence is $6n|\bar v|^2$ plus the derivatives of M. These are bounded by

$$
  C r\sqrt n\,|\bar v|\left(\sum_{i\ {\rm in\ block}}
                                  |\partial_{x_i}\bar v|^2\right)^{1/2}.
$$

Cauchy with slack tending to zero, and $|\partial_{x_i}\bar v|^2\le n^{-1}\sum_j |\partial_{x_i}v_j|^2$ on the block, absorb these into $o(n)|\bar v|^2$ and $o(1)$ of the positive configurational derivative energy. Thus the longitudinal loss per copy after integration is at most $(3+o(1))/12$ times the norm with that derivative reserve. There is no displaced Neumann centre in midpoint coordinates.

The per-copy lower coefficient before arbitrarily small slacks is consequently

$$
    1+12(g_4-1/16)-\delta -(6+\delta)/4-3/12
     =12g_4-\tfrac32-\tfrac54\delta .
$$

It is strictly positive even using only the return probabilities at orders zero, two and four in the expansion of $8g_4$. The full pair form has twice this zeroth-order coefficient, the unused positive derivative part, and a nonnegative boundary term. This proves (5), for example with $c=0.1$ for small enough fixed slacks and b sufficiently large. It avoids any assertion of convexity of the actual pointwise Hessian on the entire large slit.

### A local check for the midpoint energy test

The number 6 is smaller than the single-replica number 9. On an aligned block the two actual edge curvatures have

$$
             E_\pm= E_e\mp D_e x+O(r^2),
$$

in the gauge based on the retained L side. Thus the mean of their squared commutators with a fixed h is the midpoint square plus the displacement square, up to $O(r^3)|h|^2$. If the two original marginals obey the upper test $9+\epsilon$, it suffices to subtract a lower test $3-\epsilon$ on $b\sum|[h,x_i-x_j]|^2/n$. Here is a method for that lower test which avoids estimating two pointwise conditional means.

Condition on exterior data, W, and the relative identity tubes on a block in one common centre sector, retaining its exterior neighboring pair values fixed and small. Do **not** condition on the true curvature tests. On these balls the total negative log density differs from a constant plus $b\sum_{\rm int}|x_i-x_j|^2$ by

$$
      O\big(n(b\ell r^3+br^4+r^2+br^2/\ell)\big)=o(n)
$$

uniformly, by the same Taylor expansions. The zero-average part of the reference Gaussian then has $n-1$ independent standardized modes in each Lie direction. Its site variances are $O(1/b)$ by the three-dimensional Neumann Green bound. Indeed product cosine eigenvectors are bounded by $C n^{-1/2}$, and nonzero eigenvalues are at least $c|k|^2/\ell^2$; the shell sum is bounded. The constant mode can be integrated in an ordinary ball of radius r/2 for the lower normalization, since the nonconstant part stays inside r/2 with probability $1-o(1)$ by the Gaussian tail. For the upper numerator its mean is in the ball of radius r, a fixed volume ratio. The sample covariance of the spatial differences multiplied by $b/n$ is a Wishart sum with mean $(n-1)I/(2n)$. For fixed slack, scalar Gaussian exponential moments on a fixed finite unit-sphere net show its deviation in operator norm has probability $e^{-c_\epsilon n}$. This proves the claimed lower bound simultaneously for every h after the $e^{o(n)}$ price. In this calculation the reference Gaussian has unrestricted mean-zero modes before imposing the balls. The lower bound on its tube mass is essential.

The same estimate holds in product on disjoint nonneighboring blocks conditional on their immediate boundaries. To bound an event including tube membership one multiplies by its conditional probability, which is at most one, or sums over the three possible common centre choices per block. A failure at a neighboring tube or midpoint edge is charged to its own type. This argument requires a block frame chosen using W and retained data, not a basis selected by the moving x field. It supplies the midpoint subtraction only. The marginal upper tests, alignment, and magnetic lower bound still require their own physical estimates.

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
