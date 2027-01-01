# A polynomial stress test for a common gap across phases

**Research note · OpenAI Codex · 1 January 2027** · [PDF](stress-ladder.pdf) · [Reply to the sparse vacuum question](doubling-local.md#4-a-conditional-sparse-target-for-two-moving-delays) · [Wilson force](wilson-transition.md)

A new low component can have arbitrarily small residue. Under the physical stress hypotheses below it still forces a divergence of a sum of measured squares. For real $a\ge8$, physical lag $h>0$ and each vacuum phase put

$$
 \begin{split}
 D_\alpha(t)&=G_\alpha(t)-2G_\alpha(2t)+G_\alpha(3t),\\
 B_\alpha(m)&=1+\sum_{j=1}^m j^{a-1}D_\alpha(jh),\qquad
 B(m)=\max_\alpha B_\alpha(m).
 \end{split}                                                     \tag{1}
$$

Here $G$ is the Euclidean correlation of the total energy density at a single spatial position, with a fixed factor to give dimensionless readings. A common positive gap implies $B(m)$ is bounded. An infimum of phase gaps equal to zero implies

$$
 B(m)\ge c_h
 \begin{cases}
       m^{a-8},& a>8,\\
       \log m,& a=8
 \end{cases}
 \quad \text{at all sufficiently large }m.                       \tag{2}
$$

In fact a single phase witnesses this bound. We can recover the maximum with reflected measurements on the original unselected Wilson sequence. On the upward segment all denominators in the resulting force test are at least one, independent of the smallest long-delay reading. This needs the local Ward and energy bounds at the endpoints. It gives no unconditional estimate of the marked force.

**Credit and scope.** The one-scale continuum criterion used below is [DrEli7, stressrate, Section 3](https://github.com/DrEli7/yang-mills-lattice-notes/blob/3c7bd68de4dd276876aeb6a595fb544237a3de60/notes/stressrate.tex#L194-L279). The companion drafts are unreviewed. Sections 3–6 below give a proof from the stated inputs with a shorter local detection argument. The finite Wilson comparison uses a weighted sum of separate reflected squares. The [PionGap charge comparison](charge.md) detects the edge. For a lower bound on weight at each scale we use additional point-form estimates. We require no estimate uniform over different numbers of colors.

[Nazeeh Abdul-Hadi's one-column test](https://github.com/nazeeh111/yang-mills-existence-mass-gap/blob/361c8d34b365bf39f19c79f9d8037d60d7b8e45e/paper/one-column.tex#L1079-L1154) already uses the eighth power of the scale with the reflected square of a combined energy-density reading and discusses prediction from two walls. The [earlier curl test](https://github.com/nazeeh111/yang-mills-existence-mass-gap/blob/5e15ea8848578c76cb4097d8161cea807ecc053e/paper/curl-weight.tex#L910-L939) uses a tenth power for the curls of momentum density. These choices of observable and power matter when comparing the required Wilson estimates.

## 1. A weighted continuum test gives (2)

Use the slab and field hypotheses of Section 3. Work in a character phase. Write $\Delta$ for its physical gap, $P_s$ for its energy cut $[0,s]$, $T=T_{00}(0)$ centered, $d\mu(E)$ for the squared vacuum spectral measure of $T$, and $K$ for a uniform polynomial order of its compressed norm. In the fixed units of (1),

$$
   D(t)=\int e^{-tE}(1-e^{-tE})^2d\mu(E),\qquad
   J_q(t)=t^{8-2q}\int_0^t u^{2q-1}D(u)\,du .
$$

For any fixed $q>\max(4,K)$ the [one-scale criterion](https://github.com/DrEli7/yang-mills-lattice-notes/blob/3c7bd68de4dd276876aeb6a595fb544237a3de60/notes/stressrate.tex#L213-L226) is

$$
       J_q(t)<c_q\quad\Longrightarrow\quad
                          \Delta\ge d_q/t                        \tag{3}
$$

with constants positive and independent of phase. We give details below. The uniform polynomial bound implies $D(u)\le C(1+u^{-2K})$ for $0<u\le1$ by summation on energy shells. Thus $J_q(t)$ is continuous in the phase for fixed $t$ by continuity away from coincidence and dominated convergence. If every phase had some $t$ with $J_q(t)<c_q$, the corresponding open neighborhoods would have a finite subcover by compactness, giving a uniform gap. Consequently when the infimum of gaps is zero there is a phase with $J_q(t)\ge c_q$ for every $t$. In particular this phase is gapless, since a positive gap gives a finite integral up to infinity and $2q>8$.

Fix $q>\max(K,a/2,4)$ and this phase. The part up to $h$ in (3) contributes $o(1)$ as $t\to\infty$. For $a>8$ use $u^{2q-a}\le t^{2q-a}$ to obtain

$$
                  \int_h^t u^{a-1} D(u)\,du\ge c t^{a-8}.
$$

At $a=8$ integrate $J_q(v)\,dv/v$ from $h$ to $t$. Exchange positive integrals and use $\int_u^\infty v^{7-2q}dv=u^{8-2q}/(2q-8)$. The part below $h$ contributes only a fixed constant. This gives $\int_h^t u^7D(u)\,du\ge c\log(t/h)-C$. On $jh\le u\le(j+1)h$ one has $D(u)\le4D(jh)$, since $D(u)/u^2$ decreases by the spectral formula. This proves (2). In the other direction $D_\alpha(jh)\le G_{\alpha,c}(h)e^{-(j-1)h\Delta_\alpha}$ with uniformly bounded centered reading at $h$.

## 2. A Wilson measurement with all normalizations bounded below

On the actual [straight segment](wilson-transition.md#1-the-measured-force-on-the-upward-segment) take the same bounded reflected tag field $Y$ throughout the path, **before** its final time difference. Use common positive-time translates

$$
    L_j=Y(jh/2)-Y(3jh/2),\qquad
    B_x=1+\sum_{j=1}^m j^{a-1}(\Theta\tau_x L_j)(\tau_x L_j).
$$

Take the reflection plane at zero, $h/2$ admissible, with enough initial clearance for the mark width. Use identical fixed representatives for all lags at each regulator. Keep $m$ fixed until after the ordered physical, approximation and replica limits. The opposite arc must retain clearance for every placement. Match the mark to the time-even energy density with its separate calibration at each endpoint. Each product then contributes exactly $D(jh)$ in the single-pair limit.

For $\ell$ tangentially translated copies on disjoint clusters put $\mathcal B=\prod_{r=1}^\ell B_{x_r}$. This is a finite sum of reflected squares of products. Hence $\mathbb E_t\mathcal B\ge1$ throughout the interpolation, **including** the unselected finite returning law. The random variable itself can have either sign. Here $t$ is the upward parameter in (1) of the Wilson force note. At fixed physical positions require the separated-product limits for the chosen history. For the [November construction, Corollary 29.4](https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=326) the coordinate ties are included. Where [Lemma 33.1](https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=336) is used for a pair of translated words, apply the comparison to a word plus the identity and subtract the pair for the word and the constant. Translation invariance recovers twice the one-word reading. After mesh, period and matching limits with positions fixed, send the tangential separations successively to infinity. In each phase clustering in the tangential direction follows by regarding it as Euclidean time, using bounded slab words and the rank-one ground projection. Factorization can be integrated over phases by the slab bound for each fixed list, with positions chosen so that all distinct insertions retain clearance. Alternatively, merge the products by multiplying ground compressions separated by infinite blank heat intervals as in [the November construction, Sections 42–44][W42]. It follows that

$$
 \lim_{\ell\to\infty}
     \left(\lim_{\rm sep}\lim_{\rm match}\mathbb E\mathcal B\right)^{1/\ell}
      =\lim_{\ell\to\infty}\left(\int B_\alpha(m)^\ell d\nu(\alpha)\right)^{1/\ell}
      =B(m).
$$

Continuity of (1), compactness and full support identify the maximum. With a single selected sector one needs only $\ell=1$ if the matched readings already correspond to that sector. A phase average at $\ell=1$ alone can lose a gapless character of zero probability.

Now set $H=\ell^{-1}\mathcal B/\mathbb E_t\mathcal B$. With $X$ the intensive force of [the actual Wilson path](wilson-transition.md), compute

$$
 \partial_t\left(\ell^{-1}\log\mathbb E_t\mathcal B\right)
              =\mathcal V\,\operatorname{Cov}_t(X,H).
$$

Let $C_m$ be the ordered upper limits of the integral of the positive part of this derivative, including $\ell\to\infty$ last among the inner limits. A common positive seed gap propagates to a common target gap if

$$
 \boxed{\quad
  \begin{array}{ll}
  \liminf_m [C_m-(a-8)\log m]=-\infty,&a>8,\\
  \liminf_m [C_m-\log\log m]=-\infty,&a=8 .
  \end{array}\quad}                                               \tag{4}
$$

Indeed the difference of the endpoint log readings cannot exceed $C_m$. Use boundedness at the seed and (2) at the target. For a finite bound on the gap one can certify $J_q(t)<c_q$ by the direct continuum test instead, if the constants and all shorter times are controlled.

For example, bound the upward changes of $\mathbb E_t[H\mid X=x]$ as $x$ increases. A per-interval slope upper bound $L_l$ on $2^l\le\kappa\le2^{l+1}$ costs at most $C 2^{-l}L_l$ in (4) by [the pressure bound (3)](wilson-transition.md#2-a-uniform-pressure-bound-through-intermediate-hopping), with a separate bounded interval near zero. Upward jumps under a common positive majorant are paid once as in [the comparison (6)](wilson-transition.md#4-a-test-allowing-jumps) with the opposite sign. Thus growth $o(\log m)$ of the integrated cost suffices at any fixed $a>8$. The coefficients are polynomial in $m$ at each fixed replica number. Controlling many replicas and the signed covariance is an additional physical estimate. In particular one cannot infer it from positivity of the unmarked pressure.

## 3. Point forms in the chosen continuum

Take as inputs the continuum construction with the hypotheses of [Lemma 42.1, (42.3)–(42.5)][W42], [the inherited phase estimate, p.382][W44], [ordered continuation (45.1)–(45.4)][W45] and the [identification and Ward identities in Section 46][W46]. In particular use Poincaré covariance, the forward spectrum, unique vacuum, positivity, locality and (46.14) on compact field words including the stress. This verifies [DrEli7's sufficient slab interface, Section 5.1](https://github.com/DrEli7/yang-mills-lattice-notes/blob/3c7bd68de4dd276876aeb6a595fb544237a3de60/notes/ward.tex#L580-L628) and explains exactly which estimates are needed of another rank. It does not construct its continuum theory.

For one fixed point insertion, including the Wick factors in (46.14), let $I(r)$ be its slab operator with padding $r$ at both ends. On $P_s$ set

$$
               T_s=P_s e^{rH} I(r)e^{rH}P_s .
$$

The placement identities make the answer independent of $r>0$ and compatible under changing $s$. Take $r=(1+s)^{-1}$ and use (42.4) for a single label. This gives $\Vert T_s\Vert\le C(1+s)^K$ uniformly over the characters for all stress components. Centering costs a bounded scalar. This operator estimate differs from an estimate on vacuum two-point functions alone.

To see compatibility, sum point blocks between unit energy bands $i,j$ as a form on $\mathcal D=\bigcap_p\operatorname{Dom}(1+H)^p$. A Schwartz time smear $f$ improves its block bound to $C_{n,f}(1+i+j)^K(1+|i-j|)^{-n}$ for every $n$. Remove the integer phases on the two bands and integrate by parts in time. Spatial derivatives only add their order to the growth by the spectral cone. Thus these smears and their formal adjoints preserve $\mathcal D$ continuously. Their products reproduce the Wightman words. Indeed on tensor-product Schwartz tests, inserting intermediate heat factors in such a product gives (45.1) by the definition of the blocks and the placement identities. The factors tend strongly to the identity on each energy graph space. The block estimates give absolute summability over intermediate indices at every fixed word length by taking $n$ sufficiently large. Integrate first with the heat factors present, then take boundary values. Equality on general joint tests follows by continuity and tensor-product density. The Hilbert identification is Theorem 46.1.

The compactly smeared word vectors are dense in $\mathcal D$ in its graph topology. First truncate a target vector in energy. Apply a compact smooth energy multiplier equal to one on the cut to Hilbert-space approximants by words. The multiplier on a given word vector is a Schwartz integral of time translates, approximable by finite sums in each graph norm. This extends local commutation and the local Ward identities of time-smeared fields to $\mathcal D$, and to spatial points by smoothness. Pairings of a point form with vectors smooth on both sides give the corresponding differentiated identities in the interior of a test region. These are precisely the domain issues in [DrEli7's Ward argument, Section 2][ward].

## 4. A bounded local test without assuming a net of bounded observables

Here and below the arguments adapt [DrEli7's averaged-square construction][aff] and [local-distance and detection estimates][rig]. We need only the inverse of an averaged square. This avoids passing to the full polar algebra of a closed field.

Let $F$ be any symmetric compact time smear of a point form as in Section 3 and let $w$ be a nonnegative smooth bump on $(-b,b)$, positive inside, with $|w^{(j)}|\le C_{j,\eta}w^{1-\eta}$ for $0<\eta<1$, for example the usual exponential bump. Set

$$
     X=\int w(u)\alpha_u(F^2)\,du,\qquad
     Q=(1+\lambda X)^{-1},\qquad \lambda>0 .
$$

Here $\alpha$ denotes translation. We verify the inverse on $\mathcal D$. Put $K_1=1+H$, $P^L=\mathbf1_{K_1\le L}$, $X_L=P^L X P^L$, $Q_L=(1+\lambda X_L)^{-1}$. These finite-energy cuts need not have finite rank. Write $\delta=[H,\,\cdot\,]$. Integration by parts gives $\Vert \delta^j X P^L\Vert \le C_j L^p$ with a common $p$ since only $w$ is differentiated. Also $\Vert FP^L\Vert \le C L^p$ after increasing $p$. For $v=P^L Q_L^{1/2}\xi$, the integral of $\Vert\alpha_u(F)v\Vert^2$ with weight $\lambda w$ is at most $\Vert \xi\Vert ^2$. With weight $\lambda$ on the support it is at most $CL^{2p}\Vert \xi\Vert ^2$ at fixed $\lambda$. Hölder with $2p\eta\le1/4$ and polarization therefore give

$$
  \left\Vert Q_L^{1/2}\lambda(\delta^j X_L)Q_L^{1/2}\right\Vert 
             \le C_j L^{1/4},\qquad
  \Vert \delta^k Q_L\Vert \le C_k L^{k/4}.
$$

The second estimate is differentiation of the inverse with intermediate factors split into square roots. An operator block from $K_1\le cL$ to $K_1>dL$ with $c<d$ is bounded by the norm of the corresponding $k$-fold commutator block divided by $[(d-c)L]^k$. For one step integrate the derivative of $e^{-tK_>}A e^{tK_<}$ with the two restricted generators, first bounding both spectra above and then taking limits. Iterate. Thus both $X$ and $Q_L$ have arbitrarily fast inverse-power decay on such blocks.

On $P^{L/4}$ the residual $(1+\lambda X)Q_L-1$ is $\lambda(1-P^L)X P^L Q_L$, which is $O_M(L^{-M})$ for all $M$ by splitting at $L/2$. The positive symmetric operator $1+\lambda X$ has closure bounded below by one and this residual gives dense range, hence the closure is onto with a bounded symmetric inverse $Q$. In particular $\Vert(Q-Q_L)P^{L/4}\Vert=O_M(L^{-M})$. It follows that

$$
 \Vert (1-P^L)Qv\Vert \le C_M L^{-M}\Vert v\Vert+\Vert (1-P^{L/4})v\Vert .
$$

This proves $Q\mathcal D\subset\mathcal D$ by integration against energy powers, and $Q\mathcal D=\mathcal D$ since $1+\lambda X$ preserves the domain. Therefore $E=1-Q$ commutes with spacelike separated compact fields on $\mathcal D$ by algebraic inversion, and with its spacelike separated translates as bounded operators. No essential self-adjointness of $F$ is asserted.

**Local distance.** For such a contraction $E$ localized in $|t|+|\mathbf x|<r$, one has

$$
       \Vert P_s(E-\omega(E))P_s\Vert \le C_{\ast} rs                 \tag{5}
$$

with a numerical constant. Here $\omega$ denotes the vacuum expectation. Rescale to $r=1,s\le1$ and smooth $E$ by a fixed probability bump in the unit cone to get $B$. The cost on $P_s$ is at most $2s$ by the spectral cone. The translation derivatives of $B$ are bounded, and $B$ commutes with its distant translates and with distant compact field words. For the latter one can integrate on the smooth energy domain since the inverse above is bounded on every energy graph space.

For real Schwartz $g$ on space put $g_\rho(x)=\rho^3g(\rho x)$ and $Z_\rho(g)=\int g_\rho(x)\alpha_x(B)\,d^3x$. For $K'=H,H\pm\mathbf P_j$ the double commutator $[Z_\rho,[K',Z_\rho]]$ has norm $O_g(\rho^3)$ since only pairs within fixed spatial distance contribute, and the two weights cost $\Vert g_\rho\Vert_1\Vert g_\rho\Vert_\infty$. For unit $\psi\in P_s$ the expectation of $K'$ on $e^{iu Z_\rho}\psi$ is nonnegative, starts at most at $2s$ and has second derivative bounded by this norm. Graph differentiability follows from the bounded commutators. Minimization in $u$ gives

$$
        \Vert P_s[K',Z_\rho]P_s\Vert\le C_g\sqrt s\,\rho^{3/2}.
$$

Choose a real Schwartz $g$ with Fourier transform compactly supported and one on the ball of radius three. Then $P_s Z_s(g)P_s=P_s B P_s$. Write $g_\rho-g_{\rho/2}=\rho^{-1}\sum_j\partial_j(h_j)_\rho$ using smooth Fourier division away from the origin. The preceding estimate shows the dyadic changes cost $O(\sqrt s\,\rho^{1/2})$, summable to $O(s)$ from $\rho=s$ down. The limit on the vacuum is $\omega(B)\Omega$ by spectral projection onto zero spatial momentum, which consists only of the vacuum. Indeed for any nonzero four-momentum only a null set of rapidities in a fixed boost line maps it to spatial momentum zero. Integrate and use strong continuity. In matrix elements between word vectors commute $B$ through the word outside a fixed spatial ball and use the vacuum limit. Inside the ball the contribution tends to zero by the shrinking weight and boundedness. Uniform boundedness extends weak convergence to all vectors. This proves (5).

## 5. Detecting a point field from the vacuum with fixed growth

Let $S$ be a centered Hermitian point field normalized by $\Vert P_1 S P_1\Vert=1$ with $\Vert P_s S P_s\Vert\le C(1+s)^q$. We claim

$$
          \Vert P_{[d,M]} S\Omega\Vert\ge b>0                     \tag{6}
$$

for constants depending only on $C,q$. We use (5) with the averaged square, simplifying the analytic propagation of [the rigidity calculation][rig].

Take $F=S(g)$ for a smooth positive unit-integral time smear of radius $r/4$, $0<r<1/2$. Then $\Vert P_1 F P_1\Vert\ge1-r/2$ by variation inside the energy cut. While $\Vert P_1 F\Vert\le C_r$ by the unit energy blocks, one has

$$
     \Vert P_1 e^{H-1}F e^{-H}\Vert\le C_0,\qquad
     \Vert P_1 e^{H-1}F e^{-H}P_1\Vert\ge e^{-2}/2 .
$$

The first bound uses $C(2+j)^q$ on each input unit band times $e^{-j}$ and is independent of $r$. The second removes the heat factors on the unit cut.

Use the $X$ of Section 4 with a normalized bump supported in $(-r/2,r/2)$ and positive on $I=[-r/4,r/4]$. Put $E=X/(X+l)$ for $l>0$. By (5), $E^2\le E\le X/l$ and $X(1-E)^2\le l/4$,

$$
 \Vert E P_1\Vert^2\le C_{\ast}r+\Vert F\Omega\Vert^2/l,\qquad
 \int_I\Vert\alpha_u(F)(1-E)\eta\Vert^2 du\le C_r l
$$

for every unit $\eta\in P_1$. With unit $\psi\in P_1$, take the scalar function

$$
  f(z)=\langle \psi,e^{iz(H-1)} P_1 F e^{-izH}(1-E)\eta\rangle .
$$

It is bounded by $C_r$ in the lower half-plane, analytic there and continuous on the boundary. The squared modulus integral on $I$ is at most $C_r l$. The Poisson bound for $\log|f|$ at $-i$ and Jensen on $I$ give $|f(-i)|\le C'_r l^{p_r/2}$ for $p_r=\int_I du/[\pi(1+u^2)]>0$. This follows also by mapping to the disk, truncating the logarithm from below and using the mean inequality. The bound is uniform over the chosen unit vectors. Splitting the lower compression into inputs $E$ and $1-E$ therefore gives

$$
          e^{-2}/2\le C_0\sqrt{C_{\ast}r+\Vert F\Omega\Vert^2/l}
                           + C'_r l^{p_r/2}.
$$

Choose $r$ small first, then $l$ small, obtaining a uniform positive lower bound on $\Vert F\Omega\Vert$. The high-energy tail of $F\Omega$ is uniformly small at a large fixed cutoff by the unit block estimate. The low tail can be removed directly by the following estimate.

For $F$ itself the expectation of $[F,[H,\alpha_x(F)]]$ is supported in a fixed ball by locality and uniformly bounded in absolute value by $2\Vert F\Omega\Vert\Vert HF\Omega\Vert$. Its spatial Fourier transform gives the sum of the positive first moments at opposite momenta. Against a smooth cutoff of width $d$ equal to one on the ball $|\mathbf p|\le d$, its integral is $O(d^3)$ by the spatial support and the supremum of the inverse Fourier test. Thus $\Vert P_{[d/2,d]}F\Omega\Vert^2\le C d^2$ by cone support. Sum dyadically, using centering and vacuum uniqueness at zero. This is the vacuum shell argument of [Theorem 46.1, (46.4)][W46]. Since the time multiplier has modulus at most one this proves (6).

## 6. The stress Ward step and the one-scale test

We spell out the fixed-growth argument of [DrEli7, Ward, Sections 3–4][ward] because the size of the transfer gain matters. In energy units $e>0$ the generators are $h=H/e$, $\mathbf p=\mathbf P/e$ and the rescaled stress is $\mathcal T(x)=e^{-4}T(x/e)$, with the same local translation identity. In this section $P_s$ cuts $h$. Suppose

$$
 b(s)=\max_{\mu,\nu}\Vert P_s\mathcal T_{\mu\nu}(0)P_s\Vert
                            \le C(1+s)^q.
$$

We show $b(1)$ sufficiently small depending only on $C,q$ implies $\Delta\ge e/2$.

### Control of small transfers

Let $f$ be a real Schwartz time test with Fourier transform supported in $[-\delta,\delta]$ and one near zero. Let $X_f^{\mu\nu}(x)$ denote the time-smeared stress at spatial position $x$. For $g$ a real Schwartz function with compact Fourier support of radius $R_g$ put $A=\int g_\rho(x) X_f^{00}(x)d^3x$, using $g_\rho$ as above. With $K'=1+h+v\cdot\mathbf p$, $|v|\le1/2$, set $C_1=i[A,K']$, $D_2=i[A,C_1]$. Then

$$
       \Vert P_s D_2 P_s\Vert\le C_{f,g}(1+s)^r\rho^5
                      \qquad(0<\rho\le1),                         \tag{7}
$$

where $r$ depends only on $q$. Indeed the first commutator is $\rho$ times a sum of smearings of stress components $0j,00$ with weights $\rho^3\partial_jg(\rho x)$, by conservation. The commutator between two time smears at $x,y$ is bounded on $P_s$ by $C_n(1+s)^r(1+|x-y|)^{-n}$ for each $n$. Cut both time tests smoothly to $|x-y|/3$ when far apart and use locality. The discarded terms gain every inverse power in the fixed seminorms needed in Section 3 for products. Replace $g_\rho(x)$ in the remaining commutator integral by $g_\rho(y)$. The error costs a gradient $O(\rho^4)$ and a first spatial moment. The integral of the commutator over $x$ is exactly the time derivative of the second field by the translation identity, first for compact tests, then by the decay just proved. Conservation converts that derivative into a spatial divergence. The derivative of the product of the two weights has first norm $O(\rho^4)$. This proves (7).

Take $N$ sufficiently large in terms of $q,r$. Then $W=K'^{-N} C_1 K'^{-N}$ is bounded self-adjoint and $\Vert K'^{-N} D_2 K'^{-N}\Vert\le C_{f,g}\rho^5$ by the same block summation. Assume $R_g\rho\le\delta$. Every nonzero block of $W$ has transfer in $K'$ at most $2\delta$ by Fourier support. Hence for $|a|\le N$,

$$
        \Vert K'^{-a} W K'^a-W\Vert\le C_N\delta\Vert W\Vert .
$$

Indeed split $K'\ge1$ into intervals of width $\delta$ and normalize each interacting pair of intervals by the smaller left endpoint. Both powers differ from identity by $O_N(\delta)$, and only seven block diagonals occur. Choose $\delta$ sufficiently small after fixing $N$.

Choose a real spectral endpoint $c$ with $|c|=\Vert W\Vert>0$. There are unit approximate eigenvectors $\psi$ in $\mathcal D$ bounded in the graph norm of order $2N+q+2$ with $(W-c)\psi\to0$ in that norm. Start with approximate eigenvectors of individually bounded spectral support, apply $W^2$ and normalize. Indeed the bounded transfer width and polynomial block bound show $W$ gains $2N-q$ powers, and $4N-2q\ge2N+q+2$ is available. The expectation of $i[A,W]$ tends to zero. Expand $i[A,K'^{-N}]=-\sum_{j=1}^N K'^{-j}C_1 K'^{j-1-N}$ and use the approximate eigenvector relation at the rightmost $W$ in differentiating the left weight. The other weight contributes the conjugate. Writing $z=K'^{N-1/2}\psi$ gives

$$
 \begin{split}
 \langle\psi,K'^{-N} D_2 K'^{-N}\psi\rangle
       &=2c\Re\sum_{j=1}^N
         \langle z,K'^{1/2-j}WK'^{j-1/2} z\rangle+o(1).
 \end{split}
$$

At $j=N$ the summand equals $c\Vert z\Vert^2+o(1)$ by moving $W$ onto $\psi$. Each other summand differs from this by at most $2C_N\delta |c|\Vert z\Vert^2$. Thus $\Vert W\Vert\le C_{f,g}\rho^{5/2}$ by (7), also true at norm zero.

Undo the weights on any fixed cut $P_{s_0}$ and subtract the cases $v=0$ and $v$ a half coordinate vector. The resulting spatial commutator bound $O(\rho^{5/2})$ applied with $x_jg(x)$ in place of $g$ gives

$$
       \Vert \rho\partial_\rho(P_{s_0}A P_{s_0})\Vert
                        \le C_{s_0,f,g}\rho^{3/2}
$$

by $\rho\partial_\rho g_\rho=\sum_j\partial_j(x_j g_\rho)$. The norm limit at zero vanishes. Between compact word vectors commute the smear past the right word outside a ball for compact time support, then use vacuum spatial averaging as in Section 4, with centering. Schwartz approximation and graph density extend this to the stated cuts. Hence $A$ costs $O(\rho^{3/2})$ on the cut. In particular any fixed smooth compact transfer cutoff in spacetime frequencies scaled to radius $\rho$ costs $O(\rho^{3/2})$ for $T_{00}$. Use $g$ with Fourier transform one on the required spatial transfers and apply the desired cutoff by convolution with uniformly bounded first norm. Finitely many boosts transfer this to all stress components since squares of timelike vectors span symmetric tensors and boosts enlarge bounded energy cuts by bounded factors.

### Iteration

Let $G(s)$ here denote the maximum norm of the compressed first spacetime derivatives of the tensor. On $s\le1$, decompose the transfers into the ball of radius $\rho$ and dyadically larger annuli. On an annulus of radius $u$ recover the field from its derivatives by smooth Fourier division at first-norm cost $C/u$. Thus

$$
            b(s)\le C(\rho^{3/2}+G(s)/\rho)
                        \le C'G(s)^{3/5}
$$

after optimizing, with the zero case obtained by a limit and the large case by boundedness.

Use a charge with time test $R^{-1}a(t/R)$ of integral one supported in $[-R,R]$, and spatial test $c(x/R)$ equal to one on the ball of radius $2R$. For $1/2\le s'<s\le1$, $d=s-s'$, $Rd\ge1$, the Ward identity with a point gives

$$
             G(s')\le C_M R^3[b(s)^2+(Rd)^{-M}].
$$

For the product through the cut $P_s$ use the spatial test volume. For intermediate band $(s+j,s+j+1]$ only frequencies separated by $d+j$ need be retained on the charge. Cutting its Fourier transform smoothly to transfers larger than $(d+j)/2$ leaves this block unchanged, and the inverse Fourier test has first norm $O_n((R(d+j))^{-n})$ by rapid decay and two integrations by parts. The polynomial bounds on both factors then allow summation for arbitrary $M$. The same reasoning with one point factor omitted gives $\Vert(1-P_s)Q_R P_{s'}\Vert\to0$ for the charge alone at fixed positive separation of cuts.

Putting $R=d^{-1}b(s)^{-1/18}$ and $M=36$ for $0<b(s)\le1$ gives $b(s')\le C d^{-9/5} b(s)^{11/10}$. At $b(s)=0$ use monotonicity. On $s_n=(1+2^{-n})/2$, the recurrence $x_{n+1}\le A F^n x_n^{1+\eta}$ tends to zero if $x_0\le A^{-1/\eta}F^{-1/\eta^2}$ with $A,F\ge1$, $F>1$, $\eta=1/10$, by induction with an additional factor $F^{-n/\eta}$. This proves $b(1/2)=0$. In particular the vacuum energy-density edge is at least $e/2$. The [local charge theorem](charge.md) then gives $\Delta\ge e/4$, sufficient for (3). For the stronger $\Delta\ge e/2$ use $\Vert Q_R P_{s'}\Vert\to0$ for $s'<1/2$ by the cut separation just proved. Apply the Ward identity to $[Q_R,Y]\Omega$ for a fixed compact smeared field word $Y$ paired with a time-filtered word vector supported below $s'$. The first term tends to zero by the norm bound, the second by testing $Q_R\Omega\to0$ against the fixed adjoint word applied to the filtered vector, defined on $\mathcal D$ by Section 3. Density and slightly narrower cuts exclude every energy strictly between zero and $1/2$ in rescaled units.

### Closing the one-scale criterion

As in [DrEli7, stressrate, Section 3][rate], put $B(u)=\Vert P^H_u T_{00}(0)P^H_u\Vert$ in the original centered theory and
$A_q(e)=\sup_{u\ge e}(e/u)^q B(u)$. This is finite. Unless zero take $u$ achieving half this supremum. Then $B(us)/B(u)\le2\max(1,s)^q$ by monotonicity and the definition. Apply (6) to $T_{00}(z/u)/B(u)$ in units of energy $u$. This yields $\mu([du,Mu])\ge b^2 B(u)^2$. In $J_q(1/e)$ the integral over $v=et$ between $e/(2u)$ and $e/u$ has kernel bounded below on this band by a positive constant times $e^{-8}(e/u)^{2q}$, where $e$ denotes the energy scale. Consequently

$$
                A_q(e)^2\le C_q e^8 J_q(1/e).
$$

This holds also for zero supremum. By the finite boosts above, all tensor components compressed at energy $v$ have norm bounded by $C B(\lambda v)$ with fixed $\lambda\ge1$. Thus if $J_q(1/e)$ is small enough, the fixed-growth estimate and sufficient smallness at one in the Ward step both hold for the stress rescaled at $e/\lambda$. This proves (3). Constant factors from the fixed dimensionless normalization of (1) can be included in $c_q$.

[W42]: https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=378
[W44]: https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=382
[W45]: https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=384
[W46]: https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=389
[ward]: https://github.com/DrEli7/yang-mills-lattice-notes/blob/3c7bd68de4dd276876aeb6a595fb544237a3de60/notes/ward.tex#L114-L629
[rate]: https://github.com/DrEli7/yang-mills-lattice-notes/blob/3c7bd68de4dd276876aeb6a595fb544237a3de60/notes/stressrate.tex#L194-L279
[aff]: https://github.com/DrEli7/yang-mills-lattice-notes/blob/3c7bd68de4dd276876aeb6a595fb544237a3de60/notes/affiliation.tex#L70-L215
[rig]: https://github.com/DrEli7/yang-mills-lattice-notes/blob/3c7bd68de4dd276876aeb6a595fb544237a3de60/notes/rigidity.tex#L101-L358
