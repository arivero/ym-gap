# Tests that separate the questions

All paths below start at the repository root. The [experiment specification](../NEXT_STEPS.md#fix-the-experiment-once) sets the notation. These small calculations check formulas and expose false inferences. They provide no sample of an interacting continuum Wilson law.

## Baryon and lepton charges

The [Fock-space check](composite_charge.py) implements the quark annihilators with the canonical fermion signs. It checks the three-quark Gram matrix, the nilpotence obstruction, the full rest brackets on three eight-state subspaces, the central extension and the resolved spin strengths. It also reproduces the mass comparison in the [composite charge note](../notes/composite-charge.md). The [fourth-color check](fourth_color.py) covers charge assignments, the Schur determinant, sextet contractions, the three holomorphic roots and the proton-decay conversion in the [comparison model](../notes/fourth-color.md). Both use the standard library. Run `make charge-pdfs` with Pandoc and pdfLaTeX to rebuild the reading copies.

Run `make baryon-charge` with NumPy and SciPy for [the graded box](../notes/baryon-charge.md). The [script](baryon_charge.py) encloses the reference margin with rational arithmetic, tests a mixed-action path and resolves the graded mixed derivative in a two-pole matrix model. It checks the real-mass projector derivative, the contact commutator, the ordinary charge-coverage bound and an explicit light pole with unscaled susceptibility of order $T^6$. Noncommuting constant links test the winding cancellation for both Wilson color representations. These finite checks leave the local and thermal hypotheses of the continuum estimates open.

Run `make lepton-frame` with NumPy for [the lepton candidate](../notes/lepton-frame.md). The [exterior-algebra calculation](lepton_frame.py) checks the exchange coefficients and the square for mixed anti-up modes, both repairs, all six left-handed weak blocks and their adjoint actions. It checks the color kinetic identity and uses rational logarithm bounds for the two interacting lattice examples of (23). The finite spinor calculation includes no elementary lepton modes.

## Creation thresholds and the current

Run `make gluon-threshold` with NumPy, SciPy and SymPy. The scripts cover different operations.

* [gluon_threshold.py](gluon_threshold.py) checks free-field support, a two-pole mass derivative, the inverse-time kernel, the Euclidean witness with imperfect overlap and both ordered resolvents. Gamma matrices in a chiral basis test the two mass-split divergences and the full equal-mass charge anticommutator in three frames. [Local theorem and current](../notes/gluon-threshold.md)
* [gluon_trigger.py](gluon_trigger.py) differentiates the matrix superpotential and scalar potential, compares all 52 real scalar, 34 Weyl and eight vector modes, tests the gauge directions, and inverts the lowest odd mass for the baryon lifting term. The background samples supplement the analytical global proof. [Color model](../notes/gluon-trigger.md)
* [framed_gluons.py](framed_gluons.py) checks the conditional row sums, the sign of the three-frequency test and its lower constant with rational arithmetic. A small torus with noncommuting links checks the two-column color frame, Wilson spinor and free scaling factors. [Two gluonic thresholds](../notes/framed-gluons.md)
* [light_spinor.py](light_spinor.py) encloses the interaction, high-energy and spatial propagation errors by rational inequalities. A separate finite rotor checks the inverse moment, the nilpotent bracket and the transfer to a mobile probe. [Light-spinor bound](../notes/light-spinor.md)
* [wilson_spinor.py](wilson_spinor.py) checks the Wilson sea application of [the local response](../notes/light-spinor.md#7-a-test-including-virtual-pairs). It tests the determinant and compares an antiperiodic sum with the analytic propagator. Optional `.venv-gpu/bin/python -B controls/wilson_spinor.py --compare-gpu` reports CPU and synchronized GPU times for this same sum using NumPy and CuPy. No timing is a premise of the proof.
* [gluon_cause.py](gluon_cause.py) implements the charge and Hamiltonian of [the cause note, (6)](../notes/gluon-cause.md#2-a-breaking-term-derived-from-gauging) on a Fock space with noncommuting Hermitian matrices and tests the four identities (7) from the definitions. It checks the positivity (10), the link identity behind (9) for $SU(2)$ and $SU(3)$, the block structure behind (22)–(23) on a periodic lattice with random links, the two-level relation (1), the time kernel by a series independent of the first script, the Jost–Lehmann–Dyson envelope (0) by maximizing over admissible hyperboloids, the row sum (19)–(20), the pair coefficient (20c) and the mass table (16). The coefficient is obtained from the determinant on a graph of two plaquettes joined by a line, with the spin traces, the displaced plaquettes and the $SU(3)$ moments tested separately. Written by an Opus 5.5 subagent to a specification by Fable 5.2 xmax.
* [oriented_transport.py](oriented_transport.py) checks the Wilson transfer with an internal involution, the seam sign, orientation and electric moments in [Dot’s construction](../notes/oriented-transport.md).
* [flux_splitting.py](flux_splitting.py) builds the two singlet sectors from fermion occupations. Exact polynomial root isolation certifies the derivative sign in [the one-link interpolation](../notes/flux-splitting.md). It requires SymPy.
* [crossed_threshold.py](crossed_threshold.py) uses the Weyl modes to verify the divergence, the signs of both time orderings in [the two-leg current](../notes/crossed-threshold.md) and four centroid comparisons.
* [odd_edge.py](odd_edge.py) checks the minimal transfer factors, frame overlap, Wilson traces, mixed coefficient and row bounds in [the joint expansion](../notes/odd-edge.md).
* [gap_response.py](gap_response.py) tests a moving low eigenspace, a degenerate thermal spectrum, positive variation with two turns, the midpoint filters and the matching projection. It uses rational enclosures for the free eight-vector crossing. [Spectral transport and the box](../notes/gap-response.md)

The programs run without external ensembles. They give no numerical estimate of the gluonic lower edge in physical QCD. Use `make charge-pdfs` with Pandoc and pdfLaTeX to regenerate the reading copies.

## Two cubes

Run `python3 controls/cube_pressure.py` for the [two-cube argument](../notes/cube-pressure.md). It checks the four doubling weights, encloses the growth constants with the rational logarithm bounds from [box_purity.py](box_purity.py), and checks the tangential wall assignments on cells of sides two and three. It uses no link samples. The interacting log integral is still unknown. The [planar trial comparison](../notes/planar-trials.md) uses an analytic Gaussian integral.

## Spectral controls

```sh
make check
```

[The script](spectrum.py) checks the resolvent interval, the recurrence with an error term, the residual estimate and the conversion from lattice distance to physical rate. Two examples make the limit order observable.

* Add weight $10^{-16}$ at $x=10^{-4}$ to a unit atom at $x=1$. The eighth root of $F_8$ still reads 0.500000. The 256th root is about 0.865878. An arbitrarily small amount of surviving weight can change the limiting threshold.
* For $\nu_R=\delta_1+R^{-2}\delta_{R^{-2}}$, take $R\to\infty$ at fixed depth first. The subsequent root limit is $1/2$. Reversing the limits gives $1$. A condition on the smallest eigenvalue of each torus can discard a valid limiting estimate.

[pion_frame.py](pion_frame.py) checks the [lower frame and relative Schur bounds](../notes/pion-frame.md) on an exact two-rate model. The least tested slow eigenvalue is $10^{-8}$ and the largest sampled power is $2^{40}$. A separate invisible direction tests why a small residual alone is insufficient.

[shifted_solve.py](shifted_solve.py) checks the [shifted-solve bound on slow weight](../notes/shifted-solve.md) of issue 18. A synthetic spectrum reproduces $(4/9)^{12}=5.94\times10^{-5}$ and shows that a slow weight of $10^{-12}$ is certified only as $1.7\times10^{-8}$. For compact $U(1)$ on a periodic ladder of two plaquettes it diagonalizes link diffusion on the plaquette angles. The lowest rate seen by the exchange difference of the two plaquette energies is 3.17460 at $\beta=8$ and 3.33073 at $\beta=16$, tending to $2\sqrt3$, with weights $1.33\times10^{-3}$ and $1.64\times10^{-9}$. With 144 Wilson words and threshold 2 the least certified slow weight is $1.4\times10^{-7}$ at $\beta=1$ and $7.3\times10^{-4}$ at $\beta=8$, where the true value is zero. This calibrates the certificate at the lattice scale. It gives no residual estimate for the matched four-dimensional source.

### A whole band can survive the time difference

Take a one-dimensional periodic Gaussian chain as a control with physical period $R$. Write $p=2\pi n/R$ and $x_p=m^2+4a^{-2}\sin^2(pa/2)$. In independent unit-variance Fourier coordinates take diffusion rate $x_p$ on each linear mode. Normalize the field so its covariance has weight $1/(R x_p)$ per frequency. Fix the constant mode to zero for the massless case. This is the linear Gaussian control in reference units. For the increment across $u$ the weight below $b$ is

$$
\frac1R\sum_{0<x_p<b}\frac{4\sin^2(pu/2)}{x_p}.
$$

With $u=1$ and $b=1/4$ this is zero for $m=1$. For $m=0$ the first nonzero pair contributes only about $2/R$. The entire sum converges, as $a\downarrow0$ and then $R\to\infty$, to the positive integral $\pi^{-1}\int_0^{1/2}4\sin^2(p/2)p^{-2}dp$. Every sufficiently small positive threshold retains some weight in the massless case.

| Period | Weight at $a=1/32$ | First pair only |
|---:|---:|---:|
| 32 | 0.124001 | 0.062300 |
| 128 | 0.155050 | 0.015622 |
| 512 | 0.155171 | 0.003906 |
| 2,048 | 0.157114 | 0.000977 |

This linear example tests the spectral logic. The Yang–Mills observable is a matched composite operator in a different probability space.

The [normalized band trial](../notes/band-trial.md) uses just $1/8\le |p|\le1/4$. For $R=2048$ and $a=1/32$ its two-moment lower bound on the full slow weight is 0.031838. Independent quadrature of the massless continuum expression gives 0.03161304. At mass one the bound is zero. The script checks normalization, the trial energy and the signed combination of moments directly against the modes.

### A bounded four-dimensional curvature reading

[maxwell.py](maxwell.py) checks the [free stress calculation](../notes/maxwell.md) using the projector on curvature planes, then compares grouped Fourier shell sums with a direct sum over pairs of four-momenta. For $N=3,u=1,\rho=0.1$, the ratio of the massless quadratic slow weight to $8(3c)^5/(40960\pi^4)$ is 0.963817 at $(c,R)=(1/4,203)$ and 0.996925 at $(1/256,1625)$. These sums use the fine-mesh limit at each period. They test a small-window coefficient, with no inference about simultaneous limits on the interacting history.

For rate-one Gaussian redraws the scaled correction to a sum of independent slot generators has norm 0.008008, 0.002093, 0.000529 and 0.000133 on a massless transverse cosine pair at 8, 16, 32 and 64 sites per side on a torus of period four. This tests the refinement power in the proof for exact redraws.

## Conditional update controls

[temporal_spin.py](temporal_spin.py) checks the [temporal spin calculation](../notes/temporal-spin.md). The spatial return integral gives $c_3=0.252731009859\ldots$ and the coefficient $144c_3=36.39326542\ldots$. Direct four-dimensional Fourier summation and a reduced integral agree on the calibration $c_*=4.72414733\ldots$. Independent random noncommuting matrices test the conditional force, the Casimir subtraction and the energy of a row of the covariant inverse. No ensemble fit enters these values.

[temporal_lines.py](temporal_lines.py) checks the [prediction of long temporal lines](../notes/temporal-lines.md) with the same basis. It gives the coefficients $18c_3=4.549158177\ldots$ and $16c_3=4.043696157\ldots$ for an adjoint and a separated fundamental pair. The product test uses noncommuting matrices. An independent enumeration checks every length on full-rank and singular transfer rings with an indefinite marked kernel.

[spin_screening.py](spin_screening.py) computes the [induced spatial forces](../notes/spin-screening.md#5-what-remains-on-the-spatial-links) on a six-site ring. It differentiates the whole log integral and separately computes the conditional covariance including the coincident-bond correction. The nine-point spin quadrature respects the common center. A second calculation on a spatial cube checks the [midpoint transport and transverse spaces](../notes/spatial-kinetic.md#4-both-slices-free) by direct matrix assembly. These checks do not test the asymptotic range.

[zero_mode_stiffness.py](zero_mode_stiffness.py) tests the [stiffness formula (2)](../notes/line-lifetime.md#3-a-screening-mass) for the eight soft modes of one temporal layer. On a $4^3$ lattice it finds the exact minimizer for random backgrounds, forms the exact Hessian and reduces it to the constant modes. The transverse two-slice commutator formula agrees to relative order $s$. The same formula with the average connection, or without the transverse projection, misses by a third or more. The backgrounds are random test fields with no Boltzmann weight.

[line_lifetime_table.py](line_lifetime_table.py) tabulates the [stored output](data/line_lifetime) of the [two-copy simulation](#two-copy-simulation-of-temporal-lines) for the [line-lifetime note](../notes/line-lifetime.md). It forms jackknife errors over replicas, compares the adjoint rate with $18G(N,\mu^2)$ at $\mu^2=36(c_4-\tfrac18)/\beta$, fits the screening mass to the connected pair correlation and lists the order parameter of the conditional measure against $\beta$. It runs no simulation. Its assertions concern Casimir ratios, uniformity in the line length, the electric fraction and the fitted mass on the lattices where the zero-momentum modes of the torus are negligible.

[slice_flow_table.py](slice_flow_table.py) tabulates the [stored output](data/slice_flow) of the [flowed one-slice source](#spatial-flow-of-one-time-slice) for the [slice-flow note](../notes/slice-flow.md). From jackknife errors over replicas it forms $t^2\langle e\rangle$, $t^{5/2}\chi$ and the normalised correlation $\rho(\tau)$ of the slice-summed magnetic energy at fixed $t/L^2$ on each lattice, with the lowest-order lattice values beside them, cosh effective masses, and extrapolations in $1/N^2$. Its Table 4 is the least weight that any positive spectral measure compatible with the measured $\rho(\tau)$ can place in an energy band. Each number there is the value of a dual certificate, a combination of the kernels $\kappa_\tau$ lying below the indicator of the band, and the script checks that inequality on a fine grid. That table needs SciPy and is skipped without it. Table 4c bounds the weight below an energy from above by the monotonicity of $\kappa_\tau$. Tables 7 and 8 fit a single level and bracket the weight of the lowest level between published glueball levels, which enter as the constants `REF_LEVELS`. Table 9 compares boxes of different size at one coupling, from the runs in the `volume` subdirectory, and Tables 10 and 10b list the flow times of one lattice from the `flowtime` subdirectory, with the lowest-order values and the largest weight that positivity allows below $1/a$. The assertions cover the weak-coupling calibration against lowest order, three synthetic measures with known band weights, the certificates, and six properties of the stored production family: the band weights of the flowed and unflowed sources, the continuum extrapolation of the variance, the growth of the unflowed variance, the level brackets and the plaquettes against published values. Four more cover the box scan: equal variance per site and equal correlation at one lattice step in the three boxes, the fitted level against the published one, and the fall of the lowest-order level with the box. Three cover the scan of the flow time: agreement of two runs at a shared flow time, the bound on the weight below $1/a$ against lowest order at the longest flow, and the rise of the first-moment bound where the lowest-order one falls. The script runs no simulation and proves nothing about the continuum theory.

[spatial_spectrum.py](spatial_spectrum.py) assembles the spatial gradient and all four shifts on two noncommuting $SU(3)$ arrays. It checks the [covariant curl identity and polarization count](../notes/spatial-spectrum.md), including the correction from the missing longitudinal block. The finite arrays serve as algebraic tests.

[magnetic_weight.py](magnetic_weight.py) compares the [magnetic force](../notes/magnetic-weight.md) with finite differences on noncommuting $SU(3)$ matrices. Sixteen walk moments on a periodic grid agree with the Fourier formula. Direct heat quadrature gives the limiting regularized inverse moments $1/8$ and $c_4/8=0.0193666738\ldots$.

[electric_weight.py](electric_weight.py) differentiates a normalized three-site spin sum to check the [prediction gradient](../notes/electric-weight.md#1-differentiating-a-full-conditional-mean). It verifies both the direct derivative and the covariance correction, then checks the longitudinal remainder and four scalar heat weights on a momentum grid. The quadrature tests finite identities. The infinite-volume comparison is analytic.

The script also checks [the midpoint square](../notes/spin-curvature.md) for noncommuting directions and integrates the transverse midpoint covariance separately. Its contribution is $1.10920068\ldots$ and the resulting curvature coefficient is $12c_4=1.85920068\ldots$.

The [spin coordinate calculation](../notes/spin-chamber.md#3-the-hessian-in-these-coordinates) is tested by expanding two noncommuting matrix exponentials through second order in the tangent. The test compares the exact bond Hessian in log coordinates with the midpoint square and both electric terms, at two signs of the small-field parameter.

[far_information.py](far_information.py) checks the [longer-arc change of law](../notes/seam-regularity.md#2-a-fourth-moment-comparison-on-the-original-law) against direct endpoint conditioning on a two-state ring at eight displacements. It uses exact arithmetic for that comparison, for [the two-sided charge extrapolation](../notes/charge-through-seam.md#4-equating-the-two-sides) through order 24, and for the per-step lower bound from the null shell. These tests cover the finite identities. The spectral and regularity estimates are analytic.

[box_purity.py](box_purity.py) encloses the two [one-box rate constants](../notes/box-purity.md#2-a-rate-as-a-function-of-one-measured-number) by rational arithmetic. It checks the [cycle and band estimates](../notes/stopped-purity.md) on two-state rings with nonconstant Perron vector, three eigenvalue ratios, three widths and cycles of length two, three and five. The tests use artificial spectra. The physical Wilson table remains to be bounded.

[twisted_purity.py](twisted_purity.py) checks [twisted cycles](../notes/twisted-purity.md) on three-state rings, including a twist with a small trace. Separate tables with two orbits of size 27 test the relation between the orbit deficit and a single twist. The margin for the two sufficient inequalities is checked with rational arithmetic.

[box_thermal.py](box_thermal.py) estimates the [one-box deficit in thermal units](../notes/box-thermal.md) for pure $SU(3)$ from published continuum data: the lattice pressure below $T_c$, twenty glueball masses in units of the string tension, and Nambu–Goto closed strings for the 26 flux sectors. The deficit equals $1-e^{-16\hat p}$ with $\hat p$ the integral-method pressure at aspect ratio two. On these inputs $d\le1/20$ holds for temperatures up to $0.7326\ T_c$, where the time extent is $2.112/\sqrt\sigma$ and the flux sectors carry weight 0.0087 against 0.0172 for the bulk. The split targets hold up to $0.6398\ T_c$. These are estimates from external data and a string model. They certify no entry of the table on the returning family.

The [signed screening check](conditional_screening.py) compares a direct sum over disjoint labels with the [connected two-copy expression](../notes/conditional-screening.md#4-cancellation-between-the-two-copies). It uses exact fractions for all sixteen choices of four groups, including a group without flags that changes some weights, two flags in the same group, a shared exclusion site and marked alternatives. It tests both a conditional covariance and a difference of means. The decay rate needs the separate geometric and probability estimates in that note.

The same script checks the [two interface ratios](../notes/stopped-interaction.md#4-a-ratio-with-all-untouched-groups-in-the-denominator-field) by enumerating the connected terms and all partitions of the selected groups. Two independent crossings contribute a nonzero product. All untouched groups use the denominator assignment, including when the ratio is reversed.

The [corridor check](corridor_signs.py) tests the exchange-sign identity with a shared observed variable, three cores, a distant set and a four-variable interaction. It compares with direct enumeration for both observed values and checks the signs when two disconnected components can both connect the input sets in [the large-set comparison](../notes/stopped-interaction.md#3-exchanging-two-large-sets-of-links). These checks use exact rational arithmetic.

The [folded tube control](tube_rate.py) tests the [positive interval expansion](../notes/tube-rate.md#3-positive-interval-expansion-of-the-sign-law) on a sign law with strong nearest couplings and a four-sign term. It uses the squared law so that the symmetrized products are rational. Each cut cancels separately in the numerator. The original, unsquared statement follows from the real exponential identity in the proof.

[box_transmission.py](box_transmission.py) checks the [fixed-box criterion](../notes/box-transmission.md) on the 55 symmetry classes of the allowed four-dimensional steps by integer inequalities. It checks the conditional coupling for all partial neighbor observations in a three-state chain by exact fractions. It also enumerates the 324 possible outgoing positions and tests [the variance and overlap formulas](../notes/box-variance.md). It does not evaluate the Wilson integral in (1).

[infrared.py](infrared.py) checks the [spatial volume coefficient](../notes/spatial-volume.md) by integrating in position space and independently taking the momentum norm of single-shell distributions. The two representations of the positive-mass limit use different radial variables. The zero-mass check tests the cubic upper power on a null shell.

[pion_displacement.py](pion_displacement.py) computes the [positive spatial average](../notes/pion-displacement.md) both from the signed spatial response and by a separate proper-time integral. In units $u=1$, a shell of mass $0.8$ at $t=2$, $r=1.5$ gives a signed response of $-0.04334$ and an average of $0.28302$. The second-moment checks include three positive masses, a null atom and a continuous mass distribution reaching zero.

[transverse_displacement.py](transverse_displacement.py) checks the [planar spin-two measurement](../notes/transverse-displacement.md). It contracts both tensor projectors exactly, compares the oscillatory axial transform with the positive radial integral, and integrates that kernel to check the susceptibility, second moment and a nonzero frequency. The shell checks use analytic examples.

[log_clock.py](log_clock.py) uses the fundamental color matrices in [the transverse Gaussian shell calculation](../notes/log-clock.md). With the optimized quadratic response, zero transverse correction and opposite transverse correction, the relative costs are $9/22$, $27/44$ and $27/22$. This checks the sign and multiplicity of the covariance term. The response of the full interacting Wilson chain has not been evaluated by this calculation.

[pullback.py](pullback.py) checks two identities used in the [full measurement chain](../notes/all-scale-pullback.md). A cyclic noise law tests the zero-mass signed difference after matching the good draws. A gas of overlapping supports with signed weights tests the [one-marker conversion](../notes/flag-chains.md) by reconstructing all 19 allowed selections, including a forced replacement with a zero vacuum coefficient allowed on its new label.

[parallel_loss.py](parallel_loss.py) tests the [eight-projection construction](../notes/parallel-loss.md) on a biased eight-spin ring by summing the geometric distribution of update counts and separately iterating the reflections on eight copies. At shift 1 the geometric loss is 0.38676530 and the degree-12 result is 0.38666759. The maximum permitted relative error there is 0.000488.

[temporal_links.py](temporal_links.py), run by `make wilson`, checks the [two-link obstruction](../notes/temporal-links.md). For coincident frames the contribution linear in both noises has rank eight on sixteen real variations. With the quadratic terms included, the projected mixed-map matrix has squared singular values $5/3$ and $3$, each eightfold. The script also checks nine noncommuting examples, a plaquette pair with no common invariant adjoint vector and all 24 coefficient directions of the [missing-layer test](../notes/missing-layer.md).

[seam_response.py](seam_response.py) checks the [pinned strip comparison](../notes/strip-loss.md) on Gaussian rings and the [boundary-force correction](../notes/seam-response.md) on two conditional circles. The nonlinear quotient rises from 0.454204 to 0.507453 by extending the tangent. The separate full solve gives 0.521828 inside the predicted interval. Both Fourier residual coefficient sums are below $10^{-13}$ in floating point.

[tangent_range.py](tangent_range.py) checks the [flat block norm](../notes/sharp-pullback.md) and optimizes a [translated family of tangents](../notes/tangent-range.md) in a Gaussian model. At depth 512 and mass 0.6 a single spatial site gives 0.005105. The translated family gives 0.357080, within $10^{-7}$ of the full optimum. At zero mass even that optimum falls to 0.001238.

[loss_averages.py](loss_averages.py) tests the [weighted arithmetic loss](../notes/loss-averages.md) on projections with losses only immediately before perfect squares. At depth 65,536 the unweighted average is 0.00390 and the weighted one is 0.62970, approaching $1-e^{-1}$. A separate positive integral checks the spatial filter on phases with energy $\sqrt{x^2+m^2}$ and unit initial density. At $v=0.995$, the limiting neighboring spatial losses are zero for $m=0$ and two for $m=0.4$.

[staples.py](staples.py) enumerates the [first exceptional-link neighborhood](../notes/rare-staples.md). It checks that the 6 incident, 48 surrounding and 186 additional plaquettes are distinct between lists. The weighted multiplicity sums are 8 and 11. The resulting bounds on exceptional probabilities have mesh exponents 4.17608 for an exterior and 5.39992 for an occupied link. The latter clears the cost of the $a^2$ clock on a slice and falls short by 0.60008 on the whole lattice.

[staple_gram.py](staple_gram.py) and [staple_paths.py](staple_paths.py) check the [full-lattice improvement](../notes/full-link-comparison.md) using only integer and rational arithmetic. The first checks all leading minors of two 66 by 66 matrices and eight smaller chain matrices. The second constructs the paths, accounts for the multiplicities of all 306 exterior plaquettes and checks the scalar inequalities giving a cost above $7.20$. Even using $\pi<22/7$, the residual mesh exponent before slack exceeds $3/220$.

`make check` includes [a Gaussian interface test](heat_bath.py). With cell length and mass one, put two neighbouring sites across a cell boundary and consider their sum. Compare updating the left cell with updating both cells together. The exterior is fixed in each conditional draw.

For a Gaussian interior with mean $\mu$ and precision $K$, write $v=b^\mathsf T x$. A constant tangent $h$ gives the centred weighted divergence $g=h^\mathsf T K(x-\mu)$. The [conditional variance lower bound](../notes/divergence.md#weighted-divergences-with-a-common-potential) is $2b^\mathsf T h-h^\mathsf T K h$. The script solves $K h=b$ by elimination and compares the resulting bound with the independent Dirichlet Green function. Half the optimal tangent recovers exactly three quarters of the variance.

| Sites per cell | Single cell, variance of one interior endpoint | Two cells, variance of both endpoints summed | Disjoint auxiliary gap | Overlapping auxiliary gap |
|---:|---:|---:|---:|---:|
| 4 | 0.183481 | 1.379171 | 0.108197 | 0.289518 |
| 64 | 0.015309 | 1.514125 | 0.007194 | 0.183801 |
| 1,024 | 0.000975 | 1.522622 | 0.000451 | 0.176465 |
| Limit | 0 | 1.523188 | 0 | 0.175973 |

The gap columns use the exact formula in [Wilson (40)](https://github.com/arivero/piongap/blob/63ed309dd7c79991957c80f6ceb1225f48de8d3e/papers/ym-gap/paper.md#an-exact-test-of-the-interfaces). The [separate matrix check](https://github.com/arivero/piongap/blob/63ed309dd7c79991957c80f6ceb1225f48de8d3e/papers/ym-gap/checks.py) diagonalizes the conditional form against the covariance through 64 sites per cell. All rows describe the same physical mass. The last two columns concern the algorithm used to update the field.

For the [bounded $\tanh$ increment](../notes/bath-flow.md#the-bounded-disjoint-countertest) at mass one on 16 cells, the first-chaos lower bound on its variance is 0.283108 at 4,096 sites per cell. The disjoint Rayleigh quotient on the normalized reading is then at most 0.006899. The bound uses the Gaussian density minimum on a fixed interval. The code checks that bound against a separate quadrature.

### Evolving the seam reading

[seam_flow.py](seam_flow.py) applies the [weighted divergence test](../notes/divergence.md) to a massive Gaussian ring of eight unit cells at mass one. With $M$ sites per cell, $a=1/M$, use the linear increment $\phi_{-1}+\phi_0-\phi_{M-1}-\phi_M$. At bath time $s$ evolve its coefficient vector by $e^{-s(I-P^\mathsf T)}$, with $P$ the average of the conditional bridge means over the windows covering each site. This is the linear sector of the exact bath, by [Wilson (40) and its proof](https://github.com/arivero/piongap/blob/63ed309dd7c79991957c80f6ceb1225f48de8d3e/papers/ym-gap/paper.md#an-exact-test-of-the-interfaces). The Poisson series uses 80 terms. The rows of $P$ have sums at most one, so the omitted coefficient error in the 1-norm is bounded by the initial norm times the Poisson tail.

Write $K$ for ring precision and $b$ for the evolved coefficients. The lower column uses $b^\mathsf T(K+\tau)^{-1}b/C$, computed by the periodic Green function and checked against a Fourier sum. For the trial column localize this same potential $(K+\tau)^{-1}b/C$ to each window using the indicator or twice the linear tent, then evaluate the divergence square directly. In one dimension the two incident springs give $\tau=D/(aC)$, with $(C,D)=(1,2)$ for disjoint and $(4,8/M^2)$ for overlap by the same dummy-component calculation. The last column solves each conditional Dirichlet system independently. All columns are divided by the surviving variance $b^\mathsf T K^{-1} b$.

| Sites per cell | Update | Time | Lower | Trial | Conditional form |
|---:|---|---:|---:|---:|---:|
| 8 | Disjoint | 4 | 0.067678 | 0.096076 | 0.152855 |
| 32 | Disjoint | 4 | 0.017832 | 0.025365 | 0.046222 |
| 128 | Disjoint | 4 | 0.004510 | 0.006416 | 0.012157 |
| 8 | Overlap | 4 | 0.138227 | 0.207662 | 0.422249 |
| 32 | Overlap | 4 | 0.141368 | 0.206689 | 0.364918 |
| 128 | Overlap | 4 | 0.142233 | 0.206419 | 0.349733 |

At 128 sites per cell the overlapping trial gives 0.277272, 0.257599 and 0.206419 at times 0, 1 and 4. In this example a successful initial test would overstate the guarantee at later times. The numbers are finite checks for a linear Gaussian reading. The Wilson comparison is proved separately for every $L^2$ input.

### Moving both boundaries

The [spatial stress check](spatial_stress.py) directly integrates the three ultraviolet radial coefficients at five momenta. It checks the [sum of first returns](../notes/spatial-stress-bound.md#5-summing-every-later-return-to-the-prepared-space) on a noncommuting two-channel compression, then evaluates the [late normalized overlap](../notes/stress-capture.md#3-one-fixed-prescription-for-the-amplitude) on three specified mass and trial pairs. These calculations test the normalization and the overlap formula. They supply no measured mass.

The standard-library [window test](window_loss.py) checks the diameter and arc terms of the [half-disc calculation](../notes/half-derivative.md#2-analyticity-on-the-past-side), the dyadic telescope for a mixture with a very light lowest atom and the width of the analytic packet in [the thin-edge example](../notes/thin-edge.md#2-a-packet-with-an-almost-constant-top). It does not sample the Wilson predictors.

The CPU target includes [projected_loss.py](projected_loss.py). It embeds nine energies in a larger space, discards successive coordinates and checks the compressed Gram matrices in the [ordinary loss calculation](../notes/ordinary-loss.md). They do not commute. An independent quadrature tests the [Poisson integral of the logarithm](../notes/translated-variation.md#1-real-polynomials-and-their-complex-zeros) against the complex zeros of the moving polynomials. This tests the finite identities only.

[directional.py](directional.py) checks the [one-step loss estimate](../notes/directional.md) against conditional Gaussian bridges and periodic Fourier sums. At mass one, period 128 and 64 sites per physical step, the actual loss of squared norm is 0.864662 and the resolvent certifies 0.536989. For a continuum of masses starting at zero, the certificate falls from 0.852864 at depth zero to 0.000621 at depth 4096. For the same density shifted to start at mass $1/2$ it still gives 0.303785 at that depth.

### Propagation between overlapping blocks

[block_rate.py](block_rate.py) enumerates 108 full and 198 half time offsets for the local interactions. It checks the inverse cost and integrates the [strip formula](../notes/block-rate.md) in two coordinate systems. At threshold one a sampled choice $b=1.8340$ gives exponent 0.371331 per two-cell separation, above the adjustable-shift value 0.223509. This is a sampled lower bound on the supremum. The proof of strict gain at every threshold uses a single analytic choice.

## Spatial and dyadic tests

[two_norm.py](two_norm.py) checks the [finite-time analysis of the two-norm observable](../notes/two-norm-finite-time.md), following the 14 December comment on issue 19. Run **make two-norm** with NumPy and SciPy. The exact tensor contraction, massless moments and three independent integral reductions verify $72/(5t)-2784A^2/(25t^2)$ in the gapless free-scalar control. Positive spectral atoms and free massive scalar stress verify the source-dependent corrections through second order. Several widths and times test the Gaussian upper bound on the edge, width inequalities, the time-power statistic and the curvature diagnostic. A tail of weight $10^{-20}$ changes the ratio by only $1.96\times10^{-12}$ at $t=40$ but dominates by $t=80$. These are deterministic Gaussian and positive-spectrum controls, not Wilson measurements. The [stored tables and diagnostics](data/two_norm.json) can be regenerated with **python3 controls/two_norm.py --json controls/data/two_norm.json**. Quadrature convergence is checked numerically; it is not an interval-arithmetic certificate.

[infrared.py](infrared.py) integrates the two [free-stress examples and the spatial shell law](../notes/infrared.md). The measured power of the dyadic loss at time 8192 is 6.000000 for the improved massless stress and 7.000231 for the massive pair. For a fixed spatial step $h=1/2$ and increment $u=1$, the relative loss times the depth, at depth 32768, is 0.0000915 on a null shell and 0.2917072 on a unit mass shell. The predicted limits are zero and $7/24$. A finite observation of this ratio cannot prove a positive lower bound at unbounded depths.

[axial_loss.py](axial_loss.py) checks the [two-reading axial loss test](../notes/axial-loss.md) of issue 17 with the standard library. The cosine transform of a shell at displacement $\sqrt{2ut+u^2}$ equals its on-axis value at $t+u$, and at $t\sqrt3$ its value at $2t$. For $d\beta_2=s^\alpha ds$ on $(0,1)$ the scaled reading $t^{12+2\alpha}F(t)$ reaches 0.99999 of its closed limit at $t=1024$, and the loss times $t/u$ is 10.9358, 11.9242 and 14.8834 for $\alpha=-1/2,0,3/2$. A unit shell with a tail of weight $10^{-12}$ shows losses 0.781, 0.712 and 0.673 at depths 8, 16 and 32 near the gapped value 0.632, then 0.0030 at depth 4000. The script also checks the Wallis constant $256/315$ and the doubling recursion in exact arithmetic.

[strip_affinity.py](strip_affinity.py) checks the [strip affinity bound](../notes/strip-affinity.md) of issues 12 and 19 and needs NumPy. It evaluates the theta integral from both expansions and inverts it. Shares 0.5 and 0.9 require $Mb^2\ge0.39322$ and $1.74046$. On a ring of ten correlated spins with exact pair redraws it verifies the isometry and the bound with strip centres that move in auxiliary time. For a free lattice field of kinetic mass 0.25195 the integrated share of the two-face predictor in a strip of width $\sqrt t/4$ is 0.99698 of the bound at $t=256$, and $\pi\eta^2/(2b^2)$ equals 0.25555 there and 0.25189 at $t=1024$ with `--deep`. This is a linear Gaussian control. It supplies no share for the Wilson stress predictor.

## Alternating slices and transfer ratios

[far_information.py](far_information.py) uses a positive three-state transfer on a ring of 40 slices. It evaluates the conditional information and its increments from joint tables, checks the [unequal-arc bound](../notes/far-information.md#4-a-one-sided-test-at-the-antipodes) and compares the relative entropy of sharing the earlier slice with the information budget. At a shift of three the squared prediction gains about $0.000547$ toward the source and loses about $0.000324$ away from it. The finite loss is nonzero. The volume estimate uses the written Wilson pressure argument.

[slices.py](slices.py) solves the additive projection problem on a 40-slice finite bridge and checks that every intermediate pairing agrees with direct transfer. A second example tests null transfer directions, reversed thermal ratios, a polynomial commutator quotient and the filtered-shell normalization in [the two-slice calculation](../notes/transfer.md). In the [finite projective chain](../notes/slices.md#why-nonlinear-decoding-need-not-help) at prime 31 the squared nonlinear prediction ratio on an increment is 0.624735 while the squared additive upper bound is 0.431894. This separates two different prediction objectives.

[interior.py](interior.py) tests the [energy and momentum square](../notes/interior.md) on a mix of shells, including a mass exactly on the boundary. It compares a rational sum of translated null-shell readings to direct positive quadrature. At $n=256$ the successive ratios for $hm=0,0.5,1$ are 0.112418, 0.081983 and 0.042648. All three are below the massless endpoint 0.11308942. Only a strictly positive deficit surviving unbounded $n$ would establish a common gap.

## Trace-pair normalization

[trace_pair.py](trace_pair.py) computes the [reflected spatial contrast](../notes/trace-pair.md) for action-density Wick products in the leading free frame, with eight colours. With unit reflected separation the coefficient of the target stress difference is 0.999756 at splitting $1/64$, and the relative reflected norm error is 0.000414. The code counts the crossed disconnected products as well as the connected four-cycles. A free Maxwell **trace** would vanish. The nonzero trace-to-action coefficient comes from the interacting construction.

## Local Wilson calculation

The [block response check](response_aliases.py) uses the linearized Wilson precision, the straight connector average and the derivative of the actual pair-minimizing rooted frame, with $J=4,L=3$. For that derivative each coordinate path from $x$ to $x'$ contributes one Fourier difference. Average over orders, take $x'$ uniform in the frame cube and compare $x$ drawn with the smoothing weight to $x$ at the root. This gives the centering rotation used in $D-P$. At four coarse momenta including zero, a generic point and a zone boundary, the [projected precision](../notes/transverse-change.md#the-target) has rank $240=3(3^4-1)$ per color on the full $324$-dimensional fibre. The script also checks both gradient identities, the skew map and the rank-three covariance correction away from zero. These are double-precision checks of the flat algebra. The [angular calculation](log_clock.py) tests the two terms in the response with all eight colors.

The CPU target also runs [cells.py](cells.py) for the [whole-cell estimate](../notes/good-cells.md). The check uses noncommuting near-identity links, an independent reference completion and large interior gauge rotations. It verifies the spread exit transport, action invariance, the isometric chart and the exact bottom of the linear curl square for sides 2 through 5. At side 5 the matrix has 1,024 scalar columns. The rescaled bottom is 9.54915028, and the directional Wilson Hessian divided by its flat value agrees to within one part in a million. These finite checks address the chart, leaving the exceptional-set probability and the limits to the written proof.

[The Wilson check](wilson.py) uses the fundamental representation of $SU(3)$ and sets $\beta=1$ since the mixed Hessian scales linearly with it. For each temporal plaquette ordered as $U_4(x)U_i(x+\hat4)U_4(x+\hat i)^*U_i(x)^*$, only the second factor begins on the upper time slice. Differentiate it against each of the other three factors on all eight orthonormal Lie algebra directions. The derivative of an inverse link with left variation is $-U^*X$.

The operator norm of each real $8\times8$ mixed block should be at most $1/3$. Summing norms across time, a temporal link has six contributions, a spatial link four. At the identity the row maxima attain $2$ and $4/3$ respectively. This tests the counting in $J=6\beta/N$. The random noncommuting case uses reproducible unitary QR factors with determinant corrected to one. The configurations are test inputs, with no Boltzmann weighting.

With NumPy installed, run `make wilson` for the CPU calculation. To reproduce the GPU comparison on a suitable CUDA 12 installation, the tested environment used Python 3.12 and these package versions.

```sh
python3.12 -m venv .venv-gpu
.venv-gpu/bin/python -m pip install numpy==2.5.5 cupy-cuda12x==14.2.0
make gpu PYTHON=.venv-gpu/bin/python
.venv-gpu/bin/python controls/wilson.py --gpu --side 4
```

The GPU calculates all analytic blocks in complex double precision. NumPy recalculates every block on CPU. The CPU also forms independent central differences on six plaquettes including the periodic seam, using group exponentials and two step sizes for extrapolation. Singular values and row sums are computed on the host. A GPU request fails if CuPy or the device is unavailable.

| RTX 3060 run, 12 Dec 2026 | Blocks per configuration | Largest row, identity | Largest row, noncommuting | Largest finite-difference discrepancy |
|---|---:|---:|---:|---:|
| $4^4$ | 2,304 | 2 | 1.995911814 | $3.27\times10^{-11}$ |
| $8^4$ | 36,864 | 2 | 1.998006535 | $3.49\times10^{-11}$ |

Every CPU/GPU block agreed within absolute tolerance $10^{-13}$. Roundoff and QR conventions may change the last digits. The script permits sides 4, 6 and 8. This is a local derivative check. It cannot certify slow spectral weight, equilibrium sampling, continuum field matching or the mass gap.

### Fixed-boundary magnetic stress test

[magnetic.py](magnetic.py) uses a CUDA kernel to sum the [transported tangent formula](../notes/magnetic.md#the-sign-on-the-lattice) in double precision. It visits the sites without allocating a dense link array. CPU finite differences at sides 4 and 8 instead vary actual matrices by group exponentials. Use `make gpu PYTHON=.venv-gpu/bin/python` for both CUDA controls, or `.venv-gpu/bin/python controls/magnetic.py --gpu --largest 96` for this calculation alone.

| Cell side $L$ | $B=0$ | $B=20$ | $B=24$ | $B=40$ |
|---:|---:|---:|---:|---:|
| 4 | 28.117749 | 1.560883 | −2.851518 | −15.367260 |
| 8 | 29.230260 | 2.470093 | −2.119061 | −17.243552 |
| 32 | 29.585039 | 2.849388 | −1.715676 | −17.319751 |
| 96 | 29.606171 | 2.873112 | −1.689589 | −17.321837 |
| Analytic limit | 29.608813 | 2.876087 | −1.686312 | −17.322090 |

The RTX 3060 run on 13 December 2026 used CuPy 14.2.0. The largest absolute CPU/GPU difference in these scaled second variations was $7.94\times10^{-8}$. The sign concerns a particular noncommuting tangent at a stationary background, with no sampling of its probability.

### Two-copy simulation of temporal lines

[line_lifetime.py](line_lifetime.py) samples the four-dimensional $SU(3)$ Wilson measure on a periodic $N^4$ lattice with CUDA kernels in double precision: Cabibbo–Marinari heatbath with Kennedy–Pendleton sampling, overrelaxation, checkerboard order and a counter-based Philox generator, for several independent replicas in one batch. At each measurement two copies of the temporal links are updated with the spatial links frozen, which samples the conditional law exactly, and overlaps of the two copies give the [predicted fraction of temporal lines](../notes/line-lifetime.md#1-the-two-copy-estimator). An Opus 5.5 subagent wrote the program to a specification by Fable 5.2 xmax.

`make gpu` runs its self-test, `.venv-gpu/bin/python controls/line_lifetime.py --check`. The test covers the generator against known-answer vectors, the moments of the heatbath sampler, conservation of the action by overrelaxation, the $\beta=6$ plaquette on $12^4$, the weak-coupling plaquette series at $\beta=48$, invariance of the temporal plaquette under the inner updates with the spatial links bit-identical, the exact values with no inner sweep, gauge covariance of every measured quantity and a NumPy recomputation of the loop overlaps. A production run is

```sh
.venv-gpu/bin/python controls/line_lifetime.py --side 16 --beta 24 --replicas 8 --therm 300 \
    --measurements 12 --gap 10 --inner 64 --nor 3 --seed 16024 --out run_N16_b24.json
```

The files in [data/line_lifetime](data/line_lifetime) are the output of such runs on an RTX 3060 on 13 and 14 December 2026. Files `run_*` are the weak-coupling series, `scan_*`, `fine_*` and `k*_*` the study of the conditional order near $\beta=5.25$, and `plateau_*` a test of the number of inner sweeps. Each holds its parameters and per-replica sums, so the numbers in the note can be recomputed by `python3 controls/line_lifetime_table.py`. The simulation samples finite lattices at fixed couplings. It gives no bound and says nothing about the continuum limit or the color-neutral stress.

### Spatial flow of one time slice

[slice_flow.py](slice_flow.py) uses the sampler of `line_lifetime.py` and adds CUDA kernels for the Wilson flow of the spatial links within each time slice, integrated by Lüscher's third-order scheme. After each flow time it measures the plaquette and clover forms of the magnetic energy summed over each slice and accumulates the slice means and the products at time separations $0,\dots,N/2$. An Opus 5.5 subagent wrote the program and the table script to specifications by Fable 5.2 xmax.

`make gpu` runs its self-test, `.venv-gpu/bin/python controls/slice_flow.py --check`: unitarity of the exponential, the flowed energy of a small random field against its Fourier prediction, monotone decrease of the slice action, gauge covariance, independence of a flowed slice from all other links, third-order convergence in the step and agreement with a NumPy implementation. A production run is

```sh
.venv-gpu/bin/python controls/slice_flow.py --side 16 --beta 6.0519 --replicas 16 --therm 600 \
    --measurements 300 --gap 20 --nor 3 --seed 5016 --flow-times 1,2,4 --eps-max 0.125 --blocks 10 \
    --out flow_N16_b6.0519.json
```

The files in [data/slice_flow](data/slice_flow) are the output of such runs on an RTX 3060 on 14 December 2026: `flow_*` at four lattice spacings in one physical box, `volume/flow_*` in two larger boxes at the coarsest spacing, `flowtime/flow_*` at longer flow times in the largest of them, and `calib_*` at $\beta=60$. Each holds its parameters and per-replica, per-block sums, so the numbers in the note can be recomputed by `python3 controls/slice_flow_table.py`. The finest lattice has two files from independent runs, and the table program joins their replicas. The runs sample finite lattices. They give numerical evidence at four spacings, three box sizes and five flow radii, and no bound.
