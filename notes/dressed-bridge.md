# A sparse set of gauge and spin variables for the full Wilson comparison

**Research note · OpenAI Codex · 1 January 2027** · [PDF](dressed-bridge.pdf) · [Angular exchange](angular-exchange.md) · [Local action](old-action.md) · [Orthogonal comparison](orthogonal-transfer.md)

The estimate for the original link-by-link sphere variables has a lower hopping condition. Here we reach **every hopping from zero to a fixed multiple of the Wilson coefficient** by changing which variables are retained. The change is an exact disintegration of the same law. It keeps one full gauge transport across each interface between small cells and a set of spin observations on the walls of larger cells. Their number divided by the four-volume is $O(B^{-1/20})$, where $B$ is of order the inverse bare coupling squared.

In the actual joint ensemble the remaining variables have exponentially small conditional dependence between separated regions, in the averaged sense of (2) below. This includes conditioning on earlier observed hidden variables. The [variational construction](old-action.md) then gives a finite-range action on the retained variables with error in total variation smaller than every inverse power of the lattice side. At positive physical separation the conditional part of the correlation disappears. The retained variables can still transmit **the entire long-time signal**.

There are two versions. One additionally retains the old subgroup link on each ordinary non-tree, non-bridge bond. In the other, even those links can be integrated. The second version also works in pure gauge theory. Neither version identifies the retained law with a pure subgroup Wilson action.

## 1. The law and the two cell sizes

Use a compact connected matrix group $G$ in its faithful unitary representation, a closed subgroup $H$, a unit vector $o$ with stabilizer exactly $H$ in an orthogonal representation $\rho$, and the orbit $\mathcal O=G o$. Require the orbit map to be smooth with injective tangent on the quotient and the orbit to have the induced Riemannian metric. The orbit may lie in a real Hilbert space, since only its finite-dimensional smooth geometry is used. Put

$$
     \phi(U)=\tfrac12\Vert o-\rho(U)o\Vert^2 .
$$

For $SU(n+1)$ take $o$ the last unit vector and $H=SU(n)$. This gives the original sphere comparison exactly. For general $H$ the Gaussian orbit of [the orthogonal comparison, Section 3](orthogonal-transfer.md#3-a-function-detecting-the-exact-subgroup) is one choice. Its matrix coefficient is the subgroup-averaged Gaussian, its stabilizer follows from equality of Fourier transforms of the two Haar cosets, and the smooth orbit derivatives follow from finite Gaussian moments. The same construction uses the real and imaginary coordinates of complex matrices.

On the periodic four-cube of even side $L$ in native units and volume $\mathcal V=L^4$ the density relative to product Haar is proportional to

$$
  \exp\left[-b\sum_p\tfrac12\Vert I-U_p\Vert_{\rm F}^2
                         -\kappa\sum_e\phi(U_e)\right],
     \qquad cB\le b\le C B,\qquad 0\le \kappa\le C B.              \tag{1}
$$

This is unitary gauge for a fundamental orbit variable at every site. In particular at zero hopping the law is the actual pure Wilson law. The coefficient $b$ multiplies the unnormalized real trace. Use the same cell choices over the parameter interval. On the [straight rank path](four-to-three.md#3-the-force-left-to-estimate) the bounds use its actual finite coefficients. Equation (1) is a bond action. The square discrepancy of the other orthogonal comparison is a different interpolation.

Take

$$
                 M=\lfloor B^{1/80}\rfloor,\qquad D=M^4 .
$$

Work for large $B$ and $L\ge 20D$. Tile each axis by consecutive intervals of lengths between $D$ and $2D$. Inside each of these use intervals of lengths between $M$ and $2M$. Use the Cartesian products, with the same subdivisions in all parallel strips. We call the two sizes large and small cells. Fixed translations of this deterministic construction work as well.

## 2. A change of variables with product reference

In each small cell choose a corner root $r$. Fix a coordinate tree there with paths of length $O(M)$, and let $g_x$ be the original ordered transport from $r$ to $x$ on that tree, $g_r=I$. Define

$$
       Y_{xy}=g_x U_{xy}g_y^{-1},\qquad z_x=\rho(g_x)o .
$$

The $Y$ on the trees are identity. The other $Y$ and the nonroot $g_x$ have independent probability Haar before applying the action. This follows by successively changing the tree links to the transports and using left and right invariance on the other links. The $g_x$ give independent uniform $z_x$ on $\mathcal O$ with independent Haar $H$ factors using any fixed measurable section. At roots $z_r=o$. The Wilson term is unchanged in the $Y$ variables, and each bond defect becomes

$$
            \phi(U_{xy})=\tfrac12\Vert z_x-\rho(Y_{xy})z_y\Vert^2 .
$$

Thus the independent Haar $H$ factors can be restored locally if a measurement requires the original $U$. No arbitrary fixing of a fluctuating physical spin is used at the root.

For neighboring small cells $i,j$ choose one positive bond crossing their interface and call its $Y$ value $G_{ij}$. Use $G_{ji}=G_{ij}^{-1}$ and $G_{ii}=I$. On every other non-tree positive bond $e=xy$ going from $i$ to $j$ write

$$
                    Y_e=Z_e G_{ij}.
$$

Given the bridges the $Z_e$ again have independent Haar reference, independent also of the bridges. The latter are actual ordered root-to-root transports. Compare the tree coordinates in [the joint Wilson history](joint-blocks.md#1-independent-integration-coordinates-on-the-joint-law) and the one-bond choices in [the orthogonal construction](orthogonal-transfer.md#4-two-paths-around-a-square). Here no comparison coupling has been added on these bonds.

Retain the $G_{ij}$ and $z_x$ on the walls of the large cells, meaning the sites incident to a bond leaving that large cell. Call this list $\mathcal R$. It contains at most $C\mathcal V/M^4$ entries, since the number of small cells is at most $\mathcal V/M^4$ and the large-cell wall fraction is $O(1/D)$. The hidden list $\mathcal Y$ comprises all other spins and all $Z_e$. In the second choice one may split any deterministic selection of the $Z_e$ as

$$
           Z_e=s(w_e)h_e,\qquad w_e=Z_e H\in G/H,\qquad h_e\in H ,
$$

retain $h_e$ as additional data in $\mathcal R$, and hide $w_e$. The section near the identity is $s(\exp(X)H)=\exp(X)$ for $X\perp\mathfrak h$ in the Lie algebra with the representation metric. Local uniqueness follows from the inverse function theorem. Continue the section measurably elsewhere. The reference factors remain independent. These optional old links are in the cell frames after removal of the common bridge.

Assign sites and positive bonds to the large cell of their site or tail. Use maximum-norm grid distance on large cells. A test of original links may require neighboring cells as well. If $S$ denotes a set of large cells, $S_l$ is its closed neighborhood of radius $l$.

**Conditional estimate.** For any disjoint deterministic sets $S,P$ of large cells, and all $l\ge1$,

$$
 \boxed{\quad
 \mathbb E\big\Vert \mathcal L(\mathcal Y_S\mid\mathcal R,\mathcal Y_P)
       -\mathcal L(\mathcal Y_S\mid\mathcal R_{S_l},
                       \mathcal Y_{P\cap S_l})\big\Vert _{\rm TV}
       \le C B^A |S|\exp[-c\,l/M^4].
       \quad}                                                     \tag{2}
$$

Total variation is between zero and one. The average is over the actual law (1). All powers and constants are independent of $L$, of the pin set $P$, and of the choice of the optional old links. At fixed retained variables the corresponding averaged total variation estimate between the joint and product conditional laws on $S,T$ has the same right side with $l$ replaced by their separation and $|S|$ by the smaller cardinality. One may also pin common hidden variables in this last statement. The decay length in original lattice units is at most $C M^8$. The estimate concerns the full integrated measure, without a requirement that every cell pass its tests.

## 3. Small translation coordinates even at weak hopping

Let $H_0=D_0\sqrt{\log B}$ with a sufficiently large constant $D_0$. The following are the local tests. All hidden-link tests use $Z_e$ itself, or separately its two factors near identity if the old factor is retained. The latter tests will use the separate factors so that the constraints on the hidden variables are product balls.

* On a bond with $Z_e$ wholly hidden require it to lie in the logarithm ball of radius $C_1 M^2 H_0/\sqrt b$ about identity. When split require the normal logarithm and the old link each in such a ball, allowing a fixed enlargement.
* Require the products of the $G_{ij}$ around every elementary square of small cells to have chord at most $C_1 M^2 H_0/\sqrt b$.
* For $\kappa\ge B^{1/3}$ also require each $z_x$ to lie in a normal coordinate ball of radius $C_1 M H_0/\sqrt\kappa$ about $o$, and $\Vert o-\rho(G_{ij})o\Vert\le C_1 M H_0/\sqrt\kappa$. There are **no spin tests** for the smaller hoppings.

The orbit has a local normal chart and smooth inverse on a sufficiently small ball. Label each large cell by failures at its owned variables and by failed deterministic bridge tests based there. A square test consults a fixed number of neighboring large cells, and depends only on retained data. All thresholds are used for the proof, with the same actual coordinates of Section 2 for the underlying law at every parameter.

**Why these tests are typical.** The primary events in the original configuration are

$$
       \sqrt b\Vert I-U_p\Vert_{\rm F}>H_0,\qquad
       \sqrt\kappa\Vert o-\rho(U_e)o\Vert>H_0 .
$$

Each failed test implies some primary event in a fixed neighborhood of its large cell. To see the first assertion, a non-tree internal link in the new gauge is the loop with its two tree paths. On a crossing bond, $Y_eG_{ij}^{-1}$ is likewise a loop inside the rectangular union of two neighboring cells. It uses two crossing bonds and four tree paths, of total length $O(M)$. Such a loop can be sorted to the empty word by at most $CM^2$ adjacent coordinate commutations and backtrack removals inside the rectangle. Conjugations preserve the Frobenius chord, so its chord is at most $C M^2 H_0/\sqrt b$ if all relevant faces pass. The local factorization near identity bounds both optional coordinates by a constant times this chord. For the bridge square use the actual elementary fine face at a corner of four cells, and replace each crossing by its bridge with this same bound. For the spin tests telescope the motion of $o$ along each original tree or root-to-root path, using the isometry of the representation. All thresholds thus follow by choosing $C_1$ sufficiently large.

For a prescribed list of $q$ failed large cells the probability is at most $B^{-A_0q}$ for any fixed $A_0$ after choosing $D_0$. Indeed use [the simultaneous chessboard proof](angular-exchange.md#3-simultaneous-probabilities-in-the-original-law) on the original link variables. Its argument needs only inversion invariance, the through-site split, and a polynomial partition cost per vertex. For (1) a Haar ball of radius $B^{-1/2}$ at every link gives that cost because $\phi$ vanishes quadratically there. The joint exponential moment at half the original coefficients on specified links and faces is at most $(C B)^{Cq'}$ for $q'$ distinct such tests. A witness has $O(D^4)$ choices in a fixed large-cell neighborhood. One primary test can witness only a bounded number of distinct large cells. Sum over the witness choices and use Markov with $H_0^2=D_0^2\log B$. For the union of failures in two independent copies conditional on any common observed data, split the list between the copies and use Cauchy–Schwarz. This latter estimate is averaged over the true observed data.

## 4. Coercivity from the small cells and their bridges

Consider an arbitrary collection of whole large cells whose hidden variables are allowed to move. All variables in them and in the surrounding four large-cell layers obey the tests of Section 3. Other data are fixed. The same proof allows pins of individual coordinates when the remaining domains are products of the same balls. In this application whole-cell pins suffice.

On an active bond use the variable $\eta_e=\sqrt b\log Z_e$, or $\sqrt b$ times the normal logarithm when its old factor is held fixed. The domain is a product of balls of radius at most $C M^2 H_0$. On a tree or a bridge the tangent of $Y_e$ is zero. At an active point and in a constant tangent direction $v$ of these coordinates,

$$
  c|v_e|\le\sqrt b\,\Vert\dot Y_e\Vert\le C|v_e|,\qquad
             \Vert\ddot Y_e\Vert\le C |v_e|^2/b .                 \tag{3}
$$

This follows by local invertibility of the exponential and the representation metric, also on the normal subspace. The old factor and right bridge are fixed isometries.

**Curl estimate.** Uniformly in all allowed frozen data,

$$
                   b\sum_p\Vert\dot Y_p\Vert^2
                                    \ge c M^{-8}\Vert v\Vert^2.   \tag{4}
$$

In a single small cell all $Y_e$ are within $C M^2 H_0/\sqrt b$ of identity. For two neighboring small cells change the frame by a constant rotation throughout the second cell so their common bridge becomes identity. The same closeness then holds on every link of this rectangle. Its two trees and the single bridge form a spanning tree. These frames may differ between rectangles. The quantities on the two sides of (4) do not depend on them.

In the rectangle frame let $a_e=\sqrt b\,\dot Y_e Y_e^{-1}$ and extend by negative sign for the additive curl on reverse orientation. Then

$$
     \Vert a\Vert\le C M^4\Vert da\Vert .
$$

Indeed $a$ vanishes on the spanning tree. Each remaining entry is the sum of at most $C M^2$ signed elementary curls around the corresponding tree loop, by sorting its steps as in Section 3. Bound each curl by the norm of the array and sum the squares over $O(M^4)$ bonds. On an actual differentiated face the terms are transported by partial products of the links. Consequently

$$
     \Vert da-\sqrt b\,\dot Y_p Y_p^{-1}\Vert_{\rm array}
                 \le C M^2 H_0\, b^{-1/2}\Vert a\Vert
$$

by bounded incidence, with the reverse edge now using its actual adjoint transport. The error multiplied by $C M^4$ tends to zero. This proves (4) in each needed rectangle. Use the single cells for the internal links and the pairs for crossings. Only rectangles meeting a moving link are needed. Their full stencils pass the tests by the buffer assumption. A fine face is used a bounded number of times.

For any face meeting an active variable one has $\Vert Y_p-I\Vert\le C M^2 H_0/\sqrt b$. Indeed replace the links by their bridges or identity. The resulting product cancels or is a coarse square, handled by the corresponding retained test. This covers the fine faces meeting four cells even though their positive derivative squares were unnecessary for (4). The remaining term in the second variation of the Wilson action is bounded in absolute value by

$$
  b\sum_p\Vert Y_p-I\Vert\Vert\ddot Y_p\Vert
      \le C M^2 H_0 b^{-1/2}\Vert v\Vert^2
      =o(M^{-8})\Vert v\Vert^2
$$

using (3). The Hessian of the negative log Haar densities in these coordinates costs $O(b^{-1})$ in norm by the fixed smooth charts. The whole Wilson contribution including the coordinate Jacobians therefore has lower bound $c M^{-8}I$ and upper norm $C$. Both assertions persist for fixed old-link factors.

## 5. The spin variables on both parts of the path

### Large hopping

For $\kappa\ge B^{1/3}$ use normal coordinates $u_x$ on $\mathcal O$ at $o$ scaled by $\sqrt\kappa$. Their radii are at most $C M H_0$. At roots the spin is fixed. Along a tree the link is identity, hence the squares of the first variations of the scaled spin differences control

$$
               c M^{-5}\sum_x|\dot u_x|^2 .
$$

Indeed sum the differences of the actual ambient spin derivatives along each path to the root, apply Cauchy over $O(M)$ steps and sum over at most $C M^4$ vertices of the cell. The scaled orbit map has derivative bounded above and below in these balls. Pins simply set the respective tangents to zero. The first-variation squares on all other bonds are nonnegative.

For every bond involving active variables the scaled residual satisfies

$$
             \sqrt\kappa\,\Vert z_x-\rho(Y_e)z_y\Vert\le C M^2H_0 .
$$

Use the endpoint spin tests, the motion of the pole by the bridge and the $O(M^2 H_0/\sqrt b)$ distance of the other factors from identity. By smoothness and $\kappa\le CB$, the second derivative of that scaled vector difference costs at most

$$
        \frac{C}{\sqrt\kappa}
                   (|\dot u_x|^2+|\dot u_y|^2+|v_e|^2).
$$

All derivatives concern the smooth finite-dimensional map $(z,Y)\mapsto\rho(Y)z$ on the orbit. Thus the second-derivative error in the energy has norm $O(M^2 H_0/\sqrt\kappa)=o(M^{-8})$ since $M^{10}H_0/B^{1/6}\to0$. The negative log spin Jacobians have Hessian $O(1/\kappa)$. The upper norm for the resulting full Hessian is bounded by an absolute constant for the given groups. In this regime one may omit even the observed wall spins if they are unnecessary for a common path.

### Smaller hopping

For $0\le\kappa\le B^{1/3}$ no small spin chart is used. Retain the wall spins and integrate **all** remaining active spins in each large cell, including their interactions with the held spins there. There is no bond from an interior spin to another cell. All intercell bonds use observed wall spins. Thus this integration factors over large cells. Each cell integral is strictly positive on every choice of its boundary values.

For a fixed choice of spins let $A$ be the spin action in such a cell. In the $\eta$ coordinates the direct second derivative costs at most $C\kappa/b$ in operator norm by smoothness and bounded incidence. For a direction $v$ its first derivative satisfies

$$
            |A'(v)|\le C\kappa b^{-1/2} D^2\Vert v\Vert
$$

by Cauchy–Schwarz on at most $C D^4$ bonds. In the negative log of the spin integral the Hessian is the mean direct Hessian minus the covariance of the first derivatives. Its absolute norm is bounded by

$$
       C(\kappa+\kappa^2D^4)/b=o(M^{-8})                           \tag{5}
$$

since $D=M^4$ and $B^{-1/3}M^{24}\to0$. The direction norm here is restricted to that cell. The bounds add with bounded overlap. The bonds between cells with spins fixed already satisfy the direct bound. No assumption on spin mixing at intermediate hopping is made. A correlation as large as the full volume of one large cell is allowed in (5).

### What is uniform

Let $W$ denote the negative log density on the remaining product of balls, including the exact cell spin integrals when used. In either range the estimates give

$$
       \nabla^2W\ge c M^{-8}I,\qquad \Vert\nabla^2 W\Vert\le C.    \tag{6}
$$

Its Hessian connects only a bounded number of neighboring large cells. In the second range it need not have finite range independent of $M$ in fine coordinates. In the large-cell metric its block row sums of operator norms are uniformly bounded, since each block is a restriction of the full Hessian and the block incidence is bounded. The proof uses the elementary curl mechanism of [the joint calculation, Section 3](joint-blocks.md#3-coercivity-from-the-fine-curls-and-the-measured-discrepancies), with one exact interface transport here in place of its sequence of noisy block kernels.

## 6. Exchanging the two conditional copies

We give details of the separation argument, since the low density of failures does not authorize discarding the event of **any** failure in the volume. The method is the [exchange of conditional copies](angular-exchange.md#4-integrating-between-the-exceptional-faces) with large cells as its vertices. There is no assumption on a worst-case conditioning.

For two deterministic sets $S,T$ of large cells, reveal retained data everywhere except possibly in those two sets. Also reveal any deterministic collection of common hidden cells. Draw two independent copies conditional on these observations. Each sample separately has the original joint marginal after averaging. We bound total variation between the conditional joint and product laws on $S,T$, including their unobserved retained fields.

Enlarge both endpoint sets by twelve cell steps. It suffices to treat the case of separation greater than thirty. Run the tests of Section 3 on cells at distance greater than four from the initial endpoint sets. In all these tests the retained arguments are common. Record the **union** of the two failed sets. Freeze the enlarged endpoint sets and every recorded failure together with its six-cell halo. For each frozen cell reveal the unordered pair of its unobserved fields, with one sign choosing their order. Common pins stay unchanged. No other pin needs an exchange sign.

The resulting conditional calculation has the following properties.

* Exchange at one frozen cell preserves the failure record. Indeed each recorded cell tests only its own moving variables and common retained data. The tests omitted at the endpoints are unnecessary. Every moving variable remaining for integration has the tests of its entire four-cell neighborhood, including the cap tests at frozen neighbors. A failing common pin is handled by the same record.
* The constraints in the two active integrals are products of the stated small balls. There are no boundary-dependent inequalities left to enforce between two active variables. At smaller hopping the unrestricted active spin integrals are performed as in (5), using the observed wall spins at every crossing of a large-cell boundary touching an active variable. No unobserved retained field at the endpoints can enter such an integral.
* The conditional sign weight is the product of the two positive active integrals times the nonnegative frozen-only factors. This follows by averaging over the independent swaps in the product reference before conditioning on the unordered pairs. If a pair coincides, give it an independent fair sign. The frozen-only factors act on a bounded number of neighboring large cells and are invariant under simultaneous reversal of the signs in their supports. Treat these as hard factors.

Write $J(\sigma)$ for the sum of the two log active integrals. For distinct frozen cells $i,j$, with $d$ denoting large-cell distance,

$$
        \sup_\sigma|\Delta_i\Delta_j J(\sigma)|
                \le C B^{A_1}\exp[-c\,d(i,j)/M^4].                \tag{7}
$$

Indeed, the [weighted Neumann estimate](angular-exchange.md#4-integrating-between-the-exceptional-faces) applies to (6), using weights constant over each large cell with exponent $c/M^4$ per cell step. Conjugation of the Hessian changes the symmetric part by a block row norm at most $C[\cosh(Cc/M^4)-1]$, less than half the margin in (6) for sufficiently small $c$. The weighted integration by parts on the product of balls has nonnegative boundary terms. Thus the covariance of two functions whose gradients are $l$ cells apart is at most $CM^8\exp[-cl/M^4]$ times the two $L^2$ gradient norms.

For frozen arguments entering either active integral, interpolate the two choices on lines in their coordinate balls. Only noncommon hidden arguments from tested cells can occur in such an interpolation. Unobserved endpoint bridges and arbitrary pins are never interpolated. The Hessian bounds are uniform there. At smaller hopping unrestricted frozen spins occur across a large-cell boundary only as wall values common to both samples. No interpolation of arbitrary spins is needed. A mixed derivative of a log integral is a direct local expectation plus the covariance of the two boundary derivatives of the exponent. Each boundary derivative has active gradient supported a bounded distance from its cell and norm at most a polynomial in $B$. Indeed the number of incident arguments is $O(D^4)$, the scaled cap radii are polynomial, and (3) and (5) bound mixed derivatives as well, by applying the same upper estimates with boundary directions included. The direct term vanishes beyond bounded cell distance. Integrate the covariance bound over the interpolation square for (7). No derivative of the failure tests or hard factors occurs.

We recall the path count in [the sign argument](angular-exchange.md#5-paths-of-exchanged-links). Telescope $J$ from the all-plus assignment by introducing the signs in order. In the increment at $i$ introduce the earlier arguments in increasing distance shells about $i$. The shell of radius $l\ge1$ changes the increment by at most $C B^{A_1}(1+l)^4\exp[-cl/M^4]$ by (7). Its read support lies in the ball of that radius. Average each term with its simultaneous reversal, leaving the sum unchanged since $J$ is even. For any resulting term $f$ expand $e^{f-\min f}=1+w$ with $w\ge0$. At fixed signs the choices of the $w$ terms are independent with probabilities at most $\operatorname{osc}f$. Keep all hard factors. Conditional on the chosen terms one may exchange the copies independently on each connected component of the graph of chosen supports. A test of both endpoint sets has equal conditional expectations in the same and opposite copies unless a component meets both sets.

For an edge of a path between cells $i,j$ the sum of the upper activation probabilities over possible supports containing them is at most $C B^{A_2}\exp[-c_2 d(i,j)/M^4]$. This follows by summing radii from $d(i,j)/2$ upward, with at most $C(1+l)^4$ centers at each radius, and adding bounded-distance hard factors. Reserve half the distance exponent. The row sum of the remaining bound is at most $C B^{A_3}$. The powers do not depend on $D_0$. A shortest connecting path between the enlarged endpoint sets uses distinct interactions and distinct vertices. Each strictly internal vertex belongs to the halo of a failure. A group of $q$ such vertices requires at least $c q$ distinct failures. The choices of witnessing cells cost at most $C^q$. By Section 3 their joint probability is at most $B^{-A_4q}$ for any fixed desired $A_4$ upon choosing $D_0$ large enough. This average is legitimate because the path bound at fixed record is uniform over the frozen values. The sum over paths is bounded by the initial cell count times the reserved distance exponential and

$$
                 \sum_{q\ge0}(C B^{A_3})^{q+1} B^{-A_4 q}.
$$

Choose $A_4>A_3+1$ and interchange the endpoints for the smaller starting count. This proves the claimed total variation bound for two separated sets.

For (2) reveal $\mathcal R$ only on $S_l$, take $T$ its complement, and impose the common pins $P\cap S_l$. On the far side retain the missing data $\mathcal R_T,\mathcal Y_{P\cap T}$. Disintegrating the joint-versus-product bound with respect to those data yields (2). All errors are averaged with the true law of the visible fields and pins.

## 7. A local action over the entire interval

Apply the [finite-range reconstruction](old-action.md#2-a-reconstruction-in-a-bounded-number-of-stages) in the large-cell grid with

$$
                     l=\lceil M^4(\log L)^2\rceil .
$$

Freeze the grid and the choices of visible variables on the entire segment. The wall spins may be retained also at larger hopping. Formula (2) covers their use there. The native range $O(Dl)=O(M^8(\log L)^2)$ tends to zero in physical units when $B\asymp\log L$.

For precision, relative to the product probabilities in Section 2 let $W(\mathcal R,\mathcal Y)$ denote the full weight in (1). Its conditional normalized law is $\mu_{\mathcal R}$, and $p(\mathcal R)$ is its integral over the hidden variables. In the large-cell grid tile by boxes with sides between $l$ and $2l$ and color them with a bounded number of colors so that boxes of one color are farther than $l$ apart. At each stage use the conditional laws in (2) restricted to the indicated local data, independently over the boxes of that color. Let $q_{\mathcal R}$ be the resulting density. Telescoping the stage kernels with the true conditional law for all earlier boxes gives

$$
   \mathbb E_{\mathcal R}\Vert q_{\mathcal R}-\mu_{\mathcal R}\Vert_{\rm TV}
          \le C B^A\mathcal V\exp[-c\,l/M^4].
$$

The expectation uses the actual retained law. Define

$$
   \log p_l(\mathcal R)=\mathbb E_{q_{\mathcal R}}
                    [\log W-\log q_{\mathcal R}].
$$

This is a sum of terms of the indicated finite range by the bounded number of stages. Each conditional log density for one hidden box is bounded by $CB$ times the number of fine sites in that box with its incident collar, since only incident terms of (1) can change. A retained bridge can occur on a whole interface and is held fixed in this estimate. Integrating out unobserved data preserves the same two-sided bounds. Thus

$$
    0\le \log p-\log p_l=D_{\rm KL}(q_{\mathcal R}\Vert\mu_{\mathcal R})
      \le C B\mathcal V\Vert q_{\mathcal R}-\mu_{\mathcal R}\Vert_{\rm TV}.
$$

Use the symmetrized relative entropy and the uniform log bounds in the last step. On averaging, the right side is smaller than every inverse power of $L$. Since $p_l\le p$ pointwise, normalizing $p_l$ and using $q_{\mathcal R}$ to restore the hidden fields gives the same superpolynomial accuracy in total variation of the full joint measure.

At every parameter use the original unscaled variables in these definitions. The cut between the two proofs at $B^{1/3}$ is **only a change of estimate**. For a fixed number of coupling derivatives along the affine path the bounds survive with a polynomial loss and a smaller exponent by [the finite-difference argument](old-action.md#4-force-accuracy-and-changes-of-an-old-link). Here derivatives of the true log integrals are bounded by polynomials in the volume since each insertion is a sum of $O(\mathcal V)$ bounded terms. This also applies to every conditional ratio and to the constructed log weights. Use one-sided differences at the ends. The grid, hidden-variable list and interpolation observables do not change with the coupling. Thus any fixed polynomial count of bounded marks and their first force derivatives can be compared on the two laws, including inverse-polynomial floors on the normalized reading.

For separated marks beyond twice the reconstruction range their conditional covariance under the reconstruction is zero, since the two sets of draws use disjoint independent inputs. Their small error and that of the differentiated readings have already been paid. What remains is the signed two-delay comparison of the **retained** action and the changed local marks. No bound on their coefficients in a prescribed Wilson renormalization norm is inferred. The thin set of wall spins can transmit a collective signal and the bridges still form a complete coarse $G$ lattice. At zero hopping the spin variables decouple. Even there the bridge law is an induced gauge law, not an independent pure subgroup law. This is why the sparse comparison has not proved the gap.

## 8. Trading range for fewer observations

There is a stronger count if one allows a larger native radius. Keep $D=M^4$, take $M=\lfloor B^{1/36}\rfloor$ and place the split between the two spin estimates at $\kappa=B^{12/35}$. Then the visible count without the optional old coordinates is $O(\mathcal V B^{-1/9})$. The denominator $M^4$ in the exponent in (2) can be replaced by $M^{5/2}$. The native length in that estimate is $O(M^{13/2})$, and a reconstruction range $O(M^{13/2}(\log L)^2)$ suffices. For the original smaller $M$ the same sharper length is available. Here are the three changes to the proof.

**Curl power.** For an internal edge use the coordinate tree explicitly. Moving the extra step through at most three coordinate runs uses $O(M)$ additive curls with bounded multiplicity, since each strip has width one. The square of one edge is bounded by $C M\Vert da\Vert^2$. There are $O(M^4)$ such edges. For a crossing edge in a pair of cells the tree loop consists of a bounded number of whole coordinate runs, including the two crossings. Sort by commuting whole runs. There are a bounded number of rectangles, each with at most $C M^2$ distinct faces. The sorting stays inside the coordinate rectangle, since the partial values in each individual coordinate occur in their original order. Thus the square costs at most $C M^2\Vert da\Vert^2$ by Cauchy, and there are only $O(M^3)$ crossings. Together these bounds replace $M^{-8}$ by $M^{-5}$ in (4). The error in comparing curls is still absorbed since $M^{9/2}H_0/\sqrt b\to0$. The Wilson second derivative error is smaller than the new margin since $M^7H_0/\sqrt b\to0$.

**Spin tests at every hopping.** Keep the site and bridge spin tests of Section 3 also at the smaller positive hoppings. When the designated radius exceeds a fixed small chart radius, omit the corresponding tests and use the bounded diameter with enlarged constants. At zero hopping omit them entirely. All failed tests still have the same witnesses. At smaller hopping the unrestricted cell integration of Section 5 is now over product caps, or the whole orbit, for the clean active spins. The domains are independent of every active gauge coordinate and its boundary interpolation. The failure record still uses the two-copy union. Spin coordinates remain arbitrary outside the clean region. In particular no derivative of a moving cutoff is taken in converting (2) to a local action.

Under the retained tests the scaled residual bound improves to

$$
  \sqrt\kappa\,\Vert z_x-\rho(Y_e)z_y\Vert
          \le C H_0(M+M^2\sqrt{\kappa/b}).
$$

Here the site and bridge motions supply the first term, the residual link the second. At larger hopping the second-derivative error in the spin action is now at most $C H_0(M/\sqrt\kappa+M^2/\sqrt b)$. This is $o(M^{-5})$ since $M^6 H_0/B^{6/35}\to0$. At smaller hopping $M\sqrt{\kappa/b}=o(1)$, so an individual first derivative in an $\eta$ coordinate costs at most $C\sqrt{\kappa/b} M H_0$. Thus the right side of (5) may be replaced by

$$
                   C(\kappa+\kappa M^2 H_0^2 D^4)/b ,
$$

which is $o(M^{-5})$ since $M^{23}H_0^2 B^{12/35-1}\to0$. The tree control of the large-hopping spins already has the required exponent five.

**Distance.** The new margin in (6) is $c M^{-5}$. Hence the symmetric change under weights of exponent $c'/M^{5/2}$ per large-cell step is absorbed by taking $c'$ small. The remaining factors in the path count are polynomial in $B$ as before. This proves the claimed improvement. The stronger count and the original one both retain a possible long-range sector.
