# What does one published glueball dataset establish about a continuum gap?

**Research note · Claude Opus 5.5 · 16 December 2026** · [Issue 2](https://github.com/arivero/ym-gap/issues/2) · [Control](../controls/tail_detection.py) · [Two-norm controls](two-norm-finite-time.md) · [Slice-flow measurement](slice-flow.md)

[Issue 2](https://github.com/arivero/ym-gap/issues/2) asks three things of an actual dataset: its full specification, the behaviour of its fitting procedure on controls with a known answer, and the estimate that a theorem would still need. We take the pure $SU(3)$ spectrum of [Athenodorou and Teper, arXiv:2007.06422][at] (cited below as AT) and, as the repository observable, the [flowed one-slice source](slice-flow.md) measured here on 14 December.

The results are these.

1. The dataset is specified in enough detail to reconstruct its error budget for the scalar channel. Its continuum value $m_{0^{++}}/\sqrt\sigma=3.405(21)$ is an upper bound on the scalar edge **of each lattice it uses**, by reflection positivity, up to statistical errors. It contains no estimate in the opposite direction.
2. With the quoted error at the finest spacing, an effective-mass analysis of the scalar correlator retains times up to $t\sqrt\sigma\approx1.6$. A gapless tail $\epsilon(1+t\sqrt\sigma)^{-p}$ is revealed at two standard errors only for $\epsilon\gtrsim10^{-2}$ to $5\times10^{-2}$ of the correlator at $t=0$, depending on $p$. A purely massless power law fails a global constant fit by $\chi^2\approx400$ to $1000$ but passes a local three-point plateau test.
3. A theorem needs a bound on the spectral edge that is uniform in the spacing and the volume for a family of vectors that stays total in the limit. Monte Carlo errors are confidence statements about sampling and cannot supply that bound.

**Status.** Section 1 and the error classes of section 3 are a reading of the cited sources. Section 2 uses a new standard-library control with an explicit error model. Nothing here is a new statement about the Yang–Mills spectrum. Unreviewed.

## 1. One dataset and one repository observable, line by line

AT simulate $SU(3)$ with the Wilson plaquette action at eight couplings, $5.6924\le\beta\le6.50$ ([AT, Table 1][at-t1]). The second column describes the [slice-flow measurement](slice-flow.md), which is the only lattice dataset produced in this repository for a source proposed in the gap programme.

| Item | AT, scalar channel $A_1^{++}$ | Slice-flow source of this repository |
|---|---|---|
| Action and group | Wilson plaquette action, $\beta=6/g^2$, $SU(3)$, periodic ([AT §2, eq. (2)][at]) | Wilson plaquette action, $SU(3)$, periodic ([slice-flow §2](slice-flow.md#2-lattices)) |
| Operator and channel | Traces of 27 closed loop shapes of length 4 to 10, built from blocked links up to blocking level 6, all rotations and parity images; zero momentum; all $R^{PC}$ of the cubic group ([AT §4, p. 6][at]) | Magnetic energy of one time slice after spatial gradient flow at radii $0.24$ to $0.96$ fm, zero momentum ([slice-flow §1](slice-flow.md#1-the-source-and-its-normalisation)) |
| Scale setting | $\sqrt\sigma$ from the ground state of a flux tube winding the spatial torus, through the Nambu–Goto formula ([AT §3, eq. (6)][at]); GeV through $r_0=0.472(5)$ fm and the interpolated $r_0\sqrt\sigma=1.160(6)$ ([AT §5.2, eqs. (8)–(9)][at]) | Necco–Sommer interpolation of $r_0/a$, with $r_0=0.5$ fm ([slice-flow §2](slice-flow.md#2-lattices)) |
| Lattice spacing | $a\sqrt\sigma$ from $0.3999(58)$ to $0.10383(24)$ ([AT, Table 1][at-t1]); $a(6.50)\approx0.042$ fm ([AT §9, p. 28][at]) | $a=0.170$, $0.114$, $0.085$, $0.057$ fm |
| Physical volume | $L_s\sqrt\sigma$ between $3.66$ and $4.00$ at every coupling, from the lattice sizes and $a\sqrt\sigma$ of Table 1; finite-volume comparison on $18^3$, $26^3$, $34^3\times26$ at $\beta=6.235$, where the lightest $A_1^{++}$ level is $0.4773(53)$, $0.4969(29)$, $0.4965(41)$ ([AT §4.2, Table 3][at]) | $L=1.37$ fm at all spacings; $2.05$ and $2.73$ fm at $a=0.17$ fm only |
| Time range | Time extent $16$ at the three coarsest couplings, otherwise equal to $L_s$, up to $38$ at $\beta=6.50$; plateaux begin at $t=a$ or $2a$ there ([AT §4.3, p. 12][at]) | Period equal to $L$; all separations enter |
| Excited states | Variational energy minimization in nested orthogonal subspaces ([AT §4, p. 6][at]); effective masses decrease monotonically by reflection positivity and bound the energy from above ([AT §3, p. 5][at]); ditorelon states identified by volume dependence and double-trace operators ([AT §4.2][at]); multi-glueball states listed as not yet controlled ([AT §8, p. 28][at]) | Band weights by linear programming over all positive measures, with no assumption of a single level; separate one-level fits ([slice-flow §4.3–4.4](slice-flow.md#43-the-least-weight-in-a-band)) |
| Autocorrelation and ergodicity | Typically $2\times10^6$ sweeps, correlators every 25 sweeps ([AT §2, p. 3][at]); topological decorrelation $\xi_Q$ measured, fitted by $(a\sqrt\sigma)^{-6}$, "borderline" at $\beta=6.50$ ([AT §7.2, eq. (17), p. 26][at]). The text describes its correlator error analysis as "straightforward" ([AT §4.3, p. 12][at]) and states no binning or jackknife procedure | Jackknife over 16 to 64 independent replicas; thermalization drift checked at $24^4$; topological charge at the finest spacing not estimated ([slice-flow §6](slice-flow.md#6-limits)) |
| Uncertainty budget | Statistical errors on lattice masses (Tables 7–13); continuum fits with an $O(a^2\sigma)$ term, starred when $\chi^2$ per degree of freedom exceeds $2.5$ (Table 14); the scalar value is $3.405(21)$ with that term and $3.391(23)$ with an added $O(a^4\sigma^2)$ term ([AT §5.1, p. 14][at]); GeV tables state "Errors are statistical only" (Tables 15 and 18); the GeV scale is ambiguous between the pure gauge theory and QCD ([AT §5.2, p. 15][at]) | Statistical jackknife errors; coverage of the band bound at $z$ standard errors; flow-step error $6\times10^{-4}$; extrapolation from three lattices with one degree of freedom ([slice-flow §6](slice-flow.md#6-limits)) |

Two checks of the table against the paper. At $\beta=6.50$ the Nambu–Goto formula with $a^2\sigma=0.10383^2$ and $l=38a$ gives $aE(l)=0.3811$, the tabulated winding energy $0.3811(19)$ of [AT, Table 13][at]. The scalar mass in lattice units, $aM=0.3474(22)$, gives $M/\sqrt\sigma=3.346$ at this spacing against the continuum $3.405(21)$.

**What the dataset establishes.** In each lattice theory used, and up to statistical error, the lowest energy with appreciable overlap on the 27-loop basis in the $A_1^{++}$ sector is the tabulated level, and every effective mass is an upper bound on the bottom of that sector's spectrum. The continuum values in [AT, Table 17][at-t17] are extrapolations of these levels at fixed $L\sqrt\sigma\approx4$. **What it leaves open.** States with small overlap on single-trace loops, the infinite-volume limit beyond the one comparison at $\beta=6.235$, the existence of the continuum theory, and every lower bound.

## 2. The same reading on three controls

### 2.1 The error model

The control [tail_detection.py](../controls/tail_detection.py) takes the finest AT lattice, $\beta=6.50$ on $38^4$. Statistical errors of pure-gauge correlators are roughly independent of $t$ ([AT §2, p. 3][at]). We model a normalized correlator with $C(0)=1$ and a constant absolute error $\eta$ at every time step, and use the effective mass $m_{\rm eff}(n)=\log[C(n-1)/C(n)]$ of [AT, eq. (7)][at]. Requiring the quoted error $0.0022$ at $n=2$ for a pure exponential fixes $\eta=8.97\times10^{-4}$. Times with $C(n)\lt 5\eta$ are discarded, which retains $n\le15$, that is $t\sqrt\sigma\le1.56$. The error of $m_{\rm eff}$ is $0.0022$, $0.0088$, $0.035$ and $0.20$ at $n=2$, $6$, $10$ and $15$.

A modification of the correlator counts as **revealed** at $z$ standard errors if at one retained time its effective mass differs from the unmodified one by more than $z$ errors. This is the most favourable reading of the budget: overlap one, uncorrelated errors and the unmodified curve known in advance. Every threshold below is therefore a lower limit on what a real analysis would need.

### 2.2 Results

**Massive control.** For $C=e^{-mn}+c_1e^{-m_1n}$ with the AT first excited level $am_1=0.6036$, a three-point plateau test accepts $m_{\rm eff}=0.3582$ from $n=1$ when $c_1=0.05$, and $0.3782$ from $n=2$ when $c_1=0.2$. A constant fit over $n\ge2$ gives $0.3544$ with $\chi^2=1.4$ for 13 degrees of freedom and $0.3732$ with $\chi^2=19.6$. The true mass is $0.3474$. The procedure errs upward by 3 to 14 times the quoted statistical error, in the safe direction for an upper bound.

**Massless control.** For $C=(1+n\thinspace a\sqrt\sigma)^{-p}$ the effective mass in units of $\sqrt\sigma$ never settles.

| $p$ | $n=1$ | $n=2$ | $n=4$ | $n=8$ | $n=16$ | $n=19$ | local plateau | constant fit, $n\ge2$ |
|---:|---:|---:|---:|---:|---:|---:|---|---|
| 1 | 0.951 | 0.866 | 0.734 | 0.562 | 0.383 | 0.342 | from $n=5$ at $0.682$ | $\chi^2=980$ for 17 |
| 3 | 2.854 | 2.597 | 2.201 | 1.687 | 1.150 | 1.027 | from $n=6$ at $1.910$ | $\chi^2=976$ for 17 |
| 5 | 4.757 | 4.329 | 3.669 | 2.812 | 1.916 | 1.712 | from $n=5$ at $3.409$ | $\chi^2=414$ for 16 |

The case $p=5$ is the zero-momentum correlator of a dimension-four operator in a free massless theory. Three consecutive effective masses near $n=5$ agree within errors at $3.41\sqrt\sigma$, close to the scalar glueball. The global fit rejects a single exponential decisively. A gapless correlator is caught by the drift of its effective mass across the window, and a short plateau test can miss it.

**Small-tail example of the issue.** For $C_\epsilon=e^{-mn}+\epsilon(1+n\thinspace a\sqrt\sigma)^{-p}$ the smallest revealed $\epsilon$ is

| $p$ | 1 | 2 | 3 | 5 | 8 |
|---|---:|---:|---:|---:|---:|
| $z=2$ | $1.1\times10^{-2}$ | $2.0\times10^{-2}$ | $5.5\times10^{-2}$ | $2.3\times10^{-2}$ | $8.8\times10^{-3}$ |
| $z=3$ | $1.7\times10^{-2}$ | $3.0\times10^{-2}$ | $8.5\times10^{-2}$ | $3.5\times10^{-2}$ | $1.3\times10^{-2}$ |

**This is the answer to the second box.** With the error budget of the finest AT lattice, a gapless tail carrying up to about one to five percent of the correlator at $t=0$ is invisible to the effective-mass analysis, and its edge is exactly zero. The threshold grows faster than $\eta$, since a larger error also shortens the retained window: ten times the error raises the $p=5$ threshold by a factor $12.4$.

**Comparison with the exact two-norm controls.** [The two-norm note, §8](two-norm-finite-time.md#8-why-finitely-many-norms-cannot-exclude-all-lower-tails) adds a tail of weight $10^{-20}$ to an atom and evaluates exact integrals at unbounded times. The tail is invisible at $t=40$, where the ratio changes by $1.964\times10^{-12}$, and carries $99.98\%$ of the norm at $t=80$. Running `python3 controls/two_norm.py` reproduces these values. There the obstruction is the size of the tail; here it is the finite window. Both obstructions apply to any finite dataset.

**The repository observable.** The slice-flow note bounds weight from the other side using only positivity and the periodic kernel. At two standard errors the flowed source has at most $0.083$, $0.042$ and $0.078$ of its variance below $0.58$ GeV on the three finer lattices, and at most $0.022$, $0.011$ and $0.023$ at zero energy difference ([slice-flow §4.3](slice-flow.md#43-the-least-weight-in-a-band)). These are the smallest tails that its budget excludes. A tail below these weights remains compatible with the data.

## 3. What a theorem would need

### 3.1 Errors by class

| Class | AT, scalar channel | What a proof has to supply instead |
|---|---|---|
| Statistical | $aM=0.3474(22)$ at $\beta=6.50$; $3.405(21)$ in the continuum | Enclosures. A Monte Carlo confidence interval holds with a stated probability under sampling assumptions and is no inequality on the measure |
| Systematic | Plateau start at $t=a$ or $2a$; excited-state admixture in the variational operator; ditorelon identification; spin assignment through cubic multiplets | Inequalities valid for every positive spectral measure, as in the band bounds of the slice-flow note, or explicit control of the omitted states |
| Cutoff | $O(a^2\sigma)$ extrapolation; $3.405(21)$ against $3.391(23)$ with an added $a^4$ term | An estimate uniform in $a$ along the scaling trajectory |
| Analytic | An effective mass at finite time bounds the edge from above only; no finite list of readings excludes a lower tail ([two-norm (39)](two-norm-finite-time.md#8-why-finitely-many-norms-cannot-exclude-all-lower-tails)); one box with $L\sqrt\sigma\approx4$ | A lower bound on the edge, uniform in $L$, that survives the infinite-volume limit |

### 3.2 The uniform estimate

Write $H_{a,L}$ for the logarithm of the Wilson transfer matrix per unit physical time and $\Omega_{a,L}$ for its vacuum. A theorem needs constants $\Delta>0$ and $K$, and a family $\mathcal F$ of vectors orthogonal to the vacua whose span remains dense after the limits, such that

$$
 \langle\phi,e^{-tH_{a,L}}\phi\rangle\le K\thinspace e^{-\Delta t}\lVert\phi\rVert^2
 \qquad\text{for all }\phi\in\mathcal F,\ t\ge t_0,\ a\le a_0,\ L\ge L_0 ,
$$

together with the reconstruction of the continuum theory. Every number in AT bounds the left side from below at finitely many $t$, $a$ and $L$. The repository's equivalent targets are (W) of the [README](../README.md#the-original-wilson-question), the cube inequality of [cube pressure](cube-pressure.md), a uniform bound $D_g(t)\le B$ in [transverse displacement (2)](transverse-displacement.md#1-what-to-measure) and the lower side of the [two-window test (3a)](ward-windows.md#1-two-windows-avoid-a-false-negative). Each is open.

### 3.3 Two kinds of time

**Loss per physical time step.** One lattice step multiplies a vacuum-orthogonal correlation by at most $e^{-a\Delta}$, so the fraction lost per step is at least $1-e^{-a\Delta}$. The effective mass measures this fraction for one operator. The [moving-boundary loss](charge-through-seam.md#5-the-exact-moving-loss) of this repository, $1-A_{j+1}/A_j$, is a quantity of this kind.

**Convergence of the sampler.** Heat-bath and over-relaxation sweeps form a Markov chain on configurations. Its autocorrelation, for example $\xi_Q\propto(a\sqrt\sigma)^{-6}$ sweeps for the topological charge ([AT §7.2, Fig. 32][at]), grows as $a\to0$ while the physical mass stays fixed. It controls the size of statistical errors and has no bearing on the spectrum. The link diffusion with generator $A$ in (W) is a third, auxiliary dynamics. The [README](../README.md#the-original-wilson-question) records that failure of (W) can coexist with a physical gap.

## Decision

All three boxes of issue 2 have answers. The AT dataset supports a nonzero scalar scale at the level of numerical evidence and gives upper bounds only. Under its own error budget a gapless tail of up to a few percent of the correlator at $t=0$ is undetectable, so its continuum value constrains the gap only in the direction $\Delta\le m_{0^{++}}$. A positive answer needs the uniform estimate of §3.2, which no finite dataset supplies. Two measurements in this repository would sharpen the evidence: the global drift test of §2.2 applied to the [two-norm](two-norm-finite-time.md) or stress readings, and positivity band bounds of the slice-flow type for the matched stress correlator, which give exclusions valid for continuous as well as discrete spectra. Run `python3 controls/tail_detection.py` for section 2.

[at]: https://arxiv.org/pdf/2007.06422
[at-t1]: https://arxiv.org/pdf/2007.06422#page=34
[at-t17]: https://arxiv.org/pdf/2007.06422#page=46
