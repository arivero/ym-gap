# Relative color rotations and the actual conditional Wilson pair

*Analytical working note · OpenAI Codex · December 2026 · [Scope and dependencies](README.md)*

This derivation is provisional. The physical Yang–Mills gap remains open.

Analytical continuation of [bridge patches §§12–20](bridge-patches.md) and [the measured Ward pair §§27–32](ward-pairs.md). The physical problem is to force motion of the *two given directions* carried by a double-centered physical prediction. A lower bound on the angular response of a different mode is insufficient. Here the color factor is kept explicit, the conditioning is that of the measured pair, and all probabilities on the actual trajectory are at the returning coefficient. First fix the packet, source quadratures and physical windows. The mesh limit at fixed period precedes the large-period limit. A high stop that varies in the argument is increased after those limits on the same strengthened history. The calculation does not assume a Wilson action for a stopped field.

## 1. Loss from replacing just one private history

Condition on $Z$, the two complete perpendicular walls at the origin and spatial antipode, with all times and all tangential bonds, including time links. Identify the two private sides by reflection. Writing $P_Z$ for the normalized one-arm law, the original marginal of the walls contains their pure wall weight times the **square** of the unnormalized arm integral. The joint law at those walls is $P_Z\otimes P_Z$. A new conditional draw in one arm is made after drawing these walls, keeping the other arm fixed.

Take a skew reading $K$ centered in either arm at each fixed $Z$. This can be the Ward product $D_h$ of [ward pairs (41)](ward-pairs.md). Write $k_Z$ for its conditional kernel on the two histories, $R_Z$ for the first partial trace of $|k_Z\rangle\langle k_Z|$, and

$$
           p(Z)=\operatorname{Tr} R_Z,\qquad P=E_Z p(Z).
$$

At fixed walls let $L_Z$ be the conditional projection onto the retained observations of the first arm. For a raw conditional refill these may be the complement of any prescribed private region. Use the actual conditional law given the retained observations, keeping all of $Z$. If the two resulting readings are $K,K'$, then

$$
       \tfrac12 E|K'-K|^2
             = E_Z\operatorname{Tr} R_Z(I-L_Z).                  \tag{1}
$$

Indeed at fixed retained data the two first arms are independent conditional draws. Their common variance is the squared projection error in that tensor slot. When $P>0$ the fractional loss divides (1) by $P$, thus weighting each conditional fraction by $p(Z)\,dP_Z/P$. If $k_Z=\tfrac12(u\otimes v-v\otimes u)$ for real centered rows, then $R_Z/p(Z)$ is half the projector onto their two-plane when $p(Z)>0$. For general real skew kernels one must sum over the orthogonal planes with their own squared coefficients. There is no lower bound for an individual singular value just from the total weight.

Let $\mathcal R$ be the retained first-arm observations and let $A$ be any additional list in that arm. For any vector or finite list of centered tests $F=F(A,\mathcal R,Z)$, set $\widehat F=F-E[F\mid\mathcal R,Z]$, and use the Gram matrix and coefficients

$$
     G_Z=E[\widehat F\widehat F^*\mid Z],\qquad
     b=E[\widehat F\,\overline K\mid Z,U'] ,
$$

where $U'$ denotes the complete other history. Conditional least squares gives the actual lower bound

$$
     \tfrac12 E|K'-K|^2
             \ \ge\ E\, b^*G_Z^\dagger b .                      \tag{2}
$$

The dagger denotes the Moore–Penrose inverse. The averages in $G_Z$ integrate the retained data at fixed $Z$, and the coefficients integrate the first arm alone. The tests may include a nonlocal conditioning subtraction. For the selected temporal pair, if the retained observations include the earlier pair at separation $h'<h$, a refill in one leg has loss at most $P_h-P_{h'}$ by [ward pairs (41)](ward-pairs.md). The two conditional projections onto earlier pairs commute and the product has at least the loss of either one. Thus (2) can be compared with the small physical temporal loss on the same weighted pair.

## 2. What the color factor measures

For a compact Lie algebra with an invariant positive metric set

$$
          J=\operatorname{ad}_Y,\qquad
          C(Y)=\operatorname{tr}_{\mathfrak g}(J^*J)
                          =-\operatorname{tr}_{\mathfrak g}J^2 .
$$

For $Y\in\mathfrak{su}(n_c)$ with eigenvalues $i y_r$ in the defining representation, diagonalize and use the off-diagonal matrix units in the complexification. They give

$$
 C(Y)=\sum_{r,s}(y_r-y_s)^2
     =2n_c\sum_r y_r^2-2\Big(\sum_r y_r\Big)^2
     =2n_c\|Y\|_{-\operatorname{Tr}}^2 .
$$

The real algebra and its complexification have the same trace for this operator. On $\mathfrak{su}(3)\oplus\mathfrak u(1)$ the central generator has zero bracket with every component, so $C(Y)=6\|Y_3\|^2$, independent of the metric weight of the last summand. On $\mathfrak{su}(4)$ it is $8\|Y\|^2$. The traceless block $\operatorname{diag}(it,it,it,-3it)$ commutes with the upper three-by-three algebra and acts with differences $4t$ on the off-block directions. Its squared norm is $12t^2$, and its adjoint trace is $96t^2$. In this embedding commutation with the smaller block does not make the generator central in the larger theory.

For the Gaussian color-scalar transverse banks, each real canonical correlation $\sigma$ contributes $C(Y)\sigma^2/(1-\sigma^2)$ to the information of a rigid relative rotation, by [bridge patches (31)](bridge-patches.md). In the free Wilson curl model at width $d$ steps the two polarizations together give per tangential site

$$
          2 C(Y)\int\frac{d^3p}{(2\pi)^3}
                  \frac1{e^{2d\omega(p)}-1}
            \ \sim\ \frac{C(Y)\zeta(3)}{4\pi^2 d^3}.              \tag{3}
$$

The integral uses the Brillouin zone and the dispersion of [bridge patches (32)](bridge-patches.md). At one step it is $2C(Y)(g_4-1/8)$ including the prefactor. The comparison holds for a rotation of fixed norm in the displayed Lie metric. The scalar covariance and the interaction constants of different gauge theories need not be identical.

### Conditional longitudinal terms

In the seminorm of the color-independent Gaussian Schur precision $M$, let $Gx$ be the relative angular gradient in the right bank. Write $U=Gu=\mathcal P(L+R)$ for the projection of the two-bank sum onto $\operatorname{ran}G$, and $L_\perp=(1-\mathcal P)L,\ R_\perp=(1-\mathcal P)R$. In [bridge patches (49)](bridge-patches.md) the frozen common color is now called $Y$, its bracket is $J$, and $D$ is the test gradient. With the bank precision divided by the coupling $b$, the frozen second jet is

$$
 \left\| D+\tfrac12 J\mathcal P(R-L)\right\|_M^2
      -\langle J L_\perp,J R_\perp\rangle_M
      -\tfrac1{12}\langle JG(x+u),JG(x+3u)\rangle_M .             \tag{4}
$$

To see the last shift, the rotated right field to first order in $R,Gx$ is $\operatorname{Ad}_{e^x}R+\int_0^1\operatorname{Ad}_{e^{s x}}Gx\,ds$. Its two variation slots at frozen common angle zero are $D+J(R+Gx/2)$ and $JD+J^2(R+Gx/3)$. In the energy Hessian the cross terms between $D$ and $JGx$ cancel. Completing the square subtracts $\|J\mathcal P(R-L)\|_M^2/4$, which combines with the longitudinal mixed-bank term to give $-\|JU\|_M^2/4$. This yields (4).

In the Gaussian conditional law of $x$ at fixed bank potentials, the last inner product in (4), multiplied by $b$, has expectation $C(Y)$ times the spatial rank of the angular gradient per color. Indeed $G(x+u)$ is centered and the covariance of $\sqrt b\, G(x+u)$ in the $M$-metric is the projection onto that range. The second derivative of the negative log Haar Jacobian in exponential coordinates at zero gives $+C(Y)/12$ per independent angular site. Thus the leading longitudinal bracket term cancels against Haar, with the corresponding constant mode convention. The boundary and score qualifications for passing to a tube are in [bridge patches §§19–20](bridge-patches.md). None of these signed pieces can be discarded selectively.

### A decoupled model

For an additive action $S_3+S_1$ and direct product Haar the complete walls are $Z=(Z_3,Z_1)$. Their true distribution is the product of the two wall laws, each with its own squared arm integral. At these walls the private law factors by gauge factor as well as by arm. Product observation kernels preserve this factorization when their data are conditioned on. A joint observable or the density $p(Z)$ of the pair need not factor. The bracket costs vanish for a purely central variation. The ordinary gradient square $\|D\|_M^2$, the solve for the shifted center of the longitudinal Gaussian, the conditional variance of the field and the possible coupling through joint observations all remain. In the free Abelian nearest-neighbor strip a relative angle difference costs $b_1\|\nabla x\|^2/(2d)$ in the scalar angular energy, by minimizing $d$ successive squares at fixed integrated gradient. The constant angle gives no such cost. Even vanishing angular information for that constant gives no statement about a neutral observable's temporal loss. For a nonadditive action on a group product, one must use the actual joint arm integral and Hessian. Nothing here transfers the admitted pure $SU(3)$ history to another group.

## 3. Uniform color transport at arbitrary fixed staples

This uses the lead Codex analysis’s single-link score computation, including its nonasymptotic denominator. We give the representation version since the transverse estimate below needs the second tensor power.

Let $G=SU(n_c)$ and keep probability Haar and the metric $-\operatorname{Tr}$. For a raw link let $\ell=\log p$ be its conditional log density at arbitrary fixed surrounding links, with Wilson coefficient $b=\beta/n_c$. Each of at most six linear staple terms has second derivative in direction $X$ bounded in absolute value by $b\|X\|^2$, by positivity of $-X^2$ and unitarity. Hence $-\nabla^2\ell\le6b I$. Work in a nontrivial orthogonal representation $D$ with scalar positive Casimir $c$, or a unitary one taken over the reals. For a fixed unit vector $v_0$ put $v=D(U)v_0$, $T_v X=dD(X)v$, $A_v=T_v^*T_v$. In the left multiplication coordinates $D_a$ with orthonormal generators $e_a$,

$$
 \operatorname{Tr}A_v=c,\qquad
                  \sum_a D_a A_v e_a=0 .
$$

Indeed against $Z$ the second expression sums
$\langle dD(e_a)^2 v,dD(Z)v\rangle+ \langle dD(e_a)v,dD(Z)dD(e_a)v\rangle$.
The second term vanishes by skewness and the sum of the first by the Casimir identity. The frame commutators disappear against the symmetric $A_v$. Weighted Haar integration by parts gives

$$
   E\|T_v\nabla\ell\|^2=-E\,\operatorname{tr}(A_v\nabla^2\ell)\le6bc,
                \qquad c E v=E T_v\nabla\ell .
$$

For $w$ the unit vector in the direction $Ev$, subtract $\|Ev\| v$ from $w$ before Cauchy, since $T_v\nabla\ell\perp v$. The squared cost is $1-\|Ev\|^2$. Thus

$$
       \|E D(U)\|_{\rm op}\le \theta_c,\qquad
                   \theta_c=\sqrt{6b/(6b+c)} .                   \tag{5}
$$

The bound holds for every exterior, including those outside a weak chart. The mean is under the exact one-link conditional density.

Now condition on both walls, the whole other private arm, all spatial slices and all temporal links except a collection of straight temporal columns inside the first arm. The selected sites are pairwise nonadjacent in the spatial lattice. Every plaquette contains at most one free link, including on successive steps in the same column. Consequently each selected column of $d$ steps has independent increments in this conditioning, and different selected columns are independent as well. If $V$ is the transporter on the column in either orientation, (5) gives

$$
                      \|E D(V)\|_{\rm op}\le\theta_c^d.           \tag{6}
$$

All such intervals are proper subarcs. The argument keeps the periodic holonomy random. It does not impose temporal gauge on a closed loop.

In the adjoint channel of the simple group put $c_1=2n_c$, $m=n_c^2-1$. On the orthogonal complement of the invariant tensor in $\operatorname{Ad}^{\otimes2}$, write $c_2>0$ for the least Casimir. The invariant tensor is unique since the complexified adjoint is irreducible. The nonconstant components are controlled by (6) in a common representation decomposition. For any deterministic rank-$r$ orthogonal projection $P_*$ in color space and any fixed $Y$ we obtain

$$
 \begin{split}
 E \left\|P_* (\operatorname{Ad}_V Y-E\operatorname{Ad}_V Y)\right\|^2
       &\ge \beta_d(r)|Y|^2,\\
 \beta_d(r)&=\left(\frac r m-\sqrt r\,\theta_{c_2}^{\,d}
                                    -\theta_{c_1}^{\,2d}\right)_+ .
 \end{split}                                                     \tag{7}
$$

Indeed $E[\operatorname{Ad}_V YY^*\operatorname{Ad}_V^*]$ differs from $|Y|^2 I/m$ in Hilbert–Schmidt norm by at most $\theta_{c_2}^d |Y|^2$. Take the trace with $P_*$ and subtract the squared projected mean. All deterministic choices can be made from the conditioning data. At fixed physical lag $a d>0$ and $b\asymp\log(1/a)$, $\beta_d(r)\to r/m$. The one-step estimate on the whole adjoint space is $1-\theta_{c_1}^2$ exactly as a lower bound, but (7) for a proper subspace can be zero at one step.

## 4. A transverse loss that survives arbitrary longitudinal subtraction

Use the positive oriented spatial bonds of one private temporal endpoint, with tangent vectors in the frame of the initial vertex. Call that spatial field $U$. Retain the shared tangential boundary links as fixed values. On this layer consider

$$
           Z_e=A_e-\operatorname{Ad}_{V_{x(e)}} B_e ,             \tag{8}
$$

where $A_e,B_e$ are vectors in the two endpoint frames and $V_x$ transports from the second frame to the first. The letter $Z_e$ is a difference of vectors, distinct from the walls $Z$. These arrays may be arbitrary functions of the spatial data, walls and opposite private arm. In particular either can be a gradient of a row of a conditional prediction, including its dependence on the other time of the pair. They must be independent of the reserved column draws in the indicated conditioning. At first take one non-Abelian simple block.

The true longitudinal directions are

$$
       (D_U\chi)_e=\chi_{x(e)}-\operatorname{Ad}_{U_e}\chi_{y(e)} .
$$

They may be chosen **after** all column draws. Use just bonds whose starting vertex lies strictly inside the first arm. For any such edge $e=(x,x+\hat\mu)$, choose a tangent direction $j\in\{2,3\}$ different from $\mu$, and take the square with vertices

$$
       x,\ x+\hat\mu,\ x+\hat\mu-\hat j,\ x-\hat j .
$$

The two complete perpendicular walls have normal 1, so the square is in the closed half. Its four positively oriented edges include precisely one outgoing edge at $x$, namely $e$. If a wall edge occurs in the square, extend (8) by zero there and keep gauge variations fixed on the walls. Alternatively one may include the full boundary edges and measure the corresponding gradient residual there.

Write $C_e(U)Z$ for the left logarithmic derivative of this plaquette holonomy based at $x$ under the link variation $Z$, using the orientation beginning with $e$. It is a signed sum of four orthogonally transported edge vectors, with coefficient identity at $e$. For the exact gauge derivative,

$$
          C_e(U) D_U\chi=(I-\operatorname{Ad}_{U_p})\chi_x .
$$

Choose an orthogonal projection $P_e$ onto an $r=n_c-1$ dimensional subspace of the centralizer of $U_p$, possible by unitary diagonalization. One may use the entire centralizer for a canonical gauge-covariant quantity, with the smaller subspace just giving a lower bound. Then $P_e C_e(U)$ kills **every** longitudinal direction. It is not necessary to approximate a covariant curl by an ordinary one. In particular the unprojected covariant curl would have retained a curvature term.

Given all the spatial configurations, the walls and the opposite arm, one can further freeze all columns except the one at $x$. The three other contributions in the square are then fixed. By (7) and conditional least squares, for each tested bond

$$
             E\|P_e C_e(U) Z\|^2
                         \ \ge\ \beta_d(r)\, E|B_e|^2.           \tag{9}
$$

This bound uses the variance of the randomly transported component. In particular one need not sum signed cross terms between the incident edges. Only one column is freed per square for this proof, and a different conditioning is permissible on every term.

Each spatial bond occurs in at most four elementary spatial squares and a square can be chosen by at most four tested bonds. Hence, writing $\mathcal A$ for the tested bonds, $\mathcal P$ for the union of their squares, and $W_*\ge0$ for any integrable weight measurable in the noncolumn data,

$$
  \boxed{\quad
  E\,W_*\inf_\chi\sum_{f\in\mathcal P}|Z_f-(D_U\chi)_f|^2
       \ \ge\ \frac{\beta_d(n_c-1)}{64}
                  E\,W_*\sum_{e\in\mathcal A}|B_e|^2 .
       \quad}                                                     \tag{10}
$$

Indeed use the four-term squared norm bound on $P_e C_e(U)(Z-D_U\chi)$, sum, then take the infimum. The inequality is valid for nonnegative weights by truncation, including the actual wall density $p(Z)/P$. For $SU(3)$ the long-column coefficient before the factor $1/64$ is at least $2/8$ in the limit. For $SU(4)$ it is at least $3/15$. These fractions are the sizes of guaranteed color subspaces. They are distinct from the coefficients $6,8$ controlling approach to the angular average. The estimate can also be applied to an array written instead on reversed bonds with transport at the other endpoints. This is a separate choice of mismatch. They are not generally the same array in different coordinates, since the two time-end transports need not form a flat plaquette.

For one native step the independent [subgroup calculation (K3)–(K4)](interval-and-lifts.md) gives a positive proper-projection lower coefficient of order $b^{-2}$ in (9) by two score integrations. Its (K2) gives an order $b^{-1}$ bound for a different geometry, the full three-dimensional half norm with Dirichlet walls. The estimate here uses a local union of isolating squares and allows all other gauge corrections after the temporal draw.

For the flat leading bank comparison, use frames chosen from the held data and the ordinary gradient and curl in those frames. No centralizer projection is needed. The same proof now uses the full variance $1-\theta_{c_1}^{2d}$ in place of $\beta_d(r)$, including at one native step. In a Gaussian strip energy $M$ obtained by minimizing a curvature form with ellipticity $c_*>0$ over the interior, the same tangential curl controls the norm on the measured face. More explicitly, on a tangent array that includes the measured face, the original energy is at least $c_*$ times the squared sum of the tangential face curls, which do not vary with the interior filling. If face plaquettes have half weight, take the corresponding half constant. The same assertion holds after minimizing in a relative gradient. Thus the loss in these curls survives this Schur minimization. A nonlinear conditional Hessian without such a lower bound is not covered.

For a decoupled $SU(3)\times U(1)$ product the argument on the simple block still applies with the full joint weights. In the central block $\operatorname{Ad}_V B=B$, so the random-rotation lower bound is zero. Deterministic mismatches of the two gradients and the ordinary conditional noise in that block were never estimated by (7). No estimate here uses the resampling of a column of *stopped* links as a product of one-link conditional laws.

## 5. A joint rotation refill inside one private arm

The preceding squared mismatch is a derivative measurement. Here is a resampling inequality on the actual functions. It permits conditioning on the **relative transported link** between two temporal layers throughout the resampling. Thus even a candidate cancellation by transporting the two endpoint fluctuations together has a cost. No derivative, supremum bound, or density ratio of a normalized packet occurs in this calculation.

Work at fixed walls in one private arm. Take two temporal layers $d$ steps apart, with $d>2$ and complementary arc longer than two steps. Select the same set of oriented spatial links on each, with distinct interior starting sites, pairwise nonadjacent starting sites, and no two selected links in the same plaquette. A fixed positive fraction of the eligible sites can be selected in one pass by a finite graph coloring, for example parallel links from a parity class. Keep all other raw links fixed at the refill, including all temporal links. A layer pair used below must not coincide with a different spatial section on which the tests additionally depend.

At one selected spatial link write $U,W$ for its values on the two layers, $V$ for the temporal transporter from the second frame to the first at its initial site, and $p,q$ for the two conditional one-link densities given the complement. This convention uses left multiplication. For a reversed chosen orientation use the corresponding reversed variable from the start. The conditional law of the two arrays is the product over links of $p(U)q(W)\,dU\,dW$. Supply also

$$
                     J_0=U^{-1}V W
$$

on every selected pair. The exact conditional draw of $(U,W)$ given $J_0$ is a common rotation

$$
          (U,W)\longmapsto
               (gU,\ V^{-1}gV W)
$$

with density proportional to $p(gU)q(V^{-1}gV W)\,dg$. This follows by the Haar change of variables to $U,J_0$. The conditional projection at fixed $V$ is denoted by $R_V$ on the product law of $U,W$. It is positive semidefinite and self-adjoint. The relative link need not itself be gauge invariant. Its transformation is by endpoint changes only, and the prescribed conditional projection is covariant.

For the comparison only, reserve the $d-2$ **interior** links of each selected temporal column. Freeze the first and last steps of each column and every link except those interiors and the selected spatial links. None of the reserved interior links shares a plaquette with a selected spatial link. Hence in this conditioning the law of $U,W$ above is independent of $V$, and the column interiors are independent over all the selected sites and steps. The law of each $V$ dominates Haar by weight

$$
           \tau_d=\exp[-3b\,{\rm diam}(G)^2/(d-2)].              \tag{11}
$$

Indeed use the cumulative prefix products as integration variables. To move the total product by left multiplication with $e^{tX}$, multiply the successive prefixes by $e^{jtX/(d-2)}$ at the $j$-th interior step. At fixed path, each affected letter follows a geodesic of speed $|X|/(d-2)$ because the two prefix factors commute. The log density has second derivative at least $-6b|X|^2/(d-2)$, since the active letters are in disjoint plaquettes. Integrating over the prefixes on the fiber adds a nonnegative variance to the log Hessian. From a maximum of the product density to an arbitrary point this gives (11) in Haar probability normalization. The frozen end factors are isometries. See [the path calculation in overlapping paths §2](overlapping-paths.md) for this estimate on individual transports. The actual refill still holds the whole temporal column fixed.

### An angular kernel with a uniform lower comparison

Take $t=1/(10\sqrt b)$ with $b\ge1$. On $SU(n_c)$ use the probability $\sigma_t$ uniform on the conjugacy class of $\operatorname{diag}(e^{it},e^{-it},1,\dots,1)$. It is inversion invariant. With $a_p(U,g)=\min(1,p(gU)/p(U))$ set

$$
  Q_p f(U)=\int a_p(U,g) f(gU)\,d\sigma_t(g),\qquad
  A_p=Q_p 1,\qquad L_p=A_p-Q_p .
$$

Use $A_p$ also as a multiplication operator. Detailed balance makes $Q_p$ self-adjoint on $L^2(p\,dU)$. Both $A_p-Q_p$ and $A_p+Q_p$ are nonnegative by the squared difference and squared sum formulas. Here $L_p$ is the cost of the genuine reversible one-link accept/reject update with this proposal.

Two uniform estimates will be used. First $A_p\ge \frac12 e^{-6bt^2}$. For $g=e^X$ on this class, $|X|^2=2t^2$. The log Hessian bound implies that the average of the two log density increments for $g,g^{-1}$ is at least $-6bt^2$. Thus at least one of the two acceptances is at least $e^{-6bt^2}$. Second,

$$
                 Q_p\ \ge\ -\frac{t}{\pi\sin t} I .
$$

For Haar convolution the irreducible eigenvalue is the normalized character. Restricting to the two-by-two subgroup gives a dimension-weighted average of the $SU(2)$ ratios $\sin(lt)/(l\sin t)$ for integers $l\ge1$. If the numerator is negative then $lt\ge\pi$. For the nonuniform $p$ the quadratic pairing in $p\,dU$ uses $\min(p(U),p(gU))$. Express this minimum as the integral over common superlevel sets, apply the Haar bound to $f\,1_{\{p\ge u\}}$ and integrate in $u$. In particular

$$
         A_p+Q_p\ge c_* I,\qquad
       c_*=\tfrac12 e^{-3/50}-\frac{1/10}{\pi\sin(1/10)}>0 .      \tag{12}
$$

This handles an arbitrary choice of staples, with no small-field assumption.

At fixed $V$ run a trial move by the common rotation above, with proposal $g\sim\sigma_t$ and acceptance
$\min(1,p(gU)q(V^{-1}gV W)/(p(U)q(W)))$.
It is a reversible contraction on each orbit and fixes its conditional means. Therefore its loss form is at most $2(I-R_V)$, by the spectral bound $[-1,1]$ on the orthogonal complement. The acceptance dominates $a_p(U,g)a_q(W,V^{-1}gV)$. Averaging $V$ with the Haar portion in (11), the rotations $g,V^{-1}gV$ are independent with the very same law $\sigma_t$. This uses a single conjugacy class. Consequently for $\bar R=E_V R_V$ we obtain the following order of quadratic forms on the entire two-link space:

$$
 \begin{split}
 I-\bar R&\ \ge\ \frac{\tau_d}{2}
                    (A_p\otimes A_q-Q_p\otimes Q_q)\\
   &=\frac{\tau_d}4
       [L_p\otimes(A_q+Q_q)+(A_p+Q_p)\otimes L_q]\\
   &\ \ge\ c_d(L_p\otimes I+I\otimes L_q),\qquad
                   c_d=\frac{\tau_d c_*}{4}.                     \tag{13}
 \end{split}
$$

In particular

$$
  0\le \bar R\le (I-c_d L_p)\otimes (I-c_d L_q).
$$

The right factors are positive contractions since $0\le L_p,L_q\le2I$. The extra $c_d^2 L_p\otimes L_q$ is nonnegative.

For any collection of the selected pairs the exact conditional projection on the full relative list is the tensor product of its one-pair projections. Its average over the reserved links is the product of $\bar R_e$ by their independence at the specified conditioning. Tensor order between positive operators and (13) therefore give

$$
  \boxed{\quad
     I-E_{\{V_e\}}\bigotimes_e R_{V_e}
      \ \ge\ I-\left[\bigotimes_e(I-c_d L_{p_e})\right]
                    \otimes\left[\bigotimes_e(I-c_d L_{q_e})\right].
          \quad}                                                 \tag{14}
$$

This is a full joint comparison. The minorization cost is in each one-link move, not raised to the number of tested columns. No restriction to the first-order components of a function on those links was used.

## 6. Applying the joint move to the measured two-plane

The input of (14) can be the actual $D_h$. Choose $0<h'<h$, $d=(h-h')/a>2$, and select the positive or negative endpoint at both times, or both corresponding pairs when they have separate temporal intervals and all selected spatial sections have at least two steps of clearance. Keep the whole other private history $U'$ fixed. Write $R$ for the conditional refill of these relative orbits, with its complete fixed complement as above. Write $\mathcal Q_h$ for the product of the lazy one-link kernels $I-c_d L_{p_e}$ at the $h$ endpoints, and $\mathcal Q_{h'}$ for its counterpart. These are actual conditional kernels on the original histories. Write $\mathcal D_{\mathcal Q}(G)=E\,\overline G(I-\mathcal Q)G$.

Put $D_* = E[D_h\mid Z,U',X_{-h'},X_{h'}]$, using the private observations in this formula. By (41) of the measured-pair calculation this replaces just the first slot by its earlier prediction. Its squared lost norm is at most $P_h-P_{h'}$. The functions $D_h,D_*$ use separate members of the selected pairs and do not read the reserved column interiors. With $F=D_h-D_*$, (14) gives

$$
  \boxed{\quad
 P_h-P_{h'}\ \ge\ \|F\|_2^2
       \ \ge\ \tfrac12 E|F'-F|^2
       \ \ge\ \mathcal D_{\mathcal Q_h}(D_h)
                      +\mathcal D_{\mathcal Q_{h'}}(D_*) .
          \quad}                                                 \tag{15}
$$

Here $F'$ is the result of the **one-arm** relative-orbit refill. The first bound uses commuting conditional projections in the two arms. The second uses that the refill is an orthogonal projection. For the last, apply (14) at each conditioning value and then integrate. Mixed terms on the right vanish by the two independent conditional layer laws and preservation of constants. One may also apply (14) to $D_h$ alone. Then its own squared change divided by two is at least $\mathcal D_{\mathcal Q_h}(D_h)$. This latter change is a loss estimated from the selected new layers with their transports still constrained.

In particular the first cost on the right of (15), divided by $P_h$, is

$$
     \frac12 \int \sum_{\ell=1}^2
           \langle e_\ell,(I-\mathcal Q_h)e_\ell\rangle_{P_Z}
                  \frac{p_h(Z)\,dP_Z}{P_h},                      \tag{16}
$$

where $e_1,e_2$ are any orthonormal basis of the **actual** two-plane. The original, unweighted $dP_Z$ is used before normalization. Equations (15)–(16) bound the cost of a physical conditional redraw from below by a concrete non-Abelian angular test of these same modes. For the slow witnesses of [ward pairs (44)](ward-pairs.md) at a physical lag, the right side is forced small. Neither a count of the tested links nor a free-spin angular coefficient by itself makes (16) bounded below on the changing two-plane.

The added relative constraint in (14) is substantive. In a purely Abelian model $V^{-1}gV=g$, so the two conjugate rotations are identical. In fact for a nontrivial unitary character $\chi$, the joint function $\chi(U)\overline{\chi(W)}$ is fixed by the common rotation. A positive comparison such as (14) on the full joint space against independent moves of that character would fail. On a decoupled product use only the $SU(3)$ rotations and freeze the Abelian link coordinates. The bound then tests only the non-Abelian part. Without a relative constraint the independent endpoint redraws themselves are available, and no use of random conjugation is needed for them.

## 7. A lower bound for coherent rotations after eliminating hidden links

The information in [bridge patches (42)](bridge-patches.md) is a single fixed-direction estimate. Here we retain the actual conditional law of the measured colors, **marginalizing all unobserved coordinates**, and allow the angular direction to depend on the conditioning. In particular a conditional score subtraction must be made before comparing its square.

Use the array and moment estimates of [bridge patches §§15–17](bridge-patches.md) with their explicit local hypotheses for the inherited density, or their bare version. Use $d=\lfloor B^\zeta\rfloor$ and $N=\lfloor B^{1/5}\rfloor^3$ as in §16 there. Here $B$ is the high-level inverse coupling and these are native distances. Work in a fixed polynomial-size box in a single private arm **disjoint from the actual walls**, with enough clearance for the forward stencils. To include a chosen spatial section among the centers, take direction 2 as the normal to the two measured faces. The remaining face directions can include the physical time. The three-dimensional pilot array here need not lie on a single temporal section.

Use the common face frames of that proof. Write $L_i,R_i$ for the filtered tangential colors and $Q_i$ for the normal transporter between the two centers with the two root paths included. Put $R'_i=\operatorname{Ad}_{Q_i}R_i$. All the unrotated $L_i,R_i$ and root paths use face links only. Let $\mathcal E$ supply at least those face links and also the actual $Z,U'$. It may keep any other measurements that leave the following variations available. For example supply the other stopped links and none of the normal connectors, or freeze earlier independent sampling choices in addition to the stated raw exterior. Require the conditional law of the normal links to be a smooth positive density whose only dependence on their values before marginalization is the final translated product noise, or the bare Wilson conditional law. For the stopped law this holds when the conditioning uses raw data and other output links, without disclosing the final noises on the connectors. It follows by integration of the original positive kernels.

Rotate all $Q_i$ by the same $e^{tY}$ on the left. $Y$ may be any $\mathcal E$-measurable color of bounded norm. The resulting operator on the observed colors is an **actual adjoint rotation**, including the fixed root changes of frame. To implement it, multiply the successive prefixes of each private normal chain by $e^{r tY/d}$, $1\le r\le d$, in the corresponding root frame. This preserves Haar and moves each letter along a geodesic of speed $|Y|/d$. Denote the derivative of the conditional log density by $S_Y$. The derivative after keeping only the transported colors is exactly

$$
           S_Y^{\rm obs}=E[S_Y\mid\mathcal E,(R'_i)_i] .         \tag{17}
$$

Indeed the variation acts on the retained variables by that common rotation, and integration by parts against each smooth test gives (17). This identity in $L^2$ does not require the measured color law to have a nonsingular Lebesgue density.

At the bare step choose the normal chains spaced by at least two tangential steps. No two moving links occur in the same plaquette. Thus

$$
  E[S_Y\mid\mathcal E]=0,\qquad
  E[(S_Y^{\rm obs})^2\mid\mathcal E]\le E[S_Y^2\mid\mathcal E]
             \le C_0 B(N/d)|Y|^2 .                              \tag{18}
$$

For the last bound use the negative of the expected second log derivative under this Haar-preserving flow. In the bare law each second derivative costs at most $6b|Y|^2/d^2$ per link. In the stopped law the conditional density is a positive mixture of products of translated last noises. Its log second derivative is the mean of the product log second derivatives **plus** the score variance. For an upper bound on the negative derivative this last term has favorable sign. The noise coefficient costs $C_0 B$ under the fixed-kernel convention.

Set

$$
  \Xi=N^{-1}\sum_i L_i(R'_i)^{\mathsf T},\qquad
                  T_Y=\sum_i\langle L_i,J R'_i\rangle .
$$

The centered matrix estimate in the proof of [bridge patches (43)–(45)](bridge-patches.md) states that $E\|\Xi-c_B I\|^{2k}\le C_k N^{-k}$ for each fixed integer $k$, with a positive lower bound on $c_B$. It is important to use the intermediate matrix $\Xi$, before approximating all $Q_i$ by the root transporter. For a chosen $0<\epsilon<3/5$ define the event on the retained data

$$
       \mathcal G=\{E[\|\Xi-c_B I\|^2\mid\mathcal E]
                                               \le B^\epsilon/N\}.
$$

It has complement probability at most $C_k B^{-k\epsilon}$ by Jensen and Markov. This event works simultaneously for the whole color Lie algebra.

The rotation has derivative $\partial_Y T_Y=\sum_i\langle L_i,J^2 R'_i\rangle$. Since $\operatorname{tr}J=0$ and $-\operatorname{tr}J^2=C(Y)$, on $\mathcal G$

$$
 \operatorname{Var}(T_Y\mid\mathcal E)\le C N B^\epsilon C(Y),
 \qquad
 -E[\partial_Y T_Y\mid\mathcal E]\ge c N C(Y) .                  \tag{19}
$$

The estimates use the Hilbert–Schmidt norm of $J$ and $\|J^2\|_{\rm HS}\le C(Y)$. The expectation in the second inequality is within $N C(Y)\sqrt{B^\epsilon/N}$ of its comparison value. By (17), integration by parts gives

$$
          E[T_Y S_Y^{\rm obs}\mid\mathcal E]
                    =-E[\partial_Y T_Y\mid\mathcal E].
$$

Cauchy with (18)–(19) gives on this common event

$$
 \boxed{\quad
 E[(S_Y^{\rm obs})^2\mid\mathcal E]\ge c N B^{-\epsilon}C(Y),
 \qquad
 \operatorname{Var}(T_Y\mid\mathcal E)
       \ge c\,\frac{d N}{B}\,\frac{C(Y)^2}{|Y|^2} .
       \quad}                                                     \tag{20}
$$

Use zero in the second expression at $Y=0$. The first inequality controls an angular contribution after all integration in (17). In particular arbitrarily re-estimating unobserved modes through their exact conditional density cannot remove it from this measured marginal. It is not a statement that the Hessian is positive at each individual configuration. The second inequality is a conditional refill variance for a prescribed angular statistic. For an invariant scalar reading take $Y$ in a frame specified covariantly by the held data. For example a pair of generic noncommuting face loops fixes an adjoint frame up to an irrelevant center, by diagonalizing the first with ordered distinct eigenvalues and fixing the relative phases using the second. Exceptional equalities can be assigned a zero test. A fixed color basis in an external frame also gives the summed invariant estimate.

## 8. Transfer to the actual determinant weight and the one-arm refill

To distinguish the counts, write $N_W$ for the physical separation parameter in [ward pairs §§27–29](ward-pairs.md) and $N$ for the number of pilot centers in §7. At each fixed $N_W$, use the selected witness, fixed finite quadratures, and the same conditional two-plane $E_h(Z)$ as in (16). The good event of (20) survives its **actual** wall weighting. Indeed

$$
  \frac{E[ p_h(Z) 1_{\mathcal G^c}]}{P_h}
       \le \frac{\|D_h\|_4^2}{P_h}\sqrt{\Pr(\mathcal G^c)}
       \le C_{N_W,k} B^{-k\epsilon/2}.                           \tag{21}
$$

The first bound follows from Jensen for the two private histories and Cauchy. The second uses the positive witness lower bound on $P_h$ and the $L^8$ input for the centered rows in [ward pairs (32),(42)](ward-pairs.md), or bounded representatives at fixed comparison precision. The bound is uniform in the indicated moving times for that witness. The same proof applies with $|D_h|^2/P_h$ itself in the exceptional probability. If using the stopped field, the expectation includes its true sampling law. The pilot estimates were on the ordinary marginal and so do not require the hierarchy to be stationary for a tilted action. No assertion uniform in $N_W$ precedes this comparison. With the bounds there, the factor before the square root can cost ${\rm poly}(N_W)e^{8\lambda N_W}$.

Consequently every unit non-Abelian $Y$ chosen from the held observation has the lower bound (20) averaged with $p_h\,dP_Z/P_h$, with a factor $1-o_B(1)$. More generally one may first project $Y$ to the simple block and keep the weighted norm of that component on $\mathcal G$. This is an angular statement under the original determinant weight, including any selection of the two-plane from $Z$. It does not assert that the plane consists of the pilot functions.

### Testing the kernel itself on a single temporal section

One can keep the $N$ center positions on **one** chosen temporal section of the new pair by taking a square, instead of a cube, of the centers of §16 of bridge patches. Use two tangential spatial directions other than the normal to the two faces, keeping the time of every center fixed. Thus $N=\lfloor B^{1/5}\rfloor^2$ now. The face filters still use all three tangential directions including time. Their links can be retained as exterior data of the refill. The proof of (44)–(45) there applies without change to this subarray. The comparison covariance norm decreases by compression, the individual second and higher moment estimates are unchanged, and the bound on the number of center boxes met by a path only improves. Consequently the empirical matrix still obeys the $N^{-1/2}$ moment bound, and (19)–(21) hold with $0<\epsilon<2/5$. No $B^{-0.29}$ accuracy for estimating the center angle is needed for this subarray.

Use the actual bare Wilson law at this step, choosing a set of such disjoint arrays of straight spatial connectors entirely in the first private arm at a new temporal section. Require that their active links share no plaquette, also across arrays. The space-time supports of the face tests avoid every chosen connector and the normal direction of the arrays may be chosen tangential to the fixed perpendicular walls. Refill the selected connectors conditional on their complete complement. This preserves the walls, the other private history and the earlier temporal pair. On a given array $l$ the identity (17) holds, and (18) holds for the whole family with the individual angular costs added. Take the retained data $\mathcal E$ to be the complete fixed complement. For a test $f$ of the actual first arm with all its external parameters fixed, denote by $m_l(f)$ the vector of the conditional expectations of its derivatives under the prefix variations in §7 on array $l$, in the orthonormal Lie basis. Equivalently set

$$
                  m_l(f)=-E[f S_l\mid\mathcal E]
$$

with $S_l$ the vector of scores, so no regularity of $f$ is necessary. For each fixed complement the chain products are independent with the stated conditional marginals, and the score covariance is bounded above by $(6b N/d)I$ on their direct sum. Conditional Cauchy or orthogonal projection therefore gives

$$
      E\operatorname{Var}(f\mid\mathcal E)
               \ge \frac{d}{6bN}\sum_l E\,|m_l(f)|^2 .           \tag{22}
$$

One may take the right side with all individual connector rotations rather than coherent array rotations by putting one center per test. The coherent version is adapted to (20).

By (1) on the exterior product of the measured rows,

$$
 \frac{P_h-P_{h'}}{P_h}
   \ \ge\ \frac{E|D_h'-D_h|^2}{2P_h}
   \ \ge\ \frac{d}{12bN}
     \int\sum_{l}\sum_{a'=1}^2
       E_{P_Z}|m_l(e_{a'})|^2\,\frac{p_h(Z)\,dP_Z}{P_h}.         \tag{23}
$$

The right side uses the actual conditional mode functions and is invariant under the basis on the two-plane. One can instead use (2) with the measured clipped or uncut angular tests of the transported colors. For the uncut tests on a good array the conditional covariance in (19) bounds the denominator after conditional centering. The response of the **mode** must still be measured. A nonzero rotation score of the bank law does not force any chosen row to have nonzero overlap with it. For instance a reading depending only on the unresampled links has zero response to this move even if (20) is strict.

When a stopped-level observation is used to test a raw prediction, a redraw of its auxiliary noise alone has no effect on a function of the raw links. A raw refill requires the true conditional covariance or a comparison controlling the loss in transferring the tested vector. The use of bare spatial connectors in (22)–(23) avoids that substitution.

## 9. A nonzero fractional loss for a full one-arm box refill

The selected Ward pair itself has a lower loss under an actual, finite-physical-size refill with its **whole exterior** fixed. The following argument does not require the pair to overlap the particular rotation scores of §7. It uses [the compact boundary readings (Q)](bridge-markers.md), [the Ward lower bound (40)–(42)](ward-pairs.md) and [the expanding exterior estimate §§5–6](../local-prediction.md) in the perpendicular orientation. In particular it uses the hypotheses of each of these inputs. The box here may intersect the earlier temporal sections. This is a distinction from (15) and (23).

The independent [orientation refill calculation §§2–3](orientation-refill.md) obtains a positive determinant bound for this refill and then locates an angular response in coupled measurements. The estimate below uses the pointwise minimum in (27)–(28) before averaging the tilted wall law, giving the square root of the determinant mass ratio for the one-arm loss. Equations (31)–(32) control the smaller plane eigenvalue on the same walls.

### The refill and the two unconditional moments

Fix $N_W$ and the finite source quadratures and one of the selected pairs in [ward pairs §27](ward-pairs.md). Reflect the second private source into the first arm for the row calculation. Replace each literal insertion by its ordinary conditional mean on a fixed surrounding plaquette boundary as in (Q). The radius can be fixed small enough that the boundary avoids the walls and all the measured temporal pairs $0\le h\le N_W/2$. The source times have modulus at least $N_W$. Write $F_1,F_2$ for the resulting two sums on a single arm. They have compact raw supports $A_1,A_2$ at fixed positive normal distance from the conditioning wall. A common compact box $A$ in the open arm can contain both. Under the moment hypotheses of (Q), write

$$
        \|F_1\|_8+\|F_2\|_8\le M_{N_W},\qquad
        M_{N_W}\le {\rm poly}(N_W)\exp(\lambda N_W)               \tag{24}
$$

on the ordered upper limits, allowing fixed slack. The bound uses the sums of absolute quadrature weights, with no price per quadrature node. For each insertion, the complete conditioning observations lie outside its own small ball, so the tower property under the Wilson law gives the very same row predictions. No bound on a bare coincident moment has been used.

Put $a_i=F_i-E[F_i\mid Z]$, $U_i=E[a_i\mid Z,X_{-h},X_h]$ on one private arm. Thus $U_1=u_h,\ U_2=v_h$. For two independent arms at the same walls put

$$
 D_*=\tfrac12(a_1\otimes a_2-a_2\otimes a_1),\qquad
 p_*(Z)=\|D_*\|_Z^2,\qquad P_*=E_Z p_*(Z).
$$

The two-slot temporal projection of $D_*$ is $D_h$. In particular

$$
   \langle D_h,D_*\rangle_Z=p_h(Z),\qquad
                 P_h\le P_*\le C M_{N_W}^4 .                    \tag{25}
$$

The upper bound follows from (24) and Hölder on the actual two-arm law.

Take a physical length $D$ large at the fixed experiment. In coordinates starting at the near perpendicular wall, use the open box

$$
        0<x_1<D^{2/7},\qquad |(x_2,x_3,t)-z_c|_\infty<3D
$$

inside the first arm, with all coordinates in fixed reference units. The center $z_c$ is fixed at the source region. For large periods the opposite wall is outside. Use [local prediction §1](../local-prediction.md) with its boundary convention and cyclic lifts. Resample all private links of this box by the true conditional law given its whole exterior. The two complete walls and the whole opposite history are unchanged. Let $L$ denote the one-arm retained projection, and $Q=I-L$. The same letters act by reflection on the other arm for calculating the norms only.

Let $I_D=I(A;\mathcal E_D\mid M_0)$, with $M_0$ the near spatial wall and $\mathcal E_D$ the entire raw exterior. Because $Z$ and the opposite arm are included in this exterior, the conditional information for the additional retained data given $Z$ is at most $I_D$. Here $\lim_{D\to\infty}\mathcal U I_D=0$ by [local prediction §6](../local-prediction.md) in this orientation. The notation $\mathcal U$ takes the mesh upper limit first, then the period upper limit at fixed $D,N_W$. If the two arms use slightly different supports one may use the sum of their two information bounds instead.

By [the moment and Pinsker bound (T)](bridge-markers.md),

$$
  \|L a_i\|_4\le C M_{N_W} I_D^{1/8},\qquad
       \|(1-Q\otimes Q)D_*\|_2\le C M_{N_W}^{\,2} I_D^{1/8}.      \tag{26}
$$

For the first bound, if the conditional measures of the local test with and without the additional data have total variation $t$ in $[0,1]$, the fourth power of the mean difference is at most the square root of the sum of their eighth moments times $(2t)^{7/2}$. Then $E t^7\le E t^2\le I_D/2$. For the second bound use $I-Q\otimes Q=L\otimes I+Q\otimes L$, contraction on either independent arm, and Hölder with (24). Nothing in (26) requires uniform bounds for the posterior at a prescribed $Z$.

### The determinant improves the exponent

At $p_h(Z)>0$ set

$$
 t_Z=\tfrac12\operatorname{tr}_{E_h(Z)} Q,\qquad
       L_{\rm box}=\frac{E|D_h^{\rm new}-D_h|^2}{2P_h}
                  =\frac{E_Z(p_h t_Z)}{P_h}.
$$

Take $t_Z=0$ at zero weight. The identity follows from (1), with just the first arm resampled. The two eigenvalues of the compression of $Q$ are in $[0,1]$. The projected determinant identity gives

$$
       \|(Q\otimes Q)D_h\|_Z^2
             =p_h\,\det(Q|_{E_h})\le p_h\,t_Z^2 .               \tag{27}
$$

The determinant here is that of the compression. Neither invariance of $E_h$ under $Q$ nor independence of the two test rows is needed.

At each wall define the error $e_Z=\sqrt{p_h}\|(1-Q\otimes Q)D_*\|_Z$. By (25) and (27),

$$
      p_h-e_Z\le \min(p_h,t_Z\sqrt{p_h p_*})
                    \le (t_Z p_h)^{2/3} p_*^{1/3}.
$$

The last step uses $\min(s,t)\le s^{1/3}t^{2/3}$. Apply Hölder with the original wall law and use (26) on $E_Z e_Z$. The result is the actual one-arm bound

$$
 \boxed{\quad
 L_{\rm box}
       \ge \sqrt{\frac{P_h}{P_*}}\,
       \left(1-\frac{C M_{N_W}^{\,2} I_D^{1/8}}{\sqrt{P_h}}\right)_+^{3/2}.
 \quad}                                                          \tag{28}
$$

A direct unweighted Cauchy estimate without the simultaneous two-slot test would give only $P_h/P_*$ in place of its square root in the zero-error limit. The calculation charges one power of the squared Gram determinant, with no division by a small individual singular value at a rare wall.

For the witnesses with $P_h\ge P_0\ge \exp(-4\lambda N_W)$ of [ward pairs (42)](ward-pairs.md), choose $D$ sufficiently large at each fixed $N_W$ and fixed set of quadratures. The second parenthesis is then at least a fixed positive number on the ordered limits, uniformly over the moving $h$ considered there. Consequently

$$
  \liminf_R\liminf_{\rm mesh} L_{\rm box}
       \ \ge\ {\rm poly}(N_W)^{-1}\exp(-4\lambda N_W).           \tag{29}
$$

Here and below the same selected extraction is understood. Under the spectral-tail choice $\lambda=\lambda_{N_W}$ of [ward pairs §32](ward-pairs.md), the right side is subexponential in $N_W$. There is no bound here on the required spatial or time diameter $D$ uniform in that parameter. The estimate applies for each actual conditional refill with sufficiently large fixed $D$ and does not price all the $h$'s separately.

### When only the exterior **section data** are retained

There is a stronger statement for a different experiment. Pin $Z,U'$ and retain only the parts of the first arm's measured temporal sections $(-h,h)$ in $\mathcal E_D$. Refill the omitted section data from their true conditional marginal. This may require changing other links in that arm beyond the box. Write $L_{\rm sec}$ for the corresponding first-arm projection. Now $L_{\rm sec} U_i=L_{\rm sec} a_i$ exactly by nesting, so

$$
           \|(L_{\rm sec}\otimes I)D_h\|^2
                         \le C M_{N_W}^4 I_D^{1/4}.             \tag{30}
$$

Indeed $L_{\rm sec}a_i$ is the conditional projection of $L a_i$ on the smaller observation. Repeat the $L^4$ comparison. Thus at fixed witness the fraction lost by the section-only refill tends to one as $D$ increases after the physical limits. For the full-exterior refill this argument would fail because $L U_i=L a_i$ is not implied by the boundary Markov property. Equation (28) avoided that substitution.

Neither (29) nor (30) is a lower bound on the loss from retaining the earlier temporal pair. For example the large box in (28) includes the old layers at many spatial positions. The earlier-pair observation and the full exterior of this box are not nested. Estimates (15) and (23) preserve the earlier layers but still require a lower response on their specific moves. This is the remaining temporal comparison.

## 10. Simultaneous decorrelation on the same weighted walls

One can control the least response of the two-plane, including a direction selected after seeing the entire wall. This costs an extra square compared with the trace estimate (28). Put

$$
  A_Z=Q|_{E_h(Z)},\qquad \alpha_Z=\lambda_{\min}(A_Z),\qquad
  \epsilon_D = C M_{N_W}^2 I_D^{1/8}/\sqrt{P_h},
$$

using compressions and the helper error from (26). The definitions on zero-weight walls are immaterial. The exact equality in (27) gives

$$
       p_h\le e_Z+\sqrt{p_h p_*\,\det A_Z}.
$$

Cauchy in the bare wall law and $\det A_Z\le\alpha_Z\le1$ imply

$$
       E_{\pi_h}\alpha_Z\ \ge\
                \frac{P_h}{P_*}(1-\epsilon_D)_+^2 .              \tag{31}
$$

Restrict the same inequality to the event $B_t=\{\alpha_Z\le t\}$. Then $x=\pi_h(B_t)$ satisfies $x\le\epsilon_D+\sqrt{x t P_*/P_h}$. In particular

$$
                   \pi_h(B_t)\le 2\epsilon_D+t P_*/P_h .         \tag{32}
$$

This bound concerns the one-arm squared change divided by two for **every** conditionally unit row, with the full physical exterior held. Given a fixed $\xi>0$, take $D$ sufficiently large for $\epsilon_D\le\xi/4$ and $t=\xi P_h/(2P_*)$. On at least $1-\xi$ of the determinant-weighted walls the same box then gives loss at least $t$ on each direction. The scale of this lower bound can be as small as ${\rm poly}(N_W)^{-1}\exp(-8\lambda N_W)$ in the witness estimate. The box and $\xi$ are fixed before the original limits.

## 11. An angular redraw moving only Cartan variables

There is a conditional angular implementation of the box lower bound. Use [subgroup refills's two-sample construction, §§2–3](subgroup-refills.md) with the **entire unordered eigenframe** instead of one eigenline. This permits motion along a maximal torus of each active link. The tori are chosen by the conditional samples. They are not fixed color directions in advance.

At each fixed configuration of the retained box exterior, let $\mu(dU)=q(U)dU$ denote the exact normalized Wilson law of the whole first-arm interior link list. Here $dU$ is product probability Haar. Take two independent draws $U,U'$ from this one conditional law, using primes only for this construction. For each free link let $T_e$ be the centralizer of $U'_e U_e^{-1}$ and put $C_e=T_e U_e$. The two given values lie in the same coset. The ratios are regular almost surely by positive absolute continuity, so each $T_e$ is a maximal torus. Neither the centralizer nor the coset changes when the draws are interchanged. Changes of frame conjugate the chosen torus at the initial vertex. Retain the joint label $\mathscr B=((T_e,C_e))_e$ without the relative elements themselves.

The angular update is a two-stage conditional sampler. From the current configuration draw the label by the auxiliary second draw. Then sample the interior from its conditional law given the label and the exterior. In particular both conditional draws after fixing the label have the **same marginal** by symmetry. It follows that for every joint interior reading $f$, at the given exterior,

$$
 \begin{split}
 \operatorname{Var}_{\mu} f
   &=\tfrac12 E|f(U)-f(U')|^2\\
   &\le 2E\,\operatorname{Var}(f(U)\mid\mathscr B).
 \end{split}                                                     \tag{33}
$$

Indeed subtract the common label-dependent mean in the first line and use the square triangle inequality. The new draw at the second stage is independent of the current interior conditional on the label. Its half squared change equals the expectation in the second line **without** the factor two. The kernel leaves the true conditional measure invariant, since it is the product of the label conditional expectation and its adjoint. No error proportional to the number of links or the volume occurs.

For clarity the posterior is different from a restriction of the Wilson density to a prespecified torus. Choose representatives $U_e^0\in C_e$ and write $U_e=t_e U_e^0,\ U'_e=t'_e U_e^0$. In product Haar on the two tori the joint conditional density is proportional to

$$
 q(tU^0)\,q(t'U^0)
       \prod_e \left|\Delta_e(t'_e t_e^{-1})\right|^2,            \tag{34}
$$

where $\Delta_e(t)=\prod_{i<j}(z_i-z_j)$ in terms of its defining eigenvalues. In fact before including $q$, change variables from the two link draws to the first and their left ratio. The latter is Haar independent of the first. Diagonalizing the ratio gives the squared Weyl determinant on its torus. For each unordered pair of eigenvalues the two real off-diagonal directions of the infinitesimal conjugation have absolute Jacobian $|z_i-z_j|^2$, yielding the displayed product. Permutations and fixed normalization factors cancel in the conditional density. Haar disintegration of the first link on its coset and translation to $t'$ give (34). The update uses the **first marginal** of (34), integrating $t'$ with its factor $q(t'U^0)$. Simply discarding the Weyl factor may change the sampler.

Applying (33) first at the actual exterior, then at fixed $Z$, then with the determinant weight gives

$$
 \frac{E|D_h^{\rm Cartan}-D_h|^2}{2P_h}
       \ge \tfrac12 L_{\rm box}
       \ge \tfrac12\sqrt{P_h/P_*}\,(1-\epsilon_D)_+^{3/2}.       \tag{35}
$$

On the walls in (32) the same move retains at least half the lower bound for each unit direction of the selected plane. The move changes only torus variables once the label is fixed. It still requires a genuine conditional auxiliary draw to choose that label and does not provide a cheap simulation of a Wilson box. In a direct product an independently sampled second draw would usually move both factors. To move only the simple factor freeze the Abelian one **before** drawing the two samples and apply (33) to that conditional variance. A lower bound for the joint box variance is then insufficient unless the reading belongs to the simple factor or there is another comparison. Even an Abelian group admits the full box redraw, with its maximal torus equal to the group. Thus (35) is a loss under a particular angular update. The positive non-Abelian transport and projected-force estimates are (10), (13) and (20).

## 12. On typical staples the relative orbit controls a full central part of the one-link draw

For the fundamental $SU(3)$ law one can replace the small moves in (14) by exact conditional resampling on the central part of the one-link distributions, with no power of $b$ in the constant. This is a local bound at the bare scale. It does not assert that a large fraction of the physical two-plane's norm lies on one sparse family of links.

Call the six staples of a selected link regular if the six preferred link values lie in an $\epsilon_0$-ball about one group point, where $\epsilon_0>0$ is a sufficiently small fixed constant. They are determined by the exterior. In that case the one-link density $p$ has a unique maximum $U_0$, and for all $b$ sufficiently large

$$
       p(U)\le C b^4 e^{-c b\,{\rm dist}(U,U_0)^2},
       \quad p(B(U_0,M/\sqrt b)^c)\le C e^{-c' M^2}.             \tag{36}
$$

Indeed the potential per $b$ is a sum of six negative real traces, a uniform smooth perturbation of six copies of one such trace. In the coincident case there is a unique minimum of strictly positive Hessian. On a fixed small convex normal ball about it the Hessian remains strictly positive uniformly under the small perturbation. Outside that ball a positive cost remains by compactness. This proves the global quadratic lower bound from the true minimum. The matching local upper bound follows from the uniform Hessian bound. Normalization on a ball of radius $b^{-1/2}$ and Haar volume comparison in dimension eight prove (36). The ordinary probability of failure of regularity is smaller than every inverse power of $b$ by the bare plaquette tail, since each preferred value differs from the observed link by its incident plaquette up to transport.

Fix a sufficiently large $M$, let $B_p=B(U_0,M/\sqrt b)$, and let $R_p$ condition on membership in $B_p$, keeping the full value outside. Thus $R_p$ redraws from $p$ restricted to $B_p$ when the value is inside and does nothing otherwise. On irregular staples use $R_p=I$. We claim

$$
                       L_p\ge c_M (I-R_p)                        \tag{37}
$$

with $c_M>0$ uniform for large $b$.

Here are details on the singular proposal in §5. Put $H=i\,{\rm diag}(1,-1,0)$, and let $H'$ be its conjugate by the unitary discrete Fourier matrix, multiplied on the conjugator by a scalar to give determinant one. The two centralizers in the Lie algebra intersect trivially. A traceless diagonal matrix that is also circulant vanishes. The tangent spaces to the two conjugacy orbits therefore span the Lie algebra. For $X_i$ on the orbit of $H$, the map

$$
           (X_1,\dots,X_4)\longmapsto
               t^{-1}\log(e^{tX_1}\cdots e^{tX_4})
$$

extends smoothly to the sum at $t=0$. At $(H,-H,H',-H')$ it takes the value zero for all small $t$, and its derivative is surjective at zero time. In local coordinates on the four orbits the Haar orbit densities are positive and smooth. Choose an invertible eight-column minor. The inverse function theorem with the other variables and $t$ as parameters supplies a common ball about zero and a positive lower density there, by integrating the other variables on a fixed smaller neighborhood and using the upper Jacobian bound. Consequently the fourfold proposal has density at least $c b^4$ on a ball of radius $c'/\sqrt b$ about identity.

A fixed number $k_M$ of these four-step groups then has density at least $c'_M b^4$ at every displacement of length at most $2M/\sqrt b$. Divide a shortest geodesic into increments shorter than $c'/(3\sqrt b)$ and integrate each intermediate group point in a ball of radius $c'/(6\sqrt b)$ about the corresponding division point. The Haar volume factors cancel all but one density factor. For a starting point in $B_p$, every individual proposal path of length $4 k_M$ stays within $C_M/\sqrt b$ of $U_0$. On this ball the acceptance probability at each step is bounded below by a positive constant depending on $M$, by the upper quadratic cost about the maximum. Keep the trajectories accepting every proposal. With $P_p=I-L_p$, the kernel $P_p^{4k_M}$ from every point of $B_p$ thus dominates a fixed positive multiple of $p(\cdot\mid B_p)$ on that ball by (36). Use the squared difference form and $I-P_p^{4k_M}\le4k_M(I-P_p)$ by the spectral theorem. This proves (37).

Insert (37) separately in every positive tensor factor of (14), reducing $c_M$ to at most one. For commuting projections a product of the contractions $I-\epsilon(I-R_i)$ has loss at least $\epsilon(I-\prod_i R_i)$, by diagonalizing the projections together. It follows that

$$
 I-E_{\{V_e\}}\bigotimes_e R_{V_e}
  \ \ge\ c_M c_d \left(I-\bigotimes_e R_{p_e}\otimes
                                      \bigotimes_e R_{q_e}\right). \tag{38}
$$

On each matched layer the right side is a **single simultaneous conditional heat bath** on all the regular central components. There is no requirement that every coordinate lie in its central ball. This avoids an exponentially small product probability. The inequality is valid under the full determinant weighting when applied to (15). For fixed positive physical lag $c_d$ stays bounded below. Equation (38) therefore includes the interactions of all orders in the tested endpoint variables even though the relative transporter of every selected pair is preserved.

The coefficient can deteriorate for large $M$, and no typical-staple argument justifies replacing the right side by an unrestricted redraw of every link across a growing volume. Nor does an order-one comparison of two native-scale updates prove a positive physical fraction in either one.
