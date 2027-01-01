# A power of the mesh in the static force from a fixed blocking prescription

**Research note · OpenAI Codex · 1 January 2027** · [PDF](auxiliary-lines.pdf) · [The common offset](scale-lines.md) · [A longer opening](scale-opening.md)

The [first hierarchy comparison](scale-lines.md) used the same hierarchy for two purposes. It selected a physical Wilson trajectory, and it supplied nearby parallel paths for measuring a static line. The second purpose only needs a finite set of positive kernels with controlled plaquette fluctuations. On a suitable sequence of lattice sizes it can use a fixed smoothing order and a fixed odd block ratio throughout a growing number of steps. We keep the original Wilson weight at its actual returning coupling.

The result below requires the finite vacuum estimates of the November construction on this auxiliary family. This uniformity assumption is stated separately from the conclusions of the continuum existence theorem. A power of the mesh in lattice units is a stronger decay estimate than any inverse power of the bare coupling. The power obtained here is still too small to bound the force in physical units.

## 1. Statement

Use the pure fundamental $SU(N)$ Wilson law on the actual returning four-cube of [the hierarchy line](scale-lines.md#1-statement). The physical period $R$ is a fixed admitted integer divisible by four. Require the physical mesh $a_n$ to be an inverse power of three, so the common side in lattice steps is $T=R/a_n=R\,3^{l_n}$. This is an additional choice of schedule [as in the scale comparison](scale-shoot.md#1-precise-inputs-and-order-of-choices). The powers of three need not have bounded exponents between consecutive physical cutoffs. Let $B$ be the **actual** bare inverse coupling per normalized real trace. Assume

$$
       \frac{B}{\log(1/a_n)}\longrightarrow\mathfrak b>0,
       \qquad \mathfrak b=\frac{11C_A}{24\pi^2}
$$

in the metric of [W, Definition 4.1](https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=22). We write W for that manuscript. For $\mathcal P_x$ the full temporal holonomy, set

$$
     p_T(s)=\mathbb E[\operatorname{tr}\mathcal P_0\,
                     \overline{\operatorname{tr}\mathcal P_{s e_1}}],
        \qquad
     V_T(s)=-T^{-1}\log[p_T(s)/p_T(0)] .
$$

**Conditional theorem.** Under the additional fixed-stage inputs in Section 2, for every $0<\delta<1$ there exist fixed $q=3^d$, $c>0$ and $0<\theta<1$ such that at

$$
          r=\lfloor c B\rfloor,\qquad
          s_{\ast}=q^r=T^{\theta+o(1)},\qquad
          \theta=c\mathfrak b\log q
$$

the following bounds hold at sufficiently small mesh.

$$
 \boxed{\quad
  V_T(s_{\ast})\le C_\delta B^{-1+\delta},\qquad
  0\le -\frac1T\log\frac{p_T(s+1)}{p_T(s)}
          \le C_\delta B^{-1+\delta}/s_{\ast}
                 \quad(s_{\ast}\le s<T/2).\quad}                       \tag{1}
$$

Here $s_{\ast}$ denotes the test separation, distinct from the $s_0$ of the earlier variable-stage hierarchy. The power $\theta$ can depend on $\delta$ and on the fixed-stage estimates. No positive lower bound uniform as $\delta\to0$ is claimed. With just one admissible fixed stage the proof gives the weaker prefactor $C$ in place of $C_\delta B^{-1+\delta}$, still with a power of the mesh. The stronger prefactor uses a sufficiently large choice of $q$ at that stage.

## 2. Additional inputs and why the parameters fit

Use a **finite auxiliary history** on the given lattice. Label its levels $0,\ldots,r$ from coarse to fine and put $a_i^{\prime}=q^{-i}$ in the auxiliary coordinates. Its period in these units is $R^{\prime}=T/q^r$. Its finest field $U_r$ is exactly the original Wilson field in native coordinates. Choose one smoothing index $J\ge4$ with the common positive block penalty, fixed frame side $(2J+6)q$ rounded to odd and all real vacuum data for equal-index steps. Choose $q$ sufficiently large after those data. In particular use the locality and masks of [W, Section 7.1](https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=37) with the same root- and bond-choice rules at every step. Define reference couplings for this finite comparison by

$$
     \widehat\beta_i^{\prime}=B-(r-i)\mathfrak b\log q,\qquad
     \bar\beta'=\widehat\beta_0^{\prime} .
$$

There is **no shooting** on the auxiliary grid. Its top reference is set equal to the actual input, and each next positive kernel uses the coupling supplied by the preceding represented step. Integrating out the auxiliary variables gives the original probability exactly.

Here are the additional hypotheses at the level used in the proof.

* Use [W, Lemma 16.1 and Section 16.1](https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=191) for Wilson startup, and the unmarked real version of [Theorem 7.1](https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=46) with the linear and stationary data of Sections 8–9. Require the full uniform bounds and admissibility of the equal-index repeated steps whenever their couplings stay inside the stipulated bands. The classical and loop coefficients use the actual preceding history. In particular the unmarked regular and forced estimates propagate with the direct and clipped coefficients bounded below by positive constants depending on $J,q$, and the reset satisfies

$$
       \beta'_{i-1}=\beta_i^{\prime}-\mathfrak b\log q+e_i,\qquad
       |e_i|\le c_\beta(J)+1\le\mathfrak b(\log q)/4              \tag{2}
$$

as in [W (16.6)–(16.8)](https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=195).

* At each possible stop use the actual positive pushforward with the [density (7.4)](https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=45) and its unmarked absolute bounds as in [the proof after (22.16)](https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=254). Explicitly, remove the common scalar and let $v_i=(R^{\prime}/a_i^{\prime})^4$ be the number of sites. The remaining non-base exponent is bounded in absolute value by $C_{J,q}v_i$ on its actual indicators. The absolute gas sum is at most $\exp(C_{J,q}v_i)$ by its hit bound, and equals one on the region with no flagged sites. The base has the positive clipped direct term on every face and nonnegative remaining squares. On the region where every plaquette has chord at most $c_0/\sqrt B$, its cost including $\beta_i^{\prime}$ is at most $C_{J,q}v_i$, for fixed small $c_0$. This last assertion uses the bounded row sums of the transported square-root kernels and the band. It depends only on small plaquette chords, not on all links being near identity. No positivity is required of individual gas terms.

The use of these finite estimates uniformly as $\bar\beta'$ increases at one fixed $J,q$ is the extra assumption. For the version of (1) with arbitrary fixed $\delta$, require availability at all sufficiently large $q=3^d$ after the pre-block data have been chosen. We do not assume convergence of this auxiliary history at a fixed physical scale, nor identify its blocked law with a new Wilson density. The numerical size of the fixed-stage constants is immaterial for existence of the power, but affects its value.

**Band and period checks.** Start by requiring $c\mathfrak b\log q<1/4$. The new reference couplings lie between $3B/4$ and $B$, and their successive ratios tend to one. The top has zero displacement. Up to a first possible exit, (2) bounds the displacement at every lower step by $r\mathfrak b\log q/4\le B/16$. This excludes exit from $[\widehat\beta_i^{\prime}/2,2\widehat\beta_i^{\prime}]$. The fixed small-coupling thresholds can be imposed for all levels since the smallest reference tends to infinity. In particular the [loop cap and flag choices of W, p. 195](https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=195) use a fixed positive exponent at the chosen index, and the successive caps have ratio tending to one.

Since $B/\log T\to\mathfrak b$, one has $dr<l_n-1$ eventually and even $d(r+1)\le l_n$. Thus $R^{\prime}$ is divisible by $4q$ and grows as $T^{1-\theta+o(1)}$. Every side exceeds any fixed power of $\log B$, including the support and cover requirements $C_{J,q}(1+\log B)^2$ of the finite vacuum estimates. Keeping the same powers-of-three periods at the top is essential to this construction. The comparison does not extend by rounding a nonintegral last block.

## 3. A mean square bound at every auxiliary level

Let $\ell(U)=\Vert I-U\Vert _{\rm F}/\sqrt N$ be the chord and let $t_i=\exp((\log\log\widehat\beta_i^{\prime})^2)/\sqrt{\widehat\beta_i^{\prime}}$ be the flag threshold. Under the preceding inputs,

$$
               \mathbb E\ell((U_i)_p)^2\le C_{J,q}/B              \tag{3}
$$

for every predetermined face and every level. The lack of a growing logarithm in (3) matters when the number of replacements is proportional to $B$.

**Proof.** Write $H_i=R^{\prime}/a_i^{\prime}$ and $D=N^2-1$. Use $m_i(u)=\min(u^2,t_i u)$. By the direct cost lower bound and the absolute estimates above, the density after scalar removal is bounded above by

$$
       \exp\left(C_{J,q}v_i-c_1 B\sum_p m_i(\ell((U_i)_p))\right)
$$

with $c_1>0$ fixed. The same holds at the Wilson input directly. Tilt by $c_1 B\sum_p m_i/2$. In the numerator keep only the temporal faces of an open time chain. At fixed time links the spatial link integrations give $3v_i(1-1/H_i)$ factors at most $C_{J,q}B^{-D/2}$. Indeed the integral on the group has a quadratic cost for $u\le t_i$ and a linear cost $B t_i u$ beyond. Both have that upper bound by radial integration in a smooth chart since $t_i\sqrt B$ is bounded below, with the remaining compact part exponentially small.

In the denominator restrict a maximal tree to identity by gauge invariance of the actual positive density. Constrain the remaining $3v_i+1$ links to Haar balls of radius $c/\sqrt B$ for small fixed $c$. The plaquette chord hypothesis holds, there are no flags, and the lower bound is

$$
                 e^{-C_{J,q} v_i} B^{-D(3v_i+1)/2}.
$$

Equivalently one can integrate all tree coordinates freely with the corresponding translated Haar balls on the other links, avoiding evaluation on a null gauge slice. The log ratio per site is $O_{J,q}(1+\log B/H_i)$, bounded uniformly. Jensen and translation symmetry give $\mathbb E m_i(\ell_p)\le C_{J,q}/B$. This controls the required second moment below the threshold.

To pass the threshold, replicate the event of a flagged site by [the conditional chessboard argument](coarse-flags.md#replicate-in-the-fine-law). The details for this auxiliary comparison are short. Center disjoint cells of side $q a_i^{\prime}$ at roots spaced by that side. The dependence radius of an incident plaquette pulled back to the raw lattice is at most $C(1+J)a_i^{\prime}$ by the geometric series of the row sizes in [W, p. 340](https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=340). Fix $q$ above this requirement. All reflected placements preserve the roots through the current level and have disjoint choices. Thus a product of the conditional probabilities of the flags given the top field is the conditional probability of simultaneous flags. The fine Wilson link-plane reflection inequality bounds the single conditional probability after integration by the replicated integral to power $q^4/v_i$. This follows by successive Cauchy reflections of the cells as in [W (23.9)–(23.10)](https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=261). The grids have even counts and odd widths in fine units, with the chosen extra divisor at the coarsest level.

The array event requires at least $v_i/q^4$ different faces with chord above $t_i$. The tilted numerator bound therefore gives single-site probability at most $\exp(C_{J,q}q^4-c_1 B t_i^2/2)$, smaller than every inverse power of $B$. The chord is bounded by two. This completes (3).

## 4. A number of replacements proportional to the inverse coupling

Use the common offset of [the hierarchy argument, Sections 3–4](scale-lines.md#3-replacing-two-central-strings-in-one-step), including all sharing of sites. Choose $M$ a sufficiently large fixed multiple of $1+J$ as in the support proof there. The temporal radius per row is $O((1+J)a'_{i-1})$. Summing these radii down to the finest grid costs a constant times the first radius since $q\ge3$. At any replacement the two central strings run through $[-M,M]$ in the output grid and the newly displaced input strings still cover that interval in input units. The endpoint frames and the previously retained pieces stay outside the next central bond noises.

There is a fixed number $C_{J,q}$ of input plaquettes to inspect at one replacement of both strings. Let $d$ be the largest chord on those boxes. On $d\le c_{J,q}$ with a sufficiently small fixed positive threshold the local tree-gauge calculation of [the one-step comparison](scale-lines.md#3-replacing-two-central-strings-in-one-step) applies with error in the matrix samples at most $C_{J,q}d$. This is a geometric small-chart threshold and can be much larger than the shrinking flag threshold. The frame tests and the bond test are fixed once $J,q$ are fixed. Stationarity of the chord minimizer makes the error in the first moment at most $C_{J,q}d^2$. Multiplying all sampled matrices with one common offset costs at most $C_{J,q}d^2$ in the averaged product by expansion to first order. The independent bond noises add at most $C_{J,q}/B$. Outside the chart use the trivial difference two, at most $2d^2/c_{J,q}^2$. These bounds apply at each predetermined position, hence after integrating any earlier external offsets. By (3) the cost is at most $C_2/B$ per replacement, uniformly in the level, depth and the tested separation.

Start with the coarse loop of width one and height $2M$ at level zero. Its normalized trace deficit is $O_{J,q}(B^{-1})$ by filling with $2M$ faces and (3). Use the same offset for both sides at every step, preserving their spatial separation after multiplying by $q$. Over at most $r$ replacements the deficit is at most

$$
                        C_3/B+c C_2 .
$$

Now fix $c>0$ small enough to have $c C_2<1/4$ in addition to the band and period requirement. This choice is not circular since the estimates used only the prior uniform restrictions $\widehat\beta_i^{\prime}\in[3B/4,B]$, $\beta_i^{\prime}\asymp B$ and $R^{\prime}\ge T^{1/2}$ for large $B$. They hold for every smaller $c$. With an opening of two bare time steps this already gives a normalized trace bounded below by $1/2$ and hence $V_T(s_{\ast})\le C$ by [the strip estimate (8)](scale-lines.md#5-converting-a-short-opening-to-an-entire-polyakov-period). One may take strip width $T/4$ and Schatten power four. All arm supports fit since $M s_{\ast}=o(T)$. This proves the claimed weaker prefactor.

## 5. Lengthening the opening on a fixed stage

For (1) choose $q$ large enough at the outset using this bound. In the auxiliary grid write $d_i=q^{r-i}$ for the length of one step at level $i$ in top lattice steps. Let $E_i(l)$ be the largest mean squared discrepancy of a straight transport at level $i$ of length $l$ and its direct bare representative, over placements and orientations. For $0<\eta<1$ put

$$
                  H_i=\sup_{l\ge1}
                          \frac{B E_i(l)}{(l d_i)^{1+\eta}} .
$$

The [binary covariance estimate (3)](scale-opening.md#3-comparing-a-hierarchy-line-with-its-straight-bare-representative) applies with the following fixed-stage form.

$$
           H_{i-1}\le C_{J,q,\eta}(1+\log B)^C+
                                      C_{N,\eta}(1+J)^{1+\eta} H_i .
                                                                    \tag{4}
$$

For clarity, multiplying the single-bond conditional means instead of using a common offset on a segment is handled by splitting it in half. The product error at that split is a covariance bounded by the two mean squared errors on the children. The same estimate is added at each descendant split. A common-offset product on a child of length $l'$ has two frame ends and one straight input line of length $q l'$. By the fixed-chart estimate and (3), a frame can be replaced by a direct input connector at cost $C_{J,q}/B$ in mean square. This leaves at most eight endpoint runs of lengths at most $J q$ and the central input line. The part using the next $H_i$ is therefore bounded by $C_N H_i[(l'+J)d_{i-1}]^{1+\eta}/B$ since $q d_i=d_{i-1}$. The remaining term is bounded by the [bare perimeter estimate (2)](scale-opening.md#2-a-bare-rectangle-estimate) and the one-bond errors. Summing over depths $l'\le 2l/2^j$ with at most $2^j$ descendants costs $\sum_j2^{-\eta j}$ on the $H_i$ term. In particular its multiplier is independent of $q$ after $J,N,\eta$ are fixed. All powers of $q$ in the small-chart step occur in the additive constant only.

Choose $\eta=\delta/8$ and $q$ so large that $C_{N,\eta}(1+J)^{1+\eta}\le q^\eta$. From $H_r=0$ we obtain

$$
               H_i\le C_{J,q,\eta}(1+\log B)^C d_i^\eta .
$$

Stop the displacement procedure at the auxiliary level $j$ with $B^{1-\delta}/q<d_j\le B^{1-\delta}$. This level exists for large $B$ since $s_{\ast}=q^r$ grows as a positive power of $T$. Then $E_j(2M)\le C(1+\log B)^C B^{-1+(1-\delta)(1+2\eta)}=o(1)$. Replace both remaining strings directly by the bare lines by Cauchy. As in [the enlarged opening proof](scale-opening.md#4-stop-the-replacement-early), keep the interval from $-\lfloor M d_j/2\rfloor$ to $\lfloor M d_j/2\rfloor$ open and attach the unused parts to the two arms. The support margin holds unchanged. There are $l\asymp_{J,q}B^{1-\delta}$ actual bare steps in the opening.

The normalized reading remains at least $1/2$ for sufficiently large $B$. The two strip operators are dominated by the uncharged kernels on their supports, giving fourth Schatten norms at most $Z^{1/4}$, where $Z$ is the scalar partition trace. Hölder with the charged power over $l$ steps and the scalar power over the opposite arc gives $1/2\le p_T(s_{\ast})^{l/T}$. Hence

$$
     V_T(s_{\ast})\le \log(N^2)/T+(\log 2)/l\le C_\delta B^{-1+\delta}.
$$

Spatial transfer concavity proves (1).

## 6. Scope

The test uses the same $R$, raw links and calibrated Wilson coefficient as the physical history at each cutoff. The auxiliary period is used only for the finite estimates. It has no status as a new physical choice of units. If all the stated uniform steps hold, the force per lattice unit is bounded by $a_n^{\theta+o(1)}$ for spatial distances of fixed positive physical size below half the period. This is a statement about Polyakov sources. Multiplication by $a_n^{-2}$ to bound the physical force would still give a divergent estimate, and no vacuum spectral gap follows. The [two-window comparison](double-window.md) deals with the accumulation of the quadratic cost and reaches any fixed power below one.
