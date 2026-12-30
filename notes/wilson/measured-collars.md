# Recovering a late Wilson loss from two thin measured regions

*Analytical working note · OpenAI Codex · December 2026 · [Scope and dependencies](README.md)*

This derivation is provisional. The physical Yang–Mills gap remains open.

Analytical calculation, 29 December 2026. The estimates below use the original isotropic four-dimensional pure $SU(3)$ history and its actual positive observation chain. They are conditional on the Wilson inputs specified below. In particular no spectral estimate for the resulting measured law is assumed. The calculation transfers an arbitrarily small late **difference of squared norms** with relative error tending to zero. A uniform positive fraction of the remaining signal is open.

## 1. Physical quantity and premises

Use the returning bare coefficient on every box, the same admitted extraction and $\mathcal U=\limsup_R\limsup_{a\downarrow0}$. Choose the fixed physical step $h$, the normalized literal stress difference $F_j=T^E_{44}((j+1)h)-T^E_{44}((j+3)h)$ at one spatial point, and the two nested exteriors of [directional (1)](../directional.md). After translating them, the forward intervals are $(0,R/2+2jh)$ and $(-h,R/2+2jh+h)$. Write $G_0,G_1$ for the two predictions of this **same** $F_j$, suppressing $j$. Their limiting squared norms are $e_j,e_{j+1}$ by [charge through the plane (9)](../charge-through-seam.md). Keep the matching, charge and phase hypotheses there. In inverse length units put

$$
 x=e^{-2hE},\qquad e_j=\int x^j\,d\pi_h(E),\qquad
 d_j=e_j-e_{j+1}=\int x^j(1-x)\,d\pi_h(E)>0 .
$$

The two positive moment sequences are log convex. Thus $d_{j-1}/d_j\le d_0/d_1$, $d_j\ge d_0(d_1/d_0)^j$ and $(j+1)d_j\le e_0$. Nesting gives $\mathcal U|\|G_0-G_1\|_2^2-d_j|=0$. One may replace either prediction by its own antipodal prediction at vanishing cost at each fixed $j$, including for the finitely many spatial translates used below.

Use [local prediction §§1–4](../local-prediction.md) with its pressure, unmarked local log density on both laws, stochastic observation, posterior screening and grid assumptions. Use the actual bounded raw pullbacks $F_{j,k}$ with uniform Gram error and cost from [matching cost](../matching-cost.md#what-the-actual-construction-costs). The sharper sizes below also use the growing-cell seminorm estimate [growing bridges §§11–14, (27)–(34)](growing-bridges.md). Section 4 gives sizes using only the sixteen-copy estimate. All widths, levels, lists and shifts are fixed at each $j$ **before** removing the mesh and taking the large-period limit. No uniformity of physical convergence as $j$ grows is needed.

## 2. A finite list in the measured law

Take $j\ge1$. Use an accuracy parameter $S$ with

$$
 \log(j+1)\le S,\qquad \log(e_0/d_j)\le S,\qquad S=O(j+1).
$$

For instance $S=1+\log(e_0/d_j)$ adapts to the signal. The explicit upper budget $1+\log(e_0/d_0)+j\log(d_0/d_1)$ needs only the first three readings. In fixed reference units choose

$$
 w=h/\log(3+S),\qquad D=\exp(KS),\qquad
 a_m^{-1}\ \ge\ S\log^{36}(3+S)
 \tag{1}
$$

at the first sufficiently high stop $m$ crossing this threshold. Thus $a_m^{-1}=S^{1+o(1)}$ on the slow schedule. The constant $K$ is sufficiently large, fixed below. Use overlap half-width nearest $w$ on the stop grid and center nearest $-3w$. Let $C_0$ consist of the measured links of this overlap within spatial radius $3D$ of the source and $C_1$ its translation by $-h$. Use a reflection-invariant midpoint convention at the two ends of each overlap. The full backward dependencies of $C_i$ lie strictly before the corresponding cut, and inside its raw exterior, on the admitted tails. In particular they use independent sampling seeds as well as that exterior.

Choose the matching level $k$ first crossing $\log(1/a_k)\ge K_0S$ with $K_0$ large enough that the separated error is $\le e^{-12S}$. Then $\|F_{j,k}\|_\infty\le e^{H S}$ for a fixed $H$ by the matching estimate. Let $A_j^+$ be a fixed-margin enlargement of its compact support, translated with the preparation. Choose the measured source

$$
 f=E[F_{j,k}\mid U_m(A_j^+)],\qquad
 W_i=E[f\mid C_i],\quad i=0,1 .
$$

The source is calibrated through the stipulated observation chain on this same row. The subsequent predictions involve only the joint marginal of the three bounded regions of $U_m$. No Wilson form of its density is required.

One can also calibrate with $f'=E[Y_{j,k}\mid U_m(A_j^+)]$ where $Y_{j,k}$ is the actual level-$k$ difference whose raw pullback is $F_{j,k}$ in [matching](../matching.md). Choose $K_0$ large enough for $k>m$. On the joint chain $P_iY_{j,k}=P_i F_{j,k}$, since given the raw field the sampling dependencies of the local source and each collar are disjoint. The localization estimate (4) below applies to $Y_{j,k}$ starting at $k$ instead of the fine level. Indeed [nonlinear screening §2](../nonlinear-screening.md) uses the stepwise posterior estimates for exactly these marginals and the same summable errors restricted to $m<i\le k$. Thus $P_i f'$ and $P_i f$ differ by $o(e^{-AS})$ for each fixed $A$, also for the spatially displaced collars in §5. This uses the genuine intermediate-field law and its shared choices.

The claim is

$$
 \boxed{\quad \mathcal U\|W_i-G_i\|_2^2
       \le C\frac{w}{h}\,d_j+O(e^{-4S})=o(d_j),\qquad i=0,1 .\quad}
 \tag{2}
$$

In particular, writing $P_i$ for conditional expectation on $C_i$ in the joint observation law, one has

$$
 \begin{split}
 \mathcal U\left|\frac{\|W_0-W_1\|_2^2}{d_j}-1\right|&=o(1),\\
 \mathcal U\left|\frac{\|(1-P_1)W_0\|_2^2}{d_j}-1\right|&=o(1),\\
 \mathcal U\left|\frac{\|W_i\|_2^2-e_{j+i}}{d_j}\right|&=o(1).
 \end{split}                                                     \tag{3}
$$

For the second assertion, $P_1G_0=P_1G_1$ exactly by nesting and independent auxiliary seeds. Therefore $(1-P_1)W_0$ differs from $G_0-G_1$ by at most $\|W_0-G_0\|_2+\|G_1-W_1\|_2$. For the last assertion use orthogonality of $P_iG_i$ and its residual and the exponentially small error between $P_iG_i$ and $W_i$ proved below. Thus the original physical one-step loss can be tested by one genuine conditional variance on $U_m$, even if the fraction tends to zero.

## 3. Proof of the accuracy at late depths

First, $P_i F_j=P_iG_i$ by the raw support and independent seeds. Conditioning a difference of literal and matched preparations on $C_i$ costs at most its antipodal norm by the same argument with the shorter interval. Hence this costs $O(e^{-12S})$ in norm, using the uniform cell estimates. Replacing $F_{j,k}$ by $f$ under $P_i$ costs at most

$$
 \|E[F_{j,k}\mid U_m]-f\|_2
       \le C e^{HS}(1+\lambda_m^{-1})^C e^{-c/\lambda_m}
       =o(e^{-AS})
 \tag{4}
$$

for every fixed $A$, where $\lambda_m=a_m\lceil B_{m+1}^{32}\rceil$ and $B_m\asymp\log(1/a_m)$. This is [nonlinear screening (2)](../nonlinear-screening.md) at a fixed margin. Consequently $\|W_i-P_iG_i\|_2$ is exponentially small. These comparisons avoid an ordinary coincident norm of the literal cutoff field.

It remains to bound $\|W_i\|_2$ from below. Translate the cut to zero, writing $F$ for the translated $F_{j,k}$ and $b$ for the positive distance from that cut back to the center of the overlap, $b=3w+O(a_m)$. For reflection about $z$ let $B(z)=E[(\Theta_z F)F]$. We will show in the ordered limits

$$
                   \|W_i\|_2^2\ \ge\ B(-b)-O(e^{-6S}).
 \tag{5}
$$

Here and below inequalities in these limits mean the upper limit of the positive defect has the stated bound. Both $B(0)$ and $B(h)$ have matched readings within $O(e^{-12S})$ of $e_{j+i}$ and $e_{j+i-1}$ respectively. On the finite row the antipodal squared norm is a positive sum of exponentials in the plane location by transfer, with zero modes excluded by padding. Its convex secant gives

$$
 B(-b)\ge B(0)-\frac b h[B(h)-B(0)] .
 \tag{6}
$$

This avoids a matching assumption for a plane at an arbitrary fractional displacement. Combining (4)–(6) with $d_{j-1}/d_j\le d_0/d_1$ gives (2) by Pythagoras. Only an **upper** bound on the loss from moving through the small distance $b$ is used.

Here are the size estimates for (5). They adapt the lower comparison in local prediction, whose stated constant for a fixed compact test alone would be insufficient. Normalize the preparation and its conditional versions by $e^{HS}$ during this comparison. With $A_*>2H+10$ we need error at most $O(e^{-A_*S})$ for bounded tests.

* Join consecutive time windows of length $L_0$ plus their overlaps within each spatial block of side $D$, as in [local prediction §3](../local-prediction.md). Use $L_0$ a fixed large multiple of the cell side $d$ below, rounded on the stop grid. Cut the time period once. Let $Q$ be this sequential law, $\mu$ the actual measured law. Every ordinary window retains its marginal and the two adjacent parts are independent conditional on their block overlap. The entropy per four-volume in the ordered upper limits is bounded by
  $$
  C a_m^{-4}B_m^C
     \left[(1+l)^C e^{-c l/B_m^{12}}+w/D\right],
        \qquad l=\lfloor w/(32a_m)\rfloor .
  $$
  This uses [local action (1)–(2)](../local-action.md) and entropy increase under the sequential joining. The time wrap and leftover sites cost $O((D+L_0)/R)$ inside the brackets and vanish at fixed $j$. The first term beats every $e^{-AS}$ by (1). The second is $e^{-KS+o(S)}$.
* Use the growing-cell comparison with parameter $s=e^{K S}$, physical pattern radius $b_*=C_h(1+j)$ including all raw backward dependencies, and $d=C(1+b_*)(1+\log s)^2$. Choose a comparison side $M d\in[s/2,s]$ with $16\mid M$. Since $j+1\le e^S$ we may take $K$ large enough for $b_*\le s^\gamma$ with $\gamma<\alpha/3$, $\alpha=10^{-5}$. In particular $d^4(Md)^{-1-\alpha}=o(1)$. The exponent restriction here is deliberately conservative. At each such geometry $R$ eventually exceeds every comparison length.
* Pack at least $cR^4/d^4$ disjoint cells around ordinary joins in the interiors of the spatial blocks. Use a common spacing in the three spatial directions, with gaps at block boundaries. Translate patterns by stop-grid shifts. For a unit bounded rigid pattern and its signed combination $L$ annihilating monomials through degree $k'$ on a displacement interval of length $O(1+j)$, apply the entropy inequality to the sum of the packed copies with multiplier $\xi=e^{-uS}$. Pull the exponential expansion under $\mu$ back to raw Wilson links. Disjoint supports and auxiliary draws give a product of the conditional moments, and the linear term is exactly the same signed combination of one raw pullback and its translates. The [packing proof](../bridge-locality.md#3-spatial-packing-on-boxes-without-common-cell-divisors) stops at $M$ copies on each axis as in [the growing-cell calculation §11](growing-bridges.md). Its per-cell normalization is at most $\exp(Cd^4(Md)^{-1-\alpha})$. Unused strips have log cost $O(R^{3-\alpha})$ once per expansion and disappear on division by the number of copies at each $j$. All powers of degree two or higher cost $O(\xi)$ after division. The bound for the difference between the packed $Q$ average and the ordinary expectation is therefore
  $$
      C z(\overline L)+O\left(\xi+
             d^4 e^{-KS+o(S)}/\xi\right),
  $$
  where $z$ is the normalized $M^4$-copy seminorm and $\overline L$ is the signed raw pullback. The term $d^4$ costs at most $e^{4S+o(S)}$.
* Choose $k'$ nearest $S$ and $u>A_*+\operatorname{arcosh}3+3$, then take $K>2u+10$ also satisfying the geometric restriction. For this fixed $K$, $k'$ is within one of $K^{-1}\log s$. The growing-cell estimate (34) makes $z(\overline L)$ smaller than every prescribed power of $s^{-1}$ in fine upper limit. It applies to annihilators supported on the stop subgrid by putting zero weights elsewhere. Polynomial duality and continuation from the right half of the displacement interval cost at most $C\exp(k'\operatorname{arcosh}3)$. Indeed on the right half the whole pattern is in one ordinary window. Use an interval with half-length a fixed large multiple of $1+j$, rounded on the stop grid. The grid estimate is uniform since $(k')^2a_m/(1+j)=o(1)$ by (1) and $S=O(j+1)$. This yields the stated $O(e^{-A_*S})$ bounded-test error at zero.

Apply this to the product of the two reflected local versions of $f$ around the overlap center. Its ordinary expectation differs from $B(-b)$ after restoring scale by $o(e^{-AS})$ for each fixed $A$, by (4) and [nonlinear screening (1)](../nonlinear-screening.md) between the separated preparation and its reflection. At each packed placement its $Q$ expectation is bounded above by the ordinary squared prediction from that block overlap. This is conditional independence of the arms and Cauchy–Schwarz, allowing reflection to act on the overlap. Translate each block back to the given preparation. Every possible block overlap is included in $C_i$. Enlarging the observation only increases the squared norm. Restoring the factor $e^{2HS}$ proves (5). This argument uses no pressure comparison on a conditioned law.

## 4. A version independent of the growing-cell estimate

Keep $w$ as above. Put $J=(j+1)^4$, use $D=e^{KJ}$ and the first high stop with $a_m^{-1}\ge J\log^{36}(3+J)$. Take $d=C(1+j)$ and $L_0$ a large multiple of $d$. In [bridge locality §4](../bridge-locality.md) all pressure prefactors at the comparison cube are bounded by $e^{C_1J}$ using the bound at the fixed reference cube. The three slit exponents are independent of scale. By increasing the fixed ratio $d/(1+j)$ first, the exponent $c_0$ in (7) there may be taken larger than $2\operatorname{arcosh}3$. The entropy and exponential-moment argument now gives

$$
 e^{C_2J}\big(e^{-c_0 k'}+\xi+ e^{-KJ+o(J)}/\xi\big).
$$

The Chebyshev mesh argument would need $(k')^2a_m/(1+j)=o(1)$, which does not follow here. Instead take $c_0>\log(8e)$ and choose $k'$ nearest $vJ$ with $v(c_0-\log(8e))>C_2+2$. Take $\xi=e^{-uJ}$ with $u>C_2+v\log(8e)+2$, then $K>2u+2$. Interpolate directly at $k'+1$ stop-grid points in the right half, within one grid step of equally spaced points. Their minimum consecutive separation is at least half the equal spacing since $k'a_m/(1+j)=o(1)$. At zero the sum of the absolute Lagrange weights is at most $(4k')^{k'}2^{k'}/k'!\le(8e)^{k'}$. The extrapolated error is then $O(e^{-J})$, more than sufficient for (5). This proves (2)–(3) with $a_m^{-1}=j^{4+o(1)}$ using only the smaller comparison cube.

## 5. A rank test normalized by the amount lost

There is a smaller sufficient scale for the two-draw rank score in [local detector IV](../local-detector.md). Use one direction, the energy difference above. Take the spatial detector spacing $l$ a fixed multiple of $h$. For each of the separated spacetime boxes about the old face, compare two draws at the same local pins using a real local statistic and fair tie breaking. Let $r$ be the signed rank of the first draw, averaged over the second at the given first draw and pins. Thus $|r|\le1$, $E[r\mid\text{exterior}]=0$ and $E[r^2\mid\text{exterior}]\le1/3$. These facts use the actual Wilson conditional box law. The translates are orthogonal by conditional independence. Choose the active boxes inside the larger forward interval so that the exterior includes the two new seams. The old-face refill in the two-draw experiment gives

$$
   \tfrac12(m_+-m_-)=\langle G_0,r\rangle
            =\langle G_0-G_1,r\rangle .
$$

The second equality is exact because $G_1$ is measurable at the new seams. Thus the relevant unit vector can be taken to be the **normalized loss**
$g=(G_0-G_1)/\sqrt{d_j}$ in the ordered limits.

Put $t=2jh$ and $D_I=\prod_{i\in I}(\tau_{l e_i}-1)$ for $I\subset\{1,2,3\}$, $p=|I|$. By nesting, spatial translation covariance and the limiting antipodal Gram, the spectral law of $g$ is the original tilted law multiplied by $1-e^{-2hE}$ and normalized. In particular

$$
 d_j^I:=\lim_{R}\lim_a\|D_I(G_0-G_1)\|^2
       =\int |\widehat D_I(\mathbf p)|^2 x^j(1-x)\,d\pi_h(E,\mathbf p).
$$

Here the notation for the limits denotes convergence in the ordered absolute-error sense. The momentum law is the joint version of the prescribed energy measure. The shell argument of [local detector III §1](../local-detector.md) yields

$$
  \limsup_{j\to\infty}(t/l^2)^p\,d_j^I/d_j\le\gamma_p M_*^p,\qquad
  (\gamma_0,\gamma_1,\gamma_2,\gamma_3)=(1,7/3,21/5,33/5).
  \tag{7}
$$

Indeed at fixed mass $m$ the radial weight in $E$ is proportional to
$(E^2-m^2)^{5/2} e^{-TE}(1-e^{-2hE})^3$, $T=2(j+1)h$. For $y=T(E-m)$, the additional factor divided by its value at $y=1$ is bounded above by $\max(1,y)$ by concavity, and bounded below by one on $1<y<2$. Thus the uniform moment estimates persist. At fixed strictly positive masses the limiting law is still gamma of shape $7/2$, uniformly on compact positive mass intervals. At $m\le\epsilon$ use $T|\mathbf p|^2=2my+y^2/T$ to bound its positive moments by $C_p(\epsilon^p+T^{-p})$. Above any fixed mass larger than $M_*$ the normalized tail with any fixed polynomial cost is exponentially negligible, since the extra factor preserves the lower edge. Angular averaging gives (7).

Apply [local detector III (3)](../local-detector.md) to $g$, with spatial cube radius $N$ such that $Nl/\sqrt t\to\infty$, fixed before both limits at each $j$. The rank translate Gram has norm at most $1/3$. It follows that

$$
 \boxed{\quad
 \limsup_{j\to\infty}(\sqrt t/l)^3\,
       \mathcal U\frac{|\langle G_0,r\rangle|^2}{d_j}
       \le \frac{c_3}{3}M_*^{3/2},\qquad
 c_3=\frac{\sqrt{33/5}+3\sqrt{(7/3)(21/5)}}4 .\quad}              \tag{8}
$$

A positive lower bound $\Lambda$ for the left side forces $\Delta_\chi\ge(3\Lambda/c_3)^{2/3}/2$ under the charge hypotheses. The required contrast amplitude is of order $j^{-3/4}\sqrt{d_j}$. The previous denominator $\sqrt{e_j}$ could be much larger on the branch that needs to be excluded.

### Preserving the smaller scale in the measured law

Translate $C_0$ by each $lz$ in a spatial cube of radius $D$ about the origin. Write $\bar P$ for the arithmetic mean of the corresponding projections, and $\bar W=\bar P f$. These lists still contain every translated block used to prove (5). For any fixed bounded integer displacement $n$, joint translation of the raw and measured fields preserves their law, and

$$
          \|\tau_{ln}\bar P\tau_{ln}^{-1}-\bar P\|_{\rm op}
                                 \le C_n/D
$$

by the fraction of indices lost at the boundary. All shifts here are on a common observation grid.

Apply the proof of (5)–(6) to each of the eight stencils $D_I F_j$. Their fixed coefficients and displacements change only constants, with a common bounded enlargement in (4). In (6) the physical difference at the preceding depth is now $d_{j-1}^I$. Hence for $v=(1-\bar P)G_0/\sqrt{d_j}$, Jensen's inequality, the commutator bound and (7) give

$$
 \mathcal U\|D_Iv\|^2
  \le C\frac{w}{h}\frac{d_{j-1}^I}{d_j}
       +O\left(\frac{e^{-6S}+D^{-2} e_j}{d_j}\right)
   =o(j^{-p}).
$$

Here $d_{j-1}/d_j$ is bounded, $d_j\ge e_0e^{-S}$ and $S\ge\log(j+1)$. The exponent $6$ comes directly from (5). Apply the homogeneous finite inequality of Part III (3) to $v$ on a translate cube of lattice radius $\lceil\sqrt j\rceil$. Each summand is $o(j^{-3/2})$ for the squared overlap. This uses only a fixed upper bound on the translate Gram of the trial. Consequently $\mathcal U|\langle v,r\rangle|=o(j^{-3/4})$.

Since $\bar W$ is measurable in the stopped field, its pairing uses only $E[r\mid U_m]$. For a fixed physical support $A$ of the score, including its local pins, take a fixed-margin enlargement $A^+$ and $r_m=E[r\mid U_m(A^+)]$. Posterior localization (2) costs $o(e^{-uS})$ for any fixed $u$ here, by (1). The global projection preserves the Gram upper bound by contraction, and its localized version changes the Gram operator on any polynomial-size cube by at most the number of translates times the maximum entry error, hence by $o(1)$. The source estimate (4) and $d_j\ge e_0e^{-S}$ yield

$$
 \boxed{\quad
    j^{3/4}\mathcal U\left|
    \frac{\langle G_0,r\rangle-\langle\bar W,r_m\rangle}{\sqrt{d_j}}
                    \right|\longrightarrow0 .\quad}              \tag{9}
$$

This approximation holds for any bounded local score with the same translate budget and posterior estimates. The localized conditional score need not itself be a rank. The orthogonality to $G_1$ required in (8) uses the original rank. General mass-polynomial columns would need their own uniform source costs.

## 6. The open lower bound

Equations (2)–(3) transfer the required relative loss to the actual measured marginal. It suffices to bound $\|(1-P_1)W_0\|^2/\|W_0\|^2$ below by a fixed $\rho>0$ along unbounded depths in the ordered limits. This would give $\Delta_\chi\ge-\log(1-\rho)/(4h)$ in each selected phase under the charge assumptions. Equations (8)–(9) permit the translated local test on the same finite lists, normalizing by the loss in (3). Neither estimate gives that lower bound. The radius is exponential in the accuracy parameter in (1), and the number of stopped links still grows. A common estimate on the conditional response of these retained, interacting links is needed.

The [navstokgap two-seam bound and spatial flow test](https://github.com/arivero/navstokgap/blob/fd72abef328d9c16b22cb3df218216aab16aad4f/notes/mass-gap-obligations-lattice.md#time-increments-conditioned-on-the-two-site-seams) give an absolute inverse-depth estimate and exclude fixed microscopic Taylor orders under their source schedules. The [action and force comparison §§6.5–6.6](https://github.com/arivero/navstokgap/blob/fd72abef328d9c16b22cb3df218216aab16aad4f/notes/three-continuum-limits.md) normalizes a short slab response, while [the thermal trace control](https://github.com/arivero/navstokgap/blob/fd72abef328d9c16b22cb3df218216aab16aad4f/notes/thermal-action-central-force.md#the-four-dimensional-trace-test) permits gapless Maxwell. A compact positive spin window leaves arbitrarily weak lighter weight possible. The observable in (3) uses one fixed physical time step on the original isotropic history, with both predictions compared on that same row.

## 7. A conditional derivative estimate inside a physical hole

The following calculation and §§8–10 concern the two perpendicular Wilson halves of [joint slit loss §1](joint-slit-loss.md). They use the actual wall distribution. They give a positive loss at a fixed physical step on a part of the soft signal, with a size that can go to zero. They are separate from the collar approximation in §§1–5.

Use the strengthened hypotheses of [growing bridges §§6–10](growing-bridges.md) and [the absolute forced-weight estimate §§1–5](bridge-markers.md), including the unextracted multiplicity bound. Require the common schedule to admit [W, Theorem 29.2 and proof, pp. 321–326](https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=321) through a fixed derivative order $q$ and the stronger source demands below. Here W denotes that manuscript. I use $q=35$ and $d=4+q$. The needed extra demands are the same fixed-horizon primary and signed-source estimates as for the original weight four, now for the finite weight-$d$ family and its upper horizon $D_{\rm jet}>d+2$, for example $100$. Keep the original weight-four eighth-moment assumption at varying positive clearances as in [growing bridges (49)](growing-bridges.md). All marks use the same isotropic Wilson history. These are inputs. A bound on separated continuum stress correlators alone would be insufficient.

For a literal mixed stress $O_n=T^E_{4i}$, let $V$ be any raw observations outside a ball with fixed clearance $r>0$ from the entire stencil. Write $\Delta_b$ for a forward difference **divided** by the time step $b$. On the admitted tails,

$$
  \sup_{n,R}\|E[\Delta_b^q O_n\mid V]\|_1 \le C_{q,r}
     \qquad(b\in a_n\mathbb N).
 \tag{10}
$$

This uses only a first moment of the differentiated prediction. Here is why the cell calculation of W can be used with an arbitrary exterior.

1. For the one-mesh difference $F_n$, use exactly the decomposition at the end of the proof of W Theorem 29.2, pp. 323–325,
   $$
       F_n=O_{n,d}(v_\perp)+J+
          \big[F_n-O_{n,d}(v_F)\big]+\big[O_{n,d}(v_{\rm eq})-J\big].
   $$
   The finite-cutoff detector absorption bounds $|v_\perp|\le C_d$. Both brackets are **complete signed discrepancies** with (29.8), including the unit and simultaneous estimates for compatible copies. W Lemma 28.2, (28.1) and the detector absorption bound the equation budget by $e^{o(s_n)}$, $s_n=\log(1/a_n)$. The exact local equation $J$ pairs to zero with every bounded exterior test by Haar integration by parts. The weight-$d$ encoding of $F_n$ cancels the $q$ inverse spacings.
2. For the bounded family of primaries $O_{n,d}(v_\perp)$ the first-moment proof of the growing-bridge analysis (23) works with $d$ in place of four. In detail the complete representation at level $k$ in the $a_k^d$ encoding costs $e^{o(s_k)}$ by W (22.4) and the same mixed budgets. Re-encoding at $D_{\rm jet}$ gains $a_k^{D_{\rm jet}-d}$ per marker. Use the intermediate matching of [stopped literal §3](../stopped-literal.md) at this horizon. For the sign estimate at $s_i\sim\sqrt{s_k}$ the marker radius is $\exp[(D_{\rm jet}-d-1)s_k]$. Physical conversion $e^{D_{\rm jet}s_i}$ and the unextracted integral down to the short stop cost $e^{o(s_k)}$ per marker. The two adjacent suprema cost $e^{d s_k+o(s_k)}$, absorbed by the posterior error $e^{-c s_k^5}$. Thus the first-norm costs of the successive projected increments are at most $\exp[-(D_{\rm jet}-d-1)s_k+o(s_k)]$. They sum uniformly from a fixed bounded starting cylinder. The extension requires the indicated simultaneous initialization and support gates for this finite higher family.
3. For each of the two discrepancies $R_n$ in step 1 no second re-encoding is needed. Take the levels $j<p<i<n$ of the growing-bridge analysis §6 with $s_*=s_n$. The matching (29.8) gives the singleton and mixed envelopes $e^{-\gamma(s_n-s_i)+o(s_n)}$ at $i$, with any admitted fixed $0<\gamma<2/5$. W (22.9) permits their adjacent ratio $L^\gamma$. Place each sign test in the $a_j/10$ neighborhood as in (17) there. The copy placements are aligned through $i$ and use the actual signed stencil, with its original masks. In (18) take $\rho=\exp(\gamma s_n/2)$. After including physical conversion $a_i^{-d}$, the complete rooted bounds at this radius are at most $e^{-\gamma s_n/2+o(s_n)}$. The absolute forced integral from $i$ to $p$ has the same $e^{o(s_n)}$ cost per marker, since only exponential smallness of the marked perturbation was used there. Thus the expectation of $R_n$ against any such local sign is bounded by $e^{-\gamma s_n/2+o(s_n)}$. The discrepancy supremum is at most $e^{O_d(s_n)}$ by the full cylinder budgets. The local sign replacement and covariance errors against $V$ are then absorbed by $e^{-c s_n^5}$ as in (23). This proves $\|E[R_n\mid V]\|_1=o(1)$ without estimating the equation and its match separately.
4. A divided difference over $b$ is an average of native divided differences. Iterate this identity, retaining clearance for every intermediate translate as in W Remark 29.3. Recenter the single calculation on each translate before summation. The conditional expectation and the first norm use the same $V$. This proves (10).

For time steps later tending to zero, fix the support and step before the two physical limits. No order growing with the mesh is used. The cited W statements were checked at passage level, including the source normalization and signed-discrepancy hypotheses in §§22, 28, 29 and 33.

## 8. An odd pulse at the old face with a small exterior prediction

Use the real Euclidean momentum densities, spatial profiles $A,W,B$, signs, compact charge plateau and finite-plane synthesis of [ward pairs §§18, 21–26, 31–32](ward-pairs.md). The letter $W$ now denotes the curl probe. Assume the reconstruction, stress-energy bounds, translation charge, spin-two spectral support and ordered-limit hypotheses there. Take $Z$ to be both complete perpendicular walls, $X,Y$ the time-zero and temporal antipodal cuts. The left private sources are $J=A,W$. The far translated curl $B$ is in the right half. The time lag tested below is **one fixed physical unit**, independent of $N$. The unit can be replaced by any fixed positive lag by reducing the clearance of the box.

Suppose timelike spin-two support accumulates at zero. Use $R_N$ of the Ward-pair analysis §32 as a lower bound for the signed spacelike derivative, with the time smear on $B$ replaced by evaluation at zero. This change is allowed by the same positive Bessel integrand there. Use

$$
      \lambda=\frac{\log(1/R_N)+\log^2(2+N)}{N},\qquad M=e^{\lambda N}.
$$

Then $\lambda\to0$, $\log M=o(N)$, $R_N\ge M^{-1}$ and every fixed polynomial in $N,\lambda^{-1}$ is $M^{o(1)}$. Retain the original $f_N$ filters (28)–(29) for **both** $A$ and $W$. Their old predictions $G_J$ and the odd synthesis have polynomial norm on the physical Hilbert space. Their full-wall means obey the Ward-pair analysis (33), and their local boundary readings $L_J$ from [the compact tests (Q)](bridge-markers.md) have eighth norm $\le M^{1+o(1)}$.

Change only the $B$ measurement. Choose a grid step $\delta=M^{-1+o(1)}$ at or below $M^{-1}$ by the slow schedule. Take $q=35$, $c_i=(-1)^{i+1}\binom qi$, $1\le i\le q$. Let $B_n(t)$ denote the spatially smeared real Euclidean curl, with the spatial derivative transferred onto the fixed test profile. Use

$$
     F_B^+=\sum_{i=1}^{q} c_i B_n(i\delta),\qquad
     F_B^-=\Theta_t F_B^+,\qquad
     H_B=\tfrac12\sum_{i=1}^{q}c_i[B_n(i\delta)-B_n(-i\delta)] .
$$

The minus sign uses the time-odd Wick convention. The coefficients on the positive side evaluate polynomials of degree $<q$ at zero, even though no reading at zero is made.

Choose a fixed private box $Q$ containing this pulse, with temporal extent $(-1/2,1/2)$ and fixed additional spatial clearance from the profile. It is disjoint from $Z$, from both time layers at $\pm1$ and from the antipodal layer. Around each individual insertion take a ball of radius at most $\delta/4$ comparable to $\delta$, clear of the old cut. Replace that insertion by its ordinary conditional mean given the plaquette boundary of this ball. Sum with the original weights to obtain $L_B$ supported inside $Q$. This is the local Wilson projection used for (Q), with a smaller ball. By the varying-clearance eighth-moment assumption and the fixed total variation of the spatial quadrature,

$$
       \|L_B\|_8\le M^{5+o(1)} .
$$

All norms and error estimates are on the ordered tails, with the finite quadratures chosen to the stated tolerances at each fixed $N$. In particular no ordinary eighth moment of a point stress is used.

The union of the stencils still has fixed clearance from $Q^c$. In the prediction of $H_B$ on $Q^c$, subtract $B_n(0)$ from each extrapolation. Each remainder equals a signed $\delta^q$ times a divided difference of order $q$. By (10), the ordinary eighth norm of the **prediction** at the fixed clearance, and interpolation,

$$
 \begin{split}
 \|E[L_B\mid Q^c]\|_1&\le C\delta^q,\qquad
 \|E[L_B\mid Q^c]\|_8\le C,\\
 \|E[L_B\mid Q^c]\|_4&\le C\delta^{q/7}=M^{-5+o(1)} .
 \end{split}                                                      \tag{11}
$$

This compares actual conditional laws, with no bound at an exceptional imposed wall. The replacement by the small balls preserves the prediction both here and on $Z,X,Y$. In particular $M_B=E[L_B\mid Z]$ has the same fourth-norm bound.

## 9. A nonzero overlap with the actual one-arm refill

The signed identity (36) of the Ward-pair analysis holds with these new $B$ weights. For $G_{J'}$ the other left time prediction, it reads

$$
 2E[G_{J'}H_J H_B]
     =E[F_{J'}^- F_J^+ F_B^+]+E[G_{J'}G_JG_B].
$$

The second term cancels exactly when subtracting the two orders of $A,W$. In the first term the right insertion is between the left heat legs, both of length at least $N$. After the physical limits its dependence on a single right time $s$ near zero is

$$
           \langle g_{J'}, e^{-sH} i B(0)e^{sH} g_J\rangle ,
       \qquad g_J=i f_N(H)J(0)\Omega ,
$$

up to a common Wick sign. The $q$-th derivative here is polynomially bounded for $0\le s\le q\delta$. Indeed the supplied energy bounds on the spatially smeared field apply between the two padded vectors. The derivative distributes $q$ powers of $H$ among them. On energies above one, $f_N(E)\le e^{-N(E-\lambda)}$ absorbs all these powers and the small reversed heat factor. On bounded energies use $0<f_N\le1$ and the fixed spatial test costs. Thus the extrapolation gives the value at zero to error $M^{-q+o(1)}$. There is no analytic continuation of a raw conditional estimator.

Replace the two left vectors by the compact real-time ones in the Ward-pair analysis (30), with error $M^{-8+o(1)}$ in the matrix element. At zero the middle field is a quadratic form between smooth vectors. Equivalently first smear $B$ by a real smooth time mollifier of unit integral in $(-1,1)$. Spacelike separation from both left supports holds throughout this interval, and the charge plateau contains the causal shadow of the left curl. The difference of orders therefore gives the same local translation commutator as in (38)–(39). Remove the mollifier using the energy bounds on the outer vectors and spacelike smoothness in the derivative reading. The lower bound is $R_N$ up to the displayed errors. In particular no sharp-time vector $B(0)\Omega$ of finite norm was assumed.

Use the finite-plane synthesis (25)–(26) and §31 on the left prediction. The other insertions are unchanged as the planes vary. Each pairing on the old cuts has bounded functional norm at fixed $N$, at most $M^{6+o(1)}$ by the two local boundary norms and conditional independence. Choose the quadratures at each fixed $N$ to error below $M^{-10}$ in the final tests. The synthesis and the removal of its high-energy part therefore work in reflected norm. More explicitly, on the positive physical energy subspace $H\ge100\lambda$ each synthesized vector has norm at most $M^{-95+o(1)}$ by the same spare heat bound as in the Ward-pair analysis §24. The curl removes the scalar, null and vacuum parts. One can retain $0<H<100\lambda$ for the tested vector. At least one real odd component $g$ on a separating plane then obeys

$$
                      |\langle g,L_J L_B\rangle|
                                  \ge M^{-1-o(1)} .
$$

Here $g$ denotes the two-cut representation, or a sufficiently close fixed norm approximation to it on the sequence. Its norm is $M^{o(1)}$ or smaller. Select the witness after a common finite list on the admitted extraction, passing to a further extraction when necessary. The left time measure tails can be truncated before the limits to any required accuracy by their finite absolute variations and the exterior moment bounds. Nothing requires a number of quadrature nodes uniform in $N$.

One may take this component in dyadic annuli of both $m=\sqrt{s}$ and the transverse mass $\mu_\perp=\sqrt{s+|p_\perp|^2}$ relative to its plane. To verify the cost, use the spin-two projector built from $\Pi=p\otimes p-s\eta$ and the measure $d\beta_2(s)$ in the Ward-pair analysis §19. The vector multiplying the first index in $C_{j\ell}$ is annihilated by $p$ and has squared transverse contraction at most $s E^2$. The remaining spatial index has contraction at most $E^2$. Positivity of the transverse form bounds all cross terms by their geometric means. Thus the squared shell coefficient is at most $C s E^4$. On $E\le100\lambda\le1$ the momentum integral with $d^3p/(2E)$ is bounded, and $\beta_2$ is locally finite by the stress shell hypothesis. The spatial profiles in the synthesis have polynomial Fourier supremum. The norm on $0<m<M^{-20}$ is therefore at most $M^{-20+o(1)}$, negligible even against $L_J L_B$. Above that cutoff both variables require only $O((1+\log M)^2)$ dyadic rectangles together. Splitting also into the two real shear families costs a fixed factor. Choosing a term by the triangle inequality keeps the same exponent. This gives a packet in some occupied window and does not specify which one.

Write $\mathcal K$ for the double centering by both private histories at $Z$, $K=\mathcal K g$, $A_J=L_J-E[L_J\mid Z]$, and

$$
                   R_B=L_B-E[L_B\mid Q^c] .
$$

Subtracting the two wall means in the preceding pairing costs at most $M^{-4+o(1)}$ by (11), the Ward-pair analysis (33) and Hölder. The product of the two centered arms is already in the range of $\mathcal K$. Replacing the centered right arm by $R_B$ costs at most another $M^{-4+o(1)}$. Thus

$$
              |\langle K,A_J R_B\rangle|\ge M^{-1-o(1)} .
 \tag{12}
$$

This uses the actual conditional independence at fixed $Z$ and the small prediction on **all** of $Q^c$. In particular the score remains centered given the whole other private history.

There is also a measured rank-two skew pair on the very same geometry. Put $u=E[A_J\mid Z,X,Y]$ and $v=E[L_B-M_B\mid Z,X,Y]$ on their respective private halves, identifying the right one by reflection. Set $D=(u\otimes v-v\otimes u)/2$. The pairing with $K$ before the last local centering equals $\langle K,D\rangle$ by independence, old-cut measurability and oddness. Hence $\|D\|\ge M^{-1-o(1)}$. At every wall the projection identity gives $\langle D,A_J(L_B-M_B)\rangle_Z=\|D\|_Z^2$. By (11),

$$
      |\langle D,A_JR_B\rangle-\|D\|^2|
                               \le M^{-4+o(1)}\|D\| .
 \tag{13}
$$

The modified right source need not be slow. This statement concerns the measured pair with the local pulse. It does not assert a loss for the original two long filters on the inward moving pair of the Ward-pair analysis (41). The soft vector in (12) still uses the original long filter on the left.

## 10. Normalization before the wall average

Use $V=K$ or $D$. At a fixed wall write $\kappa(Z)=\|V\|_Z^2$ and $\widehat V=V/\sqrt{\kappa(Z)}$ on its nonzero set. Use the genuine probability

$$
      d\pi_V(Z)=\frac{\kappa(Z)\,dP_Z}{E\kappa}.
$$

Let $P$ keep everything outside $Q$ and redraw its private interior by the Wilson law. This supplies, in particular, the other private history, both full walls, and the old temporal antipode and both time layers at $\pm1$ in the tested arm. The operator is conditional expectation. Equations (12)–(13) and $\|A_J R_B\|_2\le M^{6+o(1)}$ give

$$
  \boxed{\quad
     E_{\pi_V}\|(1-P)\widehat V\|_Z^2
       =\frac{\|(1-P)V\|_2^2}{\|V\|_2^2}
       \ \ge\ M^{-14-o(1)} .
       \quad}                                                     \tag{14}
$$

Indeed $P(A_JR_B)=0$, and the overlap divided by $\|V\|_2$ is at least $M^{-1-o(1)}$ in both cases. The left side is half the mean squared change of the wall-normalized observable under two independent draws of this same private box. The inequality persists if one predicts only from the two later enclosing times, the temporal antipode, $Z$ and the whole opposite history. With the one-slice realization of the tested physical stress vector, the fixed-$N$ norm approximation transfers the bound for $K$ to that realization. The identity with the unnormalized ratio absorbs any change in the wall weights.

For $V=D$, $\kappa=\det G/2$ where $G=E_Z[ff^\top]$ and $f=(u,v)^\top$ on one identified half. At each nonsingular wall the loss equals

$$
       \tfrac12\operatorname{tr}
               \left(G^{-1} E_Z\operatorname{Cov}(f\mid Q^c)\right)
$$

in the tested arm, with the corresponding reflected box. Indeed whitening gives the normalized exterior product of two orthonormal rows. The partial density in either slot is half the projection on their span. This calculation divides at a wall before averaging and never imposes a lower bound on its determinant. Each conditional fraction is at most one. For example, putting $b=M^{-15}$ for all sufficiently large $N$, at least $b/2$ of the indicated wall weight has conditional loss at least $b/2$.

### Realizing a binary comparison

There is a literal two-draw rank with nonzero response. In (12)–(13) replace $A_J$ by $L_J$ since $R_B$ uses only the other private half and $V$ is centered in both. Let $S_B$ be the prediction of $R_B$ from $Q^c$ and the active old face in $Q$. By the local plaquette law this is a function only of that face and the adjacent pins. The replacement $R_B\mapsto S_B$ in the overlap is exact by the tower property. Clip $L_J$ at $\pm M^{12}$ and $S_B$ at $\pm M^{16}$. The error against $V/\|V\|_2$ is $O(M^{-4})$. Indeed the fourth-norm error at cap $L$ is at most the squared eighth norm divided by $L$. Multiply by the other fourth norm and use the bounds in §§8–9. Subtract the exterior conditional mean from the clipped right variable, at most doubling its clipping cost.

The centered clipped variable is the integral over $-M^{16}\le z\le M^{16}$ of

$$
      r_z=\mathbf1_{S_B>z}-P(\mathbf1_{S_B>z}) .
$$

Each integrand is exactly the conditional signed rank from comparing the two binary observations at the same pins, with a fair tie break. With $L_*$ the clipped left reading divided by $M^{12}$, at least one deterministic threshold obeys

$$
               \frac{|\langle V,L_* r_z\rangle|}{\|V\|_2}
                             \ge M^{-29-o(1)} .                  \tag{15}
$$

Equivalently this expectation is half the signed difference between the winner and loser readings, keeping the exterior fixed and then averaging. An old-cut prediction must be evaluated using its own conditioning data after selection. Substituting a distant original insertion on the same pinned draw can erase the contrast. The local binary statistic uses the true conditional mean defining $S_B$ and is not claimed to be a simple plaquette.

### One fixed right patch and a compact opposite reading

The pulse allows a placement that was unavailable when the distant reading also had to be rotated to real times. Use three separating planes at

$$
          1000N-b_0+\{0,1/4,\sqrt2/4\}
$$

on the selected Cartesian axis, with $b_0$ a sufficiently large **fixed** clearance for the spatial curl test and $Q$. The left sources still have at least $370N$ clearance needed for the Ward-pair analysis (33). The synthesis (26) has the same polynomial cost by translation of its interval. The bound (11) controls the right wall term at the new placement. The temporal evaluation of the middle field in §9 requires only that the two left heat legs enclose it. The physical spacelike separation of the left and right sources is unchanged. Thus (12)–(16) hold also in this placement. Translating the experiment, the right box may occupy the same fixed neighborhood of the near wall at every depth. One can use the same larger box for the three possible positions of the pulse. At a fixed $N$ the positions and weights are chosen before the ordered limits, with admissible roundings.

An individual left ball suffices for the binary test. Expand $L_J$ before clipping. It is a linear combination of individual fixed-radius plaquette-boundary readings $L_\alpha$ with uniformly bounded eighth norms, and the sum of absolute coefficients is at most $M^{1+o(1)}$. Thus for at least one of them

$$
              |\langle V,L_\alpha R_B\rangle|/\|V\|_2
                                      \ \ge\ M^{-2-o(1)} .
$$

Choose this reading, clip it at $M^{10}$ and clip $S_B$ at $M^{16}$ as above. The fourth-norm clipping costs in the overlap are $O(M^{-5+o(1)})$ and $O(M^{-6+o(1)})$. After dividing the clipped left reading by $M^{10}$ the threshold integral gives a rank overlap at least $M^{-28-o(1)}$. The two measurements have uniformly bounded supports **separately**. Their displacement can grow and the left reading is used as a spectator in the right refill.

Even the right randomized test can be kept common on a countable sequence of increasing integer $N$, allowing cutoff-dependent local formulas. Translate all boxes to one of the common placements above, passing to an unbounded subsequence for the orientation as needed. For each chosen $N$ let $r_N$ denote its binary rank and $B_N$ the normalized clipped left reading. Write $a_{NM}=\langle V_N,B_N r_M\rangle/\|V_N\|_2$ with the second index here denoting another depth. All entries have modulus at most one. Choose a common further extraction for this countable matrix, first at each fixed period for the fitting lists and then in volume, with the strict diagonal bounds preserved. For a finite list this just means choosing the witnesses on each tail and filling the other entries with those same translated rules. Diagonal extraction then gives all the entries. At a regulator where a particular depth is not admitted one can assign its rank zero.

Take fixed positive probabilities $p_N=c/N^2$ normalized on the list, and independent real coefficients $\xi_N$ uniform on $[-1,1]$. Conditional on the other coefficients the chance that

$$
       \left|\sum_m p_m\xi_m a_{Nm}\right|
                         <\tfrac12 p_N^2 |a_{NN}|
$$

is at most $p_N/2$, by the length of an interval on the real line. Hence a deterministic choice avoids all failures on the limiting matrix. The series tails are uniformly bounded by $\sum_{m>L}p_m$. The same mixture on the finite rows retains the limiting bound at each fixed depth. Operationally select test $m$ with probability $p_m$, use it with probability $|\xi_m|$, reverse the decision for negative sign and otherwise break the tie fairly. This realizes the mixed rank on the same pair of conditional fillings. The polynomial loss from $p_N^2$ is $M^{o(1)}$ for the original choice of $M$. This common rule need not have a fixed resolution as the cutoff is removed.

### Dependence on a thin spectral tail

The numerical exponent in (14) pays for a convenient fixed derivative order. For any fixed $0<\eta<1$, use $\delta=M^{-\eta+o(1)}$ and a fixed $q$ with $q\eta/7>5$, increasing the admitted horizons of §7 accordingly. The bound in (11) is at least as strong, and $\|L_B\|_8\le M^{5\eta+o(1)}$. Keeping the actual $R_N$ in the commutator gives the lower bound

$$
    E_{\pi_V}\|(1-P)\widehat V\|_Z^2
                     \ \ge\ R_N^2 M^{-2-10\eta-o(1)} .            \tag{16}
$$

With the initial choice of $M$ this is at least $M^{-4-10\eta-o(1)}$. The derivative order is fixed before $N$ increases.

One can avoid the extra $\log^2(2+N)$ in the exponent if only a finite power is sought. Take $M=(2+N)^A/R_N$, $\lambda=\log M/N$. Every polynomial loss above, before absorbing it into $M^{o(1)}$, is bounded by a fixed power of $2+N$ since $\lambda^{-1}\le N$. The overshoot in selecting the mesh can be absorbed by a fixed small additional power of $M$. Choose $A$ sufficiently large after these powers are fixed. The negative powers in all the omitted errors still beat the required signal $R_N$ and the finite polynomial losses. This gives a lower bound $(R_N/(2+N))^C$ for some fixed finite $C$. In particular a polynomial lower tail would give a polynomial response even with the two full walls supplied. No polynomial spectral tail is assumed.

### Scope

The conclusion uses the strengthened source and posterior estimates of §7 and the physical Ward hypotheses of §8. It concerns a fixed spatially bounded refill on one private arm of some soft skew response at each large $N$ on the hypothesized zero-edge branch. The support of the pulse moves with the far curl, and the interior statistic can change with $N$. The selected energy window, overlap and certified wall weight can all shrink. In particular $M^{-14-o(1)}$ with $\log M=\log(1/R_N)+\log^2(2+N)$ does not contradict a loss of order $\lambda$. A lower bound independent of $N$, or an estimate beating the available upper loss on the **same normalized direction**, is still needed. No auxiliary heat or force rate is used in (14).

## 11. Simultaneous refills for the original two long filters

Here the right source is again the unmodified long filter of the Ward-pair analysis (29), unless specified otherwise. The result uses a larger observation region and retains the actual conditional Gram at the moving times. No pulse or derivative estimate is needed for this part. Both private refills are present in the same expectation.

Write $L_1,L_2$ for the compact readings (Q) of [the source analysis §10](bridge-markers.md), $A_i=L_i-E[L_i\mid Z]$. Identify the two halves by reflection. At fixed walls let $f_h=(u_h,v_h)^\top$ be the two one-arm predictions of $A_i$ from the private pair of times $\pm h$ of [ward pairs (41)](ward-pairs.md), $0\le h\le N/2$. Let $G_h=E_Z f_h f_h^\top$, $D_h=(u_h\otimes v_h-v_h\otimes u_h)/2$, $p_h=\det G_h/2$, $P_h=E p_h$. At the chosen Ward witness $P_h\ge P_0\ge M^{-4}$ by the Ward-pair analysis (42). The compact ball replacements preserve these predictions simultaneously, since all the cuts are clear of the source balls. The lower bound can first be given a fixed slack by the quadrature choice. All estimates below permit the time selected in (44), including a regulator-dependent selection on its stated interval.

Use the perpendicular spatial direction $x$ as the normal in [local prediction (14)](../local-prediction.md). Let $Q_D$ be a rectangle in one private half

$$
      0<x<D^{1/5},\qquad |t|,\ |x_2|,\ |x_3|<4D
$$

in coordinates based on its near wall. Keep the two full walls, in particular the tangential boundary at $x=0$. Let $P_Q$ condition on the exterior in that half and on $Z$. Use the identical reflected rectangle in the other half. Put $D=M^{5000}$. It will suffice that

$$
                    \|P_Q A_i\|_4\le M^{-20}                      \tag{17}
$$

on the ordered upper limits. For a fixed $N$ and fixed finite tests, convergence to zero as $D\to\infty$ follows directly from (14) there, truncation and the eighth norms. The powers recorded next also give an aperture on the subexponential scale in $N$ under the growing-cell input.

### Checking (17) at the indicated radius

Truncate the two signed time measures at $|t|\le M^{100}$. Their omitted total variations are $O(M^{-49+o(1)})$ by the large-argument Bessel bound after the Ward-pair analysis (29). This also bounds the omission in the eighth-norm comparisons with polynomial losses in $N$. The choice of quadratures uses the separated limiting pairings with this slack. Treat each unit ball individually, applying the exterior upper bound to its support before summing the weights. Its normal depth is between $370N$ and $O(N)$. The other three coordinates are tangential, so each rectangle centered at its own tangential placement of radius $3D$ fits inside $Q_D$.

For any one bounded reading $|F|\le1$ in such a ball, the following choice in the proof of local prediction §5 gives

$$
       \mathcal U\|P_Q F-E[F\mid Z]\|_2^2\le C D^{-1/20}.          \tag{18}
$$

For clarity take the small displacement $D^{-1/10}$, the long normal length $D^{1/5}$, and the first stop above inverse spacing $D^{1/10+1/100}$. The lateral cost (12) per normal slice volume is $D^{-1+1/5+3/10+4/100+o(1)}$. In (13) use bands of length comparable to the cell side $d=C(1+N)(1+\log D)^2$. The other term per slice volume is $O(d\,D^{-(1+\alpha)/5})$ by [growing bridges (37)](growing-bridges.md). Here $d=D^{o(1)}$, so the boundary screening errors beat every inverse power. Apply the averaged short-band packing as in (39)–(40) there, with at least $c(R/d)^3$ cells in the central parts of the spatial blocks. The entropy cost used in (40) is now the sum just bounded. Its ratio to the number of copies costs $D^{-1/5+o(1)}$. The power estimate uses no translation invariance of the joined law, exactly as in local prediction (13)–(14). At exponential multiplier $D^{-1/12}$ the resulting additive error is $O(D^{-1/12+o(1)})$. The replicated seminorm (34) is smaller than every inverse power at fixed comparison parameter $s\asymp D^{1/5}$ as it grows, since the mark radius $O(1+N)=s^{o(1)}$. Use degree a sufficiently small fixed multiple of $\log s$ so that the extrapolation factor costs at most $D^{1/100}$. The displacement back to the near plane costs $O(D^{-1/10})$ by the bounded-test secant. The reflected norm at that plane is precisely $\|E[F\mid Z]\|^2$. Subtract by nesting. This proves (18) in the original probability, with $R$ arbitrarily large at each fixed $N$.

Truncating each local reading at $D^{1/100}$ costs $O(D^{-3/100})$ in second norm by the eighth moment. Equation (18) then costs $O(D^{-3/200})$ in second norm, giving $O(D^{-1/200})$ in fourth norm by interpolation. The sum of the absolute weights is $M^{1+o(1)}$. This proves (17). The observation is the true unweighted exterior in the original measure. One cannot directly apply (18) to a normalized mode chosen at a prescribed wall.

### Two-arm loss and a fixed step

At every wall, $\langle D_h,A_1\otimes A_2\rangle_Z=p_h$. This exact identity uses the predictions of those same sources. Replacing both factors by $R_i=(1-P_Q)A_i$ costs at most $M^{-19+o(1)}\sqrt{P_h}$ in the unconditional pairing by (17) and Cauchy. Conditional independence gives $\|(R_1\otimes R_2)\|_2\le\|R_1\|_4\|R_2\|_4\le M^{2+o(1)}$ on the ordinary law. Thus

$$
 \boxed{\quad
 E_{\pi_h}\|(1-P_Q)^{\otimes2}\widehat D_h\|_Z^2
       \ge P_h M^{-4-o(1)}\ge M^{-8-o(1)},\qquad
 d\pi_h=p_h dP_Z/P_h .
 \quad}                                                         \tag{19}
$$

This squared norm is one quarter the mean square of the four-term contrast from two independent fillings of **each** rectangle at the fixed exterior. Indeed subtract the two values in each slot separately. All one-slot terms cancel and independence in the two slots gives a factor two for each centered difference. At every wall with $p_h>0$ the squared norm inside (19) is

$$
              \det\left(G_h^{-1/2}
                  E_Z\operatorname{Cov}(f_h\mid Q_D^c)
                                      G_h^{-1/2}\right).
$$

This follows by applying $1-P_Q$ to both rows of the normalized exterior product. Both eigenvalues lie in $[0,1]$. Consequently on wall weight at least $M^{-9}/2$ both directions, including every choice of linear combination made at that wall, have conditional loss at least $M^{-9}/2$ for all sufficiently large $N$. This estimate is for the larger rectangles. For the soft $K$ of (12) one may instead apply $1-P_Q$ to $A_J$ in that test, keeping the small right-box score fixed. That score is already centered given the larger right exterior. The same calculation gives a simultaneous lower bound $M^{-14-o(1)}$ for $K$ in (19).

There is an exact consequence at one physical spacing. Let $P_s$ condition within one private history on its whole time exterior $|t|\ge s$ and the walls. These projections decrease, keeping the actual wall law. Take $s_i=h+i$, $0\le i\le m$, with $m$ the first integer for which $s_m>4D+1$, rounding on the mesh with a common one-unit step. On functions of the old pair, $P_{s_i}$ gives precisely the prediction on the new enclosing pair by the Wilson Markov law. $P_{s_0}$ fixes both rows and $P_{s_m}\le P_Q$. Write $J_i=P_{s_i}-P_{s_{i+1}}$. The $J_i$ are orthogonal projections at fixed $Z$, so

$$
 \sum_{i,k<m} E_{\pi_h}
       \|(J_i\otimes J_k)\widehat D_h\|_Z^2
       = E_{\pi_h}\|(P_{s_0}-P_{s_m})^{\otimes2}\widehat D_h\|_Z^2
       \ge M^{-8-o(1)} .                                         \tag{20}
$$

For the inequality use the two squared complements $I-P_{s_m}\ge I-P_Q$ acting on $D_h$, then (19). At least one pair of indices carries $M^{-8-o(1)}/m^2$, and a single one-arm step carries at least $M^{-8-o(1)}/m$. These are losses of the outward predictions of the original rows. The indices can differ on the two arms. The estimates hold for the maximum on the same row, and one may pass to a common further extraction for the finite index choices at fixed $N$.

Choose the index uniformly after the initial unit direction in the two-row span $E_h(Z)$ has been selected, allowing that selection to use the full walls. Then

$$
 E_{\pi_h}\inf_{\substack{e\in E_h(Z)\\\|e\|_Z=1}}
      \frac1m\sum_{i<m}
        \frac{\|J_i e\|_Z^2}{\|P_{s_i} e\|_Z^2}
                       \ \ge\ M^{-8-o(1)}/m ,
$$

with zero for a zero denominator. Each nonzero denominator is at most one. Sum the numerators at a fixed wall. The least resulting quadratic form on the initial span is at least the smaller eigenvalue of the two-box loss matrix in (19), hence at least its determinant. This proves the bound for all wall-dependent choices of the original direction before the random time is drawn.

The original long filters are thus tested by two genuine Gibbs refills, with a bound on the amount lost by at least one outward step of fixed spacing. The large size $D$, the possibly different indices and the direction of prediction all matter. Equation (20) cannot be used as a lower bound for the common short inward step (44) of the original pair. It is also compatible with soft propagation in a massless model.

## 12. Conservation and a local translation response with raw pins

The same control of signed differences gives a further Wilson estimate. This section distinguishes an ordinary separated Ward identity from an estimate uniform over a bounded test on the full raw exterior. Use the fixed translation normalization of [matching](../matching.md), with the first flux in W (3.9) acting as $D_\nu$. Use [W §§30–32, pp. 327–336](https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=327), including the common ordered projection extraction, detector and weak-scale hypotheses. For the product estimate below keep the stronger support, derivative and simultaneous marker demands of §7 for the weight-four columns **at varying offsets** of W (29.1)–(29.2), the fused alternative in W (32.4)–(32.7) and the bounded weight-five reference basis. The re-encoding and absolute forced-weight estimates must hold at those demands, with upper horizon $100$. Only fixed families and fixed orders are used. These are additional source hypotheses for this calculation.

Let $B_n(0)$ be a bounded-reference weight-four primary, for instance a stress component. Write $\mathcal E$ for all raw observations outside a ball with fixed positive clearance from the support of a smooth compact cutoff $\chi$ equal to one near zero. The cutoff is supported strictly in the ball. Let $\partial^a_\nu$ denote the divided forward difference on the original fine grid. Under the indicated inputs,

$$
 \boxed{\quad
 \mathcal U\left\|E\left[
       -a^4\sum_y\sum_\mu(\partial_\mu\chi)(y)
                        T^E_{\mu\nu,n}(y) B_n(0)
                  -\partial^a_\nu B_n(0)
               \ \middle|\ \mathcal E\right]\right\|_1=0 .
 \quad}                                                         \tag{21}
$$

This is a norm of a conditional prediction. No common bound on the ordinary variance of the product is used. It gives the integrated current response against every bounded function of the remote raw links, including choices that change with the cutoff.

### The divergence in an empty hole

For any fixed ball without another mark, the same statement with the local divergence alone is

$$
          \mathcal U\left\|E\left[
          \sum_\mu\partial^a_\mu T^E_{\mu\nu,n}(y)
                         \mid\mathcal E\right]\right\|_1=0         \tag{22}
$$

with fixed clearance. Apply the decomposition of §7 separately to the four first derivatives. In the weight-five reference space the sum of the perpendicular coefficient vectors tends to zero. Indeed W Theorem 30.1, pp. 327–330, gives their ordered limits as the orthogonal representatives of the differentiated classes, and their sum is zero in the quotient by Corollary 31.1. The uniform exterior first-norm bounds for the finite primary basis then give (22). The exact equations have zero pairing even before the limits, and the two discrepancies vanish by step 3 of §7. Translation of the same cylinders gives uniformity over every admissible position with this clearance.

Here is a moment detail needed when a second mark is present. For the predicted undifferentiated source in a fixed ball the eighth norm is bounded. The first norm of its native divided difference of order $q=35$ is bounded with room to translate. Consequently the **first derivative** is uniformly bounded in fourth norm in a smaller ball. Hold the conditioning fixed. Put $D_b=T_b-1$ for the unscaled difference. Interpolation gives $\|D_b^q\|_4\le C b^{q/7}$ on the predicted source. From

$$
        D_b^l=2^{-l}D_{2b}^l+D_b^{l+1}P_l(T_b)
$$

with a fixed polynomial $P_l$, descending in $l$ gives $\|D_b^l\|_4\le C_l b^{\min(l,9/2)}$. At each descent telescope to a fixed fitting length and keep a smaller placement interval. The dyadic series has no zero exponent. In particular the divided first difference has the asserted bound. Consequently (22) also vanishes in second norm by interpolation.

In an annulus away from the origin take small disjoint balls around $y$ and $0$, of fixed radii at this geometry. The projection of the two marks given the common outside is the product of their predictions by the Wilson plaquette law. Apply (22) in second norm to the first ball and the ordinary exterior second-norm bound to the other. Thus the divergence in (22) still has vanishing first-norm prediction when multiplied by $B_n(0)$ and tested on $\mathcal E$. Summation by parts now shows that the left flux in (21) is independent of the enclosing cutoff in the ordered conditional first norm. For each fixed annulus the replacement of the grid difference of the cutoff by its smooth derivative costs $O(a)$ times a uniform bound. The same disjoint-ball argument for the first derivative of the mark proves equicontinuity, in predicted first norm, of the undifferentiated product on each fixed annulus. It permits finite quadrature and mesh rounding with accuracy chosen at that fixed geometry. This is the only shell motion used below.

### The fused discrepancy against an arbitrary exterior

Use the shrinking shells of W (32.2)–(32.3) along its selected weak levels $k$, of radius $e=a_k\varpi_k^\upsilon$ in the notation of that argument. Only $\log(e/a_k)=o(s_k)$ and its stated separation from the native stencils are needed here. The translation case has $d_{\rm ann}=3$, target weight five. For an actual shell node $y$ use W (32.4)–(32.7),

$$
      \Delta= a_k^3 T^\#_n(y)B_n(0)-C^y_{k,n,R}(0),
      \qquad T^\#_n(y)=T_n(y)-J_y .
$$

Tensor indices are suppressed. The main estimate is, for some $c>0$,

$$
               \mathcal U\|E[\Delta\mid\mathcal E]\|_1
                               \le e^{-c s_k}.                   \tag{23}
$$

The constants are uniform in the quadrature nodes and their offsets. The supremum of $\Delta$ at the fine level can grow with $n$ even at fixed $k$. The following three steps avoid using that supremum.

**A local sign.** Take $j<p<i<k$ as in the growing-bridge analysis §6 with $s_*=s_k$. The fused mark fits inside the central $a_j/10$ neighborhood, with room to spare. For a unit bounded sign supported on that neighborhood of $U_i$,

$$
              |E[\Delta\,G(U_i)]|\le e^{-c_1s_k}.                \tag{24}
$$

Use the original chessboard on the signed mark times the local sign, with the shared sampling choices. For the copies of $\Delta$ itself W (32.7) gives the complete envelope $\exp[o(s_k)-\gamma(s_k-s_i)]$ at $i$. Use the actual grouped product and its matched alternative, with the incompatible same-cell selections deleted as in W pp. 333–335. The small cell copies translate by multiples of $a_i$, or reflect in seams preserving that grid. They need the same coordinate history only through $i$. Their signed alternatives are the literal symmetry transforms of the one match already made, with no recalibration at the shifted placement. The grouping at $k$ fits independently in each cell because $a_j/e\to\infty$ with the required projected separations. At radius $\rho=e^{\gamma s_k/2}$ the physical factor $a_i^{-5}$ and all root costs leave exponentially small marked perturbations. Apply the absolute forced integral as in §7 step 3. This proves (24) for the modified $T^\#$, keeping $J_y$ inside the signed calculation. An overlapping sign need not annihilate the equation cylinder.

**Localization of that sign.** To replace the local sign in (24) by the optimal sign on all of $U_i$, approximate the conditional image of $\Delta$ there by the image of a bounded cylinder on a finer measured field $U_L$, with $s_L=(6+o(1))s_k$. For this paragraph $n\ge L$, always the case on the fine tails at fixed $k$. For each of $T^\#,B$ the complete representation in its weight-four encoding at every level $l\ge L$ costs $e^{o(s_l)}$ uniformly in $n$. For $T^\#$ use W (29.2) and the uniform discrepancy estimate in (32.5), with all the stipulated stronger norms. At each $l$ re-encode at horizon $100$ and match a bounded cylinder $Y_l$ at the projected ancestor, retaining the actual descendant offsets. The intermediate inverse uses W Lemma 22.2 on the current marginal and the prescribed placement as in Lemma 33.1. The proof uses the actual branch coefficients of (32.4) when the upper field is $T^\#$. With a weight-five input the same argument applies to a bounded reference primary of the $C$ family. Its actual coefficient norm costs at most $e^{5s_k+o(s_k)}$ by (32.6), the bound on $n_{k,C}$, and the inverse transport in W Lemma 22.2.

Here are details on products, since approximating only the two separate means would not suffice. For each normalized input telescope from $Y_L$ using increments $Z_l=Y_{l+1}-Y_l$, with the top increment the input minus $Y_n$. For $l\ge L$ take $s_{i(l)}=(1/2+o(1))s_l$ and the auxiliary cells of the growing-bridge analysis §10. Then

$$
       \|E[Z_l\mid U_{i(l)}]\|_1\le e^{-30s_l},\qquad
       \|Z_l\|_\infty\le e^{5s_l+o(s_l)} .                       \tag{25}
$$

Indeed in the local sign proof the logarithmic gain at horizon $100$ after the physical conversion is at least $(100/2-5-1-o(1))s_l$. The short absolute integration pays only $o(s_l)$ and the localization errors absorb the adjacent suprema. A cell for the $y$ column can be centered at the nearest $a_{i(l)}$ grid point, leaving the full margins. Its copies are transformed through $i(l)$ only. The weight-four estimate also covers the combined top presentation $T^\#$ of (32.4), whose equation budget is subexponential before restoring engineering units. These uses require the offset and support reserves stated above.

In a product of two telescopes take the largest increment level $l$ and the opposite factor at level $r\le l$, including the undifferenced bottom. If the opposite factor uses only levels $\le i(l)$, condition first on $U_{i(l)}$ by the Markov property. The product costs at most $e^{-30s_l}$ times the other supremum. Otherwise split each increment into its two adjacent terms for the **conditional covariance only**. Condition the higher single term down to the lower of their two levels, localizing it to radius $|y|/10$ with (2) of [nonlinear screening](../nonlinear-screening.md). Apply the separated covariance bound (1) there from this common level to $i(l)$. If one term is already measured at $i(l)$ that covariance is zero. Since $s_{i(l)}\ge(3-o(1))s_k$ and $|y|\asymp e$, the ratio $|y|/\lambda_{i(l)+1}$ beats every fixed power of $s_l$. Thus all covariance errors beat $e^{-30s_l}$ even after paying both suprema. For the product of means keep the first increment intact and use (25). There are $O(1+l)$ terms at each maximal level. Summation and contraction to $U_i$ show that replacing both inputs and the matched alternative by their bottom approximants costs $O(e^{-10s_L})$ in first norm after conditioning, including the coefficient of $C$.

The resulting cylinder on $U_L$ has supremum $e^{O(s_k)}$ and support of radius $O(e)$ at the origin. Localizing its projection to the $a_j/10$ neighborhood of $U_i$ costs less than $e^{-10s_k}$ by nonlinear screening (2), since $a_j/\lambda_{i+1}\gtrsim s_k^6$. The true projected difference from the local projection is at most twice these errors by conditional contraction. Thus (24) gives the full sign bound $\|E[\Delta\mid U_i]\|_1\le e^{-c_2 s_k}$.

**Testing on the raw exterior.** Replace the product by the product of its two ordinary local boundary readings on disjoint balls of radius comparable to $a_k$, using the actual stress in place of $T^\#$. Use the boundary prediction of $C$ on a fixed ball around zero contained in the interior with a fixed extra margin. Denote the resulting difference by $H_0$. For every exterior test at this margin

$$
                         E[H_0 G]=E[\Delta G].
$$

The equation nullity is used only now, on tests avoiding both the equation stencil and the other mark. The varying-clearance eighth bound of §8 and the fixed-clearance second bound for the weight-five basis give $\|H_0\|_2\le e^{O(s_k)}$. The latter follows from the adjacent increment proof of §7 step 2 by interpolation with the level supremum, taking the supplied higher horizon. The two boundary readings and the fixed ball fit in a common compact region.

Take a unit bounded raw exterior test $G$. By [nonlinear screening (5)](../nonlinear-screening.md), replace it in $E[H_0G]$ by its conditional mean $g_i$ on only the **remote** portion of $U_i$, still separated from the compact region. The actual error is $O(e^{-10s_k})$. For example truncate $H_0$ at $e^{C s_k}$ with sufficiently large fixed $C$, use the uniform conditional total variation estimate and the localized exterior marginal there, and bound the truncation by the second moment. The raw backward dependencies of $g_i$ still avoid the fixed ball. Averaging the auxiliary seeds therefore gives $E[H_0g_i]=E[\Delta g_i]$, bounded by the full sign estimate. This proves (23) by duality. In particular the bounded cylinder used to localize the sign was never identified with the raw point product in ordinary norm.

### Passing from the shell to the force

Take the finite shell quadratures of W (32.10), refined also for the uniform first-norm comparison after (22). At each $k$ the product equicontinuity established above allows arbitrarily accurate refinement before the two physical limits. The sum of the absolute quadrature weights is $O(e^3)$. Therefore replacing the integrated product by the matched linear combination of the $C^y_{k,n,R}$ costs at most

$$
                       C(e/a_k)^3 e^{-c s_k}=o(1)
$$

in the ordered exterior first norm, by (23). The coefficients of the combined primary are bounded at each fixed $k$, though the bound may depend on $k$. Remove their matched equation component by W Lemma 28.2 and step 3 of §7, taking the physical limits at this fixed $k$. The remaining perpendicular vector converges as $k\to\infty$ to the orthogonal representative of the flux field by the fixed detector argument of W pp. 335–336. This passage uses the same detector list, normalization and quadrature precision as W, with refinements if needed. By the stipulated translation normalization the class is $D_\nu B$. The derivative on the right of (21) has exactly this limiting perpendicular vector by W (30.4)–(30.6). The finite weight-five primary basis has uniform exterior first-norm bounds, so convergence of these coordinates suffices. One can perform the fixed-$k$ extraction on any subsequence realizing an alleged positive norm error. The limiting class is unchanged. Finally use independence of the shell from (22) to return to the original cutoff $\chi$. This proves (21).

The actual use is with a **separated** region of pinning, for instance the complete walls and the time cuts surrounding a private insertion. Equation (21) then computes its change of conditional mean under translation by an integrated stress-current insertion. No uniform assertion is made for a charge shell touching the pins. The estimate does not give a lower bound on the size of that response in a normalized conditional mode.
