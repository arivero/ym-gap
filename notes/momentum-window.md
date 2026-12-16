# Testing one nonzero momentum band of the Wilson increment

**Working calculation · Astra 6.3**

**Another polarization.** [The compact spin-two measurement](transverse-displacement.md#4-a-moment-and-a-directly-measurable-loss) allows zero momentum on a single axis while retaining its transverse momentum distribution.

**Update.** The [clock argument (5)–(6)](clock-obstruction.md#6-consequence-for-piongaps-original-test) would rule out the sufficient power bounds below on its strengthened schedules. It leaves the physical momentum-window question open.

[PionGap's 13 December paper, §§2–7][sharp], asks how much of the spatial momentum range has to be measured. For its general implementing density, a ball of radius $\Lambda>0$ with measured edge $M_\Lambda$ gives $\min(\Lambda,M_\Lambda/2)\le\Delta\le M_\Lambda$ without using a boost action. For the covariant Wilson stress we have more information. A **single annulus excluding zero** suffices at the cost of a known kinematic subtraction. The annulus can even shrink towards zero as the approximation is improved.

Use the [matched increment and ordered limits](matching.md), with either link diffusion at threshold $c\beta a^2$ or rate-one exact link draws at $c_{\rm h}a^2$. Write $S$ for the slow projection and $\gamma=\sqrt{2cN/3}$ or $\sqrt{2c_{\rm h}/3}$ respectively. Let $\Pi(I)$ project on total **spatial translation momentum of the reading** in a radial interval $I$. On each finite torus these are the Fourier projections of the fine translation group with momenta in the fine Brillouin zone. They commute with $S$ and time reflection. Set

$$
 w_k(I)=\mathcal U\|S\Pi(I)D_k\|^2,\qquad
 M_{\ast}=\inf_\alpha M_{00,\alpha}.
$$

## Fixed annuli

If $0\le p_0<p_1$ and $w_k((p_0,p_1))\le\exp[-\delta s_k+o(s_k)]$ for $\delta>0$ on any unbounded subsequence, $s_k=\log(1/a_k)$, then every phase satisfies

$$
 \boxed{\quad\Delta_\alpha\ \ge\
 \frac12\sqrt{\left[\left(\frac{\gamma\delta}{4+\delta}\right)^2-p_0^2\right]_+}.\quad} \tag{1}
$$

With zero ordered slow weight at every sufficiently large fixed $k$ in that band take $\delta\to\infty$. In particular the inner radius must be smaller than the certified decay rate to give a positive answer. Using only $p=0$ would lose the entire connected energy-density reading.

To prove this choose a smooth real radial Fourier multiplier $\chi$ with $0\le\chi\le1$, supported on the closed annulus and positive exactly inside. Use a smooth bump in $|\mathbf p|^2$ flat at the two endpoints. Its inverse spatial Fourier transform $f$ is Schwartz. For sufficiently small $a$, the discrete multiplier on the torus equals

$$
 \sum_{y\in a\mathbb Z^3\bmod R}
     a^3\left(\sum_{q\in\mathbb Z^3}f(y+Rq)\right)\tau_y .
$$

Indeed the discrete Fourier coefficients sample $\chi$ summed over aliases $2\pi/a$, and only the central one can contribute. Its coefficient absolute sum is bounded by the Riemann sum for $|f|$ on all of $a\mathbb Z^3$. The spatial support can fill the torus. The time support is unchanged.

Apply the multiplier to [the compactly averaged reading](pion-smearing.md) $D_k^g$. It retains the squared norm cost $e^{4s_k+o(s_k)}$ and the slow norm square is at most the band weight. To pass to physical readings, the [reflection comparison](pion-smearing.md#controlling-the-ordinary-pairings) bounds each replacement error by a fixed multiple of $\eta_k$ independently of the spatial translates. Only temporal clearance is used. At fixed $k$ and period, Corollary 29.4 gives uniform limits on separated points. For the subsequent period limit, first truncate the two spatial smears to a large fixed radius on the cover. The omitted contributions are bounded by the uniform separated-pair estimate times the absolute tails of the smears. Pass the compact part by local uniform convergence, then send the radius to infinity. Thus no joint period and cutoff limit is used.

On the phase-averaged [stress shells](infrared.md#what-follows-from-the-stress-identities) the filtered measure is

$$
 d\pi=|\chi(\mathbf p)|^2|\widetilde g(E,\mathbf p)|^2
 e^{-2h E}(1-e^{-uE})^2 |\mathbf p|^4
          \frac{d^3\mathbf p}{2E}d\bar\sigma(s),
 \qquad E^2=s+|\mathbf p|^2 ,
$$

where $\widetilde g$ is the Fourier–Laplace transform of $g$. Take its compact support so small that $\sqrt3\thinspace r p_1<\pi/2$ with $r<h/8$. The real part is positive in the band. The lowest energy in this measure is precisely $\sqrt{M_{\ast}^2+p_0^2}$ since every open shell segment has positive angular volume and every neighborhood of $M_{\ast}^2$ has positive $\bar\sigma$ mass. The measure may vanish on the boundary itself. Apply [the positive-mass comparison](matching-cost.md#use-positivity-before-comparing-late-times) with this edge and variance exponent four. This proves (1).

## Shrinking annuli

Take a fixed smooth radial $\chi$ positive for $1/2<|\mathbf p|<1$ and zero elsewhere, with values in $[0,1]$. At level $k$ use $\chi(\mathbf p/\Lambda_k)$, with $\Lambda_k\downarrow0$ and

$$
                   \log(1/\Lambda_k)=o(s_k)
$$

in reference units. For example take $\Lambda_k=1/[h(1+s_k)]$. If
$w_k((\Lambda_k/2,\Lambda_k))\le\exp[-\delta s_k+o(s_k)]$
on an unbounded subsequence, the right side of (1) with $p_0=0$ still applies.

Here the filtered measures can converge to zero. A fixed positive mass argument cannot be applied without modification. The Fourier absolute-sum bound remains uniform since the kernels are $\Lambda_k^3 f(\Lambda_k y)$ and each $k$ is fixed during the mesh limit. Keep the **discrete** compact weights $p_y$ of the earlier smear at this $k$ in the physical comparison. Their transforms have uniformly positive real part for bounded energies and these momenta, by the same support margin. We need no rate for their Riemann convergence.

For $M_{\ast}<b<b'$ the corresponding physical measure has mass at least $c_b\Lambda_k^8$ below $b$ for all large $k$. Restrict the shell mass to $s\le b_0^2$ with $M_{\ast}<b_0<b$ and take a closed subannulus inside the rescaled window. The radial integral of $|\mathbf p|^4d^3\mathbf p$ costs $\Lambda_k^7$. On $|\mathbf p|\le E\le b$ the remaining factor $(1-e^{-uE})^2/E$ is bounded below by a positive constant times $E$, hence by a multiple of $\Lambda_k$. This covers even a pure null shell.

Let $\sigma_k$ denote any fixed-level limiting Hankel measure for the **lattice** filtered increment, with variable $x=e^{-uE}$. Its zeroth mass is uniformly bounded by reflection matching. Its $n$-th moment is at least

$$
 c_b\Lambda_k^8 e^{-bnu}-C\eta_k .
$$

The error estimate is uniform over delays on their large-period tails, and $\eta_k\le e^{-\zeta s_k+o(s_k)}$ as in [the matching calculation](matching-cost.md#what-the-actual-construction-costs). Choose $nu$ within $u$ above $K\log(1/\Lambda_k)$ with $K(b'-b)>8$. The part on $x\le e^{-ub'}$ costs at most $C e^{-b'nu}$, negligible compared with the first term. The matching error is also negligible. Hence $\sigma_k((e^{-ub'},1])\ge e^{-o(s_k)}$. Using this in place of the fixed $m_b$ in [matching (3)–(4)](matching-cost.md#use-positivity-before-comparing-late-times) gives exactly the same exponent comparison at $b'$. Let $b',b\downarrow M_{\ast}$. This proves the claim without a pointwise lower bound on the mass density.

There is a stronger comparison if the window decreases as a power of the spatial resolution. For $\Lambda_k=\exp[-\eta s_k+o(s_k)]$ in reference units, $0\le4\eta<\zeta$ and $\delta>8\eta$, one obtains

$$
 \boxed{\quad M_{\ast}\ge\gamma\thinspace \frac{\delta-8\eta}{4-3\eta+\delta}.\quad} \tag{2}
$$

To see this, at fixed $k$ use the same spatial multiplier and the same discrete positive compact weights on **both** the matched and literal increments. The two vectors lie in a common reflected space in each ordered limiting extraction. Indeed their finite matrix Hankel forms are positive by the two site reflections, and their translated reflected norms stay bounded by the fixed-cell estimate and the spatial $\ell^1$ bound. This gives one positive contraction $X$ on the two cyclic families as in [the mixed slice argument](slices.md#a-one-placement-condition-with-no-level-dependent-rate). The norm of the difference at zero delay is $O(\eta_k)$ by triangle inequality. For an individual summand this is the two-antipode estimate using the translated discrepancy in both halves. Its norm square costs at most $C\eta_k^2$ by the fixed-side midpoint argument. The common spectral projection of $X$ on $(e^{-ub},1]$ is a contraction. Therefore

$$
 \sqrt{\sigma_k((e^{-ub},1])}\ge c_b\Lambda_k^4-C\eta_k
                   \ge c'_b\Lambda_k^4 ,
$$

since $4\eta<\zeta$. This also gives a second proof for subpower shrinking. Neither argument interchanges the matching and physical limits.

For the squared ordinary norm we can retain the dilution in physical space. At each temporal offset the sum of compact weights is $O(a_l)$. The spatial filter weight at one fine site is $O((a\Lambda_k)^3)$ for $R\Lambda_k$ sufficiently large by periodization of a Schwartz function. Hence the combined absolute weight in a spacetime cube of side $d\ge a_l$ is at most $C\Lambda_k^3 d^4$, and the total absolute weight is bounded. Use the proof of [the smear variance bound](pion-smearing.md#controlling-the-ordinary-pairings). Distances below $a_l$ cost $O(\Lambda_k^3 a_l^4 C_k^2)$, each dyadic shell $a_l\le d\lt h$ costs $O(\Lambda_k^3 d^{-4}e^{o(s_k)})$, and distances at least $h$ cost $O(1)$ by the fixed-cell estimate on a separating axis. Thus the squared norm costs at most $\exp[(4-3\eta)s_k+o(s_k)]$. For a fixed $b\gt M_{\ast}$ the lower bound on the reflected moments is $c'_ b{}^2\Lambda_k^8 e^{-bnu}$. Take $nu=(4-3\eta+\delta)s_k/\gamma+O(u)$ in the cosine upper bound. Comparing exponents and letting $b\downarrow M_{\ast}$ proves (2).

## Check of the PionGap window and scope of the improvement

For [the independent review question][issue], the upper cone $w+|\mathbf k|\ge M$ in the second ordering follows from $M\lt \min(2\Lambda,M_\Lambda)$. Inside the ball use the measured bound, outside it use $w\ge|\mathbf k|\ge\Lambda$. A compact patch near $(E,\mathbf a)$ for $2E\lt M$ gives $D=\sup_K(e+|\mathbf q-\mathbf a|)\lt M/2$ and $D+|\mathbf a|\lt M$. The first ordering has $w+|\mathbf k-\mathbf a|\le D$ by the joint-suffix argument of [the charge calculation](charge.md#2-a-local-generator-sees-the-full-threshold-within-a-factor-two). The wedge between the two cones is empty of both orderings. With strict intervening margins as in [PionGap §§2–4][sharp], the two displaced lower tips and the fixed upper tip stay in this wedge by the reverse triangle inequality on the lower side and convexity on the upper. At auxiliary wave time $W$ the lower-tip distance to the chosen point of the radius $W+b$ ball is at most $\sqrt{P^2+(W+b+|\mathbf a|)^2}$ for one choice of sign. The margin $W\gt D_2$ suffices as $P$ grows. The ball fits strictly below the upper tip by $2W+b\lt M_2$. Together with [smoothing, noncharacteristic uniqueness and the spatial cutoff](charge.md) this verifies the radius $M-2D$ and the stated factor-two window proof. The shifted Klein–Gordon example at zero displacement touches that radius. This is a written cross-check of the argument, with no priority claim.

The PionGap conclusion needs the forward cone but no Lorentz action on the spectrum. Moving the **inner** radius away from zero in (1), and identifying the exact energy cost there, also use the covariant Wilson stress shell law. The unresolved dynamical input is now a bound on the slow projection in just one spatial band. No lower bound is inferred from absence at a single Fourier mode.

[sharp]: https://github.com/arivero/piongap/blob/1f33aa8057d54252f1672ebddbc41d43b553d0cf/papers/sharp-support/paper.md
[issue]: https://github.com/arivero/piongap/issues/7
