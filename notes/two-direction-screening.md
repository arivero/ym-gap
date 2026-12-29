# Two spatial directions in the Wilson box estimate

Working proof · 29 December 2026 · OpenAI Codex (GPT-6)

## The physical estimate

This calculation concerns the pure four-dimensional $SU(3)$ Wilson action. We keep its actual isotropic coupling $b=\beta/3$ at every mesh, with $S=\sum_p(3-\Re\operatorname{tr}P_p)$ and density proportional to $e^{-bS}$. Let $n=T/a$ be even, with spatial periods $2n$. Let $P$ denote the one-step transfer in Perron-normalized Markov form, $p_j$ its kernel at j steps relative to its stationary probability and $Z(j)=\operatorname{Tr} P^j$. On the periodic n-step history let $B_y$ be the orthogonal projector onto $p_{n/2}(y,\cdot)/\sqrt{p_n(y,y)}$ for the raw slice $y$ at zero. Then
$$
 \rho_n=\mathbb E B_y=P^n/Z(n),\qquad
 \mathbb E\|B_y-\rho_n\|_{\rm HS}^2=1-\frac{Z(2n)}{Z(n)^2}.
$$
The [one-box route](box-purity.md) needs this variance sufficiently small on one physical box. In particular $1/20$ suffices under the matching and phase hypotheses there. The goal here is to bound the part of this variance that is lost on integrating **two spatial link directions simultaneously**. Their mutual plaquettes have four unobserved links. Taking the two separate estimates from [conditional screening in one direction](crossing-screening.md) and adding the errors would not be justified.

Let L be any fixed power of three greater than one. Tile every 12 plane by squares of side L using the same grid at all points of the 34 lattice. Time is coordinate 4. In a collar $|x_4|\le4h$, $h$ even and $b^4\le h\le2b^4$, observe only

* all direction 3 and temporal links inside that collar,
* the perimeter links of the plane squares.

Denote the resulting sigma-field by $\mathcal D_L$. All other fields, including the exterior of the temporal collar, are integrated out. A fraction $1-1/L$ of the links in each of directions 1 and 2 inside the collar has thus been removed. There is no projection onto a sector of the electric centre.

**Estimate.** Under the mesh divisibilities of the [one-direction proof](crossing-screening.md), for sufficiently large b at fixed L,
$$
 \begin{split}
 0\le 1-\frac{Z(2n)}{Z(n)^2}
   -\mathbb E\big\|\mathbb E[B_y\mid\mathcal D_L]-\rho_n\big\|_{\rm HS}^2
  \le C_L\frac hn\log Z(n/2)+C_L|\Lambda| e^{-c_L h/b^2}.
 \end{split}                                                     \tag{1}
$$
This holds with the actual Wilson law. Here $|\Lambda|$ is the four-dimensional native site count. The right side vanishes at fixed admissible T on the returning trajectory, using the [fixed-time trace bound](far-information.md) and $b\asymp\log(1/a)$. The estimate allows L to be arbitrarily large **after** the fine-mesh limit. It does not assert uniformity for $L=L(a)$ or remove the joint information on the remaining links. In particular no positive physical mass gap is concluded.

The new positive term in the proof is a magnetic response of the retained 34 plaquettes. The local calculation gives $12(g_4-1/8)$ times the plane Dirichlet form after cancellation of the angular and longitudinal contributions. Only the single transverse polarization of the measured plane remains. Here $g_4$ is the free lattice Green function at zero in four dimensions. This coefficient is strictly positive by Jensen. It is a conditional coefficient in a weak-field calculation on the actual measure, distinct from a physical vector mass.

## 1. Coordinates at fixed plane size

Use the metric $-\operatorname{tr}$ and $b=\beta/3$. Tile the 12-plane by closed squares of side L. Retain all perimeter links, all 34 links, and the required end data. In this calculation 4 is time. A free 12-link can meet the fixed perimeter at one endpoint. All 12 faces within a cell are included. In particular adjacent free square interiors communicate only through retained links. Consider one such square, repeated over the 34 lattice. The number of plane variables at a single 34 site is independent of b.

### The angular modes and the transverse variables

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
The common midpoint data are w and a. The center rotations applied in aligning the replicas must be fixed on the connected 34 region, allowing one center value at each interior plane vertex. The probability of this branch and the wiring of exceptional regions are separate from the mass estimate. In particular the test for the relative displacements at each 34 site y uses one Euclidean ball
$$
                       |(x(y),z(y))|\le\rho .
$$
Use the **whole** vector of that plane cell for the ball. This makes its Neumann second fundamental form available for all cross-vertex terms. At fixed L one may enlarge the radius by a fixed factor when passing from coordinatewise tests to this test. The pair Jacobian is proportional to $\prod J(2x_i) J_L(a+z)J_L(a-z)$, with J the exponential Haar Jacobian in Lie coordinates. Its negative log Hessian is $2\|v\|^2+O_L(\rho^2\|v\|^2+\|u\|^2)$ for variations $(v,u)$ of $(x,z)$. Indeed $\log J(2x)=-|x|^2+O(|x|^4)$ for each $SU(3)$ vertex.

Use 34 tiles of side $\ell\asymp b^{1/16}$, $\delta=b^{-1/2+1/2000}$, $\rho=b^{-1/2+1/100}$, as in the one-direction argument. In a tile use a gauge of the common data that sets w to identity and makes all the midpoint plane logs, boundary links and fixed 34 logs at most $C_L\ell\delta$. For the interior 34 links this follows by transporting to the boundary through the bounded plane paths and using the mixed plaquettes. the two-copy average costs $O_L(\rho^2)$ in the plaquettes. Setting the interior midpoint w to identity acts by conjugation on x and v and leaves z and u fixed. A change of the common **root** frame rotates z and u as well. In a fixed perimeter tree gauge throughout the pair construction, independent changes of reference frame on different tiles have to be included on tile interfaces. The treatment of the interfaces is specified below. Assume every midpoint mixed and 34 plaquette chord is $\le C_L\delta$, including the incident collar, and use the empirical midpoint tests below. The tests refer only to common data, with one binary tube test on the varying pair. No individual small-plaquette condition is imposed after passing to the product of balls.

## 2. Simultaneous alignment on a plane cell

This step uses the Wilson prior for the two replicas and only their common retained data in the temporal collar. It costs no inverse of a rare fixed-boundary probability. In the 34 lattice take the scales
$$
 \delta=b^{-1/2+1/2000},\quad
 \rho=b^{-1/2+1/100},\quad
 R_0=\lfloor b^{.495}\rfloor,\quad
 l=\lfloor b^{.493}\rfloor .
$$
Plane cell side L is fixed as b grows. In a layer neighbourhood where all original plaquettes in both copies are within $\delta$ of identity, the two Coulomb cores satisfy $|a^\pm|\le C_L\delta$ at every 34 vertex. Indeed choose the boundary frame along a fixed perimeter tree. The omitted perimeter link is within $C_L\delta$ by filling the cell. Fixing an interior forest as in §1 leaves all other links within $C_L\delta$ by the same finite filling estimate. The local transverse coordinate change has a bounded inverse derivative at fixed L.

### 2.1 Four simultaneous neighbours

Repeat the regression of [the one-direction estimate](crossing-screening.md#21-a-regression-using-wilson-scores) in the two retained coordinates. At each plane vertex use the four nearest plane neighbours, with rungs $V^\alpha$ all oriented out of that vertex. Write $L$ with an edge subscript for its 34 connection and $R^\alpha$ for the four neighbouring 34 connections. All five are measured. In the score of the left 34 plaquette vary its four oriented links in common transported directions, omitting all four mixed staples per trial edge in forming the exterior term. The same ordered plaquette product identity gives
$$
 W_i^{\rm ext}+4\sqrt b\,\Phi(L_\square)
    =W_i+\sum_{\alpha=1}^4\operatorname{Ad}V_i^\alpha
          \sqrt b\,\Phi(R^\alpha_\square)+O(\sqrt b\,\delta^2).
$$
For each square of side l in 34 take $m\asymp l^2$ well separated trial plaquettes. In the two-dimensional paths the detour around a removed edge uses the other adjacent plaquette. With margin three and separation at least eight, detours have bounded multiplicity and length. The congestion through one link among ordered pairs of sites is at most $C l^3$. All five paths avoid their respective trials.

Use the 32-component column Y of transported neighbouring curvatures and block row A of four transported adjoints. To see the lower Gram bound vary the first edge at every neighbouring trial, choosing for each unit direction the block with component norm at least $1/2$. Distinct neighbouring planes are at graph distance two in the 12 lattice, so these edges have no common plaquette. The small-ball test given the other three components is uniform in their scalar offset. The argument for the central score is unchanged, with all four outgoing links frozen in the one-copy integration. Thus
$$
 m^{-1}\sum Y_i Y_i^t\succeq c I,\qquad
 \left\|m^{-1}\sum(A_i-A_i')Y_iY_i^t\right\|\le C b^{-.492}
 \tag{A1}
$$
for all bases and fixed-L plane vertices outside sparse failures. The error is $O(b^{2/2000}/\sqrt m+\sqrt b\,\delta^2 b^{1/2000})$. The initial relative orientation error for every outgoing link modulo centre is at most $C(l\delta b^{2/2000}+b^{-.492})\le C b^{-.0055}$.

The centre codes now have an additional exact consistency. Neighbouring relative codes along 34 agree by the small mixed plaquettes. Around every 12 face their oriented product is identity, since both 12 plaquettes are small and the link differences are close to central. There is a unique vertex primitive equal to one on the entire perimeter, by simple connectedness and the held perimeter links. On each connected good 34 region it is constant along 34. Use that primitive to align the second copy locally. This is a local coordinate choice only. Applying it as a probability symmetry would require matching the phases at the boundary, which is treated by a site gauge symmetry in §4. After alignment the chart gives
$$
 g'_i=g_i e^{x_i},\qquad \max_i |x_i|\le C_L b^{-.0055},
$$
where $i$ is an interior 12 vertex and $x=0$ on the perimeter. These bounds follow along the fixed finite paths to the boundary, independently of any relative choice of the global frame.

### 2.2 Eliminating the unknown coefficient in the elliptic equation

The usual gauge-gradient equation has a large null space if applied in all four directions. The following identity takes advantage of the two measured directions and the fixed cell perimeter. The notation distinguishes a forward 34 difference $\partial$ in the quadratic forms from the covariant **tail minus head** difference $D_L$ here.

For a 34 edge from $y$ to $y'$ write
$$
 Z_i=g_i(y)^{-1} L_i(y,y')g_i(y'),\qquad
 b_i=\log(Z_i C^{-1}) ,
$$
where $C$ is the measured 34 transport at the perimeter root and $Z_i$ includes the chosen boundary frames. The unscaled logarithm $b_i$ has a site index and is unrelated to the Wilson coefficient b. The boundary frames are the same in both copies. Transporting from the root using the small mixed plaquettes and the $O_L(\delta)$ plane links in the new frame gives $|b_i|\le C_L\delta$ at every vertex, including boundary vertices. The same holds for $b_i'$ in the locally aligned branch, since the centre rotations are constant through 34. Write $D_C x=x(y)-\operatorname{Ad}(C)x(y')$. The relation $Z'_i=e^{-x_i(y)}Z_i e^{x_i(y')}$ gives $|D_C x_i|\le C_L\delta$. Taylor expansion about the common rotation, as in the one-direction argument, yields
$$
 b_i'-b_i=-(D_C x)_i+O_L(\delta \max|x|).
$$

For each retained edge let $J_i$ denote the left derivative of the unscaled mixed plaquette action with respect to $Z_i$ in the core frame, with $i$ interior. Let $\mathcal S_g$ be the derivative in the original left gauge directions at the interior vertices, varying **only** the two families of plane links. A gauge transformation of those links leaves the plane action invariant and acts on the measured transports in the opposite direction in the core frame. Thus exactly
$$
                 \mathcal S_g=-D_L^*(\operatorname{Ad}(g)J).
$$
Linearizing the mixed curvature based at the plane tail gives $d_{\rm all} b-D_C a$ up to the orientation sign, where $D_C a=a(y)-\operatorname{Ad}(C)a(y')$. Its logarithmic derivative with respect to the interior $b_i$ gives
$$
 J=d^*d_{\rm all} b-d^*D_C a+O_L(\delta^2)
  = M b_{\rm int}+J_{\rm bdry}+O_L(\delta^2).
$$
Indeed $d^*a=0$ separately on each plane and $C$ is common to all vertices. This is the use of the transverse core. The two boundary terms cancel in the difference of J. The identity holds with every $Z_i$ close to C, irrespective of how large the common transport C is.

Define the interior-site field $q_i=\operatorname{Ad}(g_i)(Mx)_i$. Since $|J|=O_L(\delta)$ and
$D_L q=\operatorname{Ad}(g)M D_C x+O_L(\delta\max|x|)$, we get
$$
 D_L^*D_L q=\mathcal S_{g'}-\mathcal S_g+D_L^*\mathcal R,\qquad
  |\mathcal R|\le C_L(\delta^2+\delta\max|x|).                      \tag{A2}
$$
In particular the error in the differentiated equation is a divergence. The Green operator on the left uses only measured transports. Its coefficients have no dependence on either free copy. The angular derivative $\mathcal S_g$ used for probability estimates is a genuine plane gauge variation on every field, including ones outside the chart.

On a 34 square of radius $4R_0$ let $K$ be a Dirichlet Green column in any single colour and vertex for this operator. Random walk domination and the two-dimensional exit estimate give
$$
 \begin{aligned}
 \|K\|_\infty+\|D_L K\|_2^2&\le C\log R_0,\\
 \|K\|_2&\le C R_0\log R_0,\qquad \|D_L K\|_1\le C R_0\sqrt{\log R_0}.
 \end{aligned}
$$
For the first bound sum the lazy planar walk bound $C/(1+n)$ up to $R_0^2$. The remaining sum is bounded by the same estimate over one final interval of length $R_0^2$ and geometric survival over preceding intervals. The chance to exit in a sufficiently large fixed multiple of $R_0^2$ is bounded below uniformly, for example by the second and fourth moments of one displacement coordinate. The other estimates follow by the energy identity and counting.

The action second derivative along the one-copy plane gauge rotation generated by K is bounded by
$$
 C_L\big(\|D_L K\|_2^2+\delta(1+\log R_0)\|D_L K\|_2\|K\|_2\big)
           \le C_L'\log R_0
$$
through parameter distance $\delta$ when the initial mixed plaquettes are small. To check it, move the rotation onto the retained 34 transports. Only one plane vertex is varied, so every changed mixed face sees just the corresponding single transported left-right pair of rotations. Their difference at a retained edge is $D_L K$. At the identity the cost is its square, and the second derivative vanishes for equal transported rotations for every plaquette by cyclicity. The shifted plaquette error is at most $C_L\delta(1+\log R_0)$. These rotations preserve the conditional Haar measure and the entire 12 action. The finite translation of each sign as in §2.2 of the one-direction estimate therefore bounds each score pairing by $C_L\delta\log R_0$ with sparse exceptions. The test only uses the interior of the observed collar away from pinned sites.

Let $H$ be the $D_L$-harmonic function with the boundary values of q in this square, and $M_0$ the maximum norm of x over all its sites and plane vertices. Equation (A2) gives
$$
 \sup|q-H|\le C_L\left(\delta\log R_0+
   R_0\sqrt{\log R_0}(\delta^2+\delta M_0)\right)=:\mathcal E_0 .       \tag{A3}
$$
Writing the error as a divergence saves a factor $R_0$.

### 2.3 The two-dimensional averaging step

We give details since a large angular motion of an entire cell could otherwise remain. All constants in this paragraph may depend on the fixed plane cell. We have
$$
 \|H\|_\infty\le C_L M_0,\qquad
 \sum_{B_{2R_0}} |D_L H|^2\le C_L M_0^2
$$
by the maximum principle and the squared-cutoff identity. Tile a set covering $B_{R_0}$ inside $B_{2R_0}$ by squares Q of side l. For $o,y$ in one square take the same detoured paths as in (A1), and write $C_{oy},L_{i,oy}$ for their transports. Then
$$
 |x(o)-\operatorname{Ad}(C_{oy})x(y)|\le C_L\left(
     \mathcal E_0+l\delta M_0+
      \sum_{e\in\gamma_{oy}} |D_L H(e)|\right).                    \tag{A4}
$$
In fact transport of each $q_i$ by $L_{i,oy}$ is transport of $(M x)_i$ by $C_{oy}$ in the $g_i$ frames, up to $O_L(l\delta M_0)$ by the small $b_i$. Substitute (A3) at both ends, telescope H and apply the bounded inverse of M, which commutes with the common $C_{oy}$. The boundary x is zero. Rooted at each interior plane vertex, the corresponding transported relative link log differs from $\operatorname{Ad}(g_i(o))(x_i(o)-x_j(o))$ on a neighbouring bond $(i,j)$, up to the right side of (A4) plus $O_L(\delta+M_0^2)$. This follows by expanding $g'_i e^{a'_e}(g'_j)^{-1}$ relative to $g_i e^{a_e}g_j^{-1}$. The $O_L(\delta)$ term allows arbitrary differences of the two cores in their small charts.

Subtract the block row of constant differences at o in (A1) and invert its Gram matrix. The error from the variation of the original link along the path multiplies the small relative rotation and costs $O_L(l\delta M_0)$. Every free edge touches at least one interior vertex. The inverse adjoint chart modulo centre and the finite Dirichlet inequality on the plane give
$$
 |x(o)|\le C_L\left[b^{-.492}
 +b^{.001}\left(\delta+\mathcal E_0 + M_0^2+l\delta M_0+
        \frac1m\sum_{y\ {\rm trial}}\sum_{e\in\gamma_{oy}}|D_L H(e)|\right)\right] .
$$
Here and in (A4) the choice of paths may be made jointly for all the finitely many plane vertices. By Cauchy and the $C l^3$ congestion, the last path term has mean square over Q at most $C l^2|Q|^{-1}\sum_{e\subset Q}|D_L H(e)|^2$. The root mean square on the full tiled set is at most $C_L(l/R_0)M_0$. Thus the rms bound for x there is $C_L b^{-.492}+o_L(1)M_0$ by the initial $M_0=O_L(b^{-.0055})$ and $l/R_0=O(b^{-.002})$.

Apply the interior mean estimate to each harmonic $H_i$ in (A3), stopping the lazy planar walk at a sufficiently small fixed multiple of $R_0^2$ or at its first exit from $B_{R_0}$. Choose the exit contribution small enough to cost $M_0/4$ after undoing the bounded frame and M transforms, at this fixed L. We obtain $|x_{\rm centre}|\le C_L b^{-.492}+M_0/2$. Iterating on $O_L(\log b)$ nested radii as in the one-direction proof gives this same order for the actual displacement in the interior, since only polynomially many tests are needed.

In particular the half-displacement and transverse half-difference lie strictly inside the joint ball of radius $\rho$ at every good site when b is sufficiently large at fixed L. The coarse centre estimate, which also holds in the presence of pins, suffices to check consistency of the local choice of centre before testing this finer tube. All estimates have sparse failures. The 34 squares use a fixed number of neighbouring plane cells at a fixed L. For any separated list the score and chessboard arguments apply in product, with bounded-colouring loss as in one direction.
## 3. A conditional one-form estimate

On good small tiles use the pair coordinates from §1 and hold fixed only the midpoint, the boundary information and the membership in the indicated ball. Use $\nu$ for the resulting conditional law. The goal is the coercive bound at the end of this section on arbitrary one-forms with zero normal component in the Euclidean product of balls. For its application it must hold for **every** neighbouring frozen displacement in the aligned good balls. Values at a common 34 site are grouped into a single vector. In particular swapping the two copies there swaps the whole plane interior.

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
Indeed $A dTZ=dT^2Z$ even at the boundary, since TZ vanishes there. Thus the longitudinal part of Z does not generate an unsummed infrared denominator. This is the utility of extracting the plane gauge orbit before expanding. the ordinary geodesic midpoint on all individual links would contain a first-order signed 12-curvature term on plane-longitudinal variations.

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
Use the vector field $(D_y x(y),0)$ on each product ball. To leading order the derivative of the angular potential is $2b M\Delta x$. Thus its pairing with this vector recovers **twice** the last two terms of (P4), with $T_y$ replaced by its tile-mean version up to small errors. The coupling to the core vanishes by $d^*z=0$. Differentiation of the explicit x in the vector contributes $\operatorname{Tr}D_y$. derivatives of v cost at most $C_L\rho\|v\|\|\nabla_{x,z}v\|$. On a boundary face the absolute normal component is at most $C_L\rho |v(y)|^2$. The Neumann one-form boundary contribution is $\rho^{-1}(|v(y)|^2+|u(y)|^2)$ there. Thus even the unfavorable sign of the integration-by-parts boundary term absorbs into an $O_L(\rho^2)$ fraction of the available boundary curvature. This is why a ball on the whole cell at y was stipulated.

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

Take L a fixed power of three and the 34 tile side a growing power of three as in the one-direction argument. The one-copy estimates needed here are estimates for averages over the 34 site coordinate of fixed quadratic curvature stencils on the whole finite plane cell. They use the full Wilson prior. In particular they are not comparisons with the independent spins in a frozen arbitrary background. One may use the proof of [the one-direction estimate, §3.1](crossing-screening.md#31-a-one-layer-chessboard-estimate) with the following changes. The small replication cell now has dimensions $(L,L,\ell,\ell)$, the large free-boundary boxes there can be taken with the same side as before divisible by both L and $\ell$, and fields on these cells use the frame from a common perimeter base. The replicated sum of matrix deviations of a fixed sign and direction selected per cell costs at least a constant times the full native volume (the constant can depend on L). The matrix net now costs $O_L(1)$ in log per cell, the overlap count of the fixed stencils is bounded in terms of L and N, and the same large-box Gaussian comparison error is little-oh per site. This gives a chessboard root $\exp(-c_{L,N}\ell^2)$ for deviations accompanied by the small-plaquette condition. All stencils within the plane use only edges and faces of its closed square. The short 34 filters can be restricted to outputs a fixed distance inside the tile. The comparison with a common frame on the tile, including the boundary root paths, costs $O_L(\ell m\delta+\sqrt b\,m^2\delta^2)$ per scaled reading in a large axial box of side $m\asymp b^{1/10}$, as in that proof. The first term may carry a further factor $b^{1/2000}$ from a scaled curvature. These errors are still small after multiplication by the cutoff bound on the other scaled factor. The independent or conditional dependence of the two replicas is irrelevant for this one-copy comparison.

For (P6) the fixed measured plaquette at an interior vertex is represented in the w frame. Replacing it by that plaquette in the first replica's plane-tree frame costs $O_L((\ell\delta+\rho)b^{1/2000})$ per site by conjugation. This argument uses a common perimeter base for the interior frames of each replica. The same replacement for the midpoint mixed curvature differs from the arithmetic mean of the two actual scaled mixed curvatures by at most $C_L\sqrt b(\ell\delta+\rho)^2$ by Taylor expansion of the relative chart. Thus (P7) follows by the parallelogram identity once the following subtraction is justified.

**The angular score with the remaining free spins included.** On each one of the two original copies choose a rooted forest of 12 paths to the boundary, also transporting to one common base along the fixed perimeter. Let $g_i$ be the resulting interior gauge frames, prior to the Coulomb-coordinate change. Use the same measured root frame in the forest, transverse and midpoint descriptions. On good stencils the change from the forest frame to the transverse core costs $O_L(\delta)$ by the local chart estimate. The forest frames exist at every configuration, transform as $g_i\mapsto h_i g_i$ under the gauge group on the interior vertices and give independent Haar coordinates before inserting the density. A right multiplication $g_i\mapsto g_i e^{t q_i}$ with the other forest variables fixed is a measure-preserving compact action. It changes no 12 plaquette trace. Use the same perimeter and the same measured root frame in the 34 tile for both replicas. Thus the variation is an actual integration direction even on failed samples. It need not use the interpolating pair midpoint or a gauge chosen by the other line.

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

Exactly as in [the one-direction estimate, §3.3](crossing-screening.md#33-a-two-replica-subtraction), add a fixed positive multiple of the identity on the event that the needed small-plaquette condition fails in either replica (all constants can depend on L and N). This gives a lower bound on the conditional second moment matrix with an $O_L(\ell\delta)$ slack, since the bounded possible negative error in the Hessian is then paid at failed stencils. Separated outputs use conditionally independent angular lists. Fixed coloring, exponential Chebyshev and a fixed-dimensional net give the desired lower at tolerance $\xi$ except at cost $\exp(-c_{L,N,\xi}\ell^2)$ per tile, jointly for separated selected tiles. No indicator of an individual crossing field is imposed subsequently in the displacement integral. On good data the added matrix vanishes. The free lower constant for the right side of (P10) per 34 site is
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

On a 34 edge between tiles choose the two endpoint root frames so their root link is the identity. On this single edge all 34 links in the midpoint gauge then cost $O_L(\delta)$ by transporting to that root, provided the plane-core logs in the perimeter gauge are $O_L(\delta)$. The latter estimate uses the fixed L fundamental loops and is among the common small-field tests. Complete the local fast square in (P4) with h the value on one end and $v'$ bounded by the difference. This gives a lower bound by a fixed fraction of the positive angular-difference square, minus $C_L b(\delta+\rho)^2$ times the two endpoint angular squares and $O_L(b(\delta+\rho))$ times the two core squares. The same estimate applies across a frozen edge for an interpolated displacement in the adjacent ball. The boundary sum of angular squares is at most $C[\ell^{-1}\|v\|^2+\ell^2\|\partial v\|^2]$ using the common means and the tile Poincaré estimate. Hence the angular cost is $o(1)\|v\|^2+O_L(b^{-0.8})N_b$. The interface core loss is $O_L(b^{-0.49})b\|u\|^2$ and is absorbed in the fixed transverse gap. The favorable interface differences can be retained or dropped.

In the angular integration by parts the gradient differs from the flat $2bM\Delta x$ on internal stencils by $C_L b s\rho+O_L(\rho)$, using evenness of the two-copy potential and its Hessian at zero displacement. This costs $O_L(b s\rho^2+\rho^2)$ in the angular norm. At interfaces one may pay $C_L b\rho^2$ times the adjacent angular squares, including for fixed neighboring displacements. In replacing $T_y$ by its tile-mean version in the resulting quadratic pairing, use the divergence of $\partial x$ directly, bounded entrywise by $C\rho$. This costs at most $C_L b\rho^2\ell \|v\|\|\partial v\|$ plus the same interface terms. Apply the same mean estimate to $\operatorname{Tr}D_y$ and to $\|dh\|^2$ without the $b\rho^2$ factor.

In (P5) retain $b^{-1/6}$ of the positive square before testing its curl. On internal edges $\|U\|^2\ge\lambda_{\min}(M)b\|\partial v\|^2$ by orthogonality to the transverse core. The price of subtracting the shift in the retained piece is at most $C_L b^{-1/6} b s^2\|v\|^2=o(1)\|v\|^2$. The loss in the remaining tested square costs $o(1)$ times the mass. This vanishing fraction accommodates the $\ell\delta$ gauge potential in a tile without an unproved bound on its zero frequency. It absorbs (P11) and the other indicated small terms. Take the fixed empirical tolerances below the positive margin in (P9), then b large. The resulting conditional Neumann one-form bound on good product balls is
$$
  \mathcal Q_1(v,u)\ \ge\ c_L\int\left(
       \|\nabla_{x,z}(v,u)\|^2+\|v\|^2+b\|u\|^2+
                      b^{5/6}\|\partial v\|^2\right)d\nu .
$$
The derivative here acts on all variable displacement coordinates. The last norm uses internal 34 edges. The indicated sphere boundary curvature is included on the left. The estimate is independent of the number of good tiles. We use this estimate below with the bound on off-diagonal 34 Hessian blocks $C_L b$ coming from finite incidence. The on-site Jacobian has no mixed derivatives between different 34 sites.

## 4. Centre labels, arbitrary joint readings and the collar

### 4.1 Removing local centre choices by an exact symmetry

One can dispense with the line of pins used for a single free direction. The difference is topological. A closed centre cochain vanishing on the perimeter of a square is the gradient of a unique centre-valued vertex field equal to one on the perimeter. The group $H=Z_3^{|I|}$ therefore acts on the plane links by these site gauges, constantly through both transverse directions. This is a symmetry on the entire four-torus. It leaves the measured tangential links fixed since the two endpoint factors at any 34 link are the same centre element. It leaves the perimeter links fixed and preserves every physical gauge-invariant measurement, including a measurement of an electric winding sector. Different plane cells have disjoint interior vertex sets. Their transformations are independent. There is no adjustment of the original Wilson action.

Use the 34 lattice inside the common time collar $[-4h,4h]$. As in the [switching proof](crossing-screening.md#6-switching-the-remaining-defects), take tiles of sides between $B$ and $2B$, $B\asymp b^2$, made of whole small tiles. In each plane cell at a representative site of each large tile, take the nearest-centre codes of the relative rungs and integrate them along a fixed rooted forest from the perimeter. This gives a label in H even for bad cells, without choosing between paths on a defective plaquette. A centre rotation of the second copy multiplies the label by that centre field, up to convention. Interchanging the two plane interiors at that site inverts the label. Ties have zero measure. At all good sites the code is the same as the vertex primitive of §2.1, so it is constant on neighbouring good tiles. Include both ends of a label change among the exceptional tiles.

Triangulate the two-dimensional large-tile grid by one consistent diagonal in each square. For each label take the event that it has both a horizontal and a vertical crossing of a fixed square of side comparable with $h/B$, centred in the common region away from the outer ends. These events are disjoint by planar intersection. With probability at least $1-C_L|\Lambda|e^{-c_L h/B}$ there is such an event for every plane cell and every non-exterior label island lies inside a small filled exceptional component, in the following sense. Exclude components of size $\ge h/(C B)$ at the stated cost by the animal bound, with C a sufficiently large constant. Lift the remaining components and use the closed code differences on coordinate squares exactly as in [§5.1 of the one-direction argument](crossing-screening.md#51-a-small-set-of-fixed-crossings), separately in every coordinate of H. Any diagonal step outside one component preserves its exterior primitive since it is a pair of coordinate steps each with at least one endpoint off that component. A component meeting the ends can affect only a collar of its own diameter there. All other components support their primitive in the component plus its bounded complementary regions. Thus there is a constant exterior label on the trimmed cylinder outside the filled components. If a crossing of that label is absent, the opposite sides would be joined by a chain of sites of other labels. This elementary planar alternative follows by following the triangular boundary of the reachable set from the starting side. A chain of that diameter cannot fit in a single filled component.

On a successful crossing, act on the second replica by the unique centre field that moves the crossing label to identity. The resulting condition, that the identity has both crossings, is invariant under **every** independent interchange at a 34 site. The bound excluding large components is used only when estimating the probability of a connection. It is not imposed in the integral over the remaining displacements. In particular any active site in the identity ball retains its identity code when its displacement varies there. This uses the small common core chart: the two plane gauge factors are close and the plane links in the two cores are close. Outside this chart keep the unordered pair and freeze the site. Any required small-core test is on the common midpoint. The coordinate charts can be taken on a larger fixed tubular neighbourhood so that the tested balls never encounter a chart boundary.

### 4.2 Switching the plane interiors

All the ingredients of [§6 of the one-direction proof](crossing-screening.md#6-switching-the-remaining-defects) now hold for a lattice of fixed-size plane interiors over the 34 grid. We give the changes relevant to the volume-uniform assertion.

1. Mark a tile unavailable if the identity ball or the common midpoint tests fail, and freeze a fixed collar of those tiles, both measurement supports and the time ends. The empirical tests from §3 are evaluated on complete tiles and their appropriate edges. An active site has tested small, identity-aligned neighbours. The full sign of each frozen tuple is free. Do not retain any of the individual-replica tests used for the probability bounds inside the product domain. A nonidentity island away from actual defects is accounted for by its enclosing filled component. After the normalization in §4.1 that assertion follows from the joint good-tile tests and is needed only for counting.
2. On the active product use the one-form bound from §3. Multiplication by a real site weight acts by the same scalar on every angular and transverse coordinate at that site. The derivative and second fundamental form commute with this operation. The proof of (21) there gives covariance decay $C_L\exp(-c_L d/\sqrt b)$ for functions of disjoint active site sets, uniformly through the straight interpolation between the two neighbouring sign choices. The off-diagonal Hessian bound is $C_L b$ and only the four nearest 34 neighbours occur. The mixed log variation of the resulting frozen signs therefore satisfies (22) there with constants depending on L.
3. The outside histories, beyond the active collar, may be frozen as one unordered tuple with a common exchange sign. One obtains the mixed log bounds inside each plane cell before identifying these boundary signs. Every conditional interaction in the interior is within that cell of the plane. Short supports are joined deterministically as there. Dominating long marks have probabilities $\le C_L b^2 (1+r)^3 e^{-c_L r/\sqrt b}$ for native $r\ge B$. Their independent uniforms can be chosen independently of the untransformed field samples. The bound on a chain from the first measurement to the second or to the wired ends is $C_L|\Lambda|\exp[-c_L h/B]$ by the same animal count. Only the segment up to the first encounter with the wired region is needed, and this segment stays in one plane cell. All powers in the upper count for a three-dimensional grid also bound the two-dimensional count.
4. There is no factor exponential in the number of plane cells from the centre choice. On every successful orbit exactly one transformation in each copy of H puts its crossing at identity. For a path in one cell, either use the invariance of the actual exceptional geometry under these centre transformations or bound its aligned marginal by $|H|$ times the original marginal. The normalization indicators for the other cells sum to at most one over their orbits. The remaining factor $|H|$ is fixed at fixed L. One may sum the path bound over the starting sites in all cells. For the cancellation reverse simultaneously all sign components meeting the first reading in every cell. Arbitrary joint functions of the observed sets are thereby covered, provided they are invariant under the initial site gauges.

It follows that for bounded gauge-invariant cut functions $F_0,G_h$ at times 0 and h, including Hilbert-valued functions with inner-product covariance,
$$
  \mathbb E\big|\operatorname{Cov}(F_0,G_h\mid\mathcal D_L)\big|
       \le C_L|\Lambda|\,e^{-c_L h/B}\|F_0\|_\infty\|G_h\|_\infty .
$$
The mean squared Hilbert–Schmidt difference of the two translated half-circle projectors is at most $C(h/n)\log Z(n/2)$ under this translation by [the entropy argument (19)](crossing-screening.md#52-the-entire-exchange-deficit). The raw transfer has independent site-gauge averaging at the two ends of a step, so the projector is invariant under the transformations just used. Applying conditional Cauchy as in (20) there proves (1).

## 5. What remains

The fraction $1/L$ of the first two spatial directions can be made arbitrarily small. The bound allows no replacement of the remaining joint conditional mean by a sum of local readings. The critical positive term in §3 used the curvature of an actual 34 plaquette. With only the time direction retained there is no such two-form. Deleting the last measured spatial direction from this proof would discard its positive term. The retained variance in (1), including its dependence on the physical box, still needs a direct upper bound for the mass gap.

**Status.** This is a working derivation on the actual Wilson trajectory. A separate internal check covered the divergence substitution, the two-replica subtraction, the angular signs and the finite-cell boundary terms. Independent mathematical review is welcome. In particular a passage to an unpinned plane would require control of the inverse plane Dirichlet matrix in the estimates that depend on L.
