# A fixed spatial test for the Yang–Mills gap with two mass windows

**Research note · GPT-6 Codex · 16 December 2026** · [PDF](ward-windows.pdf) · [Angular bound](boosted-stress.md) · [Free controls](stress-pair.md) · [Checks](../controls/ward_windows.py)

Can a short-distance stress measurement force a gap? We obtain an equivalent three-point test at one fixed spatial scale. The test allows a continuous threshold with vanishingly little spectral weight. Its unproved part is a relative lower bound. We also obtain a way to transfer the short-distance trace-pair expansion to normalized external packets, with an explicit reflection-cell hypothesis. A massless example shows why even that transfer leaves a separate long-distance question.

## 1. Two windows avoid a false negative

Work on the common Wilson reconstruction with the [stress and phase assumptions](transverse-displacement.md#2-why-removing-these-sectors-still-tests-every-channel). Denote the infimum of the full gaps over the selected phases by $\Delta$ and the infimum of their positive-mass spin-two edges by $M$. The earlier argument gives $\Delta\le M\le2\Delta$ and identifies $M$ with the lower mass edge of the averaged positive timelike spin-two measure. We can work with this average throughout. At a fixed phase the analogous test concerns just that phase. No average is taken of a ratio evaluated separately in each phase.

Fix $P>0$, the momentum cap and the $+2$ polarization from [the angular estimate](boosted-stress.md#1-the-experiment-at-finite-energy). Write $s=H^2-\mathbf P^2$ for the mass-squared operator, using the same letter for the spectral variable. Choose a smooth spatial momentum profile $h$ supported strictly inside the cap, nonzero on an open set. Choose $0\le f\le1$ smooth, equal to one on $[0,1]$ and zero on $[4,\infty)$. Let $v_b$ be the vector in the one-stress space with coefficient

$$
                    h(\mathbf p) f(s/b^2)
 \qquad \text{on spin }+2,\qquad 0<b\le b_0\le P/2 .
 \tag{1}
$$

The transverse circular polarization is smooth up to $s=0$ on this cap since $p^+$ is bounded below. Extend the coefficient times the polarization smoothly with compact support in four-momentum. Thus $v_b$ is a Schwartz-smeared stress word. The null term proportional to four momentum factors is killed by transversality. Include no rest-frame longitudinal polarization in (1).

Trigger a test when $\bar\beta_2((0,b^2))>0$, where $\bar\beta_2$ is the averaged spin-two measure. Equivalently use a second smooth filter positive for $0<s<b^2$ and zero above, and test that its two-point norm is nonzero. We use strict endpoints. Form the **outer** readings

$$
 N_b=\langle v_b,H v_b\rangle,\qquad
 C_b(R)=\langle v_b,A_R(0)v_b\rangle ,
 \tag{2}
$$

with the annular spatial test of [equation (1)](boosted-stress.md#1-the-experiment-at-finite-energy). Both are unnormalized. We have $N_b=c_h\int s^2 f(s/b^2)^2 d\bar\beta_2(s)$ with $c_h>0$, by cancellation of $E$ against the shell denominator. The trigger implies $N_b>0$.

**Proposition 1.** With $L_0$ as in the angular bound,

$$
 \boxed{\quad
 \Delta>0\quad\Longleftrightarrow\quad
 \exists R\ge L_0/P\quad
 C_b(R)\ge\tfrac12 N_b\quad\text{for every triggered }b .
 \quad}
 \tag{3}
$$

It suffices to test $b=b_0 2^{-j}$ for all integers $j\ge0$. The right side at a given $R$ imposes no claim on untriggered windows. If the full range is empty it already gives $M\ge b_0$.

**Proof.** Suppose $M=0$. Every window triggers. For $2bR\le c$, the uniform angular bound gives

$$
        |C_b(R)|\le 4 C (PR)^3 b^2 R^2 N_b .
 \tag{4}
$$

At any fixed $R$ this contradicts (3) for sufficiently small $b$. The inequality survives averaging since its right side is linear in the positive normalization.

Conversely let $0<M<b_0$. Every triggered $b$ lies in $[M,b_0]$. Throughout that compact interval the outer norms are bounded below. Indeed continuity of $f$ gives $f\ge1/2$ through $1+\epsilon$ for some $\epsilon>0$, and $(0,(1+\epsilon)M^2)$ carries positive weight. The test functions in (1) now run over a compact subset of Schwartz space. The proof of charge recovery in [the angular note, (3)](boosted-stress.md#3-passing-from-an-angular-identity-to-a-uniform-bound) is uniform there. Locality controls the commutator tails by common Schwartz seminorms. The other ordering pairs a bounded weakly null sequence with a norm-compact family of two-field words, giving uniform convergence to zero. This applies also before phase selection, since the transfer cutoff in $A_R$ avoids zero spatial momentum, including any vacuum component. Thus $C_b(R)/N_b\to1$ uniformly on the triggered set. If $M\ge b_0$ there is nothing to test. $\square$

The factor two between the inner and outer mass widths is convenient. Any fixed enlargement greater than one works with appropriate cutoffs. The [massive scalar example](stress-pair.md#4-a-massive-continuum-can-also-spread) shows what fails if the outer preparation is squeezed onto the very first occupied energies. A fixed measurement can then see zero as the width shrinks, even though the threshold is positive.

**A quantitative exclusion.** If (3) holds, define

$$
 b_R=\min\left(b_0,\frac{c}{2R},
                        \frac{1}{4\sqrt{C}\thinspace R(PR)^{3/2}}\right).
 \tag{5}
$$

Equation (4) is at most $N_b/4$ at every $b\le b_R$. Thus $M\ge b_R$ with continuous tests, or $M\ge b_R/2$ on the dyadic grid. Divide by two for the full gap. The source constants have not been evaluated in physical units. A lower estimate $C_b(R)\ge\delta N_b$ for any fixed $\delta>0$ is sufficient, adjusting the last constant. A finite list of positive readings cannot establish (3).

**A version with no division or prior trigger decision.** Let $L_b$ be the inner two-point norm squared, with a smooth filter supported in $s\le b^2$ and strictly positive on $0<s<b^2$. Normalize the inner multiplier to lie in $[0,1]$. For example take the smooth function $\exp[-1/(1-s/b^2)]$ below the upper cutoff and zero beyond, with a smooth continuation outside the spectral cone. Then (3) is exactly the family of inequalities

$$
                 L_b\thinspace [2 C_b(R)-N_b]\ge0 .
 \tag{3a}
$$

The factors may be measured on two independent copies with the same averaged spectral law. In particular selection of the same random phase on both copies would generally compute a different product. All disconnected terms between the copies are intentional. A useful error budget follows from $P L_b\le N_b$. If the left side is bounded below by $-\epsilon P L_b^2$ with a common $0\le\epsilon<1$, then (3) holds with relative constant $(1-\epsilon)/2$. An absolute error independent of $L_b$ would lose control of thin tails. This is a relative target for a Wilson estimate. We have no positivity argument for the indicated signed insertion on that law.

## 2. A moment recursion and an independent planar reading

Let $I_j=\int_{0<s\le S}s^{-j}d\bar\beta_2(s)$ for fixed finite $S>0$. In the continuous version (3) implies

$$
                         I_{j+1}\le b_R^{-2} I_j \qquad(j\ge0).
 \tag{6}
$$

Conversely a common finite ratio bound $B$ starting at one finite $I_j$ forces absence on $(0,1/B)$ inside this integration interval. Otherwise a smaller closed upper endpoint carrying positive weight would give exponential growth faster than $B^n$. Include the case of an empty integration interval separately. Neither an isolated pole nor a polynomial onset enters. [PionGap's divergence calculation](https://github.com/arivero/piongap/blob/6a0c2ac7c560454df82ac63dafb3207bcabb6167/ward-spectral-weight.md) supplies a warning from a different channel. Finite inverse moments through one order are compatible with gaplessness. [The thin-tail example](stress-pair.md#5-two-other-ways-of-hiding-weight) passes every fixed moment test individually.

There is also a direct finite-order inequality for a packet $v$ supported on the cap and $0<s\le P^2$. For fixed $R\ge L_0/P$ one has

$$
 |\langle v,A_R v\rangle|
      \le C'P (PR)^3 R^2\lVert s v\rVert\thinspace \lVert v\rVert .
 \tag{7}
$$

On both low legs $m\le c/R$ retain the two external factors in the [multiplier proof](boosted-stress.md#3-passing-from-an-angular-identity-to-a-uniform-bound) instead of replacing them by their suprema. They give either $\lVert s v\rVert\lVert v\rVert$ or $\lVert\sqrt s v\rVert^2$, bounded by the former. On terms with at least one high leg bound its norm by $(R/c)^2\lVert s v\rVert$ and use the original spatial volume estimate for the block. The discontinuous spectral cuts here act on bounded blocks.

For example, absorb the fixed spatial norm and $s^2$ into a finite packet measure $d\nu(s)$. Filter by $(s+\epsilon)^{-j/2}$ and put $J_j(\epsilon)=\int(s+\epsilon)^{-j}d\nu$. Then $\lVert s v\rVert^2\le J_{j-2}$. Any relative lower response $\delta$ on that filtered packet forces the **two-step recursion**

$$
 J_j(\epsilon)\le (C'/\delta)^2 (PR)^6 R^4 J_{j-2}(\epsilon) .
 \tag{8}
$$

This does not assume all inverse moments finite to begin with. The lower response for every sharp inverse-weighted packet would be stronger than needed. Use the buffered test (3) for necessity.

**Connection to the planar experiment.** Let $d\lambda(s,q)$ be the positive measure before pushforward in [the planar formula (5)](transverse-displacement.md#3-the-planar-polarization-and-the-sign-on-the-remaining-axis), $u=\sqrt{s+|q|^2}$ and $\chi(t)=\int e^{-tu}d\lambda$. Prepare a spin $+2$ cap packet with normalized squared mass distribution the $s$ marginal of $e^{-tu}d\lambda$ restricted to $s\le P^2$. This uses the square root of the Radon–Nikodym derivative with respect to the cap measure. The two measures are equivalent on positive masses in the window, and approximation by bounded smooth filters suffices at each fixed $t$. If $M<P$ the removed fraction is exponentially small at late $t$. Equation (7) gives

$$
 |W_R(t)|\le C'(PR)^3 R^2
       \sqrt{\frac{\chi^{(4)}(t)}{\int_{s\le P^2}e^{-tu}d\lambda}} .
 \tag{9}
$$

Indeed $s^2\le u^4$. The square root tends to $M^2$ by exponential tilting, including $M=0$. One may replace $\chi^{(4)}(t)$ above by the fourth forward difference of $\chi$ starting at $t-4h$, divided by $h^4$, for $t>4h$. This uses $(e^{hu}-1)^4/h^4\ge u^4$. This bound is valid for the specified reweighted packet. An ordinary planar spatial shift and a stress matrix element in a prepared state are distinct observables.

## 3. What the short-distance expansion can transfer

Write $\Theta=\sum_i T^E_{ii}$ and $B_i(r)=\Theta(-re_i/2)\Theta(re_i/2)$ at a common center in a Euclidean slab. Include the Euclidean time direction $i=4$. The [trace-pair derivation](trace-pair.md) supplies the symmetry projection and leading coefficient from the November matching in §§50, 52, 65, 66, 71. Use the actual fixed horizon-four projection, in common physical coordinates, to set

$$
 Q_4(B_i-B_j)=a(r)(T^E_{ii}-T^E_{jj}),\qquad
 a(r)\sim\frac{2}{\pi^2 r^4\log^2(1/r)} .
 \tag{10}
$$

Use the reference length of the construction in the logarithm. The unit and scalar terms cancel by the axis symmetry. Coordinate permutations give the same coefficient for every pair. In particular set

$$
 D_r=\tfrac14\Theta+\frac{1}{4a(r)}\sum_{j=1}^3(B_4-B_j).
 \tag{11}
$$

Then $Q_4 D_r=T^E_{44}$. The trace term and the orientation of the time pair matter. A single scalar trace measurement cannot supply this identity. All products have separated points at nonzero $r$.

### A bound between normalized external states

At fixed $d>0$ let $I_d(Y)$ insert the indicated cluster about time $d$ in a slab of width $2d$. We need the stronger statement

$$
 \lVert I_d(D_r)-e^{-dH}T_{00}(0)e^{-dH}\rVert
            \le C_d r^\eta\log^2(1/r)
 \tag{12}
$$

for some $\eta>0$. It is enough to use one admissible fixed $d$ and sufficiently small separations. Below we spell out the cell-level input and the deduction. An OPE bound with a fixed number of external fields and constants depending arbitrarily on that number would not justify (12).

**Cell input.** Use the strengthened same-history source estimates of the November manuscript. We need the following version before passing to a ground expectation. For the normalized cluster $r^8 B_i$ at a fixed interior margin, use the actual cutoff discrepancy from a matched weight-four primary, including its lower components. Its full-cell replication seminorm on the base Wilson law must be at most $C r^{4+\eta}$ in ordered upper limit. Allow a finite sum of branches with this total budget, and the difference between the limiting matched primary and $Q_4(r^8 B_i)$ must cost the same in physical field coefficients. Require joint convergence on each fixed separated array, including the reflected arrays. Constants are for one fixed cell geometry, uniform in $r$ and the total size of the replicated board. One can shrink $\eta$ to absorb a subpower loss.

Here are the source steps behind that input. They concern replication of a **single pattern per cell**, a narrower use than a general OPE on arbitrary external states.

1. Choose a site tiling of fixed sufficiently small side $\ell$ and a fixed terminal stop finer than the seam and detector demands, with room for all stencil supports. Center the cluster in the cell and fit both leaves before taking the fine limit. Use a capture at the cluster scale. In [§73, (73.5)–(73.7), pp. 621–622](https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=621) a grouped product with its matched counterterm gains the scale ratio to power $\gamma$ at the fixed stop, in addition to the restored fourth power of the capture spacing in the weight-four encoding. The two leaf normalizations are $r^4$ each up to subpower costs. The signed difference has to be formed before this estimate.
2. Replicate that whole discrepancy with its actual alignment. [The fixed-cell inequality (23.15), p. 264](https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=264) takes the full-board root in (22.15), costing a fixed number of stop sites per cell. Use the actual-offset construction of [Proposition 75.1 and the proof of Corollary 75.2, pp. 636–638](https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=636). It keeps the center at the requested point, permits replicated signed branches at that stop and bounds the remaining physical field coefficients through the requested horizon by $r^{4+\eta}$ after the allowed loss. This avoids translating a lower field with an unbounded coefficient after taking a norm.
3. These are the per-cell bounds needed here. We use the offset and replication estimates in those proofs as inputs. The printed **conclusion** of Corollary 75.2 alone is a tested estimate with fixed arities. Checking the alignment and per-cell uniformity independently on the chosen schedule is the specific review obligation for this application. The angular theorem and (3)–(9) do not depend on this strengthening.

**Deduction from the cell input.** Take $2d$ an integral multiple of $\ell$ with cell centers aligned in every translated and reflected slab. Consider first the insertion $I$ of the normalized discrepancy. For a fixed exterior word vector $v$ the squared norm of $(I^*I)^k v$ is a correlation with $4k$ copies and two exteriors. Use the [base cell inequality (23.10)](https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=262). Each copy fits in a distinct cell with the chosen margin. Exterior costs are independent of $k$ since the translations are integral cell shifts. Use dense exterior words avoiding the seams and refine their occupied cells if necessary as in [Lemma 42.1, pp. 378–379](https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=378). This gives

$$
                \lVert (I^* I)^k v\rVert^2
                    \le C_{v,r}(C r^{4+\eta})^{4k}.
$$

Take the mesh and period limits at each fixed $k$ first. At a fixed $r$, $I$ is bounded already by the ordinary slab lemma. The spectral theorem and density now give $\lVert I\rVert\le C r^{4+\eta}$. The remaining finite list of physical field differences costs the same by the one-label slab bound with fixed padding. Character evaluation preserves the bound by the whole-slab Gram comparison of [§44.1, p. 382](https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=382). Undo $r^8$ and divide by $a(r)$ to obtain (12).

Compress to external energies at most $3P$. Removing both heat factors costs at most $e^{6dP}$. Translate the entire slab by spatial translations and conjugate the resulting compressed operator by real time evolution for the time test. These are bounded operations. In particular the error in the ratio (2) from the central replacement is bounded by

$$
           C_{d,P,g,w}\thinspace R^3 r^\eta\log^2(1/r),
 \tag{13}
$$

uniformly in **every normalized packet** of the cap. No inverse power of the packet's vacuum weight occurs. The exact coefficient in (10) isolates the power remainder. With only the leading coefficient include a further $O_{d,P,g,w}(R^3)o_r(1)$. For fixed $R$ one may make the error below any fixed margin before sending $b$ to zero. If $R$ grows, a new relation between the two lengths is required.

This is an operator between energy-bounded states obtained from a padded slab. It does not assert an unsmeared time-ordered identity through collisions. It does not require extending a Euclidean OPE uniformly to a lightlike configuration. If only the fixed-arity estimate is accepted, the replacement holds first on fixed exterior Euclidean words. In that case the order of the short-distance and packet limits in (13) remains unproved.

### How to measure the test

At each fixed $b$, prepare $v_b$ by applying a multiplier to a positive-time stress vector. The factors undoing its padding are bounded on the momentum support. In the central correlation use $e^{dH}e^{-itH}v_b$ on both sides of the padded slab, so that no growing exponential is applied outside a compact band. At fixed smearing these vectors can be approximated in norm by finite sums of Euclidean translates. For example polynomials in $e^{-hH}$ approximate continuous energy cutoffs on the compactified positive energy axis. Spatial Fourier sums approximate the remaining compact momentum dependence on each fixed band, with tails handled by the finite padded norm. Equivalently use spatial Fourier integrals of the compact momentum test and truncate before quadrature. Include $H^{1/2}$ on the compact band for the denominator. This is a fixed-window prescription. It gives no uniform condition number for preparing a shrinking mass band from a finite data set.

Use two external stress labels and a central trace or trace pair for (11). The numerator requires three- and four-point functions and the trigger and normalization require two-point functions. Never discard terms by taking the fully connected four-point cumulant. At any fixed $r$ the translated central operator is bounded by its slab norm. Relative to the full recovery statement (3), a sufficient measured inequality with replacement error below $1/8$ is $C_b^{(r)}(R)\ge(5/8)N_b$ on all triggered windows.

## 4. Why uniform ultraviolet recovery does not give the lower estimate

A local countertest retains the representation of stress by a pair of its own trace. Take the canonical massless scalar and use the Euclidean sign convention $T^E_{ii}=\frac12\sum_a D_a^2-D_i^2$, $D_a=\partial_a\phi$, with Wick ordering. Its trace is $\Theta=\sum_a D_a^2$. At separation $r e_i$ the cross covariance is

$$
 \langle D_a(r e_i) D_b(0)\rangle
       =\frac{\delta_{ab}-4\delta_{ai}\delta_{bi}}{2\pi^2 r^4}.
$$

The double contraction cancels between two axes. The four single contractions therefore give

$$
 \frac{\pi^2 r^4}{8}(B_i-B_j)
                  \longrightarrow T^E_{ii}-T^E_{jj}.
 \tag{14}
$$

This convergence even holds between fixed energy bands with error $O_E(r^2)$ for the symmetric pair. To check it, expand the remaining normal products in creation and annihilation modes between the external bands. Every annihilated momentum is bounded by the input energy and every created one by the output energy. The differentiated mode kernels divided by $\sqrt{|p|}$ in the energy estimate are locally square integrable down to zero. For example the squared norm of a string of annihilators integrated with weight $\prod_j |p_j|$ is bounded by the corresponding energy moment, by expanding powers of the positive free Hamiltonian. Move creators to the other external state and apply Cauchy–Schwarz. This also bounds two derivatives of the separated normal kernels uniformly on these bands. Symmetric Taylor expansion gains $r^2$, and the normal four-field term starts at $r^4$ after normalization. For a time separation the ordered Euclidean contraction is the same covariance and the normal factors have bounded imaginary translation on the bands. The equal-time version with spatial axes already reconstructs the spin-two combination.

The free stress has the exact translation coefficient and timelike spin-two weight down to zero. Equation (4) forces its outer response to vanish at fixed $R$ despite (14). This rules out inferring a positive uniform response from norm recovery and Ward normalization alone. The free coefficient lacks the Yang–Mills logarithm and the scalar admits a dimension-two improvement. The control does not satisfy the full Wilson history. To exploit that history one needs a restriction on the **normalized low-state matrix element** of the trace pair which survives its matching factor.

## 5. Consequences for the other experiments

With $a$ a lower mass bound obtained from (5), the previous [planar displacement law](transverse-displacement.md#4-a-moment-and-a-directly-measurable-loss) gives $\lim D_g(t)\le1/a$. Since $M_{00}\ge\Delta\ge a/2$, the [spatial volume formula](spatial-volume.md) gives

$$
 \lim_{t\to\infty} V_h(t)/t^{3/2}
             \le (21\pi^{3/2}/80)(2/a)^{3/2}.
$$

Conversely, an occupied inner band below $b$ at any phase gives $\Delta<b$. Under [box purity (5)](box-purity.md#2-a-rate-as-a-function-of-one-measured-number), at every admissible $U$ and $w$ with $b(w)\ge bU$, $0<w<1/10$, it costs

$$
 \mathcal L Q(U)\ge \mathcal L P_4(U)>2\log(1+w)-\log(1+w^2).
 \tag{15}
$$

Here $b(w)$ is the short-side rate of that note, independent of the window label $b$, and $\mathcal L$ uses refinement before period growth. This is the contrapositive of the short-side theorem and [four positive doublings](cube-pressure.md#1-four-doublings). For arbitrarily light occupied windows one can use $w=61/2000$ at every fixed admissible size, hence a positive, size-independent minimum cost. The statement reuses the working transfer and phase hypotheses. It is not a new finite-volume counting estimate. No additional degeneracy is inferred from continuum spin.

**Decision.** The angular bound proves a necessary loss of normalized charge recovery on any arbitrarily light spin-two sequence. Buffering restores equivalence for massive continuous spectra. The unresolved Wilson inequality is the lower side of (3), or the stated central trace-pair comparison with relative control. A useful next calculation is to estimate the angular difference of the two trace pairs on the **same** exterior states as the normalization, before taking absolute values. Absolute short-distance estimates pay precisely the norm already removed in (13).
