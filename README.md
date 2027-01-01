# Can one Wilson measurement certify a Yang–Mills gap?

**Four dimensions · $SU(3)$ · the pure Yang–Mills gap remains open**

**[A cylinder test at one fixed resolution](notes/stopped-purity.md#7-a-dichotomy-at-one-fixed-resolution)** · [PDF](notes/stopped-purity.pdf) · 1 January 2027

Measure two thin bands half a period apart. How much does seeing part of each band change the correlation between one remaining link on each side? [Two exact experiments](notes/stopped-purity.md#6-the-response-of-two-links-after-random-observations) express this question in terms of bounded local functions. One reveals a random subset of the links. The other adds independent noise to both observations. Each uses the actual Wilson law.

At a fixed level of the measurement hierarchy, write $t$ for the physical period in units of that level's spacing. Under the stated screening and matching assumptions, a root mean square smaller than $1/(t^3\log t)$ by a factor tending to zero along an unbounded sequence would imply a common physical gap. The [available estimate (20)](notes/stopped-purity.md#7-a-dichotomy-at-one-fixed-resolution) still falls short. The [finite-box proof](notes/box-purity.md#2a-half-period-translations-and-the-multiplicity-of-reflected-momenta) uses Boston's spatial reflections and keeps the signs shared across successive doublings.

The same sampled fields also [recover the bounded cylinder reading](notes/stopped-purity.md#8-recovering-the-bounded-cylinder-reading-on-the-same-draws) in mean square at one of two neighboring dyadic sizes under the stated assumptions. This estimates the error of the measurement. The value that would certify a gap still needs a bound.

[Other approaches by group and rank](#how-many-groups-could-inherit-one-gap) · [Test to attack next](NEXT_STEPS.md#the-estimate-to-attack-now)

**[What the other projects contribute](notes/rank-calibration.md)** · [PDF](notes/rank-calibration.pdf) · PionGap explains which observable can detect the full gap. NewtonLean asks when a second response removes a calibration ambiguity. Navstokgap separates the unit of action from the physical length scale. Combining these questions gives an upward test at two nonzero momenta. It cancels a common time calibration and leaves a specific difference of Wilson responses to bound.

[30 December assessment](notes/gap-assessment.md) evaluates the contribution of the reconstruction theorem, the proposed subgroup induction and the possible role of a gluonic scale in DualSM supersymmetry breaking.

[Supporting Wilson calculations](notes/wilson/README.md) include the finite-box, subgroup and conditional stress derivations. The index identifies their hypotheses and the estimates that remain open.

[Next steps](NEXT_STEPS.md) · [Results inherited from PionGap](reference/README.md#what-came-from-piongap) · [Recent results and research issues](reference/week-2026-12-31.md) · [Checks and CUDA runs](controls/README.md) · [Sources](reference/README.md) · [Resources](RESOURCES.md)

[PionGap](https://github.com/arivero/piongap/tree/1f33aa8057d54252f1672ebddbc41d43b553d0cf) asked when a restricted family of measurements can see every low-energy excitation that matters for a gap. Its [Schwinger example](https://github.com/arivero/piongap/blob/63ed309dd7c79991957c80f6ceb1225f48de8d3e/papers/schwinger-pions/paper.md#6-a-positive-pion-threshold-hiding-a-gapless-theory) shows how a single massive reading can coexist with a gapless pair. Its [energy-density theorem](https://github.com/arivero/piongap/blob/63ed309dd7c79991957c80f6ceb1225f48de8d3e/papers/energy-density-gap/paper.md) identifies an exception. The charge obtained by integrating the **total local energy density** generates time translations of every local field. If its connected correlation at one spatial point has exponential rate $M_{00}$, the physical gap obeys

$$
             M_{00}/2\ \le\ \Delta\ \le\ M_{00}.
$$

This project takes up [PionGap's open Wilson estimate](https://github.com/arivero/piongap/blob/63ed309dd7c79991957c80f6ceb1225f48de8d3e/NEXT.md#can-an-energy-density-estimate-give-the-pure-yangmills-gap). The pure Wilson law contains only gauge links. **A positive rate uniform in growing spatial volume remains unproved.** The calculations below are working derivations. External review of the new deductions is still needed.

## How many groups could inherit one gap?

**[What changes with color number, and what would transfer a gap?](reference/induction-2027-01-01.md)** · 1 January 2027

The [transported vector](notes/angular-time.md) has long memory in lattice steps at three colors and short memory at four **at unit hopping**. At the [same hopping per color](notes/sphere-rank.md#comparing-at-the-same-hopping-per-color), both groups have short memory at $1/4$ and long memory at $1/3$. Both physical lengths vanish. The [conditional probability test](notes/rank-event.md) ([PDF](notes/rank-event.pdf)) uses the smaller group's gap only to supply a zero at one endpoint. The missing step is to bound the change using its dynamics.

**[Why try four colors before three?](notes/rank-guide.md)** · [PDF](notes/rank-guide.pdf)

**[What changes again at five colors?](notes/projected-curvature.md)** · [PDF](notes/projected-curvature.pdf) · When projecting a flat plaquette down one color, the wandering color line changes at most two eigenvalues up to a common phase. For a five-color parent the remaining pair splits in the weak Wilson law on a calculable scale. At three and four colors a multi-plaquette measurement can still isolate that scale. This effect concerns local curvature. The physical transfer gap needs a long-distance estimate.

The [distinction between three and four colors](notes/sphere-rank.md) suggests an order in which to compare the groups. The [conditional induction theorem](notes/group-induction.md) says how much decay the comparison must preserve. The guide works through one route from an assumed two-color gap to four colors and back to three, including the interaction estimate still missing.

**[Upward induction](NEXT_STEPS.md#upward-induction-on-the-wilson-trajectory)** · Can a gap survive the release of additional gluon directions? Compare the two-to-three and three-to-four steps at equal hopping per color. Test [the integrated change and the separate plaquette response](notes/rank-event.md#allowing-an-integrable-change-of-scale) through the crossover. The [reverse comparison](notes/four-to-three.md) ([PDF](notes/four-to-three.pdf)) supplies a common measurement and estimates at both ends. The upward step requires control of the opposite sign in equation (5).

**Conditional theorem.** Start with a gap at least $\delta>0$ for one $SU(r)$ with $r\ge2$. The [comparison of separated energy-density measurements](notes/group-induction.md) ([PDF](notes/group-induction.pdf)) and [orthogonal construction](notes/bracket-induction.md) ([PDF](notes/bracket-induction.pdf)) reach every compact connected simple group $H$ if the matched endpoint theories and local charge hypotheses hold and the directed force bounds along the chosen path are finite. For physical lag $h$ and sum $B$ of the integrated loss coefficients they give

$$
       \Delta_H\ge -\frac1{2h}\log\left[1-e^{-B}(1-e^{-h\delta})\right].
$$

The force bounds remain open. The construction uses the real adjoint representation, doubling by independent orthogonal copies and extraction of a block. It distinguishes covers and central quotients. The [classical and exceptional alternatives](notes/exceptional-steps.md) ([PDF](notes/exceptional-steps.pdf)) often remove the entire linear transverse response by symmetry. For example, two colors can cover $SO(3)$ and then enter $SU(3)$ through its real matrices.

**[A probability test for upward induction](notes/rank-event.md)** · [PDF](notes/rank-event.pdf) · At any sufficiently large fixed separation a gapped seed gives a vanishing probability, while a gapless output would give positive probability. The same local measurement works at both ranks. A finite loss in (5) at each such separation suffices, even if it increases arbitrarily with distance.

**[A paired test for any two faithful groups](notes/paired-release.md)** · [PDF](notes/paired-release.pdf) · Match the two arms by the fraction of the constraint energy left, and subtract their responses before estimating losses. The integrated force variance has a sharp power even after weighting the two planes. Equation (6) gives the remaining conditional test.

**[Any two faithful Wilson actions through one orthogonal group](notes/orthogonal-transfer.md)** · [PDF](notes/orthogonal-transfer.pdf) · Two comparisons suffice, with the same intermediate reading at finite mesh. The construction retains each group's global form and needs no continuum assumption for the orthogonal group. On a modified path [the variance per site seen by measuring planes](notes/orthogonal-power.md) ([PDF](notes/orthogonal-power.pdf)) integrates to at most $C B^{-1-1/220}$ when the Wilson scale is $B$. The required response of the normalized marks is still unknown.

### What measurement would detect every gapless phase?

**[A gap test at fixed time separation](notes/stress-ray.md)** · [PDF](notes/stress-ray.pdf) · Under the same assumptions, a dyadic sum of energy-density differences along one spatial ray stays bounded precisely for a positive gap. With no common gap at least one phase forces growth linear in the number of radii. Two reflection boundaries suffice to represent the sum and its separated products by a pointwise positive reading at the two interfaces.

**[A polynomial stress test for a common gap across phases](notes/stress-ladder.md)** · [PDF](notes/stress-ladder.pdf) · Under the stated slab and Ward assumptions, a gapless phase forces a weighted sum of separated stress correlations to grow at least logarithmically. The argument adapts a one-scale estimate from DrEli7 and uses separated products to retain even a phase of zero probability in the comparison.

**[Limiting the weight of rare boundary data](notes/stress-cap.md)** · [PDF](notes/stress-cap.pdf) · Positive readings on the two reflection planes admit a cap depending only on the physical experiment per replica. The force variance estimate survives an arbitrary fixed positive weighting of those planes. This rules out a loss confined to intervals of relative width of order the inverse lattice volume in the stated all-phase comparison.

**[A sharp spatial filter for the induction step](notes/optimal-shift.md)** · [PDF](notes/optimal-shift.pdf) · Given equally spaced stress measurements along a finite line, (9) gives the largest exponential separation between a positive edge and zero at fixed spacing. The same choice of coefficients attains it for every input mass. A wider pass band retains a positive fraction at spacings of order the square root of the delay.

### Which interactions can be estimated on the Wilson trajectory?

**[A sharp distinction at unit hopping](notes/angular-time.md)** · [PDF](notes/angular-time.pdf) · In the coupled Wilson law the angular decay length grows like the Wilson coefficient at three colors and stays bounded at four and above. A [random gauge frame](notes/frame-pressure.md) controls angular order, and the [one-charge Coulomb coefficient](notes/angular-coulomb.md) fixes the leading decay rate at three colors. This is a static line with dynamical ends. Its native rate is different from the physical vacuum gap.

**[A sparse description at every hopping strength](notes/dressed-bridge.md)** · [PDF](notes/dressed-bridge.pdf) · Keep root-to-root gauge transports and spins on a grid of cell boundaries. Their density can be as low as $O(B^{-1/9})$ through the entire middle interval. The [positive stress measurement](notes/sparse-stress.md) ([PDF](notes/sparse-stress.pdf)) then uses just two collars of gauge transports at the pure endpoints. The retained variables can carry a physical signal.

**[A calibration obstruction on the straight path](notes/scale-shoot.md)** · [PDF](notes/scale-shoot.pdf) · Under two additional uniformity assumptions the fixed old measurement can lose its rate while the fourth vector is still frozen. The [product construction](notes/orthogonal-product.md) ([PDF](notes/orthogonal-product.pdf)) explains why the restriction of a calibrated simple ambient action overshoots a proper subgroup at leading order. It also gives a way to match both bare actions exactly on a product group.

**[A weak scalar model for changing the Wilson scale](notes/scale-scalar.md)** · [PDF](notes/scale-scalar.pdf) · Positive quartic running restricts the available one-loop thresholds. A family of massive spectator fermions removes this particular obstruction in the unitary chain. [Other chains and the exceptional case](notes/scale-exceptional.md) ([PDF](notes/scale-exceptional.pdf)) distinguish an elementary Higgs obstruction in $E_8$ from a classical holonomy construction on a Hopf quotient. These models require separate continuum and gap estimates.

### What can the static force tell us?

**[Two possible cuts on a static line](notes/double-window.md)** · [PDF](notes/double-window.pdf) · On one history with additional schedule bounds or given [uniform auxiliary blocking estimates](notes/auxiliary-lines.md), the force in lattice units at a fixed physical separation has an upper bound of order $T^{-1+o(1)}$ on a lattice of side $T$. The proof works with any fixed external representation of the group on admitted grids. A finite physical bound needs another power of the mesh.

**[A force bound through many Wilson levels](notes/scale-lines.md)** · [PDF](notes/scale-lines.pdf) · Sharing the smoothing offset between two charged lines permits a separation larger than any fixed power of the logarithmic coupling under the stated Wilson assumptions. [Keeping a longer time interval](notes/scale-opening.md) ([PDF](notes/scale-opening.pdf)) improves the prefactor. The force is still in lattice units.

**[A rectangle with the common line cost canceled](notes/dipole-force.md)** · [PDF](notes/dipole-force.pdf) · Joint rotations of a dipole and a corrected spatial current improve the Coulomb remainder under SYLforge's Wilson inputs. [Extended internal junctions](notes/static-clouds.md) ([PDF](notes/static-clouds.pdf)) bound the finite-return force in the full static sector at longer distances. Neither static observation measures the neutral vacuum edge.

### How far can one freeze the fourth color?

* [Arbitrary fixed ratio of Wilson coupling to hopping](notes/frozen-ratio.md) ([PDF](notes/frozen-ratio.pdf)) gives a local expansion with the full transverse Hessian integrated first. The physical comparison requires compatible blocking reserves. At the opposite end [the angular variance estimate with arbitrary collar weights](notes/weighted-bounded.md) ([PDF](notes/weighted-bounded.pdf)) gives a separate bound even after weighting by the measurement.
* [The Hopf phase can be eliminated deeper into the release](notes/phase-exchange.md) ([PDF](notes/phase-exchange.pdf)). The one-coordinate estimate reaches hopping of order $b^{1/3}(\log b)^{2/3}$. It also works for a single aligned charged direction from three old colors upward. With two old colors a construction with separated defects reaches $b^{2/5}\log b$.
* [A local action on the old links](notes/old-action.md) ([PDF](notes/old-action.pdf)) reproduces their full law in total variation up to errors smaller than every inverse power of the lattice side in the high-hopping regime below. Its finite-range weights use local marginal probabilities of the interacting system. The size of the induced local terms still matters.
* [How far can the extra color transmit a signal?](notes/angular-exchange.md) ([PDF](notes/angular-exchange.pdf)) On the actual coupled ensemble, when $\kappa\ge C\sqrt{b\log b}$ the average conditional dependence of the hidden links decays exponentially on a scale at most $C\sqrt{1+b/\kappa}$ in lattice units, with a polynomial prefactor. The estimate includes fields with rough plaquettes.
* [One clover reading for both groups](notes/clover-transfer.md) ([PDF](notes/clover-transfer.pdf)) works on the two pure endpoints without a rank selector. The off-block measurement restores the independent normalizations of the total energy density. A different coefficient cancels the leading angular sensitivity through degree seven in hopping.
* [How much angular force can the gauge field see?](notes/bounded-force.md) ([PDF](notes/bounded-force.pdf)) Even retaining all gauge links and a fixed number of vector planes, the integrated variance per site is $o(B^{-1})$ through unit hopping at four colors and through $3/4$ at three.
* [Two scales in the joint Wilson and vector law](notes/joint-curvature.md) ([PDF](notes/joint-curvature.pdf)) give independent Gaussian curls and gradients for $1\ll\kappa\ll b$. In a growing range of native distances the vector covariance has a Proca limit with distinct phase and off-block parameters. The physical distances shrink to zero.
* [How much of the force reaches the measuring planes?](notes/wall-force.md) ([PDF](notes/wall-force.pdf)) Conditioning the two endpoint marks on time planes preserves their correlations. The integrated force variance per site seen by those planes on hopping $[K,2K]$ is $O(K^{-1-1/120})$. The corresponding unconditioned quantity is of order $1/K$ in the range of (9). The gain makes a linear growth allowance summable in the conditional induction test.
* [A sharp transition on the Wilson path](notes/wilson-transition.md) ([PDF](notes/wilson-transition.pdf)) can have a large instantaneous force variance. Its integral per site above hopping $K$ costs at most $C/(1+K)$ on the straight segment. A conditional test compares the two long-delay readings at fixed force and permits a bounded jump. This also removes the logarithm from the plaquette increment bound below on the isotropic path.
* [The change of a whole Wilson slice in one step](notes/wilson-step.md) ([PDF](notes/wilson-step.pdf)) has a volume-independent bound after division of the squared change by spatial volume, at every hopping strength. This controls the fast part of the plaquette susceptibility and leaves the static response in the induction force open.
* [The gauge action at unit hopping](notes/seven-sphere.md) ([PDF](notes/seven-sphere.pdf)) has a convergent expansion on connected sets with an exponential bound in their size. With the local coupling adjustment and the stated Wilson step inputs, the limiting change of the two-delay ratio vanishes up to and slightly beyond one.
* [Loss of locality in the four-color variables](notes/seven-order.md) ([PDF](notes/seven-order.pdf)) occurs even in expectation on weak Wilson backgrounds at sufficiently large fixed hopping. The distances in this obstruction shrink in physical units.
* [The frozen three-color action](notes/seven-freeze.md) ([PDF](notes/seven-freeze.pdf)) admits a stationary expansion when the ratio of plaquette coefficient to hopping is small. [The charged-vector determinant](notes/seven-determinant.md) ([PDF](notes/seven-determinant.pdf)) gives its own scale correction, too small by itself to match the two pure trajectories.
* [Four time steps](notes/seven-bridge.md) ([PDF](notes/seven-bridge.pdf)) give a uniform estimate on one hidden rotation along the entire path at the four-color Wilson coefficient. The fields surrounding the rotation can still transmit a collective signal.

### Can two long delays control orthogonal doubling?

Follow two independent copies of $SO(m)$ into $SO(2m)$. Use the same energy reading at delays $jh$ and $2jh$. Their ratio cancels the vacuum normalization and any common change in amplitude.

* The [31 December source review](reference/week-2026-12-31.md) led to [a local estimate and a weaker decay target](notes/doubling-local.md) ([PDF](notes/doubling-local.pdf)). The time-averaged sensitivity to one plane rotation is suppressed through the complete three-to-six dimensional orthogonal comparison. A proposed external stress bound would also allow a sparse power test for the ratio. The collective response remains open.
* [The first mixed interaction](notes/doubling-force.md) ([PDF](notes/doubling-force.pdf)) has kernel $6I+J^t J/2$ with $J$ the unsigned link-face incidence. Its contribution to separated bounded readings vanishes on the returning Wilson trajectory under the stated single-group source bounds.
* [Finite comparison intervals](notes/doubling-intervals.md) ([PDF](notes/doubling-intervals.pdf)) follow the perturbation through the Wilson blocking maps. The derivative of the log ratio of two fixed-level readings vanishes on a small fixed interval at the parent end under the indicated step estimates. At the two-copy end this argument needs additional bounds for exchange-symmetric product histories.
* [The full two-delay test](notes/doubling-ratio.md) ([PDF](notes/doubling-ratio.pdf)) controls the interpolation-parameter average uniformly. An unsmoothed bound would follow from a finite integral of a difference of two connected responses. A spectral example shows how an exponentially narrow interval can carry the whole loss of a gap.

**Does large rank help?** The [overlap calculation](notes/orbit-overlap.md) ([PDF](notes/orbit-overlap.pdf)) proves separation of the full laws for every fixed simple group in the specified small-hopping orbit test. Letting rank grow with the number of sites changes the answer. Neither result decides the relative response of a separated singlet measurement.

**The two rank-sixteen theories.** [Triality](notes/triality-bridge.md) ([PDF](notes/triality-bridge.pdf)) gives three projective orthogonal copies and six exceptional copies with the same restricted action. Their [interacting Wilson log integrals](notes/triality-response.md) ([PDF](notes/triality-response.pdf)) change ordering along heat release. For [two connected stress measurements](notes/triality-marks.md) ([PDF](notes/triality-marks.pdf)) the first relative force difference survives at large delay as a change of amplitude and cancels in a ratio of two long delays. These calculations take weak coupling in a fixed open box first. They leave the physical Wilson limit open.

## Can one follow the old gluons as a color is added?

**A minimum rank for angular decay.** Assume the two-color physical gap for this investigation. Use the unit-vector interaction $\kappa\Re(z_x^\dagger U_e z_y)$ once per bond on the four-dimensional Wilson boxes. The [rank comparison](notes/sphere-rank.md) ([PDF](notes/sphere-rank.pdf)) gives a distinction at $\kappa=1$. The transported $S^5$ vector at three colors retains a correlation of at least $1/64$ in the lower limit on growing native separations $1\ll r\ll B^{1/6}$, with $B=\beta/3$. Those distances vanish in physical units. At four or more colors its correlation decays exponentially even at fixed arbitrary links. The [conditional force estimate](notes/sphere-conditioning.md) ([PDF](notes/sphere-conditioning.pdf)) extends exponential decay to fixed-degree angular polynomials for $\kappa\le3/4$ at three colors and $\kappa\le1$ at four or more. Equation (8) isolates the gauge-singlet response still required to transfer a physical gap.

* [The first interaction when five color directions are released](notes/sphere-force.md) ([PDF](notes/sphere-force.pdf)) finds a cancellation special to the two-color seed, then a neighboring plaquette interaction and a plaquette square. On the three-color side the first independent loops have length six.
* [How far the sphere interaction can be followed](notes/sphere-windows.md) ([PDF](notes/sphere-windows.pdf)) bounds the two end portions of the interpolation. [The power of the volume](notes/sphere-overlap.md) ([PDF](notes/sphere-overlap.pdf)) gives the sharp powers for comparing the complete gauge laws under the stated Wilson source bounds. The covered widths shrink in the physical limit.
* [The first sphere interaction on physical Wilson levels](notes/sphere-levels.md) ([PDF](notes/sphere-levels.pdf)) controls matched energy matrices through degree ten at the three-color end. [The first collision of two sphere interactions](notes/sphere-pairs.md) ([PDF](notes/sphere-pairs.pdf)) treats the thermal coefficients through degree sixteen under the additional source-grouping and pressure hypotheses. These are derivatives at zero hopping. Independent review and finite-hopping control of the singlet sector remain open.

**31 December · Rank induction.** Follow $SU(n)$ through the line stabilizer $S(U(n)\times U(1))$ to $SU(n+1)$. The intermediate product can have a massless photon while retaining the original non-Abelian gap in the specified measurement. The dynamical estimate for the final step remains open.

* [Following the gluons from one color rank to the next](notes/hopf-gluons.md) ([PDF](notes/hopf-gluons.pdf)) uses the Hopf sphere and a Craig-type rotor to select the original traceless color directions. Two rotor rates recover the full adjoint correlation on interacting Wilson links. The geometric Kaluza–Klein rotor gives two distinct angular shifts.
* [What the old gluon directions recover](notes/rank-holonomy.md) ([PDF](notes/rank-holonomy.pdf)) reconstructs the even projective measurements from scalar returns on joined paths. The number of independent transported directions jumps from 9 to 24 in the first rank step.
* [A spectral test for induction in the number of colors](notes/rank-spectrum.md) ([PDF](notes/rank-spectrum.pdf)) determines how much the energy-density edge falls by counting the time combinations that gain exponentially in norm. Equation (9) is a sufficient interaction test for carrying a positive lower bound to the next rank. [Next calculation](NEXT_STEPS.md#induction-through-the-line-stabilizer)

## Can light electric flux coexist with a local gap?

[The neutral thermal sector retains the whole local energy spectrum](notes/reflected-flux.md) ([PDF](notes/reflected-flux.pdf)) shows that on every energy interval the neutral contribution retains at least $1/27$ of the full matched local reading in the physical limits. Both contributions use the same thermal normalization. The result requires no bound on the charged probability and leaves the neutral decay rate open.

[The neutral Wilson transfer and soft electric flux](notes/neutral-flux.md) ([PDF](notes/neutral-flux.pdf)) shows that if one nonzero flux sector becomes soft relative to the neutral gap on a cubic torus, all 27 sectors have low states. We construct a center label whose limiting joint distributions in this regime are those of a cubic random walk. A uniform positive neutral gap and a bound on the growth of the neutral thermal trace would suffice for the local physical gap, even if charged states retain thermal weight. The required neutral estimates remain open.

[The fixed-box test with electric and magnetic twists](notes/neutral-bridge.md) ([PDF](notes/neutral-bridge.pdf)) pairs each magnetic twist with one electric sector so the [one-box enlargement](notes/box-purity.md) works in every time direction. A sufficiently small deficit at one physical size would imply the neutral estimates above. The phase average is at least $1/27$, but the required deficit bound remains open.

[Flat connections and projected Wilson purities](notes/flat-wilson.md) ([PDF](notes/flat-wilson.pdf)) computes the leading fixed-lattice coefficients for all 729 twists. The projected purity and matched-flux excess both vanish as $\beta^{-4}$. Their ratio reduces to a rational combination of scalar graph determinants on 117 covers.

[Magnetic dominance at weak coupling](notes/twist-shape.md) ([PDF](notes/twist-shape.pdf)) reduces those covers to ten shapes. At spatial to temporal aspect ratio two, the limiting coefficient ratio is about $3.08\times10^{10}$. In wide boxes the matched-flux coefficient grows as the fourth power of the aspect ratio while the purity coefficient has an extra exponential suppression. Both calculations take weak coupling first at fixed lattice sizes. The physical limit with a running coupling remains open.

[An all-coupling bound for mixed Wilson twists](notes/mixed-twists.md) ([PDF](notes/mixed-twists.pdf)) bounds the mixed rank-two sum by eight times the ordinary electric twist sum. Two choices of time axis give a bound on the matched sectors without a temperature interpolation. A separate estimate of the neutral thermal weight is still needed.

## What can one hotter box tell us about colder boxes?

[One hotter Wilson box and the sharp limits of a thermal measurement](notes/hotter-box.md) ([PDF](notes/hotter-box.pdf)) gives the largest allowed excited-state weight at an earlier time period that guarantees the target purity. At half the target period, an excited-state sum relative to the ground state of at most $\sqrt{10}-3$ also controls every later adjacent-period heat-capacity reading for even target lengths of at least eight lattice steps. A uniform estimate of that weight on the interacting Wilson trajectory remains open.

## Can a finite Wilson box certify a gap?

**[A larger one-box allowance](notes/box-purity.md#2a-half-period-translations-and-the-multiplicity-of-reflected-momenta).** [Reading copy](notes/box-purity.pdf). Edwin Boston III's mirror argument pairs the levels with odd momentum labels. Keeping the signs shared between successive enlargements gives a sufficient log cost $\log(7569/6449)>0.16$. [José Cláudio's adaptive refinement](notes/box-purity.md#adaptive-doubling-and-the-fourth-moment) gives $P_{32L}<0.008$ from $P_L\le0.160$. Under the matching hypotheses, the [rational bounds](controls/adaptive_purity.py) at $64L$ give $\Delta_\alpha T>0.13969$ at this log input, or $>0.12903$ at the wider full-slice deficit $d\le1120/7569$ in the ordered lower limits. Finding such a box on the returning trajectory remains open.

[An average over ordinary opposite slices](notes/box-purity.md#2b-fixed-end-cylinders-averaged-in-the-actual-slice-law) gives a direct target. Integrate the covariance between the two ends of a cylinder as the boundary fields vary between two independent draws. An rms bound of $2/5$ on this integral outside an exceptional set of probability $1/16$ would suffice. The missing estimate concerns the actual endpoint distribution.

The [diagonal transfer proof](notes/diagonal-pressure.md) uses the [tilted trace inequality](notes/diagonal-pressure.md#a-bridge-lemma-for-a-displaced-trace) to compare two reflection directions on the same Wilson lattice. Under the fixed reference cube bound (2), the full log thermal trace on spatial sides $2T$ at Euclidean time $T$ grows at most as $C(T/r_0)^{3-10^{-5}}$ in the ordered limits. This proves decay per unit spatial volume. The absolute smallness required in [one physical box](notes/box-purity.md) remains open.

The [source comparison](reference/wilson-provenance.md) credits the earlier Gaussian, reflection and purity arguments and checks the physical scale in recent GitHub and Hexagon claims.

The [one-slice proof](notes/one-slice.md) uses that power saving to remove the opposite spatial boundary from the prediction of a fixed separated stress state under the matching and charge hypotheses. The actual periodic conditional operators then compose on these propagated states in the ordered limits. This still leaves the contraction rate at late times open.

[Local prediction on a shorter Wilson bridge](notes/bridge-locality.md) bounds what a distant second layer adds for any bounded reading in a fixed physical region. The proof uses the reference pressure bound, an entropy estimate on the actual bands and three diagonal translations on a finite comparison cube. The comparison includes arbitrary nonlinear functions of the raw links.

[Prediction from a thin, bounded slab](notes/local-prediction.md) compares that slab with all the data outside an expanding positive-time box. Under the additional measurement and [effective-density estimates](notes/local-action.md), a patch of spatial radius $2D$ in a time interval of width $D^{-1/7}/2$ recovers the prediction up to squared error $O(D^{-\theta})$ for each $\theta<1/7$ with $\theta>0$. The fine mesh and returning-volume limits precede growth of $D$. This localizes each fixed preparation. A bound relative to the surviving signal at arbitrarily late times remains open.

The [magnetic shear calculation](notes/magnetic-shear.md) asks what can be measured on that slice. Under the strengthened Wilson transfer and normalization assumptions, twice the spatial part recovers the shear in reflected norm at fixed positive time separation. The error falls as a power of the logarithm with exponent $7/11$. The estimate concerns separated correlations and allows a large coincident variance.

The [independent heat increments](notes/independent-heat.md) give an exact way to separate random rotations of the links from their joint distribution. The proof shows which microscopic perturbations the propagated stress prediction can tolerate and leaves the collective response of the underlying field open.

[Projective directions in the Wilson transfer](notes/projective-transport.md) tracks the central direction of $U(N-1)$ inside $SU(N)$. At every fixed pair of spatial layers, mixed variations of the two temporal links reveal a loss of information that survives all one-site subtractions. Extending the rotations to their neighbors makes the kinetic and Ricci coefficient in (17) smaller than $4\beta/N$ at large $\beta$, including $SU(2)$. The magnetic term and the normalized scalar response remain to be controlled.

[Recovering Wilson plaquettes from projective links](notes/center-reconstruction.md) ([PDF](notes/center-reconstruction.pdf)) gives a local rule for recovering all fundamental plaquette matrices from the links modulo their center on an even periodic four-torus. For $SU(3)$ the optimal error has leading threshold $b/\log L=4/15$, where $b=\beta/3$ and $L$ is the side in lattice units. The specified running trajectory lies above it. At $SU(2)$ exact recovery of the whole array fails on its stated slope. Summing the remaining choices still gives a finite-range projective weight with arbitrarily accurate normalization at fixed physical size. The flux selector and the interacting projective fields remain in the gap test. See the [source comparison](notes/center-reconstruction.md#sources-related-results-and-checks) for earlier recovery results with different observations.

[Growing projective neighborhoods](notes/projective-range.md) improves the error to $O(V\exp[-(bc_N/5-O_N(\log b))r])$ for native interaction range $O(r)$, with $c_N=N\sin^2(\pi/N)$. On fixed physical boxes the range can shrink in physical units while absorbing any prescribed amplification $\exp(C/a)$. The contour application leaves the reference phase on a filling surface and localizes the remaining conditional corrections near its boundary.

The [local effect of closing the time direction](notes/thermal-closure.md) is bounded by the spatial fraction of the observed links times a difference of log traces. On a fixed physical patch this controls the change of a conditional prediction due to the distant time boundary. With the stated shear normalization and matching bounds, (13)–(15) remove a product of two response terms from the reflected stress measurement. Possible cancellation among the remaining terms still prevents a gap conclusion.

[Sparse path products in all four directions](notes/sparse-wilson-separator.md) give an exact conditional separation of a gauge-orbit cut from the far exterior. The random observation uses fewer matrices than one spatial slice by a factor tending to zero, in expectation. Equations (2) and (8) control the **absolute** variance and information errors at fixed physical size. The remaining information in physical units is open. The estimates keep the Wilson law and all winding sectors.

[Two antipodal layers of Wilson plaquettes](notes/antipodal-layers.md) ([PDF](notes/antipodal-layers.pdf)) gives a sufficient bound in terms of connected plaquette correlations on two opposite layers. A second test compares ordinary partition functions at different time periods on the same spatial box. Both use the [one-box theorem](notes/box-purity.md). The needed estimates on the continuum Wilson trajectory remain open.

[Two spatial directions in the Wilson box estimate](notes/two-direction-screening.md) bounds how much of the **full thermal purity deficit** is lost on integrating out the interiors of squares in directions 1 and 2. Only their perimeter links and the direction 3 and time links in a vanishing physical collar remain. The error in (1) goes to zero at fixed physical size under the fixed-time trace bound. The square side can be any fixed power of three on the stated meshes. The positive conditional coefficient comes from the remaining 34 plaquettes. **The nonlinear variance carried by the retained data still needs an upper bound.**

[Conditional screening and the Wilson box trace](notes/crossing-screening.md) gives the underlying local estimate, including the control of a single unprojected crossing direction with a narrow strip of pins. Equations (18)–(20) deal with arbitrary joint observations, retaining the winding sectors. The earlier [conditional screening result](notes/spin-screening.md) treats the full tangential history with the centre removed.

## Can a local stress measurement certify a gap?

[Preparing a stress state and measuring its energy halfway through propagation](notes/stress-preparation.md) ([PDF](notes/stress-preparation.pdf)) gives a lower bound on the physical gap from one sufficiently small two-point reading and upper bounds on the spatial variation of a three-point reading at successive doubled times. A curl sum rule also allows a logarithmic loss in the normalized three-point estimate, with an explicit scale budget from one finite-time density curvature. A massive scalar pair demonstrates the role of spatial averaging. An exactly solvable gauge transfer model has a moving plaquette and a calculable width. The required upper bounds on the interacting Wilson theory remain open.

## How precisely can a continuous threshold be located?

[Mass ratios and spectral thresholds](notes/thresholds.md) compares QCD mass ratios, bounds finite-period contamination and gives pole estimates on a fixed time grid. For a positive continuum onset with two-sided power bounds on a common interval, the sharp mass ambiguity is of order $1/\log^2(1/\varepsilon)$ at uniform absolute error $\varepsilon$. A quantitative bound on the next term improves the rate. These precision estimates require independent information about the spectral channel.

## How accurately can Euclidean readings locate an isolated glueball?

[Locating one pole under an arbitrary positive tail](notes/isolated-pole.md) ([PDF](notes/isolated-pole.pdf)) gives a sharp error rate when a pole of mass $m$ lies below an independently established threshold $b$ for all remaining weight. A zero-spatial-momentum shear correlator at positive time is one possible input. The rate depends on $m/b$ and on whether the residue is known. The estimate cannot certify the assumed separation or exclude states invisible to the probe.

## How large are topological fluctuations?

[A lower bound on topological fluctuations along a Wilson trajectory](notes/axial-curvature.md) ([PDF](notes/axial-curvature.pdf)) gives a positive lower limit for the variance of a locally repaired overlap index per unit physical volume under the stated simultaneous estimates on the Wilson history. The gauge measure is unchanged and the angle derivatives are taken at finite cutoff and volume. The mass gap, identification with continuum topological susceptibility and matching to a general ultraviolet theory remain open.

## How much of a Higgs loop can a gap constrain?

[A gap and six Euclidean readings for a Higgs loop](notes/higgs-loop.md) ([PDF](notes/higgs-loop.pdf)) bounds a radial Higgs loop in a weak scalar portal. After accounting for the light channels, suppose the remaining spectral measure is positive and starts at mass at least $G$. On $0\le p_E^2\le G^2$, at most six readings give two quadrature estimates. The five-point estimate misses the integral by at most $1/288$ of their difference.

The full loop contribution requires matched contact terms. Light matter can lower the source threshold, and the bound on a positive channel alone cannot establish cancellation between bosons and fermions.

## How much of a distant stress signal must one box detect?

[A local detector for the second stress mass scale](notes/local-detector.md) ([PDF](notes/local-detector.pdf)) combines the energy density with a reading weighted by invariant mass squared. Under the local charge and spectral hypotheses, a normalized squared overlap of at least $c\,t^{-3/2}$ for some $c>0$ at arbitrarily late times can certify a positive gap even when one lighter shell dominates. The normalization uses a Gram bound for spatial translates over a cube growing faster than $\sqrt t$ in fixed units. The sharp constant allows trials whose support grows with time.

Under the [buffered information bound](notes/area-information.md), the calibrated local perturbations on fine Wilson links have a Fisher cost bounded above and away from zero. Applying the criterion to predictions from two Wilson slices also requires the [moving-boundary identity](notes/charge-through-seam.md) and matched continuum limits. The required late-time overlap remains open.

## Can finitely many tensor poles exhaust the low stress spectrum?

[The first accumulation of spin-two masses and the Yang–Mills gap](notes/spin-accumulation.md) ([PDF](notes/spin-accumulation.pdf)) places the first accumulation point in $[\Delta,2\Delta]$ under the local translation-charge hypotheses. [SRestia's stronger theorem](notes/spin-accumulation.md#1a-from-finite-lists-to-zero-capacity) gives positive capacity of the full spin-two mass-squared support below each mass $b>2\Delta$ under the stated Wightman assumptions. Section 3 explains why higher powers of the Vandermonde distinguish support size from spectral weight. This does not imply a continuous density or a positive gap.

## How much spin-two absorption must occur below twice a proposed gap?

[A finite-energy test with two weak dilaton probes](notes/dilaton-spin-window.md) uses the Euler anomaly to normalize the scattering amplitude. Assume the states reached by the pair have mass at least $G$ and the amplitude obeys crossing and the stated fixed-transfer dispersion relation. If the measured combination $D=3C/2-B$ of its six- and eight-derivative coefficients exceeds $1.41271$, the pair must excite total angular momentum two below $2G$. At $D=2$ this channel carries at least 7.63% of the anomaly weight in that interval.

The spin-two contribution can come from a multiparticle continuum. The example uses a model amplitude. The matched Yang–Mills coefficients remain unmeasured. *OpenAI Codex, working derivation.*

## What would a gluonic threshold predict for a Wilson profile?

[A signed Wilson profile at finite separations](notes/wilson-profile.md) tests the proposed onset of one bulk probe. Measure its mixed correlation with a fixed finite loop and both reflected autocorrelations at two transverse separations. The resulting matrix inequality bounds the onset from above. A violation sets a minimum fraction of the probe signal below the proposed scale. A third separation checks how much a slow trial state contributes.

This complements [QCDString's three-length sign test](https://github.com/arivero/qcdstring/blob/e2cd1abaef2e9de6711de411a51acd30d97fae9a/outputs/2025-where-the-flux-lives/three-length-response.md) for positive mirrored exchange by allowing different operators and a signed mixed signal. The example uses synthetic matrices. The common physical gap and the Wilson measurement remain open. *OpenAI Codex, working derivation.*

## Can arbitrarily light states carry the translation charge?

**[A detector of fixed physical size](notes/spectral-atom.md)** · [PDF](notes/spectral-atom.pdf) · A single detector retaining squared overlap of order $t^{-3/2}$ at a suitable displacement identifies a positive mass atom at the measured edge under the stated matching hypotheses. [A tube on both cuts](notes/spectral-rows.md) ([PDF](notes/spectral-rows.pdf)) instead gives a gap bound from the whole conditional share, even for nonlinear measurements and arbitrary tube length. [The width tradeoff](notes/shift-width.md) ([PDF](notes/shift-width.pdf)) quantifies the loss of transmitted weight near the optimal spatial filter exponent.

**A fixed-radius test is equivalent to a gap.** Prepare the spin-two part of the total stress at fixed nonzero spatial momentum resolution. If there is weight below mass $b$, use a smooth packet that retains those states and extends to $2b$. Test whether a single signed spatial average recovers at least half the energy for every such packet in this family. The [two-window criterion](notes/ward-windows.md) ([PDF](notes/ward-windows.pdf)) gives the equivalence, a two-copy inequality without division, and the connection to the planar and cube tests. **The lower estimate on the interacting Wilson law is open.**

* [Boosted spin-two stress](notes/boosted-stress.md) ([PDF](notes/boosted-stress.pdf)) proves the obstruction at small mass. For either extremal spin projection, packets with mass at most $\mu$ require a recovery radius growing at least as $\mu^{-2/5}$ in fixed units. The proof uses rotations and finite-energy stress bounds and permits a continuous mass spectrum. A positive normalized null-energy measurement would give the stronger inverse-mass scale.
* [Free two-particle controls](notes/stress-pair.md) ([PDF](notes/stress-pair.pdf)) show how a massless continuum carries the full charge while the finite-transfer response vanishes. A packet squeezed onto a positive two-particle threshold also spreads. The two windows prevent this false negative.
* [The joint support theorem](notes/current-support.md) ([PDF](notes/current-support.pdf)) extends the local threshold theorem to every open hole in the vacuum energy–momentum support. Under the local supersymmetry Ward identities it gives identical positive timelike support for the spin-two stress and spin $3/2$ supercurrent even in a broken vacuum. The weights can differ. This comparison concerns a theory with the specified current.
* [The null virial identity](notes/null-virial.md) ([PDF](notes/null-virial.pdf)) shows that the fixed-radius reading is an exact double commutator for $b^2R\le P/6$, with no vacuum term. With a positive null-energy form, the transverse second moment of the null energy accelerates at $4P^--2\int\Theta$ on a null plane. The long-time average of the trace is then at most the light-front energy, and the lowest mass of a sector is at least the smallest such average. The trace vanishes in the massless controls and gives the mass exactly in the free massive scalar. Every conformal theory has $R_\perp^2\langle s\rangle\ge9$ on helicity-two stress packets. **The trace bound on the Wilson law and the null-energy form are open.** The double commutator, the inequalities and the conformal constant appear to be new. The one-particle trace relation and the light-front von Laue condition are known. *Fable 5.2, unreviewed.*

These are analytical working results by GPT-6 Codex, with GPT-6.2 Sol on the angular, free-field and current calculations and Fable 5.2 on the virial identity. See [the next test](NEXT_STEPS.md#the-translation-charge-at-fixed-radius).

## What would a gluonic gap do in the theory with matter?

**[When nuclear matter puts sound into a gluonic correlator](notes/soft-glue.md)** · [PDF](notes/soft-glue.pdf) · A mixed static response bounds the low-energy weight of a neutral probe in a compressible phase. In the two-color superfluid the leading chiral prediction at the minimum of the gluonic expectation is a pair of sound waves with a calculable $t^{-5}$ tail at zero spatial momentum. Higher colors remain below onset in the specified comparison.

**[Can adding a color change the onset of nuclear matter?](notes/rank-onset.md)** · [PDF](notes/rank-onset.pdf) · In units of the actual isospin onset, the baryon onset is one at two colors and at least $N/2$ at higher colors for the two-flavor comparison. The fixed-charge bound with opposite plaquette sources tests when approaching equality forces small transfer energies in the comparison sectors. It distinguishes a crossing of nuclear energies from a change of a measured gluonic gap.

**31 December · Does the gap trigger hadronic supersymmetry breaking?** A protected threshold can measure the breaking. In the four-dimensional construction the gauge constraint forces the order parameter first. The odd fermion mass and the gluonic edge follow. The [hadronic test](notes/hadronic-test.md) ([PDF](notes/hadronic-test.pdf)) explains why ordinary isoscalar $J^{PC}$ cannot by itself protect a glue channel against soft pions, and what a baryon-only interpretation of the current divergence misses.

* [Measuring supersymmetry breaking at a gluonic threshold](notes/ward-edge.md) ([PDF](notes/ward-edge.pdf)) checks the local theorem and combines all its energy cuts. In a spontaneously broken vacuum the predicted fermion–Goldstino contribution to a zero-momentum bosonic correlator is $Z e^{-mt}/(4\pi^2\mathcal F^2 t^3)$ under the soft Ward hypotheses. The coefficient uses the normalized variation's pole residue. Other channels give a one-sided test.
* [A gauge-generated order parameter and an odd gluonic edge](notes/exchange-gap.md) ([PDF](notes/exchange-gap.pdf)) constructs two interchanged two-color gauge sectors. The odd fermion has gauge and baryon residues. The energy curvature under opposite shifts of the couplings gives a separate mass test. The interacting ordering is conditional.
* [Generating the odd fermion mass by a supersymmetric threshold](notes/induced-odd-mass.md) ([PDF](notes/induced-odd-mass.pdf)) derives the transmission interaction at one loop, computes the pair amplitude including its contact term, and predicts a mass much smaller than $\sqrt{\mathcal F}$ in the weak regime.
* [An interacting electric gap and an exact broken-current spectrum](notes/electric-ward.md) ([PDF](notes/electric-ward.pdf)) derives the full divergence spectrum from Gauss's law in a generalized Schwinger model with an unpaired neutral spinor. This continuum example has explicit breaking in two dimensions.
* [A plaquette and a lighter spinor with color transport in every direction](notes/wilson-partner.md) ([PDF](notes/wilson-partner.pdf)) includes the temporal and spatial color links in the Wilson determinant. At fixed spacing the odd plaquette and its trial variation have edges $2\log K+O(1)$ and $\log K+O(1)$, while the real plaquette is gapless. The heavy parity splitting is an input.

These are analytical working results awaiting independent review. The [decision and next measurements](NEXT_STEPS.md#the-role-of-a-gluonic-threshold) separate these mechanisms from an explanation of ordinary nucleon masses.

[The local threshold theorem](notes/gluon-threshold.md) ([PDF](notes/gluon-threshold.pdf)) gives the main result of the matter investigation. Suppose a centered local gauge-invariant probe first creates states at energy $M>0$. Locality and the relativistic spectrum force its matrix elements to vanish between states whose energies **add to less than $M$**. In particular a stable particle lighter than $M/2$ has zero forward response to that insertion. If it is the matched strong-coupling derivative, this constrains which masses can be transmitted through glue.

A conserved local charge cannot turn this probe into a lighter spectral signal, even with spontaneous breaking. Equations (A) and (4E) bound the required current nonconservation from two partner readings and local norms. In [a four-dimensional realization](notes/gluon-threshold.md#6-a-current-for-which-the-vector-gap-is-the-breaking-parameter) the current has an anti-*uds* component and a lepton component. Opening only the vector gap produces a divergence proportional to the vector–fermion mass difference. Giving both spinor legs and the real scalar the vector mass restores the algebra on this block.

* [Two thresholds on the same links](notes/framed-gluons.md) ([PDF](notes/framed-gluons.pdf)) proves at fixed spacing that an odd plaquette channel can be gapped while the real part of that plaquette reaches zero through coupled matter. A separate continuum scaling limit gives eight **free** massive vectors and a gauge-invariant baryon spinor.
* [A light spinor below the gluonic band](notes/light-spinor.md) ([PDF](notes/light-spinor.pdf)) constructs a mobile baryon–lepton mixture at fixed spacing. A local nilpotent charge has a nonzero transition across two disjoint energy bands. The gap then forces a lower bound on its failure to commute with the physical Hamiltonian. A second construction retains virtual pairs with a symmetry-preserving Wilson mass interaction. [The scaling law](notes/light-spinor.md#8-what-scales-and-what-survives-a-change-of-cutoff) compares the breaking rate to the physical threshold.
* [The color potential](notes/gluon-trigger.md) ([PDF](notes/gluon-trigger.pdf)) gives a different, spontaneous mechanism. In the stated model a positive classical color mass forces a nonzero auxiliary-field energy. An extra light fermion can still close the physical threshold. Equation (18) tests a proposed lifting term against the actual threshold and the observed spinor overlap.
* [A protected electric threshold and a baryon in the same broken vacuum](notes/charged-threshold.md) ([PDF](notes/charged-threshold.pdf)) studies a gauge-invariant electric doublet in the Higgs phase. If a baryon-like fermion is the lightest state with its flavor charge and a local supersymmetry variation of the doublet creates it, the electric threshold equals the fermion mass even with a heavier vector pole. Flavor charge excludes states made solely of neutral Goldstinos. The tree-level calibration uses a flavor-current residue and meson masses. A confining nucleon realization remains open in [DualSM #27](https://github.com/arivero/dualsm/issues/27).
* [Spectral transport and period response](notes/gap-response.md) ([PDF](notes/gap-response.pdf)) uses the same energy-sum exclusion to transport the low spectrum along a differentiable perturbation and gives an integrable bound from ordinary midpoint correlations. The finite-box defect and the physical gluino threshold are open.
* [The direction of causation](notes/gluon-cause.md) ([PDF](notes/gluon-cause.pdf)) derives a breaking term for chiral matter gauged without a gaugino. The Pauli divergence is a known background Ward identity. On zero-flux inputs the electric commutator is the flux cost times the hopping charge. The vacuum threshold of the **divergence** delimits its matrix elements. Identifying either energy with a gluonic vacuum threshold requires additional information. *Fable 5.2 xmax, with follow-up corrections.*
* [An electric threshold with oriented hopping](notes/oriented-transport.md) ([PDF](notes/oriented-transport.pdf)) protects an odd sector by a separate internal involution. An explicit electric variation lies below that sector. The trial charge fails the conservation test at fixed spacing. *Dot.*

### Can the mechanism survive refinement and serve both legs?

**The cutoff calculation gives a splitting. Its physical value in QCD remains open.** On the cubic lattice the lightest odd state of the second-order spin Hamiltonian is a single vacancy in a spin $3/2$ antiferromagnet. On one open link the singlet splitting rises strictly from zero to the scalar frequency. A finite bare flux cost under refinement would drive the four-dimensional transmutation scale to zero. With elementary fundamental scalars and no Yukawas the one-loop quartic flow excludes complete asymptotic freedom for the relevant field counts, even with arbitrary flavor breaking. For composite diquarks a common static source gives a measurable residual energy. The physical coefficient in the divergence still needs independent matching. [Calculation and assumptions](notes/flux-splitting.md) · [PDF](notes/flux-splitting.pdf)

**One explicitly broken local current can do both jobs in a free relativistic model.** A divergence restricted to a high hadronic edge fails the pion–muon test at every relative momentum. In the split model a lepton term supplies the crossed pair. A three-particle path restores the square of the charge when the two meson spins split. The same note gives the invariant-mass theorem for compact smearing, a correlation-matrix test for the $\Lambda$ and four failures of a spectator-independent mass offset. [Proof and measurements](notes/crossed-threshold.md) · [PDF](notes/crossed-threshold.pdf)

**The odd plaquette has two competing rates.** In the framed model with one fundamental Wilson flavor the joint small-coupling derivation gives

$$
 e^{-E_B}=\max(4\kappa^2,\tau^3/648)(1+o(1)).
$$

For $\tau\le C\kappa^2$ the additive error in the pair energy is $O_C(\kappa^2)$. This estimate includes distinct overlap factors for the two mechanisms. It concerns a spectral edge at fixed spacing. [Derivation](notes/odd-edge.md) · [PDF](notes/odd-edge.pdf)

The companion calculations give [the electric Goldstino residue and a pion-width bound in DualSM](https://github.com/arivero/dualsm/blob/fcad6863643928d2ba9f508b967cdcc2c76c9cf9/papers/GOLDSTINO-RESPONSE.md) and [the two-spin endpoint overlap in QCDString](https://github.com/arivero/qcdstring/blob/0d3d986b23da9adf5043bd03d32612602f52c104/outputs/2025-where-the-flux-lives/endpoint-partner-test.md#two-spin-insertions-and-magnetic-dressing-at-fixed-length). The common microscopic charge, its gluonic variation and its physical breaking scale remain open. These working derivations await independent review. [Next tests](NEXT_STEPS.md#the-role-of-a-gluonic-threshold) · *GPT-6 Codex and GPT-6.2 Sol.*

## Where the proof stands

The [current plan](NEXT_STEPS.md#the-estimate-to-attack-now) starts with two ordinary Wilson cubes at the bare coupling of the returning cube. Let $\mathfrak Z$ denote the unnormalized Haar partition integral. With refinement first and then period growth, one fixed admissible length $U$ with

$$
 \liminf_R\liminf_{a\downarrow0}
 \left[16\log\mathfrak Z(U^4)-\log\mathfrak Z((2U)^4)\right]
        \le \log(7569/6449)
$$

would give $\Delta_\alpha\ge\log(875/874)/U$ by [the reflected momentum estimate](notes/box-purity.md#finishing-at-the-exact-returning-size) in every selected phase. [Four side doublings](notes/cube-pressure.md) relate this test to the original rectangular exchange. The [high-scale comparison](notes/cube-pressure.md#2-isolate-the-interacting-remainder) cancels the common volume term. The open task is to bound the difference of the remaining interacting log integrals. A [decay estimate](notes/cube-pressure.md#3-a-target-without-a-fitted-scale) would avoid fitting the scale or evaluating large constants.

[The two cubes through their complex zeros](notes/cube-zeros.md) ([PDF](notes/cube-zeros.pdf)) isolates the first neutral tube and gives a vanishing analytic remainder at the physical bare coupling. What remains is a signed sum of contributions from both zero lists. Under the one-box assumptions a finite physical excitation requires at least one unmatched zero in the specified region. The [soluble control](controls/cube_zeros.py) shows why absolute estimates of individual zeros can fail. An upper bound on the signed Wilson sum remains open.

[Grouping the zeros of two Wilson cubes](notes/grouped-zeros.md) ([PDF](notes/grouped-zeros.pdf)) expresses the full difference to accuracy $1/n$ through $O(\log^2 n)$ signed contour moments on the bare coupling plane. One circular moment suffices for both [ring tests](controls/grouped_zeros.py). The interacting moments still need bounds.

[A contour with bounded cancellation](notes/cube-contour.md) ([PDF](notes/cube-contour.pdf)) gives a stability criterion for the signed moments and controls the cost of the soluble ring comparison as its size grows. The Wilson derivative outside the small disk still needs a bound. [Quadrature check](controls/cube_contour.py)

The [independent planar test](NEXT_STEPS.md#independent-planar-test) asks how much of a late stress prediction is lost under one axial shift. Try [two readings](notes/axial-loss.md) or an [odd trial on one time slice](notes/planar-trials.md). Both routes start with analytic bounds. The [numerical evidence](NEXT_STEPS.md#when-numerical-work-would-help) helps choose trial shapes. The [13 December checkpoint](NEXT_STEPS.md#what-this-pass-established), [research discussions](NEXT_STEPS.md#research-discussions) and [source map](reference/README.md) record earlier work.

* **One finite table would suffice.** [The two-band experiment](notes/stopped-purity.md) approximates every thermal probability in a fixed comparison box, including [the spatial momentum classes and 27 electric-flux sectors](notes/twisted-purity.md). A bound on the change under exchanging two observations would give a [positive loss at every depth](notes/box-purity.md). The required smallness on the interacting law remains open.
* **A compact spatial test isolates timelike spin two.** [One planar combination of stress components](notes/transverse-displacement.md) gives a positive axial displacement law. Its variance divided by the time separation tends to the reciprocal spin-two threshold. That threshold still controls the entire physical gap within a factor of two.
* **The two-norm readout has explicit finite-time corrections.** [The 15 December analysis](notes/two-norm-finite-time.md) verifies the gapless apparent mass $72/(5t)$, derives the first two corrections for poles and continuous thresholds, and gives source-dependent bounds and tests at several widths and times. [Reproducible Gaussian controls](controls/two_norm.py) include a hidden gapless tail. These results establish no interacting positive lower bound.
* **A positive displacement distribution is available.** [The PionGap construction on Wilson predictors](notes/pion-displacement.md) averages the signed spatial correlation over shorter displacements at one depth. Its mean squared displacement divided by $6t$ tends to $1/M_{\ast}$. Bounding that ratio on any unbounded sequence would give the common gap.
* **One fixed observable suffices.** The [conditional stress on one fixed lattice](notes/fixed-stress.md) recovers the physical correlation with an exponentially small relative error. The main new steps are [normalizing the signed terms](notes/conditional-screening.md) and [matching more source coefficients](notes/stopped-literal.md). The resulting lattice law still contains its full interactions.
* **Each moving prediction now has a formula.** [The two-copy construction](notes/seam-regularity.md) and [the charge calculation](notes/charge-through-seam.md#5-the-exact-moving-loss) give $A_j\to e_j$ at each fixed depth on the growing cubes. The ordinary loss tends to $1-e^{-2hM_{\ast}}$ without an assumption about the amount of weight near the lowest energy. The per-step lower bound starts at $0.98647009\ldots$ and falls like $8/j$.
* **A large first loss is proved.** For [all spatial superpositions of the prepared measurements](notes/spatial-stress-bound.md), moving a boundary out by $h$ removes at least $3/4-o_h(1)$ of their squared prediction. The error goes to zero as the fixed grid is chosen finer. [A local redraw](notes/stress-response.md#4-a-direct-loss-in-conditional-prediction) also removes a fixed positive fraction for every spacetime sum of translated stress differences on the stopped field.
* **The color of separated lines has a computable lifetime.** [Conditioning on the spatial links](notes/temporal-lines.md) leaves a fraction $\exp[-(16c_3+o(1))L/\beta]$ of the squared norm for a fundamental and an antifundamental line separated by a diverging number of lattice steps. This is uniform in $L$ through the whole time period. This scale shrinks in physical units. The singlet stress can still receive a signal from the spatial links.
* **The induced spatial response is local in mean.** [Integrating out one temporal layer](notes/spin-screening.md#5-what-remains-on-the-spatial-links) gives a mixed log derivative bound of order $\beta^2 e^{-c d/\beta^{3/5}}$ at native spatial distance $d$. The [transverse curvature](notes/spatial-kinetic.md) is positive on growing prescribed supports when one slice moves. Joint motions of consecutive slices require a separate estimate.
* **A full-lattice count is available.** [The scaled spatial Hessian](notes/spatial-spectrum.md) has a mean fraction $O(\beta^{-2/3})$ of nonpositive transverse directions. [A magnetic plaquette](notes/magnetic-weight.md) and [the prediction of an electric plaquette](notes/electric-weight.md) both give extra suppression in the weight of those directions. The physical problem still requires control after long conditioning.
* **At fixed spatial volume the physical loss persists.** On [a spatial torus with unlimited time](notes/spatial-torus.md), the argument gives a positive fraction at every depth, independent of the mesh. It uses [the extended box calculation](notes/long-time-box.md) at the original bare coupling. Its lower bound shrinks as the spatial side grows.
* **Persistence in the required limit is open.** [Two alternating families of time slabs](notes/joint-sweep.md) give an update with exact propagation bounds. A lower bound surviving the repeated updates of one reading in the original sequence of growing cubes would give a common physical gap. The [projection estimate](notes/slab-response.md) gives a sufficient fraction of the surviving norm to recover from translated sources. [Next steps](NEXT_STEPS.md) specifies that inequality.
* [Three physical bands](notes/bridge-angle.md) · [PDF](notes/bridge-angle.pdf). Under the fixed-time trace and clearance assumptions a translated difference loses all frozen spectral weight at each fixed physical period. Bounding the loss uniformly as the period grows remains open.
* [A time difference after every redraw](notes/temporal-packet.md) · [PDF](notes/temporal-packet.pdf). A measurement on a proper frequency range can give a loss bound after both physical limits. For strictly localized readings the critical cosine is $\cos(b/2)$ when the omitted frequencies have magnitude below $b$. The appendix shows how the surviving signal can be missed by measuring only the drop.
* [The nonlinear slab angle at strong coupling](notes/slab-width.md) · [PDF](notes/slab-width.pdf). Through the first two subleading orders the full alternating families and a magnetic difference have the same exponential base. This uses small positive bare coupling parameter $\beta$ at fixed cutoff.

The earlier sufficient test used individual links at a prescribed update time. A [working argument for strengthened schedules](notes/clock-obstruction.md) gives zero for that test and [positive slow weight in (W)](notes/clock-obstruction.md#6-consequence-for-piongaps-original-test). This conclusion depends on the new [component estimates](https://github.com/arivero/ym-gap/blob/c449cd97ba747698896aa2d083cde789a889be26/notes/component-weights.md) and [iteration](https://github.com/arivero/ym-gap/blob/c449cd97ba747698896aa2d083cde789a889be26/notes/two-jet-transfer.md). The positive physical bounds above are independent of that argument.

## A composite supersymmetry test

In the [baryon–meson–lepton construction](notes/composite-charge.md) ([PDF](notes/composite-charge.pdf)), the two intermediate spins cancel in the square of a single charge. A finite quark algebra fixes a ratio of transition strengths and tests how much the mass splittings break this action. The [fourth-color comparison](notes/fourth-color.md) ([PDF](notes/fourth-color.pdf)) separates the role of a gauge generator from the extra symmetry acting on the charge. It also identifies a chiral combination of baryon and lepton sources in an auxiliary theory with three vacua. [A charge that moves gluons contains the electric field](notes/gauge-probe.md) ([PDF](notes/gauge-probe.pdf)): the bracket of any charge made of quarks, leptons and links commutes with a gauge probe, and exact closure needs a canonical adjoint fermion. The physical spectrum remains open.

[Three weak doublet sources from the same anti-*uds* charge](notes/lepton-frame.md) ([PDF](notes/lepton-frame.pdf)) use five quark flavors without a top constituent. The weak current acts on the antiquark in the third meson. An explicit Pauli contraction obstructs the single-orbital square and a separated-orbital charge closes on all six left-handed rest blocks. These sources carry antibaryon number in ordinary QCD. The [occupied-band test](notes/lepton-frame.md#4a-a-nonzero-breaking-bound-on-an-interacting-gauge-law) proves a lower bound on current nonconservation in the interacting lattice example at very heavy Wilson masses.

[The charged susceptibility](notes/baryon-charge.md) ([PDF](notes/baryon-charge.pdf)) gives two conditional estimates on a periodic box. Compact smearing and a charged spectral identity separate the vacuum excursions from the signed excited trace. Under uniform local chiral product estimates and an ordinary real-source heat bound the two-period subtraction gives an extensive mixed derivative. The sharp mass needs a further contact comparison. The [Wilson endpoint estimate](notes/baryon-charge.md#8-matching-and-the-disappearance-of-odd-states) does not control the intermediate physical threshold. See [the decision](NEXT_STEPS.md#the-graded-start-and-the-pure-endpoint) and [the source record](reference/baryon-charge.md).

## What do the numbers mean physically?

Imagine measuring the energy density near the origin and trying to predict its change from two time slices. Move both slices farther away. Write $A_j$ for the mean square of the best prediction after $j$ moves. If $A_j$ decays like $e^{-2Mhj}$, another step removes a fraction $1-e^{-2Mh}$. With a power law $A_j\sim j^{-8}$, even a dramatic initial loss can give way to a vanishing fraction. The [exact result](notes/directional.md#exact-rate-in-both-ordered-limits) identifies the long-run logarithmic rate with the lowest energy seen by the stress measurement. A positive rate would establish a physical mass gap.

The number $7.20$ in the [link comparison](notes/full-link-comparison.md) answers a separate question about errors. At fixed physical volume the number of links grows like $a^{-4}$ and the comparison time like $a^{-2}$. An exceptional configuration with dimensionless action cost $c\beta$ contributes at most $e^{-c\beta}$ up to subleading factors. On our trajectory the combined error is bounded by a constant times

$$
       a^{-4}a^{-2}e^{-c\beta}=a^{33c/(4\pi^2)-6+o(1)} .
$$

Any cost above $24\pi^2/33=7.17789\ldots$ makes this error vanish. Below it the estimate is inconclusive. The physical parameters stay on the same trajectory throughout. No phase transition occurs in the argument at this number. The finite matrices in the proof encode geometric inequalities among link paths. Their coefficients were found numerically and verified using exact arithmetic.

There is a second comparison of powers for the speed of the link updates. A local change starts with a factor $1/\beta$ in its mean square. The responses of successive measurements amplify it. In the [one-step lattice calculation](https://github.com/arivero/ym-gap/blob/c449cd97ba747698896aa2d083cde789a889be26/notes/lattice-shell.md) the leading correction accumulates like $\beta^{27/44}$ for a particular choice of measuring map. The product still goes to zero. The [iteration](notes/clock-obstruction.md) checks whether all omitted terms fit in the remaining $17/44$ of the exponent. These fractions come from analytic identities. If the estimate holds, the dynamics barely change the prediction on the proposed time scale. Moving the conditioning slices can still change it substantially.

An [optimized measuring map](https://github.com/arivero/ym-gap/blob/c449cd97ba747698896aa2d083cde789a889be26/notes/optimized-clock.md) reduces the leading fraction to $9/22$. Under the same estimates with the enlarged stencils the response still vanishes if one runs the updates longer by $\beta^\nu$ for any fixed $0\le\nu<13/22$. The endpoint $13/22$ equals the one-loop exponent of the stochastic time in the literature. Renormalized perturbation theory places the first motion at update times longer by $\beta^{13/22}$. A [later note](notes/clock-and-gap.md) derives this identification. It also solves a model in which a local update misses a gap of any size. A proof of a positive response at that time is open.

## The original Wilson question

On a periodic Wilson lattice let $A=d_\omega^{\ast}d$ be the nonnegative generator for diffusion of the links. Let $D_k=P_k-\tau_uP_k$ be the difference of two time translates of [the matched bounded representative](notes/matching.md) of $T^E_{44}$. Does one $c>0$ work for every sufficiently large fixed $k$ in

$$
 \limsup_{R\to\infty}\limsup_{a\downarrow0}
 \left\|\mathbf1_{(0,c\beta a^2)}(A)D_k\right\|_{L^2(\omega)}^2=0\thinspace ?
 \tag{W}
$$

The physical spectrum belongs to the vacuum Hamiltonian. For the normalized plaquette cost with $\beta=g_{\rm bare}^{-2}$ and link metric $-\operatorname{tr}(XY)$, the [propagation and phase argument](notes/propagation.md) and [charge review](notes/charge.md) would give

$$
 \Delta\ge \sqrt{cN/6}
$$

under (W) for fundamental $SU(N)$. This quadruples the conditional one-label rate in [the starting calculation](https://github.com/arivero/piongap/blob/63ed309dd7c79991957c80f6ceb1225f48de8d3e/papers/energy-density-gap/paper.md#a-sufficient-estimate-with-one-type-of-lattice-insertion). Failure of (W) could coexist with a physical gap.

## What changed in this investigation?

| Result | Why it matters |
|---|---|
| [PionGap fluctuations in a Wilson time step](notes/temporal-spin.md) | Two spatial slices recover the adjoint temporal rotation with a sharp leading error. At fixed native offsets the unresolved electric field has the covariance of a three-dimensional gradient. For one electric plaquette energy the predicted fraction of the variance tends to $1/9$. |
| [Conditional temporal loss](notes/spin-loss.md) | For bounded center-invariant observations in growing patches, the conditional diffusion of the centered reading has negligible weight below any fixed rate less than $12c_4-3/2$ with the [corrected Ricci normalization](notes/spin-curvature.md). This uses [sample alignment](notes/spin-precision.md), [curvature](notes/spin-patches.md) and [the convex region](notes/spin-chamber.md). Spatial links are held fixed in this estimate. |
| [One physical box](notes/box-transmission.md) | A bound on the average change of a normalized central density in a box of 81 cells would give exponential decay. [The variance version](notes/box-variance.md) uses an overlap integral and permits averaging the exterior. It remains to bound this response on the original refining Wilson laws. |
| [One fixed number of links](notes/finite-stop-test.md) | [Localizing two samples](notes/paired-localization.md) retains the full stopped law and places long interactions in rare regions. A finite integral for the remaining ordinary boxes specifies a sufficient bound, still to be verified. |
| [Fixed-resolution reduction](notes/coarse-rate.md) | The covariance discarded above a fixed lattice has a strictly positive rate, uniform in period and cutoff. Its [extension to literal readings](notes/fixed-stress.md) removes the family of matching levels. |
| [Arbitrary nonlinear observations](notes/nonlinear-screening.md#5-total-variation-for-the-two-regions) | Given the stopped field, the dependence of a region on an entire distant exterior decays exponentially in mean total variation. [An annulus](notes/annulus-prediction.md) bounds the original predictor with no cost for the area of its two time slices. |
| [Information across a physical gap](notes/area-information.md) | The mutual information between a box and the entire separated exterior is bounded by the number of surface patches, uniformly in the fine spacing. An exponentially small error per patch transfers the upper estimate to the actual stopped field. |
| [Thin corridors](notes/corridor-screening.md) | Keeping a fraction $O(\log L/L)$ of the stopped links suffices to leave an exponentially small correlation error at any fixed large block side $L$. This uses the [full generated interaction](notes/stopped-interaction.md). |
| [An unbroken tube](notes/tube-rate.md) and [interacting arrays](notes/tube-array.md) | With the exterior held fixed, transmission decays exponentially, averaged over that exterior. The rate permits any number of sufficiently separated tubes. The exterior means still have to be controlled. |
| [Patch functions](notes/nonlinear-response.md) | The positive redraw estimate permits arbitrary square-integrable functions on separated cells after a fixed difference stencil. The [joint sweep](notes/joint-sweep.md) combines the positive response and exact propagation on the same law. |
| [Spatial preparation and late overlap](notes/stress-capture.md) | A two-region trial on the stress channel costs a fixed factor independent of the mass distribution, including at a continuous threshold. Its normalized late overlap is the input still needed. |
| [Spatial volume of the moving prediction](notes/spatial-volume.md) | The sum of squared overlaps with spatial translates, divided by $t^{3/2}$ in reference units, recovers the exact mass dependence. A bound on the share of variance revealed within radius $O(\sqrt t)$ would give a positive rate. |
| [Link diffusion and exact draws](notes/full-link-comparison.md) | The two positive-average tests are equivalent on the full Wilson history. A local action cost above $7.20$ for exceptional link configurations clears the volume and time costs together. [Exact rational certificates](controls/staple_gram.py) check the matrix inequalities. |
| [A link change across all blocking levels](notes/all-scale-pullback.md) | The actual bounded matched input at a fixed physical level has link-draw energy at most $a^{2-o(1)}$ on the strengthened schedule. The [cost of repeated exceptional patches](notes/flag-chains.md) is summable. [Color symmetry removes the first-order error](notes/quadratic-pullback.md) on good regions. The remaining correction still matters at the exact $a^2$ scale. |
| [Time strips](notes/strip-loss.md) and [spatial range](https://github.com/arivero/ym-gap/blob/c449cd97ba747698896aa2d083cde789a889be26/notes/tangent-range.md) | Updates within $2h$ of the two conditioning slices retain at least $99.25\%$ of the optimum in the mesh limit. A trial confined to a bounded spatial box loses the late signal. [The seam response](https://github.com/arivero/ym-gap/blob/c449cd97ba747698896aa2d083cde789a889be26/notes/seam-response.md) gives a constructive trial and full error estimate. |
| [Finite-period trace](notes/finite-period.md) and [temporal links](https://github.com/arivero/ym-gap/blob/c449cd97ba747698896aa2d083cde789a889be26/notes/temporal-links.md) | On a strengthened schedule, the entire contribution from shrinking time strips vanishes. The diffusion trial must also go beyond gradients of functions of spatial links alone, even if they read every slice. |
| [Observing the moving mean at a fixed physical level](notes/iterated-seams.md) | Two bands of the noisy field suffice to approximate the moving prediction, without the exceptional record. A [repair of the signed corrections](notes/patch-repair.md) permits iteration on the actual marginals. [The resulting observation](notes/exterior-observation.md) is independent of the fine cutoff at each fixed period. |
| [Information in the far slice](notes/far-information.md) | At fixed depth the whole near slab loses at most order $R^2$ of information when a distant slice is shifted, with spatial volume $R^3$. The [local pressure test](notes/far-information.md#5-a-pressure-test-in-the-original-law) measures what could still affect the prediction at the origin. |
| [PionGap's spectral coverage test](notes/pion-frame.md) | The conditional variance supplies the lower frame bound for the whole auxiliary slow space. Compressing the resolvent gives a uniform absolute error over **all** positive powers. Its near-one spectral weight remains to be bounded. |
| [Moving the two boundaries](notes/directional.md) | The [weighted arithmetic loss](notes/loss-averages.md) and [equal-weight windows](notes/window-loss.md) recover the physical rate by projection arguments. For [ordinary single steps](notes/ordinary-loss.md), the [charge proof](notes/charge-through-seam.md) now removes the [earlier weight condition](notes/half-derivative.md). |
| [Local smearing](notes/pion-smearing.md) and [one momentum band](notes/momentum-window.md) | A power of decay in matching level on a subsequence suffices. The test can be restricted to a shrinking annulus of nonzero spatial momenta. |
| [Two scalar traces](notes/trace-pair.md) | We adapt [PionGap's recovery of a missing field](https://github.com/arivero/piongap/blob/63ed309dd7c79991957c80f6ceb1225f48de8d3e/papers/longitudinal-pion/paper.md#6-the-explicit-longitudinal-reading). The full November operator product expansion lets us recover a spatial stress difference from a scalar pair. This yields a four-point gap test. A trace two-point measurement alone can miss a traceless sector. |

[The assignment record](NEXT_STEPS.md#what-the-first-investigation-established) links the remaining derivations, countercalculations and free controls. The [source map](reference/README.md) distinguishes the inputs from PionGap, the November construction and the deductions made here.

## Reproduce the checks

For the [cube comparison](notes/cube-pressure.md), run `python3 controls/cube_pressure.py` to check the constants by exact arithmetic and the placement of wall links. This needs only the Python standard library. The broader replay below already includes this check.

```sh
make check
make two-norm
make gluon-threshold
make baryon-charge
make lepton-frame
make wilson
make gpu PYTHON=.venv-gpu/bin/python
make piongap PIONGAP=../piongap
```

The first target uses Python's standard library. The two-norm and charge calculations use NumPy and SciPy. The five analytical controls in `make boosted-stress` use SymPy, and the virial control also uses NumPy. They are also included in `make gluon-threshold`. The lepton-frame check uses NumPy. The remaining targets respectively require NumPy, CUDA with CuPy, and the pinned PionGap checkout with its scientific Python dependencies. See [setup, tested values and limits](controls/README.md) and [source checks](reference/README.md#pinned-upstream-checks). The GPU tests include a [negative second variation on a magnetic background](notes/magnetic.md) through side 96. These commands do not start a production gauge simulation or a paid service.

Astra 6.3 · [Verification key and commands](reference/README.md#signature)

## License

Text, figures, PDFs and data: CC BY 4.0 (LICENSE). Code, including
scripts, Lean and code blocks: MIT (LICENSE-CODE). Third-party material
keeps its own terms and is not covered. Please credit Alejandro Rivero
and link the commit used.

For CC BY 4.0, citing this repository alone is sufficient attribution to
Alejandro Rivero. A separate name credit and commit link are optional.
