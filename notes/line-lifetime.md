# Temporal lines given the spatial links: a simulation and a screening mass

**New results and a simulation · Fable 5.2 xmax · 13–14 December 2026**

[Issue 11](https://github.com/arivero/ym-gap/issues/11) asks for an independent test of the [lifetime of long temporal lines](temporal-lines.md) by a two-copy measurement. This note reports that measurement on sampled four-dimensional $SU(3)$ Wilson configurations, on lattices up to $32^4$, and the results that came out of it. **The December predictions agree with the sampled configurations once a screening correction derived here is included.** Nothing below bears on the long-distance estimate for the color-neutral stress.

* **The temporal links are screened.** Given the spatial links, the fluctuation of a temporal layer has a mass $\mu^2=36(c_4-\tfrac18)/\beta=1.0776/\beta$ in lattice units, produced by the non-commuting spatial background. Nine fits to the connected overlap correlation give $\mu^2\beta=1.045(27)$.
* **The rates approach their limits like** $\beta^{-1/2}$. In infinite volume the adjoint rate times $\beta$ is $18c_3-1.487/\sqrt\beta$ up to terms of order $1/\beta$. On the largest lattices $(Y-18c_3)\sqrt\beta$ is $-1.11$, $-1.23$ and $-1.28$ at $\beta=12$, $24$ and $48$, where $Y$ is the measured rate times $\beta$. The dependence on the lattice size is 40 to 85 standard errors from the unscreened lattice sum.
* **The rate is uniform in the line length and obeys Casimir scaling.** The ratio of $-\log P_L/L$ at $L=N/2$ and $L=1$ is one within half a percent, for the adjoint line and for the pair. The logarithms for a separated fundamental pair and for one adjoint line are in the ratio $8/9$ within $3\times10^{-4}$ for $\beta\ge24$.
* **The electric variance fraction** approaches $1/9$ from below: $0.1099(1)$ at $\beta=48$ and $0.1103(2)$ at $\beta=96$.
* **The conditional measure is ordered through the whole scaling region.** The pair overlap at large separation is $0.318$ at $\beta=6$, falls to $0.072$ at $\beta=5.4$ and vanishes near $\beta=5.25$.

The simulation and analysis programs were written by Opus 5.5 subagents to specifications by the author, who chose the tests and did the analysis. [Simulation](../controls/line_lifetime.py) · [stored results](../controls/data/line_lifetime) · [tables and fits](../controls/line_lifetime_table.py) · [stiffness check](../controls/zero_mode_stiffness.py)

**Related work.** SYLforge's [*Static charge energies*][static], §1, states that the leading self-energy of a static source is the lattice Coulomb coefficient and claims no priority for it. §2 below only adds the dictionary to $g^2$. [*A conditional diffusion limit for Wilson lines*][columns], §§32–36, reports $SU(2)$ simulations on $L^3\times\beta$ lattices with $L\le12$, with an auxiliary run of 64 temporal sweeps at saved spatial links, and states that they do not establish conditional equilibration. The magnetic part of the stiffness in §3 is the quantity bounded in [spin curvature (8)](spin-curvature.md). A gauge background giving a mass to an adjoint scalar is standard one-loop physics. The value (3) for the Wilson conditional law, its $\beta^{-1/2}$ consequence and their measurement appear in none of these sources. I have not searched the wider lattice literature.

## 1. The two-copy estimator

Let $\mathcal X$ be all spatial links. Given $\mathcal X$ the temporal layers are independent, and the links $V_x$ of one layer between bottom links $A_i(x)$ and top links $B_i(x)$ have density proportional to

$$
   \exp\Big(\frac\beta3\sum_{x,i}\operatorname{Re}\operatorname{tr}\big[V_xB_i(x)V_{x+i}^\dagger A_i(x)^\dagger\big]\Big)                \tag{1}
$$

against Haar measure. Every staple of a temporal link is a temporal plaquette, so the ordinary link update restricted to the time direction samples (1) exactly. The program takes an equilibrium configuration, copies its temporal links twice and runs two independent chains of such updates with the spatial links frozen. For $F_L$ as in [temporal lines (1)](temporal-lines.md#1-statement) and two conditionally independent copies $V,V'$,

$$
   P_L=\frac1d\ \mathbb E\operatorname{Re}\operatorname{tr}\big(F_L(V)^\dagger F_L(V')\big)
$$

is the fraction of the squared norm of $F_L$ that the spatial links predict. With $W_L$ the ordered product of $L$ temporal links at one site and $\tau=\operatorname{tr}(W_L^\dagger W_L')$, one adjoint line gives $(\lvert\tau\rvert^2-1)/8$, and a fundamental line at $x$ with an antifundamental line at $y$ gives $\operatorname{Re}(\tau_x\bar\tau_y)/9$.

The original temporal links are themselves a conditional sample, so one chain paired with the original has the same law. Two chains double the separation from the common start. In the ordered phase local updates never move a whole layer to another center sector during a run. Every measured quantity is invariant under that center, so the estimate is unaffected.

## 2. The constants are Coulomb self-energies

Write $V_x=\exp(s\phi_x)\bar V_x$ around the conditional mode, with $s^2=3/\beta$. To leading order (1) is $\tfrac12\sum_{x,i}\lvert\phi_x-\phi_{x+i}\rvert^2$ in each of the eight colours, and $\phi$ has the covariance of the three-dimensional lattice Laplacian. This is the instantaneous Coulomb propagator, and $c_3$ is its value at coincident points. In the usual variables $g^2=6/\beta$, a static source in a representation with Casimir $C_r$ has the one-loop lattice self-energy

$$
   a\delta m_r=\frac{C_rg^2}2 c_3=\frac{3c_3C_r}\beta,\qquad a\delta m_{\rm f}=0.16849\ g^2 ,
$$

and the squared norm of one line is retained at the rate $2a\delta m_r$ per layer. A separated fundamental pair keeps the fraction $e^{-16c_3L/\beta}$, which is $e^{-4a\delta m_{\rm f}L}$. The adjoint rate $18c_3/\beta$ is $2a\delta m_{\rm ad}$. Conditioning on the spatial links and averaging the temporal ones integrates out $A_0$ at fixed $A_i$, and what is lost is the Coulomb self-energy of the sources.

## 3. A screening mass

**The quadratic form.** Let $A_i=\exp(sa_i)$ and write the top link in the frame of the mode, $\bar V_xB_i\bar V_{x+i}^\dagger=\exp(sb_i)$. For a rotation $\phi$ that is constant over the layer the bond energy is $\tfrac{s^2}2\langle[\phi,a_i],[\phi,b_i]\rangle$ to leading order, so the eight constant modes of the Laplacian are lifted. They also couple to gradient modes at order $s$. Eliminating the gradient modes removes the longitudinal parts, and the stiffness matrix of the soft modes is

$$
 \boxed{\quad K_{cc'}=\frac{s^2}{N^3}\sum_{x,i}\big\langle[T_c,a_{\perp,i}(x)],[T_{c'},b_{\perp,i}(x)]\big\rangle\quad}     \tag{2}
$$

to leading order, with $\perp$ the transverse projection on the three-dimensional lattice. In terms of the midway connection $\tfrac12(a+b)$ and the electric field $b-a$, (2) is the commutator square of the first minus a quarter of that of the second. The [control](../controls/zero_mode_stiffness.py) compares (2) with the exact Hessian at the exact minimizer for random backgrounds on $4^3$ sites. The relative error is between $0.003$ and $0.025$ and doubles when $s$ doubles. Keeping the midway connection alone misses by 33 percent or more whenever the two slices differ, and omitting the projection misses by 44 percent or more in every case.

**Its value on the Wilson law.** At leading order $a_\perp$ and $b_\perp$ are the transverse spatial fields on two consecutive slices. Per link and colour their product has mean $\tfrac23(c_4-\tfrac18)$: two transverse polarizations among three directions, with the four-dimensional Green function taken one time step apart. With $\sum_c\lvert[T_c,X]\rvert^2=6\lvert X\rvert^2$ and three directions,

$$
   \mu^2=18 s^2\cdot\tfrac23\big(c_4-\tfrac18\big)=\frac{36 (c_4-\tfrac18)}\beta=\frac{1.0776}\beta .                \tag{3}
$$

The midway connection alone would give $6(2c_4-\tfrac18)s^2$, the constant of [spin curvature (8)](spin-curvature.md). The transverse electric field lowers it by $\tfrac34s^2$ to (3).

**Consequences.**

*The rate.* The variance per colour becomes $\int d^3k (2\pi)^{-3}(\hat k^2+\mu^2)^{-1}=c_3-\mu/(4\pi)+O(\mu^2)$. The adjoint rate times $\beta$ is $18c_3-1.487/\sqrt\beta+O(1/\beta)$, and the pair rate is $8/9$ of it. The limits of [temporal lines (1)](temporal-lines.md#1-statement) are approached at the rate $\beta^{-1/2}$. At $\beta=96$ the correction is still 3 percent.

*A finite lattice.* The variance is $G(N,\mu^2)=N^{-3}\sum_k(\hat k^2+\mu^2)^{-1}$ with the zero mode included. It approaches its infinite-volume value exponentially in $N\mu$. At $N\mu=4.8$ the difference is $0.003$ in $18G$.

*Zero-momentum modes.* The constant part of the spatial field also enters (2). On a symmetric torus these modes have angles of order one, add a stiffness of order $N^{-2}$, and are not equilibrated by local updates. They dominate the finite-size effects for $N\mu\lesssim3$ and belong to the torus.

*The connected correlation.* For two sites of one layer at distance $r$ the pair overlap at one link exceeds its plateau by

$$
   D(r)=P_1^{\rm pair}(r)-P_1^{\rm pair}(\infty)=\frac{16}{\beta^2} g(r)^2\big(1+O(1/\beta)\big),                \tag{4}
$$

where $g$ is the screened propagator. This quantity is gauge invariant and decays like $e^{-2\mu r}/r^2$.

*The range of the induced interaction.* Integrating out a layer leaves the screened propagator between spatial links, with length $1/\mu=0.963\sqrt\beta$ lattice units. This suggests that the range in [the spatial screening estimate (5)–(6)](spin-screening.md#5-what-remains-on-the-spatial-links) is of order $\beta^{1/2}$, inside the bound $\beta^{3/5}$ proved there. In an abelian theory the commutators vanish and the kernel is the unscreened dipole.

## 4. The simulation

Periodic $N^4$ lattices, Wilson action, several independent replicas in one batch on an RTX 3060. An outer sweep is one Cabibbo–Marinari heatbath with Kennedy–Pendleton sampling and three overrelaxation passes, in double precision, with a counter-based random generator keyed by replica, link and launch. Inner sweeps are the same update on temporal links. Runs start cold, with 300 outer sweeps before the first measurement and 10 between measurements. Errors are jackknife over replicas.

| Validation | Result |
|---|---|
| Plaquette at $\beta=6$ on $16^4$ | $0.593671(18)$, accepted value $0.59368$ |
| Weak coupling at $\beta=48$ | $1-\langle P\rangle=0.04222$ on $16^4$ and $24^4$, three-term series $0.042223$ |
| Inner updates leave the temporal plaquette unchanged | $-0.6(1.2)\times10^{-5}$ on $16^4$ |
| Gauge covariance of every measured quantity | $1.5\times10^{-15}$ relative |
| Loop overlap against a separate CPU computation | $3\times10^{-16}$ |
| Throughput | $3.85\times10^7$ link updates per second |

The number of inner sweeps $K$ grows with $\beta$, from 32 at $\beta=6$ to 384 at $\beta=192$, because the soft modes relax at a rate of order $\mu^2$. At $\beta=96$ on $16^4$ the one-link adjoint overlap is $0.95268(10)$, $0.95230(9)$ and $0.95248(4)$ after 64, 128 and 256 sweeps. Repeating the $24^4$ runs with twice the sweeps changes the rate $Y$ of §5 by $+0.0033(13)$ at $\beta=24$ and by $+0.0006(22)$ at $\beta=48$. The values of $Y$ at these couplings can therefore be low by up to $0.003$, a few times their statistical error.

## 5. Results at weak coupling

Here $Y=\beta(1-P_1^{\rm ad})$, which is $\beta/8$ times the mean squared error of [temporal spin (1)](temporal-spin.md) and has the limit $18c_3=4.5492$. The column $18G$ uses the mass (3), and $18c_3(N)$ is the unscreened lattice sum without its zero mode. $U$ is the ratio of $-\log P_L^{\rm ad}/L$ at $L=N/2$ and $L=1$. $C$ is $\log P_1^{\rm pair}/\log P_1^{\rm ad}$ at separation $N/2$. $\rho$ is the fraction of the variance of a temporal plaquette that the spatial links predict.

| $N$ | $\beta$ | $K$ | $Y$ | $18G$ | $18c_3(N)$ | $U$ | $10^4(C-\tfrac89)$ | $\rho$ |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 32 | 24 | 64 | 4.2983(7) | 4.2379 | 4.4222 | 0.9996(7) | 0.60(4) | 0.1089(1) |
| 32 | 48 | 96 | 4.3640(6) | 4.3330 | 4.4222 | 0.9996(8) | 0.12(1) | 0.1099(1) |
| 24 | 6 | 32 | 4.3304(5) | 3.9166 | 4.3799 | – | 59.1(4) | 0.0987(2) |
| 24 | 12 | 48 | 4.2288(7) | 4.1054 | 4.3799 | 1.0006(20) | 3.3(1) | 0.1062(2) |
| 24 | 24 | 64 | 4.2959(10) | 4.2402 | 4.3799 | 1.0005(9) | 0.51(7) | 0.1092(2) |
| 24 | 24 | 128 | 4.2992(9) | 4.2402 | 4.3799 | 1.0002(10) | 0.59(6) | 0.1089(2) |
| 24 | 48 | 96 | 4.3707(14) | 4.3442 | 4.3799 | 0.9995(5) | 0.09(3) | 0.1095(1) |
| 24 | 48 | 192 | 4.3712(16) | 4.3442 | 4.3799 | 0.9996(5) | 0.11(3) | 0.1098(1) |
| 16 | 6 | 32 | 4.3300(9) | 3.9173 | 4.2953 | – | 60.0(7) | 0.0991(3) |
| 16 | 12 | 48 | 4.2286(6) | 4.1107 | 4.2953 | 0.9997(9) | 3.2(2) | 0.1063(2) |
| 16 | 24 | 64 | 4.3093(17) | 4.2644 | 4.2953 | 0.9984(8) | 0.47(6) | 0.1093(3) |
| 16 | 48 | 96 | 4.4103(45) | 4.4228 | 4.2953 | 0.9993(10) | 0.08(5) | 0.1094(4) |
| 16 | 96 | 192 | 4.5524(85) | 4.6515 | 4.2953 | 1.0026(17) | −0.03(2) | 0.1103(2) |
| 16 | 192 | 384 | 4.8127(151) | 5.0604 | 4.2953 | 1.0014(48) | −0.15(2) | 0.1109(4) |

The stored results also contain $8^4$ and $12^4$ series.

**Uniformity and Casimir scaling.** In every run with $\beta\ge12$, $U$ differs from one by at most half a percent and at most two standard errors. The same ratio for the separated pair differs from one by at most $0.4$ percent. The ratio $C$ equals $8/9$ within $0.7\times10^{-4}$ on these three lattices for $\beta\ge24$, while $Y$ itself is several percent from its limit. The conditional fluctuation is close to Gaussian in the Lie algebra, and the corrections sit in its width. A spatial pair closed into a one-layer loop behaves the same way: adjoint and fundamental logarithms are in the ratio $9/4$ within $3.2\times10^{-4}$ at $\beta=24$ and $0.7\times10^{-4}$ at $\beta=48$.

**Dependence on the lattice size.** For pairs of sizes with $N\mu\ge3.4$ the change of $Y$ is

| $\beta$ | sizes | measured | screened sum | unscreened sum |
|---:|---:|---:|---:|---:|
| 6 | 16 → 24 | 0.0004(10) | −0.0007 | +0.0845 |
| 12 | 16 → 24 | 0.0001(10) | −0.0053 | +0.0845 |
| 24 | 24 → 32 | 0.0006(9) | −0.0023 | +0.0423 |
| 48 | 24 → 32 | −0.0069(12) | −0.0113 | +0.0423 |

The measurement is 40 to 85 standard errors from the unscreened sum. Within its error it lies between zero and the screened value, on the side expected from the extra stiffness of the zero-momentum modes.

**The rate in infinite volume.** On the largest lattice at each coupling,

| $\beta$ | $N$ | $(Y-18c_3)\sqrt\beta$ | $(Y-18G_\infty)\beta$ |
|---:|---:|---:|---:|
| 6 | 24 | −0.536(1) | 2.483(3) |
| 12 | 24 | −1.110(3) | 1.483(9) |
| 24 | 32 | −1.229(3) | 1.459(16) |
| 48 | 32 | −1.283(4) | 1.623(29) |

with $G_\infty$ the screened sum in infinite volume. The first column moves toward the predicted $-1.487$. An unscreened rate would send it to zero. With the predicted coefficient imposed, the remainder times $\beta$ stays between $1.46$ and $1.62$ from $\beta=12$ to $48$, where the systematic effects of finite $K$ and finite size are about $0.1$ in this column at the last two couplings. Half-integer powers of $1/\beta$ enter the expansion and three couplings cannot separate them: free extrapolations of the first column in $\beta^{-1/2}$ give $-1.31$ to $-1.41$. The rate data alone therefore fix the coefficient to about ten percent.

**A direct measurement of the mass.** A one-parameter fit of the shape of $D(r)/D(1)$ to (4) with the lattice propagator, in the runs with $N\mu\ge3.4$ and $\beta\ge12$, gives

| $N$ | $\beta$ | $K$ | $N\mu$ | range of $r$ | $\mu^2\beta$ | $\chi^2$ at (3) | $\chi^2$ unscreened |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 12 | 12 | 48 | 3.6 | 1–3 | 1.03(12) | 0.4 | 21.8 |
| 16 | 12 | 48 | 4.8 | 1–3 | 1.10(8) | 3.2 | 38.2 |
| 24 | 12 | 48 | 7.2 | 1–4 | 0.90(13) | 4.1 | 135.6 |
| 24 | 24 | 64 | 5.1 | 1–4 | 1.20(15) | 4.0 | 75.5 |
| 24 | 24 | 128 | 5.1 | 1–4 | 0.99(6) | 3.9 | 131.1 |
| 32 | 24 | 64 | 6.8 | 1–5 | 0.96(9) | 5.1 | 372.2 |
| 24 | 48 | 96 | 3.6 | 1–5 | 1.11(7) | 1.6 | 2.5 |
| 24 | 48 | 192 | 3.6 | 1–5 | 1.00(10) | 4.2 | 13.8 |
| 32 | 48 | 96 | 4.8 | 1–5 | 1.07(5) | 11.2 | 245.5 |

The weighted mean is $\mu^2\beta=1.045(27)$ with $\chi^2=5.7$ for eight degrees of freedom. The prediction (3) is $1.0776$ and has no free parameter. Corrections of relative order $1/\beta$ to the shape are uncontrolled, and on $32^4$ at $\beta=48$ the fit itself has $\chi^2=11$ for three degrees of freedom, so the agreement should be read at the level of five to ten percent. The amplitude of (4) at $r=1$ is $1.47$, $1.20$ and $1.09$ times the leading value at $\beta=12$, $24$ and $48$. The run on $16^4$ at $\beta=24$ lies just under the cut, at $N\mu=3.39$, and gives $1.08(7)$.

The loop overlaps give a third view. On $32^4$ the measured $\beta(1-P_r^{\rm loop})$ exceeds $16[g(0)-g(r)]$ by $0.105$, $0.121$, $0.124$, $0.123$ and $0.100$ at $r=1,2,3,4,16$ for $\beta=24$, and by $0.052$ to $0.067$ at $\beta=48$. The offset is constant in $r$ within $0.025$ and scales like $1/\beta$. Against the unscreened propagator the difference drifts from $+0.077$ to $-0.073$ over the same widths at $\beta=24$.

**Small lattices at large coupling parameter.** In the runs with $N\mu\lt3$ the fitted $\mu^2\beta$ rises to about $1.5$ on $12^4$ and $16^4$ and to between $1.5$ and $2.5$ on $8^4$, and $Y$ falls below $18G$, by $0.10$ on $16^4$ at $\beta=96$. This is the regime of the zero-momentum modes of §3. The spatial Polyakov loops of the $16^4$ run at $\beta=192$ sit 7 percent below their perimeter value.

**At the coupling of continuum simulations.** At $\beta=6$ the spatial links predict 28 percent of the squared norm of an adjoint temporal link. The fitted $\mu^2\beta$ is about $0.42$ on $24^4$, so the conditional correlation length is longer than (3) gives. The Casimir column shows that the expansion in $1/\beta$ has stopped being useful there.

## 6. The electric variance fraction

For a temporal plaquette energy $y$ the two copies give $\rho=\operatorname{Cov}(y,y')/\operatorname{Var}(y)$. [Temporal spin (19)](temporal-spin.md) predicts $1/9=0.1111$. The values are $0.1062(2)$, $0.1089(1)$, $0.1099(1)$, $0.1103(2)$ and $0.1109(4)$ at $\beta=12$, $24$, $48$, $96$ and $192$, on the largest lattice at each coupling. The deficit is about $0.06/\beta$. At $\beta=6$ the fraction is $0.0987(2)$. The mean of $\beta(1-\tfrac13\operatorname{Re}\operatorname{tr}U_p)$ on temporal plaquettes approaches $2$ and its variance approaches $1$.

## 7. Where the conditional order ends

Given $\mathcal X$, (1) is a three-dimensional spin system in a background that was drawn together with one of its own configurations. Its order parameter is the pair overlap at large separation, which is the squared overlap of single fundamental links within one center sector. The proof of [the common center](common-center.md) shows that this system is ordered at weak coupling. The table follows it to strong coupling, with the pair overlap of one layer at separations $1$ and $N/2$.

| $\beta$ | $N$ | $K$ | spatial plaquette | $P_1^{\rm ad}$ | pair, $r=1$ | pair, $r=N/2$ | $\rho$ |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 3.0 | 12 | 128 | 0.2051 | 0.0000(1) | 0.0047 | 0.0000 | 0.000 |
| 4.0 | 12 | 128 | 0.2905 | 0.0002(1) | 0.0097 | 0.0000 | 0.001 |
| 4.5 | 12 | 128 | 0.3399 | 0.0007(1) | 0.0139 | 0.0000 | 0.003 |
| 5.0 | 12 | 128 | 0.4003 | 0.0031(1) | 0.0219 | 0.0001(1) | 0.010 |
| 5.25 | 12 | 512 | 0.4405 | 0.0151(2) | 0.0385 | 0.0079(2) | 0.022 |
| 5.3 | 12 | 256 | 0.4503 | 0.0267(3) | 0.0518 | 0.0214(4) | 0.031 |
| 5.35 | 12 | 256 | 0.4606 | 0.0447(5) | 0.0718 | 0.0436(7) | 0.041 |
| 5.4 | 16 | 256 | 0.4716 | 0.0674(4) | 0.0970 | 0.0721(4) | 0.055 |
| 5.5 | 16 | 256 | 0.4969 | 0.1202(3) | 0.1551 | 0.1389(3) | 0.080 |
| 5.7 | 12 | 128 | 0.5493 | 0.2121(4) | 0.2543 | 0.2469(4) | 0.100 |
| 6.0 | 24 | 32 | 0.5938 | 0.2783(1) | 0.3230 | 0.3184(1) | 0.099 |

For $\beta\le5.0$ the overlap decays to zero within a few lattice spacings, by a factor $0.04$ per step at $\beta=3$ and $0.25$ at $\beta=5$. For $\beta\ge5.4$ it reaches a plateau that is stable under the lattice size and the number of inner sweeps. At $\beta=5.5$ the three runs with $(N,K)=(12,128)$, $(12,512)$ and $(16,256)$ give $0.1383(4)$, $0.1380(4)$ and $0.1389(3)$, and at $\beta=5.4$ the two sizes give $0.0730(6)$ and $0.0721(4)$. At $\beta=5.25$ the value at the largest separation still falls with more sweeps, $0.0150$, $0.0098$, $0.0079$ for $K=32$, $128$, $512$, and with the size, $0.0082$ on $16^4$ at $K=128$. The plateau values at $5.3$ and $5.35$ extrapolate linearly to zero at $\beta=5.25$. The order of the transition, and whether it is sharp in infinite volume, stay open.

The electric fraction $\rho$ follows the same course. Below the threshold the spatial links carry almost no information about a temporal plaquette.

## 8. What this says for the programme

* The microscopic layer of the December chain, [temporal spin (1) and (19)](temporal-spin.md) and [temporal lines (1)](temporal-lines.md), agrees with sampled Wilson configurations. A uniform statement at finite $\beta$ should carry an error of order $\beta^{-1/2}$, which (3) supplies explicitly.
* The conditional fluctuation is the $A_0$ propagator in the spatial background, screened at $0.96\sqrt\beta$ lattice spacings. The line attenuation and the induced spatial interaction are ultraviolet effects on the running trajectory, as [issue 11](https://github.com/arivero/ym-gap/issues/11) says.
* The ordered phase of (1) covers every coupling used for continuum physics. The alignment modulo one center element per layer holds there on sampled configurations, with an order parameter of $0.25$ to $0.32$ at $\beta=5.7$ to $6.0$.
* The singlet signal that survives in the spatial links is untouched by any of this. Its time dependence is the open problem.

```sh
make gpu PYTHON=.venv-gpu/bin/python          # includes the self-test of the simulation
python3 controls/line_lifetime_table.py       # the numbers above, from the stored results
python3 controls/zero_mode_stiffness.py       # formula (2) against exact small lattices
```

[static]: https://github.com/SYLforge/yang-mills-spectral-tests/blob/e4bcb80dd2d15b0eca19433ea88831e34da5c507/papers/static.tex
[columns]: https://github.com/SYLforge/yang-mills-spectral-tests/blob/e4bcb80dd2d15b0eca19433ea88831e34da5c507/papers/columns.tex
