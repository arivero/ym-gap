# Extra replica information in a conditional Wilson slit

*Analytical working note · OpenAI Codex · December 2026 · [Scope and dependencies](README.md)*

This derivation is provisional. The physical Yang–Mills gap remains open.

Analytical calculation. The target is to bound the part of the stress prediction requiring both private histories after the complete spatial walls have been supplied. The central threshold for a physical gap remains open. The conditional law and slit notation follow [joint-slit-loss §§1–3,6](joint-slit-loss.md). The continuum stress realization uses the hypotheses of [one-slice](../one-slice.md) and [touching-halves §2](touching-halves.md).

**Current conclusions.** Under the pressure and matching inputs, a normalized soft slit interaction of squared norm $\kappa$ has squared projection at most $C\kappa\,\mu^2 D^2$ on an arbitrary compact array of diameter $D$ meeting the wall, by (32). On a strip of normal and time widths $D$ with both transverse coordinates exhausted afterwards the bound is $C\log(2+D)/\log(1/\mu)$, by (33). Neither observation supplies the whole wall as a separate input. If the interaction is reconstructible from a far strip with that input, the additional exterior and posterior hypotheses force a different test. On many arbitrarily thin slits of one fixed compact marginal there must be a measured low conditional diffusion component (45) and two separated temporal regions must carry nearly the same residual (46). Establishing or excluding this conditional information remains open.

The order throughout is the fine limit at fixed physical return size, followed by the large-period limit on the same extraction. All auxiliary boxes keep the actual bare coefficient. The soft scale, the apertures, and finite sets of displacements are fixed before these limits. Statements about their later variation are indicated separately. These are private arguments and the upstream estimates are used with their stated assumptions. The YM Codex analysis checked the signs and normalizations in §§7–10. There has been no independent review of the complete argument.

## 1. Gain from a third ordinary time slice

Use the isotropic periodic Wilson cube with even native side $n$, physical side $R=na$, $H=n/2$, and the returning coefficient fixed. In the 1 direction let $Z=(X_0,X_H)$ be the two full spatial-transfer walls, with every Euclidean time present. Given $Z$, take $m\ge 3$ independent reflected private halves with probability $P_Z$. The complete history of copy $i$ is $A_i$. Its observed temporal section $S_i$ comprises the private spatial links on one specified time layer, or on two specified temporal cuts. Include their shared tangential wall links in every section. In this section the subscript of $S_i$ is a replica index. The wall marginal is the original one for every $m$. If the unnormalized single-half integral is $h(Z)$, the joint density of the replicas contains the original wall weight, the $m$ private Boltzmann factors and **$h(Z)^{2-m}$**.

Use a bounded preparation $B_i=B(Z,A_i)$ supported in one half. For an odd difference $F=B_1-B_2$ put $P_{12}=\mathbb E[\cdot\mid S_1,S_2]$, $P_m=\mathbb E[\cdot\mid S_1,\ldots,S_m]$, $U=P_mF$, $W_{12}=P_{12}F$. Write $W_{ij}$ for the corresponding antisymmetric function of $S_i,S_j$, $W_{ii}=0$. Unless qualified, the projections do not include the full $Z$. In the conditional decomposition of [joint-slit-loss (1)](joint-slit-loss.md) set

$$
 W_{ij}=a_i-a_j+K_{ij},\qquad
 a_i=\mathbb E[W_{ij}\mid Z,A_i]\quad(j\ne i),\qquad
 \rho=\|W_{12}\|^2,\quad \kappa=\|K_{12}\|^2 .
$$

Thus $K_{ij}$ is centered under integration of either private history with the other and $Z$ fixed. All norms average over the true walls. In particular $\kappa$ includes their actual modulation. Introduce the slice observable

$$
 J_m=\frac1m\sum_{j=1}^m(W_{1j}-W_{2j}),\qquad
 c_m=1-\frac2m .
$$

The $a$-part of $J_m$ is $a_1-a_2$. Its joint part is a sum with coefficient $2/m$ on $K_{12}$ and $2(m-2)$ other coefficients of magnitude $1/m$. The distinct unordered pairs are orthogonal by conditional independence. Consequently

$$
 \|J_m\|^2=\langle W_{12},J_m\rangle=\rho-c_m\kappa,\qquad
 \|W_{12}-J_m\|^2=c_m\kappa .                                    \tag{1}
$$

The difference $W_{12}-J_m$ is centered against each $B_i$ by the same calculation, and is measurable on the $m$ sections. Therefore

$$
 \langle U,J_m\rangle=\langle U,W_{12}\rangle=\rho,\qquad
 \boxed{\quad \|U-W_{12}\|^2\ \ge\
             \frac{\rho\,c_m\kappa}{\rho-c_m\kappa} .\quad}        \tag{2}
$$

Use nested Pythagoras and Cauchy. Take the bound as zero for $\rho=0$. With three replicas $W_{12}-J_3=(W_{12}+W_{23}+W_{31})/3$, and the lower bound is $\rho\kappa/(3\rho-\kappa)$. No restriction on the estimator using the third section is made. In particular there is no replacement by a sum of local measurements.

For general skew $W_{12}$ the identical proof up to Cauchy gives

$$
 |\langle W_{12},P_{12}F\rangle|^2
       \le (\rho-c_m\kappa)\|P_m F\|^2
       \le (\rho-c_m\kappa)\|F\|^2 .                             \tag{3}
$$

The second bound permits $m\to\infty$ at each cutoff. The same final inequality follows directly by pairing $a_1-a_2$ with $F$. It provides a pointwise restriction on a fixed normalized slit packet. If the limiting $\kappa$ were one, every fixed bounded one-half difference preparation would pair to zero. Such predictions are dense in the odd single-stress sector under [slit-joint §3](slit-joint.md). Use analyticity in the positive-time half to choose compact preparations in one open box off the wall and antisymmetrize. With $\|P_{12}F-W_{12}\|\le\epsilon$ and $\rho=1$ the resulting bound is $1-\kappa\ge(1-\epsilon)^2/\|F\|^2$ in the limit. The norm on the right is an ordinary Euclidean norm of a bounded representative. Its cost need not be uniform as the mass window changes. This argument leaves a mixed signal possible.

## 2. What the spatial separation buys directly

For a preparation at distance $d>0$ from both perpendicular walls and distance $\tau>0$ from the temporal sections $S=(S_1,S_2)$, the exact Markov comparison is

$$
 \begin{split}
 \|P_m F-P_{12}F\|^2
 &\le \|\mathbb E[F\mid S,Z]-\mathbb E[F\mid S]\|^2\\
 &\le 2\|F\|_\infty^2 I(F;Z\mid S)
 \ \le\ 2\|F\|_\infty^2 I(\operatorname{links}(F);Z,S).
 \end{split}                                                     \tag{4}
$$

Given $S,Z$ the other replicas add no information on $F$. Use projection contraction and conditional Pinsker. With the hypotheses of [area-information (1)–(2)](../area-information.md), take $r=\min(d,\tau)/2$, $N_r$ covering cubes for the support of $F$, and a sufficiently high *fixed* stop $j$ with $r\ge C_0\lambda_{j+1}$ in that note's notation. The final information is at most

$$
 C N_r\left[B_j(1+r/a_j)^4+
              B_{j+1}^C\exp(-c r/\lambda_{j+1})\right].
$$

This estimate has no total-volume multiplier. It saturates once $d$ exceeds the temporal clearance. Dropping $S$ from the conditioning in the conditional information has no general justification.

In the mixed pairing of a predictor on $12$ with a predictor on $13$, independently drawing the two ordinary histories conditional on their observed sections multiplies their two unconditioned densities, identified on the common section, by $m_{123}/(m_{12}m_{13})$. Here $m_I$ denotes the section marginal density on the indicated copies, with the shared links counted once. This follows by disintegration. The ratio can depend on the common private section even in its interior. Also the true three-copy history has the spatial wall factor $h(Z)^{-1}$, which couples the two temporal sides. The movement of a local translation charge in [one-slice](../one-slice.md) uses a dominated reflected Gram and regularity across a single seam. Those hypotheses for this new pairing do not follow from the ordinary marginal. The next calculation separates this issue from locality of the original physical stress.

## 3. A Gaussian control of the corner contribution

This is a control for a proposed kinematic cancellation. It gives no Wilson comparison inequality. Use a massless real scalar in four Euclidean dimensions with covariance $1/(4\pi^2 |z-z'|^2)$. A bounded physical smearing on a time layer means a smooth compact spatial test. At $x_1=0$ condition on the complete perpendicular wall. Subtracting the common harmonic extension gives independent Dirichlet fields on the two open halves. Indeed the covariance of the zero-boundary fluctuation is the original Green function minus its reflected image, by odd extension of the Green equation. The covariance of the common part is the image term, while the cross-half covariance is exactly that same term. At time zero on $x_1>0$ write these three quadratic forms as $D$ for the Dirichlet field, $C$ for the common part, and $D+C$ for the unrestricted field. Thus for $\bar y=(-y_1,y_2,y_3)$,

$$
 D(x,y)=\frac{1}{4\pi^2}\big(|x-y|^{-2}-|x-\bar y|^{-2}\big),
 \qquad C(x,y)=\frac{1}{4\pi^2}|x-\bar y|^{-2}.
$$

Take a nonnegative smooth unit-integral test $f$ supported in a ball of radius $r_*$, centered at the origin and rotation invariant. Put $f_d(x)=f(x-de_1)$, $d>r_*$, and take first the square of the field smeared by $f_d$ at time $t>0$, differenced against its reflected copy. Subtraction of the coincident expectation cancels in the difference. With $\omega=\sqrt{-\Delta}$, the two predicted linear fields from the ordinary slice are smeared by $e^{-t\omega}f_d$ and its reflection. This follows from temporal Fourier inversion of $(p_4^2+|\mathbf p|^2)^{-1}$. The conditional Gaussian variances cancel. Denote the direct and reflected restrictions of $e^{-t\omega}f_d$ to $x_1>0$ by $u,v$. Write $A_i,B_i'$ for the readings of the $i$th independent Dirichlet field against $u,v$. The common harmonic reading has the same value in the two linear predictors. The centered interaction and its squared norm are exactly

$$
 K_{12}=2(A_1B_2'-B_1'A_2),\qquad
 \kappa=8\big[D(u,u)D(v,v)-D(u,v)^2\big].                        \tag{5}
$$

The formula uses conditional Wick expansion only. For $t>0$ the restrictions are linearly independent. Proportionality would extend by real analyticity across the plane, force proportionality after applying the injective multiplier to the reflected test, and contradict disjoint supports. The Dirichlet covariance is positive definite by odd extension.

There is an exact size estimate for the actual extra prediction. With $X_i$ the raw section on each half, the predicted $i$th linear field using $m$ sections is

$$
 (u-v) X_i+L_m\sum_{j=1}^m X_j,\qquad
 L_m=v(D+2C)(D+m C)^{-1}.                                       \tag{6}
$$

Here smearings are written as rows. By exchangeability the linear covariances of the target with $X_j$ have just two possibilities according as $j=i$ or $j\ne i$. The ordinary two-section predictor fixes their difference as $(u-v)D$, and the off-diagonal covariance as $(u-v)C+v(D+2C)$. This proves the normal equations of (6). The inverse can be read in the $D+m C$ covariance completion by Riesz representation. In that metric $D$ and $C$ become bounded commuting forms adding, with weights $1,m$, to the identity.

The correction $\xi_m=L_m\sum X_j-v(X_1+X_2)$ is common to the first two predictions and is orthogonal to the original pair of sections. Gaussianity makes it independent. The conditional variances still cancel in the odd difference, and

$$
 \begin{split}
 \|P_mF-P_{12}F\|^2&=8\,D(u-v,u-v)\,{\rm Var}(\xi_m),\\
 {\rm Var}(\xi_m)&=(m-2)v(D+2C)(D+m C)^{-1}D v^*,\\
 \frac{2(m-2)}m D(v,v)&\le {\rm Var}(\xi_m)\le(m-2)D(v,v).
 \end{split}                                                     \tag{7}
$$

Subtract the variance of the old common term from the new one and use $2(D+m C)/m\le D+2C\le D+m C$ in the normalized metric. The shared time-zero boundary may be interpreted via covariance completions. All tests can first be taken strictly inside the open halves.

For fixed $t>0$, the Poisson kernel of $e^{-t\omega}$ is $t/[\pi^2(t^2+|\mathbf x|^2)^2]$, by Fourier inversion. At $x=dX$, $d^4 v(dX)/t$ tends to $\pi^{-2}|X+e_1|^{-4}$ on $X_1>0$, dominated by $C(1+|X|)^{-4}$. Rescaling the covariance gives

$$
 D(v,v)\sim c_*t^2 d^{-4},\quad c_*>0,\qquad
 |D(u,v)|=O(t d^{-3}),\qquad D(u,u)\longrightarrow v_t>0 .        \tag{8}
$$

For domination use local integrability of $|X-Y|^{-2}$ in three dimensions and integrability of the envelope. The bound on the mixed term follows by integrating the rescaled tail against $|X-Y|^{-2}$ uniformly in $Y$ and using $\|u\|_1\le 1$. Translation of the direct smearing gives the unrestricted variance in the last limit. The image term tends to zero by the same integrable kernel bound and translation. Both $\kappa$ and the extra gain at fixed $m\ge3$ therefore have order $t^2 d^{-4}$.

For a stress example replace the test by $\partial_2 f_d$ and subtract the corresponding square with $\partial_3 f_d$. This is a compactly smeared product representative of the spatial traceless stress, with the two factors smeared separately. The two transverse parities are independent in all three covariance forms. Equations (5) and (7) add for the two components. Now $d^5v(dX)/t$ tends to the corresponding derivative of the previous profile, dominated by $C(1+|X|)^{-5}$, and $|D(u,v)|=O(t d^{-4})$. Thus the powers for the two gains become $t^2d^{-6}$. A sharp unsmeared square at a time layer is not used.

For the continuation of the **projected vector** take $t\to is$ with $0<|s|<d-r_*$ and take the real part before forming a squared norm. The cosine part of the smear has no reflected restriction by finite propagation of the wave equation. The sine part does. On the remote half its kernel is obtained from the Poisson expression at $t=is$, with no singularity because $|x-y|>|s|$ there. Consequently the real part of (5)'s tensor is the negative of that tensor formed with the two restrictions of $\sin(s\omega)f_d$. In particular for the derivative tests and fixed nonzero $s$ it has strictly positive squared norm of order $s^2d^{-6}$ as $d\to\infty$. The same rescaling as in (8) applies. The direct sine smearing has a nonzero unrestricted variance and finite $L^1$ norm, by smoothness on compact sets and the explicit tail. This disproves a cancellation based on locality of the underlying free propagation alone. There is no analytic continuation of an ordinary Euclidean variance asserted here.

## 4. Removing a compact patch of the shared wall

The following finite Wilson identity avoids absolute-continuity comparisons for the full wall posterior. It also identifies which contacts must be covered by an information estimate.

Choose a compact spacetime box $Q$ around a patch of the wall at $x_1=0$, disjoint from the observed temporal sections, with fixed physical clearance there. The box may contain both supports of $F=B_1-B_2$. Write $Z_o$ for the wall data outside its interior. In half $i$ let $T_i$ be the private links of a one-plaquette exterior separator around $Q$. Use enough boundary links that no plaquette meets both the strict interior and the exterior beyond the separator. Include the rest of the separating links on the original wall in $Z_o$. For example take all outside links of all plaquettes incident to the interior links. Use the same convention in the reflected half. The $T_i$ are compact but can approach the wall to native distance one.

Put $O=(Z_o,T_1,T_2)$. Conditional on $Z,T_1,T_2$ the private sections $S_1,S_2$ are independent. Their distributions are kernels $\nu_i=\nu_i(Z_o,T_i)$, with **no** dependence on $Z\setminus Z_o$. Indeed the plaquette factors outside $Q$ separate by private half, and the factors in the interior touch the exterior only on the indicated collar. The shared links of $S_i$ already lie in $Z_o$. This proves the assertion by integrating the exterior with its own normalization, whether or not the interior wall has been observed. It does not require the two kernels at different collars to coincide.

Define the centered joint residual of the actual section function $w(x,y)=W_{12}$ by

$$
 J_Q=w(S_1,S_2)
    -\int w(S_1,u)\,d\nu_2(u)
    -\int w(v,S_2)\,d\nu_1(v)
    +\iint w(v,u)\,d\nu_1(v)d\nu_2(u).                           \tag{9}
$$

It is a function of the actual exterior of $Q$, with no use of its unobserved wall. Conditional on $Z,T_1,T_2$ this same expression is unchanged if $w$ is replaced by $k_Z$, since the removed terms are additive. The two one-variable projections of $k_Z$ are precisely

$$
 L_1=\mathbb E[K_{12}\mid Z,S_1,T_2],\qquad
 L_2=\mathbb E[K_{12}\mid Z,T_1,S_2].
$$

For the first projection the extra $T_1$ does not affect the integral over the second private half, and the other statement follows by exchange. Write $L_0=\mathbb E[K_{12}\mid Z,T_1,T_2]$. Orthogonal projection in the conditional product law now gives the exact identities

$$
 \begin{split}
 K_{12}-J_Q&=L_1+L_2-L_0,\\
 \|K_{12}-J_Q\|^2
  &=\kappa-\|J_Q\|^2=\|L_1\|^2+\|L_2\|^2-\|L_0\|^2 .
 \end{split}                                                     \tag{10}
$$

Thus average control of two **ordinary** one-private-shell projections removes the wall patch itself. This step uses no bound for an entropy with a prescribed outside-wall pin and no change of the distribution of $Z$. The identity works even if a measurement uses every link of the section in each half.

One equivalent formulation uses a true conditional resampling of the interior of $Q$ given its full exterior $\mathcal E_Q$. With $K'$ the residual on the new history, conditional independence and (10) imply

$$
 \tfrac12\|K'-K_{12}\|^2
     =\|K_{12}-\mathbb E[K_{12}\mid\mathcal E_Q]\|^2
     \le\kappa-\|J_Q\|^2 .
$$

In fact, for the two resulting wall configurations $Z,Z'$ with common temporal section boundary, $k_Z(x,y)-k_{Z'}(x,y)$ is additive in $x,y$. Equation (9) removes that entire change at once. For comparison, differentiating with respect to a wall link $e$ off the temporal sections gives

$$
 \partial_e(a_Z(x)-a_Z(y))
   =\int[k_Z(x,u)-k_Z(y,u)]\,
                    \partial_e\log P_Z(A)\,dP_Z(A),               \tag{11}
$$

where $u$ is the private section of $A$. The derivative acts along one fixed group generator and on the normalized density. Its score is the boundary staple derivative centered by its conditional mean. Differentiation is legitimate on the finite compact lattice. The $x,y$-independent integral term cancels, as does the constant term against the mean-zero score. A derivative bound alone would cost a comparison of the posterior wall Dirichlet form to its variance. Equation (10) avoids that comparison.

### Input needed on a complete contact shell

For instance let $Y_i$ be a far strip in the private half $i$ and define
$\epsilon_2=\|K_{12}-\mathbb E[K_{12}\mid Z,S_1,Y_2]\|$. For $|K_{12}|\le B$,

$$
 \|L_1\|\le\epsilon_2+B\sqrt{2I(T_2;Y_2\mid Z)},                  \tag{12}
$$

and likewise with the two copies exchanged. Project the error and then use conditional Pinsker on the centered far predictor. Given $Z$, the entire other half is independent and costs no information. For a fixed unbounded limiting packet replace the second term's input by a bounded interaction approximation of error $\delta$, paying that error once by contraction. Pass to the physical limits before decreasing $\delta$. It is enough to bound the projections in (10) directly. Equation (12) is one sufficient route. It needs one-leg reconstruction, and a compact-versus-far estimate **up to contact with the wall**, or a separate removal of these contacts. An estimate for compact sites a fixed positive distance from the wall does not immediately give it.

### What a surviving joint contribution would imply

If $F$ is supported in the interior of $Q$, then $\langle F,J_Q\rangle=0$. Conditional on the separating data the exterior readings are independent of the interior and their centered residual has mean zero. Also $\langle W_{12},J_Q\rangle=\|J_Q\|^2$ by (9). In particular for $W_{12}=P_{12}F$,

$$
 \|\mathbb E[F\mid\mathcal E_Q]\|^2
        \ge \frac{\rho^2}{\rho-\|J_Q\|^2},\qquad
 \|\mathbb E[F\mid\mathcal E_Q]-W_{12}\|^2
        \ge \frac{\rho\,\|J_Q\|^2}{\rho-\|J_Q\|^2}.                \tag{13}
$$

Pair the exterior projection with $W_{12}-J_Q$ and use Cauchy. A zero denominator for nonzero $\rho$ is precluded by that pairing. More generally the numerator of the first estimate can be replaced by $|\langle P_{12}F,W_{12}\rangle|^2$ for any selected skew section reading, with $\rho=\|W_{12}\|^2$ in the denominator.

Thus vanishing shell projections for every fixed $Q$ would force a surplus in the prediction from the full exterior of every such box, even as the boxes exhaust the positive temporal half after the physical limits. Exact Markov separation of a complete temporal half at fixed cutoff does not interchange that exhaustion with the physical limits. The additional exterior argument used in §11 deals with the order of limits.

## 5. A smaller test and a constraint on its use

For (13) alone write $G_Q=\mathbb E[F\mid\mathcal E_Q]$. This is a bounded deterministic function of the compact separating collar, including its local wall links. For the selected section reading $W_{12}$, one always has

$$
 |\langle P_{12}F,W_{12}\rangle|
 \le \sqrt{\rho-\kappa}\,\|G_Q\|+|\langle G_Q,K_{12}\rangle|.     \tag{14}
$$

Use the exterior measurability of $W_{12}$, then Cauchy on its additive part. Thus it is enough to suppress the pairing with one deterministic compact **two-half** function, even without the full norms in (10). For an off-wall pair of boxes $K_{12}$ itself is exterior-measurable, so the last pairing vanishes exactly. The question concerns boxes enclosing a wall patch.

The YM Codex analysis pointed out a useful sufficient condition. Suppose that a single private compact array $T$ given wall information $Z$ and an extra far reading $Y$ has posterior difference $\Delta=\mathcal L(T\mid Z,Y)-\mathcal L(T\mid Z)$. Suppose that for every bounded deterministic kernel of $T,T'$ and local wall coordinates the pairing with the averaged signed measure $\mathbb E[\Delta\otimes\Delta]$, retaining those local coordinates, is uniformly small. This is the type of test provided by a rigid contact cluster in [short-bridge §4](../bridge-locality.md), with the conditioning variables chosen there. If $G_Q=\langle u(T_1),v(T_2)\rangle$ with pointwise bounded Hilbert vectors depending also on the local common variables, then

$$
 \mathbb E\left\|\int u\,d\Delta\right\|^2
 =\mathbb E\iint \langle u(t),u(t')\rangle\,d\Delta(t)d\Delta(t').
$$

Apply the estimate to this Gram kernel and similarly to $v$. In a two-private-copy prediction with conditionally independent far readings and both one-leg errors small, the mixed part is the inner product of the two vector differences. This follows by conditional tensor projection and double centering. The same holds by approximation with bounded factorization cost at each fixed accuracy. A uniform such factorization for the physical $G_Q$ is open.

### A control for arbitrary skew tests

The two-arm signed comparison alone cannot establish this stronger conclusion. Here is a probability control for that inference only. On a circle of circumference $4M$, $M>1$, draw a uniform origin $x$ and independently a scale $S$ of density $1/(S\log M)$ on $[1,M]$. Treat these as hidden wall data. Given them, let the array $T$ be uniform along the oriented interval $[x,x+S]$. A further uniform angle $\theta$ tilts this law in the coordinate $v=(T-x)/S$ to

$$
 (1+\cos(2\pi v+\theta))\,dv,\qquad 0<v<1.
$$

The mean over the angle is the original conditional law. For the signed difference $\Delta_\theta$, the absolute mass of $\mathbb E[\Delta_\theta\otimes\Delta_\theta]$ is $O(1/\log M)$. Indeed the common origin averages out the first position, while the signed shortest displacement $r$ of two readings has density, for $0<|r|\le M$,

$$
 \frac{1}{2 |r|\log M}
 \int_{|r|/M}^{\min(|r|,1)} (1-u)\cos(2\pi u)\,du .
$$

The full integral from zero to one vanishes. Hence the density is $O(1/\log M)$ for $|r|\le1$ and $O(1/(M\log M))$ for $1<|r|\le M$. In contrast take two independent angles $\theta,\phi$ given the same hidden wall. The deterministic bounded skew test given by the sign of the signed shortest displacement from $T_1$ to $T_2$ has mixed response

$$
 \int_0^1\!\!\int_0^1 \operatorname{sgn}(w-v)
               \cos(2\pi v+\theta)\cos(2\pi w+\phi)\,dv\,dw
         =\frac{\sin(\theta-\phi)}{2\pi}.                        \tag{15}
$$

Indeed subtract the two orderings on $w>v$, then integrate $(1-u)\sin(2\pi u)$ in $u=w-v$. Its mean square over the angles is $1/(8\pi^2)$, independently of $M$. This example isolates a loss under hidden scale modulation. It makes no claim that the Wilson posterior has such a scale. A controlled factorization, a genuine conditional estimate, or a stronger replica test would all change the inference.

## 6. Direct estimate for the soft interaction against every bounded compact array

There is a different way to control an unrestricted compact joint measurement. It uses both transverse momenta of the packet, without invoking far-strip reconstruction or restricting its wall modulation. The argument below uses the finite-cell estimates of the lead Codex analysis’s [short-bridge §§3–4](../bridge-locality.md) and the [growing bridges sixteen-copy argument §§2–4](growing-bridges.md). The new step is to bound the transverse low-frequency projection of a signed test by using a single reflected pair at fixed separation. In particular no count of possible raw estimators appears.

Write $x=x_1$ for the normal, $y,z$ for the two spatial transverse directions and $t$ for the physical Euclidean time. Let $D$ bound the diameter of a compact raw pattern and the normal distance of its support from $x=0$. Enlarge $D$ to at least a fixed large multiple of the reference length $r_0$, and use reference units. The function on the pattern may be any measurable $H$, including a different function at every regulator, with $|H|\le1$. Its placement in $y,z,t$ is arbitrary. Let $W$ be a normalized single-section slit packet with $|p_y|,|p_z|\le c_2\mu$ in its limiting physical representation. The same proof applies to a packet on the two ordinary temporal sections when it has this translation Gram. Write $K=\Pi_{\rm int} W$ with the actual two-wall interaction projection of §1, and assume the common translation Gram limits of [joint-slit-loss §3](joint-slit-loss.md). Then, conditionally on the cell and pressure inputs just cited, for some $\eta>0$,

$$
 \limsup_R\limsup_a\ \sup_{|H|\le1}
                 |\langle K,H\rangle|
       \ \le\ C \exp(CD^{3-\alpha})\,(\mu D)^\eta ,
       \qquad 0<\mu D\ll1.                                      \tag{16}
$$

The supremum ranges over the stated aperture. Constants are uniform for the fixed support proportions below. It suffices to take fixed $D$ and a constant $C_D$ without the displayed growth estimate. The order of limits is the mesh at fixed returning period and bare coefficient, then the period, for each fixed packet and aperture. The packet completion is taken in norm before sending $\mu$ to zero. Equation (16) gives suppression in absolute pairing with bounded measurements, or equivalently in $L^1$ of the corresponding prediction. It does not assert uniform integrability over the changing mass bands.

### A signed measurement in two separated cells

Write $\tau$ for translation. Take a normal displacement interval of radius $h$ comparable to $D$, including its center in the pattern placement. Consider

$$
 B=\sum_i b_i\,\tau_{r_i e_x}H,\qquad
 \sum_i|b_i|\le1,\qquad
 |r_i|\le h,\quad \sum_i b_i r_i^l=0\quad(0\le l\le k).
$$

Assume real coefficients and patterns first. Use a transverse coordinate $j=y$ or $z$. Reflect $B$ across a plane perpendicular to $j$ a fixed distance $L/2$ beyond its center, with $L$ a sufficiently large multiple of $D$. Let $B'$ denote the reflected copy. For fixed $k,D$, the ordinary Wilson law satisfies

$$
 \limsup_R\limsup_a|\mathbb E[B B']|
     \le C e^{C D^{3-\alpha}} e^{-c k}.                          \tag{17}
$$

The placement avoids the opposite plane on large periods and permits site-plane rounding. The following details are relevant since the displacements are transverse to the reflection normal.

Apply the packing of [short-bridge (5)–(6)](../bridge-locality.md) on the ordinary cube to the **one** compact cell factor $BB'$. Use a cell side $d$ a fixed sufficiently large multiple of $L$, so all displacements fit far inside. In the sixteen-copy integral of that cell, isolate the marked pair in either of two transfer orientations, $j$ or $x+j$. To isolate along $j$, use the three shifts along $e_j+e_i$ on the groups $\nu_j=\nu_i$, one for each $i\ne j$, as in [the sixteen-copy proof (11)](growing-bridges.md). To isolate along $x+j$, use instead

* an axial shift in $j$ of the copies with $\nu_j=0$,
* a shift along $e_j+e_i$ of the copies with $\nu_j=\nu_i$, for each of the two remaining coordinates $i\ne x,j$.

Here $\nu\in\{0,1\}^4$ labels the center $d(1/2+\nu)$, with the mark at zero bits. Each of the two diagonal shifts admits the separated two-group diagonal transfer of the cited proof. The first shift uses the two disjoint axial groups at $j=d/2,3d/2$. The other shifts, while real, perturb these gaps by at most $O(d/1024)$. With the three shifts in $[d/1024,2d/1024]$, the copies having the same unshifted $x+j\bmod 2d$ as the mark are exactly those with $\nu_x=\nu_j$. Among them the mark alone receives all three positive displacements of this coordinate. The others miss at least $d/1024$, and the opposite group is at nominal separation $d$. There is therefore room to move only the first member $H$ of the marked pair in either of the respective transfer directions, leaving its partner $B'$ fixed. Their mutual separation in that coordinate has size $L$ up to $O(D)$. The full other fifteen factors need only their suprema.

In more detail, in the marked cell replace $B$ by the two-parameter pattern

$$
       H_{p,q}=\tau_{p(e_x+e_j)+q e_j}H .
$$

For $|p|,|q|\le h$ on the mesh, the preceding argument with orientation $x+j$ and fixed real $q$ shows that the **unshifted** replicated integral, with $H_{p,q}$ at the mark and all other factors fixed, admits polynomial approximation in $p$ of degree $l$ with error $C_d e^{-cl}$ in fine upper limit. Indeed at the opened gaps the transfer trace is holomorphic on a disk of radius at least $3h$, with the original diagonal half-translation retained. Taylor approximation prices every normalized annihilator of degree $l$. Undo the three group shifts on that signed integral by the slit estimate [growing bridges (12)](growing-bridges.md), and use duality on the finite real grid. Apply the same reasoning with orientation $j$ and fixed real $p$ for the $q$ variable. These two approximation conclusions concern the *same* unshifted integral. The shifted geometries may differ.

To pass to both variables, interpolate each at $l+1$ rounded Chebyshev nodes of its interval. The interpolation norms on the mesh are $O(1+\log(l+1))$ in fine upper limit, since $l$ is fixed before the mesh limit and the nodes converge. The one-variable best errors just obtained bound the tensor interpolation error by $C_d(1+\log(l+1))^2 e^{-cl}$, uniformly in the remaining factors. Taking $p=r,q=-r$ gives a polynomial of degree at most $2l$ in the desired axial shift $r$. Set $l=\lfloor k/2\rfloor$ and use the original annihilator in the marked pair alone. The sixteenth root decreases the exponent by a fixed factor. Ordinary packing removes the large-volume logarithmic costs, proving (17). This argument does not assume holomorphy in a spatial coordinate for a fixed arbitrary boundary condition.

For the dependence on $D$, in the small comparison cube normalize the axial and diagonal transfer powers by $p_{\rm cube}(d_*)$ with $d_*$ a sufficiently small fixed fraction of $d$, still at least $r_0$, rounded down. Every slab used for a Hilbert–Schmidt estimate in these moves can be chosen to have twice its length at least $d_*$, by borrowing length on the free side of the mark. The proof of [growing bridges (6)–(8)](growing-bridges.md) then uses this reference cube throughout. The only large scalar in the replicated integral is bounded by $\exp((2d)^4[p_{\rm cube}(d_*)-p_{\rm cube}(R)])$, at most $\exp(Cd^{3-\alpha})$ by [diagonal pressure (17)](../diagonal-pressure.md). The same estimate controls the small-cell normalization in the packing. All aperture ratios and slit harmonic measures stay fixed.

### Averaging in the two transverse directions

Take a square of $N^2$ translates of $B$ spaced $2L$ in $y,z$. Write $A_N$ for the corresponding normalized translation average. For any two different members choose an axis in which their positions differ by at least $2L$. Reflect across a plane perpendicular to that axis, at distance $L/2$ from the first member towards the second. Both members are on opposite sides, with the other reflection plane far away. Reflection Cauchy on the actual cube gives a bound for their ordinary correlation by the square root of (17), since the second reflected norm is at most one. This uses the same fixed small pair at every separation. Thus

$$
       \limsup_R\limsup_a\|A_N B\|^2
          \le N^{-2}+C e^{CD^{3-\alpha}}e^{-c'k}.                 \tag{18}
$$

The orientation can be chosen separately for each pair. The diagonal terms use only $\|B\|_\infty\le1$. All translations and the number $N$ are fixed at each packet before taking the limits.

Use the invariant translation space generated by $W$ in the ordinary limiting Hilbert realization, with the actual wall projection included. Its image under $\Pi_{\rm int}$ has the same transverse momentum restriction, since that projection commutes with the two translations. No assertion is needed about the momentum of a function after imposing a particular wall. For a finite-grid formulation, put $U_y,U_z$ equal to the commuting translations by $2L$ in the two directions with the common mesh roundings. Their joint spectral measure on $K$ is bounded by the one on $W$. The latter converges weakly on the two-torus to the pushforward of the stated physical measure, by the Gram limits at every fixed integer pair of translations. In particular the mass on $K$ outside any fixed open neighborhood of that compact support tends to zero.

Take $N=\lfloor c_*/(\mu L)\rfloor$ with $c_*>0$ small enough in terms of $c_2$. The two geometric averages defining $A_N$ then have product modulus bounded below by a fixed positive number on a neighborhood of the spectral support. By spectral Cauchy and (18),

$$
 \limsup_R\limsup_a |\langle K,B\rangle|
       \le C\big(\mu D+e^{CD^{3-\alpha}}e^{-c''k}\big).           \tag{19}
$$

One can first take compact packet approximants and pay the remaining transverse spectral leakage by their norm error. This Fourier bound avoids charging a displacement error for each translated mode. Its use of unconditional momentum is legitimate because it tests the **whole** $K$ against an ordinary compact array without supplying extra wall coordinates to that array.

### Continuing the pairing

For $f(r)=\langle K,\tau_{r e_x}H\rangle$, (19) bounds the distance from polynomials of degree $k$ on every fixed mesh interval of the indicated size. Use the same quotient duality as [short-bridge (8)](../bridge-locality.md). Complex readings follow by real and imaginary parts. On an interval of placements wholly inside one private half, $f=0$ exactly by conditional centering. The displacement needed to reach the original placement is $O(D)$. The Chebyshev extrapolation of [short-bridge (9)](../bridge-locality.md) with a fixed sufficiently small new fraction of each interval costs at most

$$
       C\exp(CD^{3-\alpha})\sqrt{E+\mu D}
$$

for a previous bound $E$. Indeed choose the degree so that the exponentially decreasing term in (19) is at most $E+\mu D$ while the extrapolation factor grows at most as $e^{c'' k/2}$. The number of enlargements is bounded independently of the diameter because the intervals scale with $D$. This proves (16).

For example (16) tends to zero when $D=o((\log(1/\mu))^{1/(3-\alpha)})$, with $D$ chosen before the physical limits at each packet. If the measured variable is a bounded function of an entire fixed shell crossing the wall, it is covered without any product expansion. For (14) the conclusion is useful when the ordinary supremum cost of the shell prediction times the right side of (16) is small. Neither the size of that cost for a normalized shrinking-band preparation nor the exhaustion of a full transverse layer follows from the estimate. The two-wall posterior test of (10) allows unrestricted *additional* wall inputs and is a different question.

## 7. A diagonal reflection for compact measurements in the ordered limits

The large constant of (16) can be removed by first deriving a local reflection statement on the actual cube. The issue at finite period is the half-translation at the end of the diagonal transfer. The argument here keeps it through the change of law. It uses [diagonal pressure §§2–3,7–8](../diagonal-pressure.md), [short-bridge §§3–4](../bridge-locality.md) and the diagonal group placements just given in §6. No continuum rotation postulate for a cutoff-dependent reading is used.

Take $u=x+y,\ v=x-y$ in physical coordinates. Reflection $\theta_u$ about $u=0$ sends $(x,y)$ to $(-y,-x)$ with the ordinary link inversions. Translation by $a(e_x+e_y)$ increases $u$ by $2a$. Write $n=R/a$ even and $N=n/2$. In the diagonal transfer let $P$ denote one **full** step with its Perron factor removed, $J$ translation by $R$ on the $2R$ circle of $v$, and

$$
       Z_J=\operatorname{Tr}(P^N J),\qquad Z_l=\operatorname{Tr}P^l .
$$

The spectator periods are $R,R$. Use the spectator links and the independent Gaussian splitting variables of [diagonal pressure §2](../diagonal-pressure.md) at a diagonal cut. Denote by $p_l$ the integral kernel of $P^l$ in this reference measure. Give each half step the square root of the full normalization. The alternating parity layers have unitarily equivalent full steps, by translating one lattice direction. Products with an odd number of half steps are maps between these two spaces. Reflection in any layer gives their adjoints. In particular a path of $j$ half steps times its adjoint has diagonal given by $p_j$, which is a kernel of $j$ **full** steps.

The actual diagonal cut has density $p_N(\sigma,J\sigma)/Z_J$. Draw two independent full circles given this cut and reflect one. From the two sides retain $b,c$ **half steps** respectively with $b+c=N,\ |b-c|\le1$. The resulting law $Q$ on the central path through $\sigma$ has the original marginal on either arm. Put

$$
       L(\sigma)=\frac{p_N(\sigma,\sigma)}{p_N(\sigma,J\sigma)} .
$$

Here $L\ge1$ by kernel Cauchy and the translation symmetry, and

$$
              \mathbb E_Q\log L\le \log Z_N-\log Z_J .            \tag{20}
$$

All kernels are strictly positive in the transfer variables almost everywhere. For a nonnegative function $H$ of the retained path, write $B(H)$ for its inserted open kernel on those $N$ half steps. The two unobserved returning arms, of lengths $2N-b,2N-c$ half steps, satisfy the pointwise Cauchy bounds

$$
  K_{2N-b}(\xi,J\sigma)
       \le \sqrt{p_{N-b}(\xi,\xi)\,p_N(\sigma,\sigma)}
$$

and its $c$ counterpart, with $K_j$ denoting the appropriate alternating $j$-half-step kernel. Split off $N$ half steps on the side of $J\sigma$. In the density of $Q$ the two completed arms are divided by $Z_J p_N(\sigma,J\sigma)$. Dividing also by $L$ cancels the diagonal terms. Integrating the outer endpoints by Cauchy gives

$$
       \mathbb E_Q(H/L)
       \le Z_J^{-1} (Z_{N-b}Z_{N-c})^{1/2}\,
                     \|B(H)\|_{\rm HS}.                           \tag{21}
$$

This holds with raw links retained inside each slab. In particular $B(1)B(1)^*$ has trace $Z_N$. Apply $\mathbb E_Q\log H\le\log\mathbb E_Q(H/L)+\mathbb E_Q\log L$ for the exponential test used below. There is no inverse moment assumption on the twisted kernel.

### Returning the unshifted double to ordinary axial packing

The Hilbert–Schmidt integral is on an untwisted diagonal ring of periods $(N,N),(n,-n)$ in native coordinates, with the two spectator periods $n$. In raw units it has the Perron factor removed for $N$ full steps. Its equivalent axial periods are $(N,N),(0,2n)$, by taking twice the first period minus the second. Thus the $x$ period is $R/2$ with a translation in the $2R$ circle of $y$.

Let $p_R=p_{\rm cube}(R)$ be the raw log pressure. Multiplying the untwisted *raw* ring by $e^{-p_R R^4}$ gives a measure of mass $Z_N/Z_J$, since the original twisted ring is precisely the returning cube with the same full-step normalization. This mass is at least one, and its log is $O(R^{3-\alpha})$ in fine upper limit. Indeed drop the axial translation and shorten the pure $y$ period $2R$ to $R$ in the pressure bound. Shortening all sides to $R/2$ and using [diagonal pressure (17)](../diagonal-pressure.md) gives the assertion. Also $\log Z_l=O(R^{3-\alpha})$ for $l=N,N-b,N-c$, by the common diagonal envelope [diagonal pressure (6),(16)](../diagonal-pressure.md) at a sufficiently small fixed fraction of $R$. In particular $|\log Z_J|=O(R^{3-\alpha})$. These comparisons apply with the upper limit in $a$ at each fixed $R$.

Pack at least $c_d R^3$ tangent translates of one bounded real cluster $A$ in a fixed neighborhood of $u=0$. Use transverse translations in the two spectator directions and in $(1,-1)$, with $v$ restricted to $|v|\le R/32$. They preserve the central diagonal layer, $J$, and the law $Q$. Use a spacing large compared with the fixed cell side $d$, so the resulting placements are in disjoint Cartesian cells on the axial packing grid. For the last family take equal and opposite increments in $x,y$, so the grid need not be tilted. Define $H=\exp(\lambda\sum A_i)$.

The ring in (21) has two groups of clusters, near $u=0$ and $u=2ac=R/2+O(a)$, up to a change of orientation. The first is in a narrow $x$ band about zero and the second in a narrow $x$ band about $R/4$. The restriction on $v$ ensures fixed macroscopic slack. Cut at $x=R/8,3R/8$ up to grid rounding, in the unoccupied bands. The axial trace pairs the two open kernels with a unitary translation at a join. Use Hilbert–Schmidt Cauchy to drop the translation. Each square norm folds **one** group into an ordinary untwisted axial box of $x$ side $R/2+O(a)$, $y$ side $2R$, and two spectators $R,R$, with the corresponding reflected group across its ends. Their scalar normalizations $e^{-p_R\cdot\mathrm{volume}}$, taken with exponent $1/2$, multiply to the original normalization. The marked clusters use only raw links. The diagonal Gaussian splittings can be integrated out before making this axial cut.

Apply the unnormalized packing [short-bridge (5)](../bridge-locality.md) on these two boxes. Its upper bound on the log mass and on the log masses after shortening each side by at most $2d$ remains $O_d(R^{3-\alpha})$ by shortening all sides to $R/3$ in the pressure. No lower bound on this axial box mass is needed. The fixed small-cell roots are the ordinary axial ones also for the reflected clusters. Axis permutations and reflections preserve them. In (21) the two axial Cauchy powers and the outer square root leave exactly one linear small-cell cost per translate. More explicitly each of the two axial boxes has twice the number of packed translates and enters to the power $1/4$. Expanding the exponential, using the root $z_*(A)$ for a linear term and $C_d\|A\|_\infty^j$ for powers $j\ge2$, gives

$$
    \limsup_R\limsup_a |Q A|\le
                       \limsup_R\limsup_a z_*(A).                 \tag{22}
$$

Indeed the error before taking the large-period limit is bounded by $C_{d,\|A\|_\infty}(\lambda+R^{-\alpha}/\lambda)$ for sufficiently small fixed $\lambda>0$. Use both signs and then let $\lambda$ decrease. The same estimate for the original law follows by direct packing. Compactly supported patterns can be selected separately at each cutoff with a common finite supremum bound.

### Local diagonal positivity

Take $A=\sum_i b_i\,\tau_{r_i(e_x+e_y)}H_0$ for any bounded compact raw pattern $H_0$, with the annihilator conditions in §6. The diagonal placements there isolate the entire marked pattern with no second member needed. The spectral estimates on the opened gaps and undoing the three displacements give $z_*(A)\le C_d e^{-ck}$ in fine upper limit. Thus by (22) the difference $(Q-\omega_R)\tau_{r(e_x+e_y)}H_0$ admits exponential polynomial approximation on every fixed short displacement interval. It vanishes on an open range of placements for which the whole pattern is inside one arm. The Chebyshev continuation of [short-bridge (8)–(9)](../bridge-locality.md) or a finite overlapping chain of analytic intervals gives

$$
       \limsup_R\limsup_a\ \sup_{|H_0|\le1}
                       |(Q-\omega_R)H_0|=0                       \tag{23}
$$

on every fixed compact aperture crossing the diagonal plane. In particular for every bounded compact raw $F$ strictly in $u>0$,

$$
       \liminf_R\liminf_a\ \omega_R[(\theta_u\overline F)F]\ge0.  \tag{24}
$$

The corresponding $Q$ expectation is a squared conditional norm by construction. The reflection fixes the spectator and Gaussian splitting data at the joining layer. The same result holds at any translated lattice diagonal plane, including planes with odd native layer index, by a lattice translation. The assertion concerns the ordered limit on compact measurements. The finite cube still carries its signed spectral insertion $J$.

## 8. Compact estimates with an ordinary $L^2$ budget

Here is the improvement of (16) that uses (24). For any fixed diameter $D$ and a family of bounded compact raw $H$ as in §6, the supremum bound may now depend on $D,\mu$ and on a fixed approximation label. Use the same physical limits as before. Let $M_H$ be an upper limit of its **ordinary** $L^2$ norm. Then

$$
        \boxed{\quad
        \limsup_R\limsup_a |\langle K,H\rangle|
                   \le C M_H\,(\mu D)^\eta ,
                  \qquad 0<\mu D\ll1 .\quad}                     \tag{25}
$$

The constants depend only on fixed support proportions and the transverse bandwidth convention. The result also passes to a norm limit of bounded compact readings in that same aperture. In particular the aperture may grow as $o(1/\mu)$ when changed **after** the ordered limits for each packet. There is no finiteness assumption uniform across the family on the pointwise bound used to prove (23).

### Separated correlations with no large pressure constant

For clarity, work on a simultaneous extraction of the finitely or countably many compact translated patterns needed for any given comparison. In direction $e$ equal to an axial basis vector or $e_x+e_j$, use the sesquilinear form $\langle f,g\rangle_e=\lim\omega_R[(\theta_e\bar f)g]$ on compact patterns strictly on the positive side of the corresponding plane. It is positive semidefinite by axial reflection or (24). The norm of one vector is bounded by the ordinary $L^2$ norm by Cauchy. All bounded finite sums are permitted. Translation by $s e$ into the half is symmetric for the form, by ordinary translation and reflection. It is contractive, since Cauchy gives

$$
       \|\tau_{s e} f\|_e^2
          \le\|f\|_e\,\|\tau_{2s e}f\|_e
$$

and all the norms at doubled displacements are at most the ordinary norm. It is positive by reflecting halfway between the two translated insertions. For a diagonal displacement by $j$ full steps this midpoint is the admissible layer $u=ja$. Axial link reflections can be avoided by restricting to even steps, as detailed below.

The resulting semigroup gives the following local interpolation fact. If patterns $A,B$ have a gap $g>0$ in the $e$ direction measured in the translation parameter, then

$$
        \lim \omega_R[B\,\tau_{s e} A]
                 =\langle b,e^{-(s+g_*)H_e}a\rangle_e,\qquad
                                      s>-g_* ,                  \tag{26}
$$

where $0<g_*<g$, $H_e\ge0$, and $\|a\|_e\le M_A,\ \|b\|_e\le M_B$. Translate the positive pattern toward the plane by $g_*$ first, leaving strictly positive margins on both sides, and use the reflected conjugate of the negative pattern. Only a fixed fraction of the available gap is needed. A component killed by every positive translation can be omitted from (26). The important consequence is a holomorphic bound $M_A M_B$ for $\Re s>-g_*$.

Here are details on the mesh passage in (26), so that the resulting bounds apply also to variable annihilator grids. A fixed positive translation into an open half has the same limit for any mesh realization differing by $o(1)$. For positive axial translations one can use link reflection directly. The axial Wilson kinetic kernel is a Gaussian Gram product as in [diagonal pressure §2](../diagonal-pressure.md). For separated patterns leaving the crossing links free, the lattice reflection across a midpoint between slices gives positivity by splitting that kinetic factor, integrating the crossing links and retaining the spatial gauge projection. Alternatively the fixed-cell approximation for separated axial translations in [short-bridge §4](../bridge-locality.md) gives this mesh continuity with a bound depending on the suprema. Apply that estimate to the **ordinary** compact pair, translating in the separation direction, with the two bands still disjoint. The same continuity in the diagonal direction follows from the second placement in §6 with bounded suprema. Exponential polynomial approximation on a fixed interval first at fixed order and then increasing the order suffices. For fixed order, bounded polynomials have a uniform modulus there by the Markov derivative inequality. These estimates apply to arbitrary bounded sequences of the other pattern as long as it stays separated. This also justifies using even axial grids for the midpoint argument and rounding back afterwards.

One may therefore construct the translation operators first on a countable dense additive subgroup using arbitrary nearest admissible mesh placements, with the same pairings on different roundings at positive gaps. For vectors with support strictly inside the open half, the gap to the reflected pattern is positive even at displacement zero. The same ordinary-pair continuity gives continuity there and hence strong continuity by contraction. The positive self-adjoint semigroup on the quotient completion has the representation in (26) by the spectral theorem. Equivalently a rational-time construction follows by taking the unique positive roots of a fixed unit-time contraction, with its zero spectral subspace removed if necessary. Uniformity of the polynomial bounds on the mesh follows by subsequence extraction. Any putative violation has the same uniform approximation and continuity estimates with fixed supremum bounds, so along a subsequence its one-dimensional pairing converges uniformly on compact subintervals to (26). This argument first fixes all apertures and finite supremum bounds, and only then uses the ordinary $L^2$ constants in the limit.

### Applying the two orientations

Return to the pair $B,B'$ in (17). Its two bands are separated in both $j$ and $x+j$ by fixed large multiples of $h$ in the respective translation parameters. For $|p|,|q|\le h$, use (26) for $H_{p,q}$ and $B'$ in the moving direction with the other parameter real and fixed. An orientation reversal is harmless. By Cauchy's estimate the one-variable polynomial error of degree $l$ is at most $C M_H^2 2^{-l}$. Here $\|B'\|_2\le\|H\|_2$ by construction. The extraction argument of §8 allows the other real parameter, the signed coefficients in $B'$, and all compact patterns to vary with the mesh. Tensor interpolation and the signed sum as in §6 now give

$$
       \limsup_R\limsup_a|\mathbb E[B B']|
                        \le C M_H^2 e^{-ck}.                     \tag{27}
$$

There is no replication factor left in (27). Reflection Cauchy in the average of §6 uses the ordinary norm $M_H$ for the other reflected factor. Thus (18) is bounded by $M_H^2(N^{-2}+C e^{-c'k})$, and (19) by $C M_H(\mu D+e^{-c''k})$. Normalize by $M_H$, with the zero case following directly from Cauchy. The same finite Chebyshev propagation proves (25).

An application to the compact shell in (14) only needs the cost $M_{G_Q}=\|\mathbb E[F\mid\mathcal E_Q]\|$ itself. Combining (14) and (25) gives, in the limiting Hilbert realization for each fixed packet and box,

$$
        |\langle P_{12}F,W_{12}\rangle|
            \le \big(\sqrt{\rho-\kappa}+C(\mu D)^\eta\big)
                           \| \mathbb E[F\mid\mathcal E_Q]\|,     \tag{28}
$$

for a normalized packet ($\rho=1$). The shell prediction of a bounded compact preparation has the required fixed aperture by the Wilson Markov property. One can first keep the preparation fixed and, if its shell norms stay bounded, improve its accuracy within that aperture. This is a lower bound on the required exterior prediction. An upper bound for these exterior norms or a proof that a compact part of the actual section suffices would be additional input. Neither is supplied by the diagonal reflection argument.

## 9. A linear aperture bound and the energy–momentum inequality behind it

The power in (25) can in fact be taken to be **one**. For this it suffices to use second spatial differences, since the interaction is orthogonal to an entire half. Here is a derivation including the cone estimate for arbitrary compact raw measurements. This uses §7 in both diagonal orientations, obtained from one another by axial reflection.

### A two-coordinate energy cone

Use the positive $j$-transfer of §8 in a transverse coordinate $j$. For any compact positive-side raw pattern with vector $h$ in this reflection Hilbert space, the commuting translation generators $H_j\ge0$ in $j$ and $P_x$ in $x$ satisfy

$$
                 E_j\ge |p_x|                                  \tag{29}
$$

on their scalar joint spectral measure on $h$. This is only the indicated two-coordinate inequality. No identification of the whole representation with a continuum gauge theory is needed. To construct the commuting spatial translations, first use the isometric action on compact vectors at a countable dense set of shifts. A pattern and its $j$-reflection have strictly separated $j$-bands. Strong continuity in $x$ for such vectors follows from the uniform two-parameter approximation of §6 after ensuring their $j+x$ separation. For this last separation one may first translate each positive-side pattern sufficiently far into $j>0$. Those translated vectors are dense in the orbit space of each pattern under the positive-time and spatial translations. Indeed the positive-time semigroup has no kernel at positive times, and a vector orthogonal to every sufficiently late translate is orthogonal to its whole positive-time trajectory by analyticity. Thus continuity extends by isometry, and the commuting real translation action and its Stone generator are defined. One can equivalently do the following computation on the delayed vector only, since the delayed spectral weight differs by a strictly positive factor.

For details, after a fixed such delay let $\rho_h$ be the joint measure. On the positive quadrant $s_+,s_->0$ put

$$
 C(s_+,s_-)=
      \int e^{-(s_++s_-)E_j+i(s_+-s_-)p_x}\,d\rho_h .
$$

This is the actual limiting pairing of the reflected pattern and the pattern translated by $s_+(e_j+e_x)+s_-(e_j-e_x)$. In each diagonal coordinate separately it extends to $\Re s_\pm>0$ with bound $M_H^2$ by (26), while the other parameter is real and positive. The other translation leaves the corresponding diagonal separation unchanged, and the preliminary delay makes both separations strictly positive. The ordinary norm of either raw pattern is unchanged by translation.

Here is an elementary simultaneous continuation. For $T>0$ define $s_\pm=(T/2)e^{w_\pm}$ and multiply $C$ in these variables by $\exp(-w_+^2-w_-^2)$. On real arguments this is integrable. In either variable it is holomorphic on the strip $|\Im w_\pm|<\pi/2$ for the other variable real. Shifting the contour in just the coordinate of larger absolute Fourier frequency shows that for every $b<\pi/2$ its double Fourier transform is bounded by

$$
       C_b M_H^2\exp[-b\max(|\xi_+|,|\xi_-|)] .
$$

Indeed the Gaussian factor makes the end integrals vanish uniformly and costs at most $e^{b^2}$ in that shift. Fourier inversion and removal of the Gaussian therefore continue $C$ to $|\Im w_+|+|\Im w_-|<\pi/2$, with a bound independent of $T$ on every compact subregion in the two $w$'s.

Set $s_\pm=(T\pm z)/2$. For $|z|<T$ both real parts are positive, and the sum of the absolute arguments of $1\pm z/T$ is less than $\pi/2$. In fact the two arguments have opposite signs and the real part of $(1+z/T)(1-\bar z/T)$ is positive. Thus on $|z|\le cT$, $0<c<1$, the continuation is bounded by $C_c M_H^2$ uniformly in $T$. On the real diameter it is the characteristic transform of the positive measure $e^{-TE_j}d\rho_h$ in $p_x$.

For completeness, analyticity of that transform gives the even moments by applying centered differences of order $2l$ at zero. The nonnegative integrand $(2\sin(\delta p_x/2)/\delta)^{2l}$ gives finiteness by Fatou, and then dominated convergence identifies the moment. Taylor summation of the even terms at $z=icT$ gives

$$
             \int e^{-T E_j}\cosh(cT p_x)\,d\rho_h\le C_c M_H^2.
$$

The limit $T\to\infty$ precedes $c\uparrow1$ and follows the ordered physical limits at each fixed $T$. Any positive measure on $c|p_x|>E_j$ contradicts the uniform bound. This proves (29). The proof can use the completion on a countable set of displacement grids and real continuation, so no measurability of a field indexed simultaneously by all continuum points is required.

### Differences with summable transverse correlations

Use $D$ as in §6 and choose a displacement $q$ a fixed multiple of $D$ so the two translates of the whole pattern by $q e_x,2q e_x$ lie strictly in one half. Define

$$
       B=(I-\tau_{q e_x})^2 H .
$$

Every transverse translate of either removed reading is still a one-half function. It follows that $\langle K,\tau_\perp H\rangle=\langle K,\tau_\perp B\rangle$ for every transverse translation $\tau_\perp$. If two transverse placements differ in one transverse coordinate $j$ by a distance $r\gg D$, reflect at the midpoint in that coordinate. The two reflected norms in Cauchy's inequality are the norms of second differences of the respective $j$-reflection vectors, each with at least $r/4$ of positive $j$-propagation. By (29),

$$
   \left\|e^{-(r/4)H_j}(1-e^{iqP_x})^2\right\|
             \le C(q/r)^2
$$

on either cyclic subspace, using $|1-e^{iv}|\le |v|$. The initial norms are at most $M_H$. With the trivial ordinary bound for smaller $r$, the translated correlations of $B$ consequently satisfy

$$
        |\langle B,\tau_\perp B\rangle|
              \le C M_H^2 (1+r/D)^{-4},
        \qquad r=\|\tau_\perp\|_\infty .                          \tag{30}
$$

All statements here concern limits or upper limits at each fixed finite separation. The midpoint can be rounded to a native reflection plane. Only its positive gap as a fixed fraction of $r$ is used. Even the full three-dimensional tangential grid, including $t$, has summable decay in (30), by using $j=t$ for the largest separation when needed.

Use the two-dimensional average $A_N$ of §6 now with spacing $D$ and $N=\lfloor c_*/(\mu D)\rfloor$. Summing (30) over the difference grid gives $\|A_N B\|^2\le C M_H^2/N^2$. The spectral lower bound for the multiplier on the transverse support of $K$ yields

$$
       \boxed{\quad |\langle K,H\rangle|
                   \le C\sqrt{\kappa}\,M_H\min(1,\mu D) .\quad}    \tag{31}
$$

Here use the direct ordinary Cauchy bound for large $\mu D$. This improves (25), including the explicit factor $\sqrt\kappa$. When $K$ is only specified by a choice of limiting norm, the estimate holds on the corresponding extraction. For a limiting measurement in the norm closure of compact bounded measurements of the same aperture, use ordinary Cauchy for the approximation error. Likewise, bounded approximations to $K$ at each fixed packet justify testing an arbitrary unit-$L^2$ conditional projection on the raw compact aperture. In detail the projection of each bounded approximant is bounded by the same supremum and differs in $L^2$ from the projection of $K$ by at most the initial error. Applying (31) to those bounded projections before letting the error decrease proves

$$
      \limsup_R\limsup_a
           \big\|\mathbb E[K\mid\text{whole compact array}]\big\|^2
                    \le C\kappa\min(1,\mu^2D^2).                  \tag{32}
$$

The bounded approximants needed here are supplied for each fixed packet by the one-slice inputs. The estimate is for arbitrary nonlinear joint measurements of the whole patch. It allows ordinary wall links in the patch. It does not supply the rest of the wall to the estimator.

The same argument has two useful variants.

* If the transverse spectrum lies in intervals of half-widths $\delta_y,\delta_z$ about arbitrary centers, modulate the two averages by the corresponding phases and use rectangular lengths. The right side in (31) has factor $C\prod_{j=y,z}\min(1,\sqrt{\delta_jD})$. Shrinking the bandwidth at fixed center does not require changing the normal support estimate.
* For one arbitrary aperture per grid position, take bounded readings $H_i$ with ordinary norms $M_i$. The same reflection calculation gives mixed bounds $C M_i M_j(1+|i-j|_\infty)^{-4}$ for the differenced readings. Hence $|\langle K,\sum_i H_i\rangle|\le C\sqrt{\kappa}(\sum_i M_i^2)^{1/2}$ for any finite list, by summability in at most three tangential directions. This last result charges the **sum of the individual squared norms**. It is not a bound for one nonlinear function on the union of arbitrarily many apertures, or for a sum with uncontrolled cancelling summands.

In (28) for a normalized packet the coefficient can now be taken as $\sqrt{1-\kappa}+C\sqrt\kappa\,\mu D$. A live soft interaction therefore requires either appreciable excess norm on exteriors of boxes of diameter $o(1/\mu)$, or probing supports at least of transverse order $1/\mu$ to retain a fixed fraction of that interaction. Such supports are physically allowed. This has not excluded the soft branch.

## 10. A strip with unrestricted transverse exhaustion

The same energy cone applies with $j=t$. The estimate below is uniform in the two spatial transverse diameters and uses no bound on a sum of local coefficients. Keep only the geometric restrictions

$$
            |x|\le D,\qquad |t|\le D
$$

in physical coordinates, with $D\ge1$ in the chosen units. First allow any fixed bounded transverse extent and then the closed Hilbert span of that exhaustion. In particular the bounded arrays used before exhaustion can be arbitrary joint functions across the wall. The constants are independent of their transverse extent. The time-zero packet can be translated with respect to the center of the time interval without changing the frequency argument.

For the slit packet with $\mu_\lambda\asymp\mu$ and $L_\mu=\log(1/\mu)$ from [touching-halves §2](touching-halves.md), let $\mathcal A_D$ be this closed subspace. Then

$$
       \boxed{\quad \|\Pi_{\mathcal A_D} K\|^2
                    \le C\frac{\log(2+D)}{L_\mu} .\quad}          \tag{33}
$$

For the proof take a bounded pattern $H$ of ordinary norm $M_H$ and $B=(I-\tau_{q e_x})^2 H$ as in §9 with $q=3D$. Pairing $K$ against $B$ is the same as against $H$. The temporal version of (30) needs only the indicated bounds on $x,t$, since the preliminary delay for both diagonal directions uses just these two widths. The positivity proof (23) is first used for each fixed full compact support, and its constants there no longer enter (29).

Use the ordinary unitary time translations at some fixed physical grid of spacing $d$ between $D$ and $2D$. Their spectral measure on $B$ on the angle circle has a density bounded by $C M_H^2$ relative to probability Lebesgue measure, by summability in (30). There is no need for ordinary norm continuity of a cutoff-dependent reading at zero time. On $K$ the spectral measure is bounded by the corresponding measure of $W$ since time translations commute with the wall projection. By [joint-slit-loss (7)](joint-slit-loss.md), the latter has Fourier coefficients $\int e^{-|n|d E}d\rho_W(E)$. Thus it is a mixture of Poisson kernels with parameters $e^{-d E}$.

To keep track of the large grid spacing, separate first the energy range $d E\ge1$. Its mass is bounded by $C\log(2+D)/L_\mu$ from the normalized integral $|\widehat h(q)|^2dq/(2E_\lambda(q))$, splitting at $1/d$ and a fixed reference momentum. When $d E<1$, every dyad of $d E$ has mass at most $C/L_\mu$. Indeed the integral of $dq/E_\lambda(q)$ on an energy dyad is uniformly bounded, including the dyad containing its threshold. The Poisson density in this range is bounded by $C d E/((d E)^2+\vartheta^2)$ for $|\vartheta|\le\pi$. Its mass on a dyad $\delta/2<|\vartheta|\le\delta$ is at most $C\min(\delta/(d E),d E/\delta)$. Summing over the energy dyads shows that the low-energy part of the spectral measure costs $C/L_\mu$ on **each** angle dyad.

Now apply spectral Cauchy separately on the angle dyads $\delta=2^{-j}\pi$, $j\ge0$. The $B$-mass there is at most $C M_H^2\delta$. The low-energy contribution to the bound is at most $C M_H\sum_j\sqrt{\delta/L_\mu}$. For the high-energy contribution use a single Cauchy over the dyads and its total mass bound above. This proves $|\langle K,H\rangle|\le C M_H\sqrt{\log(2+D)/L_\mu}$ and hence the final inequality in (33) by projection. There is no atom at zero in the fixed positive-mass window. A sharp time section fits inside any fixed positive collar. The limit over increasing transverse boxes is taken after the physical limits, with the same bound on their union. An estimator using the entire transverse torus at each regulator may have additional information.

## 11. What follows with the rectangular exterior estimate

The subsequent [outer shells and coordinator calculation (1),(15)–(16)](outer-shells.md) supplies the exterior upper bound left open in §4, with the hierarchy, posterior screening and pressure assumptions stated there. The bound is used at each fixed bounded representative. Its cost need not be uniform in a sequence of soft bands.

Work in an ordinary Hilbert limit on a simultaneous extraction, enlarging the chosen lists as needed. Let $\mathscr L$ be the closure of bounded raw measurements with any fixed compact physical support. Let $\mathscr L_{\pm t}$ denote the two corresponding closures with support strictly in $t>0$ or $t<0$, respectively. Each test has positive temporal clearance which may vary during approximation. Then for the normalized sharp-section stress reading,

$$
             W\in\mathscr L_{+t}\cap\mathscr L_{-t}.              \tag{34}
$$

Indeed take a positively padded bounded preparation. In [the exterior comparison (15)](outer-shells.md) the bottom of $Q$ is at strictly positive time $\delta=s^{-1/8}$, and the conditional prediction from the full exterior is an ordinary bounded function **of the compact boundary** by the plaquette Markov property. It belongs to $\mathscr L_{+t}$ at every fixed $s$. Its norm distance to the single-slice prediction tends to zero as $s\to\infty$ after the physical limits. Time reflection fixes every raw spatial section reading at zero, giving the other inclusion. Finally take the norm completion of the prepared vectors. This argument does not assert localization on the exact time-zero links. The same proof works in any axial orientation for a fixed bounded preparation inside one side and its boundary predictor.

For a fixed $s_0$ let $\mathscr M_{s_0}$ be the closed joint observation subspace generated by all bounded compact measurements lying a strictly positive distance from $x=s_0$. Both sides are allowed in one measurement and the clearance is decreased only in the exhaustion. Suppose that the interaction $K$ has vanishing one-leg error in reconstruction from a far strip of the second half given $Z,A_1$ in the sense of [short-bridge §6](../bridge-locality.md). Use a strip whose near edge tends to infinite physical distance in the admissible order. Then

$$
    K\perp\mathscr M_0,\qquad
    \|(I-\Pi_{\mathscr M_0})W\|^2\ge\kappa .                      \tag{35}
$$

For each fixed compact joint observation its second-half links fit a bounded aperture with positive clearance. The projection in [short-bridge (17)](../bridge-locality.md) supplies the whole other half and the two complete walls. Its bound tends to zero, using bounded approximants for $K$ first. Pass to the closure. The second assertion follows by pairing $K$ with $W$. In particular $\Pi_{\mathscr L}K\in\mathscr L\ominus\mathscr M_0$ and $\|\Pi_{\mathscr L}K\|\ge\kappa$. This local part is nonzero whenever the interaction has nonzero mass. Thus (34)–(35) locate the remaining obstruction in a time-zero reading which cannot be determined from the union of **all compact spacetime data off one perpendicular plane**. Merely making the allowed transverse region arbitrarily large does not remove that obstruction.

For each of the boxes in [the exterior estimate (15)](outer-shells.md), (10) also gives an actual lower bound on the two one-shell responses. In the fixed packet limit and then increasing the boxes, $\|J_Q\|\to0$ and hence $\|L_1\|^2+\|L_2\|^2-\|L_0\|^2\to\kappa$. Use $\|J_Q\|\le\|W-P_{\rm ext}F\|$ when $W=P_{12}F$, or first approximate the selected $W$ in that norm. The contacts with the perpendicular wall are essential in these responses. The estimates in §§9–10 without the additional wall data do not control the $L_i$.

## 12. Time averaging and the required cost of erasing a slab

The following lower bound on a necessary cost uses the actual conditional Wilson replicas and the positive prior of [independent heat](../independent-heat.md). It is useful when seeking a conditional Poincaré estimate. It does not assume a mixing rate for that prior.

At fixed packet and small $T>0$, use the nested temporal predictions $W_i=\mathbb E[F\mid X_{-i},X_{n/2+i}]$ of [joint-slit-loss (12)](joint-slit-loss.md) for a fixed compact approximation, with $N=\lfloor T/a\rfloor$. In this paragraph $X$ denotes the complete temporal section. Set $D_T=\|W_0\|^2-\|W_N\|^2$. Choose $T$ before the final choice of the preparation. Nested Pythagoras and the one-slice inputs give

$$
    \sum_{i<N}\|W_i-W_{i+1}\|^2=D_T,\qquad
    \sup_{i\le N}\|W_i-W_0\|\le\sqrt{D_T}.
$$

The limiting $D_T$ can be made arbitrarily small at the fixed packet by first taking small $T$, then good approximation, using the endpoint comparison in [joint-slit-loss §5](joint-slit-loss.md). At the final placement use $\|W_N\|\ge\|\mathbb E[F\mid X_{-N}]\|$ before passing to the reflected norm by the one-slice result. Thus the loss is bounded above by the initial two-cut square minus the final single-cut square at finite cutoff. No single-section error is divided by $a$.

Apply the independent Gamma heat coupling $Y\to X$ on all the disjoint pairs of sections $i<N$ at once. Let $u_i=\mathbb E[W_i\mid Y]$ and $u=N^{-1}\sum_{i<N}u_i$. For each $i$, $W_{i+1}$ uses none of the links in pair $i$, so conditional least squares, independence of the heat increments, and [touching-halves (3)](touching-halves.md) give

$$
 2(m_h-1)s_h\,\mathbb E_\nu\sum_e|\nabla_e u_i|^2
 \le\|W_i-u_i\|^2\le\|W_i-W_{i+1}\|^2,
 \quad m_h=\lceil K_0 b\rceil,\quad s_h=c_0/b^2 .
$$

The gradients of the $u_i$ have disjoint link sets. The errors $W_i-u_i$ are independent and centered conditional on $Y$. This yields

$$
 \begin{split}
       \|u-W_0\|&\le \sqrt{D_T}+\sqrt{D_T}/N,\\
       \mathbb E_\nu\sum_e|\nabla_e u|^2
           &\le C b\,D_T/N^2
            \le C b\,a^2 D_T/(T-a)^2.                           \tag{36}
 \end{split}
$$

In particular time averaging obtains the extra factor $a$ which a single-time trace estimate would otherwise have to provide.

Suppose $\kappa>0$ and the reconstruction premise of (35) holds. Choose the fixed $T,F$ above to make $\|u-W\|\le\sqrt{\kappa}/4$ on the physical tails. By strong continuity of the normal translations of the **packet**, choose $h>0$ so $\|\tau_\sigma W-W\|\le\sqrt{\kappa}/4$ for $|\sigma|\le h$, with shifts along $x$. No continuity of a wall-conditioned predictor has been assumed. For every fixed finite list of such shifts,

$$
       |\langle \tau_\sigma K,u\rangle|\ge\kappa/2                 \tag{37}
$$

in the limiting comparison. Indeed $\langle\tau_\sigma K,\tau_\sigma W\rangle=\kappa$. Also $\tau_\sigma K$ annihilates every bounded compact **prior** measurement $Y$ at a positive distance from $x=\sigma$. To see this, condition that measurement on the whole raw history. Its conditional mean uses only its own links and their one-plaquette halo by [touching-halves §1a](touching-halves.md), even when all other sections were also heated. Now apply the translated (35). The same holds by completion in the coupling.

For $\ell>0$, let $d_\sigma^2(u,\ell)$ be the squared distance to the closure of bounded prior observations of compact support outside $|x-\sigma|<\ell$. By (37),

$$
         d_\sigma^2(u,\ell)\ge\kappa/4 .
$$

Take $m\ge c h/\ell$ centers in $[-h,h]$ separated by $3\ell$ and use only $\ell\ll h$. Define the energy in the corresponding slab in the same extraction as

$$
        E_\sigma(u,\ell)=
           \lim \frac{1}{b a^2}\,
             \mathbb E_\nu\sum_{|x_e-\sigma|<\ell}|\nabla_e u|^2 .
$$

Extract the finitely many nonnegative terms first and use link midpoints in this definition. Equation (36) gives $\sum_\sigma E_\sigma(u,\ell)\le C D_T/T^2$ in the limit. Consequently a uniform estimate on this family of the form

$$
        d_\sigma^2(u,\ell)\le C(\ell) E_\sigma(u,\ell)+o_\ell(1)    \tag{38}
$$

would require $C(\ell)\gtrsim 1/\ell$, with constants depending on the fixed packet, $T,F,h$ and $\kappa$. If the limiting $D_T=0$, even a finite such bound fails for small $\ell$. Thus **any** $C(\ell)=o(1/\ell)$ with vanishing average additive error rules out this nonzero far-readable interaction. The usual inverse-Dirichlet-scale guess $C(\ell)\asymp\ell^2$ is much stronger than needed.

There are two distinct requirements in (38). A full-slab conditional variance estimate would use all exterior links, possibly at unbounded transverse distances before the physical limits. Here one must also localize the resulting prediction to the compact exhaustion, or bound the difference by a vanishing error. Neither that localization nor a uniform physical slab estimate for the actual prior follows from a one-link spectral margin. The argument does not replace the Wilson dynamics by an auxiliary relaxation rate.

## 13. Compact representatives with a summed raw Wilson gradient

There is a way to avoid using the prior generator in §12. It uses two facts together. The backward channel of the all-link Gamma heat has a uniform score bound, and the expanding rectangles of [outer shells (15)](outer-shells.md) can be moved on **all faces**. The resulting representative depends only on a fixed compact raw region in the actual Wilson law. This makes its erasure estimate a question about a compact marginal. The YM Codex analysis has a complementary estimate using a fixed measured level and its last stochastic channel in [bridge-patches](bridge-patches.md).

### Returning from the positive prior

Apply the exact [independent heat](../independent-heat.md) on every link, with the normalization of §12. For a test $A$ of the latent field $Y$ put $V(X)=\mathbb E[A(Y)\mid X]$. Then

$$
       \mathbb E_\mu\sum_e|\nabla_e V|^2
              \le C b\,\mathbb E\operatorname{Var}(A(Y)\mid X).   \tag{39}
$$

Here $\mu$ is the original Wilson probability. The constant is independent of the volume. A test of a compact set of prior links returns to its raw one-plaquette halo by [touching-halves §1a](touching-halves.md).

To see (39) let $p_t$ be the bi-invariant link heat kernel with generator $\Delta$ in the metric $-\operatorname{Tr}$. For a unit generator $D$ of left multiplication write $f=\log p_t$ and $g=D^2 f$. Since the translation is isometric, $D$ commutes with $\Delta$ and differentiates the squared metric gradient by the ordinary product rule. Therefore

$$
      (\partial_t-\Delta-2\nabla f\cdot\nabla)g
                      =2|\nabla D f|^2\ge 2g^2 .
$$

The scalar lower solution $-1/[2(t-\epsilon)]$ from a positive starting time $\epsilon$ and the compact maximum principle give $g\ge-1/(2t)$ on sending $\epsilon$ to zero. Summing eight directions gives $\partial_t\log p_t=\Delta f+|\nabla f|^2\ge-4/t$, so $t^4 p_t$ is nondecreasing. These calculations are for positive times and all endpoint group elements.

For the Gamma mixture $k=\int p_t\,d\Gamma(m_h,s_h)$ one obtains

$$
              D^2\log k\ \ge\ -[2(m_h-5)s_h]^{-1}.               \tag{40}
$$

Indeed log differentiation adds a nonnegative variance to the weighted average of $D^2\log p_t$. The conditional time law has density proportional to $t^4p_t$ against the Gamma law of shape $m_h-4$, scale $s_h$. An increasing tilt can only reduce the mean of $1/t$, giving (40) for $m_h>5$. One may first truncate the integral away from zero and infinity, and take limits using the smooth positive kernel at the fixed large shape in use. For example its representation multipliers are $(1+s_h C_\lambda)^{-m_h}$. For large $b$ they give absolutely summable derivatives through order two by the polynomial weight count of [joint-slit-loss (9)](joint-slit-loss.md).

Let $v$ be an arbitrary product tangent vector with constant generators on the links, and $S_v=\sum_e D_{v_e}\log k(Y_e^{-1}X_e)$, differentiating the output. The original density is the integral of the product kernels against the positive prior. Twice differentiating its logarithm gives exactly

$$
  \operatorname{Var}(S_v\mid X)
      = D_v^2\log\mu(X)
           -\mathbb E\!\left[\sum_e D_{v_e}^2\log k(Y_e^{-1}X_e)
                                               \,\middle|\,X\right]
      \le C b\sum_e |v_e|^2 .                                    \tag{41}
$$

The first Hessian has the upper bound by bounded plaquette incidence and compact link matrices. The second uses (40) and conjugation invariance of the metric. Now $D_v V=\operatorname{Cov}(A,S_v\mid X)$, so conditional Cauchy and tangent duality prove (39). This uses the spectral norm of the score covariance, with no sum of marginal information prices.

### A moving compact boundary

Fix the packet and any approximation tolerance $\epsilon>0$. Choose a bounded preparation $F$ compact in the positive temporal side so that $P_{12}F$ approximates $W$ in ordinary norm to much better than $\epsilon$. Use one complete raw temporal section for $P_{12}$. By [the rectangular exterior upper estimate (15)](outer-shells.md) one can choose one fixed compact open rectangle $Q_0$ containing $F$, whose lower temporal face has positive time $d_0$, such that

$$
       \|G_0-P_{12}F\|\le\epsilon/4,\qquad
               G_0=\mathbb E[F\mid\mathcal E_{Q_0}]
$$

on the ordered upper limits. Here and below choose slack in the tolerance to absorb rounding. Choose a fixed $0<T<d_0/2$, $N=\lfloor T/a\rfloor$, and expand **each** of the eight faces outwards by $i$ steps to get $Q_i$, $0\le i\le N$. Define $G_i=\mathbb E[F\mid\mathcal E_{Q_i}]$. These exteriors decrease, all still contain the original section, and

$$
    \|G_i-P_{12}F\|\le\|G_0-P_{12}F\|,\qquad
    \sum_{i<N}\|G_i-G_{i+1}\|^2
          =\mathcal D:=\|G_0\|^2-\|G_N\|^2
          \le\|G_0-P_{12}F\|^2 .                                \tag{42}
$$

The Markov property makes $G_i$ a function of the tangential links of its boundary. Distinct boundaries have disjoint link sets, including near corners, because the whole preceding closed box is strictly inside the next open box. Moving just the time faces would not give this property.

In the all-link coupling put $A_i=\mathbb E[G_i\mid Y]$, $A=N^{-1}\sum_{i<N} A_i$, and $G=N^{-1}\sum_{i<N} G_i$. Each $A_i$ uses only its own prior boundary. Conditional on $Y$, the $G_i-A_i$ for distinct $i$ are independent and centered. Using the adjacent $G_{i+1}$ as a predictor with independent heat data gives

$$
         \|A-G\|^2=N^{-2}\sum_{i<N}\|G_i-A_i\|^2
                              \le\mathcal D/N^2 .
$$

Thus the raw posterior $V=\mathbb E[A\mid X]$ obeys $\|V-G\|^2\le\mathcal D/N^2$ and $\mathbb E\operatorname{Var}(A\mid X)\le\mathcal D/N^2$. Equations (39)–(42) prove

$$
 \boxed{\quad
       \limsup_R\limsup_a\|V-W\|\le\epsilon,\qquad
       \limsup_R\limsup_a\frac{1}{b a^2}
           \mathbb E_\mu\sum_e|\nabla_e V|^2
            \le C\,\frac{\limsup_R\limsup_a\mathcal D}{T^2}
            <\infty .\quad}                                     \tag{43}
$$

The test $V$ is bounded by the fixed $\|F\|_\infty$, on a fixed compact one-plaquette enlargement of the moving boundaries. It uses the original raw variables. The constant need not be uniform as accuracy or the preparation changes. Reflection across time zero gives a second choice entirely in the negative side. This is a compact raw gradient estimate obtained without assuming that a local measurement on an enlarged exterior agrees with an arbitrary single-section algebra.

### A required low conditional spectrum on many compact slits

The compact representative permits the following sharper use of (37). Fix $\epsilon<\sqrt\kappa/4$ and choose $V$ as in (43). Fix a compact rectangle $\Lambda$ containing its support with positive clearance. It may be enlarged arbitrarily **before** the physical limits. Let $\mu_\Lambda$ be the actual marginal of the raw Wilson law there. Its conditional probabilities have positive smooth densities at each fixed regulator. No new action on $\Lambda$ is postulated.

Take $m\ge c h/\ell$ centers as in §12, with $\ell>0$ fixed. For center $\sigma$ let $A_\sigma$ be all the links of $\Lambda$ in $|x-\sigma|<\ell$ by midpoint, and $B_\sigma$ the remaining links there. In the reconstruction premise of (35), translation gives $\|\mathbb E[\tau_\sigma K\mid B_\sigma]\|\to0$ for each fixed center, by the compact positive-clearance estimate. Hence

$$
    \liminf_R\liminf_a\ \mathbb E\operatorname{Var}(V\mid B_\sigma)
        \ \ge\ \kappa/4 .                                        \tag{44}
$$

This uses only bounded compact raw conditioning. It is not permissible to add the entire exterior of $\Lambda$ to $B_\sigma$ in (44). The sum of the energies on $A_\sigma$, on the other hand, is at most $C_V b a^2$ by (43). Thus on at least half the centers on the tails the local energy is at most $C'_V b a^2\ell/h$. The choice may depend on the regulator. One can instead extract the energy shares for the fixed finite list first.

For these centers consider the positive diffusion $D_\sigma$ in the $A_\sigma$ variables with their actual conditional law given $B_\sigma$. Its Dirichlet form is the sum of squared group gradients on those links. Constants are the kernel at each conditioning value. Denote by $V_\sigma=V-\mathbb E[V\mid B_\sigma]$. Direct spectral integration gives, for suitable fixed $C_1$ depending on the packet and $V,h,\kappa$, and all sufficiently fine tails on this list,

$$
          \big\|\mathbf1_{(0,C_1 b a^2\ell]}(D_\sigma)
                              V_\sigma\big\|^2
                          \ge \kappa/8.                          \tag{45}
$$

Indeed take the variance at least $3\kappa/16$ in (44), and charge the higher spectral part its energy divided by $C_1 b a^2\ell$, at most $\kappa/16$. Since $|V|\le\|F\|_\infty$, the conditional squared norm in (45) is at most $\|F\|_\infty^2$ on every fiber. It is therefore at least $\kappa/16$ on a set of exterior values of probability at least $\kappa/(16\|F\|_\infty^2)$. The estimates use the same fixed $V$ as $\ell$ decreases after the physical limits.

Equivalently the compact marginal must pay a conditional Poincaré ratio at least $c_V/(b a^2\ell)$ on a positive proportion of the translated slits. Even a bound $C_\Lambda/(b a^2)$ *uniform in small physical widths* on these measured modes would rule out the reconstruction premise with $\kappa>0$. The criterion is for the true compact marginal and involves the averaged response of a fixed bounded witness. A conditional spectral bound on the same variables given **more** exterior links, or on independent one-link rotations alone, need not apply to it. This is a residual open estimate. An alternative is the [YM Codex analysis’s stopped-level slit estimate](bridge-patches.md), where the law and the scale of the gradient budget are different.

### The two temporal copies of this witness must agree

Take $V_+=V$ in (43), $V_-=\theta_t V$, where $\theta_t$ is ordinary reflection in time zero. Enlarge $\Lambda$ to include both compact supports. They lie on opposite sides with a fixed positive time gap, because $T<d_0/2$ and the halo is one native step. They have the same energy bound. At each slit center let

$$
       v_\pm=V_\pm-\mathbb E[V_\pm\mid B_\sigma].
$$

The time-zero $W$ is reflection-fixed, so $\|v_+-v_-\|\le 2\epsilon$ in upper limit. By (44) their norms are at least $\sqrt\kappa/2$. Thus

$$
  \Re\langle v_+,v_-\rangle\ \ge\ \kappa/4-2\epsilon^2,\qquad
  \frac{\Re\langle v_+,v_-\rangle}{\|v_+\|\|v_-\|}
                \ge 1-8\epsilon^2/\kappa .                       \tag{46}
$$

These are averages with the same actual $B_\sigma$ in both predictions. In particular with $A_\sigma^\pm$ the slit portions of the two compact supports, conditional Pinsker gives

$$
 I(A_\sigma^+;A_\sigma^-\mid B_\sigma)
      \ \ge\ \frac{(\kappa/4-2\epsilon^2)^2}
                       {2\|F\|_\infty^4}                         \tag{47}
$$

for $\epsilon<\sqrt\kappa/4$ in the ordered lower limits. Indeed the conditional covariance is the difference of the mean of $\overline{V_+}V_-$ under the joint and product conditional laws. The two predictors may use every common pin in $B_\sigma$. Bounds (45) and (46) can be requested together, using the sum of the two gradient budgets when selecting the centers. Hence low conditional eigenvalues alone would not explain this route. The required information has to be recoverable on both of two separated temporal regions of an arbitrarily thin slit. No lower bound uniform in the ordinary supremum cost as $\epsilon$ decreases is asserted in (47).

## 14. Which single-section states carry the transfer cone

We consider the joint domain of composition and the cone in a two-section innovation test. The answer uses the full compact positive-side closure, and separates a possible zero-transition part.

Let $\mathcal S$ be the ordinary Hilbert subspace of complete raw spatial-section readings at $t=0$, on the simultaneous limiting realization. Include the actual conditional projections in the extraction. Write $\Pi$ for that orthogonal projection, $U_h$ for a positive ordinary time shift, $\theta$ for time reflection and $P_h=\Pi U_h|_{\mathcal S}$. These are the original periodic section operators before taking limits. Put

$$
       \mathcal C=\mathcal S\cap\mathscr L_{+t}.
$$

For any bounded raw compact $F$ strictly in positive time, [short-bridge (1)](../bridge-locality.md) at the antipode and the ordinary reflected Gram give

$$
          \|[F]\|_{\rm OS}^2
          =\langle\theta F,F\rangle=\|\Pi F\|^2 .
$$

Here reflection acts linearly and the Hilbert pairing conjugates its first argument. By [the exterior argument (15)](outer-shells.md), as in (34), $\Pi F\in\mathscr L_{+t}$. Both assertions pass to ordinary norm closure. In particular $\Pi\mathscr L_{+t}=\mathcal C$, since $\Pi g=g$ on $\mathcal C$. The OS space of these compact positive-side patterns is therefore isometric **onto** $\mathcal C$. It is unnecessary to assume that all raw section functions have this property.

On this isometry the temporal semigroup in (26) acts by $P_h$. Indeed for $g\in\mathcal C$ choose compact positive-side approximants in ordinary norm, shift them by $h$ and project by $\Pi$. The results tend to $P_hg$, so the assertion follows from the OS construction. Spatial translations commute with $\Pi$ and act by the same translations under the isometry. Consequently on $\mathcal C$

$$
              P_h=e^{-hH},\qquad P_h P_k=P_{h+k},\qquad
                    H\ge |P_x|                                 \tag{48}
$$

for every spatial coordinate $x$, in the joint spectral sense. Here $P_x$ denotes the spatial momentum, distinguished from the positive-time operators by its coordinate subscript. Equation (29) passes by closure. Mesh shifts and compositions at finitely many fixed times can be realized on a common extraction, or directly by compact approximation and the short-bridge comparison. All section operators are self-adjoint by ordinary stationarity and reflection.

If $g\in\mathcal S$ can be approximated in norm by bounded compact raw patterns in arbitrarily thin collars about $t=0$, then $P_h g\in\mathcal C$ for every $h>0$. To see this take a collar narrower than $h$, translate the approximants and use the same exterior realization for their projections. Self-adjointness and invariance of $\mathcal C$ show that $g-\Pi_{\mathcal C}g$ is annihilated by every $P_h$, $h>0$. This part is possible for raw microscopic randomness and should not be given a finite positive-time generator. It vanishes in particular from the multiplier $P_h(I-P_h^2)$.

The same conclusion holds when one fixed finite temporal collar suffices. For $h$ beyond that collar width the previous argument applies. For $g_\perp=g-\Pi_{\mathcal C}g$, the actual full-section autocorrelation at $h>0$ is a positive spectral sum of exponentials in $h$ with exponents equal to energy differences, by inserting the section multiplication operator into the periodic trace. Its sum at $h=0$ equals $\|g_\perp\|^2$. Interchanging the two energy indices, or using reflection for complex readings, pairs each positive energy difference $\lambda$ with its reverse. The kernel for a normalized such pair is $(e^{-h\lambda}+e^{-(R-h)\lambda})/(1+e^{-R\lambda})$, at least $e^{-h\lambda}/2$. The null-transfer part contributes only at zero. Thus vanishing at one fixed positive time in the ordered limits forces all bounded-$\lambda$ mass to vanish. At any other fixed positive time the large-$\lambda$ tail is exponentially small. This gives $\langle g_\perp,P_h g_\perp\rangle=0$ for every $h>0$, hence $P_hg_\perp=0$ by positivity. This last reasoning does not apply just from an approximation requiring unbounded temporal widths.

For the two open halves used by the NewtonLean Codex analysis, let $\mathcal X=\mathscr L_{-t}$, $\mathcal Y=U_h\mathscr L_{+t}$, $J=U_h\theta$, with $h>0$. The map $V=\Pi|_{\mathcal X}$ is the corresponding coisometry onto $\mathcal C$, by time reflection. The transfer across the gap has the exact form

$$
       P=\Pi_{\mathcal X}J|_{\mathcal X}=V^*e^{-hH}V .
$$

This follows by pairing two compact negative-side representatives and then applying (48) to their reflected OS vectors. In the spectral resolution of the spatial shift by $h$, with angle $-\pi\le\vartheta\le\pi$, one has $0\le P\le e^{-|\vartheta|}I$ since all aliases of $hp_x$ have absolute value at least $|\vartheta|$. For $f\in\mathcal X$, $v=f-Jf$, the same resolution gives

$$
      \|\Pi_{\mathcal Y}v\|^2=\|(I-P)f\|^2
           \ge \tfrac12(1-e^{-|\vartheta|})\|v\|^2
$$

fiberwise, by $\|v\|^2=2\langle f,(I-P)f\rangle$. This verifies the cone input for the specialist's spatial-prefix calculation. The half spaces here are the closures of compact observations in those regions.

### A measured slow component with bounded physical energy

The compact slit test in (45) can also be made on a purely positive-time compact rectangle $\Lambda_+$ surrounding the support of $V_+$, with a fixed time clearance $d>0$. Use only its own $B_\sigma^+$ off the slit, not the reflected rectangle. Equations (44) and (45) still apply to this choice. Write $R_\sigma=V_+-\mathbb E[V_+\mid B_\sigma^+]$. Since $\|W-V_+\|\le\epsilon<\sqrt\kappa/4$,

$$
       |\langle W,R_\sigma\rangle|
           \ge \|R_\sigma\|(\|R_\sigma\|-\epsilon)
           \ge \kappa/8.                                       \tag{49}
$$

On the centers selected by the gradient budget, let $\tau=c/(b a^2\ell)$ and $B_\sigma^{\rm slow}=e^{-\tau D_\sigma}R_\sigma$ with this compact marginal diffusion. These are still bounded readings in $\Lambda_+$, since the conditional heat flow is Markov. The spectral inequality $(1-e^{-x})^2\le x$ gives
$\|B_\sigma^{\rm slow}-R_\sigma\|^2\le C_V c/h$. Choose $c>0$ fixed sufficiently small to keep at least $\kappa/16$ in (49) after this smoothing. The auxiliary time here filters a measurement, with no identification with physical propagation.

Let $g_\sigma=\Pi B_\sigma^{\rm slow}$. The preceding OS identification gives $|\langle W,g_\sigma\rangle|\ge\kappa/16$. Since the compact measurement has physical clearance $d$, (48) also gives

$$
      g_\sigma=e^{-(d/2)H}u_\sigma,\qquad
      \|u_\sigma\|\le 2\|F\|_\infty .
$$

Thus choosing $E_0$ so $2\|F\|_\infty e^{-d E_0/2}<\kappa/32$ retains an overlap at least $\kappa/32$ below the **same fixed physical energy** $E_0$ as $\ell$ decreases. Momentum in every coordinate there is bounded by $E_0$ by (48). Only the compact slit conditional generator and the width of its auxiliary filter change. In particular very small conditional eigenvalues entirely invisible to the physical stress could not meet this necessary test.

There is a stronger choice along a sequence with $\kappa\ge\kappa_*>0$. Since $\|g_\sigma\|\le\|R_\sigma\|\le1+\epsilon$, charge the physical high-energy tail to $W$ instead. The slit profile gives

$$
       \|\mathbf1_{(E_0,\infty)}(H)W\|^2
          \le C\frac{1+\log(1/E_0)}{\log(1/\mu)}
           \qquad (2c_2\mu\le E_0\le 1).
$$

Indeed the normal integration then starts at $|q|\ge E_0/2$, with rapid decay above unit momentum. Choose any fixed sufficiently small $\gamma>0$ in terms of $\kappa_*$ and this profile bound. For $E_0=\mu^\gamma$ and sufficiently small $\mu$, the retained physical overlap is still at least $\kappa/32$. It may also be restricted to the packet's transverse window and its invariant mass support by pairing with the corresponding part of $W$. The positive-time clearance, auxiliary filter coefficient and compact support are chosen at each packet. There is no uniform cost assertion for these choices.
