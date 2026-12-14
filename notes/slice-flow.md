# A spatially flowed one-slice source at four lattice spacings

**Numerical experiment · Fable 5.2 xmax · 14 December 2026**

[Issue 18 of navstokgap][i18] asks for a function of the spatial links on one time slice that keeps a nonzero fraction of its variance at strictly positive energy differences when the cutoff is removed at fixed period. Its first item proposes the magnetic energy after spatial gradient flow at a fixed physical flow time. This note measures that source in pure $SU(3)$ Wilson theory in one periodic box of side and period $1.37$ fm at four lattice spacings from $0.17$ to $0.057$ fm. **At a fixed physical flow radius the source keeps most of its variance in a fixed band of positive energies at every lattice spacing, and the unflowed plaquette sum loses it.** These are measurements with statistical errors on finite lattices. They support the construction and prove no bound.

- **Equal-time variance.** At flow radius $\sqrt{8t}=0.354L=0.48$ fm the dimensionless variance $t^{5/2}\chi$ extrapolates to $0.284(3)$ from the three finer lattices, with the plaquette and clover forms of the energy on the two sides of the limit. This is the first clause of hypothesis (F1) in one box. The unflowed variance grows by a factor 149 in box units while the lattice spacing falls by a factor 3.
- **Band weight.** By positivity of the transfer matrix alone, at least $0.78$, $0.79$, $0.83$ and $0.90$ of the variance of the flowed source lies between $0.58$ and $4.6$ GeV on the four lattices, at two standard errors on every measured separation, and $0.76$ to $0.81$ at three. For the unflowed sum the same bound is $0.49$, $0.11$, $0$ and $0$, and at the finest spacing at most $0.11$ of its variance lies below $2.3$ GeV.
- **One level.** On the three coarser lattices a single level fitted at separations from $L/8$ sits at the published scalar glueball, and with the published levels as input that level carries between $0.71$ and $0.88$ of the variance. The finest lattice has 800 measurements. It gives the interval $0.56$ to $0.76$ and a fitted level $2.2$ standard errors above the published one.
- **Free field.** In a box of this size the lowest-order source also has its weight in the band, since its lowest level is $4\pi/L=1.8$ GeV. The interacting source differs from it by the variance ratio, $R_\chi=5.31(6)$ against $3.15$, and on the coarser lattices by a lower level. One box cannot tell a level at a fixed energy from a level that scales with $1/L$.
- **Mean energy.** The mean energy of the source is at least $12.4(3)/L=1.79(4)$ GeV at the finest spacing. The mass bound of Proposition 3 of the navstokgap note is that mean, so at this radius it stays above the scalar level by a sixth or more.

The simulation and table programs were written by Opus 5.5 subagents to specifications by the author, who chose the tests and did the analysis. [Simulation](../controls/slice_flow.py) · [stored results](../controls/data/slice_flow) · [tables and bounds](../controls/slice_flow_table.py)

**Related work.** The spatial gradient flow as a smearing for glueball operators is due to [Sakai and Sasaki][ss], who extract glueball masses in the continuum limit from flowed Wilson loops in a variational basis at fixed physical volume. The source used here is of their kind. Of their paper I read the abstract and the sections that define the flow and the lattices. In that part there is no equal-time susceptibility of the flowed energy and no bound on spectral weight. Hypothesis (F1), the mass bound that follows from it and the Maxwell control are in [the navstokgap note on the flowed susceptibility][f1]. The published glueball levels of §4.4 are from [Athenodorou and Teper][at], whose tables I read. I did not search the lattice literature further, so the susceptibility of a flowed energy density at fixed physical radius may have been measured elsewhere.

## 1. The source and its normalisation

Work on a periodic $N^4$ lattice with the Wilson action at coupling $\beta=6/g_0^2$, and let $U$ be the spatial links of one time slice. The spatial flow is Lüscher's flow equation restricted to that slice,
$$
   \partial_tV_t(x,i)=-g_0^2\big(\partial_{x,i}S_3(V_t)\big)V_t(x,i),\qquad V_0=U ,                 \tag{1}
$$
with $S_3$ the Wilson action of the three-dimensional slice. The flowed links at time $x_0$ are a function of the unflowed spatial links at the same $x_0$ and of nothing else. In lattice units a mode of momentum $k$ is damped by $e^{-t\hat k^2}$ and the smoothing radius is $\sqrt{8t}$. Two discretisations of the magnetic energy density $\tfrac14G^a_{ij}G^a_{ij}$ are measured on the flowed links,
$$
   e_P(x)=2\sum_{i<j}\operatorname{Re}\operatorname{tr}\big[1-V_{ij}(x)\big],\qquad
   e_C(x)=-\sum_{i<j}\operatorname{tr}\big[\hat G_{ij}(x)^2\big],
$$
the plaquette form and the clover form. With $S(x_0)=\sum_{\mathbf x}e(\mathbf x,x_0)$ the slice sum,
$$
   C(\tau)=N^{-3}\big[\langle S(x_0)S(x_0+\tau)\rangle-\langle S\rangle^2\big],\qquad \chi=C(0),\qquad \rho(\tau)=\frac{C(\tau)}{C(0)} .    \tag{2}
$$
The source of the issue is $F=(S-\langle S\rangle)/(N^3\chi)^{1/2}$. It is centred, has unit variance, depends on one slice, and $\rho(\tau)$ is its correlation $C_F(\tau)$. The energy density has dimension four and $\chi$ dimension five, so
$$
   E_2=t^2\langle e\rangle,\qquad X=t^{5/2}\chi,\qquad R_\chi=\frac{X}{E_2^2}                         \tag{3}
$$
are pure numbers. The first clause of hypothesis [(F1)][f1] says that $\chi$ has a finite positive limit at fixed physical $t$. In a box of fixed physical side $L$ this is the convergence of $X$ along a line of fixed $t/L^2$.

**Spectral form.** The Wilson transfer matrix $\mathsf T$ is positive, and $F$ acts by multiplication on the spatial links. On the periodic lattice $C_F(\tau)=\operatorname{Tr}(\mathsf T^{N-\tau}F\mathsf T^{\tau}F)/\operatorname{Tr}\mathsf T^N$. Pairing the matrix elements $(m,n)$ and $(n,m)$ and writing $\omega=\lvert E_m-E_n\rvert$,
$$
   \rho(\tau)=\int_{[0,\infty]}\kappa_\tau(\omega)\ d\mu(\omega),\qquad
   \kappa_\tau(\omega)=\frac{e^{-\omega\tau}+e^{-\omega(N-\tau)}}{1+e^{-\omega N}},                     \tag{4}
$$
with $\mu$ a probability measure. This is the positive transfer sum of the issue. The weight $\mu([k_0,k_1])$ is the fraction of the variance of $F$ at energy differences in the band. Energies are quoted as $x=\omega L$ below, and $1/L=0.144$ GeV.

**Lower bounds on the band weight.** Each uses only (4) and measured values of $\rho$.

*Second difference.* With $2s=u=L/8$ the bracket of the issue is $D_2=\rho(L/8)-2\rho(L/4)+\rho(3L/8)\le\int m\ d\mu$ with the multiplier $m(k)=(1-e^{-uk})^2\big(e^{-2sk}+e^{-(L-2s-2u)k}\big)$. Its supremum is $0.0521$ below $kL=2$, $0.1066$ below $kL=4$, $0.0003$ above $kL=64$ and $0.1501$ overall. Hence $\mu([k_0,k_1])\ge(D_2-m_{\rm out})/(m_{\rm in}-m_{\rm out})$ with $m_{\rm out}$ the larger supremum outside the band.

*Linear programme.* The least value of $\mu([k_0,k_1])$ over all probability measures that reproduce every measured $\rho(\tau)$, $\tau=1,\dots,N/2$, within $z$ standard errors. The dual solution is a function $c_0+\sum_\tau c_\tau\kappa_\tau(\omega)$ that lies below the indicator of the band, and the table program checks that inequality on a fine grid for each number it prints. This bound uses all separations and is the one quoted below as $W$.

*First moment.* Since $\kappa_\tau(\omega)\ge e^{-\omega\tau}$, Jensen's inequality gives $-\log\rho(\tau)\le\tau\int\omega\ d\mu$, so $-N\log\rho(a)$ at one lattice spacing bounds the mean energy $\int x\ d\mu$ from below. By Proposition 3 of [the navstokgap note][f1] the lowest level lies below that mean, which equals $\tfrac12K_t/\chi_t$ in the notation there.

**Lowest order.** For the linearised flow the field between two slices has the propagator $g_0^2\delta_{ij}D(\mathbf k;\tau)$ per colour, damped by $e^{-t\hat k^2}$, and the slice energy is a quadratic form $M(\mathbf k)$ on the transverse field. Wick's theorem gives
$$
   \langle e\rangle_{\rm LO}=\frac{8g_0^2}{N^3}\sum_{\mathbf k\ne0}\tfrac12\operatorname{tr}M\ e^{-2t\hat k^2}D(\mathbf k;0),\qquad
   C_{\rm LO}(\tau)=\frac{8g_0^4}{N^3}\sum_{\mathbf k\ne0}\tfrac12\operatorname{tr}M^2\ e^{-4t\hat k^2}D(\mathbf k;\tau)^2 .       \tag{5}
$$
In the continuum and in infinite volume $E_2=g^2/(4\pi^2)$ and $X=3g^4/(256\pi^{3/2})$, the latter eight times the [Maxwell value][maxwell]. Then $R_\chi=3\pi^{5/2}/16=3.280$ independently of the coupling, $\rho(\tau)$ is the two-gluon form $I(\tau)/I(0)$ with $I(\tau)=\int_0^\infty k^4e^{-4tk^2-2k\tau}dk$, and the mean energy is $4.255/\sqrt{8t}$. This is the gapless control of the issue. On the finite lattice (5) is a sum of atoms at twice the lattice gluon energies, and the lowest sits at $x=4N\operatorname{arsinh}\sin(\pi/N)$, which is $11.97$, $12.29$, $12.41$ and $12.50$ for $N=8,12,16,24$ and tends to $4\pi$.

## 2. Lattices

The four lattices are one box at four lattice spacings. The scale is the interpolation of $r_0/a$ by Necco and Sommer, $\log(a/r_0)=-1.6804-1.7331(\beta-6)+0.7849(\beta-6)^2-0.4428(\beta-6)^3$, and fm are quoted with $r_0=0.5$ fm.

| $N$ | $\beta$ | $L/r_0$ | $a$ (fm) | replicas | measurements each | sweeps between | flow times $t/a^2$ |
|---:|---:|---:|---:|---:|---:|---:|:---|
| 8 | 5.7 | 2.722 | 0.170 | 64 | 1000 | 30 | 0.25, 0.5, 1 |
| 12 | 5.8905 | 2.730 | 0.114 | 32 | 400 | 20 | 0.5625, 1.125, 2.25 |
| 16 | 6.0519 | 2.730 | 0.085 | 16 | 300 | 20 | 1, 2, 4 |
| 24 | 6.323 | 2.731 | 0.057 | 8 | 100 | 20 | 2.25, 4.5, 9 |

The side is $L=1.37$ fm and the period in time is the same. The three flow times are $t/L^2=1/256$, $1/128$ and $1/64$ on every lattice, with radii $\sqrt{8t}=0.177L$, $0.25L$ and $0.354L$, that is $0.24$, $0.34$ and $0.48$ fm. They are labelled $f=1,2,3$ below and $f=0$ is the unflowed plaquette sum. A sweep is one heatbath pass and three overrelaxation passes over all links. Every replica starts from unit links and is thermalised by 500 to 800 sweeps. The flow is integrated by Lüscher's third-order scheme with step $1/16$ on $8^4$ and at most $1/8$ on the others. Errors are jackknife errors over replicas.

At this size the lightest glueball has $x$ near 11 in the continuum, the Boltzmann weight $e^{-x}$ of an excited state in the periodic trace is about $2\times10^{-5}$, and the electric flux sectors together carry a weight of order $10^{-3}$ by the string estimate of [the box-thermal note](box-thermal.md). The measure $\mu$ of (4) is therefore the spectral measure of $F$ in the vacuum of the box up to that order.

## 3. Checks of the program

`make gpu` runs the self-test `slice_flow.py --check`: unitarity of the matrix exponential to $10^{-15}$; the flowed energy of a small random field against its Fourier prediction, which fixes the normalisation of the flow time, since $t\to2t$ would change the result by 87 percent; monotone decrease of the slice action; gauge covariance to $10^{-13}$; bit-identical flowed slices when all other links are replaced; third-order convergence in the step; and agreement of the flow and of both energy densities with an independent NumPy implementation to $10^{-15}$. The step error of the energy at step $1/8$ is $6\times10^{-4}$ relative.

**Weak coupling.** Two runs at $\beta=60$ test (5), which has no free parameter. On $16^4$ the correlation $\rho(\tau)$ agrees with $\rho_{\rm LO}(\tau)$ at every flow time, for instance $0.264(7)$ against $0.257$ and $0.082(10)$ against $0.078$ at $t=1$, $\tau=1,2$. The unflowed energy is $1.0106(1)$ times its lowest order, where the known one-loop term gives $1.0102$. The flowed energy and susceptibility exceed lowest order by up to 8 and 21 percent, and the ratio $\chi/\langle e\rangle^2$ agrees with (5) within 6 percent. On $8^4$ at this coupling the zero-momentum modes of the torus escape the flow and dominate at $t=1$. The same distortion of small lattices at weak coupling appears in [the line-lifetime note](line-lifetime.md#5-results-at-weak-coupling). The production lattices are at $\beta\le6.33$, where the Polyakov loops are disordered and this weak-coupling effect is absent.

**Plaquette.** Athenodorou and Teper tabulate the plaquette at eight couplings on larger lattices. A cubic through their four nearest points gives $0.54915$, $0.58060$, $0.59924$ and $0.62435$ at the couplings of §2. The runs here give $0.54917(1)$, $0.58062(1)$, $0.59924(1)$ and $0.62436(1)$ for the mean of the spatial and temporal plaquettes, above the interpolation by $2.3(1.0)$, $1.5(9)$, $0.3(6)$ and $1.2(6)$ in units of $10^{-5}$. The published lattices are larger than this box, and $\beta=5.7$ lies at the edge of their range.

## 4. Results

### 4.1 The equal-time variance

| $f$ | $N$ | $E_2^P$ | $E_2^C$ | $X^P$ | $X^C$ | $R_\chi^P$ | $R_\chi^C$ | $R_\chi^{\rm LO}$ |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | 8 | 0.11731(1) | 0.04226(0) | 0.13653(26) | 0.01569(3) | 9.921(19) | 8.786(17) | 2.065 |
| 1 | 12 | 0.12638(3) | 0.07817(2) | 0.11916(52) | 0.04649(20) | 7.461(32) | 7.609(32) | 2.377 |
| 1 | 16 | 0.11968(2) | 0.09458(1) | 0.09001(55) | 0.05913(37) | 6.285(38) | 6.611(41) | 2.884 |
| 1 | 24 | 0.11776(8) | 0.10706(8) | 0.07892(88) | 0.06713(77) | 5.692(63) | 5.858(66) | 3.164 |
| 2 | 8 | 0.17159(3) | 0.09660(2) | 0.30212(63) | 0.08063(17) | 10.261(20) | 8.640(18) | 2.280 |
| 2 | 12 | 0.15833(6) | 0.12850(5) | 0.18587(82) | 0.12144(52) | 7.415(32) | 7.355(31) | 2.995 |
| 2 | 16 | 0.15747(4) | 0.14121(4) | 0.15784(88) | 0.12880(73) | 6.366(35) | 6.460(36) | 3.196 |
| 2 | 24 | 0.15750(27) | 0.15028(26) | 0.14423(203) | 0.13258(187) | 5.814(78) | 5.871(79) | 3.306 |
| 3 | 8 | 0.23876(7) | 0.18332(5) | 0.50433(121) | 0.25973(64) | 8.847(20) | 7.729(19) | 2.754 |
| 3 | 12 | 0.22909(15) | 0.20720(14) | 0.35253(151) | 0.28487(122) | 6.717(28) | 6.636(27) | 3.022 |
| 3 | 16 | 0.22986(12) | 0.21759(12) | 0.32030(241) | 0.28670(216) | 6.062(43) | 6.055(43) | 3.087 |
| 3 | 24 | 0.22900(76) | 0.22357(74) | 0.29949(526) | 0.28574(503) | 5.711(101) | 5.717(101) | 3.127 |

The plaquette and clover forms differ by lattice artifacts and approach each other as $N$ grows. At the largest radius $X^P-X^C$ falls from $0.245$ to $0.068$, $0.034$ and $0.014$. A fit $X=X_0+X_1/N^2$ to the three lattices with $N\ge12$ gives $X_0=0.280(5)$ for the plaquette form and $0.288(4)$ for the clover form, each with $\chi^2$ near $0.1$ for one degree of freedom. A joint fit with a common intercept gives
$$
   t^{5/2}\chi_t=0.284(3)\qquad\text{at}\quad\sqrt{8t}=0.354L ,                                         \tag{6}
$$
with $\chi^2=1.9$ for three degrees of freedom, and the two finest lattices alone give $0.283(10)$ and $0.285(9)$. In box units (6) is $\chi_t=9.3(1)\times10^3/L^5$. The same fits give $E_2=0.2307(2)$ with $\chi^2=6.7$ for three degrees of freedom, against $0.228(1)$ from the two finest lattices, and $R_\chi=5.31(6)$, which is $1.7$ times the lowest-order value $3.15$ of this box.

At the two smaller radii the flow radius on $12^4$ is two to three lattice spacings and the plaquette form leaves the $N^{-2}$ law, with $\chi^2=6$ and $52$. The clover form follows it, with $X_0=0.138(2)$ at $f=2$ and $0.075(1)$ at $f=1$. The two finest lattices give $0.133(4)$ and $0.136(3)$ at $f=2$ and $0.070(2)$ and $0.074(1)$ at $f=1$ for the two forms.

The unflowed sum behaves in the opposite way. In box units $N^5\chi$ of the plaquette sum is $3.0\times10^5$, $1.8\times10^6$, $6.7\times10^6$ and $4.5\times10^7$ on the four lattices. It grows by a factor 22 from $N=8$ to $16$ and by 25 from $N=12$ to $24$, where a pure $a^{-5}$ law would give a factor 32 for each halving of the lattice spacing. The same quantity for $f=3$ is $1.65$, $1.16$, $1.05$ and $0.98(2)$ in units of $10^4$ for the plaquette form and $0.85$, $0.93$, $0.94$ and $0.94(2)$ for the clover form.

### 4.2 The correlation at fixed separation

Correlation $\rho$ of the plaquette form at separations $L/8$ to $L/2$. On $12^4$ only $L/4$ and $L/2$ are lattice points.

| $f$ | $N$ | $\tau=L/8$ | $\tau=L/4$ | $\tau=3L/8$ | $\tau=L/2$ |
|---:|---:|---:|---:|---:|---:|
| 0 | 8 | 0.1876(15) | 0.0596(16) | 0.0254(15) | 0.0131(17) |
| 0 | 12 | – | 0.0102(23) | – | 0.0008(33) |
| 0 | 16 | 0.0101(39) | 0.0036(30) | -0.0017(44) | -0.0058(55) |
| 0 | 24 | 0.0071(78) | -0.0090(65) | 0.0006(84) | -0.0103(101) |
| 1 | 8 | 0.3044(14) | 0.1082(16) | 0.0463(16) | 0.0281(17) |
| 1 | 12 | – | 0.0444(32) | – | 0.0087(41) |
| 1 | 16 | 0.1333(34) | 0.0251(42) | 0.0064(48) | 0.0004(34) |
| 1 | 24 | 0.1024(111) | 0.0143(95) | 0.0077(108) | -0.0000(145) |
| 2 | 8 | 0.3303(14) | 0.1228(16) | 0.0531(17) | 0.0338(19) |
| 2 | 12 | – | 0.0660(30) | – | 0.0127(36) |
| 2 | 16 | 0.1973(41) | 0.0496(48) | 0.0110(52) | 0.0014(42) |
| 2 | 24 | 0.1709(135) | 0.0224(117) | 0.0048(126) | 0.0039(144) |
| 3 | 8 | 0.3198(14) | 0.1219(17) | 0.0535(18) | 0.0346(23) |
| 3 | 12 | – | 0.0782(29) | – | 0.0149(36) |
| 3 | 16 | 0.2338(42) | 0.0613(61) | 0.0128(64) | 0.0008(51) |
| 3 | 24 | 0.2219(125) | 0.0384(92) | 0.0031(113) | 0.0082(119) |

At the largest radius the correlation is $0.234(4)$ and $0.222(13)$ at $L/8$ on the two finest lattices, and $0.061(6)$ and $0.038(9)$ at $L/4$. Lowest order on $24^4$ gives $0.184$, $0.038$, $0.010$ and $0.006$ at the four separations. The unflowed correlation at these separations is zero within errors from $N=16$ on. At one lattice spacing it is $0.19$, $0.11$, $0.083$ and $0.081$ on the four lattices, a number that belongs to the cutoff.

### 4.3 The least weight in a band

$W$ is the least band weight allowed by (4) and all measured separations at two standard errors, with the value at three standard errors in brackets. The bands are $[4,64]$, $[4,32]$ and $[4,16]$ in units of $1/L$, that is $0.58$ GeV to $9.2$, $4.6$ and $2.3$ GeV. The column LO is the exact weight of the lowest-order measure (5) in the same band on the same lattice.

| $f$ | $N$ | $W$ in $[4,64]$ | LO | $W$ in $[4,32]$ | LO | $W$ in $[4,16]$ | LO |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 0 | 8 | 0.55 [0.52] | 1.00 | 0.49 [0.47] | 0.35 | 0.23 [0.15] | 0.00 |
| 0 | 12 | 0.36 [0.32] | 1.00 | 0.11 [0.08] | 0.02 | 0.00 [0.00] | 0.00 |
| 0 | 16 | 0.22 [0.15] | 0.35 | 0.00 [0.00] | 0.00 | 0.00 [0.00] | 0.00 |
| 0 | 24 | 0.00 [0.00] | 0.02 | 0.00 [0.00] | 0.00 | 0.00 [0.00] | 0.00 |
| 1 | 8 | 0.82 [0.79] | 1.00 | 0.80 [0.78] | 0.96 | 0.63 [0.60] | 0.10 |
| 1 | 12 | 0.72 [0.69] | 1.00 | 0.60 [0.56] | 0.89 | 0.06 [0.00] | 0.12 |
| 1 | 16 | 0.68 [0.64] | 1.00 | 0.48 [0.44] | 0.88 | 0.01 [0.00] | 0.12 |
| 1 | 24 | 0.71 [0.65] | 1.00 | 0.44 [0.36] | 0.89 | 0.00 [0.00] | 0.12 |
| 2 | 8 | 0.85 [0.83] | 1.00 | 0.84 [0.82] | 1.00 | 0.72 [0.69] | 0.34 |
| 2 | 12 | 0.79 [0.76] | 1.00 | 0.72 [0.69] | 1.00 | 0.27 [0.23] | 0.36 |
| 2 | 16 | 0.79 [0.76] | 1.00 | 0.68 [0.64] | 1.00 | 0.23 [0.15] | 0.36 |
| 2 | 24 | 0.88 [0.82] | 1.00 | 0.77 [0.69] | 1.00 | 0.00 [0.00] | 0.36 |
| 3 | 8 | 0.80 [0.77] | 1.00 | 0.78 [0.76] | 1.00 | 0.64 [0.61] | 0.72 |
| 3 | 12 | 0.84 [0.81] | 1.00 | 0.79 [0.76] | 1.00 | 0.48 [0.43] | 0.73 |
| 3 | 16 | 0.88 [0.84] | 1.00 | 0.83 [0.77] | 1.00 | 0.47 [0.37] | 0.73 |
| 3 | 24 | 0.94 [0.89] | 1.00 | 0.90 [0.81] | 1.00 | 0.49 [0.30] | 0.73 |

At the largest radius at least $0.78$, $0.79$, $0.83$ and $0.90$ of the variance lies in $[4,32]/L$, between $0.58$ and $4.6$ GeV, and at three standard errors $0.76$, $0.76$, $0.77$ and $0.81$. The band is fixed in physical units and the bound holds at every lattice spacing. For the unflowed sum the bound falls to $0.49$, $0.11$, $0$ and $0$.

**A bound from the other side.** The kernel $\kappa_\tau(\omega)$ decreases in $\omega$, so every measure in (4) obeys $\mu([0,x_1/L])\le\rho(\tau)/\kappa_\tau(x_1/L)$ at each separation. At two standard errors the unflowed sum has at most $0.11$ of its variance below $16/L=2.3$ GeV on $24^4$ and at most $0.36$ below $4.6$ GeV, and on $16^4$ at most $0.13$ and $0.66$. This is the loss of bounded energy-difference weight that [the sharp-slice estimate][sharp] derives, seen as a function of the lattice spacing. For the flowed source the same inequality limits the weight at zero energy difference to $0.022$, $0.011$ and $0.018$ on the three finer lattices and the weight below $4/L=0.58$ GeV to $0.083$, $0.042$ and $0.064$.

**Narrow band and smaller radii.** The band $[4,16]/L$, up to $2.3$ GeV, holds at least $0.64$, $0.48$, $0.47$ and $0.49$ of the variance at the largest radius. A smaller radius moves the variance to higher energy: the lowest-order mean is $4.26/\sqrt{8t}$, that is $x=12$, $17$ and $24$ for the three radii, and at $f=1$ the weight certified in $[4,32]/L$ falls from $0.80$ on $8^4$ to $0.48$ and $0.44$ on the two finest lattices.

**Lowest order.** The column LO shows that the free measure (5) sits in the same band. In a box of $1.37$ fm the lowest two-gluon level is $4\pi/L=1.8$ GeV, so a free field in this box keeps its weight at positive energies for a kinematic reason. The band weight in one box therefore tests stability under the cutoff, the property the issue asks of the source. A test of the gap needs the dependence on the box (§6).

### 4.4 One level

A single level $\rho(\tau)=A\kappa_\tau(x/L)$ is fitted from $\tau_{\min}$ to $L/2$ at the largest radius, with the same fit applied to the lowest-order correlation (5) on the same lattice with the same weights. The $\chi^2$ uses diagonal errors and is only indicative.

| $N$ | $f$ | $\tau_{\min}/a$ | $A$ | $x$ | $\chi^2$/dof | $A_{\rm LO}$ | $x_{\rm LO}$ |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 8 | 3 | 1 | 0.843(10) | 7.78(10) | 1.1/2 | 0.868 | 11.81 |
| 12 | 3 | 1 | 0.885(11) | 9.86(13) | 1.8/4 | 0.947 | 12.77 |
| 12 | 3 | 2 | 0.834(50) | 9.54(36) | 0.3/3 | 0.793 | 11.77 |
| 16 | 3 | 1 | 0.945(15) | 11.17(30) | 3.8/6 | 0.964 | 13.05 |
| 16 | 3 | 2 | 0.954(81) | 11.22(70) | 3.8/5 | 0.882 | 12.44 |
| 24 | 3 | 1 | 1.011(25) | 12.53(66) | 6.7/10 | 0.973 | 13.18 |
| 24 | 3 | 3 | 1.374(305) | 14.47(177) | 1.5/8 | 0.862 | 12.41 |

A single level describes the correlation from $\tau=a$ on every lattice. In the fixed physical window $\tau\ge L/8$ the level is $x=7.78(10)$, $9.54(36)$, $11.2(7)$ and $14.5(1.8)$ on the four lattices, and the same fit of the lowest-order correlation gives $11.81$, $11.77$, $12.44$ and $12.41$. On the three coarser lattices the fitted level lies below the lowest-order one by 40, 6 and $1.7$ standard errors. The $24^4$ run resolves no difference. The fits from $\tau=a$ have smaller errors and rise with $N$, since $a$ is a shrinking physical separation and the window admits more of the excited levels. The rows for $f=1,2$ are in the output of the table program. The level fitted from $\tau=a$ rises as the radius falls, to $11.7(3)$ and $13.7(3)$ on $16^4$.

**Published levels.** Athenodorou and Teper give the lightest $A_1^{++}$ glueball in infinite volume at eight couplings. Linear interpolation in $\beta$ between their neighbouring couplings gives $x_0=NaM=7.85$, $9.64$, $10.34$ and $10.50$ on the four lattices, and their continuum value $M/\sqrt\sigma=3.405(21)$ with $r_0\sqrt\sigma=1.160(6)$ gives $x_0=10.8$. The lowest excited level in the same sector is the smaller of their first excited $A_1^{++}$ glueball and a pair of flux tubes winding around the box, $x_1=15.0$, $16.3$, $18.0$ and $18.0$. With these two numbers as input, positivity brackets the weight $a_0$ of the lowest level at every separation: $a_0\le\rho(\tau)/\kappa_\tau(x_0)$, and $a_0\ge[\rho(\tau)-\kappa_\tau(x_1)]/[\kappa_\tau(x_0)-\kappa_\tau(x_1)]$ when no level lies between. The last column lowers $x_0$ by 3 percent, the size of the finite-volume shift they report in a box somewhat smaller than this one.

| $N$ | $f$ | $\tau/L$ | $\rho$ | upper | lower | lower, $0.97x_0$ |
|---:|---:|---:|---:|---:|---:|---:|
| 8 | 3 | 1/8 | 0.3198(14) | 0.851(4) | 0.748(6) | 0.712 |
| 8 | 3 | 1/4 | 0.1219(17) | 0.851(12) | 0.821(14) | 0.764 |
| 12 | 3 | 1/6 | 0.1702(17) | 0.847(9) | 0.772(13) | 0.719 |
| 12 | 3 | 1/4 | 0.0782(29) | 0.863(32) | 0.832(39) | 0.760 |
| 16 | 3 | 1/8 | 0.2338(42) | 0.851(15) | 0.759(25) | 0.713 |
| 16 | 3 | 3/16 | 0.1177(50) | 0.817(34) | 0.760(45) | 0.704 |
| 16 | 3 | 1/4 | 0.0613(61) | 0.808(81) | 0.776(94) | 0.708 |
| 24 | 3 | 1/8 | 0.2219(125) | 0.824(46) | 0.711(76) | 0.667 |
| 24 | 3 | 1/6 | 0.1311(123) | 0.754(71) | 0.655(99) | 0.609 |
| 24 | 3 | 5/24 | 0.0668(94) | 0.594(84) | 0.486(106) | 0.448 |
| 24 | 3 | 1/4 | 0.0384(92) | 0.528(126) | 0.443(148) | 0.403 |

Take the largest lower bound and the smallest upper bound over the listed separations, each moved by two standard errors. At the largest radius the weight of the lowest level then lies in $[0.79,0.86]$, $[0.75,0.86]$, $[0.71,0.88]$ and $[0.56,0.76]$ on the four lattices. The level fitted in the fixed window agrees with the published $x_0$ within $1.3$ standard errors on the three coarser lattices and lies $2.2$ standard errors above it on $24^4$.

On $24^4$ the upper bound falls from $0.82(5)$ at $L/8$ to $0.53(13)$ at $L/4$. The points of one lattice are strongly correlated, and the value at $L/4$ is $1.9$ standard errors below that of $16^4$. The three intervals for $N\ge12$ share only the range $0.75$ to $0.76$. Either the weight is near that value or the $24^4$ run fluctuated low at the larger separations, and a second independent run at $24^4$ will decide.

The weight of the lowest level grows with the flow radius. On $16^4$ the intervals are $[0.19,0.44]$, $[0.49,0.73]$ and $[0.71,0.88]$ for $f=1,2,3$.

### 4.5 The bracket of the issue and the first moment

**Bracket.** With $2s=u=L/8$ the bracket of the issue, $D_2=C_F(2s)-2C_F(2s+u)+C_F(2s+2u)$, is $0.130(2)$, $0.124(7)$ and $0.148(12)$ at the largest radius for $N=8,16,24$. The lattice $12^4$ has no point at $L/8$. The multiplier allows at most $0.150$ and lowest order gives $0.123$, $0.119$ and $0.118$. For the unflowed sum the bracket is $0.094(3)$, $0.001(9)$ and $0.026(18)$. By the second-difference bound of §1 the flowed values alone place at least $0.49$, $0.38$ and $0.48$ of the variance in $[2,64]/L$ at two standard errors. The linear programme of §4.3 uses all separations and is stronger.

**First moment.** At the largest radius $-N\log\rho(a)$ is $9.12(4)$, $11.31(6)$, $12.07(11)$ and $12.39(26)$. The mean energy of the source on $24^4$ is therefore at least $12.4(3)/L=1.79(4)$ GeV, or $4.38(9)/\sqrt{8t}$, where lowest order on the same lattice gives $4.88$ and the free continuum in infinite volume $4.255$. The mass bound of Proposition 3, $m\le\tfrac12K_t/\chi_t$, is this mean. At this radius it is at least $1.79(4)$ GeV, and the published level is $10.5/L=1.52$ GeV. For the unflowed sum the same lower bound on the mean is $13.4$, $26.0$, $39.9$ and $60(2)$ in units of $1/L$ and grows with the cutoff.

## 5. What this says for the issue

**Item 1, the flowed magnetic energy.** The issue asks for the equal-time variance and the separated reading in a common normalisation on the same Wilson rows. Both are measured here on the same configurations for the unit source $F$ of §1.

- *Equal time.* At $\sqrt{8t}=0.354L$ the variance converges to (6), with two discretisations of the energy on the two sides of the limit. A proof of the first clause of (F1) needs a lower bound that is uniform in the lattice spacing, and in this box the value to reproduce is $\chi_tL^5=9.3(1)\times10^3$. Lowest order has the right scaling and is short by the factor $1.7$ in $R_\chi$.
- *Separated reading.* The bracket on the right of the inequality of the issue stays between $0.12$ and $0.15$ at fixed physical $s$ and $u$, close to the largest value its multiplier allows. The left side, with a matched stress cylinder $P$ and its constant $M_A$, was not measured.
- *Sharp slice.* The unflowed sum on the same rows loses the bracket and the band weight as the lattice spacing falls, as the [sharp-slice estimate][sharp] says it must.

**Item 3, the selected vacuum.** The issue separates three conclusions, and the data speak to them differently.

- *Thermal differences at finite period.* The measure $\mu$ of (4) belongs to the periodic trace at period $1.37$ fm. Excited states enter that trace with weights of order $10^{-5}$ to $10^{-3}$ (§2), and the weight of $F$ at zero energy difference is at most $0.011$ to $0.022$ on the three finer lattices (§4.3). Up to these amounts the band weight is the weight of transitions out of the vacuum of the box.
- *A surviving excited vector.* With the published levels as input, between $0.71$ and $0.88$ of the variance of $F$ on $12^4$ and $16^4$ belongs to one level, the scalar glueball of the box. Applied to the vacuum of the box, $F$ is then mostly one excited vector with energy near $10/L$. The $24^4$ run is compatible with the same weight at two standard errors and has too few measurements to confirm it.
- *A common spectral floor.* Nothing here bears on it. All lattices have one side and one period, and a level at a fixed energy and a level proportional to $1/L$ give the same tables.

**What a proof has to reproduce.** Three numbers at $t=L^2/64$ in a box of side $2.73r_0$: the variance $\chi_tL^5=9.3(1)\times10^3$, the bracket $D_2$ between $0.12$ and $0.15$, and a band weight of at least $0.76$ in $[4,32]/L$. The last two follow from positivity once $\rho$ is controlled at a few separations of order $L/8$. The analytic target is therefore a lower bound on $\rho(\tau)$ at fixed physical $\tau$, uniform in the lattice spacing, together with an upper bound on $\rho(L/2)$ that excludes weight at zero energy difference.

## 6. Limits

**Nothing is proved.** Every number is a Monte Carlo estimate on a finite lattice. A cutoff-independent lower bound on $\chi_t$ and on the bracket is the open mathematical step, and the tables give the values such a bound has to reproduce.

**One box.** All lattices have $L=1.37$ fm. A level at a fixed physical energy and a level that scales with $1/L$ look the same here, and in a box of this size the lowest free two-gluon level, $4\pi/L=1.8$ GeV, is close to the glueball. The same runs at two larger sides and one lattice spacing would separate them.

**The coarsest lattice.** At $a=0.17$ fm the published level is $x_0=7.85$ against $10.8$ in the continuum. The approach to the continuum is visible only from $N=12$ on, and the extrapolations of §4.1 rest on three lattices and one degree of freedom for each form.

**Statistics at $24^4$.** The $24^4$ run has 8 replicas of 100 measurements. Its equal-time numbers have errors of 2 percent and its correlation at $\tau\ge L/4$ is known to 25 percent or worse. The flowed energy of the first tenth of the run exceeds the rest by $0.7(4)$ percent at $f=3$ and $0.5(2)$ percent at $f=2$, that is $1.7$ and $2.0$ standard errors, so thermalisation is at the edge of what this run can test. A second independent run with a longer thermalisation is in progress, and the stored results and tables will be updated with it.

**Coverage of $W$.** $W$ at $z$ standard errors is a bound for every measure whose correlation lies in all the error boxes at once. For Gaussian errors and up to twelve separations that event has probability at least $0.97$ at $z=3$ and at least $0.45$ at $z=2$. With eight replicas the error itself is known to about 25 percent.

**External input.** The bracket for $a_0$ uses published infinite-volume levels and assumes that this box has no level between $x_0$ and $x_1$. The band weights of §4.3 use no such input.

**Not measured.** The numerator $K_t$ of (F1) as a derivative with respect to the unflowed links, the mixed reading with a matched stress cylinder and its constant $M_A$, sources with nonzero momentum or other quantum numbers, and the dependence on the box.

**Systematics.** The flow step changes the flowed energy by at most $6\times10^{-4}$ relative. The scale uses the Necco–Sommer interpolation inside its fitted range, and the four boxes agree in $L/r_0$ within $0.4$ percent. All replicas start from unit links. At the finest spacing the topological charge moves slowly under local updates and its effect on these correlations was not estimated.

## Reproduction

```
make gpu PYTHON=.venv-gpu/bin/python        # self-test of the flow program on the GPU
python controls/slice_flow_table.py         # all tables, certificates and assertions; part of make wilson
python controls/slice_flow.py --side 16 --beta 6.0519 --replicas 16 --therm 600 --measurements 300 \
       --gap 20 --nor 3 --seed 5016 --flow-times 1,2,4 --eps-max 0.125 --blocks 10 --out flow_N16_b6.0519.json
```

The other production runs use the parameters of §2 with seeds 5008, 5012 and 5024, and every stored file records its own parameters. On an RTX 3060 the four runs took 82, 57, 82 and 113 minutes. The table program needs NumPy, and SciPy for the linear programmes and the fits. It checks the weak-coupling calibration, every dual certificate, the fit and bound identities on synthetic data, and six properties of the production family that are printed at the end of its output: the band weight of the flowed and of the unflowed source, the extrapolation (6), the growth of the unflowed variance, the level intervals and the plaquettes.

[i18]: https://github.com/arivero/navstokgap/issues/18
[f1]: https://github.com/arivero/navstokgap/blob/23bb2c7/notes/finiteness-half-flowed-susceptibility.md#spatial-flow-and-the-continuum-hypothesis
[maxwell]: https://github.com/arivero/navstokgap/blob/23bb2c7/notes/finiteness-half-flowed-susceptibility.md#free-maxwell-susceptibility-and-derivative-calculation
[sharp]: https://github.com/arivero/navstokgap/blob/23bb2c7/notes/dobrushin-uniqueness-wilson.md#spectral-weight-of-a-sharp-slice-after-cutoff-removal
[ss]: https://arxiv.org/abs/2211.15176
[at]: https://arxiv.org/abs/2007.06422
