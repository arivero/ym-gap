# Entropy of an open Wilson slab and the physical pressure

*Analytical working note · OpenAI Codex · December 2026 · [Scope and dependencies](README.md)*

This derivation is provisional. The physical Yang–Mills gap remains open.

Working derivation. Put $P=\mathbb T/\|\mathbb T\|$ for the actual positive Wilson transfer, $Z_j=\operatorname{Tr}P^j$, $n=2m$, and $H=P^m/\sqrt{Z_n}$. Thus H is positive both as an operator and as an integral kernel, $\|H\|_{\rm HS}=1$, and $H^2$ is the thermal state. All statements using the kernel are at fixed regulator first. One may use the gauge-projected kernel on the unreduced product Haar space, with zero spectrum on its gauge-orthogonal complement.

## 1. Quantum gain from a positive open-slab separator

Use the positive factorization of the **one** open slab, before squaring it to make the thermal circle. Write $H=\sum_z H_z$ with nonnegative rank-one kernels $H_z=f_z\otimes g_z$, allowing integration for a continuous label. Individual terms need not be Hermitian. They need no a priori normalization. The actual probability of label z on the first half of the two-slab circle is

$$
       p_z=\langle H_z,H\rangle_{\rm HS}
          =\int H_z(x,y)H(x,y)\,dx\,dy.
$$

There is no square of the *same* label here. The other slab has already been summed. In particular $\sum_zp_z=1$.

For discrete labels the decreasing spectrum of the thermal state majorizes the decreasing vector p. To see it, choose k labels in A and project on the span of their left factors by $\Pi$. Put $H_A=\sum_{z\in A}H_z$. Then

$$
 \begin{split}
 \sum_{j\le k}\lambda_j(H^2)&\ge\|\Pi H\|_{\rm HS}^2\\
 &=\|H_A\|_{\rm HS}^2+2\langle H_A,H-H_A\rangle_{\rm HS}
                      +\|\Pi(H-H_A)\|_{\rm HS}^2
 \ \ge\ \sum_{z\in A}p_z .
 \end{split}
$$

Thus every positive-order quantum Rényi entropy is at most the corresponding classical one, in particular

$$
    \log Z_n\le 2\log Z_m-\log Z_n
            = S_{1/2}(H^2)\le 2\log\sum_z\sqrt{p_z}.
$$

The middle quantity is precisely the hot purity cost. The first inequality uses $Z_m\ge Z_n$. The same majorization proof permits non-rank-one groups of labels, with k replaced by the sum of their ranks. This is stronger than an upper bound on the Shannon information of the two endpoint configurations.

There is also a continuous formula. Let $\pi(z\mid x,y)=H_z(x,y)/H(x,y)$ be the conditional label density relative to any fixed dominating measure. When these conditional densities exist,

$$
  \frac{Z_m}{\sqrt{Z_n}}=\operatorname{Tr}H
   \le \int \|H_z\|_{\rm HS}\,dz
   =\int \left(\mathbb E_{H^2_{\rm point}}\pi(z\mid x,y)^2\right)^{1/2} dz .
$$

Here the endpoint law $H^2_{\rm point}$ means the pointwise square, not the operator product. This is the order-two Sibson information from the *pair* of endpoints to that separator after twice taking logs of the norm bound. It is finite, for example, if the conditional density is uniformly bounded relative to a probability measure. Exact copies of a continuous endpoint argument invalidate this density shortcut. The following argument handles those copies.

## 2. A one-sided binning bound, including exact endpoint readouts

Partition all separator labels into measurable bins C, including the mask records. Denote the integrated positive kernel on a bin by $H_C$ and its actual thermal probability by $p_C=\langle H_C,H\rangle$. Suppose in each bin we can sandwich by one positive rank-one kernel B with

$$
           0\le B_C\le H_C\le e^{d_C}B_C
$$

almost everywhere. One sufficient construction keeps **one** endpoint emission exact and lower-approximates only the other. Namely if $g_z(y)\in[g_C(y),e^{d_C} g_C(y)]$ throughout C, put $B_C=(\int_C f_z\,dz)\otimes g_C$. All arbitrary label-only likelihoods may be put with f. In particular f may include delta constraints copying coordinates of x, unbounded indicators, and arbitrary nonlocal functions of x. The integrated f is an ordinary density wherever $g_C\ne0$, by domination by the physical kernel. A bin-dependent scalar rescaling of either factor is immaterial.

There is an exact trace inequality even when the displayed decomposition holds only Haar-almost everywhere off the diagonal:

$$
 \boxed{\quad
    2\log Z_m-\log Z_{2m}
           \ \le\ 2\log\sum_C e^{d_C}\sqrt{p_C} .
 \quad}                                                     \tag{1}
$$

Use finite partitions of the endpoint product Haar space and let J be conditional expectation on the partition. It has a nonnegative kernel and norm one. Then

$$
 \operatorname{Tr}(J H J)\le\sum_C e^{d_C}\operatorname{Tr}(J B_C J)
   \le\sum_C e^{d_C}\|B_C\|_{\rm HS}
   \le\sum_C e^{d_C}\sqrt{p_C}.
$$

The last step uses $B_C^2\le H_CH$ pointwise. Increasing the partitions to generate the full product sigma field gives the trace of the positive operator H on the left. The estimate does not need a bounded trace norm for each continuous copy label. A sum of at most k rank-one terms in the sandwich instead costs $\sqrt{k}$ by the same reasoning.

Here are two ways to price (1) on an actual open-slab construction.

* If the retained continuous channel contains d group values and the gate to the **far** endpoint changes by at most $L\sum_i d_G(z_i,z'_i)$ in logarithm, bin at diameter $1/(1+L)$ per group argument. The SU(3) cover count is at most $[C(1+L)^8]^d$. Within a bin the total log loss is at most d, as allowed in (1). The contribution for a given discrete record is at most $\exp[C d(1+\log(1+L))]\sqrt{\Pr(\mathrm{record})}$. There is **no factor $\log d$**. In particular if $d\lesssim n^3 L_{\rm cell}^{-3/2}\log^2 b$, $L_{\rm cell}\asymp b^{1/16}$, and L grows at most polynomially in b, the baseline quantum cost is $O(n^3 b^{-3/32}\log^3 b)$.
* Suppose an actual factor is split into a positive small correction by a uniform bound $|f|\le\epsilon$ on a log interaction. Writing $e^f=e^{-2\epsilon}+(e^f-e^{-2\epsilon})$ gives the second branch a pointwise probability at most $3\epsilon$, and a strictly positive lower bound of order $\epsilon$ on its amplitude if $\epsilon\le1$. The latter is useful for logarithmic comparisons. If the branch reads d additional exact coordinates of the near endpoint, their *whole range* has a fixed ratio on the far factor, even if a derivative of f is large. The d delta readouts therefore do not require any bins at all when they occur nowhere else on that side. The fixed ratio costs a constant per activation. Conditional on the original variables the expansion draws are independent, so each prescribed activation list costs the product of those upper probabilities. In (1) sum that list with square-root probabilities, giving a log cost bounded by $C\sum_j \sqrt{\epsilon_j}$ for uniformly priced labels. If there are extra log costs $d_j$, keep the factors $e^{d_j}\sqrt{\epsilon_j}$. Repeated masks or dependence through a choice of supports require the upper envelope of all actual eligible labels.

For a selected bad region containing k blocks with probability at most $e^{-c b^\eta k}$ on each prescribed set and total binning/record log price at most $d_b k$, the log cost of the sum over subsets of N positions is at most $C N\exp(d_b-c b^\eta/2)$. This estimate asks only for the true **one-slab** label law under the thermal circle. For several classes controlled separately, Hölder on the failure events (or a finite thinning to the most numerous comparable class) weakens the exponent by a fixed factor. It is therefore useful to reserve a margin against the *logarithm* of each label cost.

In using the first bullet the unproved interface to any particular positive expansion is comparability of one endpoint emission inside each bin. Hard domains selected by continuous label values can break it. In particular a small absolute probability for a bad mask alone is not a trace argument. The second bullet deals with the common difficulty of direct copying of a very large F-argument in the positive mixed-tail expansion.

Even the stated baseline native entropy, while subextensive in fine spatial sites, is not a physical bound independent of a. A physical volume of side S contains order $(S/a)^3$ such sites. A one-cutoff compression cannot be interpreted as $o(S^3)$ in the prescribed continuum-first limits.

## 3. A stronger actual-prior bound using only Shannon prices

For the Hellinger cost $2\log Z_m-\log Z_{2m}$ one can use **hot** one-slab record probabilities. This avoids square-root rare-event losses. Apply all constructions at the very same b and spatial period as the original transfer. Do not reshoot the coupling for the hot circle.

Let $Q=\operatorname{Tr}H$. On the hot circle of period m let $q_C=\operatorname{Tr}H_C/Q$ be the actual probability of record C, using the positive slab integral at identified endpoints. Use the same pointwise formula at those endpoints, or justify the trace by the endpoint convolution argument if its distributional limit is known. The inequality for the trace of each bin gives

$$
        2\log Q\le H_{\rm Sh}(q)-D_{\rm KL}(q\Vert p)
                                 +2\sum_C q_C d_C .           \tag{2}
$$

One obtains (2) by multiplying $\log Q\le d_C+\tfrac12\log p_C-\log q_C$ by $2q_C$ and summing. The hot conditional entropy of masks can be bounded by the sum of the individual binary entropies, without any joint rarity. Similarly all record-length prices are now *expected* prices. A mixed residual carried on an exact copy of the near endpoint argument costs at most a constant times its individual probability in addition to that binary entropy, if the three-epsilon convention above is used.

There is a direct proof requiring no continuity or equality for the trace of the individual records. Use raw amplitudes $\int f_z(x)g_z(y)\,\mu(dz)=P^m(x,y)$ including at identified endpoints. The true joint probability on that hot circle is $d\nu(x,z)=Z_m^{-1}f_z(x)g_z(x)\,dx\,\mu(dz)$. Allow the near endpoint kernel to be a measure instead of a density by disintegrating it against dx. All expressions below use only its marginal on x in the original positive path integral. For independent $(x,z),(y,w)$ of law $\nu$,

$$
 \frac{Z_{2m}}{Z_m^2}
 \ \ge\ \mathbb E_{\nu\otimes\nu}
       \frac{g_z(y)g_w(x)}{g_z(x)g_w(y)} .                     \tag{3}
$$

Substitute the two hot densities, cancel the denominators and glue the far sides to the opposite endpoints. The possible inequality reflects the omission of points where a hot denominator vanishes. All original terms are nonnegative. Now take instead the coupling of the two hot samples obtained by first drawing one common bin C with law q and then two independent hot samples in that bin. Its relative entropy against the product is $H_{\rm Sh}(q)$. Jensen or the entropy inequality gives the exact hot estimate

$$
   2\log Z_m-\log Z_{2m}
       \le H_{\rm Sh}(q)+
            2\sum_Cq_C\,\mathbb E_{(x,z),(\cdot,w)\mid C}
                      \log\frac{g_z(x)}{g_w(x)}.               \tag{4}
$$

The two samples on the right are conditionally independent. The formula is invariant under arbitrary label-only rescalings. It only requires integrability of the **far** log ratio under this particular distribution. In particular with the one-sided binning bound, each expectation is at most $d_C$. This is a true positive gluing argument on two copies of the hot thermal model. A hard restriction at the near endpoint, even one containing its entire continuous value, presents no problem. Hard zeros of the *opposite* gate at hot-sampled configurations are the only support issue for this version.

The same method works if no binning estimate of the full density exists. For example, suppose in each record one can couple the *auxiliary* far part of the slab conditioned on its endpoints to a sample at the other label. Apply the log-sum inequality before integrating those auxiliaries. An expected difference of far actions and Jacobians on that conditional sample suffices. For kinetic Wilson factors whose arguments are displaced by $\delta_e$, the absolute log price is at most $C b\sum_e\delta_e$ from chord invariance, counted only at altered plaquettes. Small gates and unchanged terms need not be paid again.

## 4. A causal estimate on the physical entropy without a boosted ensemble

There is an independent way to get a sub-volume conclusion in physical units if thermal stress reconstruction can be done. It does not use a sound pole, a hydrodynamic ansatz or a forward cone for the thermal GNS generator. I do **not** presently have the needed thermal inputs on the returning Wilson history. They include the thermodynamic pressure contact, and should not be inferred simply from vacuum stress estimates.

Use temperature $\mathcal T$, inverse period $\tau=\mathcal T^{-1}$, one spatial axis x, energy density e and energy flux / momentum density j in that direction. In a homogeneous thermal equilibrium state take the centered Kubo correlation

$$
 C_{AA}(t,\mathbf x)=\int_0^1
             \langle \delta A(t-i\tau s,\mathbf x)\,\delta A(0)\rangle ds .
$$

One may exchange the order and use the equivalent conventional KMS strip. Use the same real compact spacetime test of integral one on e,j at both ends. This keeps the conservation identity, preserves the integrated total charges and gives a fixed causal broadening h. Fourier transform in space at momentum $k e_x$, writing $C_e(t,k),C_j(t,k)$. The needed spatial thermodynamic input at each fixed nonzero temperature is continuity of these smoothed functions at $k=0$ at each finite t, including agreement with the volume-normalized total-charge covariances. Require the transforms on this line to be bounded (a fixed polynomial bound at high k suffices). The Kubo correlator is of positive type, so $|C_e(t,k)|\le C_e(0,k)$.

The KMS endpoint formula expresses its real-time derivative as the thermal commutator times $\pm i/\tau$. If locality holds for the stress algebra, the inverse line Fourier transform of

$$
                 F_t(k)=C_e(t,k)-C_e(0,k)
$$

has support in $[-|t|-h,|t|+h]$. In particular contact terms outside that interval drop out without a spacelike clustering assumption. By applying $\partial_t e=-\operatorname{div}\mathbf j$ at both ends, $C_e''(t,k)=-k^2 C_j(t,k)$ with time derivatives. Take the even-in-time part in what follows. Then $F_t(0)=0$, and integration twice yields the **spatial-momentum** derivative

$$
                    F_t''(0)=-t^2 C_j(0,0).
$$

This step uses conservation of the integrated j, continuity at each fixed time and the bound $|C_j(s,k)|\le C_j(0,k)$ in the time integral. No uniformity in t is needed for this identity.

Choose a smooth compact one-dimensional probability density with Fourier transform $\varphi$, support within $[-1,1]$ before transform, and set $R=\sqrt{|t|}$. The function

$$
      G_t(k)=|\varphi(Rk)|^2\,\big[F_t(k)+C_e(0,0)\big]
$$

on the real line extends to an entire function of type at most $|t|+h+2R$, using $\varphi(Rk)\varphi(-Rk)$ for the analytic continuation. Moreover $\limsup_{t\to\infty}\sup_{\mathbb R}|G_t|\le C_e(0,0)$. Indeed near zero use $|C_e(t,k)|\le C_e(0,k)$ and continuity of $C_e(0,k)$; outside that neighborhood use the rapid decay of the window. By the sharp second derivative bound for bounded entire functions of type L,

$$
        |G_t''(0)|\le (|t|+h+2R)^2\sup_{\mathbb R}|G_t|.
$$

Here the sharp constant need not be imported. For a transform supported strictly inside $[-L,L]$, apply the cosine series of $x^2$ on this interval to the inverse transform, or first increase L slightly. It gives

$$
 -G''(0)=\frac{L^2}{3}G(0)
             +\frac{2L^2}{\pi^2}\sum_{n\ge1}
                       \frac{(-1)^n}{n^2}
                       [G(n\pi/L)+G(-n\pi/L)].
$$

The inverse transform here is smooth because of the window, and the sum of absolute coefficients is $L^2$. The derivative cost of the window at zero is $O(R^2)$. Divide by $t^2$ to conclude

$$
                    C_j(0,0)\le C_e(0,0).                   \tag{5}
$$

This is a finite-propagation estimate on equilibrium fluctuations. It only uses the commutator light cone; the thermal spectrum itself may have both energy signs. If a propagation speed c instead of 1 is known, the right side is multiplied by $c^2$.

The needed thermal Ward and pressure relations are

$$
 C_j(0,0)=\mathcal T\,(\epsilon+p)=\mathcal T^2 s,\qquad
 C_e(0,0)=\mathcal T^2\epsilon'(\mathcal T)=\mathcal T^3 s'(\mathcal T),
$$

where $p$ denotes the pressure, $\epsilon$ the energy density and s the entropy density. The first is a **real Euclidean tilt at zero**, not a requirement for an equilibrium state at finite boost. Indeed the limit of $V^{-1}\log Z(\tau,x)$ at a spatial displacement x is $\tau p((\tau^2+x^2)^{-1/2})$ in a rotation-covariant continuum cylinder, whose negative second derivative at zero is $\mathcal T^2s$. Equality with the volume-normalized momentum variance is a differentiated finite-pressure Ward identity, including contacts. The second follows from differentiating the actual Gibbs trace at fixed transfer. A temperature-dependent retuning of b in those derivatives is not allowed.

Under these identities and finite entropy at one positive temperature $\mathcal T_0$, (5) gives

$$
       s(\mathcal T)\le \frac{\mathcal T}{\mathcal T_0}s(\mathcal T_0),
                      \qquad 0<\mathcal T<\mathcal T_0 .
$$

For a monotone s it suffices to have the derivative inequality almost everywhere on the interval: the singular part of its distributional derivative is nonnegative. This avoids uniform regularity through a possible phase transition. In particular any residual entropy per physical volume is excluded under the stated inputs.

One does not need a volume-uniform differentiability theorem at inverse period proportional to the spatial side to obtain a little-oh bound. At each **fixed** trial temperature $\mathcal T$, take a finer regulator with the original shot and consider the hotter period near $1/\mathcal T$ of this very transfer. For growing physical side S and actual period of order S, monotonicity of quantum entropy under cooling gives

$$
      \log Z_{n(S)}\le S_{\rm vN}(\rho_{n(S)})
                  \le S_{\rm vN}(\rho_{\lfloor1/(a\mathcal T)\rfloor}) .
$$

If the right member has the asserted physical entropy density after the ordered mesh and volume limits for fixed $\mathcal T$, division by $S^3$ and then $\mathcal T\downarrow0$ yields $\log Z_{n(S)}=o(S^3)$ in the ordered sense. An $O(S^2)$ bound would require a finite-size comparison at moving temperature. Neither estimate alone implies a positive mass edge.

The missing Wilson step is precise. A vacuum construction at each fixed local support and ordinary spectral positivity do not provide the thermal KMS commutator cone, the small-momentum continuity of the Kubo susceptibility, or the real-tilt Ward identity including the **unprojected** thermal trace. A local stress limit can omit a pressure contact. I have not established those statements for the true tilted finite-period Wilson transfer.

## 5. Stronger route. A complex **time** inequality requiring no momentum cone

The following new calculation bypasses the thermal KMS, stress and boosted-pressure assumptions of §4. It uses only one bounded analytic function of the Euclidean time argument at a fixed **real** spatial translation. Its exact inequality holds in every original Wilson box. The remaining thermodynamic input is real and undifferentiated.

At fixed lattice let $U_j$ be translation by j spatial sites along a periodic axis. It commutes with the transfer. With lengths in physical units set

$$
     Z(z,j)=\operatorname{Tr}P^{z/a}U_j,\qquad
     f(z)=Z(z,j)/Z(t/2,0),\qquad \operatorname{Re}z>t/2 .
$$

Choose t sufficiently larger than a so the displayed powers are trace-class. Omit the null space in complex powers. By positivity of the operator spectrum and unitarity, $|f(z)|\le1$ on this half-plane. No bound on $U_{iy}$, no boost, no locality of the log transfer and no thermodynamic analytic continuation are used.

Let $K>2$. Restrict this analytic function to the upper and lower parts of the half-plane cut along $[t,2t]$. Harmonic measure of the slit at $Kt$ is at least $c/K$ with c numerical. One convenient explicit barrier, writing $u=z/t-1/2$, is

$$
  h(u)=\frac14\int_{1/2}^{3/2}
           \log\left|\frac{u+y}{u-y}\right|dy .
$$

It is positive harmonic in the slit domain, zero on the vertical boundary and at infinity. On the slit the integral before the factor $1/4$ is at most $\log 3+1+\log 2<4$. At $K-1/2$ it is at least $2/(K-1/2)$ before the factor $1/4$, by the elementary real logarithm bound. Therefore the slit has harmonic measure at least $1/(2K)$. The subharmonic maximum principle for $\log|f|$ gives

$$
 \log Z(t/2,0)-\log|Z(Kt,j)|
 \ge \int_{[1,2]}
       [\log Z(t/2,0)-\log|Z(st,j)|]\,d\omega_K(s),           \tag{6}
$$

where $\omega_K$ is the pushed-forward harmonic measure of both faces. Every integrand is nonnegative. Zeros of f cause no problem by truncating the logarithm from below before the maximum principle. This holds for the **actual** finite-regulator normalized partition, with the original coupling kept fixed over the varying powers.

To see why (6) is useful, suppose that on each fixed thermal cylinder, for the ordered continuum then spatial thermodynamic limits, the normalized real log trace per spatial volume tends to a finite function $h(t)$ at zero shift. Suppose also the real tilted pressure has the elementary cylinder-rotation law at shift $aj\to t$:

$$
       h(st;t)=\frac{s}{\sqrt{s^2+1}}\,
                         h\big(t\sqrt{s^2+1}\big).             \tag{7}
$$

Here the first argument is the thermal period and the second the skew displacement. The factor $s/\sqrt{s^2+1}$ is the projection of the spatial volume onto the plane perpendicular to the thermal cycle. An angle-independent subtraction per Euclidean four-volume cancels correctly. No differentiated tilt identity is needed. The input must apply to the real transfer powers integrated in (6), not just to one fitted local observable. Because $h(t)$ is nonnegative and nonincreasing, the same statement for absolute values suffices. Fatou on the nonnegative integral requires only almost-everywhere convergence on the slit and the limit at its evaluation point. It gives

$$
 h(t/2)-\frac K{\sqrt{K^2+1}}h(t\sqrt{K^2+1})
       \ \ge\ \frac{1-2/\sqrt5}{2K}\, h(t/2).
$$

Since $1-K/\sqrt{K^2+1}\le1/(2K^2)$, any fixed $K>1/(1-2/\sqrt5)$ yields a strict multiplicative contraction of h between lengths $t/2$ and $t\sqrt{K^2+1}$. For example take $K=20$. Iteration gives $h(t)\le C t^{-\epsilon}$ with a positive numerical power. There is no positive residual entropy density. At ordinary unshifted periods increasing with spatial side one now uses monotonicity of **log trace itself** against every fixed hotter period on the same transfer. This yields $o(S^3)$ on the ordered limits, without moving-temperature convergence in (7).

The physical issue remaining in this route is to justify the finite bulk-subtracted pressure and its real cylinder shape law. **Integer Wilson periods suffice in the ordered limit.** Take $t=t_a$ through approximating lengths with $t_a/(2a)$ integer, j by the same integer mesh convention and K integer. For $s\in[1,2]$ the bounded analytic ratio has $|f'(s t_a)|\le 4/t_a$ by Cauchy. Hence

$$
        |f(s t_a)|\le Z(a\lfloor s t_a/a\rfloor,j)/Z(t_a/2,0)
                                      + 4a/t_a .
$$

The numerator at integer powers is the positive twisted Wilson integral. Use the resulting lower bound on $-\log|f|$, clipped at zero, in (6). The additive sampling error disappears at each fixed spatial volume *before* taking the log per volume thermodynamic limit. Fatou applies at each step. An exponentially small upper bound in volume would not survive this additive error in the opposite order. The same proof allows rounding by a bounded number of steps for parity.

## 6. Replacing the whole slit in (6) by exact Wilson comparisons

The tilted-cylinder hypothesis on an interval of angles can be avoided entirely on the small-value side of (6). The following bound works at every regulator with all three ordinary transfer traces at the **same b**, and no unnormalized bulk constants. Hold the other two spatial periods fixed and suppress them. In native integers let $\mathbb T_L$ be the actual transfer with x-period L. Use $B(L)=\log\|\mathbb T_L\|$, $P_L=e^{-B(L)}\mathbb T_L$ and $Z_{s;L}(j)=\operatorname{Tr}P_L^s U_j$. With N a positive integer the periods $(s,j),(0,Nj)$ in the time and x plane generate the same lattice as $(s,j),(Ns,0)$. Swapping the two coordinate roles and dropping the translation gives

$$
   \log Z_{s;Nj}(j)\le \log Z_{j;Ns}(0)+j B(Ns)-s B(Nj).
$$

The symmetry is at the level of the path integral with product probability Haar. Also,

$$
    Nj B(Ns)\le \log\operatorname{Tr}\mathbb T_{Ns}^{Nj}
      =\log\operatorname{Tr}\mathbb T_{Nj}^{Ns}
      =Ns B(Nj)+\log Z_{Ns;Nj}(0).
$$

Thus

$$
 \boxed{\quad \log Z_{s;Nj}(j)
       \le \log Z_{j;Ns}(0)+N^{-1}\log Z_{Ns;Nj}(0).\quad}      \tag{8}
$$

The same calculation with roles interchanged bounds the vacuum correction in absolute value. No lattice rotation outside the signed permutations or positivity of a tilted Hamiltonian has entered.

For (6) choose now $aj\to4t$, space period $N a j$, and test $s a\in[t,2t]$. Divide by the original spatial volume. The right of (8) costs at most one half of the maximal ordinary log trace density at period $4t$ and spatial x-size between $Nt$ and $2Nt$, plus $N^{-1}$ times the unshifted density at $t/2$ on the original box. The latter uses only monotonicity on the given transfer. Consequently the slit loss is a fixed fraction under ordinary volume convergence or corresponding tail bounds, with no shape law on the slit. At the single larger evaluation length $Kt$, $K\gg4$, the estimate would be closed by a **lower** bound such as (7) only in this near-axial direction. In fact a relative tilt loss $o(1/K)$ along the low-temperature tail compared with the limiting unshifted entropy density would exclude a positive residual entropy. No error estimate uniform in K at finite mesh is needed.

For this argument pressure finiteness at fixed hotter periods must be controlled also on the indicated family of periods at the original coupling. An unknown geometry-dependent change of the return coupling cannot be ignored. Equation (8) itself requires no such limit and does not compare spectra at different b.

An equivalent way to report the new one-sided estimate is quantitative. In a finite-pressure thermodynamic cylinder limit with common unshifted density h as above, (6) and (8) imply for every integer $K>2$

$$
     h(Kt;4t)\ \le\ (1-1/(4K)) h(t/2) .
$$

If $h_\infty=\lim h(t)>0$, it follows that every small fixed tilt $x/(Kt)=4/K$ loses at least $h_\infty/(4K)$ in the upper limit as $t\to\infty$. Thus a residual entropy would force at least a linear loss in tilt. The elementary rotation formula has a quadratic loss $1-1/\sqrt{1+16/K^2}\le 8/K^2$. For example $K=64$ is enough to separate them by a fixed positive margin. This discrepancy concerns the whole thermal pressure, including any sectors invisible to separated local probes. It is not a statement that ordinary vacuum-sector Lorentz covariance establishes that rotation formula.

## 7. Exact diagonal Wilson transfer and vacuum subtractions

Use the unmodified isotropic Wilson action at the same b in every box below. Set $u=t+x,\ v=t-x$; the site parity is $u\equiv v\bmod 2$. The diagonal time and space units are $d_+=(1,1)$ and $d_-=(1,-1)$, both of physical length $\sqrt2 a$. A layer $u=k$ with spatial period $M d_-$ has M sites per spectator row. Retain the 2,3 links and one independent standard Gaussian variable $\zeta$ in the 18 real components of a complex three-by-three matrix for each segment $(k,v)\to(k,v+2)$. The unique 01 plaquette cut by this segment contains two oriented two-edge paths A,B between those endpoints through the two neighboring layers. Use

$$
 k_A(\zeta)=e^{-3b+\sqrt b\,\operatorname{Re}\operatorname{tr}A\zeta^\dagger},
 \qquad
 \int k_A k_B\,d\gamma=e^{-3b+b\operatorname{Re}\operatorname{tr}AB^\dagger}.
$$

This follows from $\|A+B\|^2=6+2\operatorname{Re}\operatorname{tr}AB^\dagger$. Use one factor per incident slab. Split 23 plaquettes by taking positive square roots. The mixed plaquettes and every 0 and 1 link belong to a unique slab. Integrate those links there with probability Haar. The slab kernel T is pointwise positive and Hilbert–Schmidt because each finite product is bounded by an exponential of a constant times the sum of the Gaussian norms.

Reflection about $u=k+1$ sends $(t,x)$ to $(k+1-x,k+1-t)$, fixes v, and exchanges the two paths with unchanged diagonal endpoints. Therefore the next slab is the adjoint of T after identification by $d_+$. The two-layer diagonal transfer $\mathbb D_M=TT^*$ in kernel order is both a positive operator and a positive kernel. There is no spatial drift by a half-step. It commutes with the spatial cycle U along $d_-$. The raw trace $\operatorname{Tr}\mathbb D_M^p U^q$ gives the ordinary Wilson integral on the period lattice generated by $(p+q,p-q)$ and $(M,-M)$, with $2pM$ sites in the displayed plane. The Gaussian factors restore every complete Wilson weight exactly. There is no missing constant. The same helical and complex-power arguments apply on the two diagonal axes since $x\mapsto-x$ interchanges them.

Write $B_A(L)=\log\|\mathbb T_L\|$, $B_D(M)=\log\|\mathbb D_M\|$. Use $F_A(s,j;L)$, $F_D(p,q;M)$ for logs of the normalized traces, suppressing the common spectator periods. For s,j of like parity with $s+j>0$, $L=N(s+j)$, the lattice generated by $(s,j),(0,L)$ also has basis $(s,j),(-Ns,Ns)$. Therefore

$$
 F_A(s,j;L)=F_D(p,q;M)+pB_D(M)-sB_A(L),
 \quad p=(s+j)/2,\quad q=(s-j)/2,\quad M=Ns.        \tag{D1}
$$

The ratio of diagonal to axial spatial volume is $\sqrt2 M/L=\sqrt2 s/(s+j)$. The inverse rule uses $M=N(p+q)$, $s=p+q,\ j=p-q,\ L=2Np$.

For either orientation i, $B_i(X)/X$ is nonincreasing by axis interchange and taking the other time to infinity. More precisely, for $X\le Y$,

$$
    0\le B_i(X)/X-B_i(Y)/Y\le F_i(X,0;Y)/(XY).          \tag{D2}
$$

The upper bound follows from $YB_i(X)\le XB_i(Y)+F_i(X,0;Y)$. The equal-tilt torus $(M,M),(0,2M)$ becomes the unshifted diagonal square of side M. The axial square of even side M becomes the diagonal helix with $p=q=M/2$ and spatial period M. Dropping twists and using $2B_A(M)\ge B_A(2M)$ gives

$$
 -2 F_D(M/2,0;M)\le M[B_D(M)-B_A(2M)]\le F_A(M,0;2M).   \tag{D3}
$$

Putting $X=\min(L,2M)$, $Y=\max(L,2M)$, and using $2pM=sL$, the absolute error in (D1) is at most

$$
 \frac pM\max\{2F_D(M/2,0;M),F_A(M,0;2M)\}
       +\frac{sL}{XY}F_A(X,0;Y).                        \tag{D4}
$$

For $p\mid M,\ p<M/2$, (D1) at $s=j=p$, (D3), and dropping the axial twist give

$$
 F_D(p,0;M)\le F_A(p,0;2M)+(2p/M) F_D(M/2,0;M).
$$

Taking $p=M/4$ for M divisible by four proves

$$
             F_D(M/2,0;M)\le 2 F_A(M/4,0;2M).           \tag{D5}
$$

All subtraction costs thus admit axial bounds at the original coupling.

## 8. Exact bridge entropy telescoping repair

Here P is either transfer divided by its own norm, U one spatial lattice translation (possibly by several steps) acting on the endpoint coordinate x, $p_r=P^r$ its symmetric positive kernel at integer time r. Use $Z(r)=\operatorname{Tr}P^r$, $F(t)=\operatorname{Tr}P^t U$ for traces, **not** their logs. All powers below are positive integers. A fixed-r log-convexity interpolation of a lower bound goes in the wrong direction for shorter steps. Instead move both bridge cuts.

For $0<r<t$ set

$$
 H_r(x,y)^2=p_r(x,y)p_{t-r}(y,Ux),\quad
 q_r=H_r^2/F(t),\quad
 B_r=\int q_r(x,y)\log\frac{p_r(x,y)}{p_{t-r}(y,Ux)}\,dx\,dy .
$$

The two comparison densities $a_r=p_r(x,y)^2/Z(2r)$ and $c_r=p_{t-r}(y,Ux)^2/Z(2t-2r)$ are normalized by symmetry and invariance of the reference measure. Thus

$$
     -\log\frac{Z(2t-2r)}{F(t)}
                  \le B_r\le \log\frac{Z(2r)}{F(t)} .          \tag{D6}
$$

Indeed $D(q_r\Vert a_r)=\log[Z(2r)/F(t)]-B_r$, and the other relative entropy has the opposite sign of B. Finiteness follows also from $\int q_r^2/a_r=Z(2r)Z(2t-2r)/F(t)^2$ and likewise for $c_r$. There is no absolute row entropy or common Doob drift term.

For $s>0$ the arithmetic-geometric mean applied in the two intermediate points gives

$$
 J_r(s)=\int H_r(x,y)p_s(y,z)H_r(x,z)\,dx\,dy\,dz
      \le \int p_r(x,y)p_s(y,z)p_{t-r}(z,Ux)\,dx\,dy\,dz
      = F(t+s).
$$

Since $P^s$ is a positive **operator**, the cross pairing
$\int H_r(x,y)p_s(y,z)H_{r+s}(x,z)\,dx\,dy\,dz$
is bounded by $\sqrt{J_r(s)J_{r+s}(s)}\le F(t+s)$ whenever $r+s<t$. Compare this integrand with the normalized genuine three-cut bridge

$$
          Q(x,y,z)=p_r(x,y)p_s(y,z)p_{t-r-s}(z,Ux)/F(t).
$$

Its marginals at $(x,y)$ and $(x,z)$ are $q_r,q_{r+s}$. Thus

$$
 \log\frac{F(t+s)}{F(t)}
 \ge\log\mathbb E_Q
      \left(\frac{p_{t-r}(y,Ux)p_{r+s}(x,z)}
                  {p_r(x,y)p_{t-r-s}(z,Ux)}\right)^{1/2}
 \ge\tfrac12(B_{r+s}-B_r).                                  \tag{D7}
$$

The last step is Jensen on the ratio, so everything outside the two cuts cancels before any estimates.

Choose $r_0=\lceil t/4\rceil$, $k=\lfloor(t-2r_0)/s\rfloor\ge1$ and telescope (D7) at $r=r_0,r_0+s,\ldots,r_0+(k-1)s$. Apply (D6) only at the two ends and use monotonicity of the **untwisted** trace to obtain

$$
 \boxed{\quad
 \log F(t+s)\ge \log F(t)
             -\frac1k\log\frac{Z(2r_0)}{F(t)},\qquad
 \log F(t)\le\frac{k}{k+1}\log F(t+s)
                      +\frac{\log Z(2r_0)}{k+1}.
 \quad}                                                     \tag{D8}
$$

If t is divisible by four and $2s\mid t$, the loss factor is $2s/t$. In all cases $1/(k+1)\le s/(t-2r_0)$. This holds at the **same translation and spatial periods** on the two sides. There is no assumption of a lower bound on the twisted trace. When replacing $\log F(t+s)$ by a nonnegative upper envelope H, the loss beyond H is at most $\log Z(2r_0)/(k+1)$.

At variable input dimension d, a countable hot record consisting of masks, lengths and group bins has Shannon cost bounded by the expected number of group values times the log of the per-group covering number, plus ordinary mask entropy. For example a subset of a predetermined N-set with mean count u costs at most $N h_2(u/N)\le u\log(eN/u)$. With the raw count of available positions known, a small expected density need not be multiplied by $\log N$. Equation (4) also bounds the ordinary thermal entropy at the **cold** period $2m$, since that entropy is at most its order-one-half Rényi entropy. In particular this conversion is stronger than the order-infinity bound $\log Z_{2m}$.
