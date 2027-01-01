# Physical color readings on the two moving sections

*Analytical working note · OpenAI Codex · December 2026 · [Scope and dependencies](README.md)*

The first part overlaps the [center paper](../center-reconstruction.md). The last sections address conditional measurements with both earlier cuts retained.

Working derivation, 29 December 2026. Consider the isotropic fundamental $SU(3)$ Wilson law $Z_\Lambda^{-1}e^{-b\sum S_p}\prod dU_e$ with $S_p=3-\Re\operatorname{tr}U_p=\frac12\|I-U_p\|_{\rm HS}^2$. Use even periods and

$$
 b=\beta/3=\left(\frac{11}{4\pi^2}+o(1)\right)\log(1/a).
$$

The problem is the physical loss of the two measured Ward directions when both earlier sections are retained. The projection in [ward pairs §§27–28, 33–34](ward-pairs.md) fixes the signal and its normalization. We obtain a concentration estimate for its actual squared changes on pairs of macroscopically separated color orientations, and a reduction of the loss to an integral over such color readings. Neither statement gives a scalar lower bound on the loss independent of the preparation. We separate out the loss already present before any angular comparison.

## 1. Which lag is measured

Let $Z$ be the complete perpendicular walls at $x_1=0,H$ with $H=R/2$, including their tangential links for all times. Their law has the pure wall density times the square of the unnormalized integral of one private arm. At fixed walls the reflected arms have the same normalized law and are independent. In one private arm take the new spatial sections $X=(X_{+h},X_{-h})$, the older ones at $+r,-r$ with $r=h-T\ge0$, and the other history $X'$ held fixed. Here $T>0$ is fixed in physical units. Denote by $\mathcal C$ the walls, the other history and both older sections in the first arm. The entire intervening central region may also be retained by the plaquette Markov property. Write $\mu_c$ for the actual conditional law of $X$ at $\mathcal C=c$. For any square-integrable $F(c,X)$ define

$$
 L(F)=E\operatorname{Var}(F\mid\mathcal C)
  =\frac12\int dP(c)\iint |F(c,x)-F(c,y)|^2\,d\mu_c(x)d\mu_c(y).
                                                               \tag{1}
$$

All projections below are on this original law, unless a refinement is explicitly specified.

For $F=D_h$, the skew product in [ward pairs (41)](ward-pairs.md), put $P_h=E|D_h|^2$. The two projections onto the older pair in the respective arms commute at fixed walls and the two losses have equal means. Projecting on both gives $D_r$. Consequently

$$
             \frac{P_h-P_r}{2}\le L(D_h)\le P_h-P_r .            \tag{2}
$$

This is also [ward pairs (46)–(47)](ward-pairs.md). Division by $P_h$ weights conditional fractions by $p_h(Z)dP_Z/P_h$ with the true wall marginal $dP_Z$. A zero determinant on a wall carries no weight. Averages with a uniformly sampled normalized direction at each wall would change the problem.

## 2. A raw implementation of the serial subgroup experiment

For comparison start with the actual $M=O_R(a^{-3})$ free spatial links in the two new sections. Orient links incident on a wall with a private initial vertex. Call their values $g_j$, with joint conditional density $q_c(g)$. Split each $g_j$ into $m$ serial letters $A_{ji}=C_{j,i-1}^{-1}C_{ji}$ with $C_{j0}=I,C_{jm}=g_j$. Write $H_2$ for the fixed standard $SU(2)\subset SU(3)$. In the experiment with independent intermediate Haar matrices retain $B=(H_2 A_{ji})_{ji}$. [subgroup refills §§5–6 (8)–(14)](subgroup-refills.md) give

$$
 E_{\rm Haar}\operatorname{Var}(F\mid c,B)
       \ \ge\ \gamma\operatorname{Var}_{\mu_c} F,\qquad
 \gamma=(1-\eta)(1-\delta)e^{-\delta},                            \tag{3}
$$

for $m\ge11+2\log(5M/(4\delta\eta))/\log 3$. The comparison allows every joint $q_c$. Conditional on representatives $A^0$ of the labels, the orientation integral uses product Haar on $u_{ji}\in H_2$ weighted by $q_c((\prod_i u_{ji}A^0_{ji})_j)$, with a single normalizing integral.

Realize the $C_{ji}$ by [orientation refill §15](orientation-refill.md) on the true trajectory. At each private base vertex assign different slots for all its labels. Each slot contains $k d_0$ consecutive temporal links with $d_0=\lceil16\pi^2 b\rceil$. Use positive time from each new cut on the even spatial sublattice and negative time on the odd one. Close each segment with its parallel neighbor, bringing its base back to the cut on that neighbor. The fixed connecting paths use no selected letter. The time collars are disjoint and avoid the earlier cuts for small $a$, since their widths are $O(a b k m)$. No two selected links share a plaquette.

Conditionally on the other links these slots are independent. In each block of $d_0$ steps the matrix product dominates $e^{-1/2}$ times Haar. Indeed spreading a displacement across the prefixes gives the log-density Hessian lower bound $-6b/d_0$, using the six staple terms per selected link and the nonnegative conditional score variance. Integrate along a shortest geodesic from a maximum, using diameter squared at most $8\pi^2/3$, as in [orientation refill §15](orientation-refill.md). Consequently the joint density of the actual loop matrices $C_{ji}$ conditional on $c,g$ has Haar lower part of weight

$$
           w=[1-(1-e^{-1/2})^k]^{M(m-1)} .
$$

The lower part persists upon discarding all the temporary conditioning. Hence, with the original conditional law,

$$
 w\gamma L(F)\le E\operatorname{Var}(F\mid\mathcal C,B)\le L(F). \tag{4}
$$

To see the first inequality minimize the squared error over predictors using the labels, discarding the residual measure before taking the infimum. For the actual orientation integral the density in (3) is multiplied by the conditional density of the intermediate matrices at the successive partial products, given $c,g$. The normalization is changed accordingly. For $k,m=O(\log(2M))$ large enough, $w\gamma\to1$, for example with $\delta=\eta=(2M)^{-1}$.

This realizes a loss after hiding the measured variables under thin temporal loops. The next comparison uses spatial readings on the two new sections themselves. It has no such masks.

## 3. Large physical rotations in the actual lag integral

Choose a fixed physical $s>0$ small compared with $H$, and round it to a whole number of steps. On the first wall take a transverse square of side $s/4$ and its translate by $s\hat 2$. At each sign of $h$ choose a grid in the first square with spacing at least $3a$, of size $J\ge c_s a^{-2}$. From each start travel distance $s$ normally into the arm, $s$ in direction 2, then $s$ back to the translated square on the same wall. Each U-shaped Wilson line lies entirely in the measured spatial section and its endpoints have physical separation $s$. Supply one input ray at the terminal wall, fixed by the retained data. Record its transported ray at the initial wall. Our convention multiplies matrices along paths in order, hence a matrix maps terminal colors to initial ones. Wall rays can be defined in covariant frames as in §6.

Freeze temporarily every link except the outgoing normal segments. No two free letters share a plaquette. None of the other legs uses any free letter. The two new planes are separated by more than one step. The same product estimate as in §2 gives independent rays with each conditional law dominating

$$
       (1-\epsilon_a)d\nu_{\mathbf{CP}^2},\qquad
       \epsilon_a=(1-e^{-1/2})^{\lfloor s/(a d_0)\rfloor},
$$

where $\nu$ is the uniform probability. This holds pointwise in the temporary conditioning. The observed paths have no links in the earlier sections and no wall links among the free letters.

Given an arbitrary first array $x$, call the pair $(x,y)$ separated when on **each** new plane at least half the rays make an angle at least $\pi/6$ with their counterparts. The angle of two unit representatives is $\arccos|\langle v,w\rangle|$. On the uniform complex sphere in three dimensions the squared overlap with a fixed ray has density $2(1-z)$ on $[0,1]$, by normalizing three independent complex Gaussians. The probability of an angle less than $\pi/6$ is $1/16$. Thus for small $a$ it is at most $1/8$ for each second ray, even after the temporary freezing. A union bound over subsets of at least half the grid, then integration over the frozen links, gives

$$
    \sup_x\mu_c\{y:(x,y)\text{ fails separation}\}
           \le q_a=2\,2^J(1/8)^{J/2} .                         \tag{5}
$$

Let $L_{\rm sep}(F)$ be (1) with the separation indicator inserted. Subtract the same conditional mean from both copies and use $|f-g|^2\le2(|f|^2+|g|^2)$ on the complement, which is symmetric. Then

$$
           (1-2q_a)L(F)\le L_{\rm sep}(F)\le L(F).               \tag{6}
$$

This holds even before averaging over the earlier sections and the actual walls. The coefficient is independent of the preparation. It quantifies how much of the loss occurs on separated transactions. The rays need not themselves account for the response if all other information is discarded. We next obtain an integral using color data alone.

The action tail, the six- and four-face classification and the one-section error are [center reconstruction](../center-reconstruction.md) (12), §§2–4 and (15); write $\epsilon_4,\epsilon_3$ for the errors in its (1) and (15), for two sections fixed in advance. At a pin, known exterior projective links complete the stencil. For SU(2) the pair cost is four. Equation (7), cited in what remains, is in the [earlier version](https://github.com/arivero/ym-gap/blob/c449cd97ba747698896aa2d083cde789a889be26/notes/wilson/projective-collars.md?plain=1#L93-L172).

## 6. Spatially separated orientation data and the two boundary phases

A projective matrix in this section is a matrix of $SU(3)/Z_3$. Use nine known color rays at each endpoint in a fixed frame. Take the coordinate vectors and, for $i<j$, the normalized $e_i+e_j$ and $e_i+i e_j$. Their projectors span the real Hermitian matrices. The probabilities

$$
             \operatorname{tr}(P_i U_\gamma P_j U_\gamma^*)
                                                               \tag{9}
$$

determine the linear conjugation by $U_\gamma$ on this space. Equality of all probabilities forces the matrices to differ by a scalar, hence by a center element. A covariant projective frame at a vertex can be chosen from two tangential loops in directions 2 and 3 meeting only there. Diagonalize the first matrix in ordered eigenangles and fix the two relative eigenvector phases by the first row of the second matrix in this basis. The exceptional set has probability zero by positivity of the finite Wilson density relative to product Haar and the two independent loop variables under product Haar. Lifting the frame to determinant one leaves only a central choice. On a wall use loops lying entirely in the wall. All frames can be taken from the same spatial section as the endpoint.

On each of the two new planes, for every free spatial edge $e=(x,y)$, take a straight run of length $s+a$ beginning with that edge and its length $s$ subrun beginning at $y$. Reverse the edge first when needed to provide room in the normal interval, with $2(s+a)<H$. Use the same endpoint frames for all runs. The two projective matrices from (9), multiplied with the second inverted, give the projective matrix of the edge in its endpoint frames. Every individual run joins sites at positive physical distance. These observations contain the rays of §3 by multiplication, with fixed wall frames. They resolve a joint array with a growing number of entries. A single isolated long transporter would have a nearly Haar marginal.

An earlier protocol read only the two new sections, fixed their relative center phase by an interference reading of two through-lines, and recovered the loss up to an additive error of order $\sqrt{\epsilon_3}$. The anchored collar of §18 uses projective data alone, on bands of $La$, and (40) replaces that integral; details are in the [earlier version](https://github.com/arivero/ym-gap/blob/c449cd97ba747698896aa2d083cde789a889be26/notes/wilson/projective-collars.md?plain=1#L187-L248). Equation (11), cited in what remains, is there too.

## 9. A pure SU(2) distinction on a physical sheet

The single-section conclusion cannot simply be imported from three colors to two. Consider now $SU(2)$, $S_p=2-\Re\operatorname{tr}U_p$, and assume

$$
 b=\beta/2=\left(\frac{11}{6\pi^2}+o(1)\right)\log(1/a).
$$

Fix a positive physical square of spatial plaquettes in directions 1 and 2 at time zero. We compare exact simultaneous recovery of the signs of their fundamental traces. From the projective links in the whole time-zero section the optimal probability of success tends to **zero**. From the projective links in that section and a single adjacent elementary time slab it tends to **one**. Both statements concern the ordinary Wilson law at fixed physical return volume. The signs are gauge invariant. They do not measure a neutral mass gap.

### A low-cost pair agreeing projectively at time zero

Use the Abelian subgroup $\operatorname{diag}(e^{iu},e^{-iu})$, so a real face curl $u$ costs $2-2\cos u\le u^2$. First construct fields on the infinite unit mesh. Write $e$ for the unit spatial one-form supported on one positive direction-one link. In spatial bond $\ell^2$ let $Q$ be the orthogonal projection onto the closure of gradients of finitely supported scalar functions and $\Pi=I-Q$. Then

$$
         \|\Pi e\|^2=(\Pi e,e)=2/3,\qquad \|d e\|^2=4 .
$$

Indeed away from zero Fourier momentum the gradient has one-dimensional range in three directions. The three averaged diagonal entries of its projection coincide by axis symmetry and sum to one. The second identity counts the four incident spatial faces.

Set $\theta=\pi/2,\ q=1/8$ and $f_n=q^{|n|}$, with $n$ the native time. Use spatial potentials $\theta f_n e$ on slice $n$. Choose the gradients of the time components to cancel $\theta(f_{n+1}-f_n)Q e$ in the temporal curls, using the sign convention $\Delta_t A_{\rm sp}-\nabla A_t$. The prescription is first taken in the closed gradient space. The second configuration reverses all potentials.

At time zero the four spatial plaquettes cost exactly eight in either configuration. On each temporal side, the remaining spatial and temporal curls have summed squares

$$
  \theta^2\frac{4q^2+(2/3)(1-q)^2}{1-q^2}
                   =\frac{2\theta^2}{3}\frac{55}{63}.
$$

The two temporal plaquettes at the original link have absolute angle
$x=(1-q)\theta(\Pi e,e)=7\pi/24$. For each of these replace the quadratic cost by the upper bound $x^2-x^4/12+x^6/360$, valid by the alternating cosine expansion. Thus either configuration has total cost at most

$$
       8+\frac{55\pi^2}{189}-\frac{x^4}{6}+\frac{x^6}{180}
                               <\frac{12\pi^2}{11}.              \tag{14}
$$

For the strict sign use $333/106<\pi<22/7$, hence $\pi^2>1973/200$ and $5/6<x^2<1$. Then

$$
 \left(\frac{12}{11}-\frac{55}{189}\right)\frac{1973}{200}
                      +\frac{25}{216}\frac{29}{30}>8.
$$

Truncate $f$ to finite time and approximate $Qe$ by an actual gradient of finite support. The spatial and temporal curls converge in squared norm, and each distinguished temporal angle converges. Thus the strict margin in (14) survives for a fixed finite cell containing the supports and an identity collar. The two central link matrices at time zero are negatives of one another. Multiply both by the same sufficiently small positive extra angle on this edge only. They are still negatives, the two selected spatial traces now have nonzero opposite signs, and the margin in (14) persists by continuity. The two configurations agree on *all* time-zero projective data.

### Bayes loss in the ordinary returning law

Pack $J_a\ge c a^{-2}$ translates of this fixed cell along the sheet with disjoint links and no shared plaquette meeting two interiors. Choose one incident target face of the sheet at each central link. Condition first on all raw links outside the private cells, including their boundaries. The private laws are independent. Call a boundary good if there exists a site gauge making all the fixed links in the plaquettes that touch the private cell sufficiently close to identity. The probability of a bad boundary tends to zero uniformly in the translate. To see this, enlarge the cell by a fixed collar. The probability that any of its finitely many plaquettes has cost above a prescribed small constant tends to zero by (7), with the same proof for $SU(2)$. On the complementary event, fix a tree gauge in that contractible enlarged cell. Each other link is a product of boundedly many conjugates of elementary plaquettes or their inverses, by filling its tree loop. This witnesses the required **existence** on the boundary. Goodness itself depends only on fixed links. Markov's inequality for the fraction of bad boundaries shows that with probability tending to one at least half the cells have good boundaries, without any joint tail assumption.

In a good boundary gauge take a small product neighborhood of the first configuration and translate each private link by the left multiplier sending its prescribed value to the second one. The map preserves product Haar. At time zero it changes only the central link by $-I$, so the entire projective observation agrees pointwise on the pair of neighborhoods. The chosen face has opposite trace signs. Both costs, summed over all plaquettes touching private links, are at most some fixed $A<12\pi^2/11$ by choosing the neighborhoods and the boundary tolerance small enough. The conditional normalizing integral is at most one. Integrating the smaller of the two densities on the paired neighborhoods gives a Bayes error at least

$$
                            c_0 e^{-Ab}                           \tag{15}
$$

for the selected sign, with $c_0>0$ independent of the exterior and mesh. The gauge may be fixed after the exterior is specified. The error concerns any estimator in that exterior, since the sign is invariant and the equal projective observations remain equal after undoing the gauge.

Given the exterior the observations and signs form a product experiment. The posterior optimal joint success probability is the product of the coordinate maxima, and averaging over the independent observations preserves that product. Even with the extra exterior supplied, overall success is at most

$$
           o(1)+(1-c_0 e^{-Ab})^{J_a/2}\ \longrightarrow\ 0,
$$

because $11A/(6\pi^2)<2$. This proves the impossibility statement. A fixed individual plaquette can still be recovered with probability tending to one.

## 10. One additional temporal step suffices on that sheet

Observe all the projective links in the strip consisting of times zero and $a$, including the connecting links. Use the root decoder of §4 on the radius-five stencil in this strip, imposing closure only on contained cubes. At any disagreement between two center lifts the sum of the two $SU(2)$ face costs is exactly four. If the root component has $m$ faces the total true cost there is at least $2m$. Thus $m\ge6$ gives cost at least twelve.

For $m\le5$ all cubes in the strip touching the component are present in its stencil. In the lower spatial section the dual cycle through the root component requires at least four spatial faces, by the three-dimensional argument of §4. The upper temporal cube of the root requires at least one additional face. Thus $m=5$, with a four-face star at time zero. The only possible fifth face is the common temporal face $c$ in all four upper cubes. Write $A$ for the true cost of the spatial star and $B=S_c$. Then $A+B\ge10$, $B\le4$ and $A\ge6$.

The unobserved temporal cubes on the lower side cost at least $A/8$ in additional faces, exactly as in §5. If $A\ge32/5$ this gives a total of at least $54/5$. Otherwise $B>18/5$. In the upper cube of $p_i$, fill $c$ by the spatial face and the other four faces $O_i$.
The latter lists are disjoint. The triangle inequality gives

$$
  \sqrt B\le\sqrt{S_{p_i}}+2\left(\sum_{p\in O_i}S_p\right)^{1/2},
 \qquad
 \sum_{i,p\in O_i}S_p\ge\left(\sqrt B-\sqrt{A/4}\right)^2
                    >\left(\sqrt{18/5}-\sqrt{8/5}\right)^2=2/5 .
$$

The second inequality follows by taking the Euclidean norm over the four cubes and using $B>A/4$. Together with $A/8\ge3/4$, the total again exceeds $54/5$. All cost estimates use a bounded number of true faces without conditioning the Wilson action on their observations.

The union over the prescribed sheet therefore has error probability at most

$$
              C_R a^{-2}\exp[-(54/5)b+O(\log b)]
                           \ \longrightarrow\ 0,                 \tag{16}
$$

by (7) and $54/5>12\pi^2/11$. Only a fixed spatial neighborhood of the sheet and the same neighborhood one time step away with the connecting links need be measured. This comparison separates the two groups at the level of recovering the original fundamental plaquettes. It does not compare the scalar response of their vacuum transfer operators.

## 11. What the individual long lines actually predict

Return to the three-color Ward pair. The long U-shaped transports of §3 have a stronger test than (6). Keep their entire array $U$ of matrices, in fixed wall frames. Write $\nu$ for the corresponding product Haar law and $\eta_a=1-(1-\epsilon_a)^{2J}$. Their conditional law given *all* links except the outgoing legs dominates $(1-\eta_a)\nu$. At fixed $s$ this error is $O_s(a^{-2}e^{-c_s/(ab)})$.

Take one more native time step within the allowed support. Let $D^+=D_{h+a,h}$ be the skew formula with first-arm rows advanced to $h+a$ and opposite rows **still at** $h$. This choice matters since $\mathcal C$ retains the entire opposite history. By conditional independence and [ward pairs (41)](ward-pairs.md),

$$
 E[D^+\mid\mathcal C,X_h]=D_h,\qquad
 \rho=E|D^+-D_h|^2=\|D^+\|^2-P_h\le P_{h+a}-P_h.              \tag{17}
$$

Here $X_h$ denotes the new pair in the first arm. The upper bound follows by projecting $D_{h+a}$ in its opposite slot alone. Both identities hold on the actual pinned histories.

One may augment $\mathcal C$ to $\mathcal B$ with any measurements of the new pair avoiding the outgoing legs. Then

$$
 \left\|E[D_h\mid\mathcal B,U]-E[D_h\mid\mathcal B]\right\|^2
       \le \eta_a\{E\operatorname{Var}(D_h\mid\mathcal B)+\rho\}. \tag{18}
$$

Indeed replace $D_h$ in the two conditional means by $D^+$, measurable on the complement of the legs. Split the conditional distribution of $U$ given that complement into a product Haar part and a remainder with constant mixing probability $\eta_a$. Even if the mixing indicator is revealed, the Haar part gives zero gain, and on the remainder the gain is bounded by the initial conditional variance of $D^+$. The indicator is independent of the complementary links. Apply (17) to split this variance.

There is a complementary distributional estimate for the actual **squared changes**. Given $\mathcal C$, draw two first histories independently and put $\sigma(E)=\tfrac12 E_{\rm law}[|\Delta D_h|^2\,1_{(U,U')\in E}]$, where $\Delta$ is the difference of the readings and $E$ any measurable set of pairs of arrays. Let $L=L(D_h)$. Then

$$
           |\sigma(E)-\nu^{\otimes2}(E)L|
                       \le \rho+2\eta_a(L+\rho).                  \tag{19}
$$

To see this use $\Delta D^+$ first. Both advanced readings are fixed off the outgoing legs. Their weighted angular measure lies within $2\eta_a(L+\rho)$ of the product Haar measure of mass $L+\rho$, by the common conditional Haar part. Conditional on the two current pairs and $\mathcal C$, the residuals $D^+-D_h$ have mean zero and are independent. Thus the advanced angular measure equals $\sigma$ plus a positive measure of total mass $\rho$. Subtracting product Haar of mass $\rho$ changes the bound by at most $\rho$, proving (19).

When choosing $h$ in [ward pairs (44)](ward-pairs.md) one may include the forward native log increment in the minimization, omitting the final mesh point. The same monotonicity sum gives $\rho/P_h\le C\lambda a$. For all angular sectors (19) then has error $O(\lambda a+\eta_a)$ in units of $P_h$, with no division by a possible small $L$. Thus the orientation distribution of any limiting positive change is spread over all the Haar sectors. Equation (18) shows why such a distribution cannot alone imply a large scalar coupling to these individual channels. In (11) it is the **joint** set of overlapping projective readings which determines the scalar, including the relative phase when required.

**Closed route: a lower bound on the Ward-pair loss from the integrated kinetic kernel.** One outward step dominates only $c_0=\exp(-6bn^3)$, $n=R/a$, so the resulting loss of order $Mc_0$ vanishes in the mesh limit at fixed period ([calculation](https://github.com/arivero/ym-gap/blob/c449cd97ba747698896aa2d083cde789a889be26/notes/wilson/projective-collars.md?plain=1#L376-L400)).

Keeping in addition the center corrections $\delta_p$ read from the interference $[(I+U_p)U_\gamma v]$ made that integral equal to $L_{\rm sep}(F)$ exactly, at entropy $H_{\widehat P}(\delta)=o(1)$; proof in the [earlier version](https://github.com/arivero/ym-gap/blob/c449cd97ba747698896aa2d083cde789a889be26/notes/wilson/projective-collars.md?plain=1#L402-L430).

Take $G=SU(N)$, $\omega=e^{2\pi i/N}$, $V$ sites and $b=(\kappa_N+o(1))\log(1/a)$, $\kappa_N=11N/(12\pi^2)$. Use the twisted integral $Z(\tau)$, the finite-range weight $W$, a local representative $v^*$ of its period class and the errors of [center reconstruction](../center-reconstruction.md) (26), §11.2, (29)–(30), $K=12c_N$; write $W_\tau=\int W1_{[v^*]=\tau}dA$ and $\epsilon$ for that error. Equations (24), (25), cited in what remains, are in the [earlier version](https://github.com/arivero/ym-gap/blob/c449cd97ba747698896aa2d083cde789a889be26/notes/wilson/projective-collars.md?plain=1#L432-L475).

## 16. Comparing the positive sector and a matched phase

Use the time orientation $(t,1,2,3)$, $k_i=\langle v,t i\rangle$ and $m_i=\langle v,j k\rangle$ for cyclic spatial $(i,j,k)$. Write $Z(k,m)$ for (24) and

$$
        Q(e,m)=N^{-3}\sum_k\omega^{-e\cdot k} Z(k,m).
$$

This is a nonnegative sector trace. At fixed static magnetic twist $m$, the symmetric transfer is the untwisted kinetic kernel between the square roots of the twisted spatial weights. The center action on any spatial cut commutes with it. Inserting a temporal twist gives the corresponding unitary in the trace and the Fourier combination projects onto its character sector.

There is a spatial reflection bound for these traces. For each coordinate $i$ with unit vector $\hat i$,

$$
                       Q(e,m)\le Q(e_i\hat i,m_i\hat i).          \tag{26}
$$

To prove it put a uniformly random flat spatial $\mathbb Z_N$ one-cochain $\gamma$ on the kinetic plaquettes of one fixed time step. The three periods are $k$. Averaging with phase $\omega^{-e\cdot k}$ gives precisely $Q(e,m)$, since cochains with given periods are equinumerous and exact changes are absorbed in the temporal links. The flatness constraints are indicators on elementary spatial plaquettes. Hence they split over the two closed halves at perpendicular spatial cuts normal to $i$, with the tangential boundary constraints imposed once. The normal winding phase can be split along a fixed line into two half-lines. Upon reflecting, one path is traversed backwards, so the two factors are complex conjugates. All transverse winding phases can be read on one boundary by flatness.

Keep the magnetic twist $m_i$ static in the normal coordinate. The others can again be moved to a center transformation at one boundary. Here the transformation shifts transverse spatial links by the same cut at every physical time. Thus it preserves the temporal plaquette interactions, including the $\gamma$ factors. It acts trivially on $\gamma$ itself and on all its constraints. With $f$ the half amplitude including its normal half-line phase, the full integral is the inner product of $f$ with its transform by this boundary shift and the transverse unit-modulus phase. The boundary measure is shift invariant. Cauchy bounds the absolute value by the squared norm, which glues the same two halves without the shift and the transverse phases. The flat-cochain normalization is unchanged. This proves (26). In particular $Q(0,m)\le Q(0,0)$, by successive projections onto two different axes.

Define the positive sum $Q_{\rm all}=\sum_m Q(0,m)$, and let $Q_\lambda=\sum_m Q(\lambda m,m)$ for any residue $\lambda$. Write $\mathbb P_W$ for the normalized measure $W(A)dA/\int W$. All of the following use finite-volume Wilson integrals first:

$$
 Q_{\rm all}\le N^3 Q(0,0),\qquad
 Q_\lambda\ge Q(0,0)\ge N^{-3} Z(0,0).
$$

The last inequality keeps just the untwisted term of the temporal sum. By (25), writing $\epsilon=C_N V(1+b)^{C_N}e^{-Kb}$,

$$
 \begin{split}
 \mathbb P_W\{m=0\}&= Q(0,0)/Q_{\rm all}+O_N(\epsilon),\\
 E_W\,\omega^{-\lambda k\cdot m}
             &= Q_\lambda/Q_{\rm all}+O_N(\epsilon).
 \end{split}                                                     \tag{27}
$$

Both right sides are at least $N^{-3}-O_N(\epsilon)$ in real part. In particular at fixed rank there is no exponentially small average phase in these projective integrals on physical boxes. The phase is still a complex observable. Neither the bound nor (25) supplies a relative precision for a small charged contribution alone.

### Local form of the phase, including rank two

For odd $N$ the exponent $k\cdot m$ is $\tfrac12\int v^*\cup v^*$ modulo $N$, by the exterior algebra of the four period classes with the orientation above. For even $N$ lift $v^*$ arbitrarily to an integer two-cochain $u$. Then

$$
             \int (u\cup u+u\cup_1 du)
                              =2 k\cdot m \pmod{2N}.             \tag{28}
$$

For explicit local products, on the oriented unit interval use the diagonal $D(e)=v_0\otimes e+e\otimes v_1$, $D(v_i)=v_i\otimes v_i$, and $H(e)=e\otimes e,\ H(v_i)=0$. Then $\partial H+H\partial=D^{\rm op}-D$, with the graded flip. Tensor the diagonals along the four axes, grouping the first and second chains with the signed shuffle. Use the same grouping for the homotopy $\sum_j (D^{\rm op})^{\otimes(j-1)}\otimes H\otimes D^{\otimes(4-j)}$, with tensor differential signs. The duals give the indicated cup product and its degree-minus-one homotopy, supported on single closed cells.

There exists a closed integer lift $w$ of $v^*$. Lift the six seam periods by whole integer cochains and add the differential of an integer lift of the remaining one-cochain. Write $u=w+Ns$. Terms with $N^2$ vanish modulo $2N$. The correction to $\int w\cup w$ is $N\int(w\cup s+s\cup w+w\cup_1 ds)$, zero modulo $2N$ by the homotopy identity reduced modulo two and periodicity. The integer product of the six period classes gives $\int w\cup w=2k\cdot m$ modulo $2N$. This proves (28), so $\exp[-\pi i\lambda\int (u\cup u+u\cup_1du)/N]$ is a product of local factors also for $SU(2)$.

## 17. Consequence for the physical box test

Take $n=T/a$, spatial sides $2n$, and time $l=n,2n$, with the same returning coupling as in [box purity (1)–(4)](../box-purity.md). All probabilities and integrals in this section are computed separately on each of the two geometries. Let $W_l=\int W(A)\,dA$. For the ordinary untwisted Wilson trace define $B_l=W_l\mathbb P_W(k=m=0)$. For the positive sector and the matched trace respectively define

$$
           C_l=W_l\mathbb P_W(m=0),\qquad
           J_l=W_l E_W\,\omega^{-\lambda k\cdot m}.
$$

The three spatial periods for $C_l$ can be read in a bounded native collar of a single temporal section, using the local representative. Closure makes them the same on every section. For $J_l$ one can use the local factors just described. Changing the sign of the Fourier convention changes the matching sign. Reversing time exchanges the two signs without changing the trace.

For $D(X)=2\log X(n)-\log X(2n)$, (24)–(27) give

$$
 \begin{split}
 D(Z(0,0))&=3\log N +2\log B_n-\log B_{2n}+O_N(\epsilon),\\
 D(Q(0,0))&=2\log C_n-\log C_{2n}+O_N(\epsilon),\\
 D(Q_\lambda)&=2\log J_n-\log J_{2n}+O_N(\epsilon).
 \end{split}                                                     \tag{29}
$$

The error here uses the larger of the two box errors. The conjugate symmetry follows by time reversal of the feasible sets, so $J_l$ is real and is positive on the fine tails. The volume powers $N^{-3V}$ cancel in all three formulas. The extra $N^3$ in (24) cancels against the Fourier normalization only in the last two. The first line transfers the full-spectrum threshold $1-e^{-D}\le1/20$ to the local integral with six period tests in the same ordered lower limit.

A positive test involving fewer mixed sectors follows from (26). At $SU(3)$, $\lambda=\pm1$, cubic symmetry, center conjugation and reversal give

$$
  \begin{split}
   0\le Q_\lambda/Q(0,0)-1
     &\le 26\,r,\qquad
           r= Q(\hat 1,\hat 1)/Q(0,0),\\
   r&=\frac{3\mathbb P_W(m=\hat1,\ k_1=0)-
                      \mathbb P_W(m=\hat1)}
                    {2\mathbb P_W(m=0)}+O(\epsilon).
  \end{split}                                                    \tag{30}
$$

For each nonzero $m$ choose a nonzero component and reflect on its axis. In the probability formula take the real part of the one Fourier character. In particular $D(Q_\lambda)\le D(Q(0,0))+2\log(1+26r_n)$. The comparison reduces the number of quantities required, but supplies no small upper bound for the neutral two-box cost. A complex local phase by itself does not give a positive conditional Wilson sampler. The original trace is needed for transfers of spectral positivity.

## 18. An anchored projective collar for the actual conditional experiment

This is a stronger observation protocol than §6 when both earlier sections are retained. The new data are entirely projective. There is no fundamental interference measurement and there are no random masks. The two earlier raw sections supply the missing relative phase by continuity of a corrected flat center field through a two-dimensional strip.

The geometry uses the local discrepancy idea of [center reconstruction §§2–5, 11](../center-reconstruction.md) and the two-history exchange in [center observations §§5–9](center-observations.md). Here the two raw walls run through the whole time circle. We fix the opposite history, keep the true older observations of the moving prediction, and use only a bounded native thickness depending on the desired power of the spacing. The exchange below directly controls the error after taking a conditional expectation. It needs no assertion of a spectral gap for a Gibbs law with a finite interaction range.

Work on the even periodic four-box with the original, positive, untwisted $SU(N)$ Wilson law. Write $a$ for the spacing, $c=N\sin^2(\pi/N)$ and use the slope of §15. Denote by $E$ the full closed opposite arm, including the two perpendicular walls $Z$. Put

$$
 C_s=E\ \cup\ \{\text{the whole raw central slab }-s\le t\le s\}.
$$

As usual this notation denotes either the subcomplex or its raw observations. The first private arm has $0<x_1<H=R/2$ and its boundary incidences are included. The two time sections carry their spatial links. Fix an earlier time pair $r$ and a later pair $h$ with $0\le r<h<R/2$. The source is in the outer time arc. Keep the two new sections macroscopically apart and away from the antipode. All lattice distances in the construction of the collar are in native steps.

Choose an integer $k\ge2$ and put $d=100(k+2)$, $L=10d$, with $h-r\ge La$. Let $Y_h$ contain $C_r$ and the projective links in the following closed sets.

* Take the two full spatial bands $h-La\le |t|\le h$.
* Fix one transverse row $y=(x_2,x_3)$. In $r\le |t|\le h$ retain the links with both endpoints in the tube of transverse sup distance at most $d$ steps from $y$. It spans the normal direction $x_1$ and both time advances.

Parts in $E$ are already available. The only extensive observation beyond the bands is of order $C_k R(h-r)/a^2$. Alternatively take all projective links in the advancing slabs. Denote that larger observation, including $C_r$, by $Y_h^{\rm full}$. In either case let $S$ be the entire array of private links outside $C_h$, including the links starting the exterior arc from its boundary. There is no cut-dependent discretization of $S$.

For every desired $M>0$, $k$ can be fixed before the physical limits so that, for either choice of $Y$,

$$
 \begin{split}
 E\,d_{\rm TV}\!\left(
    {\cal L}(C_{h-La},S\mid Y),
    {\cal L}(C_{h-La}\mid Y)\otimes{\cal L}(S\mid Y)
                          \right)&\le\epsilon_k,\\
 I(S;C_{h-La}\mid Y)&=O_{R,M}(a^M),\\
 \epsilon_k&\le C_{N,k}V(1+b)^{C_{N,k}}e^{-kbc}.
 \end{split}                                                     \tag{31}
$$

Here $V$ counts lattice sites and total variation has maximum one. The bound is averaged over the true pins, including the actual wall law. The constants for the exceptional probability are independent of future preparation coefficients. The information estimate is for the hidden dependence across the observed bands. The true dependence transmitted by their projective values can still be large.

## 19. Relative compact repairs and the two periods

Draw two histories independently conditionally on $Y$. Each marginal, after averaging the pins and observations, is the original Wilson law. On the observed subcomplex $\mathscr R$ the histories differ linkwise by a center cochain $\zeta$, with $U^2_e=\omega^{\zeta_e}U^1_e$, in the notation of (24). It vanishes on $C_r$. In particular all tangential wall links including the time links are fixed. On each plaquette of $\mathscr R$ a nonzero $d_{\rm lat}\zeta$ costs at least $2c$ in the two histories together by §14. Here $d_{\rm lat}$ denotes the cochain differential, to distinguish it from the collar parameter $d$.

Require the sum of the **two** true costs on each plaquette ball of cube adjacency radius $k+2$ to be below $2kc$. Failure requires one history to cost at least $kc$ on some such ball. The quarter-cell bound (7), Markov and a union bound give the first error scale in (31). Using a joint bound on the two costs makes this good event invariant under permutations of their two plaquette values separately at every face.

In each band take the middle subband

$$
            J:\quad h-8da\le |t|\le h-2da .
$$

Add to these subbands the two rectangles at $y$ from $|t|=r$ to $h-2da$ spanning the full $x_1$ circle. Every face of this union has a full radius-$(k+2)$ neighborhood in $\mathscr R$, since the tubes have transverse padding, $C_r$ fills the inner end, and the outer band continues beyond $J$. Consider components of the nonzero faces of $d_{\rm lat}\zeta$ by cube adjacency in $\mathscr R$. On the good event every component meeting the union has fewer than $k$ faces. Otherwise growing from a face there gives $k$ distinct disagreements in its ball. All cubes incident to such a component are present. Its face field $\gamma$, extended by zero, is a closed two-cochain on the whole four-box.

For each of those components choose a primitive $\beta_\gamma$ with

$$
        d_{\rm lat}\beta_\gamma=\gamma,\qquad
        \beta_\gamma|_{C_r}=0,\qquad \beta_{-\gamma}=-\beta_\gamma. \tag{32}
$$

It can be supported within $10(k+2)$ steps of the component. Here are details accounting for the raw exterior.

First enclose the dual squares in a nonwrapping rectangular grid box. An incident-cube step moves coordinates by at most one. Coordinate widths below $k+2$ plus a fixed boundary padding suffice. Contract the dual chain one coordinate at a time to the lower corner, using the elementary prisms swept by each unit step. This linear contraction fills the closed two-chain by three-cubes, within the box and over $\mathbb Z_N$. Dualizing gives a compact primitive, with sign chosen by orientation. Its restriction to $C_r$ is closed because the relative field vanishes there.

The subcomplex $C_r$ is the product of the transverse two-torus with the normal-time torus minus an open rectangle. The latter is a punctured torus up to deformation, with its normal and temporal circles generating first homology. At $r=0$ the same two generators follow by adjoining the single normal arc to the opposite cylinder. Each of the four generator loops can avoid the small support box, using the opposite arm and transverse translations. Thus every period of the restricted primitive vanishes. It is the gradient of a site function on $C_r$. Choose its constant so the function vanishes outside the box, enlarged by one step. The complement there is connected. In each transverse fiber a small rectangular hole can be avoided on the way to a common transverse point, and the normal-time base is connected. Extending the site function by zero to the other vertices and subtracting its gradient gives (32), with room in the stated support bound. These choices can be made deterministically, using the support and linear operations for a fixed support, so sign reversal holds also at even rank.

Subtract all these compact primitives from $\zeta$. The remainder

$$
                        \eta=\zeta-\sum_\gamma\beta_\gamma
$$

is closed on the two subbands and the rectangles, and still vanishes on $C_r$. Its transverse periods in each subband vanish since these circles can be moved to the fixed arm. For the normal period use Stokes on the rectangle from the old section to the desired time at $y$. The old integral is zero by (32), hence the integral around the full normal circle vanishes as well. This is the role of the two thin projected rectangles. Vanishing transverse periods alone would leave an uncontrolled relative phase across the two wall tori. Thus

$$
                 \eta|_J=d_{\rm lat}u,\qquad
                 u=0\text{ on }J\cap E.                         \tag{33}
$$

On each subband the pinned part is connected, so the chosen additive constant is available and unique.

## 20. The exchange preserving the physical measure

Choose the middle time $s_0=h-5da$. For each relevant component choose one root by its support alone and put it on the outer side if the absolute time of that root is at least $s_0$. Use face centers for this convention. Let $\beta_{\rm out}$ sum their primitives and put $\chi=1_{\{|t|\ge s_0\}}$ on vertices. On $J$ define the link cochain

$$
                       w=\beta_{\rm out}+d_{\rm lat}(\chi u).
$$

It is zero in a neighborhood of the inner edge of $J$ and equals $\zeta$ in a neighborhood of the outer edge, by the support margins in (32). It vanishes on $J\cap E$. In $J$ multiply the first history by $\omega^w$ and the second by $\omega^{-w}$. Leave the entire inner side unchanged and exchange the two histories on the outer side. These prescriptions agree on the overlaps. Every projected observation is unchanged, and all raw pins are untouched. On each face of $J$, $d_{\rm lat}w$ is either zero or $d_{\rm lat}\zeta$, so the two plaquette matrices are preserved or interchanged. The same holds off $J$ by the choice of the overlaps.

This is an involution. The supports of the discrepancies are unchanged. Each allocated outer component changes sign, each inner one keeps its sign, including those meeting the interfaces. On $J$ the new relative link cochain is $\zeta-2w$. The new primitive sum is the old sum minus $2\beta_{\rm out}$, and the unique site function in (33) becomes $(1-2\chi)u$. Since $\chi^2=\chi$, the next cochain $w$ is the negative of the first one. The argument does not divide by two. On the bad event take the identity. Conditional on the common observations, the Haar reference law on the free coordinates is product Haar on the unobserved links and uniform lift counting on the observed projective links. On each of finitely many branches the operation is a fixed permutation and fixed center translation. Involutivity and the fixed product of the Wilson weights therefore prove preservation of the actual conditional two-copy probability.

On the good event the operation leaves $C_{h-La}$ unchanged and exchanges $S$. Comparing $(C_{h-La}^1,S^1)$ with $(C_{h-La}^1,S^2)$ conditional on $Y$ proves the total variation bound in (31). This argument uses the two **conditional** draws throughout. Replacing the pair by draws at a new choice of wall density could invalidate the rare-event estimate.

For the information bound let $\mu$ be the joint law of $(Y,C_{h-La},S)$ and $\nu$ the law which makes the last two independent given $Y$ with the same conditional marginals. Put $\delta=\|\mu-\nu\|_{\rm TV}$. Split $\mu=(1-\delta)\mu_0+\delta\mu_1$ at its common subprobability with $\nu$. The first law has conditional information at most $D(\mu_0\Vert\nu)\le-\log(1-\delta)$. Under product Haar on the raw links, $S$ is independent of all the displayed observations outside $S$, even though some of those observations overlap each other. The full Wilson density relative to Haar is bounded above by $\exp(C_N bV)$, using the bounded plaquette cost.
 Consequently the second law has conditional information at most $C_N bV+\log(1/\delta)$, by comparison to that Haar pushforward. Revealing the mixture choice costs at most its binary entropy. In particular

$$
           I(S;C_{h-La}\mid Y)
               \le 2H_2(\delta)+C_N\delta bV.
$$

Use the limiting interpretation at $\delta=0$. Since $V=O_R(a^{-4})$, the choice $k c\kappa_N>M+8$ with strict slack suffices in (31). The proof works also if one observes additional projective links outside the inner raw data and within $C_h$, as both histories still agree projectively there.

### A bound for the actual unbounded source

Write $\Pi$ for conditional expectation in the original history. For a reading $F=F(S,E)$, let $J_h=Y\vee C_{h-La}$ be the joined observation. For $p>2$ one has

$$
 \|\Pi_{J_h}F-\Pi_Y F\|_2^2
                         \le 4\|F\|_p^2\epsilon_k^{\,1-2/p}.     \tag{34}
$$

Indeed pair $H=\Pi_{J_h}F-\Pi_Y F$ on the first copy against $F^1-F^2$. The expectation is $\|H\|^2$ by conditional independence. On the good event the involution fixes $H$ and reverses the second factor. On the bad event apply Cauchy and then Hölder using either original marginal. This proves (34) without a conditional moment estimate at a prescribed wall. For a polynomially growing $L^p$ norm choose $k$ to absorb that power as well. If the norm is bounded at a fixed physical experiment, taking $k c\kappa_N>4+2M$ suffices for a squared error $O_{R,M}(a^M)$ at $p=4$.

## 21. The normalized one-arm loss with only projective new data

Use the fixed witness parameter $N_W$ of [ward pairs §§27–28, 33–34](ward-pairs.md) to distinguish it from the group rank. Take the finite source quadratures and the surrounding plaquette boundaries in [conditional pair angular (24)–(25)](conditional-pair-angular.md). This uses the moment input [YM (Q)](bridge-markers.md). The boundaries can be fixed away from the walls and all measured pairs. Write $a_1,a_2$ for the corresponding first-arm readings with their wall means subtracted, and $u_h',v_h'$ for the two predictions on the fixed opposite history. Define

$$
           F_h=\tfrac12(a_1 v_h'-a_2 u_h').
$$

This choice **keeps the opposite slot fixed at $h$** when changing the prediction time in the first arm. The sources of the first arm are contained in $S$, and all opposite factors and subtracted means are measured in $E$. Hölder and the eighth moments in (24) bound $\|F_h\|_4\le C M_{N_W}^2$ on the admitted tails. In particular no coincident norm of the bare stress is needed. By the plaquette Markov property and the independence of the two arms given $Z$, for $r\le s\le h$,

$$
  \Pi_{C_s}F_h=D_{s,h},\qquad D_{h,h}=D_h,\qquad
       P_s\le \|D_{s,h}\|^2\le P_h.                              \tag{35}
$$

Here $D_{s,h}$ uses the centered rows at $s$ in the first slot and $h$ in the second. Its further projection in the opposite arm to that arm's time pair at $s$ gives $D_s$. This proves the lower norm inequality. The upper one follows by nesting the first-arm projections.

Let $G_h=\Pi_Y D_h=\Pi_Y F_h$. Both $\Pi_Y F_h$ and $\Pi_{C_{h-La}}F_h$ are projections of $\Pi_{J_h}F_h$.
 Consequently (34) gives the one-sided estimate

$$
  \boxed{\quad 0\le P_h-\|G_h\|^2
       \le P_h-P_{h-La}+4\|F_h\|_4^2\sqrt{\epsilon_k}.\quad}      \tag{36}
$$

Indeed $\|G_h\|^2=\|\Pi_{J_h}F_h\|^2-\|\Pi_{J_h}F_h-\Pi_Y F_h\|^2$, and the first term is at least $\|D_{h-La,h}\|^2$. There is no square-root error from comparing two different time pairs.

For the actual scalar refill keep $C_r$ fixed. Write $\mathcal L(f)=\|(I-\Pi_{C_r})f\|^2$, the half mean squared change of $f$ under an independent draw of the first arm conditional on these observations. The same values for $D_h$ and $G_h$ result if only $E$ and the two earlier spatial sections are pinned. The central open interval is then conditionally independent of the exterior and its new projective readings, so it can also be dropped from the argument of $G_h$. Since $C_r\subset Y\subset C_h$,

$$
 \begin{split}
 \mathcal L(D_h)-\mathcal L(G_h)
     &=\|D_h-G_h\|^2=P_h-\|G_h\|^2,\\
 \frac12(P_h-P_r)&\le\mathcal L(D_h)\le P_h-P_r .
 \end{split}                                                     \tag{37}
$$

The second line is (2). Thus (36) pays for a specific term of the **original one-arm variance**, with both earlier sections retained.

Take $T=h-r>0$ fixed, $T\le N_W/8$, and choose $h$ as in [ward pairs (44)](ward-pairs.md) with the lag $La$ included as well as $a,T$. Each $La$-increment of $\log P$ counts each mesh difference at most $L$ times in the sum over $h$. The same simultaneous minimization therefore bounds $\log(P_h/P_{h-La})\le C\lambda La$. The lower bound $P_h\ge e^{-4\lambda N_W}$ and (36)–(37) give

$$
 0\le \frac{\mathcal L(D_h)-\mathcal L(G_h)}{P_h}
          \le C\lambda La+O_{R,N_W,M}(a^M).                     \tag{38}
$$

Choose $k$ for the desired $M$, then hold it fixed. First take the mesh limit on the chosen history at fixed period and witness. Increase the period next, and only then vary the physical witness. The discarded mass is also half the trace of the conditional residual form on the two orthonormal directions, averaged with $p_h(Z)dP_Z/P_h$ by [ward pairs (46)–(47)](ward-pairs.md). In particular the averaged largest loss of a unit direction on this same plane is at most twice (38). This uses a first-arm observation with the same rule for all choices of the other history. The known part of the tube on the opposite arm adds no new information at fixed $E$.

The integral in (1) for $G_h$ now uses only the conditional law of the two projective bands and the connecting projected rectangles, together with the original pins. Its restriction to the finite-angle event in §3 retains a fraction at least $1-2q_a$. The marked rays are computed from the projective links in the bands and the fixed wall frames. Thus the loss of the actual measured pair is recovered by that restricted angular integral up to $C\lambda La+O_{R,N_W,M}(a^M)+2q_a$ in units of $P_h$. No extra fundamental color reading at either new time is required.

## 22. Integrated physical rates

The $La$ overhang in (38) should not be divided by one native step to claim a pointwise rate. It does disappear for the physical measure of increments. Fix a terminal time $h$ and its opposite slot once. For $r\le s\le h$ put

$$
  p(s)=\|\Pi_{C_s}F_h\|^2,\qquad
  g(s)=\|\Pi_{Y_s^{\rm full}}F_h\|^2 .
$$

Here $Y_s^{\rm full}$ retains $C_r$ and every new private projective link through the pair at $s$. Both filtrations are increasing. If $s-r<La$, $g(s)\ge p(r)$. Otherwise (34) at $s$ and the joined-projection argument give

$$
       0\le p(s)-g(s)\le
          p(s)-p(\max\{r,s-La\})+e_a,\qquad
                e_a=4\|F_h\|_4^2\sqrt{\epsilon_k}.
$$

The two increment measures have atoms at $s$ of mass $p(s)-p(s-a)$ and $g(s)-g(s-a)$, respectively. Each mass equals a squared martingale increment, or the half mean squared change of the later prediction under a draw conditional on the preceding filtration. For a Lipschitz test $\psi$ vanishing near the endpoints, summation by parts gives

$$
 \left|\sum_s\psi(s)\left[
    p(s)-p(s-a)-g(s)+g(s-a)\right]\right|
 \le {\rm Lip}(\psi)
       \big[La (p(h)-p(r))+(h-r)e_a\big].                        \tag{39}
$$

Indeed each raw increment is counted at most $L$ times in the sum of the right-hand differences in the previous display. Thus the two physical rate measures on the open interval agree in any common limit after division by $P_h$, including on the actual determinant weighting. An endpoint term at $h$, if needed for a nonvanishing test there, is bounded by (38) times $P_h|\psi(h)|$ at the simultaneously selected time.

Equations (36)–(39) show that the extra information about these scalar predictions carried by the unobserved lifts cannot sustain a finite physical loss on its own. The remaining quantity is the change of the joint projective prediction given the earlier pins. A lower bound on that change uniform over the soft preparations is still missing. The conditional comparison alone allows the projective and the raw losses to be small together.

## 23. Realizing the new observations by spatially separated color tests

For the gauge-invariant Ward readings the additional projective data of §18 can be supplied by physical paths with separated endpoints. This includes the short tube links and the temporal edges in either band. Fix $s>0$ in physical units with $2(s+2a)<H$. Give every unpinned vertex of the observed region a covariant projective frame. Two loops in the transverse 2–3 plane suffice as in §6. At a corner of the observed tube use nested squares of one and two steps directed into the tube. Each has an edge absent from the other, so their two based holonomies have a joint density even under the full measure, by first considering product Haar. The frame needs only their projective values. For example choose the lift of each loop maximizing its real trace, then use the eigenangle and phase rule of §6. Ties and nongeneric eigenvectors are null events at each regulator. At pinned vertices use frames determined by the retained raw links, the same in both draws.

For each required new edge $e=(x,y)$, choose a straight normal run $\gamma$ from $y$ of physical length $s$ up to rounding. Choose the sign to stay in the arm, reversing $e$ first if needed for a normal edge. The observed sets span the whole normal interval at every included transverse position. Thus both $\gamma$ and $e\gamma$ are available, and both endpoint separations are at least $s-a$. Use (9) on these two paths in the specified frames. Taking the ratio of the two reconstructed projective matrices gives the edge in its endpoint frames. For $SU(N)$ the same set of basis and pairwise superposition projectors has $N^2$ members and spans the Hermitian matrices.

Consequently this path record recovers the orbit of the extra projective observations under site gauges fixed at the pins. Such transformations preserve the conditional measure. The scalar projection $G_h$ can be taken invariant by averaging this version over the free site gauges, so it is measurable on that orbit. This conclusion concerns the scalar projection. It would be false for a general coordinate of a raw private link in a prescribed frame. In $SU(3)$ the U-shaped wall rays of §3 are also functions of the record, by multiplication in the common endpoint frames.

For clarity, let $\sigma_b$ be the actual distribution of these additional observations conditional on $b=(E,X_{+r},X_{-r})$, and write $g(b,z)$ for $G_h$. Let $J_{\rm ang}$ denote

$$
  \frac1{2P_h}\int dP(b)\!
       \iint_{\rm sep}|g(b,z)-g(b,\widetilde z)|^2
                      \,d\sigma_b(z)\,d\sigma_b(\widetilde z).
$$

Equations (6), (37) and (38) imply

$$
    0\le \frac{\mathcal L(D_h)}{P_h}-J_{\rm ang}
          \le C\lambda La+O_{R,N_W,M}(a^M)+2q_a .                \tag{40}
$$

The two histories share the earlier pair. Their simultaneous finite changes over positive wall area are measured at the two new times. This is a joint law of overlapping observations, with a growing number of paths. It allows arbitrary lift ambiguity at individual faces and does not replace the prescribed Wilson action by an independent law for these paths.

## 24. Both moving arms on the same history

One can take the rate statement directly for the determinant process $D_s$, with no fixed terminal row. Use $D_*=\tfrac12(a_1\otimes a_2-a_2\otimes a_1)$ of [conditional pair angular (25)](conditional-pair-angular.md). In either arm $i$ let $Y_i$ denote the history observation at $s$ in §18, retaining the walls $Z$, its own raw central slab through $r$, and its own projected additions. Let $J_i$ add the same arm's raw slab through $s-La$. Write $A_i,B_i$ for conditional projections in slot $i$ on $Y_i,J_i$, respectively, leaving the full opposite slot unaltered. These are precisely the one-arm measurements with the previously prescribed $E$. Their rules involve no opposite coordinates except the shared walls.

At fixed walls the two slots are independent. Projections in different slots commute, and $A_i\le B_i$. Also

$$
 B_1B_2-A_1A_2=(B_1-A_1)B_2+A_1(B_2-A_2)
$$

is an orthogonal sum. Apply (34) separately, with the opposite sources fixed as part of the one-arm exterior. This gives

$$
 \left\|(B_1B_2-A_1A_2)D_*\right\|^2
       \le\sum_i\|(B_i-A_i)D_*\|^2
       \le 8\|D_*\|_4^2\sqrt{\epsilon_k}.
$$

The two-slot raw projection through $s$ gives $D_s$ and its squared norm is $P_s$. Through $s-La$ it gives $D_{s-La}$. Thus the true two-arm observation $\mathscr Y_s=Y_1\vee Y_2$, with each arm restricted to its own data, satisfies

$$
 P_{s-La}-8\|D_*\|_4^2\sqrt{\epsilon_k}
    \le \|E[D_s\mid\mathscr Y_s]\|^2
    \le P_s.                                                     \tag{41}
$$

Here $s-r\ge La$. For the first $L$ steps use $P_r$ as the lower bound. If both observations retain all new projective links through $s$, their union is increasing and $E[D_s\mid\mathscr Y_s]=E[D_*\mid\mathscr Y_s]$. Equation (39) applies with $p(s)=P_s$, $g(s)=\|E[D_s\mid\mathscr Y_s]\|^2$ and $e_a=8\|D_*\|_4^2\sqrt{\epsilon_k}$. The result identifies the integrated physical squared changes of the original two moving rows under determinant weighting. No common normalized basis over the histories was selected.
