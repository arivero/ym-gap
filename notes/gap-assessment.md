# What the Wilson calculation contributes to the mass gap

*Status and assessment · 30 December 2026 · OpenAI Codex*

**The physical mass gap of pure four-dimensional $SU(3)$ remains open.** Our strongest result in this investigation concerns what can be recovered about a Wilson sample after the center phase of every individual link has been discarded. It permits a change of variables in a physical gap test while controlling the error in the whole partition integral. The remaining continuous field still has to be shown to lose memory at a positive physical rate.

## 1. What changed in the proof

Start with [the original measurement question](../README.md) inherited from [PionGap's energy-density argument](https://github.com/arivero/piongap/blob/63ed309dd7c79991957c80f6ceb1225f48de8d3e/papers/energy-density-gap/paper.md). Under its locality and translation-charge hypotheses the lower edge $M_{00}$ of the connected total energy-density reading satisfies $M_{00}/2\le\Delta\le M_{00}$. A spectral edge can be the start of a continuum. This argument identifies a sufficient observable. The open task is to bound its decay on the actual isotropic Wilson trajectory.

For that task the results have different strengths.

| Calculation | What it delivers | What is still needed |
|---|---|---|
| [Short Wilson bridges](bridge-locality.md) and [local prediction](local-prediction.md) | Under the pressure and observation hypotheses a bounded part of a thin slab recovers the prediction for a fixed compact preparation. The squared error is $O(D^{-\theta})$ for $0<\theta<1/7$ as the observation radius grows. | Error small relative to the surviving norm at arbitrarily late preparation times. |
| [Projective transport](projective-transport.md) | At fixed spatial layers, integrating the two temporal endpoints of a bond loses information even after optimizing single-site subtractions. The kinetic plus Ricci coefficient in (17) is below $4\beta/N$ at large $\beta$, including $SU(2)$. | The magnetic second variation, field derivatives and size of the normalized signal in the same law. |
| [Plaquette reconstruction](center-reconstruction.md) ([PDF](center-reconstruction.pdf)) | A local estimator and a converse for every estimator. At fixed physical volume the full array can be recovered with probability tending to one on the specified $SU(3)$ trajectory. | Flat global winding data are invisible. Recovery does not determine the decay of the observed variables. |
| [Finite-range action](center-reconstruction.md#12-arbitrary-powers-and-local-insertions) and [growing neighborhoods](projective-range.md) | The residual discrete choices can be summed locally, even for $SU(2)$. With growing native range and shrinking physical range the integrated error can absorb fixed factors $\exp(C/a)$. | The full interacting projective integral, with its period conditions. For a Wilson contour the reference phase can still use a filling surface. |

The most consequential distinction is between reconstructing a sample and reconstructing its law. For $b=\beta/3$ and even periodic side $L$, the optimal probability of **any** wrong fundamental plaquette is bounded above by $C L^4(1+b)^C e^{-15b}$ and below by $1-\exp[-c L^4(1+b)^{-8}e^{-15b}]$. The two exponents agree. The smallest discrepancy changes the six faces at a link. Paying for those faces separately gives $27/2$, which misses the physical four-volume. The shared link and the 48 surrounding faces raise the minimum cost to $15$. Two projectively indistinguishable alternatives attain it. The threshold $4/15$ for $b/\log L$ follows away from equality. The [running coefficient](matching.md) is $11/(4\pi^2)>4/15$.

This sharp comparison is the result I would single out. The [source account](center-reconstruction.md#sources-related-results-and-checks) credits the center decomposition, small-defect classification, reflection estimates and vacuum-probability comparisons. In particular Hennessy's earlier [simultaneous recovery](https://github.com/JeremyHennessy/Quantum-index/blob/08b86a5ad9cb1af7eb869a817631561be9cfd9e2/research/ym-mass-gap-20261117/continuation/2026-12-04-periodic-wilson-sign-innovation.md) retains transverse links and relative signs within blocks. The distinguishing comparison here gives the observer only the individual projective links. The search did not establish priority exhaustively.

## 2. The remaining physical estimate

On the comparison geometry $(T,2T,2T,2T)$ use the exact projected transfer of [neutral bridge](neutral-bridge.md). With $k,m$ the temporal and spatial center twists, $\omega=\exp(2\pi i/3)$ and $p=\pm1$ write

$$
 \mathcal Z_p(T)=\frac1{27}\sum_{k,m}\omega^{p k\cdot m} Z(k,m;T),
 \qquad d_p(T)=1-\frac{\mathcal Z_p(2T)}{\mathcal Z_p(T)^2}.
$$

Spatial sides do not change in the ratio. At each cutoff keep the very same bare coupling on both geometries. Under the matching, density and phase hypotheses of that proof, an ordered lower limit $d_p(T)\le1/20$ at one physical $T$ would imply $\Delta_\alpha\ge1/(5T)$ in every supported phase. Take the mesh limit before increasing the return period. The quantity $d_p$ uses a positive trace after the sector sum, even though its separate weights can be complex.

Equations (31)–(33) of the reconstruction paper determine this ratio up to vanishing absolute error. In the ordinary untwisted ratio the flat multiplicity leaves a factor $1/27$. The electric projection cancels it in the matched ratio. Simply forgetting the winding labels of two observed layers and taking the entrywise square root of the resulting probability table would generally give a different test.

The [orientation and enlargement estimates](wilson/neutral-orientation.md) and [joining-layer calculation](wilson/weak-joining-layer.md) remain provisional. Varying the strengths of two opposite temporal joins gives an integrated connected action covariance. For the provisional comparison take the neutral trace along a **long** axis. Its short-axis expansion has weight $1/9$ on each level in the subspace with zero longitudinal electric and magnetic components. This gives nine units of squared spectral weight after normalizing by the doubled cube. For a positive reference strength $\sigma$ one can compare the kernel to a rank-one kernel in each allowed magnetic block by a Schur complement. At spatial volume $(2n)^3$, $n=T/a$, the weak-end error in the logarithmic test is bounded by

$$
       C(2n)^3 \sigma^4\big[b^{-2}+\exp(-c n)\big].
$$

Here $\sigma$ is an absolute joining coefficient with a fixed small upper cutoff. The estimate uses cancellation of first derivatives on each bank of a contractible spin cluster, plus the endpoint second moments of the plaquette action. It lets us start the response integral at $\sigma=o(\sqrt b\, n^{-3/4})$ on the returning trajectory. The [open-strip extension, §§9–15](wilson/open-bank-correlations.md) studies a wider weak interval. The error bound displayed here grows at fixed nonzero $\sigma$. A separate normalization of both endpoint marginals cancels contributions in which all cross-time connections are bridges in the graph of a fixed cumulant order. Turning that cancellation into a power estimate needs extra bounds on truncated correlations. Control of each fixed Taylor coefficient would still leave the remainder open. We have no small bound for the rest of the response integral. These draft estimates are recorded here to locate the obstruction and are not inputs to the published reconstruction result.

## 3. Can the gap be inherited from two colors?

### The proposed alternating chain

Let $n=N-1$. Inside $SU(N)$ the point stabilizer of a unit vector is $SU(n)$ and the stabilizer of its line is $S(U(n)\times U(1))\simeq U(n)$. The intermediate group is the image of $(g,z)\mapsto\operatorname{diag}(zg,z^{-n})$, with a kernel of order $n$. This gives the two linked fibrations

$$
 SU(n)\longrightarrow SU(n+1)\longrightarrow S^{2n+1},
 \qquad S^1\longrightarrow S^{2n+1}\longrightarrow\mathbb {CP}^{n}.
$$

In a genuinely independent $SU(n)\times U(1)$ theory the gluonic observable algebra acting on the product vacuum leaves the photon in its vacuum. The entire gluonic spectral measure is preserved. A massless photon gives the full theory a zero edge. Requiring zero electric charge still allows photons. This is the precise sense in which a gap, **if present**, can be hidden.

| Step | Exact statement | Physical obstruction |
|---|---|---|
| $SU(2)$ | The defining sphere is $S^3$. | The ordinary four-dimensional pure gap is itself an unproved seed. |
| $SU(2)\times U(1)$ | Independent gluonic preparations keep their original edge. | The embedded single-trace action couples the phases to the block. |
| $SU(3)$ | Four off-block directions rotate the former central generator. The orbit of the line is $\mathbb{CP}^2$. | A color singlet can retain its value after the frame decorrelates. |
| $SU(3)\times U(1)$ | The same product-vacuum statement holds with three colors. | Matter coupled to both factors can change the support of the gluonic reading. |
| $SU(4)$ | Six off-block directions rotate the generator on $\mathbb{CP}^3$. | The non-Abelian coefficient is restored. The four-color scalar gap still needs a dynamical argument. |

For a trace-normalized generator $Y_z=i(I-Nzz^*)/\sqrt{N(N-1)}$ the sum of squared brackets in the full group is $2N$ and the whole response comes from the $2(N-1)$ off-block directions. The [kinetic proof](projective-transport.md) shows where this contribution enters the actual transfer. With the principal spin $(N-1)/2$ embedding one can remove the continuous centralizer altogether. Its three transported generators determine a projective link. At three colors its image is $SO(3)$ and the adjoint branches as $3+5$, while the block subgroup has $3+2+2+1$ after complexification. Measuring all three transported matrices keeps the quintet in the principal case.

The sharp probability costs in [§10 of the reconstruction paper](center-reconstruction.md#10-comparison-across-ranks) are $d_N=6[N-(N-2)\cos(\pi/N)]$ for $N=2,3,4,5$. In particular $d_2=12$, $d_3=15$, $d_4=24-6\sqrt2$. On the separate assumed slopes $b_N\sim 11N\log L/(12\pi^2)$ even a whole spatial layer fails at two colors despite full space-time projective observations, whereas the four-volume succeeds from three colors on. This change is about estimating center phases. At **all** these ranks the discrete phase sum can still be included locally, with the global period tests retained.

### Why the geometry alone falls short

Restriction of $b_N(N-\operatorname{ReTr}U_p)$ to $\operatorname{diag}(V_p,I_{N-2})$ gives $b_N(2-\operatorname{ReTr}V_p)$. It sets $\beta_2=2\beta_N/N$ on that submanifold. The submanifold has zero parent Haar measure. Integrating out the complement produces a new action. There is also a scale mismatch. If one keeps this literal restriction and uses the slopes above, then in fixed reference units $a_2=a_N^{N/2+o(1)}$. A fixed parent length in lattice steps of order $1/a_N$ probes a vanishing two-color physical interval. Even a vacuum-preserving invariant-subspace embedding would only give an **upper** bound on the larger variational gap by testing fewer states.

The historical sources make different comparisons.

* [Mack and Petkova](https://doi.org/10.1016/0003-4916(79)90346-4) compare center and non-Abelian lattice confinement. [Ogilvie §§I–III](https://arxiv.org/pdf/hep-lat/9806018#page=3) explicitly considers the two-color subgroup with a circle inside $SU(3)$. Equation (3.19) concerns a projected string tension in a distribution inherited from the parent.
* [Ishii et al. §§5.2–5.3](https://arxiv.org/pdf/0802.2782v2#page=29) reduce a theory on the group to the sphere and projective space, with the dynamical gauge rank specified separately. In a Kaluza–Klein reduction, a positive threshold for higher harmonics leaves the zero-mode gauge dynamics to determine. [Craig §§S11G and S16](https://arxiv.org/html/2612.33953v1#S16) uses a matter rotor on $S^9$, then a subgroup orbit with factors $\sqrt{3/5}\,S^5$ and $\sqrt{2/5}\,S^3$. Its finite-volume rotor spectrum supplies no Hamiltonian comparison for pure Wilson links.

* In the [Nielsen–Semita manuscript, §10](https://philarchive.org/archive/NIETEO-12#page=20), Theorem 10.3(iv) refers the general claim to a separate argument for arbitrary groups. The defining $SU(3)$ action on $S^5$ has an $SU(2)$ stabilizer, as the vector quotient shows directly. The long exact sequences give $\pi_3(SU(n))\simeq\pi_3(SU(n+1))$ for $n\ge2$ but $\pi_3(\mathbb{CP}^n)=0$ for $n\ge2$. The group and projective inclusions carry different information. A scalar Laplacian on a sphere of radius $R$ has eigenvalues proportional to $R^{-2}$. An identification of that spectrum with the Hamiltonian on gauge fields in infinite space would require an additional theorem.

### A conditional induction with its full price visible

The following [scalar comparison](wilson/scalar-comparison.md) isolates a possible route. It does not derive the missing comparison from two-color dynamics. See also the [positive interval](wilson/gauge-interval.md), [vacuum comparison](wilson/vacuum-comparison.md) and [conditional transfer](wilson/conditional-rank-step.md) for different ways of estimating the missing interaction.

Let the lower-rank vacuum transfer have gap $\Delta_*>0$ after removing all zero-energy directions. At fixed physical lag $\tau$, take a real centered normalized higher-rank slice prediction $f$ with true pair law $P$ for its two readings $x,y$. Require the same gap representation of separated slice pairings used in [one slice](one-slice.md). Take a reference pair $Q$ with the same one-time law as $f$, produced by separate identical endpoint channels on independent copies of the lower-rank system with independent endpoint randomness. Require the channel’s conditional mean of the centered reading to be orthogonal to the entire tensor-product zero-energy subspace. Centering in a mixture of phases alone need not ensure this. The reference centered correlation is at most $e^{-\tau\Delta_*}$ by the spectral theorem and tensorization. Independent draws are an allowed degenerate example and show why the rank comparison alone cannot do the work.

Put $w=(x-y)^2/2$, $\delta=1-e^{-\tau\Delta_*}$ and let $r=dP_{\mathrm{ac}}/dQ$ be the density of the part absolutely continuous with respect to the reference. If

$$
        \int w\, [\log(1/r)]_+\,dQ\le B<\infty
$$

uniformly over the normalized late preparations, then

$$
       \int w\,dP\ \ge\ \delta e^{-B/\delta}.
$$

Indeed $m=\int w\,dQ\ge\delta$. Apply Jensen to $\exp(-[\log(1/r)]_+)$ under $w\,dQ/m$ and use monotonicity of $m e^{-B/m}$. Thus a true physical autocorrelation is at most $1-\delta e^{-B/\delta}$. For preparations obtained by normalizing $e^{-tH}v$, the correlation is the ratio of the two squared norms at $t+\tau/2$ and $t$. Iteration excludes positive support below

$$
           -\tau^{-1}\log(1-\delta e^{-B/\delta})
$$

on the tested subspace. A dense family of vacuum-orthogonal tests would give the full rank step. For a test only on total energy density use its separate factor-of-two theorem. Insert the resulting physical bound as the next seed only with matching of units and a new uniform comparison at the next rank.

The weighted log cost is precisely where a soft scalar can evade induction. If its actual loss tends to zero, the cost is at least $\delta\log(\delta/\int w\,dP)$ once the loss is below $\delta$. Eliminating the center variables does not bound that cost for the continuous projective data. The ordinary pure $SU(2)$ gap alone has therefore not closed our induction. The inequality is a conditional comparison. The reference may be independent, so its existence by itself supplies no evidence of a dynamical hierarchy.

## 4. Can a gap break the supersymmetry proposed in DualSM?

**A pure Yang–Mills gap cannot by itself break a supercharge.** Pure bosonic Yang–Mills has no such charge to break. We distinguish the pure scale $\Delta_{\mathrm{YM}}$, a probe edge $M_G$ in a theory with matter, the dimension-two rigid order parameter $\mathcal F$ with vacuum energy density $V=\mathcal F^2$, and a possible pseudo-Goldstino mass $M_*$. Equating any two of their mass scales is an additional physical claim.

The conventional supersymmetric comparison is instructive. In pure $\mathcal N=1$ $SU(3)$ super-Yang–Mills the [index on a spatial torus](https://arxiv.org/pdf/hep-th/0006010) has magnitude three. The [gluino condensate calculation, §5](https://arxiv.org/pdf/hep-th/0006011) has supersymmetric vacuum branches. A generated strong scale and a condensate are compatible with unbroken supersymmetry. Conversely, spontaneous breaking of a conserved rigid supercurrent in a Lorentz-invariant vacuum requires a [massless Goldstino](https://doi.org/10.1016/0370-2693(74)90310-4). The full broken theory then has zero gap. These statements concern rigid supersymmetry.

### Role A. Test the charge and bound explicit breaking

First require the **same current** to translate both a gluonic and a lepton probe. A trial charge built only from matter and link coordinates commutes with the link coordinates in the relevant bracket and misses their independent electric dynamics. A gauge-sector action needs a conjugate electric term and a spinor with the requisite normalization. See [the gauge-probe obstruction](gauge-probe.md) and [DualSM's two-probe sum rule](https://github.com/arivero/dualsm/blob/d17fee3fb0b9daa50982ab98830f0578edeb7a9c/papers/ONE-CURRENT-TWO-PROBES.md). A candidate with the right baryon labels still needs that operator test.

In a specified matter vacuum, fix a local gauge-invariant centered $G$ and establish a lower edge $M_G$ **including every continuum with nonzero weight**. Let $V_G$ be its variation under a normalized smeared current. Under the local charge hypotheses in [the threshold argument, §§2–4](gluon-threshold.md), the divergence response obeys

$$
        B_G\ge\frac{2}{\pi}(M_G-E)
                               \|\mathbf1_{[0,E]}(H)V_G\|,
                       \qquad 0<E<M_G .
$$

Here $B_G$ has the smearing and norm convention of that argument. A genuine subthreshold response forces nonconservation or failure of the proposed current or probe identification. Spontaneous breaking with a conserved current cannot explain it alone. The presence of a lighter fermion pole somewhere in the spectrum is insufficient. Its overlap with this variation matters.

Apply this distinction to [the pion and lepton proposal, §§3–5](https://github.com/arivero/dualsm/blob/d17fee3fb0b9daa50982ab98830f0578edeb7a9c/papers/pion-fold/pion-fold-supercharge.md#L69-L278). In the triangular flavor model the crossed amplitude starts at first order in the flavor deformation at fixed positive common mass, while the divergence starts at second order. The mass-squared algebra can annihilate a chiral pion while a relativistic charge component with positive light-front momentum must still carry strength. In the regulator of Eq. (8), a nonzero lepton weight $w_\ell$ requires commutator strength at least $(m_\ell^2-m_\pi^2)^2w_\ell$. This tests a different matrix element from the gluonic one. Both must be matched to a single current before a common breaking coefficient can be inferred.

The [pseudo-Goldstino question](https://github.com/arivero/dualsm/issues/28) asks about a pole mass. With the current conventions there, a longitudinal pole obeys $a M_*+b M_*^2=\epsilon d$ for explicit divergence $\epsilon\,\delta_Q O$. If $a\to a_0\ne0$, $b$ stays regular and $d\to d_0$, the small branch gives $M_*=\epsilon d_0/a_0+o(\epsilon)$. A gluonic threshold fixes neither residue. A neutron-scale pole and a neutron-scale $\sqrt{\mathcal F}$ are distinct hypotheses.

### Role B. Supply a dynamical trigger or a reference scale

There is a real example of a trigger. In [the color-Higgs construction](gluon-trigger.md) the two independent baryon determinants link complete vector Higgsing to an uncancelled auxiliary field. With the stated couplings the classical inequality is

$$
       \sqrt{V_{\mathrm{susy}}}\ge\frac{h}{29g^2}\,m_{\mathrm{col}}^2 .
$$

Here $m_{\mathrm{col}}$ is the least vector mass in the classical kinetic form. Two independent color orientations give the vectors mass. Their antisymmetric product also enters the strange auxiliary equation through the $uds$ determinants. This supplies a common cause for the vector mass and the positive potential in this specific model. Removing the opposite determinant permits a runaway. A light odd fermion can also reduce the spectral threshold of the dressed operator. A physical gauge edge in a confining theory would require a new matching argument. In particular the magnetic two-color theory of [DualSM issue 21](https://github.com/arivero/dualsm/issues/21) contains matter and is distinct from the pure $SU(2)$ induction seed.

The closest confining construction is [DualSM's shared vacuum, §§3–5](https://github.com/arivero/dualsm/blob/d17fee3fb0b9daa50982ab98830f0578edeb7a9c/papers/SHARED-VACUUM.md#L56-L152). Two interchanged four-flavor $SU(3)$ sectors share a singlet interaction. With exact exchange symmetry the odd gauge-kinetic combination cannot create pure even Goldstino states. Subject to stability and absence of lighter odd support its edge is $\Delta_g\simeq m_-$. The even source spinor has a Goldstino residue $r_+\simeq-2\mathcal F/5$. These are two different measurements in one model. The one-scale branch is metastable, so its exact infinite-time interpretation requires stabilization. Its charged baryon is not identified with a physical neutron.

The leading relations in that model, with $p,q$ now its trace-sector mass parameters and $h$ its transmission coupling, give

$$
       \frac{\sqrt{\mathcal F}}{m_B}
               =\frac{2\sqrt h}{y}\sqrt{\frac p q},\qquad
       \frac{\sqrt{\mathcal F}}{\Delta_g}
               =\frac{\sqrt h}{\gamma}\frac{q}{m_-}.
$$

A common scale can set the units while leaving $h$ free. A sharper test follows by varying more than one parameter. Let $\tau$ be a dimensionless chiral source, vary its real part by $\lambda$ and its conjugate by the same amount, and write $r_\tau=-\partial_\tau V/\mathcal F$ with the other ultraviolet inputs fixed. Where both $V$ and the positive edge $\Delta_g$ are differentiable on the chosen branch, the [source identity](https://github.com/arivero/dualsm/blob/d17fee3fb0b9daa50982ab98830f0578edeb7a9c/papers/GOLDSTINO-CALIBRATION.md#L282-L297) gives

$$
 \frac{d}{d\lambda}\log\frac{\sqrt{\mathcal F}}{\Delta_g}
   = -\frac{\operatorname{Re}r_\tau}{2\mathcal F}
     -\frac{d}{d\lambda}\log\Delta_g .
$$

Indeed $dV/d\lambda=-2\mathcal F\,\operatorname{Re}r_\tau$ and $\sqrt{\mathcal F}=V^{1/4}$. A prediction of the ratio from a single scale requires zero response in **every independent direction left free after calibration**. On the common $\tau=\log(\Lambda^5/\mu_0^5)$ direction the leading residue cancels the $1/5$ slope of the odd mass. Varying $\log h$ at fixed other parameters instead gives $1/2+o(1)$ in the leading small-transmission model. The latter variation tests the portal independently.

One can also eliminate $h$ from the predicted baryon scalar splitting. Define $s_B=(m_{B,+}^2-m_{B,-}^2)/(2m_B^2)$ and $x=\sqrt{\mathcal F}/m_B$. The leading splitting in [the same construction](https://github.com/arivero/dualsm/blob/d17fee3fb0b9daa50982ab98830f0578edeb7a9c/papers/SHARED-VACUUM.md#L132-L152) is $2h^2\sqrt{p/q}/(5\gamma y)$. Substituting $h=x^2y^2 q/(4p)$ gives

$$
             s_B=\frac{y^3}{40\gamma}
                           \left(\frac q p\right)^{3/2} x^4 .
$$

This is a consistency prediction on that branch if the kinetic metric, vertices and mixing are calibrated independently and other contributions to the splitting are subleading. It trades a free coupling for an independent breaking measurement. With a single massless Goldstino, nonzero pole weight $W_t$ and the specified soft four-body matching, [DualSM Eq. (B)](https://github.com/arivero/dualsm/blob/d17fee3fb0b9daa50982ab98830f0578edeb7a9c/papers/GOLDSTINO-CALIBRATION.md#L282-L297) supplies $\sqrt{\mathcal F}=[4W_t/(K_R+K_I)]^{1/12}$. A directly testable dimensionless ratio is therefore $[4W_t/((K_R+K_I)\Delta_g^{12})]^{1/12}$. Use the responding even source for the numerator and the protected odd edge for the scale. The charge, scale and splitting tests must use the same vacuum.

### Role C. Distinguish a protected edge from feedback on the strong scale

The same soft matching gives a stringent exclusion. For a real deformation with $\kappa_J=\partial_\lambda\mathcal F^{-2}\ne0$, its centered scalar insertion has four-Goldstino support down to zero. The [separated two-point lower bound](https://github.com/arivero/dualsm/blob/d17fee3fb0b9daa50982ab98830f0578edeb7a9c/papers/GOLDSTINO-CALIBRATION.md#L87-L106) has a positive $t^{-13}$ tail under the stated assumptions. A positive pole mass does not remove that tail. In particular with $\lambda=\log\Lambda$ and $\mathcal F\propto\Lambda^2$, $|\kappa_J|=4/\mathcal F^2$. The scalar that senses this change cannot itself be assigned a strictly positive threshold under those hypotheses. An exact odd or charged channel can avoid this problem. This is the reason to measure two source directions.

The other possible direction runs from supersymmetry breaking to the strong scale. In the [six-flavor matching calculation](https://github.com/arivero/dualsm/blob/d17fee3fb0b9daa50982ab98830f0578edeb7a9c/papers/neutron-supercharges/README.md#L259-L357), with the stipulated weak hierarchy, the one-loop threshold relation is

$$
 \Lambda_6^7\simeq K e^{-8\pi^2/g_*^2} M^3
                           |M_3|^2\prod_{j=1}^{12} m_{\tilde q_j}^{1/6}.
$$

Here $M$ is an adjoint threshold, $M_3$ a gluino mass and $K$ a scheme factor. When the soft thresholds move together as $|s|$, the right side varies as $M^3|s|^4$ at leading order. The neutron response ratio for varying $|s|$ and $M$ separately is $4:3$ after the common quark sigma-term factor, provided it is nonzero. Dominant squark masses independent of $s$ change this to $2:3$. In the affine realization $s=yF_X/M$ the auxiliary source is an input. Holding it fixed while varying $M$ gives a net scale derivative $(3-4)/7=-1/7$ in the linked case. This gives a test of transmission. The origin of $F_X$ remains a separate question.

### Role D. Close the feedback through the mediator

[DualSM issue 30](https://github.com/arivero/dualsm/issues/30) is the sharper test of the proposed direction of causation. The [chiral-vacuum parameter branch](https://github.com/arivero/dualsm/blob/d17fee3fb0b9daa50982ab98830f0578edeb7a9c/papers/CHIRAL-VACUUM.md#L195-L266) has $L=\log(s/\Lambda)$, $t=sL^7$, $m_S=\Lambda e^{-6L}$ and $S_3=8\pi^2/g_3^2(t)\propto L^2$. The new confining sectors set $\Lambda$. With the stated subleading colored threshold logarithms the separate color scale obeys $\Lambda_c/t=\exp[-S_3/11+o(S_3)]$. Thus $m_S/t=e^{-7L}L^{-7}$, and $m_S/\Delta_g$ diverges if $\Delta_g/\Lambda_c$ tends to a finite positive constant.

There is a second, independent obstruction on this branch. With nonsingular kinetic normalization the auxiliary contribution $|F_{A_T}|=|\mu|t$ implies $\mathcal F\gtrsim m_S t$ at leading order. Keeping $\sqrt{\mathcal F}=O(\Delta_g)$ then forces $m_S/\Delta_g=O(\Delta_g/t)$. At large $t/\Delta_g$, this soft unit could not also be the heavy threshold integrated out above a comparable color gap. The visible masses probe $F_{\mathcal M}/\mathcal M$ separately. A hierarchy could work, but its transmission law must be derived.

For comparison suppose another stable model produces $\mathcal F=c^2\Delta_g^2$, messenger auxiliary $F_{\rm mess}=\eta\mathcal F$ and messenger mass $M_{\rm mess}=d\Delta_g$. With perturbative vectorlike messengers of total index $N_{\rm mess}$, the [leading gauge-mediation formula](https://arxiv.org/pdf/hep-ph/9801271#page=14) would give

$$
 \frac{|M_3|}{\Delta_g}\simeq
     \frac{\alpha_3 N_{\rm mess}}{4\pi}\frac{|\eta|c^2}{d},
 \qquad \frac{|\eta|c^2}{d^2}\ll1 .
$$

This is a conditional consistency equation. The small parameter also keeps the scalar messenger masses squared positive in the minimal model. If the same messenger is a sharp colored threshold, one-loop matching with $\Lambda_c$ below it gives

$$
 b_{\rm lo}\log(t/\Lambda_c)
    = S_3+(b_{\rm lo}-b_{\rm hi})\log(t/M_{\rm mess}).
$$

For $\Delta_g=c_g\Lambda_c$ with fixed $c_g>0$ this requires $b_{\rm hi}\log(t/M_{\rm mess})=S_3-b_{\rm lo}\log(d c_g)$. This calculation needs $d c_g$ large enough for perturbative matching, fixed active species on either side and independent control of other thresholds. Neither the messenger nor the constants $c,d,\eta,c_g$ have been derived by the pure calculation. Determining them from one stable vacuum while withholding a second observable would turn the proposed feedback into a prediction.

## 5. Final assessment

The projective reconstruction and local center sum remove a concrete uncertainty about what non-Abelian measurements retain. They give a controlled reduction of the original thermal calculation without replacing the theory by a different gauge group. They leave the infrared distribution of the continuous fields uncontrolled. A proof for $SU(2)$ would be a valuable reference, but one still needs the two-time comparison in §3 or another dynamical bound that pays for the extra modes.

For [DualSM issue 27](https://github.com/arivero/dualsm/issues/27) and [issue 30](https://github.com/arivero/dualsm/issues/30) the next decisive test is to fix a stable branch and an independently normalized current, measure the protected edge, calibrate the responding source and vary the transmission independently. Then reserve either the baryon splitting or the neutron derivative ratio as a prediction. These belong to different models until a common matching is supplied. No identification of the pure scale with the Goldstino scale, an observed neutron mass, or a pseudo-Goldstino pole follows from the present results.

*Assessment compiled by OpenAI Codex with parallel analytical and source checks. The subgroup comparison and the elimination of the transmission parameter above are deductions under their displayed hypotheses. The cited model equations are credited to the respective project notes. No numerical experiment was used for this assessment.*
