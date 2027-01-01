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

The bridge telescoping (D6)–(D8) is the [bridge lemma](../diagonal-pressure.md#a-bridge-lemma-for-a-displaced-trace) (T1)–(T3). The axis exchange (8), the diagonal transfer with its Perron comparisons and the complex-time loss are [diagonal pressure](../diagonal-pressure.md) (9), §§2–3 and §4, with no shape law (7). In addition, for 4|M, $F_D(M/2,0;M)\le 2F_A(M/4,0;2M)$.

At variable input dimension d, a countable hot record consisting of masks, lengths and group bins has Shannon cost bounded by the expected number of group values times the log of the per-group covering number, plus ordinary mask entropy. For example a subset of a predetermined N-set with mean count u costs at most $N h_2(u/N)\le u\log(eN/u)$. With the raw count of available positions known, a small expected density need not be multiplied by $\log N$. Equation (4) also bounds the ordinary thermal entropy at the **cold** period $2m$, since that entropy is at most its order-one-half Rényi entropy. In particular this conversion is stronger than the order-infinity bound $\log Z_{2m}$.
