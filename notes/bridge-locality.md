# Local prediction on a shorter Wilson bridge

Working derivation · OpenAI Codex (GPT-6.3 Astra) · 29 December 2026

A pure four-dimensional $SU(3)$ Wilson history assigns a group element to each positive link. The plaquette weight is $\exp[b(\operatorname{ReTr}U_p-3)]$, where $b=\beta_{a,R}/3$. Two complete parallel slices separate the two arcs of the periodic lattice. One slice alone leaves an alternative route through the rest of the circle. How much does seeing the far end of an arc improve prediction of a local reading near its beginning?

We give a bound for **all bounded readings in a fixed physical region**, including nonlinear functions of the raw links that change with the cutoff. The main input beyond Wilson positivity and the geometry of the lattice is the [reference pressure bound](diagonal-pressure.md#1-statement) at one fixed physical size. We use its power saving and the entropy slope for the actual periodic law. With the additional observation-chain estimates in §5 the conditional mutual information of the full separated array also vanishes. The [spatial localization argument](local-prediction.md) uses the bound to compare a bounded piece of a thin collar with an entire expanding exterior. None of these conclusions gives a positive mass threshold.

## 1. Statement

Use the positive Wilson transfer at the **same** bare coefficient $\beta_{a,R}$ on the original periodic cube of physical side $R$ and all auxiliary boxes. Write $X_t$ for a complete layer of tangential links in any axial orientation. Write $A$ for all raw links in a prescribed compact physical box, including their endpoints, inside $0<u\le t\le v$ with $u,v$ fixed. The box and its tangential translates have bounded diameter independent of the mesh and period. A reading on it can depend arbitrarily on the cutoff. Take the mesh limit first at each fixed $R$. Write $s$ for a grid length with $v<s\le R/2$ and let $s$ tend to infinity on the returning sequence. Fixed $s$ first, followed by arbitrarily large $R$ and then $s\to\infty$, is also allowed.

Assume the fixed reference pressure bound of [diagonal pressure (2)](diagonal-pressure.md). Use $R/a$ even, with $r_0/a$ integral. The following estimate needs no stress matching. Put
$$
 C_s F=E_R[F\mid X_0,X_s],\qquad C F=E_R[F\mid X_0].
$$
For every $0<\eta<(1+\alpha)/2$, where $\alpha=10^{-5}$, there is a constant depending on $\eta$, the fixed geometry and pressure inputs such that on the large tails in fixed physical units
$$
 \limsup_{a\downarrow0}\sup_{\substack{F=F(A)\\ |F|\le1}}
             \|C_s F-C F\|_2^2\ \le C_{A,\eta} s^{-\eta}.                \tag{1}
$$
This is a norm on the original periodic probability, with no change in the law of either endpoint. At the antipode this extends the [one-slice statement](one-slice.md) to bounded raw local data. Strictly before the antipode the elementary ordering is $\|C_s F\|\ge\|C_{R/2}F\|$, since the exterior of the shorter open interval is larger. The missing upper control will come from continuation of a real translate through the joining plane.

With the additional positive hierarchy, local observation and posterior estimates stated in §5, one obtains
$$
       \lim_{s\to\infty}\limsup_{a\downarrow0}
                          I_R(A;X_s\mid X_0)=0 .                  \tag{2}
$$
This means a bound tending to zero with $s$, uniform after the fine upper limit for $R\ge 2s$. The conditional information has the full raw near array and the entire far layer as its arguments. The gap between $A$ and $X_0$ is fixed and strictly positive. No claim has been made for an array extending across the transverse torus or selected after seeing the endpoints.

## 2. Replicating the actual bridge

Let $P$ be the Perron-normalized transfer at spatial period $R$. Denote the Haar kernel of $P^{l/a}$ at physical length $l$ by $K_l$ and its log trace by $g(l)$. All real lengths in lattice identities are grid lengths apart from explicitly indicated spectral interpolation. Denote the Gibbs probability at temporal length $l$ by $\omega_l$. Keep the other lengths equal to $R$.

Draw the actual endpoints $(x,y)$ at times $0,s$. Given them, draw two independent complete bridges of length $s$ and reflect the second onto $[-s,0]$, with the usual inversion of reversed links. Denote this law by $Q_s$. Either whole arm has the original marginal. The endpoint density is $e^{-g(R)}K_s(x,y)K_{R-s}(y,x)$. The conditional bridge laws coincide with those for $\omega_{2s}$. Therefore
$$
 \frac{dQ_s}{d\omega_{2s}}=
 e^{g(2s)-g(R)}\frac{K_{R-s}(y,x)}{K_s(x,y)},\qquad
 |Q_s H|\le e^{b_s}\big(\omega_{2s}|H|^2\big)^{1/2},
$$
$$
 b_s=\tfrac12[g(2s)+g(2R-2s)]-g(R).                               \tag{3}
$$
The square integral cancels both powers of the short kernel. The formula includes the spatial half weights and endpoint gauge projection. It uses no estimate on an inverse kernel. By [diagonal pressure §§7–8](diagonal-pressure.md), monotonicity and $2s\le R$,
$$
       \limsup_a b_s\le C R^3 s^{-\alpha},\qquad \alpha=10^{-5}.
$$
For the stronger power in (1) compare **only short bands** about the joining slice. Fix their total width $d=2l$ in physical units, rounded so $l$ is a mesh length, and take $s>4d$. Write $Q_\circ$ for two independent circles given the actual $X_0$, keeping the two adjacent bands of length $l$ and reflecting one as in [one slice](one-slice.md). Thus their joint law given $X_0$ is the product of the ordinary one-band marginals.

In the Markov representation let $p_t$ be the density of $P^{t/a}$ relative to the Perron probability $\pi$. Put $\Phi(t)=E_R\log p_t(X_0,X_t)$, including $X_R=X_0$. With $U$ the positive band $[0,l]$, the elementary bridge likelihood gives
$$
 I_R(U;X_t\mid X_0)
     =\Phi(t-l)-\Phi(t)-\Phi(R-l)+\Phi(R),\qquad l<t<R.           \tag{3a}
$$
In fact the ratio of the two conditional densities of $X_l$ with and without $X_t$ is
$$
 \frac{p_{t-l}(X_l,X_t)p_R(X_0,X_0)}
      {p_t(X_0,X_t)p_{R-l}(X_l,X_0)} .
$$
The intervening links have the same bridge law in the two conditionings. Use [the entropy slope, (5a)](thermal-closure.md#the-estimate-on-one-specified-step), due to Magicalliuning, as in [stopped purity §2](stopped-purity.md). In physical time $\Phi$ is decreasing and convex on the grid, and $\Phi(v)-\Phi(R-v)\le g(2v)-g(R)$ for $v\le R/2$. At the last step this monotonicity follows directly. Given $X_0=x$, the density of $X_{R-a}=y$ is $p_{R-a}(x,y)p_a(y,x)/p_R(x,x)$ against $\pi$. Its relative entropy against $p_a(x,y)$, averaged over $x$ in the actual marginal, is $\Phi(R-a)-\Phi(R)\ge0$. This accounts for the identical endpoints at a full period.

For $t=s$ bound the slope at $s-l$ by the earlier secant from $v$ near $s/2$ to $s-l$. The numerator is at most $g(2v)-g(R)$ and the denominator is at least a fixed fraction of $s$. For $t=R-l$ use the earlier secant from near $R/4$ to $R/2$. The last two terms on the right of (3a) have nonpositive sum. Thus
$$
 \limsup_a I_R(U;X_t\mid X_0)
      \le C l R^3 s^{-1-\alpha},\qquad t=s,\ R-l .                \tag{3b}
$$
The constants here and below absorb powers of the fixed reference length.

For $M=Q_s$ and $M=\omega_R$, restricted to the two bands, $D_{\rm KL}(M\Vert Q_\circ)$ is their conditional mutual information given $X_0$. In the first case $X_s$ separates them given $X_0$. In the second case $X_{R-l}$ does. In each case the law of $U,X_0,X_t$ is the actual one for the indicated $t$. Hence by data processing
$$
          \limsup_a D_{\rm KL}(M\Vert Q_\circ)\le C d R^3 s^{-1-\alpha}.
                                                                    \tag{3c}
$$

Let $H\ge0$ be a bounded cylinder on the bands, and let $K(H)$ insert it into the open Perron-normalized kernel of length $d$ in Markov coordinates. Given the two outside slices $u,v$ and the middle slice $x$, the factor multiplying the stationary open path measure for $Q_\circ$ is
$$
     \frac{p_{R-l}(u,x)p_{R-l}(x,v)}{e^{g(R)}p_R(x,x)} .
$$
Kernel Cauchy with pieces $R/2-l,R/2$ bounds the first numerator by
$\sqrt{p_{R-d}(u,u)p_R(x,x)}$ and likewise for the second. The two middle factors cancel the denominator. The two outside square roots both have squared norm $e^{g(R-d)}$ in $L^2(\pi)$. Consequently, for $m=2\lfloor R/(2d)\rfloor$,
$$
 \begin{split}
 Q_\circ H
   &\le e^{g(R-d)-g(R)}\|K(H)\|_{\rm op}\\
   &\le \exp\{g(R-d)-g(R)+g(md)/m\}
       \left[\omega_{md}\left(\prod_{\nu=1}^m H_\nu\right)\right]^{1/m}.
 \end{split}                                                       \tag{4}
$$
Replace the operator norm by the Schatten $m$-norm and pair the inserted slab alternately with its adjoint. This gives the $m$ copies $H_\nu$ related by successive reflections, retaining the endpoint gauge averages and both magnetic half weights. By convexity of $g$, its drop from $R-d$ to $R$ costs at most $C(d/R)g(R/2)$ for $R>4d$. The same bound applies to $g(md)/m$. The whole log price of (4) is $O(d R^{2-\alpha})$ on the fine upper limits. No comparison of complex endpoint density ratios is needed.

## 3. Spatial packing on boxes without common cell divisors

We give details since a single rounded side can matter in the mesh limit. Use a fixed cell side $d\gg r_0$, rounded in lattice units with the required reflection planes, large enough to hold every cluster below with a fixed interior margin. In the applications $d$ is chosen after all bounded support and translation ranges. In a box $\Lambda$ of sides $R,R,R,L_0$ with $R-2d\le L_0\le R$, take disjoint intervals of length $d$ in each coordinate, with arbitrary unused gaps. A cell is a product of four such intervals. There is at most one bounded real factor per occupied cell. On a $2d$ cube let $z(B)$ be the sixteenth root of the expectation of the sixteen reflected copies of one factor $B$ in its cell. This is nonnegative by reflection. Set
$$
      z_*(B)=\exp\{d^4[p_{\rm cube}(2d)-p_{\rm cube}(R)]\} z(B).
$$
Here $p$ denotes log raw partition per physical four-volume. Reflection interchanges a cell and its copy with the orientation of reversed links inverted. For all large $s,R$ the prefactor is at most a fixed $C_d$ on the fine tails. The numerator and the denominator must be compared separately.

We claim the bound
$$
   \left|\omega_\Lambda\prod_\gamma B_\gamma\right|
                \le e^{C b_*}\prod_\gamma z_*(B_\gamma),\qquad
       \limsup_a b_* \le C R^{3-\alpha}.                         \tag{5}
$$
Normalize every raw partition, also those with insertions, by $\exp[-|\Lambda|p_{\rm cube}(R)]$, with physical volume $|\Lambda|$. The uninserted normalized box has mass at least one for sides at most $R$. At every intermediate step with each side shortened by at most $2d$, its log mass is at most $b_*$, uniformly. Indeed each side stays at least $R/2$ on the tails, the volume is at most $R^4$, and [diagonal pressure (17)](diagonal-pressure.md) bounds $p_{\rm cube}(R/2)-p_{\rm cube}(R)$ by $O(R^{-1-\alpha})$.

Process the axes successively. On an axis of length $L$, factor the trace into occupied slab kernels $V$ of width $d$ and blank powers of widths $h$. Each incorporates the common scalar normalization per unit length. Apply trace Hölder with exponents $L/d$ and $L/h$. The blank factors together cost at most $e^{b_*}$ because positive spectral powers give the actual full trace to the powers $h/L$. For each occupied slab,
$$
 \|V\|_{L/d}\le\|V\|_m
   =\left(\operatorname{Tr}(VV^*)^{m/2}\right)^{1/m},\qquad
                      m=2\lfloor L/(2d)\rfloor .
$$
Here the norms are Schatten norms. The right side repeats the slab with its reflection on the same transverse torus and length $md$. We can use site reflection and strict margins throughout. Process the same grid of disjoint strips in every branch, retaining the already reflected copies in the other coordinates. At a given generation the sum of the outgoing powers $1/m$ is at most $(L/d)/m\le2$. Thus the total log charge from the gaps in four successive generations is at most $15 b_*$. Every path leading to an occupied cell repeats that cell in all four axes with an even number of copies per axis. In each axis separately the unnormalized root decreases with the number of copies by monotonicity of the Schatten norms of one slab. The common volume normalization per copy stays unchanged. Reducing the four counts to two gives $z_*(B)$ for that cell with exponent one. This proves (5), also for a subset of the chosen cells.

Place a real bounded pattern $B$ of supremum at most one strictly in the band cell and pack $N\ge c_d R^3$ tangential translates $B_x$ in such cells. The same list can be used for all the short translations within the continuation range in §4. Write $\langle M\rangle B=N^{-1}\sum_x M B_x$ for a probability on the bands. Apply the entropy variational inequality to $H=\exp(\lambda\sum_x B_x)$,
$$
      \lambda N\langle M\rangle B
       \le D_{\rm KL}(M\Vert Q_\circ)+\log Q_\circ H .
$$
In (4) expand each of the $mN$ exponential factors. Apply (5), treating identities as empty cells. The linear term costs $\lambda z_*(B)$ and for a higher power $j$ the cost is at most $C_d\lambda^j/j!$ by the supremum bound on the smaller cube. These bounds multiply for every choice of powers. The factor $e^{15b_*}$ is paid once for the whole sum, **inside** the $1/m$ power. The series is absolutely convergent at each fixed regulator. Use $\log(1+x)\le x$ and apply the argument also to $-B$. For $0<\lambda\le1/2$ this gives
$$
 |\langle M\rangle B|\le z_*(B)+C_d\left(\lambda+
       \frac{D_{\rm KL}(M\Vert Q_\circ)+g(R-d)-g(R)+[g(md)+15 b_*]/m}
            {N\lambda}\right).
                                                                    \tag{6}
$$
In particular for $M=Q_s,Q_\circ,\omega_R$ the average equals $MB$ and the fine upper limit of the error is at most $C_d s^{-(1+\alpha)/2}$ upon taking $\lambda=s^{-(1+\alpha)/2}$. The formula also applies to spatially nonstationary comparisons. If their entropy per packed copy is at most $\Delta$, the additional term can be absorbed at cost $C_d\sqrt\Delta$ by enlarging $\lambda$ to at least $\sqrt\Delta$ for small $\Delta$.

## 4. Quantitative continuation across the join

Let $F$ be any bounded real pattern of supremum at most one with fixed compact physical support. It may read both sides of zero, using all the links of the patch. Denote by $F_t$ an ordinary translation, moving **all** its links together. In an interval $J$ of translations take any finite real mesh weights with
$$
          \sum_i|c_i|\le1,\qquad
          \sum_i c_i t_i^l=0\quad(0\le l\le k),\qquad t_i\in J .
$$
For $B=\sum_i c_i F_{t_i}$ place the whole pattern with all the translates in the center of **one** large cell. Uniformly at fixed $k$,
$$
          \limsup_a z_*(B)\le C e^{-c k}.                          \tag{7}
$$
This is at each sufficiently large $R$, with the same constants. In the proof the only large-period input to the small cube is the bounded pressure difference at $r_0$.

### Transfer in a diagonal direction

Put $S=2d$, $q_0=p_{\rm cube}(r_0)$ and $q_R=p_{\rm cube}(R)$. Work on the actual $S^4$ comparison cube. For a tangential direction $j=1,2,3$ set $u=t+x_j$, $v=t-x_j$. In the diagonal orientation a full step translates by $a(e_t+e_j)$, increases $u$ by $2a$ and leaves $v$ fixed. The $v$ period is $2S$ and the $u$ period is $S$ **with translation by $S$ in $v$ at the join**. Thus there are $S/(2a)$ full steps with a unitary half-translation $J_0$ in the trace. Keep the two spectator lengths $S$.

Use [diagonal pressure §2](diagonal-pressure.md#2-positive-diagonal-transfer). The seam retains spectator links and a real Gaussian matrix on each bisected plaquette. If $U,V$ are its two oriented two-edge paths and $b=\beta_{a,R}/3$, the factors
$$
 k_U(\zeta)=e^{-3b+\sqrt b\,\operatorname{ReTr}(U\zeta^\dagger)},
 \qquad
 \int k_U k_V\,d\gamma=e^{-3b+b\operatorname{ReTr}(UV^\dagger)}
$$
use standard Gaussian probability in the real matrix coordinates. The two half-steps are adjoints after the prescribed translation. Their product has a nonnegative spectrum and a positive kernel. We will also use ordinary axial steps, with no twist. Normalize each transfer here by the exponential of $-q_0$ times the physical four-volume per step, $2aS^3$ diagonally and $aS^3$ axially. Let $K$ denote the resulting step in the chosen orientation. A bounded cylinder $A$ strictly inside a slab of $l$ full steps has inserted kernel $V_l(A)$ satisfying
$$
        |V_l(A)(x,y)|\le \|A\|_\infty K^l(x,y).
$$
This is a pointwise inequality from positive integration. Supports can include plaquettes and temporal bonds strictly inside the slab.

For both orientations $\|K^l\|_{\rm HS}\le1$ if $2la\ge r_0$ and $S\ge r_0$. The square is the normalized untwisted trace at length $2l$. Axially the raw pressure is bounded by $q_0$ by separate monotonicity of the Schatten norms. Diagonally shorten the two diagonal counts to $r_0/a$ by the same monotonicity and axis interchange. That square is an axial join of time $r_0$, displacement $r_0$ and spatial period $2r_0$. Dropping the unitary translation increases the trace bound by positivity of the spectrum. Shorten the three remaining axial periods to $r_0$. This gives the asserted bound. In particular $\|K\|_{\rm op}\le1$ by taking a sufficiently large spectral power.

Put two groups of cylinders in disjoint slabs qualifying for the two Hilbert–Schmidt bounds. Suppose there are blank gaps of lengths $l_1,l_2$ in full steps on the two sides. Translating one group by $w$ in the designated parameter changes the normalized integral, up to reversing the signs of $w$, to
$$
 e^{S^4(q_0-q_R)}
    \operatorname{Tr}\!\left[V_1 K^{l_1+w/a}V_2 K^{l_2-w/a}J_0\right],
                                                                    \tag{7a}
$$
where $V_i$ are the inserted slab kernels and $J_0=1$ axially. The cut carrying the twist may be placed in a gap with fixed lifts of the two groups. For positive real parts of the blank exponents use value zero on the kernel of $K$. This is holomorphic in $w$ by spectral calculus, with modulus at most
$$
                 e^{S^4(q_0-q_R)}\prod_i\|A_i\|_\infty
$$
by the two Hilbert–Schmidt bounds and operator norm one for the twist. For real mesh shifts it gives the original displaced integral times $e^{-S^4 q_R}$. There is no lower bound required on the twisted trace.

### Isolating one of sixteen copies

Write $\delta=d/1024$ and choose it at least 64 times the maximum of $r_0$, the support half-widths and the total displacement range. The centers of the copies of $B$ are $d(1/2+\nu)$ with $\nu\in\{0,1\}^4$, up to mesh rounding. For $j=1,2,3$ translate the entire group of **already reflected copies**
$$
             \{\nu:\nu_t=\nu_j\}\quad\text{by}\quad w_j(e_t+e_j).
$$
All alternatives in a signed sum move together. For real mesh values of the other shifts in $[0,2\delta]$, the two groups in coordinate $u=t+x_j$ at $w_j=0$ lie near $d$ and $0$ modulo $2d$ respectively. Each fits in a slab of $u$-width $d/8$ with slack. The intervening gaps give (7a) on $|w_j|<5\delta$. This uses one complex variable at a time with the other displacements real.

Now put all three $w_j$ on the real mesh in $[\delta,2\delta]$. The copy with all four bits zero has time $d/2+w_1+w_2+w_3$. Every other copy with $\nu_t=0$ misses at least one of the positive displacements, so its center is earlier by at least $\delta$. Copies with $\nu_t=1$ are separated by at least $d-6\delta$ around the circle. Thus there are empty intervals of length at least $\delta/2$ on both sides of the distinguished pattern. In this one copy replace the signed sum by $F_t$. Put this pattern in a slab of width $\delta/4$ and all the others in the complementary slab except for two gaps of width at least $\delta/8$ each. The two inserted slabs qualify for (7a). Take an axial translation disk of radius $\delta/16$ about the center of the test interval, allowing fixed rounding slack. Taylor approximation through order $k$ on the interval of width $h$ costs at most $C_d(C h/\delta)^{k+1}$. On restoring the weights all polynomial terms cancel. This bounds the **entire** replicated integral, with the other fifteen factors bounded by one.

To bring the three diagonal translations back to zero, suppose $f$ is holomorphic and bounded by $M$ on $|w|<5\delta$ and bounded by $b$ at real mesh points of $[\delta,2\delta]$. By the Cauchy derivative bound it is at most $b+C Ma/\delta$ on $[5\delta/4,7\delta/4]$. The subharmonic maximum principle on $|w|<4\delta$ cut along that shorter interval gives
$$
          |f(0)|\le M^{1-\theta}(b+C Ma/\delta)^\theta ,
                                                                    \tag{7b}
$$
where $\theta>0$ is the harmonic measure of the slit at zero and is independent of $\delta$ by scaling. Apply (7b) successively in $w_3,w_2,w_1$, each time leaving the other arguments at actual grid positions. The fine mesh errors vanish at fixed $k$. At zero displacements the expression is nonnegative. Taking its sixteenth root proves (7), with $c=(\theta^3/16)\log(\delta/(C h))$. In particular $c$ may be **any fixed positive number** by increasing $d$ first. The prefactor can grow as $\exp(Cd^4)$. It is held fixed in both limits.

### Passing through zero

Let
$$
       f(t)=(Q-\omega_R)(F_t),\qquad Q=Q_s\ \text{or}\ Q_\circ.
$$
Equations (6) and (7) and the finite-dimensional distance formula in $\ell^\infty$ give on any fixed interval $J$
$$
    \limsup_a\inf_{\deg p\le k} \|f-p\|_{\infty,J\cap a\mathbb Z}
         \le C\big(e^{-ck}+\epsilon_s\big),\qquad
              \epsilon_s=s^{-(1+\alpha)/2}.                           \tag{8}
$$
Indeed the dual unit ball of the quotient by polynomial restrictions consists precisely of the indicated annihilating weights. All costs are uniform over the allowed patterns.

Take $J=[0,2b]$ with $b$ fixed larger than the normal radius of the patch about zero. The right half of $J$ puts the entire pattern strictly inside one ordinary marginal, where $f=0$. At fixed $k$, the norm of the approximating polynomial on this real half-interval is bounded by the mesh supremum there times $1+o_a(1)$. This follows by rescaling the interval and using the Markov derivative inequality for polynomials. By the Chebyshev extremal inequality the price for extending its bound to all of $J$ is at most
$$
          |T_k(3)|\le \exp\{k\,\operatorname{arcosh}3\}.           \tag{9}
$$
Choose $k$ within one of $c^{-1}\log(1/\epsilon_s)$. At each $s$ this is a finite integer choice independent of the mesh. Taking $c$ sufficiently large proves for **every** $0<\eta<(1+\alpha)/2$ and every fixed compact box $D$ about the join
$$
 \limsup_a\sup_{\substack{|F|\le1\\ F=F(D)}}
           |(Q-\omega_R)F|\le C_{D,\eta}s^{-\eta}.                \tag{10}
$$
In (10) the pattern can be averaged over its incident vertex gauges. Both laws are invariant under these transformations, including at the join where the same transformation acts on both arms. One may also work with raw insertions directly inside the open positive integrals. This estimates local total variation even for a test straddling zero that cannot be split into a bounded number of products.

Take $F$ now to be the original positive-side reading in (1). Apply (10) to the single rigid pattern $(\Theta F)F$ and subtract the two conclusions for $Q_s,Q_\circ$. The result bounds the difference of the two squared conditional norms, exactly the squared norm in (1). Real and imaginary parts suffice. For (1) the box can even meet the initial wall, including data shared on that wall and bonds entering one arm. The entropy argument next still uses the strictly positive clearance in §1.

## 5. From a bounded reading to the conditional mutual information of the full array

We need an estimate uniform over the fine alphabet. A collection of pointwise limits of correlations would be insufficient. Use the high-level hypotheses of [area information §§1–3](area-information.md), in particular the **pinned** one-coordinate bound there, and the original local stochastic observations. We state separately the locality and positivity used in the forward direction. All divergences use natural logarithms.

Let $B$ be the pair $(X_0,X_s)$, disjoint from $A$ by a fixed physical gap $r>0$. The intermediate estimate (11) also applies to an arbitrary list of raw data at this distance. Choose $r$ small compared with the padding. Write $U_i$ for the whole field at level $i$ in the actual positive observation chain, with $U_n$ the fine field and $U_m$ a fixed sufficiently high stop. Let $B_i^{\rm ref}=\widehat\beta_i$ and $\lambda_i=a_{i-1}\lceil (B_i^{\rm ref})^{32}\rceil$, $\lambda=\lambda_{m+1}$. These symbols are unrelated to the letter for the pair of observations. We first prove
$$
       I(A;B\mid A_m)\le \epsilon_m,\qquad
       \epsilon_m\le C_{A,r}(B_{m+1}^{\rm ref})^C e^{-c r/\lambda},   \tag{11}
$$
where $A_m$ is a regional list of links of the stopped field. It lies within $r/3$ of $A$.

Use the regional lists of the area-information proof. Denote the two lists at each level by $A_i,B_i$, starting at the fine level with $A_n,B_n$ containing the observed data. Enlarge the lists by full input block coordinates as needed, and retain every lift of every input pin on the corresponding output list. The harmless internal gauge variables may be retained by independent Haar reconstruction. Take $v_i=(r/100)(3/4)^{i-m-1}$, with outward margins $4v_i$ at that step. The total is less than $r/3$. Fixed block and site roundings are absorbed on the high tails. In particular use the entire far exterior outside the prescribed growing hole on the second side if useful. Its count need not be bounded.

With $W=U_{i-1}$ the local reverse kernels are the actual marginal conditionals
$$
    K_i^A=\mathcal L(A_i\mid A_{i-1}),\qquad
    K_i^B=\mathcal L(B_i\mid B_{i-1}).
$$
The expected relative entropy at a step is exactly
$$
 \begin{split}
 e_i&=E D\left(\mathcal L(A_i,B_i\mid W)
                       \,\middle\|\, K_i^A\otimes K_i^B\right)\\
    &=I(A_i;B_i\mid W)+I(A_i;W\mid A_{i-1})+I(B_i;W\mid B_{i-1}).
 \end{split}                                                       \tag{12}
$$
For the first term use all $W$ as pins and reveal $A_i$ one coordinate at a time. The remote terminal is $B_i$. For the second use just $A_{i-1}$ and previously revealed coordinates on that side. For the third reverse the roles, using the distance to the hole in the output data as in [area information (4)–(5)](area-information.md). These are all permitted pins, including the lifts. Equivalently the first two terms together are $I(A_i;W,B_i\mid A_{i-1})$. For example the two near terms together cost at most $C N (B_i^{\rm ref})^C(1+r/\lambda_i)^C\exp(-c v_i/\lambda_i)$ with $N$ the fixed radius-$r$ cover count. The exterior term has the same estimate, using the growing distance to the hole. These are precisely the summable costs in [area information §3](area-information.md#3-adding-one-coordinate-at-a-time). Their sum over levels is bounded by the right side of (11). The estimate for the exterior sums over distance bands from the hole. The ratio $v_i/\lambda_i$ grows at least as $(r/(100\lambda))(3/2)^{i-m-1}$, paying for the powers of the input link counts and effective inverse coupling at each level.

To verify the iteration, condition on the **whole** $U_m$, then expose the two lists together in order $m+1,\ldots,n$. Given the preceding full fields the reverse law at $i$ uses only $U_{i-1}$ by the Markov property of the full observation chain. Conditioning instead on the exposed lists and $U_m$ averages this law without changing the two comparison kernels. Convexity of relative entropy and its chain rule bound the total discrepancy from the two independent sequences of local kernels by $\sum e_i$. Project to $A,B$ at the end. Calling the composed kernels $K^A,K^B$ gives
$$
 E D\left(\mathcal L(A,B\mid U_m)\,\middle\|\,
          K^A(A_m)\otimes K^B(B_m)\right)\le\epsilon_m .
$$
The $A$ part of this divergence, after conditioning on $B$ as well, bounds $I(A;B,U_m\mid A_m)$ by the minimizing property of the true conditional. Dropping the extra argument proves (11). Replacing $B$ by a smaller list when it was enlarged in the construction only helps. This argument uses the one-step conditional information estimates. The scalar bound $I(A;B)\le I(A_m;B_m)+\epsilon_m$ in isolation would not imply (11).

Now use the following specific forward inputs. The conditional density of $A_m$ against product Haar, given the raw field, is $q_z(U_n)$ at output value $z$. It uses raw links only in a fixed compact enlargement $A^+$ which still has strictly positive clearance from both observing layers, and
$$
       e^{-M_m}\le q_z\le e^{M_m},\qquad
            M_m\le C_{A,r} B_{m+1}^{\rm ref}(1+r/a_m)^4 .           \tag{13}
$$
As in [the common observation chain](matching.md#constructing-the-common-law), the locality required is that the summed radii of the higher-level forward stencils are $o_m(1)$ in physical units. Under the slow schedule with radii bounded by $a_{i-1}(1+J_i+L_i)^C$, this follows from $a_{i-1}=a_m/\prod_{j=m+1}^{i-1}L_j$, $L_j\ge3$, and subpower growth of the stencil counts. Keep the actual shared auxiliary choices. Conditional on the predictors, the final independent translated bond densities have log oscillation $O(B_{m+1}^{\rm ref})$ per link, so their product, and then its mixture, gives (13) by normalization. There are at most $C_{A,r}(1+r/a_m)^4$ output links. This is a fixed physical stop, not an inverse power of the terminal fine spacing.

By (1) on the enlarged box, the two conditional densities of $A_m$ given $B$ and given $X_0$ differ at $z$ by $(C_s-C)q_z$. Use the uniform bound in (1) before integrating over $z$ in probability Haar and the elementary relative entropy upper bound by chi-squared divergence. This gives
$$
 \limsup_a I(A_m;X_s\mid X_0)
     \le e^{M_m}\limsup_a E\int |(C_s-C)q_z|^2\,dz
     \le C_{A^+}e^{3M_m}s^{-\eta} .
$$
Finally
$$
 I(A;X_s\mid X_0)\le I(A_m;X_s\mid X_0)+I(A;B\mid A_m).           \tag{14}
$$
First keep $m$ fixed and send the separation to infinity after the mesh limit. Then increase $m$. This proves (2). The forward kernel may be highly nonlinear. No positive lower bound on the density of an entire fine layer has been used.

Under the stated slow gates there is a useful rate. Suppose $\log a_{m+1}^{-1}/\log a_m^{-1}\to1$ and $B_{m+1}^{\rm ref}=a_m^{-o(1)}$. For each $0<\gamma<1/4$ take $\gamma<\xi<1/4$ and choose $m$ such that $a_m^{-1}=(\log s)^{\xi+o(1)}$. This is a fixed stop at each physical separation, chosen before taking the fine limit. Use a single enlarged box $A^+$ for all sufficiently large $m$. Then $M_m=(\log s)^{4\xi+o(1)}$ as an upper bound and $r/\lambda=(\log s)^{\xi+o(1)}$. Thus for large $s$
$$
           \limsup_a I(A;X_s\mid X_0)
                  \le C_{A,\gamma}\exp[-c_{A,\gamma}(\log s)^\gamma].
                                                                    \tag{15}
$$
The exponent arises from a four-dimensional cover at a single stop. This is weaker than physical exponential decay in $s$.

## 6. Consequence for interacting slit measurements

Let $\mathcal E_s$ be the complete exterior of $(0,s)$, including the two boundary layers. By the actual Wilson Markov property,
$$
          I(A;\mathcal E_s\mid X_0)=I(A;X_s\mid X_0).
$$
All information data here are under the original probability. In the perpendicular orientation write $Z=(X_0,X_{R/2})$, and let $U'$ be the opposite complete private half. For any far strip $F_{\rm far}$ between $s$ and $R/2$, the chain rule therefore gives
$$
     I(A;F_{\rm far}\mid Z,U')
        \le I(A;X_s\mid X_0).
                                                                    \tag{16}
$$
This includes any joint readout of the far strip, the walls and the other half. Extra pins from the interior of $A$ can be supplied too, by applying the chain rule to the entire near array before splitting off the pins. Arbitrary pins through the long middle of the bridge would change the argument.

For a bounded signal $K$ with $E[K\mid Z,U']=0$, set
$\epsilon_F=\|K-E[K\mid Z,U',F_{\rm far}]\|_2$. Conditional Pinsker gives
$$
 \|E[K\mid Z,U', A]\|_2
       \le \epsilon_F+\|K\|_\infty\sqrt{2I(A;X_s\mid X_0)} .       \tag{17}
$$
Use contraction on the residual and the conditional mean of the far approximation for the second term. Fixed stress packets in the Hilbert completion are treated by bounded projected approximations at fixed accuracy first. If the bound diverges as accuracy is improved, the approximation error is paid in norm before taking the far-separation limit. The limit in (17) is uniform for each prescribed box and its deterministic tangential translates. It controls arbitrary measurements of **raw links** there, including information carried by the interacting drift in [the local closure problem](thermal-closure.md#measurements-during-a-sequence-of-steps). It does not bound the drift itself on an arbitrary initial segment reaching the conditioning wall.

If a nonzero centered signal is recoverable separately at both ends, it is recoverable on every whole intermediate layer by the slab Markov property. In fact, given both walls and the other half, project a near-end approximation onto the far strip together with the intervening layer. This projection uses just that layer. The resulting error is at most the sum of the two end errors by contraction. Equation (17) with vanishing errors excludes any fixed compact readout at fixed positive depth for that signal. A lower bound forcing such a readout would now contradict the branch. The results here do not force that lower bound. An observer of the entire layer can combine data at arbitrarily distant tangential locations. Removing such joint data and the possible almost-cancelling additive terms still requires interacting estimates. Neither (1) nor (2) gives a positive physical mass by itself.

For a fixed matched stress preparation one can apply (1) to each bounded representative and then improve the matching in the reflected norm. This yields the predicted vector in the completion and the genuine antipodal Gram with the usual matching hypotheses. The squared norm of the **literal** unbounded insertion conditioned on the shorter arc requires control of its short-arc error. Domination by the antipodal norm would have the wrong sign. No simultaneous growth of approximation level, late preparation depth and cutoff is implicit.

## Sources and scope of the calculation

The original lattice normalization, Perron comparisons and independent-circle experiment are in [diagonal pressure](diagonal-pressure.md), [seam regularity](seam-regularity.md) and [one slice](one-slice.md). The [earlier local redraw argument](local-redraw.md) obtains a local conditional comparison and an inverse at fixed cutoff. For the use of replicated cells see the [November treatment, §23](https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=261). The separate input for (11) is [area information (4)](area-information.md), with the assumptions and placements of its proof.

A subsequent source comparison located three close antecedents in Ernest Yeung's mathphysics project. [YM-R552cd §2](https://github.com/ernestyalumni/mathphysics/blob/6ef1eb11674fd28328aec4c6b6bd6b5b1744fc9d/docs/plans/yang-mills-mass-gap/notes/YM-R552cd-two-arcs.md#L90-L150) compares the short doubled law and the original endpoint law. [YM-R110xv Lemma 4](https://github.com/ernestyalumni/mathphysics/blob/6ef1eb11674fd28328aec4c6b6bd6b5b1744fc9d/docs/plans/yang-mills-mass-gap/notes/YM-R110xv-string-tension.md#L103-L115) uses signed chessboard comparison to a smaller box in two active directions with its pressure price. [YM-R552cj §§2–3](https://github.com/ernestyalumni/mathphysics/blob/6ef1eb11674fd28328aec4c6b6bd6b5b1744fc9d/docs/plans/yang-mills-mass-gap/notes/YM-R552cj-conditional-memory.md#L99-L224) studies conditional information on opposite sides of a pinned slice under a total entropy hypothesis. Here the local observation and the distant layer are on the **same** side. We use subvolume pressure on the original coupling, three diagonal translations on a finite comparison cube, and the localized reverse relative entropy estimate for the actual stochastic observations. These are working deductions, conditional on their identified inputs.

The analytic displacement and short-band comparison were developed in parallel Codex calculations. The project specialist observed that translating the whole test as a single cylinder allows arbitrary contacts within it. Claude Opus 5.6 reviewed the fixed-region continuation and its use for a thin local estimator under supplied inputs, finding the implication sound. That review used the earlier global cost (3) and [one slice (3)](one-slice.md), which suffice for every $\eta<\alpha/2$ by the same packing on the $2s$ rectangle. It did not audit the strengthened short-band rate (3a)–(6), the entropy upgrade in §5, or the upstream estimates.
