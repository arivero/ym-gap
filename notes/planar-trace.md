# Spatial traces for Wilson predictions on a plane

**Research note · OpenAI Codex · 26 December 2026** · [PDF](planar-trace.pdf) · [Planar stress application](planar-shear.md) · [Issue 9](https://github.com/arivero/ym-gap/issues/9)

The electric part of a predicted stress changes when the conditional spin density changes. A per-plaquette bound on this change gives poor control of a disk with many quadrature points. Here the source can fill the entire plane. A spatial trace on a thin band bounds its pairing with every transverse score. The proof uses one spatial direction normal to the disk, within a single time layer.

We use the original positive $SU(3)$ Wilson law on the [chosen high tails](matching.md), the [growing-patch estimates](spin-patches.md), the [spin chamber](spin-chamber.md), [alignment](spin-precision.md) and [screening](spin-screening.md). All conclusions are conditional on those inputs. Lengths in this note are in native lattice steps. Write $s^2=3/\beta$, $N$ for the native side, $H_s=1+|\log s|$ and $\|\cdot\|$ for counting norm, with the color metric $-\operatorname{tr}(XY)$. A negligible bound is $O_k(s^k)$ for every fixed $k$. A polynomial box has side at most $s^{-P}$ with $P$ fixed. The native side dominates all such powers.

## 1. Two estimates on a band

Let $D=D_A$ be the spatial covariant gradient on one slice, $(Dq)_{yz}=\operatorname{Ad}_{A_{yz}}q_z-q_y$, and $Q$ the projection off its range. Use

$$
 P_J=(I-D^*D/12)^J,\qquad
 Q_J=I-D\left[\tfrac1{12}\sum_{j=0}^{J-1} P_j\right]D^* .
$$

On a box $B$, keep the sites and only internal bonds. Write $Q_B$ for the corresponding projection extended by zero to the other bonds. A vector it returns is **exactly** transverse on the full slice, including at the boundary. All projections are orthogonal except the polynomial contractions $Q_J$.

In one time step let $A,B'$ denote its lower and upper connections, $V$ the temporal spins, $\mathcal X$ all spatial data. In this step write

$$
 W_{yz}=A_{yz}V_z(B'_{yz})^{-1}V_y^{-1},\quad
 E_{yz}=s^{-1}k(W_{yz}),\quad F=(E,-\operatorname{Ad}_{V_y}^{*} E).
$$

Here $k$ is the orthogonal Lie projection of the anti-Hermitian part. Thus $F$ is the spatial score of [spatial kinetic §2](spatial-kinetic.md), times $s$. In statements on both slices, $D,Q$ act on their direct sum. All covariances below condition on $\mathcal X$.

Put $r=\lceil s^{-1/8}\rceil$, $\eta=1/1000$. A band of thickness $L$, $1\le L\le r$, consists of $L$ consecutive third-coordinate levels. Fixed stencil collars can be included by increasing $L$ by a constant. On any predetermined polynomial box, outside a negligible event, the following bounds hold in operator norm.

1. For a bond vector $b$ supported on the band in the box,

$$
 \|(Q-Q_J)b\|\le C \sqrt{L}\,(J^{-1/4}+r^{-1/2})\|b\| .       \tag{1}
$$

The same bound holds for $Q_B-Q_J$ if the support has margin $10(s^{-1}+r+J)$ in $B$. Here $J$ is polynomial. The large margin permits using only interior estimates.

2. Let $h$ have support in a polynomial box, $\|h\|\le1$, $\|D^*h\|\le s$. Let $G_c$ be a combination, with coefficients $c$, of fixed local electric face components or products of two such components in a common frame. We allow reflected orientations, either choice of slice as base and a bounded number of terms per site. The frames use fixed-length smooth transports of bounded first derivative, with bounded incidence of the paths. The tested components are invariant under a common center rotation of the temporal spins. Their supports lie within the band and a polynomial box. Then

$$
 |\operatorname{Cov}(\langle h,F\rangle,G_c\mid\mathcal X)|
      \le C s^{1/16-3\eta}\sqrt L\,\|c\| .                        \tag{2}
$$

Also $\|\operatorname{Cov}(F\mid\mathcal X)\|_{\rm op}\le C s^{-2\eta}$ on the specified box, without a band restriction. For the linear components in (2), coefficients may be chosen after observing $\mathcal X$. This includes both halves of $F$. All the bounds are simultaneous over the indicated vectors. We never intersect good events over the whole Wilson volume.

### Two elementary trace inequalities

We record details to specify the constants that matter for growing supports. For a vector $q$ on a one-dimensional interval, a subinterval of length $L$ and a surrounding interval $I$ of length $m\ge L$,

$$
 \sum_{\rm subinterval}|q|^2
 \le C L\left(m^{-1}\|q\|_I^2+\|q\|_I\|Dq\|_I\right).          \tag{3}
$$

Average over a starting point and telescope the squared length to any endpoint. Orthogonal transport drops out. Sum the line estimates by Cauchy–Schwarz. This works also after integration in auxiliary variables.

Use ordinary forward differences $d_i$ on three axes, $d=(d_i)$, in an ordered spatial frame on a cube of side $O(r)$. Let $0\le\chi\le1$ equal one on an inner cube and vanish with a collar in the outer cube, with first differences bounded by $C/r$. Put $T=\sum_i d_i^*\chi^2 d_i$. For real arrays, or taking real parts,

$$
 \langle d^*d u,T u\rangle
 \ge \tfrac12\|\chi d^2 u\|^2-Cr^{-2}\|d u\|^2,\qquad
 \|Tu\|\le C\|du\| .                                             \tag{4}
$$

Here $d^2$ collects all ordered pairs, allowing shifts of $\chi$ by one step. Commute $d_i$ with $d_j$ in the summation by parts to pair $d_jd_i u$ with $d_j(\chi^2 d_i u)$. Use the average of the two neighboring squares as multiplier of the difference and the difference of squares times the average of $d_i u$ as the error. Young's inequality gives (4), with a fixed smaller positive coefficient if needed. Cover the band by inner cubes with bounded overlap of the outer ones. In patch estimates we sum squares on these cubes and include their fixed collars. All cutoffs and frames in (4) are independent of the spin log coordinates used below.

## 2. Spatial projection

On a prescribed collection of polynomially many small cubes of side $l=s^{-1/10+o(1)}$ use the empirical magnetic covariance and chord bounds of [spin patches §§3–4](spin-patches.md). They imply on each cube $C_0$ the elementary Neumann estimate

$$
 s\|q\|_{C_0}\le C\|Dq\|_{\rm internal}.                        \tag{5}
$$

Indeed normalize the site norm to one. If the right hand norm is more than $s$ there is nothing to prove. Otherwise in the ordered frame $\|q-\bar q\|\le C s l^2 H_s$ by ordinary Poincaré, since the connection differs from identity by $O(lsH_s)$. Transporting $q$ around any internal face bounds $|(\operatorname{Ad}_{U_p}-I)q_x|$ by the sum of its four bond differences. Divide by $s$. In counting norm one can replace the result on the left by $|[F_p,\bar q]|$ at cost $O(sH_s^2+s l^2 H_s^2)$, where $F_p=k(U_p)/s$ in this frame. For even one spatial orientation the empirical matrix of $\operatorname{ad}_{F_p}^*\operatorname{ad}_{F_p}$ is uniformly positive. Its limiting value is $3I_8$ by the single-color variance $1/2$ and the adjoint contraction six. Omitting the rim costs $O(H_s^2/l)$. Since $l^3|\bar q|^2=1-o(1)$ and the bond incidence is bounded, (5) follows.

For a unit vector $g$, write $(Q_J-Q)g=Dq$ by the polar decomposition of $D$. Then

$$
 \|Dq\|\le1,\qquad \|D^*Dq\|\le C J^{-1/2}.
$$

Indeed the singular multipliers on gradients are $(1-\lambda/12)^J$ with $\lambda$ the squared singular value. The same proof applies to the internal operator on a box. In a neighborhood of the tested support sum (5) over complete small cubes. It gives $\|q\|\le C/s$ there, without requiring any lower bound on distant cubes. Use (3) with $m$ of order $1/s$ to get $\|q\|\le C\sqrt{r/s}$ on the band enlarged by $O(r)$. In each outer cube of (4) the ordered frame makes every bond transport $I+O(rsH_s)$. Summing squares gives

$$
 \|dq-Dq\|+\|(d^*d-D^*D)q\|\le C s^{1/2}r^{3/2}H_s,
 \qquad \|dq\|\le C .
$$

To bound $d^2q$ use (4) and $\|Tq\|\le C(\|\chi d^2q\|+r^{-1}\|dq\|)$, with the weights at adjacent sites as in (4). Absorb by Young, giving

$$
 \|d^2q\|_{\rm inner}\le C (J^{-1/2}+r^{-1}+s^{1/2}r^{3/2}H_s).
$$

Use (3) a second time on $dq$, on intervals of length comparable to $r$ within the inner cubes. One can shrink them by a fixed factor and still cover the band. The last two displays give (1) by duality. In the box case the polynomial acts identically on the tested input because of its margin. This proof works also if $L$ is comparable with $r$, when the bound can be replaced by a constant.

## 3. A transverse score on the spin chamber

Use [spin loss §1](spin-loss.md) to take a polynomial active cube about both supports with margin at least $s^{-2}$, a reference, a fixed exterior and a common center branch. On the active spin variables use the convex log domain of [spin chamber (4)](spin-chamber.md), decreasing the log radius to $\tau=s^{1-\eta}$ with $\eta=1/1000$. All lower bounds on the larger domain remain valid. The smaller radius, even with a factor $1/2$, still has negligible exceptional probability by [spin precision (1)](spin-precision.md) and the fixed reference adjustment. Keep a fixed slack in the empirical tests inside the domain, as in spin chamber §2. Use $\nu$ for the restricted probability, $\mathcal V$ its potential and $\partial$ for the real log-coordinate gradient. For a log variation $u$ let $w$ be the left velocity. By [electric weight (6)](electric-weight.md),

$$
 \mathcal V''(u,u)\ge c(\|u\|^2+s^{-2}\|D_A w\|^2),\qquad
 |w_y-u_y|\le C\tau |u_y|.                                       \tag{6}
$$

On this domain $|E|\le C s^{-\eta}$ pointwise. Under left velocity the exact differentiation on a bottom-based face reads

$$
 dE(u)=s^{-1} k((D_A w)W)+[w_y,E] .
$$

The reversed step uses the top velocity $-\operatorname{Ad}_{V_y}^*w_y$ and $D_{B'}$. Its bond difference is the transported bottom difference up to $O(\tau)$ times endpoint velocities, by the plaquette identity. Hence for $f=\langle h,F\rangle$,

$$
 \|\partial f\|\le C s^{-\eta}
 \quad\text{if } \|h\|\le1,\ \|D^*h\|\le s .                     \tag{7}
$$

Indeed the leading differences against $h$ sum by parts on each slice, before comparing the two velocities. The errors from $k(\cdot W)$ cost $O(\tau/s)$ per incidence. For unrestricted $h$, the same formula bounded with (6) gives $|df(u)|\le C s^{-\eta}\|h\|\sqrt{\mathcal V''(u,u)}$. The Neumann variance argument of electric weight §2 gives the asserted unrestricted covariance bound on the chamber.

Solve $\partial_\nu^*\partial g=f-\nu f$ with Neumann boundary condition and write $U=\partial g$. In the remainder of this section norms include integration under $\nu$. The differentiated equation tested with $U$ has a nonnegative convex boundary term. From (6)–(7),

$$
 \|U\|+\|\partial U\|\le C s^{-\eta},\qquad
 \|D_A U\|\le C s^{1-2\eta},\qquad
 \left(\nu\|U\|_{\ell^2}^4\right)^{1/4}\le C s^{-\eta}.           \tag{8}
$$

For the last estimate test with $U\|U\|_{\ell^2}^2$. The new derivative term is a nonnegative square and the same boundary sign holds. Use the fixed mass in (6) and Hölder. These calculations may first be made on smooth convex inner approximations as in spin chamber §5. For the estimates below only an interior weak equation and the stated uniform norms are needed. Passing to the full convex set can equivalently be done by convergence of the integrals defining the covariance.

Let $T$ now be the sum of the patch operators of (4), each transported back from its own frame, supported near the band. On the union of the outer cubes (3) and (8) give

$$
 \|U\|_{\rm band+O(r)}\le C\sqrt r\,s^{1/2-3\eta/2},\qquad
 \|dU\|\le C s^{1-2\eta}.
$$

Use $m$ of order $1/s$ for the first estimate. For the second, the cost of the local frame comparison is $CrsH_s\|U\|_{\rm band+O(r)}$.

### Why the spatial difference is an admissible test

The test $TU$ can mix different active log bodies. Multiply by a scalar cutoff $\psi$ supported in their interior, equal to one on the radius and empirical tests with the fixed slack just described. It can be chosen Lipschitz with polynomial derivative bound, by cutting each radius and the largest eigenvalue of each empirical matrix between the two tolerances and multiplying. Use a further smooth approximation inside the gaps if desired. Count failed references and exteriors as discarded, and weight the chamber by its conditional mass $p$. Then $\mathbb E[p\nu(\psi\ne1)]$ is negligible. By Markov one may discard an additional negligible set of data and assume $p\ge1/2$ and $\nu(\psi\ne1)\le s^K$ for any sufficiently large fixed $K$. Here and below $K$ can be chosen larger than every fixed polynomial loss in the particular box under study.

In the differentiated equation the term pairing $\partial U$ with $\psi T\partial U$ is nonnegative. The term differentiating $\psi$ is negligible to any prescribed fixed precision by (8), Hölder and the polynomial derivative bound. All remaining cutoff errors have the same property since the Hessian is bounded by $C/s^2$ and $\|T\|\le C$. Thus

$$
 \nu\langle \mathcal V'' U,T U\rangle
 \le \nu\langle \partial f,TU\rangle+O(s^{10}).
$$

For a smooth inner approximation containing the cutoff support one first takes the approximation sufficiently close at fixed data. The discarded mass changes by arbitrarily little. This argument avoids imposing a spatial difference as a boundary condition on spin variables.

### Interior regularity in the direction normal to the plane

On each patch the blocks of $s^2\mathcal V''-d^*d$ have bounded incidence and are $O(rsH_s+\tau)$ in its frame. Indeed at identity plaquette and zero chart displacement the link Hessian is the covariant difference square. Varying the plaquette and the exponential chart by $O(\tau)$ changes the scaled entries by $O(\tau)$ by smoothness of the link action. The Haar term contributes $O(s^2)$. The connection contributes $O(rsH_s)$. This uses the bottom frame for the spin variation, with no smallness requirement on $V$ itself.

Apply (4), (7) and the bound on $TU$ from the first differences. Summing the patches gives

$$
 \begin{split}
 s^{-2}\|d^2 U\|_{\rm inner}^2
 &\le C r^{-2}s^{-4\eta}+C s^{1-3\eta} + O(s^{10})\\
 &\quad + C s^{-2}(rsH_s+\tau)
       \sqrt r\,s^{1/2-3\eta/2}s^{1-2\eta}
 \le C r^{-2}s^{-4\eta}.
 \end{split}
$$

Here $s^{1/2}r^{3/2}H_s=o(r^{-2})$. Use (3) on the first differences inside the patches, with intervals of length comparable to $r$. Comparing back to $D_A w$ with $w$ the left velocity of $U$, and paying $O(rsH_s+\tau)$ times the band norm of $U$, yields

$$
 s^{-1}\|D_A w\|_{\rm band}+\|w\|_{\rm band}
       \le C \sqrt{L/r}\ s^{-2\eta}.
$$

The extra frame and chart costs are bounded by the right side already at $L=1$. The same bound holds on the reversed step. Pairing the equation for $g$ with $G_c$ now gives $\operatorname{Cov}_\nu(f,G_c)=\nu\,dG_c(U)$. Differentiating a product contributes at most one factor $C s^{-\eta}$ beyond the linear derivative bound. A derivative on a moving common-frame transporter costs a constant times the sum of spin velocities at the relevant endpoints, multiplied by $C s^{-\eta}$ for each undifferentiated electric factor. Even for two factors this costs at most $C s^{-2\eta}\|U\|_{\rm band}$ in the square sum, bounded by $C \sqrt{L/r}\,s^{-3\eta}$ by (3) and (8) on intervals of length comparable to $1/s$. Each endpoint and bond occurs a bounded number of times. Cauchy–Schwarz proves (2) on this chamber.

### Returning to the original layer

The score components on both slices and the tested products are invariant under the common center of the layer. For each component of these two polynomial lists, the difference between its mean given the exterior and reference and its mean given $\mathcal X$ is negligible in second norm by [spin loss (3)](spin-loss.md). Thus the covariance of these means costs a negligible error for the whole matrix, by the polynomial list length. Within the first conditioning, replacing the full law by the restricted covariance weighted by $p$ costs a polynomial times the missing mass, by the covariance of a mixture. The same argument pays for discarded data, including the cutoff test. All components are deterministically bounded by powers of $1/s$. Average back to $\mathcal X$ and apply Markov to the error matrix norm. This proves both estimates of item 2 simultaneously for the full law. The errors can be made smaller than any fixed power outside events of any prescribed polynomially small probability. This is the meaning of the negligible exceptions in using these estimates.

## 4. Summing over the plane in the actual Hessian

Here is the form needed for [the stress calculation](planar-shear.md). Write $\|\cdot\|_2$ for counting norm followed by the joint Wilson $L^2$ norm. In the rest of the note set

$$
 J=\lceil s^{-1/12}\rceil,\quad T_0=s^{-1/500},\quad
 P=\lceil s^{-3}\rceil .
$$

Decompose a plane into disjoint squares of sides between $P$ and $2P$ on the torus. All enlargements by fixed multiples of $P$ have bounded overlap. The following convention also works for a fixed number of adjacent time layers. Consider an array $b=\sum_i b_i$ with each piece in the prescribed enlargement of square $i$, thickness $L\le C T_0$ in direction 3, and

$$
 (\mathbb E\|b_i\|^4)^{1/4}\le C a_i,\qquad A^2=\sum_i a_i^2 .
$$

The pieces can be random and can occupy many time layers. In that case the fourth moment here uses the counting norm over all those layers, which must be confined to a polynomial box for each piece. Take fixed spatial boxes $B_i$ with additional margin $P$ on every side, and use the exact projection $Q_{B_i}$ per slice. Put $b^\circ=\sum_i Q_{B_i}b_i$. All constants below are independent of the number of pieces.

First, (1) gives

$$
 \|b^\circ-Q_J b\|_2+\|Qb-Q_J b\|_2
   \le C\sqrt L\,(J^{-1/4}+r^{-1/2}) A.                          \tag{9}
$$

For the first term use bounded overlap. For the second, pair with any unit $g$ and restrict $(Q-Q_J)g$ to the tested regions. In §2 the estimates on a good piece use only the local counting norms of $Dq$ and $D^*Dq$ on its enlargement. Summing their squares over good pieces costs at most $C$ and $C/J$, respectively. The discarded input $\sum_{i\,\rm bad}b_i$ has negligible second norm relative to $A$ by bounded overlap and Hölder. This proves (9) without localizing the output of $Q$ by assumption. The same proof works with any $1\le J'\le J$ in place of $J$.

For a planar combination of the electric readings of (2) we have

$$
 \|Q\operatorname{Cov}(F,G_c\mid\mathcal X)\|_2
        \le C s^{1/16-3\eta}\sqrt L\,\|c\|.                      \tag{10}
$$

To see the summation, test against an arbitrary transverse unit vector $g$. For each input square cut $g$ off at distance $O(P)$, using a function of site position equal to one up to distance $P$ and first differences $O(1/P)$. Its divergence costs at most $C/P$ times the local norm of $g$ on the enlarged box by the product rule. Apply (2) with that local norm as multiplier. Sum by Cauchy–Schwarz and bounded overlap. On bad boxes use the polynomial bound on all entries, paying negligible expected square by the discarded input argument.

The omitted far matrix entries cost less than any power in this estimate. In fact [spin screening (1)](spin-screening.md) and the deterministic polynomial bounds give, for each fixed finite $p$, an $L^p$ bound of the form

$$
 C_p s^{-C_p}\exp[-c_p\,d/\lceil s^{-6/5}\rceil]
$$

on a conditional covariance between two fixed local components at distance $d$. This uses common-center invariance. The row and column sums of this majorant beyond $P$ are negligible by cubic shell counting. Minkowski per output and the counting convolution inequality suffice. For random inputs use $p=4$ and Hölder. Even replacing each input component's fourth norm by the bound on its entire piece costs only a polynomial per piece, since the *squared* bounds sum to a polynomial times $A^2$. The same argument applies to two linear score components.

Let $C_F$ denote the sum of the uncompressed conditional score covariances from the time layers, each extended by zero to other slices. We obtain

$$
 \|Q C_F b^\circ\|_2\le
 C\big[s^{1/16-3\eta}\sqrt{L+2J+4}
       +s^{-2\eta}\sqrt L\,(J^{-1/4}+r^{-1/2})\big] A.          \tag{11}
$$

For the input $Q_J b_i$ use (2) with the linear readings and the same cutoff on the **testing** vector. For $Q_{B_i}b_i-Q_J b_i$ use the unrestricted covariance estimate of §1 and the local version of (9). Use the far estimate just proved outside the enlarged testing boxes. The layer multiplicity is bounded because each slice meets two steps. The bad-box argument uses the fourth moment of $b_i$ and contraction of both projections. This proves (11), including when the input depends on the chosen temporal sample.

### A comparison that tolerates negative eigenvalues

Let $H$ and $\mathcal L$ be the scaled transverse spatial Hessian and the three copies of the four-dimensional covariant Laplacian of [spatial spectrum (2)](spatial-spectrum.md), on an actual full sample. Thus

$$
 H=Q(\mathcal L+R-C_F)Q\big|_{\operatorname{ran}Q},
 \qquad 0\le \mathcal L\le16.
$$

The matrix $R$ has bounded incidence with entries of size $O(s)$ in every fixed moment. This follows from the per-link proof there using [spin precision (1)](spin-precision.md) and the exponential chord bound. On a polynomial patch its maximum is $O(s^{1/2})$ except on negligible events. The entries are also deterministically bounded by a fixed constant. This controls $R b^\circ$ by $C s^{1/2} A$ in second norm.

Write $(\mathcal L b)^\circ=\sum_i Q_{B_i}\mathcal L b_i$, allowing the one-step collars in the margins. Then

$$
 \|H b^\circ-(\mathcal L b)^\circ\|_2\le C s^{1/65} A.         \tag{12}
$$

Indeed $Q\mathcal L b^\circ-(\mathcal L b)^\circ$ equals $Q$ applied to the difference before the final projection. Replace both box projections there by $Q_J$ using (9) on both inputs. On any polynomial enlargement the commutator of $\mathcal L$ with $D$ or $D^*$, with the appropriate site Laplacian on the other side, costs $C sH_s$ in operator norm on good data. Each elementary commutator of shifts is bounded by the plaquette chord. Commute through the polynomial, using contraction of every $P_j$ and summing $O(J^2)$ terms. The cost $C J^2 sH_s$ is smaller than the stated error. On bad pieces use the bounded operators. Finally include (11). The smaller exponent in its two terms is at least $1/48-3/1000>1/65$ since $L=O(s^{-1/500})$.

For an initial array $u=\sum_i u_i$ of fixed thickness satisfying the same fourth moment hypotheses let $v$ be transverse with $\|v-Qu\|_2\le C s^{1/65} A$. We conclude

$$
 \sup_{|t|\le T_0}\|e^{itH}v-Qe^{it\mathcal L}u\|_2
                 \le C s^{1/80} A .                               \tag{13}
$$

Take the Taylor polynomial of $e^{it\mathcal L}$ through degree $\lceil 200 T_0\rceil$, using it on each $u_i$ to define $b_i(t)$. The factorial bound and $\|\mathcal L\|\le16$ give negligible operator errors both for the polynomial and its derivative on this time range. Its range and the thickness of the output are $O(T_0)$ and its operator norm is at most two. Apply (12) to $b_i(t)$ and use the derivative polynomial to bound $\partial_t b^\circ(t)-iH b^\circ(t)$. Integrate against the exact unitary group on the transverse space. At both ends use (9) to return to $Q$, with the initial discrepancy at time zero. Since $1/65-1/500>1/80$, this proves (13). No lower bound on $H$ entered. In particular a tiny error in the trial vector has never been multiplied by a possibly large negative eigenvalue.

The estimates concern a source in a spatial band under the stated Wilson inputs. See [the exact redraw comparison](hessian-redraw.md) for what happens to the measured Hessian under repeated spatial response. These estimates give no decay rate for a normalized prediction as its two conditioning slices recede.
