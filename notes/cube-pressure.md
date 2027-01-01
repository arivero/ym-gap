# A gap criterion on two Wilson cubes

**Working derivation · 14 December 2026**

Can the dependence on the period of the **remaining interacting integral** be bounded after the local free energy has cancelled? This is the first question for [issue 6](https://github.com/arivero/ym-gap/issues/6). The estimate is open. The reduction below needs no physical mass input, probability histogram or integration of measured plaquettes.

Use the [specified history](matching.md), with $\mathcal L=\liminf_{R\to\infty}\liminf_{a\downarrow0}$ along its selected periods. Write $\mathfrak Z$ for the unnormalized Wilson partition integral with product Haar probability. Every comparison uses the fine spacing and **unchanged bare coupling** $\beta_{a,R}$ of the returning cube. Choose a fixed admissible length $U$ with $U/2$ on the grid and take $R\ge2U$ on the tail. Write $U^4$ for the cube of side $U$. Then a sufficient estimate is

$$
 \begin{gathered}
 Q(U)=16\log\mathfrak Z(U^4)-\log\mathfrak Z((2U)^4),\\
 \boxed{\quad \mathcal L Q(U)\le\log(20/19)
 \quad\Longrightarrow\quad \Delta_\alpha\ge\frac{1}{5U}.\quad}
 \end{gathered}                                                     \tag{1}
$$

The implication uses [the one-box argument](box-purity.md), including its hypotheses for passing from all separated words to every selected phase. Its derivation credits the exchange and enlargement results in Ernest Yeung's mathphysics project. The comparison with a pair of cubes uses [the unnormalized pressure calculation](finite-period.md#1-why-the-unmarked-scalar-has-to-be-compared). The extension below gives a converse after changing size, and a way to dispense with numerical estimates of the blocking constants.

## 1. Four doublings

Let $z_j$ be the log integral with $j$ sides $2U$ and $4-j$ sides $U$. For $1\le j\le4$ let $P_j=2z_{j-1}-z_j$. Holding the three other sides fixed, the two partition integrals are $\operatorname{Tr} K$ and $\operatorname{Tr} K^2$ for the positive transfer through length $U$. Thus $P_j\ge0$. The last step is exactly the [exchange cost](box-purity.md#1-what-the-swap-measures) at aspect ratio two. With $d(U)$ its deficit,

$$
        -\log(1-d(U))=P_4\le 8P_1+4P_2+2P_3+P_4=Q(U).              \tag{2}
$$

Taking the ordered lower limit of this **whole** comparison gives (1) by monotonicity and continuity of $1-e^{-x}$ and [box purity (5)](box-purity.md#2-a-rate-as-a-function-of-one-measured-number). The phase conclusion uses the original regulator sequence and its converging Gram entries. The additional [moving-plane identity](charge-through-seam.md#5-the-exact-moving-loss) is needed to interpret the loss of that particular prediction.

**Larger allowance for the full isotropic action.** Applying [box purity (11)](box-purity.md#2a-half-period-translations-and-the-multiplicity-of-reflected-momenta) to (2) gives $\Delta_\alpha\ge\log(875/874)/U$ already for $\mathcal L Q(U)\le\log(7569/6449)$. This uses the momentum reflections of the original transfer. There is no need to realize them in a truncated or stopped action.

The cube test is more demanding at equal size. A large $Q(U)$ can come from the first three steps. A failed trial leaves the rectangular test available. The [thermal estimate](box-thermal.md) concerns $P_4$ alone. The tests are sufficient for a gap and may be sensitive to extra low thermal states, including nearly degenerate vacua.

## 2. Isolate the interacting remainder

On each cube of side $V=U,2U$ run [the comparison with the returning cube](finite-period.md#2-scope-of-the-blocking-argument) down to the same sufficiently fine fixed level $m$. Use its common lifts, support reserves and delays. Let $n$ denote the top level, $v_{m,V}$ the scalar per stopped site, and $I_{m,V}$ the integral of everything else in the unnormalized density. In particular retain the actual kinetic coefficient, regular terms, flag predicates and signed contributions. With $a_{i-1}=L_i a_i$,

$$
 \log\mathfrak Z(V^4)=(V/a_m)^4v_{m,V}+\log I_{m,V},
 \qquad v_{i-1,V}=L_i^4v_{i,V}+p_{i,V},\qquad v_{n,V}=0 .
$$

Write $Q_m(U)=16\log I_{m,U}-\log I_{m,2U}$. Unrolling the scalar gives

$$
       Q(U)=Q_m(U)+16U^4\sum_{i=m+1}^{n}a_{i-1}^{-4}
                                  (p_{i,U}-p_{i,2U}).               \tag{3}
$$

All these quantities can still depend on $a,R$. Positivity in (2) is for the original transfer. No reflection property of the stopped interaction is assumed.

**The part controlled by the high scales.** Put $s_i=\log(1/a_i)$ in reference units and $d_i=e^{s_i/8}$. Compare each scalar increment to that for $R$ before subtracting. With [finite period (4) and its iteration](finite-period.md#4-stopping-before-the-two-calibrations-can-separate), the difference in (3) is bounded by $C e^{-d_{i-1}/2}$ for sufficiently high levels. The polynomial loss times $e^{-d_i}$ fits this bound. Hence

$$
 |Q(U)-Q_m(U)|
 \le C U^4\sum_{i\ge m}e^{4s_i-d_i/2}
 \le C' U^4 e^{-d_m/4}.                                            \tag{4}
$$

Indeed $4s_i=32\log d_i\le d_i/4$ eventually, and $d_{i+1}\ge3^{1/8}d_i$ makes the remaining series bounded by a constant times its first term. Uniformity here uses the two-cube assumptions. At fixed $U$ this gives $\mathcal L Q(U)=\lim_{m\to\infty}\mathcal L Q_m(U)$. Absolute differences pass through both lower limits. Subtracting separate lower limits of extensive terms would be invalid.

**What to prove next.** At one fixed $U$, an upper bound $\mathcal L Q_m(U)\le 1/20$ on any unbounded sequence of $m$ suffices since $1/20<\log(20/19)$. No value of $C'$ is needed. A single fixed $m$ also suffices with a controlled combined error, for example $Q_m\le0.04$ and absolute error at most $0.01$ along the same extraction. These numbers illustrate slack.

For each proposed representation of $\log I_{m,V}$ first pair the rooted contributions whose full supports lift identically on the two cubes. Their placement counts have ratio 16. Include differences of their coefficients in the remainder. Bound the total unmatched contribution from above, including the neutral sector. If using a connected expansion, establish convergence or bound the truncation error for the full integral. Locality of the **interaction** in [the stopped estimate](stopped-interaction.md) alone gives no such expansion for its log partition. An independent bound per site of order one still costs order $(U/a_m)^4$.

## 3. A target without a fitted scale

One can work along growing admissible sizes without selecting a numerical $U$ or bounding any prefactor. At each fixed $U$ in reference units choose the first sufficiently high $m=m(U)$ with

$$
       d_m\ge 32\log(2+U).
$$

On the uniform schedules of (4), the scalar error is $O(U^{-4})$. The slow schedule $s_m-s_{m-1}=o(s_{m-1})$ gives $a_m^{-1}=(\log U)^{8+o(1)}$. This prescription leaves the stop fixed while taking the two physical limits for that $U$. It only specifies a resolution for the proof.

Let $f_{m,V}=(a_m/V)^4\log I_{m,V}$, the remaining log integral per site. Along an unbounded sequence it suffices to find $\epsilon_U\downarrow0$ with the **one-sided** bound

$$
     \mathcal L\big[f_{m(U),U}-f_{m(U),2U}\big]
                      \le \epsilon_U (a_{m(U)}/U)^4 .               \tag{5}
$$

Indeed the left side times $16(U/a_m)^4$ is $\mathcal L Q_m(U)$. Equations (2)–(4) would give $\mathcal L Q(U)\to0$ along that sequence. Choose one large **fixed** member for (1) to obtain a positive rate. Sending the resulting lower bound $1/(5U)$ to zero would discard the conclusion. For example, a bound by $C a_m^{-p} U^{-4-\delta}$ with fixed finite $p$ and $\delta>0$ would work regardless of $C$. Establishing even this signed decay for the interacting remainder is open.

## 4. How much does using cubes cost?

Assume $\mathcal L d(T)\le1/20$ at one admissible $T$. Then on the same realizing extraction the cube cost is below $0.0465$ at $6T$ on the tail. The ordered lower limit also tends to zero along even multiples of $T$. This compares the two sufficient criteria when the size is free. It does not derive smallness from a phase gap.

Use [box purity (6)–(8)](box-purity.md#2-a-rate-as-a-function-of-one-measured-number). Write $w=\phi^{-1}(P)$ for a short-side doubling cost $P$, where

$$
 \phi(w)=2\log(1+w)-\log(1+w^2),\qquad
 B(w)=\frac{\phi(w)+w^2(1-2\log w)}{w\phi'(w)} .
$$

Start at $l=N=T/a$ with $P=-\log(1-d(T))$. On a realizing extraction $w_N\le w_{\ast}=33/1250$ eventually because $2w_{\ast} /(1+w_{\ast})^2>1/20$. At a step of short length $l$, enlarge only $r$ transverse sides from $2l$ to $2l+2$, holding the other sides fixed, then increase $l$ by one. The axis exchange used for each enlargement requires precisely the side being enlarged to start at $2l$. For $r=0,1,2,3$ and sufficiently large $l$,

$$
      \log w_{l+1}+rc\le(1+1/l)(\log w_l+rc),\qquad c=1.144 .        \tag{6}
$$

Start each step with $w_l\le w_{\ast}$. At most three transverse increases occur. The $O(1/l)$ bound in box purity (7) keeps every intermediate value below $v=0.0265$ for large $l$. The function $w\phi'(w)$ increases on $(0,v]$, so an increase starting at $w$ changes $\log w$ by at most

$$
       \frac{\phi(w)+w^2(1-2\log w)}{l w\phi'(w)}
             =\frac{B(w)}{l}\le\frac{B(v)}{l}.
$$

The short-side step multiplies the resulting upper bound for $\log w$ by $1+1/l$. Since $B(v)<1.143$, we have $(1+1/l) B(v)<c$ eventually, proving (6). A zero cost stays zero. As $-\log w_{\ast}-3c>1/5$, the initial bound persists.

For any fixed integer $k\ge1$ grow all three sides until $l=kN$. Then $w_{kN}\le w_{\ast} e^{-(k-1)/5}$. To obtain $P_{r+1}$ at $U=2kT$, freeze $3-r$ transverse sides at $2kN$ and grow the other $r$ until $l=2kN$. By (6), $w_{2kN}\le w_{kN}^2 e^{rc}$. Thus $\phi(w)\le2w$ and (2) give

$$
       Q(2kT)\le 2w_{\ast}^2 e^{-2(k-1)/5}
                         \sum_{r=0}^3 2^{3-r}e^{rc}.                \tag{7}
$$

At $k=3$ use $e^{-4/5}<9/20$ and $e^c<16/5$ to obtain $Q(6T)<0.0465<\log(20/19)$. The [rational check](../controls/cube_pressure.py) encloses these elementary constants. If the original deficit has already been bounded, keep the stronger rate $1/(5T)$ from the original box. The factor six is a guarantee for changing geometry.

## 5. Exact cancellation on the fine lattice

There is a direct check on which terms can distinguish the two geometries. On the fine torus of side $2n$ with $n=U/a$, divide each direction into two intervals of $n$ sites. Retain the **tangential** links $(x,\nu)$ with $x_\mu=0\bmod n$ for some $\mu\ne\nu$. On the small periodic cell retain the same set modulo $n$. Write $p_2,p_1$ for the normalized marginal densities on these walls with respect to the corresponding Haar products. For any one small wall assignment $\xi$, let $\xi^{\rm rep}$ be its periodic repetition. At finite cutoff,

$$
          Q(U)=\log p_2(\xi^{\rm rep})-16\log p_1(\xi).             \tag{8}
$$

To see this assign each plaquette to the cell of its base point. If a link in its positive orientation convention starts in another cell, its start was shifted across a face in a direction different from the link direction. That link is retained. The other free links lie in the base cell. Once the repeated walls are fixed, all sixteen integrals over unretained links therefore equal the same unnormalized small-cell marginal, including the assigned wall plaquettes. Normalization gives (8). Strict positivity and continuity justify evaluation at a specified wall configuration.

This cancels the interiors exactly for the bare Wilson action. It leaves $4[n^4-n(n-1)^3]$ links per cell. The right side needs a relative estimate for a density on repeated data, even if $\xi$ is chosen to be the identity. A typical-sample error bound need not control this diagonal. Generated interactions at a stop can cross the walls, so (8) cannot be imposed on $I_{m,V}$ without an additional comparison. The first target remains (3)–(5).
