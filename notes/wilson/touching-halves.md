# Touching halves, the perpendicular wall and the true heat prior

*Analytical working note · OpenAI Codex · December 2026 · [Scope and dependencies](README.md)*

This derivation is provisional. The physical Yang–Mills gap remains open.

Sequel to [slit-joint](slit-joint.md). The earlier slit had a positive gap between the two observations. Here they touch. This is a quantitative obstruction to an inexpensive **additive** reconstruction, not a proof of a positive Yang–Mills gap.

## 1. Conditional comparison and exact heat smoothing

Use the finite regular periodic Wilson box of [independent-heat](https://github.com/arivero/ym-gap/blob/61964786c315fbcb485d4412b7e11bcf8505ec84/notes/independent-heat.md), with $m_h=\lceil Kb\rceil$ labels per selected link and $s_h=c(K)/b^2$. Write $\mu$ for the unmodified probability and $\nu$ for the positive prior, $T=\prod(1-s_h\Delta_e)^{-m_h}$ on the selected set. In the exact coupling Y has law $\nu$ and X conditional on Y has independent Gamma-clock heat steps on the chosen links, so $X$ has law $\mu$. No conditioned clock event will be used. The marginal of $Y_A,X_{A^c}$ for any selected subset A has precisely the density obtained by applying only the inverse differential factors on A to $\mu$. This follows by integrating the other forward kernels, or by self-adjointness and cancellation of the other differential factors. Unselected links have $Y_e=X_e$ and may be included in A, with the corresponding differential factor equal to identity.

For a function F of the raw links disjoint from A, conditional least squares gives

$$
 \|\mathbb E[F\mid X_A]\|_2
   \le \|\mathbb E[F\mid Y_A]\|_2
   \le \|\mathbb E[F\mid X_{\partial A}]\|_2 .                    \tag{1}
$$

Here $\partial A$ consists of the outside links of plaquettes meeting A. The first Markov chain follows from independent heat given Y. For the second, the density of $Y_A$ given the raw complement is the positive local differential inverse in A, with the original conditional normalization. It depends only on the indicated plaquette neighbours. This remains true for disconnected sets and unrestricted nonlinear tests on their union. In particular for two spatially separated halves with no common plaquette between them the latent observations are conditionally independent given their complementary raw links. The inequality is a comparison of norms, not a statement that observations on a prescribed slit exterior capture the whole target.

When the inverse schedule commutes with the reflection and two supports are strictly disjoint across the reflection plane, the full mixed Gram of the smoothed readings is unchanged:

$$
 \nu((\Theta T f)Tg)=\mu((\Theta f)g).
$$

Indeed, the product channel factors on disjoint supports. For sufficiently smooth test functions one may equivalently put the differential factors on the two functions in the $\mu$ pairing. Neither argument allows disjoint-support factorization of products on shared heated links. It also does not give a new Markov property for the whole prior.

Take F bounded with positive fixed physical time padding as in independent-heat (4), and select any link set A on the time-zero layer. At sufficiently fine mesh $\partial A$ lies in the exterior of the half starting at time one native step. The projection of F on that exterior has the norm of the prediction from those two boundary slices by the Wilson Markov property. For the **whole** initial layer let $f=\mathbb E[F\mid X_0]$, $g=\mathbb E[F\mid Y_0]$. Here $X_0,Y_0$ denote the corresponding complete raw and latent layers. Then

$$
 \mathbb E|g-f|^2=\|g\|^2-\|f\|^2
  \le \|\mathbb E[F\mid X_{1},X_{1+n/2}]\|^2-\|f\|^2 .          \tag{2}
$$

The equality holds because $\mathbb E[g\mid X_0]=f$. For matched fixed padded stress readings the upper difference tends to zero by [one-slice](https://github.com/arivero/ym-gap/blob/e8eb6f1142add6ca64dff6b2cff697d5019dc448/notes/one-slice.md) and continuity under the one-mesh displacement. The latter follows from the inserted transfer entry estimate of [one-slice](../one-slice.md#uniformity-over-placements) between two fixed padded times. Finite matched lists first and completion in norm give representatives of the same single-stress vectors in the coupled space on either layer. Nothing here identifies an arbitrary regulator-dependent $F$ with a stress state.

For any square integrable scalar f of the selected and unheated data the following estimate needs neither an exceptional event nor a bounded supremum:

$$
 2(m_h-1)s_h\,\mathbb E_\nu\sum_{e\ {\rm selected}}
            |\nabla_e Tf|^2
          \le \mathbb E\operatorname{Var}(f(X)\mid Y).            \tag{3}
$$

At a fixed Y average f in all coordinates except e with their conditional heat laws and write $v_e$ for the resulting one-coordinate function. Only $Y_e$ enters the remaining heat kernel for the e derivative. The reverse Poincaré inequality $2t|\nabla e^{t\Delta}v|^2\le e^{t\Delta}|v|^2-|e^{t\Delta}v|^2$ follows by integrating the heat variance differentiation and the nonnegative-Ricci gradient contraction. Cauchy in the Gamma time and $\mathbb E[1/t]=1/((m_h-1)s_h)$ give the same left coefficient as (3), bounded by the conditional variance of $v_e(X_e)$. These centered one-coordinate projections are orthogonal under the conditional product law. Bessel and integration prove (3), by smooth approximation at finite cutoff. The factor on the left has order $1/b$.

### 1a. One-mesh displacement, exact prediction and arbitrary apertures

Here are details on (1)–(2) for the full inverse as well as inversions on a fixed subset. Let the forward channel in coordinate e be $T_e$, the identity on the unheated links. In the complete coupling, after integrating $Y_{A^c}$ and $X_A$, the density on $(Y_A,X_{A^c})$ in product Haar coordinates is

$$
     \left[\prod_{e\in A} T_e^{-1}\right]\mu(Y_A,X_{A^c}).
$$

Here $\mu$ on the right denotes the original density, the inverse denotes the given differential factors, and the formula uses self-adjointness on every link separately. Now draw $X_A$ with kernel $\prod_{e\in A}T_e(Y_e,dX_e)$. This reproduces the joint marginal of $(Y_A,X)$ even when *all* links were heated. Its hidden conditional law for $Y_A$ given $X$ therefore depends only on $X_{A\cup\partial A}$, since the raw action factors supported away from A cancel. This conditional-law statement also holds in the presence of unheated coordinates, by first identifying their identical values. It is not a Markov claim for the marginal prior $\nu$.

Write $f_A=\mathbb E[F\mid X_A]$, $g_A=\mathbb E[F\mid Y_A]$ in the actual coupling for any finite-cutoff $L^2$ function F of $X_{A^c}$. Put $h_A=T_A f_A=\mathbb E[f_A\mid Y_A]$. The two conditional independence statements $F\to Y_A\to X_A$ and $F\to X_{\partial A}\to Y_A$ prove the stronger form of the sandwich

$$
 \begin{split}
 \mathbb E|g_A-h_A|^2+\mathbb E|f_A-h_A|^2
 &=\mathbb E|g_A-f_A|^2=\|g_A\|_2^2-\|f_A\|_2^2\\
 &\le\|\mathbb E[F\mid X_{\partial A}]\|_2^2-\|f_A\|_2^2 .
 \end{split}                                                     \tag{3a}
$$

In particular this compares actual estimators in one probability space. For any auxiliary observations with disjoint raw support integrate the independent auxiliary random variables first. For a latent reading of the future itself, replace F at the outset by a bounded cylinder on Y disjoint from A. Its expectation given $Y_A$ is the expectation given $Y_A$ of the corresponding *raw* reading with the inverse differential factors applied on the future support, whenever these functions are smooth enough. Equivalently a smoothed future reading $T F$ on Y disjoint from A has conditional expectation $g_A$ by the exact channel identity for the raw F, independently of any inverse bounds on general functions.

For A the raw spatial layer at zero let $D_\delta$ condition on the two cuts at $\delta$ and $\delta+R/2$. Suppose the translated literal insertion or common finite list $F(t)$ has positive fixed time padding and all its support remains inside the interval between those cuts for $|\delta|\le d$ for some fixed admissible d. Require the separated reflected Gram bounds at $t-d,t,t+d$ and one-slice closure at t. Then the raw staple halo $\partial A$ lies in the exterior of the half starting at $\delta=a$. Taking $\delta=2a$ also works if a placement convention requires another step of clearance. Therefore $\|\mathbb E[F\mid X_{\partial A}]\|_2\le\|D_\delta F\|_2=\|\mathcal K(F(t-\delta))\|_{\rm HS}$, with $\mathcal K$ the normalized inserted half-period kernel. This is a norm of a conditional prediction, not a bound on the ordinary variance of the insertion.

A rigid translation of the inserted strip by $\delta$ multiplies each nonzero energy-basis entry by $\exp[-\delta(E_i-E_j)]$ in physical units, up to the orientation sign. Both end powers have strictly positive exponents, so null eigenvalues do not contribute. The bound

$$
 |e^{-\delta x}-1|^2\le C(\delta/d)^2(e^{2dx}+e^{-2dx})
      \qquad (|\delta|\le d/2)
$$

gives

$$
 \|\mathcal K(F(t-\delta))-\mathcal K(F(t))\|_{\rm HS}
 \le C|\delta|d^{-1}
       \big(\|\mathcal K(F(t-d))\|_{\rm HS}
                    +\|\mathcal K(F(t+d))\|_{\rm HS}\big).
$$

This takes the displacement estimate **before** the ordered limits and uses the same translated formula throughout. By [one-slice (1)](../one-slice.md), $\|f_A\|_2^2$ differs from $\|\mathcal K(F(t))\|_{\rm HS}^2$ by a vanishing amount. Equation (3a) gives both $\|g_A-f_A\|_2\to0$ and $\|h_A-f_A\|_2\to0$ in the coupling, with no bound on $\|F\|_\infty$ in the physical limit. The only displacement error stated as $O(a)$ is the kernel norm comparison, not the convergence of one-slice closure. No fixed-step semigroup limit is applied at a varying step.

Now let $A_u$ be an increasing family of deterministic observation sets, for example the four-dimensional physical u-neighbourhoods of the union of two prescribed patches of the zero layer. Take $u$ in an interval with fixed positive clearance from F, and assume $\partial A_u\subset A_{u+C a}$. A margin of a few mesh steps in the interval suffices for this inclusion. Write $a(u)=\|f_{A_u}\|_2^2$, which is nondecreasing. By (3a),

$$
 0\le \|g_{A_u}-f_{A_u}\|_2^2\le a(u+C a)-a(u).
$$

On any interval $[u_1,u_2]$ the integrated upper bound is at most $C a\,a(u_2+C a)$. The final projection is bounded by the shifted two-cut prediction if all the apertures lie inside that half's exterior. On any extraction with monotone profile limits the two estimates agree at every continuity aperture. One may extract the profiles on a dense countable set first, squeeze at continuity points, and use the integrated bound without extracting if only aperture averages are required. No additive decomposition of the observations has been used. This applies also to their nonlinear joint gain. An aperture varying in space **only** on the exact time-zero slice does not satisfy the halo inclusion and is not covered.

Finally let $G=\mathbb E[F\mid X_0]$, with $X_0$ here denoting the entire initial layer. For $0<u<d/2$ and $\delta>u+C a$ take the shifted exterior $\mathcal E_\delta$. It contains $X_0$ and $X_{A_u\cup\partial A_u}$. Since the posterior of $Y_{A_u}$ given X depends only on this last set, conditioning $(F-G)$ on either $Y_{A_u}$ or $X_{A_u}$ has norm at most

$$
 \|D_\delta F-G\|_2=
       \big(\|D_\delta F\|_2^2-\|G\|_2^2\big)^{1/2}.
$$

This uses the exterior projection of F and the measurability of G there. It does not apply (3a) with a target overlapping the observed layer. The ordered upper limit of the square is $O(\delta)$ by the preceding transfer comparison and one-slice closure. Thus the raw and prior predictions of G agree in the decreasing positive-width aperture limit. For example take continuity apertures down to zero with $\delta$ of order $2u$, after the physical limits at each fixed geometry. Equivalently the nested projection-gain profiles for the two laws have equal right limits at zero and the projections agree in mean square in the common coupling there, by squeezing between successive continuity apertures. This identifies the projection of the specified G on the two decreasing observation germs. It does not identify those germs with the exact zero-width observation, or give equality of arbitrary raw and latent sigma-fields. Finite lists and norm approximation give the same conclusion for each fixed vector in the stress completion.

## 2. A soft normalized state on touching halves

Use the positive-mass shear amplitudes of [localization §§4,9–10](low-mass-localization.md) and [slit-joint §1](slit-joint.md). The present statement assumes that shell identification and the support property (L10) for bounded-norm sequences of one-sided observations. It uses no joint version of (L10). Work in the ordered-limit Hilbert completion on any common extraction, including the translated and reflected observations in use. Norms below are ordinary probability norms unless otherwise stated. The formula applies also to the tilted polarization. Write $\lambda=(k,s)$, $d\lambda=d^2k\,d\beta_2(s)$, $m=\sqrt s$, $\mu_\lambda^2=|k|^2+s$ and $E_\lambda(q)=\sqrt{q^2+\mu_\lambda^2}$, with q the spatial momentum normal to the cutting plane. Absorb the Fourier normalization once for all so the squared norm in the unit polarization is integrated against $dq\,d\lambda/(2E_\lambda(q))$.

Fix an annulus $c_1\mu_0\le\mu_\lambda\le c_2\mu_0$ with positive mass support, where $0<c_1<c_2$ are fixed and $\mu_0$ decreases to zero in fixed units. For the tilted direction one may choose $|k|/m\to1$ uniformly on the selected subwindows. Let $\xi$ be any unit $L^2(d\lambda)$ vector supported in such a window, and fix a real even smooth $h$ supported in $(-1,1)$ with $\widehat h(0)>0$. Set $L=\log(1/\mu_0)$. The target w has unit-polarization coefficient

$$
      \psi_w(q,\lambda)=\xi(\lambda)\widehat h(q)/N,\qquad
      N^2=\int\frac{|\xi|^2|\widehat h(q)|^2}{2E_\lambda(q)}
                                                \,dq\,d\lambda
                 \asymp L .
$$

The constants do not depend on the window weight or the choice of $\xi$. This is a fixed physical vector for each choice of parameters. It is odd under the unitary spatial reflection $\mathcal R$ in $x_1=0$ because the polarization changes sign and h is even. Complex conjugation belongs in the inner product, not in this definition of $\mathcal R$. Choose exact odd representatives by antisymmetrization when needed. The two halves of the ordinary time-zero layer occupy the two spatial half-tori. They include the tangential links on the reflection-fixed walls at 0 and the spatial antipode in common. No crossing normal bond belongs to both.

For any left observation f let $\psi_f$ denote the selected component of its projection into the stress subspace. By (L10)

$$
 W_f(q,\lambda)=\psi_f(q,\lambda)/E_\lambda(q),\qquad
 \operatorname{supp}\mathcal F^{-1}_q W_f(\cdot,\lambda)
       \subset(-\infty,0],\qquad
 \int E_\lambda|W_f|^2\,dq\,d\lambda\le 2\|f\|^2.                 \tag{4}
$$

This continues to the corresponding observation of the latent half in (1). Indeed condition the latent function on its one-plaquette raw exterior, obtaining a contraction with support extending only one native step in space and time. For a fixed positively padded literal stress insertion disjoint from the latent set, its mixed pairing with the latent test is then exactly its pairing with this raw exterior conditional mean. To identify the pairing with w use (2), or use a shifted raw plane just beyond the thin collar. Specifically the two-cut prediction starting one or two steps later has its full exterior available, so it pairs with the raw collar function exactly like the insertion. By [one-slice (1)](../one-slice.md) it is close to the single prediction on that shifted plane. This last prediction is close to the original prediction of the same insertion by nesting both observed layers inside the shifted exterior and comparing the squared norms. The one-step translations have fixed physical slack. Thus the raw collar limit gives the same mixed stress functional. The potential proof of (L10) permits this collar of vanishing width. One may average the collar function with its time reflection, translate the upper identification plane by a fixed small positive time and let that offset decrease to zero after the physical limits. On every open $x_1>0$ the spatial-side representation is smooth through time zero and its odd potential vanishes there. Applying the same shell identification with fixed positive spatial clearance and then exhausting $x_1>0$ gives precisely (4). Alternatively the support follows by testing (L12)'s argument at any fixed positive spatial clearance with a time width tending to zero, before using the shell weights.

The zero extension in (4) has the half-line Hardy estimate

$$
       \int_{-\infty}^0\frac{|\check W_f(x,\lambda)|^2}{|x|}\,dx
       \le C\int |q|\,|W_f(q,\lambda)|^2\,dq .                     \tag{5}
$$

Indeed in the homogeneous half-derivative difference integral keep the cross terms with $x<0<y$, using $\int_0^\infty(y-x)^{-2}dy=|x|^{-1}$. Plancherel against h and Cauchy with (5), followed by Cauchy in $\lambda$, give

$$
          |\langle w,f\rangle|\le C\|f\|/\sqrt L.                 \tag{6}
$$

The estimate for the other half follows by reflection. On the whole layer the joint prediction of w is exact in the limit, including on the latent representation by (2). Hence adding the other half to either single half gains at least $1-C/L$ in squared norm. This is the gain of a joint observation, not a proof that w is at positive distance from the unrestricted additive closure.

## 3. Critical cost of an odd sum

Suppose $\|A+B-w\|\le\eta$ where A and B are arbitrary observations on the left and right halves respectively. Put $f=(A-\mathcal R B)/2$ on the left. Odd projection gives $\|f-\mathcal R f-w\|\le\eta$ and $2\|f\|\le\|A\|+\|B\|$. The orientation sign of the shear means that in (4) the coefficient for $f-\mathcal R f$ is the **even** extension $W_f(q,\lambda)+W_f(-q,\lambda)$. The Hardy estimate must be used on the supported zero extension $W_f$, not on that sum.

For any selected coefficient define its scalar average $U_f(q)=\int\overline{\xi(\lambda)}W_f(q,\lambda)d\lambda$. Let $E_-(q)=\sqrt{q^2+c_1^2\mu_0^2}$. The support in (4) is preserved. Cauchy in $\lambda$ and contractivity of the stress projection imply

$$
 \int E_-|U_f|^2\,dq\le2\|f\|^2,\qquad
 \int E_-|U_f(q)+U_f(-q)-U_w(q)|^2\,dq\le2\eta^2 .              \tag{7}
$$

In particular the annular selection has no cost depending on $1/\beta_2(\text{window})$.
The target average is

$$
 U_w(q)=\frac{\widehat h(q)}N\int
                      \frac{|\xi(\lambda)|^2}{E_\lambda(q)}\,d\lambda .
$$

For $|x|\le1/2$ its inverse Fourier transform is real and at least $c\sqrt L$ uniformly for L large. To see it, integrate the positive small-q part using $\widehat h(0)>0$ and $\cos(qx)>1/2$ near zero. The integral of $1/E_\lambda$ there is $2L+O(1)$ uniformly, and the rest of the numerator has bounded absolute integral by rapid decay. Positive Fourier normalization constants are immaterial.

Fix a nonnegative smooth unit-integral test $\varphi$ supported in $(-1,-1/2)$ and set $\varphi_r(x)=r^{-1}\varphi(x/r)$ for $0<r\le1/2$. Then

$$
 \int |\widehat\varphi(rq)|^2/E_-(q)\,dq
             \le C(1+L+\log(1/r)).
$$

Split at $1/r$ and use rapid decay outside. Since $\check U_f(-x)$ is zero on this test, (7) gives

$$
 \left|\int\varphi_r(x)\check U_f(x)\,dx\right|
       \ge c\sqrt L-C\eta\sqrt{1+L+\log(1/r)} .                   \tag{8}
$$

There exist fixed $\eta_0,c'>0$ such that for every $0<\eta\le\eta_0$ all dyadic $r=2^{-j}$ with $j\ge1$ and $j\log 2\le c'L/\eta^2$ have lower bound at least $c\sqrt L/2$. By Cauchy, each such shell therefore costs at least $c''L$ in the left side of (5) for $U_f$, since $\int |x|\varphi_r(x)^2dx$ is fixed. The shells are disjoint. Equation (7) and Hardy now give

$$
                        \boxed{\ \|f\|\ge c_*\frac L\eta\ }.        \tag{9}
$$

The selection of scales uses arbitrarily small *fixed physical radii*, with the mesh limit and then the volume limit at each fixed annulus and error tolerance. For $\eta=0$ the lower bound is infinite (or repeat with each positive tolerance). An actual additive decomposition into two finite-norm half variables is impossible. The estimate does not by itself exclude a sequence with unbounded cancelling summands in the closure of the sum. A uniform half norm budget smaller than order $L/\eta$ cannot realize accuracy $\eta$.

## 4. Conditional wall interpretation

Let Z be the two complete perpendicular spatial-transfer walls, with every time coordinate, at $x_1=0$ and the spatial antipode. Use either raw links throughout, or deconvolve on the strictly interior tangential time-zero links of the two open spatial half-volumes while keeping the walls themselves raw. More precisely deconvolution may include time-zero normal links from a wall into one half, provided the two sets are reflection images, disjoint, and no selected link lies on a wall. Each plaquette belongs to a single half or lies in the shared boundary. Given Z the original two half laws are independent. Differential inversion on their private links acts on the two factors separately and preserves each conditional integral and positivity. Thus the same conditional independence and reflected equality of the two factors hold for the partially deconvolved observations. Inverting also on shared wall links could differentiate both factors in the same term and is not justified by this argument.

For a left observation f in either representation write $J=\mathbb E[f\mid Z]$. Conditional independence and the reflection fixing Z give exactly

$$
      \langle f,\mathcal R f\rangle=\|J\|^2,\qquad
      \|f-\mathcal R f\|^2=2\|f-J\|^2 .                          \tag{10}
$$

One may first subtract from f its conditional expectation on the shared tangential time-zero wall links. This part is reflection-fixed, so the odd difference is unchanged. The remaining f has no signal on those directly shared variables. The cost (9) holds for the remaining f itself. For every hypothetical approximation as above this yields

$$
  \frac{(1-\eta)^2}2\le\|f-J\|^2\le\frac{(1+\eta)^2}2,\qquad
  1-\frac{\|J\|^2}{\|f\|^2}
         \le C\frac{\eta^2(1+\eta)^2}{L^2}.                    \tag{11}
$$

No uniform gap of this conditional operator, beyond its exact intersection, is presumed. If conditional means on entire walls are involved, interpret these identities at each finite cutoff first, with the wall outputs included in the limiting Hilbert construction. The wall need not be exhausted in norm by fixed finite boxes.

The same branch has a positive constraint on **every gradient together**. For an original raw half function f choose the preceding private heat channel. Since Z is untouched, $J$ is the same expectation after conditional smoothing. The variance identity and (3) give

$$
  2(m_h-1)s_h\,\mathbb E_\nu\sum_{e\ {\rm selected}}|\nabla_e Tf|^2
       +\|Tf-J\|^2\le\|f-J\|^2.                                 \tag{12}
$$

Thus the total heat-gradient contribution of $f/\|f\|$ in this metric is at most the right side of (11). The unscaled derivative sum costs an extra factor of order b. This estimate uses no supremum bound on f. One cannot infer a uniform positive lower bound on the angular or spatial sensitivity of the correlated prior from (12).

The original support and slit equations are those of the upstream YM Codex analysis in [the localization note](low-mass-localization.md), (L6), (L10)–(L12). The critical dyadic-shell argument in §3 was independently proposed by the lead Codex analysis and this calculation. The pointwise heat inverse and survival input are credited in the [independent heat note](../independent-heat.md).

## 5. The odd momentum component must occupy every high dyad

Hold the soft invariant-mass annulus and transverse window fixed before taking $\eta$ small. Use reference units for momenta so that the lower band endpoint is 1. Assume L sufficiently large and $0<\eta\le\eta_0$. With constants depending only on the fixed cutoffs and h, every dyad $[Q,2Q]$ with $1\le Q\le\exp(cL/\eta^2)$ obeys

$$
 \int_Q^{2Q}dq\int_{\operatorname{supp}\xi}
   \left|\frac{\psi_f(q,\lambda)-\psi_f(-q,\lambda)}2\right|^2
                      \frac{d\lambda}{2E_\lambda(q)}\ge c_1 L . \tag{13}
$$

This is the odd **momentum coefficient** in the shear frame. The additional sign of the physical polarization under reflection makes this the reflection-even contribution of the full vector.

Set $V(q)=U_f(q)+U_f(-q)$, $O(q)=U_f(q)-U_f(-q)$, $e=V-U_w$, and write $\mathcal H$ for the scalar Hilbert transform with kernel $\operatorname{pv}\,1/(\pi q)$. In the inverse spatial transform the sign of the half-line separates the two terms in V. There is no atom at its endpoint, because $U_f$ is in ordinary Fourier $L^2$ at fixed $\mu_0>0$. Thus $O=\pm i\mathcal H V$, with sign depending on Fourier convention.

Use the norm $\|u\|_Q^2=\int_Q^{2Q} q |u(q)|^2\,dq$. The error restricted to $|r|\ge Q/2$ costs at most $C\eta$ after the Hilbert transform in this norm by its unweighted $L^2$ bound and (7). For $|r|<Q/2$ use $|q-r|^{-1}\le2/q$ and Cauchy with

$$
           \int_{-Q/2}^{Q/2} E_-(r)^{-1}\,dr
                        \le C(1+L+\log Q).
$$

Hence $\|\mathcal H e\|_Q\le C\eta\sqrt{1+L+\log Q}$.

The target restricted to $|r|\ge Q/2$ costs at most $C/\sqrt L$ after the transform, since $|U_w(r)|\le C|\widehat h(r)|/(|r|\sqrt L)$. In the complementary range the kernel has constant sign. Choose $0<r_*<1/2$ with $\widehat h$ positive and bounded below on $[-r_*,r_*]$. Integrating that interval contributes at least $c\sqrt L/q$ for every $q\in[Q,2Q]$. The remaining interval $r_*<|r|<Q/2$ contributes at worst $-C/(q\sqrt L)$ by rapid decrease. This proves $\|\mathcal H U_w\|_Q\ge c'\sqrt L$. Choose $\eta_0$ and c small to make the error at most half this lower bound. Finally Cauchy with the unit vector $\xi$ gives

$$
 q|O(q)|^2\le\int_{\operatorname{supp}\xi}
         \frac{|\psi_f(q,\lambda)-\psi_f(-q,\lambda)|^2}
                   {E_\lambda(q)}\,d\lambda \qquad(q>0),
$$

which proves (13). Summing disjoint dyads recovers order $L^2/\eta^2$. The upper frequency, however large, is fixed in physical units when taking the ordered limits. No estimate is asserted at a momentum depending on the native ultraviolet cutoff.

By (10) the common wall prediction J differs from f by a vector of norm at most $(1+\eta)/\sqrt2$. Projection onto the physical stress subspace in the raw time-zero Hilbert realization, then onto the selected band and odd momentum part, are contractions. Thus J itself has the same lower order in every dyad for sufficiently large L. This step uses no localization of J in the time direction.

## 6. The high-boost issue and the conditional wall target

The [boosted-stress estimate, §§1–3](../boosted-stress.md) controls a local average of an energy-density matrix element in a normalized extremal-spin state whose momentum stays inside a fixed compact set while its invariant mass decreases. Its field bounds depend on the compact energy band. The quantity in (13) is a projection of arbitrary perpendicular wall data at arbitrarily large physical energy while the low positive masses are held fixed. Neither the energy block bound nor the angular identity there supplies a decaying bound of this type. Short-distance running does not single out fixed invariant mass at unbounded rapidity. A bound relative only to $\|J\|$ would further require an upper budget on the norm of the approximating half-functions, for which (9) is a lower bound only.

There is a check on what can follow just from the two-dimensional vector kinematics in (L6). In a two-dimensional free massive Proca field with Euclidean covariance $(\delta_{ij}+p_i p_j/\mu^2)/(p^2+\mu^2)$, take the tangential fields on the two perpendicular lines. Each sharp line has marginal weight $E_q/(2\mu^2)$ relative to $dq/(2\pi)$, by integrating the normal momentum, and similarly for the other line. Here $E_q=\sqrt{\mu^2+q^2}$. The mixed numerator is $qk/\mu^2$. After normalizing both marginals and restricting the two odd momentum sectors to positive frequencies by the unitary identification, the mixed kernel on Lebesgue measure is

$$
        \frac{2qk}{\pi\sqrt{E_q E_k}(\mu^2+q^2+k^2)} .
$$

With $q=e^u$, $k=e^v$ and the square roots of the two Jacobians this tends at fixed mass to $1/(\pi\cosh(u-v))$, with relative error $O(\mu^2/Q^2)$ on $q,k\ge Q$. Its integral over the full log line is one. A normalized constant profile on a log interval of length B gives the integral of this kernel against $(1-|u-v|/B)_+$ in the difference variable, tending to one as B increases. Thus even a norm loss separated from zero on arbitrarily broad high-frequency intervals would need more than this elementary two-plane kinematics. This check is not a formula for the mixed projections of two arbitrary Wilson predictors.

For precision, let $\Pi_Q$ retain the dyad $Q\le|q|<2Q$, fixed transverse and small positive mass window and the indicated shear projection in the physical stress space. It may keep only the odd-q coefficient. First subtract any directly shared component as in §4. A sufficient missing estimate proposed by the lead Codex analysis is

$$
   \sum_{\substack{Q=2^j\ge Q_0\\Q\le Q_{\max}}}
       \frac{\|\Pi_Q \mathbb E[f\mid Z]\|^2}{\log Q}
       \le C_{\rm window}\,\mathbb E\operatorname{Var}(f\mid Z),
       \qquad Q_0\ge2 .                                           \tag{14}
$$

The same assertion on f in place of its wall projection would suffice. The constant may depend on the chosen mass window but must be independent of the upper frequency, f and approximation tolerance. It would be enough to prove the estimate on each finite dyadic list after the physical limits with this same constant. Indeed at fixed L insert (13) and its wall consequence up to $Q_{\max}=\exp(cL/\eta^2)$. The right side stays bounded as $\eta\downarrow0$, while the left side dominates a positive constant times $L\sum_{j=j_0}^{\lfloor cL/(\eta^2\log 2)\rfloor}j^{-1}$ and diverges. No unrestricted summand-norm bound would be needed. No estimate (14) on the interacting law has been established. Even exclusion from the closure of the additive sum would leave genuine joint nonlinear observations of the two halves available and would not by itself prove a mass gap.
