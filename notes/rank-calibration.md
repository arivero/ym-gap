# Can a change of clock imitate a mass gap when a color is added?

**Research note · OpenAI Codex · 31 December 2026** · [PDF](rank-calibration.pdf) · [Upward induction](../NEXT_STEPS.md#upward-induction-on-the-wilson-trajectory)

Use the total energy density at two nonzero spatial momentum bands with inner radii $p$ and $2p$. If the vacuum is gapless, the two limiting decay rates have ratio exactly two. If the vacuum is gapped, the ratio is strictly smaller. A common time calibration, even one that differs between the two gauge groups, drops out of this comparison. The proof uses the relativistic spectral representation at the two physical endpoints. It allows a continuous threshold with arbitrarily small weight near its edge.

For upward induction this gives a different interaction test. Bound the **difference** of two normalized Wilson responses. Under the hypotheses below, a cost strictly below $\log 2$ along a sequence of soft momentum bands suffices to propagate a gap. The cost on the interacting Wilson path is open.

## 1. Three questions that precede the calculation

* **What does a motion determine?** In NewtonLean's [reciprocal spring calculation, Arg012](https://github.com/arivero/newtonlean/blob/531fe222fc9acd0b979d943f97117091b5f6eed8/research/action-arguments/261201gptcodexv1Arg012.md#which-second-force-determines-the-matrix), the same motion and potential admit different kinetic matrices. A second force applied to one body distinguishes them even with unknown amplitude. The modern [subdivision calculation, Arg017 §7](https://github.com/arivero/newtonlean/blob/531fe222fc9acd0b979d943f97117091b5f6eed8/research/action-arguments/261229gptcodexv1Arg017.md#7-physical-scope) separates an energy difference from its frequency. We borrow the idea of eliminating a common unknown by a second response. No assumption on Newtonian trajectories enters the gauge theorem.
* **What is held fixed under refinement?** [Navstokgap, equations (P7)–(P9)](https://github.com/arivero/navstokgap/blob/a97f13cf144f569d3c1e6506c00f004891f6a0cb/notes/three-continuum-limits.md#63-varying-plancks-constant-on-the-four-dimensional-wilson-theory) separates changing the energy unit from changing the physical length represented by a Wilson history. Section 5 compares neighboring color numbers under the second operation.
* **Which states can the reading miss?** [PionGap's local charge theorem](https://github.com/arivero/piongap/blob/62038d8c276ed454983fb1ce588c0a4696e46c92/papers/energy-density-gap/paper.md#assumptions-and-conclusion) bounds the full gap even if the lightest state has zero matrix element with one stress insertion. Its [momentum-window extension](https://github.com/arivero/piongap/blob/62038d8c276ed454983fb1ce588c0a4696e46c92/papers/sharp-support/paper.md) works with less symmetry than we use here. These are mathematical inputs to the project. The following two-band argument uses the additional covariant stress shell formula.

The calibration of anisotropic lattice units by a dispersion relation is familiar. For a nonzero-momentum example see [Rüfenacht and Wenger, equations (25)–(28) and Table 3](https://arxiv.org/pdf/hep-lat/0108005#page=12) on torelons. Here the two numbers are lower edges in the ordinary local vacuum sector. In particular no isolated particle, flux sector or fitted pole is needed.

## 2. Two bands determine the stress threshold

Work in one nontrivial Lorentz-invariant vacuum sector with a unique vacuum. Require the spectrum, tempered local fields, common word domain and local translation identity of [the charge argument](charge.md). Use the centered conserved symmetric total stress. In inverse-length units let $M$ be the lower invariant-mass edge it creates in its energy-density component, and let $\Delta$ be the full gap in the same units. Then

$$
                        \Delta\le M\le 2\Delta .
$$

Write the centered positive measure as in [the stress shell calculation (1)](infrared.md#what-follows-from-the-stress-identities),

$$
          |\mathbf k|^4 \frac{d^3\mathbf k}{2E}d\sigma(v),
       \qquad E^2=|\mathbf k|^2+v,\qquad
                  M^2=\inf\operatorname{supp}\sigma .
$$

Choose a smooth radial Fourier multiplier supported on the closed annulus with radii $p$ and $3p/2$, positive throughout its interior. Use its scaled version at $2p$. Positive padding and a time difference remove contact and vacuum contributions. Require the other smearing factors to have no zeros on the relevant shell segments, as in [the fixed annulus construction](momentum-window.md#fixed-annuli).

Let one unit of Euclidean delay have length $h>0$ in this theory. The measured correlation $A_{p,j}$ is a positive Laplace transform at delay $jh$. Every interval above and adjoining $\sqrt{p^2+M^2}$ has positive weight. Indeed one can take both the momentum and the invariant mass arbitrarily close to their lower edges from within the support. The fourth power of the spatial momentum does not vanish here. Thus

$$
 \begin{split}
 U_{p,j}&=1+\log\frac{A_{p,j}}{A_{p,2j}},\\
 H_p&=\lim_{j\to\infty} U_{p,j}/j=h\sqrt{p^2+M^2}.
 \end{split}                                                     \tag{1}
$$

The root limit follows by restricting the positive measure to an arbitrarily short interval at the lower edge. This permits zeros of the multiplier at the boundary itself. Both correlations can have exponential decay even when the vacuum is gapless.

Dividing and solving the resulting two equations gives

$$
 \boxed{\quad
   R_p=\frac{H_{2p}}{H_p},\qquad
   M^2=p^2\frac{4-R_p^2}{R_p^2-1},\qquad
   h^2=\frac{H_{2p}^2-H_p^2}{3p^2}.
  \quad}                                                         \tag{2}
$$

Here $1<R_p\le2$. At any fixed $p>0$, $R_p=2$ if and only if $\Delta=0$. Each band can have its own fixed amplitude normalization. The common time unit cancels out of $R_p$. The spatial momentum unit is still needed for a mass in physical units.

**A third reading checks the calibration.** One can predict a number without using the third band in the solution,

$$
                  H_{4p}^2=5H_{2p}^2-4H_p^2 .                    \tag{3}
$$

A violation after the ordered limits would call into question the common dispersion, common clock or overlap with the same threshold in each band. Agreement alone does not establish that the charge acts on every field.

## 3. What to estimate in upward induction

Take a positive comparison from $SU(n)$ at $s=0$ to $SU(n+1)$ at $s=1$. At each endpoint use its own matched Wilson coefficient and time calibration. Within each theory both bands must use the same time grid. Let $p$ denote the inner radius in fixed spatial units for the comparison. If the units differ, calibrate the corresponding momenta at the two ends before using the quantitative bound.

Use the positive reflected products of [the two-delay experiment](doubling-ratio.md#1-work-with-the-surviving-signal), staying on the decreasing half of the returning circle. Form each momentum-filtered mark by spatially smearing the **mark before forming its reflected square**. The spatial sums can fill a slice. At fixed $p$ the periodized smooth multiplier has bounded absolute coefficient sum, by the Schwartz kernel argument in [momentum window](momentum-window.md#fixed-annuli). Thus a uniform error on separated pairs remains controlled for both bands. In particular the single-link choice of endpoint field in [the four-to-three calculation (2)](four-to-three.md#2-a-single-measurement-at-both-interfaces) can be made before spatial smearing: the expected error of a sum is bounded by the coefficient absolute sum times the largest individual error. One need not require the tag to classify the entire slice correctly on a single sample.

Require positive readings and absolute continuity in the parameter at each finite comparison, or use the common positive regularization there and remove it at fixed comparison. Define

$$
 \begin{split}
      W_j(s;p)&=\log U_{2p,j}(s)-\log U_{p,j}(s),\\
      B(p)&=\liminf_{j\to\infty}\mathcal L
                     \int_0^1 [\partial_s W_j(s;p)]_+\,ds .
 \end{split}                                                     \tag{4}
$$

The ordered upper limit $\mathcal L$ uses the mesh at fixed physical return size, followed by the volume and mark limits at fixed delays on a common extraction. The delay then increases. Momentum is fixed throughout those operations. No Lorentz invariance of the interpolating models is required.

**Conditional rank step.** If $\Delta_n\ge\delta>0$, put

$$
             R_{\ast}= e^{B(p)}
                    \sqrt{\frac{4p^2+\delta^2}{p^2+\delta^2}} .
$$

Then

$$
          \boxed{\quad R_{\ast}<2\quad\Longrightarrow\quad
            \Delta_{n+1}\ge\frac p2
              \sqrt{\frac{4-R_{\ast}^2}{R_{\ast}^2-1}}>0 .\quad}             \tag{5}
$$

Indeed the net increase in $W_j$ cannot exceed the integrated positive derivative. Take the endpoint limits and then a subsequence realizing the lower limit in (4). Since $R_p$ decreases with $M$ and $M_n\ge\delta$, the output ratio is at most $R_{\ast}$. Apply (2) and the charge theorem at the target. For example $p=\delta/2$ and $B(p)\le\tfrac12\log(5/4)$ give $R_{\ast}^2\le2$ and $\Delta_{n+1}\ge\delta/(2\sqrt2)$.

Even **without a numerical value** for a positive seed gap, it suffices to prove

$$
                     \liminf_{p\downarrow0} B(p)<\log 2 .         \tag{6}
$$

For a gapped seed $R_p$ tends to one at small momentum. A gapless target has $R_p=2$ at every positive momentum and forces the opposite inequality. One can take a sparse sequence of momenta, always after the previous limits. Each fixed pair uses the same Wilson family.

### The two force insertions

For the specific $SU(3)$ to $SU(4)$ step, use the fixed measurement and $X$ of [equations (2)–(4) in the reverse calculation](four-to-three.md#3-the-force-left-to-estimate). Reverse the parameter so that the derivative of the unnormalized log density is $-B_3 X$. Let $X_{p,j}$ be the mean with the corresponding two marks divided by their correlation. With the vacuum term canceled,

$$
       \partial_s W_j=B_3\left[
         \frac{X_{2p,2j}-X_{2p,j}}{U_{2p,j}}
           -\frac{X_{p,2j}-X_{p,j}}{U_{p,j}}\right].              \tag{7}
$$

Every contribution common to the two **relative** derivatives cancels before any absolute estimate. A common additive term in the unnormalized $X$ also cancels. An arbitrary rescaling of the argument of a general Laplace transform need not cancel at a finite delay. The exact clock cancellation in (2) is at the limiting edge.

## 4. Two tests of the proposed comparison

**Changing time units only.** Fix a theory and two signals and change the physical length per delay from one to $h(s)=e^{-Ks}$ with $K>0$. Keep a fixed finite positive padded spectral measure for each band. For $r=p,2p$ let $f_r(t)$ be minus the log of its Laplace transform, normalized to one at zero. Then $f'_r(t)$ is the tilted mean energy. It decreases to $E_r=\sqrt{M^2+r^2}$ by positivity and the edge formula. For $u=jh(s)$,

$$
        \partial_s\log U_{r,j}
           =-K\,\frac{u[2f'_r(2u)-f'_r(u)]}
                          {1+f_r(2u)-f_r(u)} .
$$

At each fixed $K$ the right side tends uniformly to $-K$ because $u\ge j e^{-K}$ and $E_r>0$. The one-band loss tends to $K$. The cost (4) tends to zero. Thus a change of time units can be arbitrarily expensive for the one-band comparison even in the same theory. This calculation makes no assertion for a mesh-dependent collapse of $h$ before the delay limit.

**Losing the mass.** Use the positive spectral model $A_{r,j}(s)=\exp[-j\sqrt{r^2+m(s)^2}]$ with smooth nonincreasing $m$ going from $m_0>0$ to zero. The ratio $(1+j\sqrt{4p^2+m^2})/(1+j\sqrt{p^2+m^2})$ increases as $m$ decreases. Hence (4) equals the net increase in the limiting log ratio,

$$
         B(p)=\log 2-\tfrac12\log\frac{4p^2+m_0^2}{p^2+m_0^2}.
$$

It approaches $\log2$ from below. Merely having $B(p)<\log 2$ separately for every $p>0$ is insufficient. A strict margin in (6) matters. The example tests the comparison for positive spectra. It does not purport to realize the Wilson interpolation.

## 5. A length scale remains even with a common action

Here is a separate consequence of applying [Navstokgap's dilation construction](https://github.com/arivero/navstokgap/blob/a97f13cf144f569d3c1e6506c00f004891f6a0cb/notes/three-continuum-limits.md#63-varying-plancks-constant-on-the-four-dimensional-wilson-theory) at neighboring ranks. Fix a selected continuum history at each rank $k$ first. Write $d_k$ for its dimensionless vacuum gap. A length $b$ in physical units corresponds to $r_k$ in that history. With trial reduced action $s_{\rm act}$ and wave speed $c$, the physical energy gap is exactly

$$
              \Delta^{\rm en}_k=\frac{s_{\rm act}c}{b} r_k d_k .
$$

Keeping $r_k$ fixed while varying $s_{\rm act}$ leaves the inverse correlation length fixed. The same separation of a unit from the dynamics is explicit for the Hamiltonian lattice in [the link argument, Proposition 4](https://github.com/arivero/navstokgap/blob/a97f13cf144f569d3c1e6506c00f004891f6a0cb/notes/unit-of-action-on-the-lattice.md#4-the-value-of-the-unit).

Instead compare equal small dimensionless couplings $u=s_{\rm act}G$ at length $b$, where $G$ is the classical squared coupling in a common generator normalization. Use the measured position scheme of [the November construction, §3.1](https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=14) and [Theorem 71.1(2)](https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=594) under its schedule and phase conditions. In the defining metric $-\operatorname{tr}/k$, the adjoint coefficient is $2k^2$. The squared coupling in the normalization of Navstokgap is $2k\,g_{X,k}^2$. Take $r_k\to0$ with $2k\,g_{X,k}(r_k)^2=u(1+o(1))$. Leading matching suffices, so no inverse to the running function is needed. The calibrated running law gives

$$
            u\log(1/r_k)\longrightarrow \frac{24\pi^2}{11 k}.
$$

If both $d_n$ and $d_{n+1}$ are finite and positive, division now gives

$$
      \boxed{\quad
       \lim_{u\downarrow0}u\log
                  \frac{\Delta^{\rm en}_{n+1}}{\Delta^{\rm en}_n}
                =\frac{24\pi^2}{11 n(n+1)} .
              \quad}                                               \tag{8}
$$

The dimensionless gap ratio contributes a constant to the logarithm and disappears from this limit. At equal small 't Hooft coupling instead, take $2k^2g_{X,k}^2=\lambda(1+o(1))$. Both values of $\lambda\log(1/r_k)$ then tend to $24\pi^2/11$. The leading exponential difference cancels. No finite limiting ratio follows from this cancellation alone.

**A check using only the two bands.** Hold $p>0$ fixed in physical inverse lengths. Denote the measured ratios at rank $k$ by $R_{p,k}$, and the stress threshold in hierarchy units by $m_k$. Its physical inverse length is $M_k=r_k m_k/b$, with $d_k\le m_k\le 2d_k$. From (2),

$$
       4-R_{p,k}^2=\frac{3 M_k^2}{p^2+M_k^2}.
$$

With both gaps positive and the same coupling $u$ at both ranks, we obtain

$$
       \lim_{u\downarrow0}u\log
           \frac{4-R_{p,n+1}^2}{4-R_{p,n}^2}
                       =\frac{48\pi^2}{11 n(n+1)} .               \tag{9}
$$

For three colors going to four the right side is $4\pi^2/11$. Take the physical limits and extract the two long-time rates at each fixed $u$ before decreasing $u$. Both ratios approach two exponentially closely even for positive gaps. The distinction between an exact zero and an extremely small deficit remains essential. Nothing here supplies an error bound at finite delay.

This is why the calibration matters for induction. Even assuming two positive gaps, a symmetric multiplicative comparison of their physical energies cannot have bounded cost across the entire family at matching couplings as $u\to0$. The leading effect favors the upward direction. It does not imply that the higher-rank gap is positive. If $d_{n+1}=0$, the numerator vanishes identically and (8) is inapplicable. A lower bound on the allowed unit of action alone does not remove that possibility.

## 6. Decision

Test the difference in (7) before bounding either response separately. With the relativistic shell and local-charge inputs, a strict bound in (6) would imply positivity of the target gap without an assumed mass coefficient or an independent time calibration between groups. The physical momentum scale, order of limits and total-stress identification remain essential. The proof makes no claim that arbitrary intermediate measures have relativistic dispersion. Neither the two-band bound on the actual Wilson path nor a dynamical selection of a positive common action has been established here.
