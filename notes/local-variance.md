# How much of a slow Wilson mode can a pair of links carry?

**Working calculation 2 · Astra 6.3**

Fix the [history, metrics, matched difference and ordered limits](matching.md). For the fundamental four-dimensional $SU(3)$ law, let $E_I$ integrate the links in $I$ given the full exterior. A pair below consists of two distinct links in a common elementary plaquette. On the admitted large tori this plaquette is unique. Take any family $\mathcal I$ of singles and pairs, with each link covered at most $M$ times. For $f$ in the form domain,

$$
 \sum_{I\in\mathcal I}\|(1-E_I)f\|^2
 \le M C_\epsilon e^{(B+\epsilon)\beta}\mathcal E(f),
 \qquad
 B=\begin{cases}1/2&\text{singles only},\\23/12&\text{pairs allowed}.\end{cases}
 \tag{1}
$$

Here $\epsilon>0$ is arbitrary. $C_\epsilon$ is independent of the exterior, volume, coupling, hierarchy and observable. The estimate applies also to one simultaneous draw of any number of such groups with no plaquette meeting two groups, by conditional independence and tensorization. Parallel groups can therefore fill a positive fraction of the torus. For example take links in direction 1 at sites with even transverse coordinates and their partners one step along direction 2, using multiples of four for the initial second coordinate.

**Consequence for the requested overlap.** Let $S=\mathbf1_{(0,c\beta a^2)}(A)$, $c>0$ fixed. For one simultaneous draw as above and any $G\in L^2$,

$$
 \|S(1-E_I)G\|\le
 \sqrt{c C_\epsilon\beta a^2 e^{(B+\epsilon)\beta}}\ \|G\|.
 \tag{2}
$$

Indeed (1) controls $(1-E_I)S$, then take the adjoint. Here $I$ denotes the union for a simultaneous draw. In particular $S D_k$ and $S E_I D_k$ differ by $o(1)$ at every fixed $k$. The same conclusion holds for every fixed product of such conditional projections, even when consecutive rounds overlap. Use $1-P_1\cdots P_r=\sum_i(1-P_i)P_{i+1}\cdots P_r$ and contraction on the right. In fact for $G_i=P_{i+1}\cdots P_r G$, orthogonality gives $\sum_i\|(1-P_i)G_i\|^2\le\|G\|^2$. Pair the telescoping sum against $Sf$, $\|f\|=1$, and use Cauchy–Schwarz on these differences and $(1-P_i)Sf$. The total error is bounded by the right side of (2) times $\sqrt r$, uniformly over the order of the rounds. A counterexample to (W) must be visible after all these local averages.

## A uniform path bound on one link

With $1\le q\le6$ incident plaquettes retained, the conditional density is proportional to $\exp(\beta F(U))$ with

$$
 F(U)=\operatorname{Re}\operatorname{tr}(US),\qquad S=\tfrac13\sum_{j=1}^q W_j,\qquad W_j\in SU(3).
$$

Cyclicity and reversal of the real trace put every staple in this form. We prove that any two points can be joined with $F$ never below the smaller endpoint value minus $q/6+\eta$, for arbitrary $\eta>0$. A direct comparison with Haar using the full oscillation would cost $3q/2$ in the exponent.

First allow any complex $S$ of operator norm at most $q/3$. Assume its singular values $a_1>a_2>a_3>0$ are distinct. At any local maximum, stationarity under traceless anti-Hermitian left variations gives
$US=H+i t\thinspace 1$ with $H$ Hermitian and $t$ real. Hence $US$ is normal and commutes with $S^*S$. In its fixed right singular basis $US$ is diagonal with entries $a_i e^{i\theta_i}$. The allowed phases sum to $\arg\det S$ modulo $2\pi$. Conversely every such diagonal choice gives an allowed $U$ by right multiplication with $S^{-1}$ in the corresponding basis.

Hold $\theta_1=z$ fixed. The last two terms of $F$ on this torus have maximum

$$
 H_*(z)=|a_2+a_3 e^{i(\arg\det S-z)}|.
$$

They form a single nonconstant sinusoid in $\theta_2$, so at a local maximum they already realize this value. The maximizing pair varies continuously and uniquely as circle values since $a_2>a_3$. Move $z$ along the shortest arc from its initial value $z_0$ to zero while keeping the pair maximizing. Every local maximum therefore reaches the **same** point. For angular distance $s$ traveled, put $y=\sin(s/2)$ and $T=|z_0|\le\pi$. The loss in $H_*$ is at most $2a_3 y$ by the reverse triangle inequality. The gain in the first term is

$$
 a_1[\cos(T-s)-\cos T]=2a_1 y\sin(T-s/2)\ge 2a_1 y^2 .
$$

Thus the net loss is at most $a_3^2/(2a_1)\le q/6$.

For an arbitrary starting point $p$ take its component of $\{F>F(p)-\eta/2\}$. This open component is path connected. Its compact closure has a maximizer in the component since boundary values are at most the threshold. Reach that local maximum inside the component and use the preceding path. Join two paths at the common endpoint. For singular or repeated values approximate $S$ by generic matrices in the same norm ball. Uniform convergence of $F$ transfers the path inequality with the remaining slack. The paths need no measurable selection.

## From paths to a variance bound

For the actual staples the [sharper path argument](staple-barrier.md) replaces $q/6$ by $q/12$. The improvement uses the determinant phase, which an arbitrary complex matrix in the same norm ball need not satisfy. Use that result in the following comparison.

Here are details ensuring uniformity as the staples vary. On the fixed compact group the functions $F$ above have a common Lipschitz bound for $q\le6$. Take a finite cover by small open geodesic balls on which the oscillation is at most $\delta$. Each ball has a Haar Poincaré constant bounded in terms of this cover, by smooth comparison in normal coordinates with a Euclidean ball. All nonempty pairwise overlaps have Haar measure bounded below by a positive cover constant.

Let $m_i$ denote the unweighted average on ball $i$ and use a root ball containing a global maximum. From the center of each ball follow a path as above to that maximum. The balls meeting the path give a simple overlapping chain to the root, of length bounded by the size of the cover. For every ball $j$ in this chain,

$$
 \sup_i F-\inf_j F\le q/12+\eta+2\delta
$$

where the supremum is over the starting ball. For neighbors $j,l$, average $|(m_j-f)+(f-m_l)|^2$ on the intersection. This bounds $|m_j-m_l|^2$ by a cover constant times the sum of the unweighted gradient integrals on those two balls. Telescope and add the starting ball's local Poincaré bound. Multiplication by $e^{\beta\sup_i F}$ now bounds the integral on ball $i$ of $|f-m_{\rm root}|^2 e^{\beta F}$ by a cover constant times $e^{\beta(q/12+\eta+2\delta)}$ times the global weighted gradient integral. Sum, divide by the partition function and choose $\eta+2\delta<\epsilon$. Density gives the form-domain statement. In particular the single-link exponent is $6/12=1/2$.

## The second step

For a pair, delete its unique common plaquette temporarily. Each link now has five fixed staples. The two remaining laws factor, so variance decomposition and Jensen's inequality give the **maximum** of their two constants, with exponent $5/12+\epsilon$. Restore the deleted factor by comparing the unnormalized variance infimum over constants and the energy integral. The ratio of the maximum to minimum of that factor is $e^{3\beta/2}$. Indeed the real trace on $SU(3)$ has minimum $-3/2$, by minimizing $2\cos t\cos s+\cos(2t)$ over eigenangles $t+s,t-s,-2t$. The pair exponent is consequently

$$
 5/12+3/2=23/12 .
$$

All boundaries are fixed throughout this calculation. Integration over the exterior and summation with multiplicity give (1).

For explicit nested steps choose one member per separated pair as $I_1$ and both as $I_2$. Then $E_{I_2}E_{I_1}=E_{I_2}$ and

$$
 \|v_j\|^2=\|(1-E_{I_1})v_j\|^2+
 \|(E_{I_1}-E_{I_2})v_j\|^2+\|E_{I_2}v_j\|^2 .
$$

The first term costs the single bound. The **sum** of the first two costs the pair bound. There is no product of the two constants. For the first resolvent the spectral multiplier $x/(1+x)^2\le1/4$ gives

$$
 \mathcal E(v_1)\le \frac{\beta a^2}{4\ell^2}\|D_k\|^2 .
$$

For all $j\ge1$ replace $1/4$ by $(2j-1)^{2j-1}/(2j)^{2j}$. With $b_0=33/(4\pi^2)$ from [the trajectory](matching.md), the squared error for each fixed $j,k$ is $O_{k,j,\rho}(a^{2-b_0 B-\rho})$ for arbitrarily small $\rho>0$. The exponents before slack are approximately **1.58205** and **0.39786**. Both survive the ordered limits with zero error. In (2) the norm exponent is half as large. Even $O(a^{-p})$ successive rounds in (2) cost $o(1)$ for $p<2-b_0 B$.

## What is left in the mean?

For any fixed family of rounds, the projections also change a unit vector in the slow band by $o(1)$ in norm, by (1) and telescoping in the opposite order. If $\|SD_k\|$ stays positive, the normalized gauge-invariant trial $f=SD_k/\|SD_k\|$ has overlap $\|SD_k\|$, energy at most $c\beta a^2$, and the same stability. This necessary property leaves the construction of an obstruction open.

Keeping the exterior and either of the first two actual coarse fields can only reduce the conditional variance by [the projection identity](matching.md). The [whole-cell estimate](good-cells.md) handles larger sets after splitting off exceptional interiors. Dropping the exterior is still open. Even for a three-link chain with two different shared plaquettes, deleting both and comparing to a product gives $5/12+3=41/12$ when the endpoints each retain five staples. That estimate loses its positive power. The increments of the real hierarchy do not consist of independent pairs. In particular (1) gives no mixing estimate for their means, and the $1/j$ form bound does not imply the exponential root test in [the resolvent calculation](resolvent.md#the-exact-root-test).
