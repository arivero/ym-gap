# Upper prediction from the full exterior of a positive-time rectangle

*Analytical working note · OpenAI Codex · December 2026 · [Scope and dependencies](README.md)*

See [local prediction](../local-prediction.md) for the main estimate. Section 8 here applies it to the conditional shells.

Analytical derivation with the lead Codex analysis. Work on the actual isotropic periodic SU(3) Wilson cube at the returning coupling. I use the lead Codex analysis’s [short bridge](../bridge-locality.md), especially (3), (5)–(10) and (11)–(14), and the [sixteen-copy continuation](growing-bridges.md) developed with the growing-bridge analysis. The additional step is to compress only the **lateral** information into the last noise of a fixed physical stop, while supplying the true raw temporal exterior to both replicas. This avoids an assumption of area screening after conditioning on extensive raw pins.

## 1. Target and inputs

Let a denote the fine mesh and R the physical period. For $D,H>0$ write $\mathcal E(D,H)$ for the full exterior of the open rectangle

$$
                (-D,D)^3 \times (0,H).
$$

Keep the tangential links of every boundary face in the exterior. Normal bonds from a boundary vertex to an interior vertex are private. Use native grid roundings and widths at least two links. Put $C F=\mathbb E[F\mid X_0]$ for the entire actual near time slice $X_0$. Let A be the raw links of a fixed compact test box in $u\le t\le v$, $0<u<v$, at bounded spatial positions. Include all link endpoints in this support.

Assume the fixed reference pressure and common-coupling hypotheses of [diagonal pressure](../diagonal-pressure.md) and [short bridge §§1–4](../bridge-locality.md). Use the positive observation hierarchy on the same history with the support, last-noise and posterior bounds of [nonlinear screening §5](../nonlinear-screening.md#5-total-variation-for-the-two-regions). In §7 also use the pinned observation estimate of [area information §§2–3](../area-information.md). These are inputs. The calculation does not prove them for another hierarchy.

For every fixed $0<\eta<\alpha/2$, with $\alpha=10^{-5}$ from the pressure bound, the following choice of widths suffices in fixed physical units:

$$
 \limsup_{R\to\infty}\limsup_{a\downarrow0}
 \sup_{\substack{|F|\le1\\F=F(A)}}
       \big\|\mathbb E[F\mid\mathcal E(3s^4,s+2s^{-1/8})]-C F\big\|_2^2
                  \le C_{A,\eta}s^{-\eta}.                     \tag{1}
$$

Here s is sufficiently large, fixed before the two limits. Harmless changes by a bounded number of grid steps can be covered by increasing the displayed exterior rectangle slightly. The estimate applies to real or complex functions, including cutoff-dependent ones. In particular

$$
 \lim_{D,H\to\infty}\limsup_R\limsup_a
                         I(A;\mathcal E(D,H)\mid X_0)=0 .         \tag{2}
$$

The two dimensions can go to infinity independently in the last limit by nesting. The information assertion uses the additional hypotheses of §7. Neither conclusion asserts compact exact-time generation of a stress vector.

## 2–7. Proof

[Local prediction](../local-prediction.md#5-upper-estimate-with-the-entire-lateral-boundary) §§4–6 proves both statements with the stronger error $C_{A,\theta}D^{-\theta}$. Take $D=s^4$, so $H=D^{1/4}$ and $h=D^{-1/32}$ in the last display of its §5: every $\theta<1/32$ is allowed, hence $s^{-4\theta}$ in (1). Its (14) is the upper bound, its (7) the secant estimate for a displaced cut, used below, and its (15) the information statement (2). An independent route against the Wilson law of length $2s$ is in the [earlier version](https://github.com/arivero/ym-gap/blob/c449cd97ba747698896aa2d083cde789a889be26/notes/wilson/outer-shells.md?plain=1#L39-L238).

## 8. An implication for the two private shell projections

Take the rectangle in (1) with its lower boundary moved up to time $\delta=s^{-1/8}$ and its upper boundary translated by the same amount, leaving F in place. Call the resulting open box Q, and write $P_{\rm ext}$ for its full exterior projection. Let $W_{12}$ be the actual prediction of F on the two private time-zero sections together with their shared links. The same argument applies when the antipodal time section is also included. These private observations are exterior to Q. Equation (1) in translated coordinates and the secant estimate of §6 give

$$
        \limsup_R\limsup_a \|P_{\rm ext}F-W_{12}\|^2
                      \le C_{A,\eta}s^{-\eta}.                  \tag{15}
$$

Indeed their squared difference is the difference of the squared projection norms. Compare the upper norm to the reflected pairing at $\delta$ and the lower norm to the one at zero. At each fixed s the exterior has positive time clearance from the measured sections.

In the notation of [slit replicas's replicated-shell argument (9)–(13)](slit-replicas.md#4-removing-a-compact-patch-of-the-shared-wall), $J_Q$ is exterior-measurable, $\langle F,J_Q\rangle=0$ and $\langle W_{12},J_Q\rangle=\|J_Q\|^2$. Thus $\|J_Q\|\le\|W_{12}-P_{\rm ext}F\|$ before taking limits. For the conditional interaction mass $\kappa_{\rm int}$ and the three projections $L_0,L_1,L_2$ there, the exact expression

$$
         \kappa_{\rm int}-\|L_1\|^2-\|L_2\|^2+\|L_0\|^2
                       =\|J_Q\|^2                              \tag{16}
$$

has upper limit bounded by the right side of (15). A nonvanishing interaction therefore requires a nonvanishing one-private-shell response on at least one side. This deduction does not remove a compact shell meeting the perpendicular wall under arbitrary additional conditioning on that wall. For a fixed approximable stress packet one can apply (15)–(16) after choosing its bounded approximant, absorbing the approximation error by the projection contractions and taking the physical limits first. No bound uniform in shrinking mass bands is asserted.

For comparison, translate a fixed bounded preparation into one private half with spatial center at distance d from the nearer perpendicular wall. Let $d\to\infty$ after the physical limits. Choose $s=(d/6)^{1/4}$, so the entire rectangle of (15) and its boundary fit strictly within the same private half. The Wilson Markov property makes $P_{\rm ext}F$ a function of its boundary, hence a one-half observation. Its double-centered interaction vanishes. Contracting (15) by the interaction projection gives for the translated preparation

$$
        \limsup_R\limsup_a \kappa_{\rm int}
                       \le C_{A,\eta} d^{-\eta/4}.               \tag{17}
$$

This bound is on the full interaction, with its possible modulation by both walls left in the definition. It applies to translated bounded compact inputs with fixed physical time padding. It does not bound the dependence on aperture and ordinary size of a preparation chosen to isolate a narrowing spectral window.

The argument obtains an upper prediction by replacing raw lateral data with a specific noisy measurement and by using the exact raw bridge on both sides. It does not deduce a uniform conditional area bound for all raw measurements in a slab with fixed temporal walls. It does not require the tentative posterior likelihood estimate of [the pin calculation](antipodal-pins.md) or an identification of a positive Yang–Mills threshold.
