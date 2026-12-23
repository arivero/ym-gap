# Extending the time period at the original bare coupling

**Working derivation · Astra 6.3**

The [fixed spatial volume estimate](spatial-torus.md) needs the **same transfer operator** to arbitrarily high powers. The volume used to choose the bare coupling is still the original cube. Here we justify using the unmarked high-scale estimates on a longer time circle. This is an extension of the argument for [two cubes](finite-period.md), since the one-step statement in [§7.1 of the combined construction][box] takes all four sides equal.

## 1. Statement

Fix the fundamental $SU(3)$ Wilson history, the [common labels, support reserves and delays](finite-period.md#2-scope-of-the-blocking-argument) and the [high-level choices for posterior screening](posterior-screening.md#1-statement). In particular we use the detailed component estimates of the November argument on the prescribed schedules. Let $S$ be an admitted physical side, $a_n$ the fine spacing and $T$ any positive integer multiple of $S$. Use the actual bare coefficient of the $S^4$ cube on

$$
                          (S,S,S,T).
$$

Use also **the cube values** of all the intermediate noise coefficients $\kappa\beta_i$ in sampling $U_n,\ldots,U_m$. This defines an exact probability at any finite length. Integrating out the sampled variables leaves precisely the desired rectangular Wilson law.

For all sufficiently high fixed $m$ and $n\ge m$, uniformly in $S,T,n$, we obtain the following estimates.

* At each $i\ge m$ the unmarked density has the form [(7.4)][rep] with the same base, canonical paths, kinetic coefficient, thresholds and flag predicates as on the cube, evaluated on the rectangular lattice. The scalar is free. The normalized regular and forced bounds hold with the fixed reserves required for screening. The regular family can include an extra small smooth family under its good indicators, without the affine Hessian condition. The latter family has norm at most $\delta_i\exp(-e^{s_i/8})$, where $s_i=\log(1/a_i)$ and $\delta_i=\widehat\beta_i^{-11/10}$.
* The simultaneous local failure estimates used in [posterior screening (3)](posterior-screening.md#2-failure-pattern-in-two-copies) and [conditional screening (6)](conditional-screening.md#5-sparsity-along-a-connection) hold with the same uniform constants. In particular [nonlinear screening (5)](nonlinear-screening.md#5-total-variation-for-the-two-regions) and [the tube estimate (1)](tube-rate.md) hold here, with the torus distances taken separately in each coordinate.

**Other boxes.** §§2–5 use the shortest circumference only. A reading of 24 December 2026 found no step that needs three equal sides, a long side or a box that contains the cube. The statement then holds for every box whose four circumferences are grid multiples with even cell counts, with the lists and coefficients of any admitted cube, once $(2r_i+1)D_ia_i$ is small against the shortest circumference. The [finite table](stopped-purity.md#3-from-the-stopped-links-back-to-a-slice) uses it on $(T,2T,2T,2T)$ with the lists of a larger cube.

The extra family allows a small anisotropy. We do **not** require the affine Hessian of a rectangular interacting action to give the same coefficient for space-space and time-space plaquettes. Nor do we require any matching, Ward identity, phase limit or shooting theorem on the elongated box.

## 2. Short lists and the allowed error

Write $r_i=\lceil(\log\widehat\beta_i)^2\rceil$, $D_i=\lfloor e^{s_i/4}\rfloor$, $d_i=e^{s_i/8}$. Lift the cube lists with complete connected cover number at most $D_i$ and put all their translates on the rectangle, with their original coefficients and multiplicities. Call these lists $E_i^0,K_i^0$. They fit without ambiguity since

$$
                  (2r_i+1)D_i\ll S/a_i .
$$

Here and below one may enlarge the comparison cutoff by fixed stencil factors on intermediate lists, or reduce it by those factors before an operation. On these supports both the original and the minimizing covers lift. Every way for a label to hit a given site is counted by the corresponding rooted translate. Per-anchor derivative norms and per-hit norms agree, including the final one-plaquette reads. The labels include their decision histories, even for a canceled numerical argument. Keep the **entire** prescribed base and curvature paths at every length separately from this operation.

We represent the rectangular regular and forced lists as $E_i^0+F_i,K_i^0+H_i$. Sums here permit separate signed copies of a label. For the forced gas they are alternatives with the same overlap and flag rules. Let

$$
              u_i=\|F_i\|_{A_i}/\delta_i
                       +\|H_i\|^{\rm hit}_{A_i}/w_i,\qquad
                  w_i=e^{-\varpi_i^{1/5}} .
$$

The norm orders, weights on directions and cover exponent $A_i$ are those of [§7.4][rep], with $A_i$ itself sufficient for all uses below. Choose the cube bounds at $A_i+1$, and the fixed intermediate reserves in [(12.1)][weights] with input exponent $A_i$ and with at least one unit spare before trimming an output. As in the two-cube comparison, include these finitely many demands before choosing each block ratio. The cube caps have room by the strict contractions and delays of [§16.1][schedule]. The correction $F_i$ has the usual regular derivative bounds on its good domain, and gauge invariance. A constant on that domain may be taken out by the scalar and failed-mask identity of [p. 186][reset].

We use the following real comparison, with the second input a rectangle. For $u_i\le1/4$ and some $M_i\ge1$ independent of both periods and the cutoff, it gives

$$
 \begin{split}
      u_{i-1}&\le M_i u_i+e^{-2d_{i-1}},\\
      \log M_i&=o(d_i),\qquad u_n\le e^{-2d_n}.
 \end{split}                                                     \tag{1}
$$

This comparison is before any test of a physical observable. In particular it uses no continuity of indicator functions under changing their arguments.

## 3. Absolute estimates in the rectangular calculation

Here are the details of the extension needed for (1).

**Geometry and real integration.** Use the [block, frame and tree formulas][box] on lifted patches. Keep all signed coordinate channels of the local rules. A permutation taking the time axis to a spatial axis acts on the **local stencil**. It need not act on the box. Reversal, translations by blocks, site gauge changes and all the local tag-sharing rules still apply. The linear arrays are the cover arrays of [§§8–9][linear], periodized with the four given periods. The real Fourier identities needed for the unmasked free products use the Cartesian product of the four frequency grids. Each coordinate has $L_i$ aliases over an output frequency. The cell transform and counting adjoints are therefore unchanged. A uniform symbol bound on the real torus applies to this subset of frequencies. Alternatively every absolutely summable convolution identity on the cover periodizes by collecting translates in the four sublattices.

In [§10][geometry] the cuts are made in lifted length before composition, and the windows have the same local matrices. Local gap and energy estimates use the same patches, channel sums and counting norms. Principal windows, bounds on sums of exponentially weighted matrix entries and the determinant and Gaussian ratio chains use upper counts at fixed distance. A maximum-norm ball contains at most $(2l+1)^4$ sites at radius $l$, whether it wraps or not. The covering-curve argument on p. 46 and the incidence estimates for the two tree sums use the same bounds. The common flat determinant is field independent and can stay in the rectangular scalar. Thus it is unnecessary to use an equality of two finite determinant densities.

In [Lemma 11.1][local] every selected product has its own marginal integration and retains the tests that could change its selection. A local symmetrization of a protected identity can be used exactly as on the cube, since the finite patch is injective. For a winding history retain the actual paths, with no change of box. The proof of the identity from disjoint families uses the covariance range, sharing, and overlap rules. The bounds in [§12][weights] use local absolute weights and the above projection and hit counts. In particular neither the integrated component bound nor the second connected logarithm requires the law itself to be invariant under permutations of unequal axes.

**Cost of a changed input.** First compare on the rectangle with and without $F_i,H_i$. In the absolute factor table [p. 149][table] an inherited regular label costs its old norm times the fixed support and derivative powers. For a forced label the cost uses its supremum with the actual predicates. In changing a regular coefficient one can use a separate exponential for the added term with its own occurrence label. In changing a forced one use the signed alternatives. All threshold, profile, tag and branch data stay fixed. Every difference now has at least one occurrence from the changed lists, including when a selected forced occurrence changes another factor's eligibility. For a zero weight pad the common list with that label. Occurrences with no selected change retain the same choices.

For $u_i>0$ multiply the **majorants** of the changed entries by $1/(4u_i)$. Equivalently, give the two added lists a temporary common parameter of that radius in the protected formulas. The resulting total inherited bounds fit the input balls of the absolute trees. For the exponential of a regular term the small normalized value and its derivatives give the same bound after rescaling, by the product rule or the absolutely summed exponential series. The hard argument estimates hold the integrated links fixed. No derivative of $H_i$ is needed. Use [(12.13)–(12.14)][trees] including repeated labels and the restoring attachments on p. 160. Extracting one factor $4u_i$ bounds the entire change at any required intermediate reserve. This is just the rough bound before [the singleton contraction on p. 161][rough]. The latter contraction uses affine nullity and is **never applied to $F_i$**. The distinction is also made for a non-affine calibration in [§63.3, pp. 519–522][cal]. Here the absolute estimate comes directly from the factor table, so its availability does not require the error to obey a bound inverse in the longest period.

In the regular logarithm take the changed terms as a separate remainder on their own indicators. All further changes of indicator, including scalar extraction, are exact exponent identities with new terms attached to a witnessed flag. When an attachment meets a changed forced collection, the same tree estimate retains its changed occurrence. This bounds the changes in the two output lists by $M_i u_i$ in the normalized norms. The allowed $M_i$ absorbs the two output divisors, fixed powers of the radii, inverse thresholds and step costs, and the conversion from hit to anchored estimates or conversely with a cover reserve. By the [slow choices](finite-period.md#2-scope-of-the-blocking-argument) their log costs are $o(d_i)$. The same argument removes the long incoming tail on the cube at a cost at most $M_i e^{-D_i}$, since the cube has the extra exponent. In this application changes can have either sign. No normalization of an interacting perturbed probability by a complex partition function enters.

## 4. Using the cube reset without imposing rectangular symmetry

With the common short input $E_i^0,K_i^0$, all short connected histories in the [integral and logarithm](finite-period.md#3-comparing-one-step-on-two-cubes) agree. In particular a selected covariance is a marginal of the indicated windows, with the rows extending across each window edge retained. The proof of Lemma 11.1 on pp. 146–147 keeps both the presence and the absence of possible changes in a decision. A short full record can be extended to a torus by giving arbitrary other links, with the final predicate neighborhood included. The two computations use the same numerical germs and the same hard tests on these records. All other histories have a long dependency at some stage of the comparison. A complete cover larger than $D_{i-1}$ costs $e^{-D_{i-1}}$ by the intermediate reserve. For a fixed-factor enlargement use $e^{-c_iD_{i-1}}$, where $\log(c_i^{-1})=o(s_{i-1})$. When a support is about to be reduced, charge this cost **before** the reduction. True lifted path tails are also summable at these reserves. A path circling any direction has to leave the common patch.

For clarity, the following is an order of the algebraic operations that keeps the comparison local.

1. In the regular logarithm the only low orders to which the large cancellations of [§§14–15][short] are applied come from the short seed-free singleton and overlapping-pair coefficients in (14.3) and the short prescriptions in (14.4). Inherited regular terms are separated in §13, and the long, flagged and exceptional terms retain their own absolute estimates. The finite hulls of all the low-order operations have diameter $C_{L_i}r_{i-1}\ll D_{i-1}$. On the rectangle **use the very same lifted coefficients** of the short difference as on the cube. Every Laurent identity of (15.3)–(15.5) holds at each displacement on the cover. Indicator shifts move the whole support, and translation of a sum at a root is valid on either torus. Thus the converted list, including its attachment corrections, is the cube list on those hulls. The small coefficient estimate (14.5) is only needed on the cube. The ideal finite-volume kernels used to prove that estimate do not define additional terms of the represented action.
2. Before the scalar and affine reset, partition the rest into the lifted common short part of the actual cube calculation and signed errors. The latter consist of the rectangular long records, the input changes of §3, and the negatives of any missing **short** cube entries due to its input change. Keep the error entries with their own supports and predicates. This is possible in the additive regular exponent and in the label sums of the flagged collections, prior to the next merger. The cost follows from §3 and the support reserve. In particular there is no need to evaluate on a rectangle a function of a cube field along a winding path.
3. On the common short part of the cube use its exact constant extraction and its clover subtractions [(15.7)–(15.8)][clover]. Write $B^0$ for the sum per root of the response tensors so removed. On the cube the sum over **all** the nonwrapping records is $\epsilon_{\rm kin} I$. Hence the remaining local tensor $B^0-\epsilon_{\rm kin}I$ has size bounded by the omitted cube tail times the inverse squared threshold and the fixed hit conversions. This uses (15.7) at the intermediate reserve, before summing at a root. Keep its quadratic clover on the aligned small indicator as an extra regular entry. There is no projection onto the invariant part of an unknown rectangular tensor.
4. For the scalar multiple $\epsilon_{\rm kin} I$ use the entire reset, including the prescribed $\alpha_i$, of [pp. 187–189][clover]. The full path sum of response clovers is the prescribed metric since $c'_ d I+\ell'(0)^{\ast}\ell'(0)=I$ on the cover, also when evaluated by a winding path. Take the difference of clover and atom and all signed changes of indicators, including the clipped-base corrections. This puts exactly $\beta_{i-1}$ of the cube on the new base. The other signed errors in item 2 can stay in their good-domain form without **any** affine extraction. Missing long attachments in comparing the two lists are priced on their before-alignment supports. The restoring and merger trees of p. 160 sum these errors, just as for one distinguished incoming occurrence. All forced terms retain at least one required output flag.

Finally trim the cube output at $D_{i-1}$ for use at the next step. Any remaining unmatched output with large support is included in the error with the spare exponent. A merger or a clover operation increasing an old cover past the common cutoff is paid at the last full support or by the reserve before collapse. The support and path errors, including the input-tail term, are bounded by a fixed sum of terms of the form

$$
          \exp[-c_i D_{i-1}+o(d_{i-1})].
$$

Here $s_i-s_{i-1}=o(s_{i-1})$ and the costs before those bounds, including the reciprocal of $w_{i-1}$, have logarithms of size $e^{o(s_{i-1})}$. Enlarging $m$ makes the sum at most $e^{-2d_{i-1}}$. The [top startup][start] has precisely the same lifted short Laurent identities and flag-halo mergers with no kinetic extraction. Trimming its long records gives $u_n\le e^{-2d_n}$. This proves (1).

Since $d_i\ge3^{1/8}d_{i-1}$ and $\log M_i=o(d_i)$, downward induction gives

$$
                 u_i\le e^{-d_i}\qquad(m\le i\le n).
$$

All the estimates at a prospective first exit consequently remain inside the input caps. This completes the unmarked comparison.

## 5. Probabilities on the longer circle

For replication use the original rectangular fine Wilson law. Through-site and through-link reflection positivity on [pp. 260–261][chess] use opposite seams perpendicular to **one** axis. Each cell period is even. In the maximizing-assignment proof of (23.10), take the longest run and its half-period in that particular axis. Replacing the next pair of halves preserves every earlier axis constancy. The fourth axis may have a different number of cells. The replication root is the reciprocal of

$$
                           S^3 T/a_{i-1}^4 .
$$

The aligned cylinders giving the conditional probabilities of the required plaquette events retain the [disjoint sampling regions](coarse-flags.md#replicate-in-the-fine-law). No interchange of time with space is used. Retain the direct cost per replicated event at $i$, and use the rectangular regular and forced bounds for the remaining numerator and the small Haar balls for the denominator. The number of sites per replication cell is again $L_i^4$. The scalar, however large, cancels. This gives exactly the simultaneous estimate of [iterated seams (3)](iterated-seams.md#the-two-copies-have-small-separated-groups-of-failures), including the smaller chord thresholds there.

The remaining uses of the unmarked density in [stopped interaction](stopped-interaction.md) and [posterior screening](posterior-screening.md) are its hit and derivative bounds, the true last-noise positivity, the local failure probabilities and the active Hessian estimate. The additional regular terms obey the same normalized derivative bounds, so their Hessian contribution is covered by item 3 of [the active calculation](iterated-seams.md#uniform-convexity-of-the-active-integral). Only the actual Wilson and noise coefficients are used in positivity. The proof uses the **local** counts of posterior screening, without the whole-volume union bound used in the earlier version of iterated seams.

All tilings used after replication take intervals of lengths between one and two prescribed lengths separately on each circle. They need a lower bound on the shortest side, which holds at the sufficiently high stop and above. Enlarging a region up to a time distance greater than $S$ can cover the entire spatial section. The growth estimate by a fourth power of the radius still holds, and all spacetime paths connecting two time bands have at least their circular time separation. Balls and collars in the failure counts use the same torus distances. This gives the asserted uniformity for any time separation with room on the long circle.

[box]: https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=36
[rep]: https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=44
[weights]: https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=148
[schedule]: https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=194
[linear]: https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=48
[geometry]: https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=110
[local]: https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=146
[table]: https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=149
[trees]: https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=159
[rough]: https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=161
[cal]: https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=519
[short]: https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=168
[reset]: https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=186
[clover]: https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=187
[start]: https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=190
[chess]: https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=260
