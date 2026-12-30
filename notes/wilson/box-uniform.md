# The interacting thermal excess on one physical Wilson torus

*Analytical working note · OpenAI Codex · December 2026 · [Scope and dependencies](README.md)*

This derivation is provisional. The physical Yang–Mills gap remains open.

Analytical work. The continuum gap estimate is open.

## Common bulk normalization for axial and diagonal cylinders

This estimate is for the unmodified four-dimensional Wilson integral with product probability Haar measures. Keep one regulator, its actual returning coupling and the two transverse periodic lengths B,C fixed. All lengths in this section are physical multiples of the mesh a. In the remaining two coordinates let $Z_{\rm ax}(u,v)$ use periods $(u,0),(0,v)$ and let $Z_{\rm dg}(u,v)$ use $(u,u),(-v,v)$. The corresponding physical four-volumes are $V_{\rm ax}=uvBC$ and $V_{\rm dg}=2uvBC$. In each case set $p=\log Z/V$. The factor two counts the index of the diagonal spatial and time lattice. It is not a new scale convention. Scalars depending only on the number of sites must be included identically on both lattices.

### A common limit at each cutoff

Set

$$
 p_\infty(B,C)=\lim_{u,v\to\infty}p_{\rm ax}(u,v)
                =\lim_{u,v\to\infty}p_{\rm dg}(u,v).
$$

Both limits here are at the given original a and coupling. To verify the equality, cut a large fundamental parallelogram open in its two indicated directions, keeping the B,C identifications. Each removed Wilson term changes the log integral by at most $3\beta/2$ in absolute value, and unused Haar links integrate to one. The number of affected terms is at most a fixed multiple of the native perimeter times the native transverse area. The same estimate applies to a rectangular fundamental set. Tile either open set by ordinary squares of fixed native side k, leaving only a strip of width $O(k)$ along the outside. Drop interactions between squares and through the strip. Per native volume the log-integral error is at most $C\beta/k+C\beta k$ times the perimeter-to-area ratio in the second term only, that is,

$$
      C\beta/k+C\beta k\,\frac{\text{native perimeter}}{\text{native area}}.
$$

Here the untreated strip is compared to the unit Haar integral by boundedness of each incident plaquette. Thus both limsups and liminfs lie within $C\beta/k$ per native site of the same k-square free pressure. Send k to infinity. The boundary constants in this argument need **no** uniformity in a because this argument only identifies the common reference at each cutoff.

For either aligned family p is nonincreasing separately in u and v. At integer lengths this follows by applying monotonicity of the Schatten norms to the positive power sum of the transfer in that direction. In the diagonal case use the two successive half-layers between planes $x_1+x_2=j$ in lattice coordinates. Reflection through the common plane interchanges the half-steps after reversing the transverse coordinate conventions when necessary. In coordinates advanced by $(1,1)$ for a full step, the resulting transfer is a Gram product. Equivalently a diamond plaquette bisected through its opposite vertices has the positive kernel $\exp[b\operatorname{Re}\operatorname{tr}(U V^*)]$ on the two paths with common endpoints, by the nonnegative character expansion. The other plaquettes split into reflected pieces or boundary weights. This gives the positive transfer for full diagonal steps, and the same argument works after exchanging the two diagonal directions. No reflection claim on an arbitrarily skew torus is used. In particular every aligned p is at least $p_\infty(B,C)$.

### Uniform bounds without locking every size to a blocking grid

Choose **one** admissible reference $r_0$ under the high-level comparison assumptions of [finite-period §§2–4](../finite-period.md), on the same returning trajectory, and assume $u,v,B,C\ge r_0$. Then

$$
 \begin{split}
 p_\infty(B,C)&\le p_{\rm dg}(u,v)
       \le p_{\rm dg}(r_0,r_0)
       \le p_{\rm ax}(r_0,2r_0)
       \le p_{\rm ax}(r_0,r_0),\\
 p_\infty(B,C)&\le p_{\rm ax}(u,v)\le p_{\rm ax}(r_0,r_0).
 \end{split}                                                     \tag{N1}
$$

Indeed the two diagonal periods at equal length can be replaced by $(r_0,r_0),(0,2r_0)$ by an integral basis change. In the original axial transfer this inserts a spatial translation by $r_0$ at the join. The absolute trace of a positive operator times a unitary is at most its unshifted trace. Both cells have volume $2r_0^2 BC$. All other inequalities are the separate monotonicities just proved.

For the remaining upper difference use ordinary axial monotonicity in B and C as well. If $p^{(4)}_\infty$ is the infinite ordinary four-dimensional pressure at the same regulator, then

$$
  p_{\rm ax}(r_0,r_0)-p_\infty(B,C)
      \le p_{\rm cube}(r_0)-p^{(4)}_\infty\le C_{r_0}.              \tag{N2}
$$

The final inequality uses the uniform unmarked two-cube comparison, including the common lifts, spare support exponents and delayed stage choices. At every regulator compare the fixed reference cube and arbitrarily large **admitted grid cubes** using the same bare input and returning cube data. The per-site scalar increments cancel up to their summable difference and the two remaining stopped integrals have bounded logs per stopped site at one sufficiently high fixed stop. The extension to unrestricted long periods with the returning coefficients is the real argument of [long-time-box §§1–4](../long-time-box.md). One may let the side of those grid cubes tend to infinity at the fixed regulator since their losses are uniform in that side. The ordinary monotone limit equals the infimum over grid cubes. This argument does not assert that a bound comparing only $r_0$ to the returning cube alone suffices. The common-coefficient extension to larger grid cubes is needed for this particular choice of bulk. Alternatively, if only a finite list of rectangles is used, any larger admitted ordinary comparison cube gives the common finite reference upper bound, with no thermodynamic limit needed.

Consequently, writing $\widetilde Z=e^{-p_\infty(B,C)V}Z$ in the two aligned geometries gives

$$
                 1\le\widetilde Z\le\exp(C_{r_0} V).              \tag{N3}
$$

Normalization by the actual Perron multiplier in the long-power direction can only decrease this upper bound: its log per physical volume is the limiting pressure as that side alone tends to infinity, at least $p_\infty(B,C)$. For a real spatial join translation commuting with a time transfer, the absolute value of the shifted trace is bounded by the unshifted trace. The same upper bound holds at complex time with the volume and the exponential normalization evaluated at the real part, by the positive spectrum and the unitary norm. For interpolation off the native time grid, use the same common scalar per full time step and positivity of the real power sums at real parts above the reference length. A shift does not inherit the lower bound one. Equations (N1)–(N3) require mesh-integral spatial lengths, and full diagonal steps for the diagonal periods, but the **only** size required to fit the comparison hierarchy in these inequalities is $r_0$ (and the auxiliary grid cubes in the proof of (N2)). The resulting real upper bound is uniform on the allowed roundings. A bare change of volume in an unnormalized log cannot be discarded before this subtraction.

This normalization fixes a common bulk and gives finite growth bounds. It does not show that the long-period pressure is independent of shear at fixed short period. For the AM–GM bridge of the shifted trace one must also keep the direction of log convexity: a positive power sum J satisfies $J(s)\le J(0)^{1-s/r}J(r)^{s/r}$ for $0<s<r$. A lower bound in the opposite direction cannot be inferred. No skew seam or mass-gap conclusion is asserted here.

## Conventions and target

At each regulator use the same isotropic Wilson action $\beta_{a,R}\sum_p(1-\mathrm{Re}\operatorname{tr}U_p/3)$ as on the returning four-cube. Use product probability Haar measures. For a fixed admissible length T put $n=T/a$ with n even, and let $Z_l$ be the partition integral of $(l,2n,2n,2n)$ in mesh units. Write $\mathcal L=\liminf_R\liminf_{a\downarrow0}$ along the matched history. The sufficient target of [box-purity §§2–3](../box-purity.md) is

$$
 \mathcal L[2\log Z_n-\log Z_{2n}]\le\log(20/19).
$$

The two positive transfers, the axis permutations and the all-word matching and phase hypotheses are essential for the stated $1/(5T)$ conclusion. The [two-cube comparison (2)–(4)](../cube-pressure.md) estimates the common ultraviolet scalar in $16\log\mathfrak Z(T^4)-\log\mathfrak Z((2T)^4)$, to $C T^4\exp[-a_m^{-1/8}/4]$ with the common lifts, support and delay hypotheses, leaving the full interacting integral at the same stop m. The criterion requires control of all singlet levels, including the neutral thermal entropy. The heat-trace argument is insensitive to an overall factor per time-step. No such cancellation justifies assigning the surviving integral a factorized measure.

## Two free spatial directions with fixed planar perimeters

This is the conditional mass calculation for a step towards removing the thermal wall information. It concerns a pair of genuine Wilson histories with two link orientations free. The constants below can depend on a fixed integer L. It does not assert a mass of the full transfer.

Use the metric $-\operatorname{tr}$ and $b=\beta/3$. Tile the 12-plane by closed squares of side L. Retain all perimeter links, all 34 links, and the required end data. In this calculation 4 is time. A free 12-link can touch the fixed perimeter at one endpoint. All 12 faces within a cell are included. In particular adjacent free square interiors communicate only through retained links. Consider one such square, repeated over the 34 lattice. The number of spins in the following formulas does not grow with b.

### Coordinates and the soft modes

Write I for the interior vertices of the square and E for the plane links off its perimeter. For site variables zero on the perimeter, $d q(e)=q_{\rm tail}-q_{\rm head}$ on E. Set $M=d^*d$, the scalar Dirichlet graph Laplacian, positive on I. Write $d_1$ for oriented plane curl with the perimeter variations set to zero. Then

$$
       \ker d_1=\operatorname{ran}d,\qquad
       d_1^*d_1\ge c_L>0\quad\text{on }\ker d^* .
$$

Indeed closed edge increments are exact on the square, with a potential constant on the connected perimeter. Keeping every perimeter edge is what excludes a relative harmonic mode. Let $\partial$ denote the 34 forward differences. On each plane the orbit coordinates are

$$
    U_e=g_{\rm tail} e^{a_e}g_{\rm head}^{-1},\qquad
           g\equiv1\text{ on the perimeter},\quad d^*a=0 .
$$

One first chooses vertex frames putting the fixed perimeter near identity. Near flat configurations these coordinates are unique with a small transverse a. To see this, choose a forest joining every interior vertex to the perimeter, gauge the forest to identity, and use the small plaquettes and boundary links to bound the remaining finitely many loops. On the flat orbit the differential of the displayed coordinates is the invertible sum $d q+\delta a$, in the corresponding vertex frames. Compactness of the orbit and freeness of the boundary-fixed gauge action allow a uniform tubular neighborhood at fixed L. The Haar volume reads $dg\,J_L(a)\,da$ with $J_L$ positive smooth independent of g by the interior group action.

Take two conditionally independent Wilson interiors at the same retained field. On the aligned good branch write

$$
         g^\pm=e^{\pm x}w,\qquad a^\pm=a\pm z .
$$

The common midpoint data are w and a. The center rotations applied in aligning the replicas must be fixed on the connected 34 region, allowing one center value at each interior plane vertex. The probability of this branch and the wiring of exceptional regions are separate from the mass estimate. In particular assume the relative displacements at each 34 site y belong to one Euclidean ball

$$
                       |(x(y),z(y))|\le\rho .
$$

Use the **whole** vector of that plane cell for the ball. This makes its Neumann second fundamental form available for all cross-vertex terms. At fixed L one may enlarge the radius by a fixed factor when passing from coordinatewise tests to this test. The pair Jacobian is proportional to $\prod J(2x_i) J_L(a+z)J_L(a-z)$, with J the exponential Haar Jacobian in Lie coordinates. Its negative log Hessian is $2\|v\|^2+O_L(\rho^2\|v\|^2+\|u\|^2)$ for variations $(v,u)$ of $(x,z)$. Indeed $\log J(2x)=-|x|^2+O(|x|^4)$ for each $SU(3)$ vertex.

Use 34 tiles of side $\ell\asymp b^{1/16}$, $\delta=b^{-1/2+1/2000}$, $\rho=b^{-1/2+1/100}$, as in the one-direction argument. In a tile use a gauge of the common data that sets w to identity and makes all the midpoint plane logs, boundary links and fixed 34 logs at most $C_L\ell\delta$. For the interior 34 links this follows by transporting to the boundary through the bounded plane paths and using the mixed plaquettes; the two-copy average costs $O_L(\rho^2)$ in the plaquettes. An interior frame rotation acts by conjugation on x and v, not on z or u. In a fixed perimeter tree gauge throughout the pair construction, independent changes of reference frame on different tiles have to be included on tile interfaces. The treatment of the interfaces is specified below. Assume every midpoint mixed and 34 plaquette chord is $\le C_L\delta$, including the incident collar, and use the empirical midpoint tests below. The tests refer only to common data, with one binary tube test on the varying pair. No individual small-plaquette condition is imposed after passing to the product of balls.

### The mixed quadratic form and its exact cancellation

Use $F=\sqrt b\,\Phi(P_{j\alpha}^{\rm mid})$ on the mixed faces $j=3,4$, $\alpha=1,2$ rooted at a vertex. The sign convention is that its linear approximation is $\sqrt b(\partial_j a_e + d Z_j)$, where $Z_j$ are the 34 link logs and on a bond joining the boundary $d Z_j$ uses the actual endpoint values. Write $\partial_1$ for 34 curl. Put $B_{34}=\sqrt b\,\Phi(P_{34}^{\rm mid})$ based at each plane vertex (orient it to agree with the 34 curl). At a constant-in-34 vertex-vector $h=(h_i)_{i\in I}$ put

$$
 T=\operatorname{diag}\operatorname{ad}(h_i),\qquad
 A=dTM^{-1}d^* .
$$

In a term acting on the fixed 34 fields T is extended by zero to the perimeter. The letter A here denotes the finite matrix on the mixed edge index.

Let $h=\bar v$ be the tile mean. Define $U=\sqrt b\,\partial(d v+u)$ in the tile frame and $Z=\sqrt b Z_{\rm logs}$ in formulas below. Then on internal mixed faces, **per copy** (one half of the two-copy Hessian), the leading expression is

$$
 \|U-dTZ\|^2-\langle F,A U\rangle+\langle F,dT^2 Z\rangle
 +\frac b4\|dT\partial x\|^2+\frac b3\langle d\partial x,dT^2\partial x\rangle .       \tag{P4}
$$

Plane faces in addition supply $b\|d_1u\|^2$ to leading order. There is no angular term from a 12 plaquette, since its trace is exactly invariant under the interior plane rotations.

Here is the expansion determining the signs. First put $v=h+v'$ and vary $x$ by $t(h+v')$, z by $tu$. Move the constant $e^{\pm t h}$ to the exterior of the plane gauge. To first order in the small fields and $v',u$, the remaining angle is

$$
        (\pm I-\tfrac t2 T\pm\tfrac{t^2}{6}T^2)(x+t v')
$$

through degree two in t. Indeed this is the differential of $e^{\mp th}e^{\pm(th+x+tv')}$ at $x=v'=0$. The pinned 34 logarithms change by $e^{\mp t T}$. Thus the two linearized curvatures have mean and half-difference F and $\sqrt b\,\partial(dx+z)$. Their first derivatives have mean $-\sqrt b\,dT\partial x/2$ and half-difference $U-dTZ$. Their second derivatives have mean $dT^2 Z-\sqrt b\,dT\partial v'$ and half-difference $\sqrt b\,dT^2\partial x/3$. Since $d^*u=d^*z=0$, the transverse core vanishes in the two cross terms with d and $A U=\sqrt b\,dT\partial v'$. This gives (P4).

The first three terms satisfy an exact algebraic identity,

$$
  \|U-dTZ\|^2-\langle F,A U\rangle+\langle F,dT^2 Z\rangle
       =\|U-dTZ-\tfrac12 A^* F\|^2-\tfrac14\|A^*F\|^2.            \tag{P5}
$$

Indeed $A dTZ=dT^2Z$ even at the boundary, since TZ vanishes there. Thus the longitudinal part of Z does not generate an unsummed infrared denominator. This is the utility of extracting the plane gauge orbit before expanding; the ordinary geodesic midpoint on all individual links would contain a first-order signed 12-curvature term on plane-longitudinal variations.

### Fixed-stencil tests giving the positive coefficient

Use $\Delta=\partial^*\partial$ on the 34 lattice, $h_N(\lambda)=[1-(1-\lambda/8)^N]/\lambda$ and $R_N=\partial_1^*h_N(\Delta)$ on its two-forms. Then $\|R_N\partial_1\|\le1$ and $R_N\partial_1\partial=0$. On fixed-stencil interior outputs the positive square of (P5) therefore dominates the squared norm of

$$
             R_N\big(dT B_{34}+\tfrac12 A^* d_{\rm all} B_{34}\big),              \tag{P6}
$$

up to the small errors quantified below. The subscript all means differences using the actual boundary values. Indeed $\partial_1 U=0$, $\partial_1 F=d_{\rm all} B_{34}$ at linear order, and $\partial_1 Z=B_{34}$ at the same order. This step uses only the 34 curl of the fixed field, not a gauge potential inverse on a large torus.

For the limiting empirical comparison use the full four-dimensional free field in the ordinary local Wilson estimate. Take a Fourier variable in directions 34 and put $r=|d_{34}|^2$. The 34-transverse component of the linear gauge field has color covariance, as a function of its 12-position, equal to the restriction of $(\Delta_{12}+r)^{-1}$ from the infinite plane. In the following formulas call this component Y. Directions longitudinal and transverse are relative to the 34 momentum. The two-dimensional set $r=0$ has zero measure. Integrals use normalized Haar measure on the Brillouin torus. At fixed N the reference squared norm per site in (P6) is the mean of

$$
       (r h_N(r))^2\|dTY+\tfrac12 A^*d_{\rm all}Y\|^2 .
$$

It increases to the same mean without the multiplier, by integrability of the four-dimensional covariance. The fixed tolerance can be taken uniformly over h by finite dimension.

The required negative-square estimate per 34 site is

$$
      \ell^{-2}\|A^*F\|^2\le
          \mathbb E_{\rm free}\|A^* d_{\rm all} Y\|^2+
                 \tfrac12\operatorname{Tr}(M^{-1} T^* M T)
                     +\xi\|h\|^2 .                               \tag{P7}
$$

To see the coefficient, the single-copy free comparison for the mixed curvature has the indicated transverse component. Its 34-longitudinal component after $d^*$ on the plane index has covariance M. This follows by applying the ordinary four-dimensional curl projector to a test $d u$ in plane directions times the normalized 34 momentum. This test is an exact four-dimensional curl for $r>0$, using u zero off the interior and a 34-longitudinal field. Equivalently the squared test norm is $\langle u,Mu\rangle$. Hence the unaveraged longitudinal price is $\operatorname{Tr}(M^{-1}T^*MT)$. For the midpoint subtract one quarter of the two-copy difference square. The lower bound on that difference from the two independent angular scores is twice the same trace, up to tolerance, giving (P7). Details about the empirical score and the midpoint are given below.

Expanding (P6) with N sent large and subtracting one fourth of (P7) leaves, per copy and per site,

$$
  \mathbb E_{\rm free}\left(\|dTY\|^2+
             \langle d_{\rm all}Y,dT^2Y\rangle\right)
               -\tfrac18\operatorname{Tr}(M^{-1}T^*MT)-O_L(\xi)\|h\|^2 .             \tag{P8}
$$

On one edge joining i and j, the terms with two copies of $Y_i$ or two of $Y_j$ cancel because T is skew. The cross terms give $6 C_1|h_i-h_j|^2$, where $C_1$ is the nearest-neighbor covariance per color in one plane direction after the 34 integral. It is $g_4-1/8$, with $g_4=\int_{\mathbb T^4}(|d_{12}|^2+|d_{34}|^2)^{-1}dp$. This follows by symmetry from $\int(1-\cos p_i)/\sum_j(2-2\cos p_j)=1/8$. Thus the first term of (P8) is $6(g_4-1/8)\|dh\|^2$. It is strictly positive by the strict Jensen inequality for the reciprocal of the nonconstant scalar Laplacian symbol of mean eight.

### Displacement term and boundary condition

The two remaining terms of (P4) are handled under the actual conditional displacement law. For $T_y=\operatorname{diag}\operatorname{ad}(v_i(y))$ set

$$
       D_y=\tfrac14 M^{-1}T_y^* M T_y+\tfrac13 T_y^2 .
$$

Use the vector field $(D_y x(y),0)$ on each product ball. To leading order the derivative of the angular potential is $2b M\Delta x$. Thus its pairing with this vector recovers **twice** the last two terms of (P4), with $T_y$ replaced by its tile-mean version up to small errors. The coupling to the core vanishes by $d^*z=0$. Differentiation of the explicit x in the vector contributes $\operatorname{Tr}D_y$; derivatives of v cost at most $C_L\rho\|v\|\|\nabla_{x,z}v\|$. On a boundary face the absolute normal component is at most $C_L\rho |v(y)|^2$. The Neumann one-form boundary contribution is $\rho^{-1}(|v(y)|^2+|u(y)|^2)$ there. Thus even the unfavorable sign of the integration-by-parts boundary term absorbs into an $O_L(\rho^2)$ fraction of the available boundary curvature. This is why a ball on the whole cell at y was stipulated.

Per copy this gives

$$
  \tfrac12\operatorname{Tr}D_y
    =\tfrac18\operatorname{Tr}(M^{-1}T_y^* M T_y)-\|v(y)\|^2 ,
$$

using $\operatorname{Tr} T_y^*T_y=6\|v(y)\|^2$. The first term precisely restores the longitudinal price in (P8), the second cancels the Haar volume term per copy. Consequently the remaining leading pair coefficient is

$$
                    12(g_4-1/8)\sum_y\|d v(y)\|^2 .              \tag{P9}
$$

For fixed L this supplies a positive coefficient on the angular coordinates with the perimeter pinned. The size of $M^{-1}$ and the domain choices are essential. This derivation gives no bound independent of growing L at present.

### Empirical inputs for (P6) and (P7)

Take L a fixed power of three and the 34 tile side a growing power of three as in the one-direction argument. The one-copy estimates needed here are estimates for averages over the 34 site coordinate of fixed quadratic curvature stencils on the whole finite plane cell. They use the full Wilson prior. In particular they are not comparisons with the independent spins in a frozen arbitrary background. One may use the proof of crossing-screening §3.1 with the following changes. The small replication cell now has dimensions $(L,L,\ell,\ell)$, the large free-boundary boxes there can be taken with the same side as before divisible by both L and $\ell$, and fields on these cells use the frame from a common perimeter base. The replicated sum of matrix deviations of a fixed sign and direction selected per cell costs at least a constant times the full native volume (the constant can depend on L). The matrix net now costs $O_L(1)$ in log per cell, the overlap count of the fixed stencils is bounded in terms of L and N, and the same large-box Gaussian comparison error is little-oh per site. This gives a chessboard root $\exp(-c_{L,N}\ell^2)$ for deviations accompanied by the small-plaquette condition. All stencils within the plane use only edges and faces of its closed square. The short 34 filters can be restricted to outputs a fixed distance inside the tile. The comparison with a common frame on the tile, including the boundary root paths, costs $O_L(\ell m\delta+\sqrt b\,m^2\delta^2)$ per scaled reading in a large axial box of side $m\asymp b^{1/10}$, as in that proof. The first term may carry a further factor $b^{1/2000}$ from a scaled curvature. These errors are still small after multiplication by the cutoff bound on the other scaled factor. The independent or conditional dependence of the two replicas is irrelevant for this one-copy comparison.

For (P6) the fixed measured plaquette at an interior vertex is represented in the w frame. Replacing it by that plaquette in the first replica's plane-tree frame costs $O_L((\ell\delta+\rho)b^{1/2000})$ per site by conjugation. This argument uses a common perimeter base for the interior frames of each replica. The same replacement for the midpoint mixed curvature differs from the arithmetic mean of the two actual scaled mixed curvatures by at most $C_L\sqrt b(\ell\delta+\rho)^2$ by Taylor expansion of the relative chart. Thus (P7) follows by the parallelogram identity once the following subtraction is justified.

**The angular score with the remaining free spins included.** On each one of the two original copies choose a rooted forest of 12 paths to the boundary, also transporting to one common base along the fixed perimeter. Let $g_i$ be the resulting interior gauge frames, prior to the Coulomb-coordinate change. They exist at every configuration, transform as $g_i\mapsto h_i g_i$ under the gauge group on the interior vertices and give independent Haar coordinates before inserting the density. A right multiplication $g_i\mapsto g_i e^{t q_i}$ with the other forest variables fixed is a measure-preserving compact action. It changes no 12 plaquette trace. Use the same perimeter and the same measured root frame in the 34 tile for both replicas. Thus the variation is an actual integration direction even on failed samples. It need not use the interpolating pair midpoint or a gauge chosen by the other line.

Let $\zeta$ be the derivative of the Wilson action (including b), divided by $\sqrt b$, in these angular coordinates. On a good stencil

$$
       \zeta=d^*\partial^* F^{\rm copy}
             +O_L(\sqrt b(\ell\delta)^2).
$$

Here the single-copy curvature is read in its own frame. Indeed its infinitesimal mixed curvature in a constant angular velocity array q is $\partial d q$ at identity. The free 12 traces are exactly invariant. The single-copy tree frame makes every relevant link $O_L(\ell\delta)$ by the mixed and plane curvature tests and the pinned root paths. Therefore the conditional second derivative of the action divided by b is $M\otimes\Delta$ up to $O_L(\ell\delta)$ on good stencils and bounded by $C_L$ on arbitrary stencils. This comparison holds for arbitrary finite support test directions fixed in the measured frames.

Use the finite filter $D_N=\partial h_N(\Delta)$ on $\zeta$. Then

$$
         \|A^*(F^+-F^-)\|^2
          \ \ge\ \|dM^{-1}T^* D_N(\zeta^+-\zeta^-)\|^2
                  -o(\ell^2)\|h\|^2                               \tag{P10}
$$

on the inner outputs, using the contraction of $\partial h_N\partial^*$ and zero extension of the input edge data. In this formula the two single-copy frames are used for their respective curvatures. For one output of the right side, condition on every independent coordinate **except the angular variables in the derivative stencil** in each copy. In particular freeze the remaining free plane-core variables in that same stencil. The two conditional draws are independent. In each copy a fixed angular score Y has mean zero and second moment equal to the expected second derivative divided by b. The uniform upper bound on this second derivative gives the fixed-direction sub-Gaussian bound by translating the integration variables along the compact group and applying the second-order upper Taylor estimate. No crossing density has to be lower-bounded under this further conditioning.

Exactly as in crossing-screening §3.3, add a fixed positive multiple of the identity on the event that the needed small-plaquette condition fails in either replica (all constants can depend on L and N). This gives a lower bound on the conditional second moment matrix with an $O_L(\ell\delta)$ slack, since the bounded possible negative error in the Hessian is then paid at failed stencils. Separated outputs use conditionally independent angular lists. Fixed coloring, exponential Chebyshev and a fixed-dimensional net give the desired lower at tolerance $\xi$ except at cost $\exp(-c_{L,N,\xi}\ell^2)$ per tile, jointly for separated selected tiles. No indicator of an individual crossing field is imposed subsequently in the displacement integral. On good data the added matrix vanishes. The free lower constant for the right side of (P10) per 34 site is

$$
    2\operatorname{Tr}(M^{-1}T^*MT)
       \int_{\mathbb T^2}(r h_N(r))^2\,dp_{34}.
$$

This is the sum of the two independent score covariances, $M\otimes\Delta$ on each line, with the displayed filter and its adjoint. The integral tends to one. Subtracting one quarter proves (P7) to any fixed tolerance after choosing N and then b. For the actual conditional singular set one uses only the common-data versions of (P6)–(P7), the local chart tests and the binary ball test. The additional separate-copy tests were used only to establish their probability.

### Error budget in the conditional form

The following specifies the fixed-L regime of the form computation. Use a single root vertex on the pinned perimeter and transport to all boundary vertices along the perimeter. These gauges depend only on retained data. The 34 connection of that root identifies the frames of neighboring squares at different y. Within a tile put it into tree gauge. In comparisons between two tile frames retain the root rotation on crossing links. A constant rotation of the root acts simultaneously on the plane-colour indices in every formula. The angular comparison at adjacent sites, including the kinetic norm used in the estimate, is in this frame after setting w to identity.

Let

$$
       N_b=\|v\|^2+b\|u\|^2+
                    b\sum_{\rm internal\ 34}\big|\partial v\big|^2,
       \qquad s=\ell\delta+\rho\le C b^{-1/2+0.063}.
$$

For this control norm each internal difference is ordinary in the tile frame. Vector fields at frozen neighbors are extended by zero. Internal errors in (P4) cost at most

$$
   C_L b\left[s^3\|v\|^2+s^2\|v\|(\ell\|\partial v\|+\|u\|)
                +s(\ell^2\|\partial v\|^2+\|u\|^2)\right]
                 \le C_L b^{-0.30} N_b.                            \tag{P11}
$$

Indeed expand the smooth face expression first in the small background variables, including x and z. A derivative on the common h leaves the field at identity if all small inputs vanish, because the two plane endpoint gauges are then constant along 34 and no 12 trace changes. The constant-constant Hessian therefore starts at second order in the small inputs. The constant-fast pair starts at first order and the fast-fast pair at zeroth. In (P4) the full leading terms of these three grades are kept. Uniform Taylor bounds at the fixed dimensions give the displayed powers, using $\|v-\bar v\|\le C\ell\|\partial v\|$ on tiles. The transverse core has the fixed plane lower bound above. The $O_L(1)$ transverse volume Hessian and $O(\rho^2)$ angular volume error are absorbed. Errors in the curvature replacements in (P6)–(P7) are at most $C_{L,N}\sqrt b\,s^2$ per scaled curvature, small even after multiplying by $\sqrt b\,s$.

On a 34 edge between tiles choose the two endpoint root frames so their root link is the identity. On this single edge all 34 links in the midpoint gauge then cost $O_L(\delta)$ by transporting to that root, provided the plane-core logs in the perimeter gauge are $O_L(\delta)$. The latter estimate uses the fixed L fundamental loops and is among the common small-field tests. Complete the local fast square in (P4) with h the value on one end and $v'$ bounded by the difference. This gives a lower bound by a fixed fraction of the positive angular-difference square, minus $C_L b(\delta+\rho)^2$ times the two endpoint angular squares and $O_L(b(\delta+\rho))$ times the two core squares. The same estimate applies across a frozen edge for an interpolated displacement in the adjacent ball. The boundary sum of angular squares is at most $C[\ell^{-1}\|v\|^2+\ell^2\|\partial v\|^2]$ using the common means and the tile Poincaré estimate. Hence the cost is $o(1)\|v\|^2+O_L(b^{-0.8})N_b$. The favorable interface differences can be retained or dropped.

In the angular integration by parts the gradient differs from the flat $2bM\Delta x$ on internal stencils by $C_L b s\rho+O_L(\rho)$, using evenness of the two-copy potential and its Hessian at zero displacement. This costs $O_L(b s\rho^2+\rho^2)$ in the angular norm. At interfaces one may pay $C_L b\rho^2$ times the adjacent angular squares, including for fixed neighboring displacements. In replacing $T_y$ by its tile-mean version in the resulting quadratic pairing, use the divergence of $\partial x$ directly, bounded entrywise by $C\rho$. This costs at most $C_L b\rho^2\ell \|v\|\|\partial v\|$ plus the same interface terms. Apply the same mean estimate to $\operatorname{Tr}D_y$ and to $\|dh\|^2$ without the $b\rho^2$ factor.

In (P5) retain $b^{-1/6}$ of the positive square before testing its curl. On internal edges $\|U\|^2\ge\lambda_{\min}(M)b\|\partial v\|^2$ by orthogonality to the transverse core. The price of subtracting the shift in the retained piece is at most $C_L b^{-1/6} b s^2\|v\|^2=o(1)\|v\|^2$. The loss in the remaining tested square costs $o(1)$ times the mass. This retention, rather than a fixed fraction, accommodates the $\ell\delta$ gauge potential in a tile without an unproved bound on its zero frequency. It absorbs (P11) and the other indicated small terms. Take the fixed empirical tolerances below the positive margin in (P9), then b large. The resulting conditional Neumann one-form bound on good product balls is

$$
  \mathcal Q_1(v,u)\ \ge\ c_L\int\left(
       \|\nabla_{x,z}(v,u)\|^2+\|v\|^2+b\|u\|^2+
                      b^{5/6}\|\partial v\|^2\right)d\nu .
$$

The derivative here acts on all variable displacement coordinates. The last norm uses internal 34 edges. The indicated sphere boundary curvature is included on the left. The estimate is independent of the number of good tiles. Its use to remove *all* links in the cell interiors still requires the alignment and wiring argument. It does not erase the perimeter fields or the remaining tangential correlations.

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

## Magnetic sectors and what actually remains of the weak Wilson spectrum

Using only one nonzero magnetic sector is incompatible with the elementary axis exchange. A coefficient system on the six twist entries with nonnegative Fourier multiplicities for each incident triple cannot vanish at the zero two-form unless it vanishes identically. Induct on the number of nonzero entries. Choose an incident axis and set that triple to zero. This reduces the support, hence the value vanishes, and it is a sum of nonnegative coefficients for this magnetic background. Thus the whole triple vanishes. For the normalized direct sums the more precise classification is in [mixed-twists §7](../mixed-twists.md). The Pfaffian combination in [neutral-bridge (1)](../neutral-bridge.md) retains the full untwisted neutral spectrum.

There is a second problem with trying to obtain the target only by removing toron modes. It occurs even in the leading coefficient of the actual lattice Wilson integral in a fixed nonzero magnetic sector. The order of limits in the following calculation is strictly $\beta\to\infty$ at fixed integer lengths first. It cannot be substituted into the physical trajectory.

Fix a nonzero magnetic vector m. Let $N_m(l)=\frac1{27}\sum_k Z_l(k,m)$ be the zero-electric projection in that magnetic background. Use the fixed-lattice coefficients of [flat-wilson (1)–(2)](../flat-wilson.md). Only $k\cdot m=0$ survives at polynomial order. For each of these nine choices the rank-two image $W_B$ projects isomorphically to $m^\perp$ on the spatial coordinates, since the spatial block itself has rank two. Its time component is a linear function $\alpha(c)$ of the spatial character $c\in m^\perp$. As k varies these are all nine linear functions. Indeed on a vector $c=B_{\rm sp}v$ the time component is $k\cdot v$, well-defined since the kernel is spanned by m. Write representatives $c_i\in\{0,1,-1\}$.

For each nonzero c and each allowed spatial integer momentum j set

$$
 E_{c,j}=2\operatorname{arsinh}\sqrt{\sum_i
       \sin^2\left(\frac{\pi(j_i+c_i/3)}{2n}\right)} .
$$

The product over temporal momenta in the determinant is $2(\cosh(lE_{c,j})-\cos(2\pi\alpha(c)/3))$. This follows by multiplication over the l roots of $z^l=\omega^{\alpha(c)}$ with $\omega=e^{2\pi i/3}$. Its reciprocal is

$$
    \frac{e^{-lE_{c,j}}}
    {(1-\omega^{\alpha(c)}e^{-lE_{c,j}})(1-\omega^{-\alpha(c)}e^{-lE_{c,j}})} .
$$

The factor three in the flat coefficient times the nine surviving terms divided by 27 makes the vacuum multiplicity exactly one. All normalization and vacuum-energy factors common per time-step cancel in the purity. The average over $\alpha$ keeps precisely those monomials with zero total character in $m^\perp$. Their coefficients are nonnegative.

There is always a nonzero c of Euclidean length at most $\sqrt2$ in $m^\perp$, by taking a coordinate vector on a zero component or canceling two nonzero components. Use the $j=0$ mode and its conjugate. For each of charges $c,-c$ there are two factors, one from each conjugate momentum. Thus four pairs survive electric projection, and

$$
  nE_{c,0}\le\pi\sqrt2/3,\qquad
  X_n:=\sum_{\rm excited}\exp(-nE)
      \ge4\exp(-2\pi\sqrt2/3)>0.20 .
$$

In these sums E is the total energy of a retained excitation and all multiplicities are included. Consequently

$$
 \lim_{\beta\to\infty}\frac{N_m(2n)}{N_m(n)^2}
       =\frac{1+X_{2n}}{(1+X_n)^2}
       \le\frac1{1+X_n}<\frac56 .
$$

The oscillators already obstruct the $19/20$ test in this ordered weak limit. The calculation does not exclude strong suppression in the physical interacting limit.

The same leading-coefficient obstruction to **doubling in time** holds on arbitrary rectangular spatial boxes all of whose sides are at least the initial time. If m has a zero component, one opposite pair of characters has norm one, so $X_n\ge4e^{-4\pi/3}$. Otherwise the three choices of two nonzero coordinates give three distinct opposite pairs of norm $\sqrt2$, and $X_n\ge12e^{-4\pi\sqrt2/3}>3/100$. These bounds use $n E_{c,0}\le2\pi|c|/3$. For $X_n\in[3/100,1]$ use $X_{2n}\le X_n^2$ to get a purity at most $(1+0.03^2)/(1.03)^2<0.95$. For larger $X_n$ the first-moment bound gives purity at most $1/2$. This uses the full neutral projection in the chosen magnetic sector, irrespective of its probability in any other ensemble.

For the same elementary entropy estimate with side ratio $\alpha>1$ and comparison $\alpha\log Z_n-\log Z_{\alpha n}$, let $\phi_\alpha(w)=\alpha\log(1+w)-\log(1+w^\alpha)$. At the small branch $w<1$ the power sum bound is $X_n\le w$. Indeed $X_{\alpha n}\le X_n$ gives $X_n\le e^{\phi_\alpha(w)/(\alpha-1)}-1<1$ since $\phi_\alpha(1)=(\alpha-1)\log2$; then use $X_{\alpha n}\le X_n^\alpha$. Growing the three transverse sides with the same entropy upper bound used in box-purity costs the factor

$$
       B_\alpha=
       \frac{\phi_\alpha(w)+w^\alpha(1-\alpha\log w)}
            {w\phi'_\alpha(w)} .
$$

Here the added term is the bound on the slope defect along the enlarged direction after its exchange with the short axis, from $\sum x_i\le w$, $\log(1+\sum x_i^\alpha)\le w^\alpha$, and $\sum x_i^\alpha\log(1/x_i)\le w^\alpha\log(1/w)$ when $(\alpha-1)\log(1/w)\ge1$. If that last condition fails, the valid upper bound on this entropy slope must still allow the single-state value and can only be larger than the optimistic expression. This argument tests the proposed enclosure, not all potential refinements. Writing $z=-\log w$, the optimistic closure $z>3 B_\alpha$ would require

$$
      z>3,\qquad (\alpha-1)z>\log4,
$$

by concavity of $\phi_\alpha$ on the branch and $B_\alpha\ge1+(z+1/\alpha)/(e^{(\alpha-1)z}-1)$. But the four neutral pairs with spatial periods $\alpha n$ force $z\le4\pi\sqrt2/(3\alpha)-\log4$. The requirement $z>3$ would imply $\alpha<1.351$, on which interval $(\alpha-1)(4\pi\sqrt2/(3\alpha)-\log4)$ is increasing and less than 1.06. This only assesses the smallness attainable from those leading coefficients, even granting the axis symmetry absent for one magnetic background.
