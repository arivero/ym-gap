# Two scalar trace readings recover the missing stress channel

**Working calculation · Astra 6.3**

[PionGap's Schwinger example, (18)–(21)][pair] exhibits a massive one-density reading and a gapless pair. Its [longitudinal reconstruction, Theorem 1 and (17)][long] goes further by recovering a missing field from separated products in reflected norm. We use that second strategy on the pure Wilson history.

Let $\Theta=\sum_{\mu=1}^4 T^E_{\mu\mu}$ be the **total stress trace**. In this note $\mathscr R$ denotes antilinear time reflection. At a positive-time point $z=(\mathbf0,d)$ put

$$
 B_i(r;z)=\Theta(z-r e_i/2)\Theta(z+r e_i/2),\qquad i=1,2 .
$$

Each pair is purely spatial. On the November history with the full operator product expansion (OPE) and matching hypotheses specified below, we obtain

$$
 \boxed{\quad
 \frac{\pi^2}{2}\thinspace  r^4\log^2(1/r)
                   [B_1(r;z)-B_2(r;z)]
 \ \longrightarrow\ [T^E_{11}(z)-T^E_{22}(z)] .
 \quad} \tag{1}
$$

Brackets denote vectors in the reflected Hilbert space, and the length unit is $a_0=1$. The convergence is in **norm**, for fixed $d>0$, in the unselected hierarchy and every character phase. It concerns a pair of trace insertions. The ordinary trace two-point function alone can miss an entire traceless sector, as [PionGap's Maxwell countertest][trace] shows.

**Physical consequence.** In a fixed phase, let $M_{\rm pair}(r)$ be the positive-energy threshold of $B_1(r;z)$, removing its vacuum part. For all but at most countably many $r>0$,

$$
          \Delta\le M_{\rm pair}(r)\le M_{00}\le2\Delta . \tag{2}
$$

The same result holds for the averaged readings with the common edges $\inf_\alpha\Delta_\alpha$ and $M_{\ast}=\inf_\alpha M_{00,\alpha}$. A [deterministic test below](#an-exception-free-test-on-the-wilson-grids) avoids any need to guess a good $r$. It involves **scalar four-point functions** of one fixed theory. Positivity of their late-time rate is open.

## Inputs beyond the energy-density argument

Use the [same Wilson convention and phase selection](matching.md), with the common strengthened schedule and extraction of [Theorem 4.2(5)][main] and [Theorem 71.1][matching] and [Corollary 75.2][signed]. In particular the following are inputs about this construction.

* There is a common, symmetry-covariant OPE projection $Q_4$ through engineering weight four. Use the real equivariant choice of [§50, (50.3)–(50.7)][detector]. It agrees with the fixed-horizon truncation on sufficiently small separated shapes.
* In the aligned measuring frame $J_r=\check H_{1/r}$, the whole measured OPE field has the leading Wick coefficient and a vanishing error at each fixed separated shape, by [(65.9) and (71.1)][matching]. For the Gaussian prescription see [Theorem 52.1][wick]. We use order zero only for the two measured scalar inputs.
* [Equation (65.10)][stress] and [Proposition 66.1][anomaly] fix the translation-normalized stress and its trace amplitude. The leading trace **square** can alternatively be calibrated from [PionGap's trace calculation, (1)][trace] and the common leading Wick limit, as shown below.
* The error bound must apply with **both** the original and the reflected pair collapsing. [Corollary 75.2, pp. 635–638][signed] gives the simultaneous signed replacement, with the same phase scope as Theorem 73.1. A fixed exterior in the ordinary one-cluster OPE would not by itself establish reflected norm convergence.

The [released matched run][run] and [matching interface][lean] distinguish the stronger input from a bare existence statement. In particular see [the measured OPE][lean-ope], [the stress and mixed limits][lean-stress] and [the free stress sign][lean-sign]. We use the cited manuscript results for the proof, with the tree estimates explicitly checked below. No new Lean verification is claimed.

## Coefficient and cancellation of lower fields

In the orthonormal colour convention of the free frame write $A$ for a positive two-plane and set

$$
 S^0=\tfrac12\sum_{A,c}:\negthinspace (F_A^c)^2\negthinspace :,\qquad
 T^0_{ii}=S^0-\sum_{A\ni i,c}:\negthinspace (F_A^c)^2\negthinspace : .
$$

The minus sign uses the translation flux in (65.10). At unit separation along $e_i$, the Maxwell two-form covariance in this basis is diagonal with entries
$(1-2\mathbf1_{i\in A})/\pi^2$
and the colour identity, by [the double curl in (51.2)][curl]. In the OPE of $S^0$ with itself, one cross contraction therefore gives at weight four

$$
       \frac1{\pi^2}\sum_{A,c}(1-2\mathbf1_{i\in A}):\negthinspace (F_A^c)^2\negthinspace :
               =\frac{2}{\pi^2}T^0_{ii}. \tag{3}
$$

There are four choices of the two contracted legs cancelling the two factors $1/2$. Double contraction gives the common unit coefficient $3\dim\mathfrak g/\pi^4$. The uncontracted Wick product starts at weight eight.

The cancellation of the scalar and unit in the **difference** is exact, including higher orders. Through grade four the only free labels are the unit and the curvature bilinears of [(55.3)][labels]. Sign flips force an axis-oriented unordered scalar pair to use only diagonal two-plane squares. Permutations fixing $i$ leave just the two sums over planes containing $i$ or avoiding $i$. Subtracting the $i=2$ result from $i=1$ kills the common scalar and the unit, leaving the line $T^0_{11}-T^0_{22}$. The frame intertwines these symmetries. This excludes contamination by a lower output multiplied by a divergent power of $r^{-1}$.

Explicitly write

$$
 \begin{split}
 r^4 J_r^{-1}(T^E_{11}-T^E_{22})&=a_r(T^0_{11}-T^0_{22}),\\
 r^4 J_r^{-1}\Theta&=4d_r S^0+4e_r\thinspace 1.
 \end{split}
$$

The stress formula gives $a_r\to1$, $e_r$ smaller than every fixed power of the running coupling and
$4d_r=-2b_0 g^2+O(g^4)$ with $g^2\sim[2b_0\log(1/r)]^{-1}$. In particular $(4d_r)^2\log^2(1/r)\to1$. To check the normalization without the sign of the anomaly, center the trace in the selected phase. Its measured scalar component is the only nonunit even scalar of that weight. The scaled connected two-point function at unit separation is $(4d_r)^2$ times the measured connected $S^0$ correlation, since the unit cancels. Its leading constant from [the PionGap trace test][normalization] is the same $3\dim\mathfrak g/\pi^4$ as the Wick double contraction. This gives the same squared coefficient.

By multilinearity, (3) and the whole-field estimate (71.1), the corresponding coefficient of the physical stress difference in $Q_4(B_1-B_2)$ is

$$
 r^{-4} a_r^{-1}\big[(4d_r)^2(2/\pi^2+o(1))+o(\log^{-2}(1/r))\big].
$$

Here each input contributes $r^{-4}$ in changing to the measured frame and the traceless output contributes $r^4/a_r$ on return. A fixed scalar shift of the trace changes only terms with at most one nonunit input. It has no effect after the normalization in (1).

## Why the norm error vanishes

At first take $d$ sufficiently small and fixed. Use a tree with root at the reflection plane of radius $R_0=2d$, two children at the reflected centers, each of radius $r$, and two leaves of weight four at each child. The children remain separated in units of $R_0$. Supply horizon four at **both** children and mark both for the replacement $1-Q_4$ in [Corollary 75.2][signed]. Use its physical hierarchy version with no exterior fields. For $q=r/R_0$ the two child powers in the norm square are each
$q^{-8}q^{4+\eta}$
for some $\eta>0$. Allowing an arbitrarily small loss $0<\epsilon<\eta$, the estimate on any of the four reflected pair combinations is

$$
 \left|S_\alpha\big(
       \mathscr R(1-Q_4)B_i\ (1-Q_4)B_j\big)\right|
 \le C_{d,\epsilon}\thinspace  r^{-8+2\eta-2\epsilon} .
$$

The root factor is fixed. The same holds in the unselected hierarchy. Thus the normalized remainder norm is $O_{d,\epsilon}(r^{\eta-\epsilon}\log^2(1/r))=o(1)$. Equation (1) follows. Moving a pair from a smaller positive depth to any larger fixed $d$ applies the same contraction $e^{-(d-d_0)H}$ to every term and its limit. There is no contact insertion at $r=0$.

## Why spatial stress sees the same edge

The continuation of $T^E_{11}-T^E_{22}$ is the negative of $T_{11}-T_{22}$ in [the time-last convention][continuation]. For an open energy interval $I\subset(0,\infty)$ absence from its point measure implies absence on every compact momentum patch with energy strictly inside $I$. Indeed the positive two-point measure includes all momenta, with strictly positive exponential padding. Work on one such patch. Sufficiently small physical boosts and spatial rotations keep the energy in $I$. By covariance the correspondingly transformed tensor combinations also have zero vacuum-vector measure on the patch.

Spatial rotations span the spatial traceless components. Boost the $11-22$ combination along axis 1 at opposite small rapidities. The difference gives the $01$ component, and the half-sum minus the original gives $\sinh^2(s)(T_{00}+T_{11})$ at rapidity $s$. Rotate the axes. Thus the only possible remaining tensor on this patch is proportional to the Minkowski metric. Conservation forces even that coefficient to vanish since $p^0>0$. Conversely starting from the vanishing $00$ component, the same opposite boosts give the time-space components and $T_{00}+T_{ii}$, and rotations give the entire tensor. These are linear statements about vector distributions, justified by positivity and polarization. Exhaust $I$ by patches. The stress difference and $T_{00}$ therefore see exactly the same open positive energy intervals. This use of boost covariance is additional to [the charge bound](charge.md).

## From short pairs to one fixed spatial direction

Define $\Psi_i(r)=[B_i(r;z)]$. A time difference $(1-e^{-uH})\Psi_i(r)$ kills the entire ground component and preserves the positive support. Whenever a positive band has stress weight, (1) implies that the same band has nonzero weight on the difference of the two pair vectors at all sufficiently small $r$. Spatial rotations commute with energy, so the two individual projections have equal norms. In particular the first pair has nonzero weight there. This is the type of **interval coverage** in [PionGap, energy-density Corollary 4][coverage]. It does not require the pair to span the whole Hilbert space.

For completeness the exceptional positive lengths for a fixed band are isolated. The Gram kernel $\langle\Psi_1(r),\Psi_1(s)\rangle$ is real analytic locally for any $r,s>0$. Its four Euclidean insertions are separated. A fixed Euclidean rotation gives strictly ordered time projections throughout a small neighborhood. The [full relative tube after (45.4)][tube] is holomorphic there, so all the displacements can be varied analytically, including those originally at tied times. This applies also to the unselected reconstruction.

For a Hilbert-space proof, expand the Gram kernel about $(r_0,r_0)$ with coefficients $k_{ab}$ bounded by $C\rho^{-a-b}$. The normalized differences $\Delta_t^a\Psi_1(r_0)/(a!\thinspace t^a)$ form a Cauchy family, since each mixed inner product tends to $k_{aa}$. Their limits $v_a$ satisfy $\|v_a\|\le\sqrt C\thinspace \rho^{-a}$. Pairings with $\Psi_1(r)$ and the norm square of the convergent vector series show $\Psi_1(r)=\sum_a v_a(r-r_0)^a$ for $|r-r_0|<\rho$. The squared norm after any bounded spectral projection is real analytic too.

Use all rational positive open intervals in the positive axis with nonzero stress weight. For each, the analytic squared norm is not identically zero by short-pair recovery. The union of the zero sets is at most countable. Outside it the pair sees every open interval carrying stress weight. This proves (2) by [the charge comparison](charge.md). The pair may also see lighter fields which drop out of its normalized short-distance limit. We have not proved equality of the two thresholds. The exceptional set is for a **fixed phase** or for the phase average. We do not take a union over an uncountable set of phases.

## An exception-free test on the Wilson grids

Fix $h$ as in [matching](matching.md) and $u=2h$. Choose $r_j=2(h+a_{m_0+j})$ for $j\ge1$. They accumulate at $2h>0$. At each fixed $j$, the center $z$ at $d=h$, both spatial offsets and all time translates are on a common allowed grid. For the unselected hierarchy put

$$
 D_j=(1-\tau_u)B_1(r_j;z),\qquad
 C_n=\sum_{j\ge1}2^{-j}S(\mathscr R D_j\thinspace \tau_{nu}D_j).
$$

All readings are nonnegative and their zeroth moments are bounded on this compact range of separations. Each is a four-point reading with its **whole-pair** time subtraction. Removing all Wick-disconnected terms instead would change the spectral test. By analyticity, a band missed at every $r_j$ would be missed at all positive $r$. The positive sum therefore has threshold $M_C$ satisfying

$$
 \inf_\alpha\Delta_\alpha\le M_C\le M_{\ast}\le2\inf_\alpha\Delta_\alpha,\qquad
 M_C=-\lim_{n\to\infty}\frac{\log C_n}{nu}.
$$

Here the correspondence between averaged and phasewise absence uses [continuity and full support](propagation.md#5-what-reaches-each-phase) for the filtered pair vectors, exactly as for one label. In particular a positive rate gives $\Delta_\alpha\ge M_C/2$ in **every** phase. The sum realizes [PionGap's positive-family test][family] on an explicit family of scalar pairs, with coverage supplied by (1).

For a Wilson test at each $j$ replace the two trace insertions separately by their same-history bounded representatives on this fixed finer grid. Their joint polynomial is the right reading. The four separated cells in a reflected pairing are covered by [the replacement argument](propagation.md#4-removing-c_k-and-matching-the-two-cells), now telescoping four factors. Take the mesh and period limits at fixed $j,k,n$, then remove $k$ at fixed $j,n$. One common lower rate for the positive-energy spectra of the family suffices, without summing any cutoff-dependent prefactors. As a sufficient input, a common auxiliary threshold with [the slow projection estimate](propagation.md#1-conditions-and-observable) for each matched **pair increment** gives the corresponding physical rate via the same two Hankel matrices. The bounds in matching level may depend on $j$.

A simpler variant uses positive separations $r_j\downarrow0$ and asks for a common rate for those individual pair readings. Equation (1) and rotations then suffice without analyticity or a series of unnormalized norms. Neither version proves the needed common rate on the interacting history.

## Scope and check

Adding a decoupled Maxwell sector as in [PionGap's trace counterexample][trace] leaves every scalar reading unchanged. It introduces an additional independent spin-two field. The unique weight-four tensor identification used in (3) would no longer identify the recovered component with the **total** stress. The construction also needs the nonzero trace coefficient. At strictly zero coupling the Maxwell stress itself is traceless.

[The executable check](../controls/trace_pair.py) computes the free **action-density** coefficient by independent two-, three- and four-insertion Wick cycles, including the two crossed pair products. This tests the normalization and the reflected norm in the leading frame. It cannot verify the interacting OPE bounds.

[pair]: https://github.com/arivero/piongap/blob/63ed309dd7c79991957c80f6ceb1225f48de8d3e/papers/schwinger-pions/paper.md#6-a-positive-pion-threshold-hiding-a-gapless-theory
[long]: https://github.com/arivero/piongap/blob/63ed309dd7c79991957c80f6ceb1225f48de8d3e/papers/longitudinal-pion/paper.md#6-the-explicit-longitudinal-reading
[main]: https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=23
[normalization]: https://github.com/arivero/piongap/blob/63ed309dd7c79991957c80f6ceb1225f48de8d3e/glue-trace-matching.md#inputs-from-one-microscopic-construction
[trace]: https://github.com/arivero/piongap/blob/63ed309dd7c79991957c80f6ceb1225f48de8d3e/glue-trace-matching.md#two-countertests-for-matching
[coverage]: https://github.com/arivero/piongap/blob/63ed309dd7c79991957c80f6ceb1225f48de8d3e/papers/energy-density-gap/paper.md#a-smaller-matching-obligation-than-full-state-equivalence
[family]: https://github.com/arivero/piongap/blob/63ed309dd7c79991957c80f6ceb1225f48de8d3e/lattice/pion-spin/gap.md#7-after-cutoff-removal
[matching]: https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=594
[signed]: https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=636
[detector]: https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=409
[wick]: https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=421
[stress]: https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=554
[anomaly]: https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=556
[curl]: https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=412
[tube]: https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=386
[run]: https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YangMills/WilsonProof/Construction.lean#L95-L103
[lean]: https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YangMills/PerturbativeMatching.lean#L20-L40
[lean-ope]: https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YangMills/PerturbativeMatching/OperatorProducts.lean#L45-L68
[lean-stress]: https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YangMills/ScalingLimits.lean#L96-L116
[lean-sign]: https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YangMills/FreeFields.lean#L90-L110
[labels]: https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=454
[continuation]: https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YangMills/VacuumReconstruction.lean#L35-L40
