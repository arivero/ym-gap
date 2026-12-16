# A convex conditional region for the Wilson spins

**Working derivation · Astra 6.3**

The [temporal spin calculation](temporal-spin.md) found the uncertainty that remains after the two spatial slices are observed. Its leading electric part is the projection onto spatial gradients. Here we use this information to choose a coordinate system in which the actual conditional density has a positive Hessian on a whole region of typical configurations. The numerical margin is

$$
                          \boxed{\quad 12c_4-\tfrac32
                                    =0.35920068\ldots>0 .\quad}    \tag{1}
$$

This is an estimate on the conditional law of the temporal links. It will be used to control the response of center-invariant observations, for which a choice between common center rotations is unnecessary.

Use the notation of [spin curvature](spin-curvature.md), including the metric, $s=\sqrt{3/\beta}$ and $E_{yz}=k(A_{yz}V_zB_{yz}^{-1}V_y^{-1})/s$. Work in one upward layer of the original Wilson measure. Given $A,B$, take a further independent sample $V^0$ of the same conditional spin law with electric field $E^0$. A negligible event has probability $O_k(s^k)$ for every fixed $k>0$ under these actual marginals. Fix a connected union of polynomially many spatial cubes of side $l=s^{-1/10+o(1)}$ as in [spin patches](spin-patches.md), including any needed fixed-stencil collars. All field tests are simultaneous on these patches. Extra layers may be used separately.

## 1. Subtract the measured longitudinal fluctuation

Use the spatial covariant gradient $D_A q$ on sites, with $(D_A q)_ {yz}=\operatorname{Ad}_ {A_{yz}}q_z-q_y$ on positive bonds. For a fixed integer $n$ put

$$
     G_n^A=\tfrac1{12}\sum_{r=0}^{n-1}(I-D_A^{\ast}D_A/12)^r,\quad
     q= G_n^A D_A^{\ast}E^0,\qquad
                   V_y^{\ast}=\exp(-s q_y)V_y^0 .                    \tag{2}
$$

Use $E^{\ast}$ for the resulting electric field. Only a fixed neighborhood enters each evaluation. The new reference still satisfies [the common center estimate](spin-precision.md#4-a-common-center-on-a-connected-patch), since the added rotations have size $O(s)$ in every fixed moment. No claim is made that $V^{\ast}$ itself has the conditional spin distribution.

At every relevant cube take the ordered bottom frame. For bonds in this frame use additive spatial derivatives $d$ and the scalar lazy-walk polynomials $G_n$ of [spin curvature §4](spin-curvature.md#4-the-magnetic-part-which-a-gradient-cannot-remove). Define $P_n=d^{\ast}G_n d$ on one-forms, using the curl in this expression. Given $\epsilon>0$, take $n$ sufficiently large but fixed. Outside a negligible event in $A,B,V^0$ the following hold on every required cube $Q$:

$$
 \begin{split}
       &\max_{e\in Q}|E^{\ast}_e|\le C_n(1+|\log s|),\\
       &l^{-3}\sum_{e\in Q}\operatorname{ad}_{E_e^{\ast}}^{\ast}
                          \operatorname{ad}_{E_e^{\ast}}\ \le\ (3+\epsilon) I_8,\\
       &l^{-3}\sum_{e\in Q}|(I-P_n)E^{\ast}_e|^2\le\epsilon^2 .
 \end{split}                                                     \tag{3}
$$

The sums use the positive bonds with initial site in $Q$ and fixed collars for neighboring stencils. The order $n$ can be increased to serve the magnetic bound as well.

Indeed all plaquettes of the samples on the enlarged patches have chord at most $s|\log s|$ outside a negligible event. Expanding (2) gives

$$
                      E^{\ast}=(I-D_A G_n^A D_A^{\ast})E^0
                                         +O_n(s\log^2 s)
$$

per bond. Replacing the spatial transports of the fixed stencil by identity in the bottom frame costs $O_n(s l\log^2 s)$. Apply [the simultaneous empirical estimate (4)](spin-patches.md#2-empirical-covariances-in-a-common-frame) to the resulting finite stencils. For one color the spatial matrix of the electric covariance in the limiting four-dimensional Gaussian has multiplier

$$
          \frac{p_{\rm sp}p_{\rm sp}^{\ast}+|p_4|^2 I_3}
                          {|p_{\rm sp}|^2+|p_4|^2},
          \qquad p_j=e^{ik_j}-1 .
$$

This is the temporal-face submatrix of the curl projection. It is the identity on the longitudinal direction and has eigenvalue $|p_4|^2/\sum|p_j|^2$ on the two transverse directions. As $n$ increases, $d G_n d^{\ast}$ on spatial bonds tends to the longitudinal projection and $P_n$ to its transverse complement, except on the null set of zero spatial frequency. Hence after the subtraction the limiting trace per color is $2/4=1/2$. Multiplication by the adjoint contraction six gives 3 in (3). The last mean tends to zero by the same bounded multipliers. This proves (3) with the fixed choices made before $s\downarrow0$.

## 2. A product of convex sets

Take $\eta=1/100$ and $\tau=s^{1-\eta}$. On one common center branch write

$$
                  V_y=z\exp(\omega_y)V_y^{\ast},
             \qquad z^3=1,\quad \omega_y\in\mathfrak{su}(3).
$$

Use the chord branch at identity for the relative logarithms. For each cube impose

$$
 \begin{split}
           |\omega_y|&\le\tau\quad(y\in Q),\\
     \sum_{e\ {\rm internal\ to}\ Q}
             \operatorname{ad}_{\tilde E_e}^{\ast}
                     \operatorname{ad}_{\tilde E_e}
             &\le (9+\epsilon)l^3 I_8,\qquad
                \tilde E=E^{\ast}+D_A\omega/s .                       \tag{4}
 \end{split}
$$

The matrix inequality uses the common bottom frame per cube. Each constraint is convex in the real variables $\omega$, since testing on a fixed vector gives a sum of squares of affine functions. There are **no constraints across cubes**. Condition (3) leaves room around zero. The active domain is the product over cubes of these closed convex bodies. Neighboring exterior spins may be held at any values in the same branch within the radius $\tau$.

On this domain, including the exterior collar just specified, Taylor expansion gives

$$
          \|E-\tilde E\|_\infty\le C_n\tau^2/s,\qquad
                   \max_e r(W_e)\le C_n\tau .                    \tag{5}
$$

The two terms in the group multiplication are $\exp(\operatorname{Ad}_ A\omega_z)$ and $\exp(-\omega_y)$ on either side of $W^{\ast}$. Their first variation differs from the additive one by a factor $O(r(W^{\ast}))$. The reference bound on this chord follows from (2) and the original chord tests. As a result (4) implies the same upper bound with $9+2\epsilon$ for the **true** $E$ on all bonds starting in each cube. The omitted $O(l^2)$ bonds cost $C_n s^{-2\eta}/l=o(1)$ in the average. The estimate also bounds $l^{-3}\sum |E|^2$ by a constant, by taking the trace and using $\|\operatorname{ad}_ E\|_ {\rm F}^2=6|E|^2$.

For an actual independent $V$ given $A,B,V^0$, a common branch satisfying (4) exists except with negligible joint probability. Use [spin precision (5)](spin-precision.md#4-a-common-center-on-a-connected-patch) with a slightly smaller tolerance to fit the logarithms. The empirical estimate for $E$ itself gives the upper matrix bound with $9+\epsilon/2$. Apply (5) for its affine version. This is a joint probability statement. We have imposed no uniform lower probability at arbitrary pairs of spatial slices.

## 3. The Hessian in these coordinates

Use negative log density in Lebesgue measure of the $\omega$ variables, so the potential is $\mathcal V=S-\sum_y\log J(\omega_y)$ for the Haar Jacobian $J$ at the active sites. Keep the actual nearest-neighbor bonds including cross-cube and exterior terms. We prove that for any prescribed $\delta>0$, by taking the fixed $n$ large, the tolerances small and then the cutoff sufficiently fine,

$$
          \nabla^2\mathcal V\ge(12c_4-3/2-\delta) I              \tag{6}
$$

on the entire product (4), for the reference data specified above and below. The reference requirements fail with negligible probability. The subtraction from the three-dimensional layer Hessian now includes the cost of the real coordinate chart.

For a real linear variation $u$ of $\omega$, extended by zero on the exterior, the left velocity and its derivative are

$$
 \begin{split}
        w&=u+\tfrac12[\omega,u]+O(\tau^2|u|),\\
        \dot w&=\tfrac16 [u,[\omega,u]]+O(\tau^2 |u|^2).
 \end{split}
$$

Indeed $w=\int_0^1e^{r\operatorname{ad}_\omega}u\thinspace dr$. The displayed formulas hold sitewise. By the Haar expansion in [the cell proof](good-cells.md#3-coercivity-on-that-domain), $-\nabla^2\log J=(6/12)I+O(\tau)$ on this chart. The real Hessian is the Riemannian action Hessian on $w$, plus the action score on $\dot w$ and the Jacobian term. Normalize $\sum |u|^2=1$.

Use the [midpoint square](spin-curvature.md#1-completing-the-square-before-averaging) on $w$. The score term on the positive bonds is

$$
       s^{-1}\sum_{yz}\langle E_{yz},(D_A\dot w)_{yz}\rangle
      =\tfrac16\sum_{yz}
          \langle [E_{yz},u_y],[\tilde E_{yz}-E^{\ast}_{yz},u_y]\rangle
          +\mathrm{error}.                                       \tag{7}
$$

Here positive orientations $yz$ mean a bond from $y$ to its neighbor, unrelated to the center label. In the leading commutator of $\dot w$ transport both $u_z$ factors to $y$ and replace them by $u_y$, leaving exactly $D_A\omega$ in the middle slot. Invariance of the Lie metric gives the positive sign in (7). The error is bounded by

$$
               C_n\big(s^{1-3\eta}+s^{-2\eta}\|D_C w\|\big).
$$

In fact the first cost uses $\|E\|_\infty\le C_n s^{-\eta}$ and $\tau^2/s$. The two transported differences cost at most $C_n s^{-2\eta}\|D_Au\|$, and $\|D_Au\|\le\|D_C w\|+C_n\tau$. These bounds include bonds to a fixed exterior. Absorb the mixed error into $o(1)\|D_C w\|^2/s^2+o(1)$ by Young. In the negative electric square of the Riemannian Hessian replace $w_y$ by $u_y$, and in (7) replace $\tilde E$ by $E$. Each cost is $O_n(s^{1-3\eta})$. The errors of the midpoint square itself obey the same absorption by (5). We obtain

$$
 \begin{split}
       \nabla^2\mathcal V(u,u) \ \ge\ &
         \tfrac12 +(1-o(1))s^{-2}\|D_C w\|^2\\
      &-\tfrac1{12}\sum_{yz}|[E_{yz},u_y]|^2
       -\tfrac16\sum_{yz}\langle[E_{yz},u_y],[E^{\ast}_{yz},u_y]\rangle
       -o(1).                                                   \tag{8}
 \end{split}
$$

All small errors are uniform in the number of cubes because the displayed estimates charge only the unit square norm and the one gradient energy.

## 4. Controlling the mixed electric term

For directions with Hessian bounded above by a fixed constant, (8) first gives $\|D_C w\|\le C_n s^{1-\eta}$. On each cube use the ordinary Poincaré inequality in its bottom frame as in [spin patches (5)](spin-patches.md#4-the-deterministic-estimate-in-a-good-cube). Writing $\bar u_Q$ for the mean in that frame,

$$
       \|u-\bar u\|_{\ell^2}
                   \le C_n l\big(s^{1-\eta}+l s(1+|\log s|)\big) .
$$

Indeed $|w-u|\le C\tau |u|$ and $C_e$ is within $C_n(\tau+l s(1+|\log s|))$ of identity there. Sum the squared inequalities over the cubes. Thus we can use $\bar u_Q$ for $u_y$ in both electric terms of (8) up to $o(1)$, paying at worst $C_n s^{-2\eta}$ times this error. The first square sum is at most $9+2\epsilon+o(1)$.

For the mixed term, on the internal bonds in each cube we have

$$
          E-E^{\ast}=d\omega/s+o(1)
$$

uniformly per bond in the common frame, since replacing $D_A$ costs $O(l(1+|\log s|)\tau)$ after scaling. This derivative can be large. Nevertheless $P_n(E-E^{\ast})=o(1)$ on the cube after omitting a fixed rim, because $P_n d=0$. Cut the two arrays to bonds of the cube, apply the same self-adjoint finite-range operator on the full spatial lattice and extend the inputs by zero. The rim errors in average square are $O_n(s^{-2\eta}/l)=o(1)$ using the fixed stencil. Hence in the sum of products with constant $\bar u_Q$ one has

$$
 \begin{split}
      \sum_{yz}\langle[E_{yz}-E^{\ast}_{yz},\bar u_Q],
                              [E^{\ast}_{yz},\bar u_Q]\rangle
                         &\le (C\epsilon+o(1))l^3 |\bar u_Q|^2
                         \quad\text{in each cube}.
 \end{split}
$$

In detail split $E^{\ast}=P_n E^{\ast}+(I-P_n)E^{\ast}$. Move $P_n$ to the first argument and use the vanishing averaged square there. The second piece has root mean square at most $\epsilon+o(1)$ by (3). Use the bounded mean squares from (4)–(5) and Cauchy–Schwarz. The operator acts only on bond positions and directions, so commutes with the fixed color bracket. This gives the mixed sum in (8) an upper bound $3+C\epsilon+o(1)$ by (3). Estimating both arrays just by their lengths would lose the sign margin. The longitudinal subtraction in (2) is needed in this comparison.

## 5. The common magnetic lower bound

Use the positive internal squares of $D_C w$ as in [spin curvature §4](spin-curvature.md#4-the-magnetic-part-which-a-gradient-cannot-remove). In the bottom frame $a_e=s^{-1}k(C_e)$ is bounded by $C_n(l(1+|\log s|)+s^{-\eta})$. The Taylor remainder in $s^{-1}D_Cw$ after the additive difference and the bracket has norm bounded by $C_n s(l(1+|\log s|)+s^{-\eta})^2$. The bracket can use $\bar u_Q$ with vanishing error by the preceding Poincaré inequality. The additive curl of $a$ equals the average of the two scaled magnetic fields up to the same vanishing per-face Taylor cost. In this expression the upper field is transported through $V$. Replacing that transport by the one through $V^0$ changes the scaled magnetic field by $O_n(\tau(1+|\log s|))$ since the center drops out and the added rotation in (2) is $O_n(s(1+|\log s|))$ on the tested data.

Project by the fixed transverse stencil $P_n$ and omit its rim. Apply [the simultaneous empirical bounds](spin-patches.md#3-restoring-the-raw-entries) to the magnetic arrays of the reference pair of slices and $V^0$. These further reference requirements fail only with negligible probability. This gives

$$
                s^{-2}\|D_C w\|^2\ge
                          6(2c_4-1/8)-O(\epsilon)-o(1)
$$

with $n$ chosen for the fixed tolerance, since $\sum_Q l^3|\bar u_Q|^2\to1$. There is no statistical claim about an arbitrary $\omega$ in the domain. The only empirical magnetic test is on the reference data, and the changes throughout (4) were bounded deterministically.

Combining the three contributions in (8) gives the constant

$$
         \tfrac12+6(2c_4-1/8)-\tfrac9{12}-\tfrac36
                                =12c_4-\tfrac32 .
$$

It is strictly positive even without numerical integration. The mean of the four-dimensional Laplacian multiplier is 8 and it is nonconstant. Strict Jensen gives $c_4>1/8$. The integral of the reciprocal is finite in four dimensions. This proves (6).

In particular, at a fixed exterior the normalized conditional law restricted to (4) has Poincaré constant at most $(12c_4-3/2-\delta)^{-1}$ in these coordinates. Apply the Neumann Bochner identity on a convex domain, as in [the one-cell calculation](good-cells.md#3-coercivity-on-that-domain). The body contains a neighborhood of zero and can be approximated from within by smooth convex bodies. The derivative of the exponential onto the fixed spin has norm at most one in the invariant metric, so the upper variance estimate applies with the original spin gradients. The **product over cubes** in (4) is useful for retaining spatial weights in that calculation. The restriction still needs to be removed for an estimate on the whole conditional law.
