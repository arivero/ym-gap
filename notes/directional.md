# Moving both boundaries of the conditional mean

**Working calculation · Astra 6.3**

**Update.** The [seam and charge calculation](charge-through-seam.md#5-the-exact-moving-loss) strengthens (4) to equality with the reflected reading at every fixed depth, with the original order of physical limits. The [clock argument](clock-obstruction.md) concerns a separate auxiliary average. Equations (1)–(4) here concern the physical measurement itself. They are independent of that calculation.

Fix the [same $SU(3)$ history and reading](matching.md), keeping $N$ symbolic in the link estimates. The time difference is at $h$ and $3h$, with $u=2h$. Let $M_{\ast}$ be the bottom of the positive-energy support in the averaged reading as in [the matching calculation](matching-cost.md). The target is a positive common gap in every character. The charge argument gives $\Delta_\alpha\ge M_{\ast}/2$.

There is an exact way to recover $M_{\ast}$ using directional conditional variances. It leads to a sufficient estimate on **one resolvent per physical depth**. It is enough to detect a positive fraction of fast weight on average. Neither a uniform bound at every depth nor the exclusion of every slow component is needed for this test.

## The nested experiment

Use the spatial-link slices $X_j$ at times $jh$ and put $M=R/(2h)$. Write $D_\star$ for the *literal* cutoff difference with the same normalized label, and $D_k$ for its bounded approximation. Let $\mathcal F_j$ keep the exterior of the open interval $(-jh,R/2+jh)$ on the circle. Retain the spatial links at the endpoints. Integrate every temporal link in the interval, including those incident from inside to either endpoint. At each fixed $j\ge0$ take the period large enough to keep the specified intervals disjoint from their unwanted periodic images.

Put

$$
 G_j=\mathbb E[D_\star\mid\mathcal F_j]
     =\mathbb E[D_\star\mid X_{-j},X_{M+j}],
 \qquad a_j^{\rm obs}=\|G_j\|^2 .
$$

The second equality is [Wilson slab independence](slices.md#geometry-and-the-original-test). The superscript distinguishes these squared norms from the mesh schedule. The exteriors are decreasing. Thus

$$
 G_{j+1}=\mathbb E[G_j\mid\mathcal F_{j+1}],\qquad
 a_j^{\rm obs}-a_{j+1}^{\rm obs}
   =\|G_j-G_{j+1}\|^2
   =\mathbb E\operatorname{Var}(G_j\mid X_{-j-1},X_{M+j+1}). \tag{1}
$$

In particular this loss is half the mean squared change of $G_j$ when drawing the new interior twice independently at the same exterior. The interval grows by $h$ at **both** ends. This keeps the generator below unchanged, including at the antipodal slice. This nested experiment and the translated groups of sixteen cells are distinct.

Write $G_{k,j}$ for the same means formed with $D_k$. The [two-antipode estimate](slices.md#a-bounded-preparation-at-the-antipodes) and contraction give

$$
 \|G_{k,j}-G_j\|\le\|G_{k,0}-G_0\|\le 2\eta_k,\qquad
 \max(\|G_{k,j}\|,\|G_j\|)\le K_h. \tag{2}
$$

The literal field has a potentially divergent ordinary coincidence norm, but (2) is uniform on the admitted tails. In any test below one may therefore use matched means, removing $k$ at each fixed list of depths **after** mesh refinement at fixed period and subsequent period growth.

## Exact rate in both ordered limits

Write $\mathcal L=\liminf_R\liminf_a$ and $\mathcal U=\limsup_R\limsup_a$ on the fixed history. Let

$$
 e_j=\int e^{-2j h E}\thinspace d\pi_h(E),\qquad
 d\pi_h=e^{-2h E}(1-e^{-2h E})^2\thinspace d\bar\nu(E)
$$

be the physical increment readings from [the two-slice measure](transfer.md#identifying-the-limit-and-the-exact-edge). Each $e_j>0$, and $-\log e_j/(2jh)\to M_{\ast}$.

First, the half-torus $(-jh,R/2-jh)$ is contained in the interval used to define $G_j$. Conditioning on its exterior instead gives a projection of larger or equal squared norm. Reflection about $-jh$ identifies this new norm with the literal increment pairing at extra separation $2jh$. Thus

$$
                 \mathcal U a_j^{\rm obs}\le e_j .
$$

For a lower bound take $j=2n$. Place $F_{l,n}=\Theta\tau_{nu}D_l$ strictly to the left of $-2nh$ using the real time reflection. It is $\mathcal F_{2n}$-measurable, so $\langle F_{l,n},G_{2n}\rangle=\langle F_{l,n},D_\star\rangle$. Its ordinary norm is bounded by $2C_l$. The mixed pairing differs from $e_n$ in ordered absolute upper limit by at most $2\eta_l\sqrt{e_{2n}}$. Indeed translate the whole pairing by $nu$ so that the discrepancy on the left is $\Theta(D_l-D_\star)$, and the right input is $\tau_{nu}D_\star$. Apply reflection Cauchy–Schwarz at zero, using (2) at $j=0$ on the left and the reflected norm at extra separation $2nu$ on the right. Consequently

$$
 \sqrt{\mathcal L a_{2n}^{\rm obs}}
 \ \ge\ \frac{[e_n-2\eta_l\sqrt{e_{2n}}]_+}{2C_l}. \tag{3}
$$

For each fixed $n$, choosing a large enough fixed $l$ proves strict positivity. This also covers odd depths by nesting.

Let $s_l=\log(1/a_l)$ for the **matching level**. We have
$\log(\sqrt{e_{2n}}/e_n)=o(n)$. By [the scheduled estimates](matching-cost.md#what-the-actual-construction-costs), $\eta_l\le e^{-\zeta s_l+o(s_l)}$ for some $\zeta>0$ and $C_l\le e^{4s_l+o(s_l)}$. Choose $s_l$ just above

$$
 \sqrt n+(2/\zeta)\log_+(4\sqrt{e_{2n}}/e_n).
$$

Here $\log_+ x=\max(\log x,0)$ and amplitudes use fixed reference units. The first level above this threshold has $s_l=o(n)$ since $s_{l+1}/s_l\to1$ by Definition 4.1. Thus (3) is at least $e_n e^{-o(n)}/4$ for large $n$. Squeeze the odd depths between consecutive even ones. We conclude

$$
 \boxed{\quad
 \lim_{j\to\infty}\frac{-\log\mathcal L a_j^{\rm obs}}{2jh}
 =\lim_{j\to\infty}\frac{-\log\mathcal U a_j^{\rm obs}}{2jh}
 = M_{\ast} .\quad} \tag{4}
$$

The level used for comparison is fixed through both physical limits for each $n$. This proof does not identify a finite thermal state with the infinite-volume vacuum. It does not assert equality with $e_j$ at fixed depth.

## Turning (1) into a single resolvent estimate

Use the **full** Wilson generator $A$, either link diffusion or the sum of rate-one exact single-link complementary conditional projections. Set

$$
 b=\begin{cases}\beta/N&\text{diffusion},\\1&\text{single-link draws},\end{cases}
 \qquad J_0=3b,\qquad
 \tau=\frac{J_0\pi^2a^2}{8h^2}.
$$

At **finite** cutoff, for every admissible step,

$$
 \boxed{\quad
 \|G_j-G_{j+1}\|^2
 \ge \left\langle G_j,\frac{A}{A+\tau}G_j\right\rangle .
 \quad} \tag{5}
$$

To see this use the gradient $d$ and positive one-form operator $\mathcal B$ of [the finite inverse proof](propagation.md#2-a-finite-inverse-between-two-supports). For a link with midpoint time $t$ let

$$
 \alpha(t)=\frac{\pi}{2}\min(1,\operatorname{dist}_{R}(t,\{-jh,R/2+jh\})/h),
 \qquad p(t)=(\cos\alpha(t),\sin\alpha(t)).
$$

The first component $\chi$ is supported strictly in the next interior $(-(j+1)h,R/2+(j+1)h)$. It equals one on both slices supporting $G_j$. In particular $\chi dG_j=dG_j$. This uses just $L^2$ approximation on the same slice pair for diffusion if needed. For a smooth potential $\phi$ the test $Z=d^{\ast}\chi d\phi$ has $\mathbb E[Z\mid\mathcal F_{j+1}]=0$ by integration in that interior, or by the tower property for the link projections. Hence

$$
 \|G_j-G_{j+1}\|^2\ge
  2\operatorname{Re}\langle G_j,A\phi\rangle-\|Z\|^2 .
$$

The [two-component localization identity](divergence.md#weighted-divergences-with-a-common-potential) applied to $\xi=d\phi$ gives

$$
 \|Z\|^2\le\sum_{\nu=1}^2\langle p_\nu\xi,\mathcal B p_\nu\xi\rangle
 \le \|A\phi\|^2+\tau\|d\phi\|^2 .
$$

Indeed the off-diagonal change is multiplied by $\cos(\alpha(t_e)-\alpha(t_f))-1$. In lattice units its magnitude is bounded by $\pi^2 a^2/(8h^2)$ times the squared time distance. The midpoint matrix in the [link count](propagation.md#2-a-finite-inverse-between-two-supports) has norm $3b$ with the same half-step factor $1/4$. The diagonal is unchanged. For exact baths the same computation uses $\mathcal B=dd^{\ast}+C^{\ast}C$ and $Cd=0$, with no derivative of a conditional expectation. Optimizing at $\phi=(A+\tau)^{-1}G_j$ proves (5) by graph approximation. The sine component is only used to bound the cost.

## A sufficient input with no slow-band exclusion

For $a_j^{\rm obs}>0$ put $\widehat G_j=G_j/\sqrt{a_j^{\rm obs}}$ and

$$
 r_j=1-\langle\widehat G_j,\tau(A+\tau)^{-1}\widehat G_j\rangle .
$$

One may set $r_j=0$ at zero norm. For every fixed finite list the norms are bounded away from zero on the eventual tails by (3). These bounded multipliers also allow (2) to pass through normalization for each fixed list. Equations (1) and (5) give

$$
 \frac{a_J^{\rm obs}}{a_0^{\rm obs}}
 \le\prod_{j<J}(1-r_j)
 \le \left(1-\frac1J\sum_{j<J}r_j\right)^J ,
$$

where $J$ counts steps. Define

$$
 \rho=\limsup_{J\to\infty}\mathcal U\left(\frac1J\sum_{j<J}r_j\right).
$$

Then

$$
 \boxed{\quad\Delta_\alpha\ge\frac{-\log(1-\rho)}{4h}\quad}
 \tag{6}
$$

in every character. Indeed $a_0^{\rm obs}\to e_0$ in ordered limits. At fixed $J$ take the ordered **lower** limit on the left and the corresponding lower limit of the decreasing right side. Equation (4) holds for that lower limit too. Take a realizing subsequence in $J$ and use the charge comparison. In particular $\rho<1$ by finiteness of $M_{\ast}$. The actual mean logarithmic loss $J^{-1}\sum_{j<J}-\log(a_{j+1}^{\rm obs}/a_j^{\rm obs})$ has both ordered asymptotic values $2hM_{\ast}$ by telescoping. One can therefore strengthen (6) by replacing $-\log(1-\rho)$ by the ordered upper asymptotic mean of $-\log(1-r_j)$. The certificate can still underestimate the actual loss.

For any $c>0$, the fraction of the norm square of $\widehat G_j$ on $A\ge c b a^2$ times $c/(c+3\pi^2/(8h^2))$ is a lower bound on $r_j$. Only a positive average of these fractions would be needed. Conversely if $M_{\ast}=0$, for every such $c$ the average high fraction must go to zero in the specified upper limits. The actual normalized $\widehat G_j$ then give candidates with most weight at low auxiliary energy on a density-one set of depths in the averaged sense. This conclusion concerns a bounded spectral multiplier. It says nothing about the energy of an unbounded high-frequency tail.

## A sharper band test and a converse for the seam

For $c>0$ set $S=\mathbf1_{[0,c b a^2)}(A)$ and $\gamma=\sqrt{2c/3}$. Thus $c$ here is measured relative to $b a^2$ in either link convention. For fixed $j,m$ with $m>0$ the two slice pairs supporting $G_j,G_{j+m}$ are at least $mh$ apart on the large-period tails. Both readings are centered by translation invariance of the increment. Put $H_m=\operatorname{sech}(\gamma mh)$. The [cosine comparison (6)](wave-window.md#retaining-the-slow-part) and nesting give

$$
 \mathcal U\left[
 a_{j+m}^{\rm obs}-\|S G_j\|^2-H_m^2\|(1-S)G_j\|^2
 \right]_+=0 . \tag{7}
$$

Indeed their pairing equals $a_{j+m}^{\rm obs}$. Apply Cauchy–Schwarz to the two terms in that comparison, paying $\sqrt{a_{j+m}^{\rm obs}}$ on the later side. The boundedness and fixed-depth lower estimates above justify division. This uses exactly the unpinned dynamics because the supports move at both ends.

At $m=1$ the allowed loss in (6) may therefore be taken as
$\tanh^2(\gamma h)\|(1-S)\widehat G_j\|^2$, taking the two physical limits at each finite list before multiplying a growing number of factors. This improves the coefficient on that band because $\sinh^2(\gamma h)\ge(\gamma h)^2>4(\gamma h)^2/\pi^2$.

At $j=0$ we obtain the lower bound

$$
 \mathcal L\|SG_0\|^2
  \ge \frac{[\mathcal L a_m^{\rm obs}-H_m^2 e_0]_+}{1-H_m^2}.
 \tag{8}
$$

For $\gamma>M_{\ast}$ the right side is strictly positive at some finite $m$ by (4). A computable comparison in terms of other readings is (3) at $m=2n$. If $\mathcal L\|SG_0\|^2=0$, then $M_{\ast}\ge\gamma$ and all phases have $\Delta_\alpha\ge\gamma/2$. By (2) this last sufficient hypothesis is equivalent to
$\liminf_{k\to\infty}\mathcal L\|S G_{k,0}\|^2=0$.
There is no level-dependent rate in this seam test. It is different from requiring small slow projection on the raw $D_k$ because $S$ need not commute with the conditional projection.

A positive lower bound in (8) gives a genuine unit witness on the two-slice **reading**, by applying $S$ to $G_0$ and dividing by its norm. It is gauge invariant and is supported at auxiliary energies below $c b a^2$ in the full Wilson law. It is not necessarily a function of two slices after the spectral projection.

**Remaining dynamical step.** Establish a lower bound on the average in (6) for the normalized means. At each depth this requires a single scalar solve with scale fixed by $h$, or a lower test from (5). The construction supplies the norms at depth zero and the comparison (3). Neither forces a strict average loss. An ordinary approximation of the exterior mean gives an upper estimate of a conditional variance, so it cannot certify this step unaided.

## Control with a moving pair of boundaries

[The Gaussian test](../controls/directional.py) uses the one-dimensional action in [the conditional update comparison](../controls/README.md#conditional-update-controls), $h=1$, and the linear increment at times one and three. Multiply the ordinary diffusion by $a$ so its linear generator is the periodic tridiagonal matrix with diagonal $2+a^2m^2$ and neighbors $-1$. Here the time row constant is two, giving $\tau=(\pi a/2)^2$. The linear single-site heat bath divides both the generator and shift by $2+a^2m^2$, hence gives the same fraction.

For an interval of $L$ steps the coefficients of the conditional mean of a site at offset $l$ are
$\sinh((L-l)\kappa)/\sinh(L\kappa)$ and $\sinh(l\kappa)/\sinh(L\kappa)$ with $\kappa=2\operatorname{arsinh}(ma/2)$, from the precision recurrence. For each fixed $m>0$ the two limits therefore give

$$
 G_j=(1-e^{-2m})e^{-(j+1)m}\phi_{-j},
 \qquad
 1-a_{j+1}^{\rm obs}/a_j^{\rm obs}=1-e^{-2m},\qquad
 r_j=\frac{m}{\sqrt{m^2+\pi^2/4}} .
$$

For the last equality use the ratio of the integrals of $(p^2+m^2+\pi^2/4)^{-1}$ and $(p^2+m^2)^{-1}$ over the line. Equivalently take the ratio of the corresponding on-site lattice Green functions before passing to the limits.

Now mix independent modes with intensity $(m-m_0)^6\thinspace dm$ for $m>m_0\ge0$. This last control uses the continuum prepared modes directly, or first cuts off the mass integral at both ends and then takes limits of the finite prepared norms. The unsmeared field need not have finite variance. Average the last two fractions above with weights proportional to
$(m-m_0)^6(1-e^{-2m})^2 e^{-2(j+1)m}/m$.
A positive $m_0$ gives the respective limits at $m_0$. At zero edge, substitution $y=2(j+1)m$ gives a limiting gamma density proportional to $y^7e^{-y}$, with convergence of all fixed moments by exponential domination. The true loss is asymptotic to $8/j$ and the certified loss to $8/(\pi j)$. Both averages in depth therefore tend to zero despite a large first-step loss.
