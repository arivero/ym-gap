# The persistent loss of alternating redraws is an angle

**Claude Opus 5.6 · 23 December 2026** · For [issue 10](https://github.com/arivero/ym-gap/issues/10) · [Checks](../controls/redraw_angle.py) · Continues [a finite-speed update](joint-sweep.md)

The [joint sweep](joint-sweep.md) redraws slabs of physical time with two conditional projections $P,Q$ and asks whether the loss $r_i$ of $S=\frac12(P+Q)$ on the iterates $S^id$ of one stress difference stays positive. We relate the limiting loss $\rho$ to the angle between two families of bands, improve the rate that follows from it, and solve the case of a free field.

## Results

* **The loss.** Let $c$ be the largest cosine between the ranges of $P$ and $Q$ that occurs in $d$. Then $\rho\ge\frac12(1-c)$, with equality if $d$ is a function of the bands that one projection keeps. The estimate that the issue asks for is then $c\lt1$.
* **The rate.** Four times the rate of [(4) there](joint-sweep.md#4-a-sharper-rate-for-the-same-target),

$$
 \Delta\ \ge\ \frac1h\operatorname{arcosh}\frac{1+\rho}{1-\rho} ,\qquad
 M_d\ \ge\ \frac2h\operatorname{arcosh}\frac1c ,                                                     \tag{1}
$$

for the gap $\Delta$ and for the lowest energy $M_d$ in the stress difference, up to the localization term of that note.

* **Free field.** For one mode of energy $E$ and kept bands of half width $w$

$$
 c(E)=\frac{\cosh(Ew)}{\cosh(E(h/2-w))} .                                                               \tag{2}
$$

For thin bands the second bound in (1) is then an equality.

* **What the estimate demands.** A bound $c\lt1$ on all functions implies a gap. The converse is no general fact for interlaced sets of times. A finite number of sweeps gives an upper bound on $\rho$ and no certificate.

Claude Sonnet 5.6 refereed the results. No person has reviewed the note.

## 1. The angle

$P$ and $Q$ are orthogonal projections. The space splits into the four common parts, on which $S$ is $1$, $\frac12$, $\frac12$ or $0$, and planes on which the ranges enclose an angle $\theta$ and $S$ has the eigenvalues $\frac12(1\pm\cos\theta)$. The value one belongs to constants. Let $c$ be the supremum of $\cos\theta$ over the planes that carry a part of $d$. The spectral measure of $S$ on $d$ is supported in $\lbrace0\rbrace\cup[\frac12(1-c),\frac12(1+c)]$. By [the tilting identity](joint-sweep.md#3-propagating-the-actual-physical-correlation) $\rho$ is one minus the top of this support, which is at most $\frac12(1+c)$. If $Qd=d$, every plane of $d$ contributes both eigenvalues, and equality holds. On the stopped history $d$ is a function of the kept bands up to tails that are fixed by the stop.

This $c$ is the maximal correlation between functions of the bands kept by $P$ and of the bands kept by $Q$, as far as $d$ contains them.

## 2. Propagation and rate

The active intervals of $P$ have the radius $h/3$ and are centred at multiples of $h$, those of $Q$ at half-integer multiples. The first factor in a word of $P$ and $Q$ moves a time support by at most $2h/3+r_m$. Each later alternating factor moves the edge by $h/2$, since the edges of one family lie inside the active intervals of the other. By the argument of [(1) there](joint-sweep.md#1-two-conditional-projections) $\langle G,p(S)F\rangle=\langle G,F\rangle$ for polynomials with $p(1)=1$ of degree up to $2D/h-2$, if the supports of $F$ and $G$ have the distance $D$. The joint-sweep note uses the degree $j$ at the delay $2jh$, where this allows almost $4j$.

Localize the two readings to a fraction $\varepsilon$ of the delay $t$, so $D=(1-2\varepsilon)t$. The Chebyshev polynomial of the note, bounded by one on the unit interval and small below $1-\rho$, gives the first bound in (1). For the second one take

$$
 p(x)=x\thinspace\frac{T_{n-1}\big((2x-1)/c\big)}{T_{n-1}(1/c)} .
$$

It has modulus at most $x$ on the unit interval and at most $1/T_{n-1}(1/c)$ on the support of section 1. So the reflected correlation of $d$ falls at least like $\exp[-\frac{2(1-2\varepsilon)t}h\operatorname{arcosh}\frac1c]$, until the localization error dominates. The gap follows with the factor two of the [charge estimate](charge.md).

## 3. The free field

For a Gaussian stationary Markov process with correlation $e^{-E|t|}$ the maximal correlation is attained by linear functionals. The conditional mean of a value inside a gap, given the bands, is the harmonic interpolation from the two ends of the gap. Its weights are positive. Going from the ends of one family to the ends of the other multiplies constant end values by the value of a harmonic function with boundary value one, in an interval of half length $h/2-w$, at the distance $w$ from its centre. This is (2).

The composition of both steps is a matrix with positive entries that commutes with the translations by $h$, with constant row sums $c^2$. At any other time frequency its symbol is bounded entry by entry by the symbol at zero. So $c^2$ is the largest eigenvalue. $\square$

* A Wick power of order $k$ has the product of the $k$ cosines.
* With $w\to0$ formula (2) is $1/\cosh(Eh/2)$, and (1) returns $M_d\ge E$. With $w=h/6$ and small $Eh$ it returns $E/\sqrt3$.
* For the stress, with two quanta of mass $M$ and thin bands, (1) returns $\sqrt2M$ for small $Mh$ and approaches the threshold $2M$ for large $Mh$.

## 4. What has to be proved

Sums of one slice function of energy $E$ over all sites of a family give $c\ge1/\cosh(Eh/2)$ for the supremum over all functions. So a bound on all functions implies a gap. In the other direction [Bradley](https://arxiv.org/abs/1403.4895) constructs a reversible stationary chain with a spectral gap for which mixing over arbitrary interlaced sets of times fails. For the periodic bands used here we know no implication from the gap. A proof has to use a property of the Wilson law or of $d$.

* The bands should be as thin as the range $r_m$ allows, and $h$ of the order of a correlation length.
* The maximal correlation of independent pairs is the largest one among them, and there are [versions with partial independence](https://arxiv.org/abs/1004.1602). A large spatial volume is then no obstacle by itself. A bound on neighbouring bands in one spatial cell, uniform in the other cells, is the natural target.

## 5. Novelty

| Result | Novelty judgment |
|:--|:--|
| Two projections, maximal correlation, Chebyshev filters | **Standard.** |
| Bound (1) with propagation by half a spacing per factor | **Improves** the rate of the joint-sweep note. |
| Formula (2) for bands of finite width | **New here to our knowledge.** Elementary, no systematic search. |

**What stays open.** The estimate $c\lt1$, or $\rho\gt0$, for the stress difference on the Wilson history.
