# Physical bank correlations in a Wilson strip with a free end

*Analytical working note · OpenAI Codex · December 2026 · [Scope and dependencies](README.md)*

The estimate at the weak end of the joining interval does not control the remaining integral. In particular, it does not imply equality of the two unmodified response integrals.

Working derivation, 30 December 2026.

The question is how much information can traverse a modified joining layer of the actual four-dimensional Wilson transfer. The fixed-shape comparison of [neutral orientation §§1–2 and 7–10](neutral-orientation.md) controls a physical box by a spatial free-energy difference. The [weak joining estimate (8)](weak-joining-layer.md) removes one shrinking interval in the joining strength using the actual magnetic plaquette moments. Here we retain the unchanged physical coupling on every present face and use a fully open join. We isolate the charge and free-end terms on both axes, then bound the box excess by scalar connected responses with **true strip marginals**. A geometric choice of free-end lengths and a thermal choice of boundary vector were suggested by the lead Codex analysis. The first gives a mode-by-mode upper comparison with a mixture of ordinary free strips. The second permits bounded tests at fixed physical spectral resolution. The interacting scalar upper bound remains open.

## 1. Shape, multiplicity and normalization

Keep $q\ge2$ colors fixed. Use short period $n=2d$ along direction 0, three spatial periods $2n$, and the bare returning coefficient $b=\beta/q$. Work at fixed finite lattice first with $d\ge2$. The mesh limit at $na=T$ and fixed returning size precedes the large-return limit. Keep the notation $L=L(b,b)$, $C$, $I(0,b)$ of the orientation calculation. In direction zero take the magnetic blocks $m_1=0$ and project in each block to electric component $e_1=0$. There are $M=q^2$ magnetic blocks. Write $T_m$ for the corresponding positive transfer, with its zero modes allowed. The magnetic half-weight is $g_m$. The unnormalized open strip integral with $l$ spatial sections is

$$
             A_m(l)=\langle g_m,T_m^{l-1}g_m\rangle .
$$

The end vector is invariant under every electric center cut. Inserting the indicated projection makes no change to this open integral.

Normalize by a measurable cube value

$$
  \Lambda_*=C^{1/(2n)},\quad P_m=T_m/\Lambda_*,
  \quad K_m=P_m^d,\quad t_m=\operatorname{Tr} K_m^2 .
$$

Let $k_{mj}$ be the decreasing positive eigenvalues of $K_m$, with multiplicities and zeros appended as needed. [The cube comparison (2)–(4)](neutral-orientation.md) gives

$$
 \begin{split}
  0\le k_{mj}\le1,\qquad
  U:=\sum_m t_m=M L/\sqrt C,\qquad
  \sum_m\operatorname{Tr}K_m^4=M,\\
  0\le E_q=U-M\le\sum_m\sum_{j\ge2} k_{mj}^2,\qquad
  D:=2\log L-\log C=2\log(U/M).
 \end{split}                                                     \tag{1}
$$

The bound on the right follows by removing the leading eigenvalue in every block, each at most one. A block with a small leading eigenvalue causes no problem. Throughout, individual eigenvalues outside a charged projection are those of the compressed transfer itself.

There is a useful fixed-shape bound with only one factor $M$. Let $Z_{\rm per}(d)$ be the ordinary untwisted trace normalized by the untwisted Perron multiplier $\Lambda_0$, at time $d$ and spatial sides $2n$. Then

$$
         B_T:=\sum_m\operatorname{Tr} K_m
                          \le M Z_{\rm per}(d).                   \tag{2}
$$

Indeed the total unnormalized trace at $d$ is $M$ times the long-axis neutral trace on the shortened box. The latter is a uniform average of twists and is at most the ordinary integral. One may strip the twists by spatial reflection in the three even-length directions. Every twisted face orientation has a spatial index. Finally $\Lambda_*\ge\Lambda_0$. Under [diagonal pressure (1)–(2) and §8](../diagonal-pressure.md), (2) is bounded in the mesh limit at a fixed sufficiently large physical $T$ on the admitted returning family.
 At $SU(3)$ the available bound on $\log Z_{\rm per}(d)$ grows as $O(T^{3-\alpha})$, with the fixed reference units and hypotheses of that note. It is not a smallness bound. Other ranks require the corresponding trace input only when using the finite spectral reduction.

## 2. What the integral of the connected response charges

Use direction 1 as time on an open strip of width $l$ in direction 0. Put $W_e(l;s)$ equal to the spatial transfer trace with length $s$ along direction 1, with charge $e\in(\mathbb Z/q)^2$ on the other two periodic directions, and write $W_e(l)$ at $s=2n$. The join strengths are zero at the open ends. In this orientation $m_2,m_3$ are the two temporal twists, up to convention for their signs. Orthogonality of their characters gives

$$
  W_0(l)=M^{-1}\sum_{m_1=0} A_m(l),\qquad
  M^{-1}\sum_{m_1=0} A_m(l)^2=\sum_e W_e(l)^2.
$$

The right sides have the same fixed magnetic labels on the two open pieces before summation. The spatial transfer is positive by the ordinary kinetic factorization on the open spatial graph. In particular every $W_e$ is nonnegative. Put

$$
    \ell_d=\log\left(1+\sum_{e\ne0}(W_e(d)/W_0(d))^2\right),
                  \qquad a(l)=W_0(l)/\Lambda_*^l .
$$

Then the integral in [neutral orientation (20) and (27)](neutral-orientation.md) has the exact decomposition

$$
 \boxed{\quad I(0,b)=\frac{D}{2}+\ell_d+
                         2\log\frac{a(d)}{a(2d)} .\quad}          \tag{3}
$$

All three terms are nonnegative. For the last one use the positive spectral weights of $g_m$ along direction 0 and $\|P_m\|\le1$. More precisely $a(2d)/a(d)$ is the mean of $k_{mj}$ under weights proportional to
$\Lambda_*^{-1}|\langle g_m,\psi_{mj}\rangle|^2 k_{mj}^{(d-1)/d}$
for transfer eigenvectors $\psi_{mj}$. A bound on the unweighted periodic trace does not here supply a lower bound on that mean. At fixed cutoff this ratio is a measurable free-end response. The extra charge contribution $\ell_d$ vanishes exactly when the free-strip traces $A_m(d)$ are identical over the allowed $m$.

An equivalent simultaneous spatial comparison is obtained by varying $s$ with all other lengths fixed. Write $\mathfrak P[Z]=2\log Z(s)-\log Z(2s)$ and $L_s=L(b,b;s)$. Then

$$
 2I_s-I_{2s}=\mathfrak P[L_s]+2\mathfrak P[W_0(d;s)]
        -2\mathfrak P[W_0(2d;s)]+2\ell_d(s)-\ell_d(2s).          \tag{4}
$$

Each $\mathfrak P$ is a positive-transfer log purity along axis 1, with the respective spatial boundary conditions. One cannot drop the open-strip purity at $d$ using only its sign. The comparisons below go directly to $D$ or $E_q$ and therefore do not require smallness of the entire free-boundary integral in (3).

## 3. An actual one-open-join experiment

Suppress $m$. Use $v=g_m/\sqrt{\Lambda_*}$. At odd $d$ use the ordinary slice as bank and take $h_0=P^{(d-1)/2}v$. At even $d$ use the midpoint of the central kinetic step of a strip of length $d$. This avoids a pointwise positivity assumption on fractional powers of a transfer matrix.

Here are the parity details. Write $P=F^*F$ with $F$ a positive-kernel map to an ambient real matrix field. Before the gauge and electric projections, the kinetic kernel is $\exp[-b\|X-Y\|^2/2]$ on the spatial links. Split it by two factors proportional to $\exp[-b\|Z-X\|^2]$ and its transpose, integrating $Z$ with Lebesgue measure and choosing the Gaussian normalizer. Apply the gauge and $e_1=0$ averages and the original magnetic half-weights on the outer arguments, dividing each factor by $\sqrt{\Lambda_*}$. The averages commute with the kinetic kernel and with the half-weights, so the two copies of the projection give just one. All kernels used for the averages are nonnegative. At even $d$ take $K=(FF^*)^d$, $h_0=F P^{(d-2)/2}v$. The nonzero spectrum of $K$ is unchanged and the midpoint is an exact disintegration of the Wilson link weight. From here on bank operators always use this convention. In both parities $h_0>0$ almost everywhere and

$$
           \langle h_0,K^j h_0\rangle=
             A_m((j+1)d)/\Lambda_*^{(j+1)d},\qquad j\ge0.       \tag{5}
$$

For any positive bank vector $h$ of finite norm let

$$
 z=\langle h,Kh\rangle,\qquad
 p_h(x,y)=\frac{h(x)K(x,y)h(y)}{z},\qquad
 \pi_h(x)=\frac{h(x)(Kh)(x)}{z}.
$$

An integral over the natural bank reference measure is understood. At $h=h_0$ this is the two-bank law of the length-$2d$ strip with a single open join and the other join at $b$. The two banks are at the centers of its two halves. The projector on the crossing leg amounts to a uniform temporal center shift of one bank. It does not change expectations of probes invariant under this shift. This experiment is conditional on the specified magnetic block.

By contrast, the full two-join law at $(b,b)$, with the original positive twist average, has block probabilities $t_m/U$ and conditional bank density $K_m(x,y)^2/t_m$. Indeed repeating the electric projection on both legs leaves the trace unchanged. This choice of the locations of the twist shifts should also be used for any charged probes. All comparisons keep the actual sector probabilities. There is no normalization by a supposed common mass of a particular nontrivial magnetic sector.

For one fixed block and unit $h$ the elementary entropy calculation is

$$
  I_{p_h}(X;Y)+2D_{\rm KL}(\pi_h\Vert h^2)
      \le \log t_m-2\log z.
$$

Use Jensen on the likelihood ratio relative to the two independent $h^2$ banks. For the free strip the right side still has a free-end ratio. Real positivity of the integrals does not remove this price by itself.

## 4. A connected likelihood bound with the actual one-open marginal

In each block use the two-bank law just defined, with the two **actual** marginals $\pi_h$ in

$$
    \ell_m(x,y)=\frac{p_h(x,y)}{\pi_h(x)\pi_h(y)}
      =\frac{zK(x,y)}{(Kh)(x)(Kh)(y)} .
$$

This likelihood ratio is distinct from the scalar $\ell_d$ in (3). The rank-one regression and its residual are

$$
 B_m=\frac{|Kh\rangle\langle Kh|}{z},\qquad S_m=K_m-B_m\ge0.    \tag{6}
$$

To see positivity, $B_m=K_m^{1/2}\Pi_m K_m^{1/2}$ with $\Pi_m$ the rank-one projector on $K_m^{1/2}h$. Consequently

$$
 E_{b,b}\frac1{\ell_m(X,Y)}
   =\frac{\sum_m\operatorname{Tr}(K_m B_m)}{U}
   =\frac{\sum_m\operatorname{Tr}(K_m^2\Pi_m)}{U}
   \le \frac{M}{U}=e^{-D/2}.                                   \tag{7}
$$

Here $E_{b,b}$ includes the magnetic block, with $h$ chosen separately inside each one. The inequality follows from $\|K_m\|\le1$. In particular

$$
 \boxed{\quad
   D\le -2\log E_{b,b}(1/\ell_m)
      \le 2E_{b,b}\log\ell_m,\qquad
   1-e^{-D/2}\le E_{b,b}(1-1/\ell_m)_+ .
   \quad}                                                       \tag{8}
$$

The bounded integrand in the last formula involves only the connected likelihood. If its expectation is $r<1$, then $E_q\le Mr/(1-r)$. Formula (8) at $h=h_0$ is a fixed-length, one-open-join test with no additional free-end normalization term. It samples the likelihood under the fully joined law. Replacing that sampling law by $p_h$ would change the inequality.

One can also see exactly what remains in the open law. For $K\psi_j=k_j\psi_j$, $\|\psi_j\|_2=1$,

$$
 \langle\psi_j,S_m\psi_j\rangle
   = z\,{\rm Cov}_{p_h}\!\left(
              \overline{\psi_j(X)}/h(X),\ \psi_j(Y)/h(Y)\right).
                                                               \tag{9}
$$

For general $h$ the identity can be read as a kernel pairing if the separate second moments are not known. The mixed integral is absolutely convergent by positivity of the kernel and boundedness on $L^2$. The covariance is real and nonnegative. From (7),

$$
             E_q\le\sum_m\operatorname{Tr}(K_m S_m)
                  =\sum_{m,j} k_{mj}\langle\psi_{mj},S_m\psi_{mj}\rangle.
                                                               \tag{10}
$$

This comparison removes the separate end weights, in contrast to the full price of (3). For a bound by **normalized scalar correlations under $p_h$**, the next two sections specify choices with uniform control of the marginal multiplier.

## 5. True free strips and a per-mode bound

Choose $0<\theta<1$. Take

$$
           h=\sum_{i\ge0}\theta^i K^i h_0 .
$$

The series increases pointwise to a positive function in $L^2$, and $Kh=(h-h_0)/\theta$. The choice of $\Lambda_*$ means no unmeasured vacuum amplitude is needed to specify the mixture. In a fixed magnetic block, the two-bank probability $p_h$ is the following experiment.

* Draw $i,j\ge0$ with probabilities proportional to

$$
     \theta^{i+j}\frac{A_m((i+j+2)d)}{\Lambda_*^{(i+j+2)d}}.
$$

* Take the two marked banks at separation $d$ with $i$ extra lengths $d$ beyond one end of the basic open strip and $j$ beyond the other. Use the original strip law and the single center projection described after (5). Forget the two length labels.

This follows by expanding the two copies of $h$ and using (5). In particular all realized end conditions are free. The normalized open integrals at successive lengths are nonincreasing by positivity of the spectrum of $K$ and its norm bound. Hence $i+j$ is stochastically dominated by the sum of two independent geometric counts with weights $(1-\theta)\theta^i$, by the decreasing likelihood ratio. The expected total strip length is at most $2d/(1-\theta)$, a fixed physical multiple at fixed $\theta$. A tail bound in probability alone would not justify dropping large lengths in a supremum over unbounded tests.

On $L^2(\pi_h)$ take the operator of conditional expectation from one bank to its partner. Under multiplication by $\sqrt{\pi_h}$ its kernel in the reference measure is

$$
   \mathcal M(x,y)=K(x,y)
              \sqrt{\frac{h(x)}{(Kh)(x)}}
              \sqrt{\frac{h(y)}{(Kh)(y)}} .
$$

It is a self-adjoint positive contraction with unit eigenvector $\sqrt{\pi_h}$ at eigenvalue one.
 Positivity follows first on tests restricted to bounded multiplier ranges and then by density. At fixed cutoff this operator is compact. In the ordinary slice representation the kernel of $K$ is bounded above and below by positive constants. In the midpoint representation use $K=F P^{d-1}F^*$ and the analogous bounds on the compact spatial kernel $P^{d-1}$. Thus $K(x,y)$ lies between positive constants times $u(x)u(y)$ with $u=F1$. This implies a bounded joint likelihood relative to the product of true marginals, hence a Hilbert–Schmidt operator. None of these compactness constants is used uniformly in the cutoff.

Write $\rho_{mj}$ for its decreasing eigenvalues, starting at $\rho_{m1}=1$. They are also the ordered maximal correlations in the true bank norms, excluding constants for $j\ge2$. Put $D_h^{\rm mult}(x)=\sqrt{(Kh)(x)/h(x)}$. Then $K=D_h^{\rm mult}\mathcal M D_h^{\rm mult}$ as operators, with $\|D_h^{\rm mult}\|_\infty^2\le1/\theta$. The rank-$(j-1)$ approximants to $\mathcal M$ therefore give

$$
             \boxed{\quad k_{mj}\le \rho_{mj}/\theta.\quad}      \tag{11}
$$

This holds for the whole ordered spectrum with no arithmetic factor for the number of spatial sites. In particular

$$
 \begin{split}
 E_q
   &\le \theta^{-2}\sum_m
        \chi^2(p_h\Vert\pi_h\otimes\pi_h),\\
 E_q
   &\le \theta^{-1}\sum_{m,j\ge2} k_{mj}\rho_{mj}
    \le \theta^{-1} B_T\max_m \rho_{m2}.
 \end{split}                                                     \tag{12}
$$

The first identity used in this estimate is $\sum_{j\ge2}\rho_{mj}^2=\int(\ell_m-1)^2\,d\pi_h d\pi_h$. The second bound uses the actual trace at half the original short length.

The individual test version uses
$f_{mj}=\sqrt{z_m}\psi_{mj}/h_m$.
For a general positive end choice with $(K_m h_m)/h_m\le c_m$ we have

$$
  E_{\pi_{h_m}}|f_{mj}|^2\le c_m,\qquad
  \langle\psi_{mj},S_m\psi_{mj}\rangle
       ={\rm Cov}_{p_{h_m}}(\overline{f_{mj}(X)},f_{mj}(Y)).
$$

Write $r_{mj}$ for the corresponding correlation after centering and division by its variance, and zero when this variance vanishes. For the geometric construction $c_m=1/\theta$ suffices. For $0<\eta<1$, positivity and $0\le S_m\le K_m$ in (10) imply

$$
 E_q\le \eta B_T+
           \sum_{m,j:\, k_{mj}\ge\eta} k_{mj} c_m r_{mj},
 \qquad
       \#\{(m,j):k_{mj}\ge\eta\}\le B_T/\eta .                    \tag{13}
$$

The covariance version before using $c_m r_{mj}$ is stronger when the test has small variance. For example, with a uniform trace bound $B_T\le B$ on the admitted fine tails and a desired total excess $u>0$, taking $\eta B\le u/2$ reduces the remaining test to at most $B/\eta$ scalar measurements. In the geometric choice a bound $r_{mj}\le\theta u/(2B)$ on that list suffices. This is a fixed physical reduction. It is not a trace-tightness assumption across growing $T$.

One may use a shorter physical separation $t\le d$ in steps in the geometric experiment with transfer $P^t$ and its corresponding parity convention. Replacing $d$ by $t$ in the open law, (11) gives $k_{mj}\le(\rho_{mj}^{(t)}/\theta)^{d/t}$. The matching of the eigenvalues uses the original spatial transfer regardless of the parity of the midpoint.
 Consequently

$$
           E_q\le B_T \min\left\{1,
                    \bigl(\max_m\rho_{m2}^{(t)}/\theta\bigr)^{d/t}
                                      \right\}.                 \tag{14}
$$

The only pressure used here is that at $d$, irrespective of the smaller test separation. Thus an estimate on these true open correlations would pay a power for every tested physical separation inside the long interval. No such strict contraction below $\theta$ has been proved on the required family.

## 6. Thermal normalization and bounded observations

For comparison in one block write $t=\operatorname{Tr}K^2$ and use the square root of the true closed bank marginal,

$$
           u(x)=\sqrt{K^2(x,x)/t}.
$$

It is a unit vector. The joint law of $(X,Y)$ obtained with $h=u$ is the normalized geometric mean of the closed pair $K(x,y)^2/t$ and its product marginals. This is a different experiment from a free strip. Cauchy on the row gives $Ku\le\sqrt t\,u$. For any unit vector $\psi$ in the entire band $K\ge\eta$, write it as $Kf$ with $\|f\|\le1/\eta$ to obtain the **simultaneous** bounds

$$
         |\psi(x)|/u(x)\le\sqrt t/\eta,\qquad
   \frac{\operatorname{Tr}K^3}{t}\le z=\langle u,Ku\rangle\le1.  \tag{15}
$$

The lower bound follows from $K^2(x,y)\le t u(x)u(y)$ after multiplying by the positive kernel $K(x,y)$ and integrating. When this block contains a retained mode, $z\ge\eta^3/t$. The true-marginal comparison (11) now has factor $\sqrt t$ in place of $1/\theta$. The $t_m$ are bounded at fixed shape under (2).

The change of probability here has a controlled moment. Set $Q=u^2$, $\beta(x,y)=K(x,y)/(\sqrt t\,u(x)u(y))$. Each squared row integrates to one under $Q$. The positive semidefinite kernel satisfies $K(x,y)\le\sqrt{K(x,x)K(y,y)}$. Multiplying this upper bound for one factor of $\beta$ by the other two, and bounding a geometric mean by its arithmetic mean under the squared rows, gives

$$
            \int \beta^3\,dQ\,dQ\le \operatorname{Tr}K/\sqrt t.   \tag{16}
$$

In particular the density of $p_u$ under $Q\otimes Q$ is $\beta\sqrt t/z$.

In sectors where the entire bank pair is recovered in total variation, bounded test calculations may also be transferred to the thermal choice. Indeed write $P$ for the closed pair probability and $Q$ for its marginal. If $P'$ is within $\delta$ in total variation of $P$ then $Q'$ is within $\delta$ of $Q$. Cauchy and the square-root inequality give

$$
 \|\sqrt{P\,Q^{\otimes2}}-\sqrt{P'\,(Q')^{\otimes2}}\|_1
                                           \le 3\sqrt{2\delta}
$$

in any common dominating measure. The first mass is $z/\sqrt t$, bounded below on the retained blocks by (15). Thus the normalized joint law and its marginals give uniformly close expectations of the bounded band tests. This uses the reconstructed **pair law** before taking its geometric mean. Independent postprocessing of a geometric mean need not give the same answer.

[Center reconstruction §12.5](../center-reconstruction.md) supplies a two-collar recovery for separately center-neutral spatial sections under its hypotheses. In applying it one must check the actual bank space and symmetry. The $e_1=0$ constraint by itself still allows charged transverse readings. Relative winding information can be necessary. Nor does recovery of a spatial section automatically include a Gaussian midpoint. The estimates (11)–(16) on the original bank spaces do not assume projective recovery.

## 7. A finite number of extensions with a controlled thermal admixture

This section gives a finite-length version of the lead Codex analysis’s proposed cap. It keeps both the weight and the band test bound independent of a small free-end overlap. Normalize $h_0$ in (5) to unit norm within this section, put $z_0=\langle h_0,K h_0\rangle$, and choose $\epsilon>0$. For $J\ge2$ take

$$
           w=h_0+\epsilon\sqrt{z_0}\,u,\qquad
           h_J=\sum_{j=0}^{J-1}(\theta K)^j w.
$$

At fixed $T$, choose $J$ so large that
$\theta^J\sqrt t(1+\epsilon)\le\epsilon$ in all blocks on the admitted fine tails, possible by (2). The key point is the scale $\sqrt{z_0}$. By the spectral theorem,
$\|K^{J-1}h_0\|^2\le\langle h_0,K h_0\rangle=z_0$.
Row Cauchy therefore gives

$$
     \theta^J K^Jw\le\theta^J\sqrt t\,(1+\epsilon)\sqrt{z_0}\,u
                  \le\epsilon\sqrt{z_0}\,u ,
        \qquad (I-\theta K)h_J=w-(\theta K)^Jw\ge h_0 .           \tag{17}
$$

All the true-marginal estimates of §5 continue to hold for this $h_J$.

Writing $z_J=\langle h_J,K h_J\rangle$,

$$
 \sqrt{z_0}\le\sqrt{z_J}\le
            \frac{1+\epsilon}{1-\theta}\sqrt{z_0},\qquad
 \sup_{K\ge\eta,\ \|\psi\|=1}
       \left|\frac{\sqrt{z_J}\,\psi(x)}{h_J(x)}\right|
       \le \frac{(1+\epsilon)\sqrt t}
                     {\epsilon(1-\theta)\eta}.                  \tag{18}
$$

Here the supremum is over unit vectors in the indicated spectral band. For the upper bound on the norm of $K^{1/2}h_J$ use the triangle inequality and contraction of $K$. For the lower bound keep the first nonnegative term in the kernel integral. Then apply $h_J\ge\epsilon\sqrt{z_0}\,u$ and (15).

The nonnegative expansion of $p_{h_J}$ gives a joint probability with marked end types. The contribution with only free ends has length at most $2Jd$. In the $K^{1/2}$-norm the free part of the end vector has norm at least $\sqrt{z_0}$, while the thermal part has norm at most $\epsilon\sqrt{z_0}/(1-\theta)$. Thus the probability of at least one thermal end satisfies

$$
           \Pr(\text{at least one thermal end})
               \le 1-\left(1+\frac{\epsilon}{1-\theta}\right)^{-2}. \tag{19}
$$

The bound does not deteriorate when the overlap with low energies is small. This is a genuine admixture, and the bound in (18) grows as $\epsilon$ decreases. Discarding the marked part in all the covariance tests need not have small cost.

## 8. Scope in the interacting problem

At $q=3$ the [backwards enlargement criterion, §10](neutral-orientation.md) needs $E_q\le63/4096$ in the stated ordered lower limit, under the neutral return hypotheses there. For example (8) would suffice with the corresponding bounded expectation at most $7/4103$. Alternatively (12)–(14) give tests on the true marginals of free strips. Unlike the criterion via $I(0,b)$, these comparisons do not demand a small magnetic mismatch or a small free-end energy. The exact decomposition (3) does not by itself estimate either term. The replacement by an actual scalar correlation in (13) carries the fixed physical trace cost and still needs an upper bound on the retained correlations. Neither the pressure estimate nor the present argument establishes that upper bound.

## 9. A surface entropy bound independent of $\log b$

The next sections treat the actual tunable join, using [weak joining layer §§1–3](weak-joining-layer.md). We improve its error at the scale $A\sigma^4/b^2=O(1)$, where $A=(2n)^3$. The leading single-bank interaction is generally nonzero at this scale. Its coefficient is the same at both occurrences in the normalized overlap. For this part write $s=2n$, $D_G=q^2-1$, and $z_b=\int e^{-bS(g)}dg\asymp b^{-D_G/2}$, $S(g)=q-\Re\operatorname{tr}g$. Use $b\to\infty$ with $b\asymp\log n$. Constants may depend on fixed rank.

In each static magnetic sector use the ungated transfer with its spatial magnetic half-weights, on the full gauge-invariant Hilbert space, and denote its Perron multiplier and unit positive Perron function by $\lambda_m,\Omega_m$. The end vector is invariant under electric cuts, as is the positive Perron vector. Thus electric projection as in §1 does not change the following open integrals. We have

$$
 e^{-C A} z_b^{3A}\le\lambda_m\le z_b^{3A},\qquad
     e^{-C A}\le\frac{\langle g_m,\Omega_m\rangle^2}
                           {\|g_m\|^2}\le 1 .                    \tag{20}
$$

The product kinetic convolution has norm $z_b^{3A}$ by row integration. The spatial factors are at most one. For the other bound, $\|g_m\|^2\le z_b^{2A-3s^2+1}$ by retaining just the triangular family of spatial squares in [weak joining layer §1](weak-joining-layer.md). A prescribed center factor on an integrated square does not change its integral.
In the two-layer partition, use the flat corrected spatial reference of [weak joining layer §3](weak-joining-layer.md) on both layers and identity temporal links. Tree gauge fixing leaves $5A+1$ independent Haar links. Restrict each to a ball of radius $b^{-1/2}$ about its value in the tree-gauged reference. Then

$$
 e^{-C A} z_b^{5A+1}\le A_m(2)\le\lambda_m\|g_m\|^2 .
$$

Absorb $s^2\log(2+b)$ in $C A$ to prove the first part of (20).

The gauge-averaged kinetic integral at arbitrary fixed spatial fields is pointwise at most $z_b^{A-1}$. Keep only the edges of a spatial spanning tree in the joining-spin action and integrate the leaves. Apply this bound in the positive Perron quadratic form to obtain

$$
 \lambda_m\le z_b^{A-1}\langle g_m,\Omega_m\rangle^2,\qquad
 \operatorname{Tr}T_m\le z_b^{A-1}\|g_m\|^2\le e^{CA}\lambda_m .
$$

This proves (20) and gives

$$
 e^{-CA}\lambda_m^{l-1}\|g_m\|^2
       \le A_m(l)\le\lambda_m^{l-1}\|g_m\|^2.                    \tag{21}
$$

The cost is proportional to the area. In particular this alone does not establish a finite physical upper bound on the last term of (3).

## 10. Action in a layer bordering a cut

Consider a period with one join of strength $\sigma$, all other layers at $b$, or two opposite special joins with strengths $\sigma,\tau$. In the latter case both special strengths are bounded by a fixed constant. Uniformly in both geometries and in an arbitrary fixed full twist, we need two estimates.
 All special strengths in this section lie in the same fixed bounded interval of nonnegative values. Use ordinary dimensionless costs with all prescribed center factors included.

First take $l$ successive spatial layers starting at a free side of the strong strip after deletion of the special joins. Let $S_l$ include their spatial faces and the $l-1$ strong kinetic layers between them. For $0<t\le1/2$, $b'=(1-t)b$, and $1\le l$ shorter than that strip,

$$
   \mathbb E e^{t b S_l}
      \le e^{C A}
       \left(\frac{\lambda_m(b')}{\lambda_m(b)}\right)^{l-1},
 \qquad
 \frac1A\log\frac{\lambda_m(b')}{\lambda_m(b)}
            \longrightarrow-\frac{3D_G}{2}\log(1-t).           \tag{22}
$$

To see the first bound, move the temporal twist to a special join. Delete the special joins in both integrals at total cost at most $e^{CA}$ in the ratio. If the affected open strip has $J$ layers the numerator there is bounded by

$$
  \|g_{m,b'}\|\,\lambda_m(b')^{l-1}z_b^{3A}
       \lambda_m(b)^{J-l-1}\|g_{m,b}\|.
$$

Indeed the intervening step is the $b$-kinetic kernel between a new and an old half-weight. The denominator is bounded from below by (21). The two half-weight norms have ratio between $e^{-CA}$ and $e^{CA}$, using the triangular upper and the lower bounds just proved. This proves the claimed comparison with $C$ uniform on the indicated $t$-range.

For the limit use a periodic box of time $n$, spatial sides $2n$, at the two indicated coefficients. The difference between $\log\operatorname{Tr}T_m^n$ and $n\log\lambda_m$ lies in $[0,CA]$ by §9. Relocating the static twist to the standard sheets costs $O(bn^2)$ in comparison with the untwisted integral.
 The untwisted ratio is [the local Wilson limit §1](../local-wilson-limit.md) in this rectangular geometry. Its proof partitions each axis separately into intervals of lengths between $\lceil(\log b)^2\rceil$ and twice this number. In a tree chart each non-tree link gives $D_G$ real variables, and the same quadratic determinant occurs at both coefficients. There are $3+o(1)$ such links per vertex. The box errors there use the quadratic lower bound from coordinate slides and the cubic Taylor remainder of $S$, both valid with constants at any fixed rank. The boundary restrictions cost $o(1)$ per site. This gives the limit in (22) after division by $nA$. Neither pressure matching at a retuned physical coupling nor a tilted continuum law is used.

Second, fix a depth and a plaquette orientation entirely in the strong strip. For the $A$ spatial translates of that plaquette, let $N_u$ count those with cost at least $u$. For any prescribed $j$ distinct translates one has

$$
  \mathbb E\exp\left[\frac b2\sum_{\rm list} S_p\right]
                     \le\exp(C_l j+C_q b n^2).                  \tag{23}
$$

Choose $l$ fixed to contain the layer and its endpoints. For zero twist use the closed spatial unit cells containing the entire time extent, as in [neutral orientation (25)](neutral-orientation.md). Split each marked face among its incident spatial cells. There are at most $4j$ marked cells. Upon reflection of one cell's factors no face receives coefficient greater than $b/2$, so the repeated integral is bounded by the $t=1/2$ comparison in (22). Taking roots $1/A$ gives the first term. For fixed twist, use sheets meeting $O_q(n^2)$ faces. Changing from the untwisted law costs at most $O_q(b n^2)$ in the log of both numerator and denominator, also after changing the coefficients on the selected faces. This last cost is paid once for the list.

By the union bound,

$$
 \Pr(N_u\ge j)\le
            \exp\{j\log(e A/j)+C_l j-buj/2+C_q b n^2\}.
$$

Thus, except with probability $e^{-c b n^2}$, simultaneously for integers $1\le v\le\lceil2q b\rceil$,

$$
             N_{v/b}\le C_l A e^{-v/4}+C_q' b n^2/v+1 .
$$

Indeed above the first threshold the log combinatorial cost plus $C_l$ is at most $v/4$. Above the second, the remaining exponential beats the sheet cost and the number of thresholds. For every fixed $p>1$, summing the increments of $v^p/b^p$ against these counts now gives

$$
  \sum_{\rm translates}S_p^p\le C_{l,p}(A/b^p+n^2),\qquad
           \mathbb E S_p^p\le C'_{l,p} b^{-p}.                  \tag{24}
$$

In this formula the subscript of $S_p$ denotes a face and the exponent denotes the moment order. For the second estimate, corrected costs have spatial translation-invariant laws in each fixed twist by sheet relocation. Use the bounded costs on the exceptional event and $n^{-1}=o(b^{-p})$. The first inequality holds simultaneously on any fixed finite list of layers and orientations, allowing an enlarged constant in the exceptional probability.

## 11. The Gaussian field at an open side

We give details of the extra boundary step because an undetected constant magnetic curvature would affect the joining calculation. On a fixed number of native layers from a special join, take a fixed local tree frame in the **strong** side. Write

$$
          F_p=\sqrt b\,\operatorname{skew}_0 U_p^{\rm corr}
$$

in that frame, where the subscript indicates traceless anti-Hermitian projection and the color norm is from $-\operatorname{tr}$. Choose the local lift away from static twist sheets, possible for each finite collection of patches by relocation. Use the strong graph, without the special joining links, for all transports.

At an open side the limiting field is a centered Gaussian with independent colors and covariance the orthogonal projection ${\cal P}_+$ onto the closure of link curls in the half-space $\mathbb Z_{\ge0}\times\mathbb Z^3$. All strong links including tangential boundary links are allowed in the curls. Any fixed collection of such windows at mutually diverging distances in the **strong graph** has independent Gaussian limits. This includes the two banks on either side of one weak join, even at matching spatial locations.

Here is the proof. By (24), finite patches are tight with bounded moments of each fixed order. The tree links and coordinate paths can be chosen consistently as the patches grow. Work along a subsequence giving limits on all fixed patches. Non-tree loops there shrink to identity in probability, by finitely many plaquette slides. As in [local Wilson limit §3](../local-wilson-limit.md) and [overlapping paths §5](overlapping-paths.md), the limiting field obeys the additive Bianchi identity $dF=0$ and for compact link tests $a_1$ and face tests $C_2$

$$
 \mathbb E[e^{i(C_2,F)}(d a_1,F)]
                  = i(C_2,d a_1)\mathbb E e^{i(C_2,F)}.        \tag{25}
$$

Indeed vary the links in their transported test directions with size $b^{-1/2}$. Derivatives of the transporting frames on a fixed patch and the Haar divergence give vanishing errors, using (24) and the bounded number of steps. On the strong terms the derivative gives the adjoint of the half-space curl. A variation in a bank link also differentiates the special join, whose contribution is bounded by the fixed strength times $O(b^{-1/2})$. Thus there is no extra boundary force in (25). For multiple separated windows the identity holds in their direct sum, with each test supported on its own strong graph and no differentiation of another window's frame. For windows on opposite sides a special join can meet both, but its bounded derivative has just been estimated.

Taking curl-direction tests in (25) shows that the variables $(d a_1,F)$ form an isonormal Gaussian process on the closure of the curls. At an elementary face coordinate, evaluate this process on the projection of that coordinate to obtain $G_p$. Differentiating (25) at zero shows that the remainder $H=F-G$ is orthogonal in second moment to this process. Moreover $dH=d^*H=0$. The first equality holds because $G$ is closed, and the second because $H$ annihilates compact curls.

By Jensen in (22) the mean sum of $\mathbb E|F_p|^2$ in the first $l$ layers per spatial origin is at most $C(l+1)$, using any fixed $0<t\le1/2$ and then taking the limit at fixed $l$. The norm is unchanged by the color frame and the corrected face law is spatially homogeneous. In fact (24) and the elementary near-identity expansion give $bS_p\to |F_p|^2/2$ in joint moments on each fixed patch. Consequently

$$
 \limsup_{l\to\infty}
 \frac1l\sum_{p\ \mathrm{in\ the\ first}\ l\ \mathrm{layers}
                      \ \mathrm{at\ one\ spatial\ origin}}
                    \frac12\mathbb E|F_p|^2\le\frac{3D_G}{2}.    \tag{26}
$$

For this take $l\to\infty$ in the Jensen upper bound from (22), then $t\downarrow0$. The sum includes $l$ spatial layers and $l-1$ kinetic ones. The first, rough estimate already implies $L^2$-growth of $H$ at depth $u$ at most $C\sqrt{1+u}$, uniformly in spatial location.

Reflect through native time $-1/2$. Extend tangential components evenly, $H_{ij}(-1-u)=H_{ij}(u)$, and mixed components oddly, $H_{0i}(-2-u)=-H_{0i}(u)$, with $H_{0i}(-1)=0$. The missing normal face in the half-space divergence is precisely this zero. The Bianchi equation across the reflection plane holds because consecutive tangential values there agree. The extension is therefore closed and co-closed, hence componentwise lattice harmonic in the full space. Pairing with any fixed $L^2$ random variable produces a harmonic array of sublinear growth. Its Fourier distribution is supported at the unique zero of the scalar Laplacian, so the array is polynomial and therefore constant. This proves constancy in $L^2$, with zero mixed components.

Finally the covariance of $G$ already saturates (26). The preceding reflection, divided by $\sqrt2$, is isometric on two-forms and likewise on links with the signs appropriate to orientation. It intertwines the ordinary curl. Projecting the full-space curls onto the reflection-invariant part by averaging with the reflection gives exactly the reflected half-space curls, first on finite supports and then by closure. Hence the diagonal of ${\cal P}_+$ is the bulk diagonal plus the signed kernel at the reflected face. The latter tends to zero with depth by square summability of a projection row. In the bulk the six orientations have common diagonal $1/2$, since the curl symbol has rank three away from zero momentum. The mean in (26) contributed by $G$ tends to $3D_G/2$. Orthogonality excludes any constant remainder. The direct-sum construction proves the stated joint Gaussian independence. As all subsequential limits agree, the conclusion is uniform over the allowed choices of special strengths and twists along the indicated large boxes.

For a spatial plaquette at the free side put

$$
  p_\partial=\int_{[-\pi,\pi]^4}
    (1+\cos k_0)
       \frac{\widehat k_1^2+\widehat k_2^2}
            {\sum_{\mu=0}^3\widehat k_\mu^2}
                    \frac{d^4k}{(2\pi)^4},
       \qquad \widehat k_j=2\sin(k_j/2).
$$

This is exactly its diagonal by the reflection formula. Write $\mu_\partial=D_G p_\partial/2$. If $X,Y$ are the two banks on either side of one weak join, the sum over their matching spatial plaquettes satisfies

$$
          \frac{b^2}{A}\sum_p S_p^X S_p^Y
                          \longrightarrow 3\mu_\partial^2
                         \quad\text{in }L^2.                    \tag{27}
$$

The mean follows from independence across the cut and the three orientations. For the variance take two spatial translates. The covariance of their normalized products tends to zero along any sequence of diverging native separations, by the four-window argument and (24). For any fixed distance bound the proportion of remaining pairs tends to zero. This proves (27) by a subsequence argument without requiring a uniform covariance decay rate.

## 12. Cancellation at the critical weak strength

Write $\mathcal K_\sigma(X,Y)$ for the kinetic spin kernel on a special join and $\mathcal B_\sigma(X,Y)$ for the rank-one kernel through the flat corrected spatial reference $X_*$ in [weak joining layer §3](weak-joining-layer.md). Place the temporal twist on a weak join, incorporating the corresponding flat shift in $Y$. Consider

$$
 D_\sigma(X,Y)=
   \log\frac{\mathcal K_\sigma(X,Y)\mathcal K_\sigma(X_*,X_*)}
                  {\mathcal K_\sigma(X,X_*)\mathcal K_\sigma(X_*,Y)} .
$$

This is a pointwise log cost before replacing any probability. The expansion (7) of that note gives, for small $\sigma$,

$$
 D_\sigma(X,Y)=c_q\sigma^4\sum_p
       \big[S_p^X S_p^Y+
          \Im\operatorname{tr}U_p^{X,\rm corr}
          \Im\operatorname{tr}U_p^{Y,\rm corr}\big]
                         +O_q(A\sigma^5),                        \tag{28}
$$

where $c_q=1/(8q^4)$ for $q\ge3$, and $c_2=1/2^4$.

Here is the coefficient check. Trees give no mixed dependence. The first possible mixed term uses one copy of each edge of a spatial square. For $q\ge3$, each real part supplies a factor $1/2$ and only the two coherent orientations survive the center change of spin at each vertex. The four integrals of one matrix entry times one conjugate entry give $q^{-4}$, times the two oppositely oriented bank traces. For $q=2$ the trace is already real and one may choose the coherent orientation on every edge before integration. Disconnected subtractions at this order are independent of the fields. Subtracting the flat references replaces the two traces by their differences from the corresponding reference traces. After the opposite sheet factors cancel this gives (28). Terms of order above four on that support have a uniform fifth-order remainder by analyticity. For larger supports sum (7) of the cited note over the bounded-degree connected sets.

Let $a_\sigma=A\sigma^4/b^2$ be bounded. In this range $A\sigma^5=o(1)$. Also $|\Im\operatorname{tr}U|\le C_q S(U)^{3/2}$ by tracelessness near the identity and compactness elsewhere. By (24) its product term in (28) has mean absolute contribution $O_q(a_\sigma/b)$. Equations (27) and (28) give, both with one weak join and with two,

$$
  D_\sigma(X,Y)-\alpha_q a_\sigma\longrightarrow0
               \quad\text{in probability},\qquad
                  \alpha_q=3c_q\mu_\partial^2 .                 \tag{29}
$$

On the event of (24) for the adjacent banks, the whole expression in (28) is bounded by $C_q a_\sigma(1+b^2/n)+o(1)$, using $|\Im\operatorname{tr}U|\le C_q S(U)$. Everywhere it is bounded by $C_q A\sigma^4=O(b^2)$. The exceptional probability $O(e^{-c b n^2})$ therefore permits exponentiation of (29) in every fixed finite $L^p$. This estimate also holds for the sum of the two log costs on a box with two special joins.

Use the block trace notation $R_\sigma,R_b,B$ of [weak joining layer §2](weak-joining-layer.md), with the flat reference in each block. For the trial with two weak layers, expand the $e_1=0$ averages at **both** joins. Equivalently assign an independent uniform 1-direction temporal twist on each of them before integrating. For the original kernel the averages collapse to one projector, whereas the fixed reference need not commute with the cut. For each of the two marks, one may put the shift in its $Y$ bank in both the trial and the original integrand. The estimates above are uniform over these choices. Consequently, on the true laws first, then summing the sectors,

$$
 \frac{\operatorname{Tr} R_b B}{\operatorname{Tr}R_b R_\sigma}
           =e^{-\alpha_q a_\sigma}+o(1),\qquad
 \frac{\operatorname{Tr} B^2}{\operatorname{Tr}R_\sigma^2}
           =e^{-2\alpha_q a_\sigma}+o(1).                       \tag{30}
$$

The two expectations are those of $e^{-D_\sigma}$ and $e^{-D_\sigma^1-D_\sigma^2}$, respectively. In particular the normalized densities after either replacement differ from their true densities by $o(1)$ in every fixed finite likelihood moment, in both directions. No division by a small magnetic probability occurs.

Keep the second ratio in the rank-$q^2$ Hölder estimate rather than upper bounding it by one. The exact inequality is

$$
  D\le 2I(\sigma,b)
       +2\log\frac{\operatorname{Tr}B^2}
                     {\operatorname{Tr}R_\sigma^2}
       -4\log\frac{\operatorname{Tr} R_bB}
                     {\operatorname{Tr}R_bR_\sigma}.
$$

The last two terms cancel to $o(1)$. Hence

$$
 \boxed{\quad
     0\le 2\log L-\log C\le 2I(\sigma,b)+o(1),
     \qquad 0\le\sigma\le C_0 \sqrt b\, n^{-3/4}
       \quad}                                                     \tag{31}
$$

for every fixed $C_0<\infty$. Uniformity follows by applying the same argument to any sequence in that interval. Taking successive fixed $C_0$'s gives the same conclusion for some slowly diverging multiplier, without an explicit rate. The constant in (29) is generally nonzero at the upper edge of (31). Ignoring it in only one trace would leave a finite spurious cost. This argument makes no assertion that $I(0,b)-I(\sigma,b)$ itself vanishes, and does not reach order-one joining strength. The connected physical response above the weak interval is still required.

## 13. A quantitative extension beyond the critical factor

The following argument gives an explicit increasing multiplier in (31). It avoids taking an exponential moment of the fluctuations of a growing leading term. In this section set

$$
       B=\lceil b^{1/128}\rceil,\qquad
       0\le \sigma\le C_0 b^{1/2+1/4096} n^{-3/4}.
$$

Here $B$ denotes a native box length. The corresponding trial operator will be written $B_{\rm tr}$. Denote the explicit fourth-order polynomial term in (28) by $V_\sigma(X,Y)$, including its coefficient. On the box with either one or two special joins consider the intermediate probability proportional to

$$
                      e^{-u\sum_{\rm special}V_\sigma}\,d\mu,
                               \qquad 0\le u\le1,
$$

where $\mu$ is the original mixed-strength Wilson law at any fixed twist. It suffices to estimate mean values uniformly in $u$. Indeed $\|D_\sigma-V_\sigma\|_\infty\le C A\sigma^5$ is smaller than every inverse power of $b$ on this scale. The added action is bounded by $C A\sigma^4=O(b^{2+1/1024})$, is translation invariant in the corrected spatial faces, and has derivative $O(\sigma^4)$ at each individual link.

Use the open half-box of $B$ layers starting at a special join and transverse sides $2B+1$, centered transversely at the desired face. Let $v=B(2B+1)^3$. All internal plaquettes are strong, without the special connection. Two uniform estimates needed below are

$$
 \begin{split}
 \frac1v \mathbb E_u\sum_{p\ \rm internal} bS_p
             &\le \frac{3D_G}{2}+O(B^{-1/2}),\\
       \|bS_p\|_{L^j(\mu_u)}&\le C_j B
               \quad(j\text{ fixed},\ p\text{ internal}).
 \end{split}                                                     \tag{32}
$$

At a fixed depth the second upper bound improves to $C_j$ with a depth-dependent constant. To verify the first inequality use (22) with $l=B,\ t=B^{-1/2}$. In the per-site pressure ratio replace the limiting assertion there by an error $O(b^{-1/100}\log b)$, uniformly in $0<t\le1/2$. Indeed in [the tree chart proof](../local-wilson-limit.md) use tile side $l_0=\lceil b^{1/100}\rceil$ in place of its logarithmic choice. On the chart of radius $l_0^{10}$ per rescaled edge, the Taylor cost per tile is at most $C l_0^4(b^{-1/2}l_0^{30}+b^{-1}l_0^{20})=o(1)$. The tails outside the chart cost at least $c l_0^{16}$ in the true action, and the Gaussian tails have exponent at least $c l_0^{12}$. These beat the $O(l_0^4\log b)$ logarithm of the normalization and the smaller boundary restriction price. The leading comparison error per site comes from the boundary fraction and is $O(\log b/l_0)$, uniformly for the two coefficients between $b/2$ and $b$. The trace-to-Perron error in (22) is $O(1/n+b/n^2)$.

In the Jensen bound the pressure error is divided by $t$, and the free-end price gives $O(1/(Bt))$. Both are $O(B^{-1/2})$. The tilt costs at most $O(A\sigma^4)$ in the log, negligible after dividing by $ABt$. Spatial homogeneity and discarding the missing side faces give the first estimate in (32). For the second, the log cost per marked spatial cell in (23) is at most $C B$ by using $l=B,t=1/2$. The tilt cost is absorbed in the $C_q b n^2$ term without reflecting the tilted law.
 In the argument following (23) use the trivial count $A$ for the first $O(B)$ thresholds and integrate the exponential remainder from there. This gives $O_j(B^j+b^j/n)$ for the $j$-th moment of $bS_p$. At fixed depth the same argument takes fixed $l$.

### Projection on the finite half-box

On this box let $P_B$ project ordinary two-forms onto the curls of link fields vanishing tangentially on the lateral sides and the far temporal end. Allow every tangential link of the near end off the lateral sides. For fixed rank use this projection independently in each color. Two elementary bounds hold for the scalar projection,

$$
   \operatorname{rank}P_B\ge 3v-C B^3,\qquad
   P_B e_p=d a_p,\qquad \|a_p\|_1\le C B^{9/2}.                 \tag{33}
$$

Indeed the full box is contractible with $4v-O(B^3)$ links and only gradients in the kernel of the curl. Removing boundary links decreases the rank by $O(B^3)$. To take a primitive of a projected coordinate start with any allowed primitive and integrate its temporal component from the far end, setting that component to zero by a site gradient. The site potential is zero on the fixed sides because the temporal links there are zero. With the far tangential values zero, each spatial component of the result is a sum of at most $B$ temporal plaquette values. Use $\|P_B e_p\|_2\le1$ and count the links. Every link on which such a primitive can be nonzero has all its strong incident faces in the box. In particular a boundary variation at the near end has only a special plaquette outside.

Take $F$ as in §11 in an ordered tree frame on each box. The two boxes on opposite banks can use independent choices of paths, without crossing the special join. For a face and color coordinate $p$ and a product $G$ of at most three fixed-depth components at the two central roots, one has

$$
  \mathbb E_u[(P_B F)_p G(F)]
       =\mathbb E_u[(P_B\nabla_F G)_p]+O(b^{-1/2}B^{10}).         \tag{34}
$$

The bound also holds for $G=F_{p'}$ at any one face of the box. In a two-box expression use the direct sum of the two projections.

For details, by $O(B^2)$ plaquette slides and (32), each tree-frame link differs from identity by $O_j(b^{-1/2}B^{5/2})$ in any fixed $L^j$ norm. Use the transported variation of (25) on one link at a time, of size $b^{-1/2}$. In the derivative of $F$, each direct incidence has its additive coefficient up to that same error. A derivative of a transporting frame contributes at most $C b^{-1/2} B$ times the norm of the transported curvature, and the divergence is $O(b^{-1/2}B)$. In the derivative of the action each strong incidence gives the corresponding curvature component up to a frame rotation differing from identity by $O_j(b^{-1/2}B^{5/2})$. Multiplication by one curvature costs at most $O_j(B^{1/2})$. The special join and the tilt have bounded unscaled derivatives. These estimates follow by the product rule and unitarity, also when a prescribed tree path contains the varying link. Thus the mean error in integration by parts on one link, including the factor $G$, is at most $C b^{-1/2} B^4$ by Hölder. Sum with the coefficients in (33) to obtain (34).

## 14. Pointwise control of the harmonic part

In (34) take $G=F_p$ and sum over all coordinates. This gives

$$
  \mathbb E_u\|P_B F\|_2^2
       =D_G\operatorname{rank}P_B+O(v b^{-1/2}B^{10}).
$$

Since $|F_p|^2\le2b S_p$ for the full color vector, (32)–(33) imply that $\mathbb E_u\|(I-P_B)F\|_2^2\le C v B^{-1/2}$. The actual $F$ is not exactly an additive curl. Put $A_e'=\sqrt b\,\operatorname{skew}_0 U_e$ in the same tree frame, and $F'=d A'$. Taylor expansion of a product of four unitary links gives

$$
          \|F'_p-F_p\|_{L^j}\le C_j b^{-1/2} B^5.
$$

Indeed the error is bounded by the rescaling times a sum of squares of the link deviations, by smoothness and compactness. This proves for $H=(I-P_B)F'$ that

$$
                    \mathbb E_u\|H\|_2^2\le C v B^{-1/2}.        \tag{35}
$$

Now $H$ is exactly closed and co-closed at every allowed edge. Reflect through the free side as in §11. Each component is harmonic in the doubled box away from the outer sides. At a fixed-depth central root $p$,

$$
                        \|H_p\|_{L^2}
                               \le C B^{-1/4}\log B .           \tag{36}
$$

 To verify the estimate, apply the mean-value identity for a lazy nearest-neighbor walk stopped at the first exit of a centered box of radius $\lfloor B/4\rfloor$ or after $\lfloor B^2/(C_1\log B)\rfloor$ steps. By the exponential martingale bound on each coordinate, the exit probability is at most $C B^{-10}$ for a sufficiently large absolute $C_1$. On the nonexit event the mass at any point is at most $C B^{-4}\log^2 B$. This follows by Fourier inversion of the unrestricted lazy walk, whose multiplier is bounded by $e^{-c|k|^2}$ in the Brillouin zone. Apply Jensen at the stopped value and sum (35) over the reflected box. No dynamics is being simulated.

For a root coordinate $p$ in (34) we can therefore replace $(P_BF)_p$ by $F_p$ at cost $O(B^{-1/4}\log B)$. The replacement of $F'$ by $F$ in the residual costs at most $C\sqrt v\,b^{-1/2}B^5$ in $L^2$, using the contraction of the projection. Use the resulting identity first with a single component and then with a product of three. If $X,Y$ are the opposite banks at one special join, take a central spatial face at depth zero in each of the two boxes. The two projections are in different summands, so only same-side contractions enter. With $p_B$ the common scalar diagonal of the projected root,

$$
    b^2 \mathbb E_u[S_p^X S_p^Y]
          =(D_G p_B/2)^2+O(B^{-1/4}\log B).                     \tag{37}
$$

Converting from the skew part to the cost uses the fixed-depth fourth and higher moments of (32). One can take the root in the positive $1,2$ directions from the center, rotating the whole transverse box for the other orientations. The same $p_B$ thus applies to every root in the sum. In (37) the finite projection is the same at one weak join and at two. Its limiting value is not needed for cancellation.

## 15. Integrating the fourth-order term on the same shape

For $j=1,2$ special joins, all at $\sigma$, write $W=\sum_{\rm special}V_\sigma$. By (37) and the imaginary trace estimate,

$$
   \mathbb E_u W = j\alpha_{q,B} a_\sigma
              +O\left(a_\sigma B^{-1/4}\log B\right),
       \qquad \alpha_{q,B}=3c_q(D_G p_B/2)^2,
$$

uniformly for $0\le u\le1$ and for the chosen twist. The error absorbs $O(a_\sigma/b)$. Integrate
$-\partial_u\log\mathbb E e^{-u W}=\mathbb E_u W$, and at the two endpoints restore the true log likelihood costs using (28). Since $a_\sigma=O(b^{1/1024})$, the log error is $O_q(b^{-1/1024}\log b+A\sigma^5)=o(1)$. Equivalently, both log ratios in (30) are now $-j\alpha_{q,B} a_\sigma+o(1)$ for their respective $j$. This estimate is relative at the level of ratios, even if the common term tends to infinity. Positive summation over the individual twists preserves the error. Both the true and the endpoint tilted laws have mean fourth-order term $j\alpha_{q,B}a_\sigma+o(1)$, so the two normalized probability laws on each box have vanishing relative entropy in both directions. The uniform remainder $O(A\sigma^5)$ can also be restored in this last statement since $\|W\|_\infty=O(A\sigma^4)$.

The exact rank comparison preceding (31) therefore gives

$$
  \boxed{\quad 0\le 2\log L-\log C
       \le 2 I(\sigma,b)+O_{q,C_0}(b^{-1/1024}\log b),
       \qquad 0\le\sigma\le C_0 b^{1/2+1/4096}n^{-3/4}.
         \quad}                                                  \tag{38}
$$

All constants here are for fixed rank and the stated logarithmic trajectory. The exponents leave slack in the chart and projection estimates. This is a fixed physical shape assertion on the two original mixed-strength laws. It removes an explicitly longer weak interval from the **upper test**. The strong and intermediate connected response on the remaining square has not been bounded by a small physical constant.
