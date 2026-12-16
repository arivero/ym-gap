# A spatially flowed one-slice source at four lattice spacings

**Numerical experiment · Fable 5.2 xmax · 14 December 2026**

[Issue 18 of navstokgap][i18] asks for a function of the spatial links on one time slice that keeps a nonzero fraction of its variance at strictly positive energy differences when the cutoff is removed at fixed period. Its first item proposes the magnetic energy after spatial gradient flow at a fixed physical flow time. This note measures that source in pure $SU(3)$ Wilson theory in one periodic box of side and period $1.37$ fm at four lattice spacings from $0.17$ to $0.057$ fm, and at the coarsest spacing in two larger boxes of $2.05$ and $2.73$ fm and at five flow radii from $0.24$ to $0.96$ fm. **At a fixed physical flow radius the source keeps most of its variance in a fixed band of positive energies at every lattice spacing, and the unflowed plaquette sum loses it.** These are measurements with statistical errors on finite lattices. They support the construction and prove no bound.

- **Equal-time variance.** At flow radius $\sqrt{8t}=0.354L=0.48$ fm the dimensionless variance $t^{5/2}\chi$ extrapolates to $0.282(3)$ from the three finer lattices, with the plaquette and clover forms of the energy on the two sides of the limit. This is the first clause of hypothesis (F1) in one box. The unflowed variance grows by a factor 149 in box units while the lattice spacing falls by a factor 3.
- **Band weight.** By positivity of the transfer matrix alone, at least $0.78$, $0.79$, $0.83$ and $0.89$ of the variance of the flowed source lies between $0.58$ and $4.6$ GeV on the four lattices, at two standard errors on every measured separation, and $0.76$ to $0.82$ at three. For the unflowed sum the same bound is $0.49$, $0.11$, $0$ and $0$, and at the finest spacing at most $0.07$ of its variance lies below $2.3$ GeV.
- **One level.** On the three coarser lattices a single level fitted at separations from $L/8$ sits at the published scalar glueball, and with the published levels as input that level carries between $0.71$ and $0.88$ of the variance. The finest lattice has 1600 measurements in two independent runs. It gives the interval $0.61$ to $0.79$, which meets those of the two lattices next to it between $0.75$ and $0.79$, and a fitted level $2.2$ standard errors above the published one.
- **Box size.** At the coarsest spacing the side was doubled. The variance per unit volume is the same in boxes of $1.37$, $2.05$ and $2.73$ fm within half a percent, the correlation at one lattice step within one percent, and the fitted level stays at $aM=0.97(1)$, $1.02(2)$ and $0.94(3)$, where the published infinite-volume glueball has $0.98$. A level proportional to $1/L$ would have fallen to $0.49$.
- **Free field.** The lowest-order source also has its weight in the band, in every box, because a free source carries its energy at the flow scale $4.26/\sqrt{8t}$. The measured source differs from it by the variance ratio, $R_\chi=5.29(5)$ against $3.15$, and by a level that stays in place when the radius and the box change: between radii of $0.24$ and $0.96$ fm the lowest-order level falls from $1.91/a$ to $0.81/a$ and the measured one stays between $0.94/a$ and $1.02/a$.
- **Flow radius.** A free source cools without limit as it is flowed. The measured source is best matched to the level at radii of $0.3$ to $0.5$ fm, as blocked and smeared operators are at an intermediate smearing. At $0.96$ fm the weight of the level has fallen from $0.86$ to $0.43(3)$, at most $0.43$ of the variance lies below $1.16$ GeV, where lowest order has $0.73$, and the lower bound on the mean energy has risen from its minimum $1.11/a$ to $1.87/a$.
- **Mean energy.** The mean energy of the source is at least $12.4(2)/L=1.79(3)$ GeV at the finest spacing. The mass bound of Proposition 3 of the navstokgap note is that mean, so at this radius it stays above the scalar level by a sixth or more.

The simulation and table programs were written by Opus 5.5 subagents to specifications by the author, who chose the tests and did the analysis. [Simulation](../controls/slice_flow.py) · [stored results](../controls/data/slice_flow) · [tables and bounds](../controls/slice_flow_table.py)

**Related work.** The bibliographic search was done by an Opus 5.5 subagent, which read the passages named in brackets. I checked those of the first, third, fifth and last entry against the texts.

- [Sakai and Sasaki][ss] introduced the spatial gradient flow as a smearing for glueball operators [§II B, §IV, §V A]. Their flowed $A_1^{++}$ plaquette operator is the source of this note. On $32^4$ at $\beta=6.4$, a box of $1.6$ fm, its effective-mass plateau is the same at three flow times once the flow is long enough (their Fig. 5), and they take the continuum limit of three glueball masses with a variational basis of flow times. They report masses. They quote the radius of the spatial flow as $\sqrt{6t}$. In that convention the radii here are $0.21$, $0.29$ and $0.42$ fm and theirs $0.34$, $0.44$ and $0.49$ fm.
- [Chowdhury, Harindranath and Maiti][chm] extract the scalar glueball from the slice-averaged action density after the four-dimensional flow, with a plateau common to four flow times [full read], and [in a second paper][chm2] its vacuum matrix element, within an optimum window of flow time [§2 to §4].
- [García Vera and Sommer][gvs] define $H_E$, the one-slice susceptibility of the action density after the four-dimensional flow divided by $t_0^{3/2}\langle E\rangle^2$. This is $R_\chi$ of (3) for their flow and operator. They extrapolate it to the continuum for $SU(3)$ to $SU(8)$ at $t=t_0$, where $\sqrt{8t_0}\approx L/3.3$, with open boundaries in time [§2.3, §4, §5.2, Table 3]. The continuum fit of their Table 3 evaluates to about 11 for $SU(3)$, and $R_\chi=5.29(5)$ here belongs to the magnetic energy under the spatial flow.
- Bounds on the weight of a positive spectral measure in an energy window, with dual certificates, are posed by [Mutzel and Tilloy][mt] [§II, §IV], and for general linear functionals of the measure by [Lawrence][dual] [§III]. The linear programme of §1 is an instance with the periodic kernel (4), and the bound from the other side in §4.3 is Markov's inequality.
- [Lucini, Teper and Wenger][ltw] tabulate $-\log[C(a)/C(0)]$ of the scalar plaquette operator against the number of blocking and smearing steps on $12^4$ at $\beta=5.9$. It has a minimum, and they write that with too many smearing steps the overlap gets worse [§4.2.1, Table 2]. The maximum of the weight in the flow radius in §4.6 is this effect for the spatial flow.
- The published levels and plaquettes of §3 and §4.4 are from [Athenodorou and Teper][at] [Tables 1, 3 and 7].

Hypothesis (F1), the mass bound that follows from it and the Maxwell control are in [the navstokgap note on the flowed susceptibility][f1]. The search found none of the following: the spatial-flow values $t^{5/2}\chi$ and $R_\chi$, the lowest-order value of §1, the free measure proportional to $\omega^4e^{-t\omega^2}$, the weight of the level and its dependence on the radius of the spatial flow, the scan in the box, and the band weights of this source.

## 1. The source and its normalisation

Work on a periodic $N^4$ lattice with the Wilson action at coupling $\beta=6/g_0^2$, and let $U$ be the spatial links of one time slice. The spatial flow is Lüscher's flow equation restricted to that slice,

$$
   \partial_tV_t(x,i)=-g_0^2\big(\partial_{x,i}S_3(V_t)\big)V_t(x,i),\qquad V_0=U ,                 \tag{1}
$$

with $S_3$ the Wilson action of the three-dimensional slice. The flowed links at time $x_0$ are a function of the unflowed spatial links at the same $x_0$ and of nothing else. In lattice units a mode of momentum $k$ is damped by $e^{-t\hat k^2}$ and the smoothing radius is quoted as $\sqrt{8t}$, the convention of the four-dimensional flow. The root-mean-square spread of the three-dimensional kernel is $\sqrt{6t}$. Two discretisations of the magnetic energy density $\tfrac14G^a_{ij}G^a_{ij}$ are measured on the flowed links,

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

*Second difference.* With $2s=u=L/8$ the bracket of the issue is $D_2=\rho(L/8)-2\rho(L/4)+\rho(3L/8)\le\int m\ d\mu$ with the multiplier $m(k)=(1-e^{-uk})^2\big(e^{-2sk}+e^{-(L-2s-2u)k}\big)$. Its supremum is $0.0521$ below $kL=2$, $0.1066$ below $kL=4$, $0.0003$ above $kL=64$ and $0.1501$ overall. Hence $\mu([k_0,k_1])\ge(D_2-m_{\rm low}-m_{\rm high})/m_{\rm in}$ with the three suprema of $m$ below, above and inside the band.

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
| 24 | 6.323 | 2.731 | 0.057 | 16 | 100 | 20 | 2.25, 4.5, 9 |

The side is $L=1.37$ fm and the period in time is the same. The three flow times are $t/L^2=1/256$, $1/128$ and $1/64$ on every lattice, with radii $\sqrt{8t}=0.177L$, $0.25L$ and $0.354L$, that is $0.24$, $0.34$ and $0.48$ fm. They are labelled $f=1,2,3$ below and $f=0$ is the unflowed plaquette sum. A sweep is one heatbath pass and three overrelaxation passes over all links. Every replica starts from unit links and is thermalised by 500 to 1200 sweeps. The $24^4$ row is two independent runs of 8 replicas, thermalised by 800 and 1200 sweeps, and the tables use their union. The flow is integrated by Lüscher's third-order scheme with step $1/16$ on $8^4$ and at most $1/8$ on the others. Errors are jackknife errors over replicas.

**Larger boxes.** Two runs at $\beta=5.7$ on $12^4$ and $16^4$, with 32 and 16 replicas, 400 measurements each 20 sweeps apart, 500 thermalisation sweeps, and the flow times and step of the $8^4$ run. Their sides are $2.05$ and $2.73$ fm. A third run on $16^4$ at the same coupling has the flow times $t/a^2=1$, $2$ and $4$, radii $0.48$, $0.68$ and $0.96$ fm, with 16 replicas, 400 measurements 10 sweeps apart and step $1/8$. These runs enter §4.6 only.

At this size the lightest glueball has $x$ near 11 in the continuum, the Boltzmann weight $e^{-x}$ of an excited state in the periodic trace is about $2\times10^{-5}$, and the electric flux sectors together carry a weight of order $10^{-3}$ by the string estimate of [the box-thermal note](box-thermal.md). The measure $\mu$ of (4) is therefore the spectral measure of $F$ in the vacuum of the box up to that order.

## 3. Checks of the program

`make gpu` runs the self-test `slice_flow.py --check`: unitarity of the matrix exponential to $10^{-15}$; the flowed energy of a small random field against its Fourier prediction, which fixes the normalisation of the flow time, since $t\to2t$ would change the result by 87 percent; monotone decrease of the slice action; gauge covariance to $10^{-13}$; bit-identical flowed slices when all other links are replaced; third-order convergence in the step; and agreement of the flow and of both energy densities with an independent NumPy implementation to $10^{-15}$. The step error of the energy at step $1/8$ is $6\times10^{-4}$ relative.

**Weak coupling.** Two runs at $\beta=60$ test (5), which has no free parameter. On $16^4$ the correlation $\rho(\tau)$ agrees with $\rho_{\rm LO}(\tau)$ at every flow time, for instance $0.264(7)$ against $0.257$ and $0.082(10)$ against $0.078$ at $t=1$, $\tau=1,2$. The unflowed energy is $1.0106(1)$ times its lowest order, where the known one-loop term gives $1.0102$. The flowed energy and susceptibility exceed lowest order by up to 8 and 21 percent, and the ratio $\chi/\langle e\rangle^2$ agrees with (5) within 6 percent. On $8^4$ at this coupling the zero-momentum modes of the torus escape the flow and dominate at $t=1$. The same distortion of small lattices at weak coupling appears in [the line-lifetime note](line-lifetime.md#5-results-at-weak-coupling). The production lattices are at $\beta\le6.33$, where the Polyakov loops are disordered and this weak-coupling effect is absent.

**Plaquette.** Athenodorou and Teper tabulate the plaquette at eight couplings on larger lattices. A cubic through their four nearest points gives $0.54915$, $0.58060$, $0.59924$ and $0.62435$ at the couplings of §2. The runs here give $0.54917(1)$, $0.58062(1)$, $0.59924(1)$ and $0.62435(1)$ for the mean of the spatial and temporal plaquettes, above the interpolation by $2.3(1.0)$, $1.5(9)$, $0.3(6)$ and $0.3(5)$ in units of $10^{-5}$. The published lattices are larger than this box, and $\beta=5.7$ lies at the edge of their range.

## 4. Results

### 4.1 The equal-time variance

| $f$ | $N$ | $E_2^P$ | $E_2^C$ | $X^P$ | $X^C$ | $R_\chi^P$ | $R_\chi^C$ | $R_\chi^{\rm LO}$ |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | 8 | 0.11731(1) | 0.04226(0) | 0.13653(26) | 0.01569(3) | 9.921(19) | 8.786(17) | 2.065 |
| 1 | 12 | 0.12638(3) | 0.07817(2) | 0.11916(52) | 0.04649(20) | 7.461(32) | 7.609(32) | 2.377 |
| 1 | 16 | 0.11968(2) | 0.09458(1) | 0.09001(55) | 0.05913(37) | 6.285(38) | 6.611(41) | 2.884 |
| 1 | 24 | 0.11777(4) | 0.10707(4) | 0.07904(55) | 0.06726(48) | 5.699(39) | 5.867(41) | 3.164 |
| 2 | 8 | 0.17159(3) | 0.09660(2) | 0.30212(63) | 0.08063(17) | 10.261(20) | 8.640(18) | 2.280 |
| 2 | 12 | 0.15833(6) | 0.12850(5) | 0.18587(82) | 0.12144(52) | 7.415(32) | 7.355(31) | 2.995 |
| 2 | 16 | 0.15747(4) | 0.14121(4) | 0.15784(88) | 0.12880(73) | 6.366(35) | 6.460(36) | 3.196 |
| 2 | 24 | 0.15750(15) | 0.15028(15) | 0.14401(122) | 0.13237(113) | 5.806(49) | 5.862(50) | 3.306 |
| 3 | 8 | 0.23876(7) | 0.18332(5) | 0.50433(121) | 0.25973(64) | 8.847(20) | 7.729(19) | 2.754 |
| 3 | 12 | 0.22909(15) | 0.20720(14) | 0.35253(151) | 0.28487(122) | 6.717(28) | 6.636(27) | 3.022 |
| 3 | 16 | 0.22986(12) | 0.21759(12) | 0.32030(241) | 0.28670(216) | 6.062(43) | 6.055(43) | 3.087 |
| 3 | 24 | 0.22897(44) | 0.22354(44) | 0.29641(367) | 0.28278(352) | 5.654(75) | 5.659(75) | 3.127 |

The plaquette and clover forms differ by lattice artifacts and approach each other as $N$ grows. At the largest radius $X^P-X^C$ falls from $0.245$ to $0.068$, $0.034$ and $0.014$. A fit $X=X_0+X_1/N^2$ to the three lattices with $N\ge12$ gives $X_0=0.278(4)$ for the plaquette form and $0.285(4)$ for the clover form, with $\chi^2=0.02$ and $1.0$ for one degree of freedom. A joint fit with a common intercept gives

$$
   t^{5/2}\chi_t=0.282(3)\qquad\text{at}\quad\sqrt{8t}=0.354L ,                                         \tag{6}
$$

with $\chi^2=2.9$ for three degrees of freedom, and the two finest lattices alone give $0.277(7)$ and $0.280(7)$. In box units (6) is $\chi_t=9.2(1)\times10^3/L^5$. The same fit of the ratio gives $R_\chi=5.29(5)$ with $\chi^2=0.7$, which is $1.7$ times the lowest-order value $3.15$ of this box. For $E_2$ it gives $0.2305(2)$ with $\chi^2=17$: at this precision the three lattices depart from a pure $N^{-2}$ law, and the two finest give $0.2283(8)$.

At the two smaller radii the flow radius on $12^4$ is two to three lattice spacings and the plaquette form leaves the $N^{-2}$ law, with $\chi^2=9$ and $72$. The clover form follows it, with $X_0=0.137(1)$ at $f=2$ and $0.0746(5)$ at $f=1$. The two finest lattices give $0.133(2)$ and $0.135(2)$ at $f=2$ and $0.070(1)$ and $0.074(1)$ at $f=1$ for the two forms.

The unflowed sum behaves in the opposite way. In box units $N^5\chi$ of the plaquette sum is $3.0\times10^5$, $1.8\times10^6$, $6.7\times10^6$ and $4.5\times10^7$ on the four lattices. It grows by a factor 22 from $N=8$ to $16$ and by 25 from $N=12$ to $24$, where a pure $a^{-5}$ law would give a factor 32 for each halving of the lattice spacing. The same quantity for $f=3$ is $1.65$, $1.16$, $1.05$ and $0.97(1)$ in units of $10^4$ for the plaquette form and $0.85$, $0.93$, $0.94$ and $0.93(1)$ for the clover form.

### 4.2 The correlation at fixed separation

Correlation $\rho$ of the plaquette form at separations $L/8$ to $L/2$. On $12^4$ only $L/4$ and $L/2$ are lattice points.

| $f$ | $N$ | $\tau=L/8$ | $\tau=L/4$ | $\tau=3L/8$ | $\tau=L/2$ |
|---:|---:|---:|---:|---:|---:|
| 0 | 8 | 0.1876(15) | 0.0596(16) | 0.0254(15) | 0.0131(17) |
| 0 | 12 | – | 0.0102(23) | – | 0.0008(33) |
| 0 | 16 | 0.0101(39) | 0.0036(30) | -0.0017(44) | -0.0058(55) |
| 0 | 24 | 0.0051(43) | -0.0017(60) | 0.0024(61) | -0.0097(79) |
| 1 | 8 | 0.3044(14) | 0.1082(16) | 0.0463(16) | 0.0281(17) |
| 1 | 12 | – | 0.0444(32) | – | 0.0087(41) |
| 1 | 16 | 0.1333(34) | 0.0251(42) | 0.0064(48) | 0.0004(34) |
| 1 | 24 | 0.1016(63) | 0.0137(56) | 0.0090(65) | 0.0039(79) |
| 2 | 8 | 0.3303(14) | 0.1228(16) | 0.0531(17) | 0.0338(19) |
| 2 | 12 | – | 0.0660(30) | – | 0.0127(36) |
| 2 | 16 | 0.1973(41) | 0.0496(48) | 0.0110(52) | 0.0014(42) |
| 2 | 24 | 0.1702(80) | 0.0260(72) | 0.0079(84) | 0.0089(94) |
| 3 | 8 | 0.3198(14) | 0.1219(17) | 0.0535(18) | 0.0346(23) |
| 3 | 12 | – | 0.0782(29) | – | 0.0149(36) |
| 3 | 16 | 0.2338(42) | 0.0613(61) | 0.0128(64) | 0.0008(51) |
| 3 | 24 | 0.2220(83) | 0.0439(75) | 0.0075(89) | 0.0091(102) |

At the largest radius the correlation is $0.234(4)$ and $0.222(8)$ at $L/8$ on the two finest lattices, and $0.061(6)$ and $0.044(8)$ at $L/4$. Lowest order on $24^4$ gives $0.184$, $0.038$, $0.010$ and $0.006$ at the four separations. The unflowed correlation at these separations is at most $0.010(4)$ on $16^4$ and zero within errors on $24^4$. At one lattice spacing it is $0.19$, $0.11$, $0.083$ and $0.072$ on the four lattices, a number that belongs to the cutoff.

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
| 1 | 24 | 0.76 [0.71] | 1.00 | 0.46 [0.41] | 0.89 | 0.00 [0.00] | 0.12 |
| 2 | 8 | 0.85 [0.83] | 1.00 | 0.84 [0.82] | 1.00 | 0.72 [0.69] | 0.34 |
| 2 | 12 | 0.79 [0.76] | 1.00 | 0.72 [0.69] | 1.00 | 0.27 [0.23] | 0.36 |
| 2 | 16 | 0.79 [0.76] | 1.00 | 0.68 [0.64] | 1.00 | 0.23 [0.15] | 0.36 |
| 2 | 24 | 0.87 [0.83] | 1.00 | 0.76 [0.70] | 1.00 | 0.00 [0.00] | 0.36 |
| 3 | 8 | 0.80 [0.77] | 1.00 | 0.78 [0.76] | 1.00 | 0.64 [0.61] | 0.72 |
| 3 | 12 | 0.84 [0.81] | 1.00 | 0.79 [0.76] | 1.00 | 0.48 [0.43] | 0.73 |
| 3 | 16 | 0.88 [0.84] | 1.00 | 0.83 [0.77] | 1.00 | 0.47 [0.37] | 0.73 |
| 3 | 24 | 0.94 [0.89] | 1.00 | 0.89 [0.82] | 1.00 | 0.48 [0.32] | 0.73 |

At the largest radius at least $0.78$, $0.79$, $0.83$ and $0.89$ of the variance lies in $[4,32]/L$, between $0.58$ and $4.6$ GeV, and at three standard errors $0.76$, $0.76$, $0.77$ and $0.82$. The band is fixed in physical units and the bound holds at every lattice spacing. For the unflowed sum the bound falls to $0.49$, $0.11$, $0$ and $0$.

**A bound from the other side.** The kernel $\kappa_\tau(\omega)$ decreases in $\omega$, so every measure in (4) obeys $\mu([0,x_1/L])\le\rho(\tau)/\kappa_\tau(x_1/L)$ at each separation. At two standard errors the unflowed sum has at most $0.07$ of its variance below $16/L=2.3$ GeV on $24^4$ and at most $0.26$ below $4.6$ GeV, and on $16^4$ at most $0.13$ and $0.66$. This is the loss of bounded energy-difference weight that [the sharp-slice estimate][sharp] derives, seen as a function of the lattice spacing. For the flowed source the same inequality limits the weight at zero energy difference to $0.022$, $0.011$ and $0.023$ on the three finer lattices and the weight below $4/L=0.58$ GeV to $0.083$, $0.042$ and $0.078$.

**Narrow band and smaller radii.** The band $[4,16]/L$, up to $2.3$ GeV, holds at least $0.64$, $0.48$, $0.47$ and $0.48$ of the variance at the largest radius. A smaller radius moves the variance to higher energy: the lowest-order mean is $4.26/\sqrt{8t}$, that is $x=12$, $17$ and $24$ for the three radii, and at $f=1$ the weight certified in $[4,32]/L$ falls from $0.80$ on $8^4$ to $0.48$ and $0.46$ on the two finest lattices.

**Lowest order.** The column LO shows that the free measure (5) sits in the same band. In a box of $1.37$ fm the lowest two-gluon level is $4\pi/L=1.8$ GeV, so a free field in this box keeps its weight at positive energies for a kinematic reason. The band weight in one box therefore tests stability under the cutoff, the property the issue asks of the source. The dependence on the box and on the radius is in §4.6.

### 4.4 One level

A single level $\rho(\tau)=A\kappa_\tau(x/L)$ is fitted from $\tau_{\min}$ to $L/2$ at the largest radius, with the same fit applied to the lowest-order correlation (5) on the same lattice with the same weights. The $\chi^2$ uses diagonal errors and is only indicative.

| $N$ | $f$ | $\tau_{\min}/a$ | $A$ | $x$ | $\chi^2$/dof | $A_{\rm LO}$ | $x_{\rm LO}$ |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 8 | 3 | 1 | 0.843(10) | 7.78(10) | 1.1/2 | 0.868 | 11.81 |
| 12 | 3 | 1 | 0.885(11) | 9.86(13) | 1.8/4 | 0.947 | 12.77 |
| 12 | 3 | 2 | 0.834(50) | 9.54(36) | 0.3/3 | 0.793 | 11.77 |
| 16 | 3 | 1 | 0.945(15) | 11.17(30) | 3.8/6 | 0.964 | 13.05 |
| 16 | 3 | 2 | 0.954(81) | 11.22(70) | 3.8/5 | 0.882 | 12.44 |
| 24 | 3 | 1 | 0.995(19) | 12.22(49) | 4.6/10 | 0.974 | 13.22 |
| 24 | 3 | 3 | 1.188(190) | 13.36(132) | 1.3/8 | 0.871 | 12.48 |

A single level describes the correlation from $\tau=a$ on every lattice. In the fixed physical window $\tau\ge L/8$ the level is $x=7.78(10)$, $9.54(36)$, $11.2(7)$ and $13.4(1.3)$ on the four lattices, and the same fit of the lowest-order correlation gives $11.81$, $11.77$, $12.44$ and $12.48$. On the three coarser lattices the fitted level lies below the lowest-order one by 40, 6 and $1.7$ standard errors. On $24^4$ the two agree within $0.7$ standard errors in this window, and from $\tau=a$ the fitted level is $12.2(5)$ against $13.2$. The fits from $\tau=a$ have smaller errors and rise with $N$, since $a$ is a shrinking physical separation and the window admits more of the excited levels. The rows for $f=1,2$ are in the output of the table program. The level fitted from $\tau=a$ rises as the radius falls, to $11.7(3)$ and $13.7(3)$ on $16^4$.

**Published levels.** Athenodorou and Teper give the lightest $A_1^{++}$ glueball in infinite volume at eight couplings. Linear interpolation in $\beta$ between their neighbouring couplings gives $x_0=NaM=7.85$, $9.64$, $10.34$ and $10.50$ on the four lattices, and their continuum value $M/\sqrt\sigma=3.405(21)$ with $r_0\sqrt\sigma=1.160(6)$ gives $x_0=10.8$. The lowest excited level in the same sector is the smaller of their first excited $A_1^{++}$ glueball and a pair of flux tubes winding around the box, $x_1=15.0$, $16.3$, $18.0$ and $18.0$. With these two numbers as input, positivity brackets the weight $a_0$ of the lowest level at every separation: $a_0\le\rho(\tau)/\kappa_\tau(x_0)$, and $a_0\ge[\rho(\tau)-\kappa_\tau(x_1)]/[\kappa_\tau(x_0)-\kappa_\tau(x_1)]$ when no level lies between. The last column lowers $x_0$ by 3 percent. At $\beta=6.235$ they find the level $3.9(1.2)$ percent lower in a box of $1.16$ fm than in boxes of $1.67$ and $2.19$ fm, which agree with each other.

| $N$ | $f$ | $\tau/L$ | $\rho$ | upper | lower | lower, $0.97x_0$ |
|---:|---:|---:|---:|---:|---:|---:|
| 8 | 3 | 1/8 | 0.3198(14) | 0.851(4) | 0.748(6) | 0.712 |
| 8 | 3 | 1/4 | 0.1219(17) | 0.851(12) | 0.821(14) | 0.764 |
| 12 | 3 | 1/6 | 0.1702(17) | 0.847(9) | 0.772(13) | 0.719 |
| 12 | 3 | 1/4 | 0.0782(29) | 0.863(32) | 0.832(39) | 0.760 |
| 16 | 3 | 1/8 | 0.2338(42) | 0.851(15) | 0.759(25) | 0.713 |
| 16 | 3 | 3/16 | 0.1177(50) | 0.817(34) | 0.760(45) | 0.704 |
| 16 | 3 | 1/4 | 0.0613(61) | 0.808(81) | 0.776(94) | 0.708 |
| 24 | 3 | 1/8 | 0.2220(83) | 0.824(31) | 0.712(51) | 0.667 |
| 24 | 3 | 1/6 | 0.1322(89) | 0.760(51) | 0.664(72) | 0.617 |
| 24 | 3 | 5/24 | 0.0737(75) | 0.655(67) | 0.564(84) | 0.519 |
| 24 | 3 | 1/4 | 0.0439(75) | 0.603(103) | 0.532(121) | 0.485 |

Take the largest lower bound and the smallest upper bound over the listed separations, each moved by two standard errors. At the largest radius the weight of the lowest level then lies in $[0.79,0.86]$, $[0.75,0.86]$, $[0.71,0.88]$ and $[0.61,0.79]$ on the four lattices. The level fitted in the fixed window agrees with the published $x_0$ within $1.3$ standard errors on the three coarser lattices and lies $2.2$ standard errors above it on $24^4$.

On $24^4$ the upper bound falls from $0.82(3)$ at $L/8$ to $0.60(10)$ at $L/4$. The points of one lattice are strongly correlated, and the value at $L/4$ is $1.6$ standard errors below that of $16^4$. The three intervals for $N\ge12$ share the range $0.75$ to $0.79$.

**The two runs at $24^4$.** The lattice was run twice with independent seeds, 800 measurements each. The first run alone gave the interval $[0.56,0.76]$, the upper bound $0.53(13)$ at $L/4$ and the level $14.5(1.8)$ in the fixed window. The second alone gives $[0.57,0.91]$, $0.68(17)$ and $12.4(2.0)$. The upper bound, the level and the variance of the two runs differ by less than one standard error of the difference, so the low values of the first run at the larger separations were a fluctuation of the size its errors allow. In the union the level of the fixed window stays $2.2$ standard errors above the published one, with a fitted weight $A=1.19(19)$ where a probability measure allows at most 1.

The weight of the lowest level grows with the flow radius. On $16^4$ the intervals are $[0.19,0.44]$, $[0.49,0.73]$ and $[0.71,0.88]$ for $f=1,2,3$.

### 4.5 The bracket of the issue and the first moment

**Bracket.** With $2s=u=L/8$ the bracket of the issue, $D_2=C_F(2s)-2C_F(2s+u)+C_F(2s+2u)$, is $0.130(2)$, $0.124(7)$ and $0.142(10)$ at the largest radius for $N=8,16,24$. The lattice $12^4$ has no point at $L/8$. The multiplier allows at most $0.150$ and lowest order gives $0.123$, $0.119$ and $0.118$. For the unflowed sum the bracket is $0.094(3)$, $0.001(9)$ and $0.011(15)$. By the second-difference bound of §1 the flowed values alone place at least $0.49$, $0.38$ and $0.47$ of the variance in $[2,64]/L$ at two standard errors. The linear programme of §4.3 uses all separations and is stronger.

**First moment.** At the largest radius $-N\log\rho(a)$ is $9.12(4)$, $11.31(6)$, $12.07(11)$ and $12.42(22)$. The mean energy of the source on $24^4$ is therefore at least $12.4(2)/L=1.79(3)$ GeV, or $4.39(8)/\sqrt{8t}$, where lowest order on the same lattice gives $4.88$ and the free continuum in infinite volume $4.255$. The mass bound of Proposition 3, $m\le\tfrac12K_t/\chi_t$, is this mean. At this radius it is at least $1.79(3)$ GeV, and the published level is $10.5/L=1.52$ GeV. For the unflowed sum the same lower bound on the mean is $13.4$, $26.0$, $39.9$ and $63(2)$ in units of $1/L$ and grows with the cutoff.

### 4.6 Three boxes and five radii at the coarsest spacing

All lattices above have the side $1.37$ fm. Two further runs at $\beta=5.7$ enlarge the box to $12^4$ and $16^4$ with the flow times of the $8^4$ run. The lattice spacing is $0.170$ fm, the side and the period are $1.37$, $2.05$ and $2.73$ fm, and the largest flow radius of these runs is $0.48$ fm. This subsection uses lattice units and the plaquette form, and writes $aM$ for a level, with $1/a=1.16$ GeV. The published infinite-volume glueball of §4.4 is $aM=7.85/8=0.981$ at this coupling. The table is for $t=a^2$. $A$ and $aM$ are the weight and the level of the single-level fit of §4.4, and $W$ is the least weight of §4.3 in the band $[0.5,4]/a$, the band $0.58$ to $4.6$ GeV used there.

| $N$ | $L$ (fm) | $\langle e\rangle$ | $\chi$ | $\rho(a)$ | $\rho(2a)$ | $A$, $\tau\ge a$ | $aM$, $\tau\ge a$ | $aM$, $\tau\ge2a$ | $W$ |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 8 | 1.37 | 0.238757(70) | 0.5043(12) | 0.3198(14) | 0.1219(17) | 0.843(10) | 0.972(13) | 0.952(23) | 0.78 [0.76] |
| 12 | 2.05 | 0.238758(54) | 0.5019(22) | 0.3181(25) | 0.1140(33) | 0.882(19) | 1.020(24) | 1.004(53) | 0.78 [0.74] |
| 16 | 2.73 | 0.238847(56) | 0.5028(18) | 0.3173(22) | 0.1224(34) | 0.809(16) | 0.937(25) | 0.892(59) | 0.67 [0.62] |

**The variance is intensive.** The energy density agrees in the three boxes to $4\times10^{-4}$ and the variance per site to half a percent, while the slice grows eightfold. The variance of the slice sum is proportional to the volume, and the two larger boxes together give $\chi=0.5024(14)$ against $0.5043(12)$ in the box of §2. At this spacing that box already holds the infinite-volume susceptibility within $0.4(4)$ percent.

**The correlation is the same in the three boxes.** At one lattice step $\rho$ is $0.3198(14)$, $0.3181(25)$ and $0.3173(22)$, and at two steps $0.122(2)$, $0.114(3)$ and $0.122(3)$. The level fitted from $\tau\ge a$ lies within $1.8$ standard errors of the published $0.981$ in every box, and the level fitted from $\tau\ge2a$ within $1.6$. In units of $1/L$ the level is $x=7.8$, $12.2$ and $15.0$: it grows with the side. A level proportional to $1/L$ would have fallen to $aM=0.49$ on $16^4$, and the fit excludes that value by 18 standard errors.

**Lowest order follows the box and the radius.** The table repeats the comparison for the correlation (5) on the same lattices. Its lowest two-gluon level is $1.50$, $1.02$ and $0.78$ in the three boxes.

| | $N=8$ | $N=12$ | $N=16$ |
|:---|---:|---:|---:|
| measured $aM$, $\tau\ge a$ | 0.972(13) | 1.020(24) | 0.937(25) |
| lowest order, same fit | 1.476 | 1.240 | 1.172 |
| measured $aM$, $\tau\ge2a$ | 0.952(23) | 1.004(53) | 0.892(59) |
| lowest order, same fit | 1.275 | 1.110 | 1.039 |

The fitted lowest-order level falls by a fifth as the box doubles and the measured one stays. In the largest box the two are within a factor $1.25$ of each other. This closeness belongs to the radius: the free continuum measure of §1 is proportional to $\omega^4e^{-t\omega^2}$, its mean is $1.50/\sqrt t$, and at $t=a^2$ that is $1.50/a$, half again the glueball level. A scan of the radius on $16^4$ separates the two. The first three rows are from the run of the box table and the last three from the run with the longer flow. The last two columns are the largest weight that positivity allows below $1/a=1.16$ GeV at two standard errors, by the inequality of §4.3, and the weight of lowest order there.

| $t/a^2$ | $\sqrt{8t}$ (fm) | $\rho(a)$ | lowest order | $\rho(2a)$ | lowest order | $A$, $\tau\ge a$ | $aM$, $\tau\ge a$ | lowest order | weight below $1/a$ | lowest order |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 0.25 | 0.24 | 0.3037(24) | 0.0840 | 0.1095(25) | 0.0121 | 0.821(18) | 0.997(23) | 1.911 | 0.84 | 0.006 |
| 0.5 | 0.34 | 0.3303(24) | 0.1592 | 0.1250(28) | 0.0346 | 0.857(17) | 0.955(22) | 1.497 | 0.91 | 0.029 |
| 1 | 0.48 | 0.3173(22) | 0.2569 | 0.1224(34) | 0.0776 | 0.809(16) | 0.937(25) | 1.172 | 0.87 | 0.119 |
| 1 | 0.48 | 0.3161(26) | 0.2569 | 0.1155(26) | 0.0776 | 0.860(17) | 1.002(21) | 1.180 | 0.87 | 0.119 |
| 2 | 0.68 | 0.2587(26) | 0.3568 | 0.0914(33) | 0.1362 | 0.697(25) | 0.994(37) | 0.941 | 0.72 | 0.360 |
| 4 | 0.96 | 0.1544(30) | 0.4267 | 0.0510(33) | 0.1867 | 0.427(29) | 1.024(63) | 0.810 | 0.43 | 0.731 |

**The level stays.** From $0.24$ to $0.96$ fm the level fitted from $\tau\ge a$ stays between $0.94$ and $1.02$, within two standard errors of the published $0.981$ in every row, and the same fit of lowest order falls from $1.91$ to $0.81$. The two runs at $t=a^2$ agree in $\chi$ and in $\rho(a)$ and differ by $2.0$ standard errors in the level, with the mean $aM=0.975(16)$. That the level of this operator stops moving with the flow time was found by Sakai and Sasaki at $\beta=6.4$. The table adds the lowest-order control, the normalised correlation and the weight.

**The weight has a maximum.** A free source cools as it is flowed: the lowest-order correlation at one step rises from $0.08$ to $0.43$ and its mean energy falls from $2.77/a$ to $0.86/a$. The measured correlation at one step rises to $0.330$ at $0.34$ fm and then falls to $0.154$ at $0.96$ fm, a factor $2.8$ below lowest order. The weight of the level falls with it, from $0.86(2)$ at $0.34$ fm to $0.70(3)$ and $0.43(3)$. The source is best matched to the level at radii of $0.3$ to $0.5$ fm. The radius $0.48$ fm of the four spacings lies in that range. For blocked and smeared plaquette operators the loss of overlap beyond an optimal smearing is in Lucini, Teper and Wenger, whose Table 2 is the quantity $-\log\rho(a)$ with a minimum in the number of smearing steps. The scan here is its counterpart for the spatial flow, with the lowest-order correlation moving the other way.

**Bounds from positivity.** By the inequality of §4.3, at most $0.43$ of the variance of the source at $0.96$ fm lies below $1/a$ at two standard errors, and $0.44$ at three. Lowest order on the same lattice has $0.73$ of its weight there, nearly all of it at its lowest level $0.775/a$. The same inequality at $x_1=1.5/a$ leaves at least $0.28$ of the measured variance above $1.7$ GeV, and the lattice step of $0.17$ fm resolves no more of it. By the first-moment bound of §1 the mean energy of the source is at least $1.192(8)$, $1.108(7)$, $1.149(5)$, $1.352(10)$ and $1.869(20)$ in units of $1/a$ at the five radii. The bound has its minimum near $0.34$ fm, 13 percent above the published level, and rises on both sides. The mass bound of Proposition 3 is this mean, so it is sharpest at a finite radius. For a free field in infinite volume the mean falls to zero as $1/\sqrt t$, and in this box to $0.775/a$.

**Equal-time statistics.** From $0.48$ to $0.96$ fm the variance ratio $R_\chi$ falls from $8.8$ to $6.17(3)$ and $4.16(2)$, where lowest order has $2.9$, $3.2$ and $3.1$. The equal-time ratio of the long-flowed source approaches its lowest-order value while its dependence on time moves away from lowest order.

**Band weight.** In the three boxes at $t=a^2$ the certified weight in the band is $0.78$, $0.78$ and $0.67$ at two standard errors and $0.76$, $0.74$ and $0.62$ at three. The $16^4$ run has 16 replicas and errors at the longer separations about twice those of $8^4$. Lowest order has $0.996$ to $0.999$ of its weight in the same band in all three boxes. At this radius the band weight is therefore common to the free and to the measured source in every box, and the comparison of the two rests on the level and on its independence of radius and side. At $0.68$ and $0.96$ fm the certified weight in the band falls to $0.57$ and $0.28$, because the small correlation at one step leaves room for weight above $4/a$, and lowest order keeps $0.997$.

## 5. What this says for the issue

**Item 1, the flowed magnetic energy.** The issue asks for the equal-time variance and the separated reading in a common normalisation on the same Wilson rows. Both are measured here on the same configurations for the unit source $F$ of §1.

- *Equal time.* At $\sqrt{8t}=0.354L$ the variance converges to (6), with two discretisations of the energy on the two sides of the limit. A proof of the first clause of (F1) needs a lower bound that is uniform in the lattice spacing, and in this box the value to reproduce is $\chi_tL^5=9.2(1)\times10^3$. Lowest order has the right scaling and is short by the factor $1.7$ in $R_\chi$.
- *Separated reading.* The bracket on the right of the inequality of the issue stays between $0.12$ and $0.14$ at fixed physical $s$ and $u$, close to the largest value its multiplier allows. The left side, with a matched stress cylinder $P$ and its constant $M_A$, was not measured.
- *Sharp slice.* The unflowed sum on the same rows loses the bracket and the band weight as the lattice spacing falls, as the [sharp-slice estimate][sharp] says it must.
- *Flow time.* The issue fixes a physical flow time. On the lattice where the radius was scanned the weight of the level is largest and the mean energy of Proposition 3 smallest at radii of $0.3$ to $0.5$ fm (§4.6). A longer flow lowers the energy of a free source and raises that of the measured one, so a bound for this source gains nothing from a radius beyond that range.

**Item 3, the selected vacuum.** The issue separates three conclusions, and the data speak to them differently.

- *Thermal differences at finite period.* The measure $\mu$ of (4) belongs to the periodic trace at period $1.37$ fm. Excited states enter that trace with weights of order $10^{-5}$ to $10^{-3}$ (§2), and the weight of $F$ at zero energy difference is at most $0.011$ to $0.023$ on the three finer lattices (§4.3). Up to these amounts the band weight is the weight of transitions out of the vacuum of the box.
- *A surviving excited vector.* With the published levels as input, between $0.71$ and $0.88$ of the variance of $F$ on $12^4$ and $16^4$ belongs to one level, the scalar glueball of the box. Applied to the vacuum of the box, $F$ is then mostly one excited vector with energy near $10/L$. On $24^4$ the interval is $0.61$ to $0.79$, and the three intervals share the range $0.75$ to $0.79$.
- *A common spectral floor.* Two lines through the plane of lattice spacing and box size bear on it. At the side $1.37$ fm the fitted level follows the published glueball from $a=0.17$ to $0.085$ fm (§4.4). At $a=0.17$ fm the level, the correlation at fixed separation and the variance per unit volume are the same in boxes of $1.37$, $2.05$ and $2.73$ fm (§4.6), so on that line the periodic state of the smallest box already gives the infinite-volume correlation of $F$ within the errors. Both lines are compatible with one floor for the family. The two meet at the $8^4$ lattice, and no lattice here is both fine and large.

**What a proof has to reproduce.** Three numbers at $t=L^2/64$ in a box of side $2.73r_0$: the variance $\chi_tL^5=9.2(1)\times10^3$, the bracket $D_2$ between $0.12$ and $0.14$, and a band weight of at least $0.76$ in $[4,32]/L$. The last two follow from positivity once $\rho$ is controlled at a few separations of order $L/8$. The analytic target is therefore a lower bound on $\rho(\tau)$ at fixed physical $\tau$, uniform in the lattice spacing, together with an upper bound on $\rho(L/2)$ that excludes weight at zero energy difference.

## 6. Limits

**Nothing is proved.** Every number is a Monte Carlo estimate on a finite lattice. A cutoff-independent lower bound on $\chi_t$ and on the bracket is the open mathematical step, and the tables give the values such a bound has to reproduce.

**Two lines.** The cutoff is varied at one side, $1.37$ fm, and the box at one spacing, $0.17$ fm, where the published level is $7.85/L$ against $10.8/L$ in the continuum. A larger box at a finer spacing was not run. At the radius $0.48$ fm the free continuum mean, $1.75$ GeV, is close to the glueball, so the separation of the measured source from a free one rests on the dependence on radius and box in §4.6.

**The radius scan.** The five radii are at one spacing, $0.17$ fm, on $16^4$, and the two longest flow times come from one run of 16 replicas. Fitted from $\tau\ge2a$ the level at these two flow times is $0.80(10)$ and $0.71(12)$, about two standard errors below the published one and compatible with lowest order, $0.86$ and $0.77$. The statements of §4.6 on the longer flow rest on the correlation at one and two lattice steps and on the bounds that follow from it.

**The coarsest lattice.** At $a=0.17$ fm the published level is $x_0=7.85$ against $10.8$ in the continuum. The approach to the continuum is visible only from $N=12$ on, and the extrapolations of §4.1 rest on three lattices and one degree of freedom for each form.

**Statistics at $24^4$.** The $24^4$ lattice has two runs of 8 replicas and 100 measurements. Its equal-time numbers have errors of $1.2$ percent, its correlation at $\tau\ge L/4$ is known to 17 percent or worse, and its level in the fixed window lies $2.2$ standard errors above the published one. The flowed energy of the first tenth of each run exceeds the rest, by $0.7(4)$ and $0.6(7)$ percent at $f=3$ and by $0.5(2)$ and $0.4(4)$ percent at $f=2$, after 800 and 1200 thermalisation sweeps. A drift of that size adds $5\times10^{-4}$ or less to $\rho$ at every separation, about a tenth of the smallest statistical error.

**Coverage of $W$.** $W$ at $z$ standard errors is a bound for every measure whose correlation lies in all the error boxes at once. For Gaussian errors and up to twelve separations that event has probability at least $0.97$ at $z=3$ and at least $0.45$ at $z=2$. With 16 replicas, the number on the two finest lattices, the error itself is known to about 18 percent.

**External input.** The bracket for $a_0$ uses published infinite-volume levels and assumes that this box has no level between $x_0$ and $x_1$. The band weights of §4.3 use no such input.

**Not measured.** The numerator $K_t$ of (F1) as a derivative with respect to the unflowed links, the mixed reading with a matched stress cylinder and its constant $M_A$, and sources with nonzero momentum or other quantum numbers.

**Systematics.** The flow step changes the flowed energy by at most $6\times10^{-4}$ relative. The scale uses the Necco–Sommer interpolation inside its fitted range, and the four boxes agree in $L/r_0$ within $0.4$ percent. All replicas start from unit links. At the finest spacing the topological charge moves slowly under local updates and its effect on these correlations was not estimated.

## Reproduction

```
make gpu PYTHON=.venv-gpu/bin/python        # self-test of the flow program on the GPU
python controls/slice_flow_table.py         # all tables, certificates and assertions; part of make wilson
python controls/slice_flow.py --side 16 --beta 6.0519 --replicas 16 --therm 600 --measurements 300 \
       --gap 20 --nor 3 --seed 5016 --flow-times 1,2,4 --eps-max 0.125 --blocks 10 --out flow_N16_b6.0519.json
```

The other production runs use the parameters of §2 with seeds 5008, 5012 and 5024, and every stored file records its own parameters. On an RTX 3060 the four runs took 82, 57, 82 and 113 minutes. The second $24^4$ run has seed 5124 and 1200 thermalisation sweeps, took 121 minutes and is stored as `flow_N24_b6.323_s2.json`. The table program joins the replicas of files that differ by a trailing `_s2`. The two larger boxes of §4.6 use `--beta 5.7 --therm 500 --measurements 400 --gap 20 --flow-times 0.25,0.5,1 --eps-max 0.0625` with sides 12 and 16, 32 and 16 replicas and seeds 6012 and 6016. They took 55 and 86 minutes and are stored in the subdirectory `volume`. The run with the longer flow uses `--side 16 --beta 5.7 --replicas 16 --therm 500 --measurements 400 --gap 10 --flow-times 1,2,4 --eps-max 0.125` with seed 6216. It took 80 minutes and is stored in the subdirectory `flowtime`. The table program needs NumPy, and SciPy for the linear programmes and the fits. It checks the weak-coupling calibration, every dual certificate, the fit and bound identities on synthetic data, and six properties of the production family that are printed at the end of its output: the band weight of the flowed and of the unflowed source, the extrapolation (6), the growth of the unflowed variance, the level intervals and the plaquettes. Four more lines check the box scan: equal variance and equal correlation at one step in the three boxes, the fitted level against the published one, and the fall of the lowest-order level. Three check the radius scan: agreement of the two runs at the shared flow time, the bound on the weight below $1/a$ against lowest order at the longest flow, and the rise of the first-moment bound where the lowest-order one falls.

[i18]: https://github.com/arivero/navstokgap/issues/18
[f1]: https://github.com/arivero/navstokgap/blob/23bb2c7/notes/finiteness-half-flowed-susceptibility.md#spatial-flow-and-the-continuum-hypothesis
[maxwell]: https://github.com/arivero/navstokgap/blob/23bb2c7/notes/finiteness-half-flowed-susceptibility.md#free-maxwell-susceptibility-and-derivative-calculation
[sharp]: https://github.com/arivero/navstokgap/blob/23bb2c7/notes/dobrushin-uniqueness-wilson.md#spectral-weight-of-a-sharp-slice-after-cutoff-removal
[ss]: https://arxiv.org/abs/2211.15176
[chm]: https://arxiv.org/abs/1402.7138
[chm2]: https://arxiv.org/abs/1509.07959
[gvs]: https://arxiv.org/abs/1805.11070
[ltw]: https://arxiv.org/abs/hep-lat/0404008
[mt]: https://arxiv.org/abs/2606.09791
[dual]: https://arxiv.org/abs/2408.11766
[at]: https://arxiv.org/abs/2007.06422
