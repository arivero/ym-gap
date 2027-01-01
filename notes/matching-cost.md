# How fast must the unwanted weight disappear?

**Working calculation · Astra 6.3**

Fix [the same history and two cells](matching.md), with $h=a_{m_0}$, $d=h$ and $u=2h$. Let $s_k=\log(1/a_k)$ in reference units. For either link generator use the scale $\lambda_a$ and physical rate $\gamma$ in [the cosine estimate](wave-window.md). Write

$$
 w_k=\mathcal U\|\mathbf1_{[0,\lambda_a)}(A)D_k\|^2,\qquad
 V_k=\mathcal U\|D_k\|^2,\qquad \mathcal U=\limsup_R\limsup_a .
$$

Let $M_{\ast}$ be the lower edge of the **positive** physical energies measured by the padded time difference in the phase average. Equivalently it is the infimum of $M_{00}$ over the selected characters. This follows by continuous nonnegative spectral tests, the positive filter $e^{-2dE}(1-e^{-uE})^2$ for finite $E>0$, and full support as in [the phase argument](propagation.md#5-what-reaches-each-phase). In particular $0\le M_{\ast}<\infty$ by [nontriviality and the charge comparison](charge.md). A common lower bound for $M_{\ast}$ gives half that bound on the gap of every phase.

## Results
The subsequent [positive-smear argument](pion-smearing.md) improves the point cost from eight to four on the same link hypotheses.

1. **A power on any unbounded subsequence suffices.** If $w_k\le\exp[-\delta s_k+o(s_k)]$ along some $k\to\infty$, with $\delta>0$, then

   $$M_{\ast}\ \ge\ \gamma\thinspace \frac{\delta}{8+\delta}. \tag{1}$$

   More generally replace $8$ by any nonnegative $v$ for which $V_k\le\exp[v s_k+o(s_k)]$ there. If $V_k$ is uniformly bounded, mere convergence $w_k\to0$ along that subsequence gives $M_{\ast}\ge\gamma$.
2. **There is a converse obstruction above the physical threshold.** For any $\gamma>M_{\ast}$ and every $b$ with $M_{\ast}<b<\gamma$, all sufficiently large fixed $k$ obey

   $$w_k\ge C_b(1+V_k)^{-b/(\gamma-b)}. \tag{2}$$

   The positive constant can depend on $\gamma$, the history and fixed geometry. A gapless phase would force $w_k\ge\exp[-o(s_k)]$ in the sense $\liminf_k s_k^{-1}\log w_k\ge0$ at **every** fixed positive threshold.
3. **A nonzero range of thresholds already fails.** Let $e_0,e_1$ be the two finite continuum increment pairings at delays zero and $u$ in the average, and put $B=-u^{-1}\log(e_1/e_0)$. Both are strictly positive, $B<\infty$, and $M_{\ast}\le B$. In particular every diffusion candidate $c>3B^2/(2N)$ fails for every sufficiently large fixed $k$. The analogous rate-one link bath exclusion is $c_{\rm h}>3B^2/2$. This gives a bound in terms of actual separated readings. There is no numerical value for $B$ assumed here. One can replace $B$ by $B_n=-u^{-1}\log(e_{n+1}/e_n)$ at any fixed delay. The ratios increase by Cauchy–Schwarz and converge to the upper support edge because their geometric means do. Thus $B_n\downarrow M_{\ast}$. This does not evaluate the endpoint from a finite list.

These statements use only qualitative convergence of the matching. They avoid paying a second rate loss from the matching error in [Wilson (20)](https://github.com/arivero/piongap/blob/63ed309dd7c79991957c80f6ceb1225f48de8d3e/papers/ym-gap/paper.md#a-version-with-nonzero-errors).

## What the actual construction costs

In the [November manuscript](https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=337), the weight-four cylinder has factor $a_k^{-4}$, fixed stencils and $|c_k|\le C_{m_0} e^{o(s_k)}$ by (33.2). The threshold factors $t_k^{-l_\alpha}$ cost $e^{o(s_k)}$ by §16.1 and (4.1), since $l_\alpha$ is fixed, $\widehat\beta_k=O(1+s_k)$ and $\log(1/t_k)=O(\log(2+s_k))$. Pullback is a contraction in supremum norm. Hence

$$
   C_k\le e^{4s_k+o(s_k)},\qquad V_k\le4C_k^2\le e^{8s_k+o(s_k)}.
$$

This is an upper bound. The factor eight need not be optimal.

For comparison, take the scheduled discrepancy exponent $0<\zeta<2/5$ in Lemmas 22.1 and 22.3. Equations (22.6), (23.15) and the actual joint initialization on pp. 337–340 give a cell error $\eta_k\le e^{-\zeta s_k+o(s_k)}$. Use the exponent admitted by the fixed history. The [two replacements](propagation.md#4-removing-c_k-and-matching-the-two-cells) cost at most $\eta_k(2C_h+\eta_k)$ per separated pair, uniformly in the grid delay once the period is large enough for that delay. Thus if $w_k\le e^{-\delta s_k+o(s_k)}$, the direct combined-error method with the new link rate gives (1) with $\min(\delta,\zeta)$ in place of $\delta$. Indeed for $d'=\min(\delta,\zeta)$ take $nu=(8+d')s_k/\gamma+O(u)$ and apply (1) of [the cosine estimate](wave-window.md) to each fixed $k,n$ after the ordered limits. This proves at least the polynomial relation requested in Wilson (20), with any exponent $p>8/d'$ for the combined error, treating a zero error separately. The next argument avoids the cap at $\zeta$.

## Use positivity before comparing late times

For each fixed $k$, extract simultaneous limits of all reflected increment pairings $e_{k,n}$ at delays $nu$ in the prescribed order. By the two positive Hankel tests and boundedness at fixed $k$ there are finite positive measures

$$
 e_{k,n}=\int_{[0,1]} x^n\thinspace d\sigma_k(x).
$$

Here $d\sigma_k=(1-x)^2d\rho_k$ in [the propagation calculation](propagation.md#4-removing-c_k-and-matching-the-two-cells). None of this requires small slow weight. The averaged physical pairings $e_n$ have the same representation with $\sigma$ and $x=e^{-uE}$. Its upper support edge is $e^{-uM_{\ast}}$, so $e_1/e_0\le e^{-uM_{\ast}}$.

For each fixed $n$, $e_{k,n}\to e_n$ by separated matching. This includes $n=0$, since the padding separates the reflected fields. Total masses are therefore bounded independently of large $k$. Polynomial approximation yields $\sigma_k\Rightarrow\sigma$ for **any** choices of the simultaneous limiting sequences. Given $b>M_{\ast}$ the open set $(e^{-ub},1]$ in $[0,1]$ has positive $\sigma$ mass. Approximate its indicator from below by a continuous nonnegative test. For a common $m_b>0$ and all sufficiently large $k$ we get the simultaneous lower bound

$$
                  e_{k,n}\ge m_b e^{-bnu}\quad(n\ge0). \tag{3}
$$

This moves only a fixed amount of spectral mass on an open set. Subtracting a matching error at the final large delay could instead swamp the signal.

On the same limits the cosine estimate gives

$$
              e_{k,n}\le 2 V_k e^{-\gamma nu}+w_k. \tag{4}
$$

For $M_{\ast}<b<\gamma$, choose $n$ to be the first nonnegative integer for which
$\exp((\gamma-b)nu)\ge \max(1,4V_k/m_b)$. Then $w_k\ge(m_b/2)e^{-bnu}$, proving (2) including the rounding cost. If the upper and lower exponent bounds on $V_k,w_k$ in item 1 hold, it follows that $\delta\le vb/(\gamma-b)$ for every such $b$. Let $b\downarrow M_{\ast}$. This proves (1), including $M_{\ast}=0$ by contradiction. For bounded $V_k$ take (2) directly. These arguments use a fixed $k$ over the two physical limits, then a late delay for that $k$. They require no joint limit along a changing mesh and period.

## A normalized witness

The lower bound admits an explicit spectral trial with a continuous multiplier. Set $T=\gamma(nu+h)$, $H=\operatorname{sech}T$, and

$$
 p_T(x)=
 \begin{cases}
 [\cosh(T\sqrt{1-x})-1]/[\cosh T-1],&0\le x<1,\\
 0,&x\ge1 .
 \end{cases}
$$

This is a nonnegative contraction. On any of the extracted limits,

$$
 e_{k,n}\le H V_k+(1-H)\mathcal U\langle D_k,p_T(A/\lambda_a)D_k\rangle .
$$

Indeed the absolute window multiplier in [identity (5)](wave-window.md) is bounded by $H+(1-H)p_T$. For the reflected and translated pair the two diagonal spectral measures agree at finite cutoff. Cauchy–Schwarz on spectral partitions bounds the variation on each set by this common diagonal measure, an inequality retained on continuous nonnegative tests in the limit. The right side follows. Choosing $n$ as in (4) makes the second term strictly positive.

Whenever nonzero, the vector

$$
   f=\frac{p_T(A/\lambda_a)D_k}{\|p_T(A/\lambda_a)D_k\|}
$$

is a normalized gauge-invariant trial supported below the threshold, with zero constant component. Its squared overlap with $D_k$ is at least $\langle D_k,p_T(A/\lambda_a)D_k\rangle$ since $p_T^2\le p_T$. Thus the obstruction can be read on a normalized trial on the realizing tails. It uses spectral calculus for the specified generator. The [two-moment alternative](https://github.com/arivero/ym-gap/blob/c449cd97ba747698896aa2d083cde789a889be26/notes/band-trial.md) avoids directly computing a narrow spectral filter.

## Overlapping blocks

Take a compatible cell side dividing $u$, for example $h$, so the schedule commutes with $\tau_u$. For this real even label at $d=h$ one has $\Theta D_k=-\tau_{-2u}D_k$. The left factor at delay $nu$ is therefore $-\tau_{-(n+2)u}D_k$. Its slow norm agrees with the right one without a reflection symmetry of the update schedule. The [finite adjustable shift](propagation.md#recovering-the-stated-finite-covariance-bound) gives (4) with a fixed delay-independent multiplier in place of two for each rate strictly below $\operatorname{arcosh}(1+32\lambda/315)/(4\ell)$, where $\ell$ is the physical cell side. The support allowance is bounded uniformly in large $k$. Thus the same power implication holds up to that rate by passage to the supremum. The [strip calculation](block-rate.md) improves that endpoint to $\kappa(\lambda)/(2\ell)$. For an incompatible shift symmetry one must bound both placements or use only $\sqrt{V_k w_k}$ for the remainder. The latter requires stronger decay.

**What remains.** This rules out a range of overly large thresholds and turns any fixed positive power of $a_k$ on a subsequence into a sufficient result. It leaves the small-threshold behavior of $w_k$ on the interacting history undetermined.
