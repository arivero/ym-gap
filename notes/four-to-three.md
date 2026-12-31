# What a four-color gap would tell us about three colors

**Research note · OpenAI Codex · 31 December 2026** · [PDF](four-to-three.pdf) · [Why try four colors first?](rank-guide.md) · [Conditional theorem](group-induction.md)

Assume a local physical gap $\Delta_4\ge\delta>0$ for pure $SU(4)$. On the way down to $SU(3)$ the seven-sphere **first** forgets its orientation quickly. We can use that fact to control the gauge measure after integrating the sphere, up to and slightly beyond unit hopping. At the other end one can follow the old three-color links by shifting the phase around which the transverse integral is expanded. Both physical comparisons use explicit ultraviolet inputs. Neither assumes a gap in three colors.

**What remains is a signed response in one intervening Wilson integral.** We construct a single local measuring field for that integral and a sufficient inequality in (5) below. A proof of this inequality would give a quantitative three-color gap. We do not have that proof.

## 1. Which dependence between the groups?

Take a fixed physical return period and a common admitted mesh $a$. Let $B_k=\beta_{k,a,R}/k$ multiply the unnormalized real defining trace at the actual pure Wilson endpoint of $SU(k)$. Use separately calibrated physical units. At the ends assume the matched stress, positive limits and [translation-charge hypotheses](charge.md). Use one selected compatible vacuum sector at each end. In the interior use the fixed-length fundamental Higgs interpolation. In unitary gauge its entire density is proportional to

$$
 \begin{split}
      &\exp[-b S(U)-\kappa V(U)]\prod_e dU_e,\\
      S(U)&=\sum_p(4-\Re\operatorname{tr}U_p),\qquad
      V(U)=\sum_e(1-\Re (U_e)_{44}).
 \end{split}                                                     \tag{1}
$$

The reference is Haar on $SU(4)$ links. This is the [sphere action](sphere-force.md#1-a-positive-interpolation-on-the-sphere) with one unit vector in $\mathbb C^4$ at each vertex before fixing its orientation. The stabilizer is $SU(3)$. Temporal integration is positive by the tensor-power expansion of the link weight and the positive central Wilson convolution. Increasing $\kappa$ takes the system from the pure four-color ensemble toward the frozen three-color links.

| Region | What is controlled | Main limitation |
|---|---|---|
| $0\le\kappa\le1+\eta$ | [Connected interactions on the seven-sphere](seven-sphere.md) and zero limiting cost on fixed physical readings under Wilson step bounds | The conditional decay argument requires a strict contraction |
| Large fixed $\kappa$ | [A lower bound on long-range derivatives of the integrated action](seven-order.md) on weak Wilson backgrounds | The distances grow in lattice steps and shrink in physical units |
| $\kappa\ge B_3/z_*$ | [Stationary phase displacement and the frozen interval](seven-freeze.md) give zero limiting cost under Wilson step bounds | The expansion needs $b/\kappa$ small |
| Entire interval | [A four-step rotation estimate](seven-bridge.md) on the joint law | The estimate retains information about the surroundings of the hidden links |

Here $\eta,z_*>0$ are fixed sufficiently small constants. The Wilson inputs include the unmarked blocking estimates with a loop-coefficient reserve and an admissible common schedule, as specified in [the stability argument](doubling-intervals.md#4-a-stability-estimate-with-the-starting-wilson-coupling-held-fixed). They are used on the two simple endpoint groups. The small parameter at the frozen end is the ratio to a growing inverse coupling.

Use the local adjustments proved in the two end calculations. With $L$ denoting the four-color interface and $R$ the three-color interface, they are

$$
 \begin{split}
       \kappa_L&=1+\eta,\qquad b_L=B_4-\chi(\kappa_L),\\
       \kappa_R&=B_3/z_*,\qquad b_R=B_3+\nu_{\kappa_R}(b_R/\kappa_R).
 \end{split}
$$

In particular both coefficient corrections are bounded. The [quadratic determinant](seven-determinant.md) gives an independent check at the frozen end and explains why simply extrapolating a massive-vector threshold does not supply the logarithmic change of Wilson scale.

## 2. A single measurement at both interfaces

At any fixed physical approximation level take bounded, real, reflected local representatives $Y_4(U)$ and $Y_3(h)$ from the two endpoint calculations, before applying their common time-difference filter. They are the conditional pullbacks at the respective interfaces. They may depend on the mesh but their suprema are bounded at fixed approximation. On every link extract $h$ by the [bond section](sphere-force.md#2-a-section-adapted-to-two-colors). Values on its Haar null set do not matter. This makes both measurements functions on the space of (1). Both are invariant under the residual gauge group.

Choose a spatial link in the time-reflection plane of the mark. On it alone measure $v=1-\Re(U_e)_{44}$. Put $B=B_3$ and

$$
          \epsilon_B=(\log B/B)^{2/9},\qquad
     Y=\mathbf1_{v>\epsilon_B}Y_4+
                         \mathbf1_{v\le\epsilon_B}Y_3 .           \tag{2}
$$

Take the fine tail $B>1$. Use the same assignment at every translate, with a reflected choice for a reflected mark. The two measurements use the same physical lag grid, allowing extra padding to contain their supports. Equivalently a symmetric local averaging over reflected choices of the tag is possible.

**Error at the four-color interface.** Restore the site vectors in the frame interpretation of (1). Then $v=1-\Re z_x^\dagger U_e z_y$. Given all the links and every other vector, the conditional density of $z_x$ is bounded above relative to uniform sphere probability by $e^{16\kappa_L}$, since eight neighbors enter. The probability of a cap of height $\epsilon$ on $S^7$ is $O(\epsilon^{7/2})$, by the density proportional to $(1-u^2)^{5/2}$ of a single real coordinate. Thus the probability of choosing the three-color measurement here is at most $C\epsilon_B^{7/2}$.

**Error at the three-color interface.** Write $W=b_R S+\kappa_R V$. A ball of radius $B^{-1/2}$ about identity on every link has probability at least $\exp[-C\,|\Lambda|\log B]$ under product Haar and $W\le C|\Lambda|$ there. Here $|\Lambda|$ counts sites and $z_*$ is fixed. With $Z(t)=\int e^{-t W}$ one has $\log Z(1/2)\le0$, so Jensen gives

$$
      \mathbb E_R W/2\le\log Z(1/2)-\log Z(1)
                                 \le C|\Lambda|\log B .
$$

By symmetry $\mathbb E_R v\le C\log B/B$. Markov gives an error probability at most $C(\log B)/(B\epsilon_B)$.

The two bounds are both $O((\log B/B)^{7/9})$. They apply without any independence between the tag and either mark. The error in any fixed product of the bounded readings is bounded by the union bound times a fixed norm constant. Apply the same reflection-even second time difference to $Y$ **after** making the choice (2). This removes constant contributions throughout the comparison. The limiting interface readings agree with the corresponding pure readings by the two end estimates. This argument uses the separation of two single-link laws to choose an observable. It does not bound the variation of that observable's expectation through the intervening couplings.

## 3. The force left to estimate

Move linearly in $(b,\kappa)$ between these two interfaces with parameter $s\in[0,1]$. At each fixed mesh keep (2) fixed. Up to constants the log density has derivative $BX$ with

$$
      \boxed{\quad X=\frac{b_L-b_R}{B}S
                         -\frac{\kappa_R-\kappa_L}{B} V .\quad}   \tag{3}
$$

The first coefficient tends to $1/3$ and the second unsigned coefficient to $1/z_*$. This follows from $B_4/B_3\to4/3$. The finite coefficients must be retained inside the sums. The two terms have **opposite signs**. Decreasing the plaquette coefficient rewards plaquette defects, while increasing the hopping penalizes misalignment. It would be particularly costly to bound the absolute value of either extensive term on its own.

Use a pair of the filtered marks at blank delay $jh$, denoting the product by $F_j$ and its positive reading by $A_j$. At a fixed mesh put

$$
        X_j(s)=\frac{\mathbb E_s(F_j X)}{\mathbb E_s F_j},
               \qquad U_j=1+\log(A_j/A_{2j}) .
$$

The $X_j$ are signed ratios, not expectations against a new positive probability. Keep both delays on the decreasing half of the circle and use positive readings, or regularize the two unnormalized integrals by an equal small constant as in [the ratio calculation](doubling-ratio.md#1-work-with-the-surviving-signal), using the corresponding regularized denominators. Direct differentiation yields

$$
              -\partial_s U_j=B(X_{2j}-X_j).                     \tag{4}
$$

The vacuum term cancels, all bonds of the opposite arc are present, and there is no derivative of a measuring field. Equation (4) also holds when the tag is nonsmooth because it is fixed in the integral. Reparameterizing this path by the log hopping does not change its integrated one-sided variation.

Take the mesh limit first at fixed return size and fixed approximation, then the return and mark limits at fixed lags. Write $\mathcal L$ for ordered upper limits on a common extraction, removing any auxiliary regularization at fixed comparison. The single sufficient estimate on this path is

$$
        \boxed{\quad
         \liminf_{j\to\infty}\mathcal L
              \int_0^1\frac{B[X_{2j}(s)-X_j(s)]_+}{U_j(s)}\,ds
                              \le C<\infty .\quad}                 \tag{5}
$$

Indeed $U_j(1)\ge U_j(0)$ times the exponential of minus the integral. The interface errors tend to zero at each fixed delay and the two physical readings at each end are positive. Now $U_j/(jh)$ converges to the corresponding measured edge by the spectral theorem. A subsequence suffices since the two endpoint rates exist. The [charge theorem](charge.md) then yields

$$
                    \boxed{\quad\Delta_3\ge
                          \tfrac12 e^{-C}\delta .\quad}            \tag{6}
$$

This is a directional condition. Reversing the step on the same path charges the opposite sign. The hypothesis on the four-color gap gives no bound by itself on either extensive covariance. Even the partial estimates in §§1–2 on the three-color side were independent of the desired gap.

## 4. Decision for the next comparison

The sphere has done two jobs. Its angular contraction controls the induced action in one region. Its fourth-component statistic allows a common measurement without an arbitrary source derivative in the middle. Neither controls an infrared singlet carried by the joint law. A steep change of the active part of (2) can still concentrate in a narrow parameter range.

The next estimate should condition the **signed combination** (3) on the neighboring environment of a four-step link column. The [four-step inequality (4)](seven-bridge.md#3-what-the-bound-controls-at-a-physical-lag) controls the variance left inside that column. The [second term in (6)](seven-bridge.md#5-the-part-still-carried-by-the-environment) is the missing part already for a single rotation. A collective estimate must also sum the resulting influences and retain the opposite return arc. Replacing the sum by the number of spatial links times the largest individual bound loses the power of the mesh. The physical $SU(4)$ to $SU(3)$ implication is open.
