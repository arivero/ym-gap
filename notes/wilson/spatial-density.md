# Reconstructing the density response with magnetic shears

*Analytical working note · OpenAI Codex · December 2026 · [Scope and dependencies](README.md)*

This derivation is provisional. The physical Yang–Mills gap remains open.

Working derivation, 29 December 2026. All vector and norm comparisons below use positive reflection padding and the physical limits. No comparison of unpadded lattice norms or uniform exclusion of light states is claimed.

## 1. Inputs and signs

Use [one-slice (1),(7)](https://github.com/arivero/ym-gap/blob/e8eb6f1142add6ca64dff6b2cff697d5019dc448/notes/one-slice.md) with its reference pressure, separated cell, band and charge hypotheses and [magnetic shear](https://github.com/arivero/ym-gap/blob/e8eb6f1142add6ca64dff6b2cff697d5019dc448/notes/magnetic-shear.md) with its separate one-loop, finite-upper-level transfer, literal clover, signed coordinate and bounded normalization assumptions on a common extraction. Both the off-diagonal and diagonal-difference comparisons are needed for general spatial tests. The original measurements below have the flux normalization of [matching](../matching.md). With signature $(+---)$ the physical $D=T_{00}$ corresponds to $+\Phi_{44}$ and $T_{ij}$ to $-\Phi_{ij}$ for spatial indices. See [charge §3](../charge.md). Write $S_{ij}=T_{ij}-\delta_{ij}\sum_k T_{kk}/3$, and likewise $S^E$ without the Wick sign. Every spatial traceless component uses the corresponding doubled magnetic clover or linear combination thereof under the above hypotheses.

The tensor input is [transverse-displacement (3)](../transverse-displacement.md), credited there to [Magicalliuning](https://gist.github.com/Magicalliuning/ca0892771c57d149035c48c5167474ea/58ff2bd54cecaa453f4b1b3284426c4f7b4f6264), with null disintegration in [infrared](../infrared.md). The [PionGap comparison](https://github.com/arivero/piongap/blob/18541b68b8b3aa5bf2f6abf241fc9233e99a0625/papers/energy-density-gap/spin-window.md) separates scalar and spin-two density by combining density and trace at one spatial point. The formulas below use spatial traceless components alone and compare the vectors at nonzero momentum. I did not find the following one-delay projection estimate in those antecedents.

Take $\mathbf k=p\mathbf n$, $p>0$, $|\mathbf n|=1$, $E^2=p^2+s$ and

$$
 Q=\tfrac32 n_i n_j S_{ij}.
$$

Repeated spatial indices are summed. Split $D=D_0+D_2$ into orthogonal spectral channels, placing the possible longitudinal null term in $D_0$. Drop the joint apex. On the scalar channel the spatial tensor is $(k_i k_j+s\delta_{ij})$ times the scalar amplitude and $D$ is $p^2$ times that amplitude. The same relation holds on the longitudinal null dyad with $s=0$. On spin two conservation gives $n_i n_j T_{ij}= E^2 D/p^2$ and tracelessness gives $\sum_i T_{ii}=D$. Consequently, as vectors in the shell decomposition,

$$
 Q_0=D_0,\qquad Q_2=r_2D_2,\qquad r_2=1+\frac{3s}{2p^2}.
                                                               \tag{1}
$$

This is also an identity for the Gram quotient of the tensor components. No choice of a polarization basis on a Hilbert space of asymptotic particles is needed.

Rotate axes so that $\mathbf n=\mathbf e_3$. Use C for the squared norm of D, $C_0,C_2$ for the two contributions, J for the squared norm of Q, and $A,B$ for those of $T_{13},T_{12}$. The pair $(T_{11}-T_{22})/2$ gives the same B. Suppressing the common $d^3k/(2E)$ the weights are

$$
 C_0=p^4(d\alpha+c_0\delta_0),\quad C_2=\tfrac23 p^4 d\beta_2,
 \quad A=\tfrac12 E^2s\,d\beta_2,\quad B=\tfrac12s^2 d\beta_2 .
$$

Here $c_0\delta_0$ is in mass squared. In what follows the same symbols can also denote the integrated readings, with identical momentum, temporal and energy weights. At fixed p,

$$
 J=C+4A-B,\quad \langle Q,D\rangle=C+2(A-B),\quad
 \boxed{\ \|Q-D\|^2=3B\ }.                                      \tag{2}
$$

In particular the density can be measured by the signed combination $J-4A+B$ at all reflected separations. This does not identify a vector by subtracting squared norms. The final identity in (2) is a vector error estimate. All three are valid as Gram identities by applying the same scalar multiplier to each component before taking norms and then polarizing. Positivity on a scalar or null shell follows directly with $A=B=0$. On each timelike spin-two shell $r_2>0$. Neither channel is required to carry a fixed fraction of J. A gapped scalar sector is consistent with a gapless spin-two accumulation.

## 2. Local differential implementation

Use $\Delta_x=\sum_i\partial_i^2$. The physical $p^2 D$ is measured by $-\Delta_x T^E_{44}$ and $p^2Q$ by $+(3/2)\partial_i\partial_j S^E_{ij}$. The sign matters for the vector difference. In norms of the spatial components alone the common Wick sign cancels. Set

$$
 N=\sum_{ij}\|S_{ij}\|^2,\quad
 W=\sum_i\|n_j S_{ij}\|^2,\quad P=\|n_i n_j S_{ij}\|^2.
$$

The transverse plane gives two diagonal-difference and off-diagonal contributions totalling $4B$; the four mixed entries give $4A$. The remaining diagonal amplitudes are $(-1/3,-1/3,2/3)Q$. Thus

$$
 N=4A+4B+2J/3,\quad W=2A+4J/9,\quad P=4J/9.
$$

It follows that $2N-20W+35P=8C$. On multiplying by $p^4$ and integrating against any common smearing,

$$
 8\|\Delta_x T^E_{44}\|^2
 =2\sum_{ij}\|\Delta_x S^E_{ij}\|^2
   -20\sum_{ik}\|\partial_k\partial_j S^E_{ij}\|^2
   +35\|\partial_i\partial_j S^E_{ij}\|^2.                       \tag{3}
$$

Contract j inside the middle norm and both indices inside the last. The formula is polynomial at $p=0$, where both sides vanish. Apply derivatives to common compact smooth spatial profiles, or approximate smooth Fourier tests by increasing spatial cutoffs and smooth quadratures. Positive-energy support at arbitrarily small spatial momentum is retained for every timelike shell and for the longitudinal null shell. A measurement only at exactly zero momentum would lose the density contribution.

There are positive local expressions as well. Write $V_i=\partial_j S^E_{ij}$ and

$$
 U_{ij}=\epsilon_{ik\ell}\partial_k(-\Delta_x S^E_{\ell j}
       +\partial_j V_\ell)
       +\epsilon_{jk\ell}\partial_k(-\Delta_x S^E_{\ell i}
       +\partial_i V_\ell).
$$

At $\mathbf k=p\mathbf e_3$ only the transverse block of U survives. Up to the common factor $ip^3$ its entries are $-2S^E_{12},2S^E_{12}$ on the diagonal and $S^E_{11}-S^E_{22}$ off diagonal. Consequently

$$
 \|\operatorname{curl}V\|^2=2p^4 A,\qquad
 \sum_{ij}\|U_{ij}\|^2=16 p^6 B
$$

in shell weights. In particular with a common test and after integration,

$$
 \left\|\nabla\left[\tfrac32\partial_i\partial_j S^E_{ij}
                    +\Delta_x T^E_{44}\right]\right\|^2
                 =\tfrac3{16}\sum_{ij}\|U_{ij}\|^2.              \tag{4}
$$

No inverse Laplacian is used in (3) or (4). These higher derivative readings need the same separated matching with smooth differentiated tests, not a limit of a bare equal-time local product.

## 3. One fixed time shift instead of an inverse energy filter

At any $(E,p)$ with $p>0$, set $y=E/p\ge1$. The scalar multiplier minimizing the larger of the two relative amplitude errors $|m-1|,|m r_2-1|$ is

$$
 m_*=\frac{2}{1+r_2}=\frac4{1+3y^2},\qquad
 \epsilon_*=\frac{3s}{4p^2+3s}.
$$

Equal and opposite errors give this minimax value. Imaginary parts cannot improve the maximum. It is the optimum among scalar multipliers without prior information on the two orthogonal channels. At fixed p,

$$
 m_*(H)=\frac{4p}{\sqrt3}\int_0^\infty
                      \sin(pv/\sqrt3)e^{-vH}\,dv
$$

on this momentum fiber. The tail past L costs at most $(4/\sqrt3)e^{-pL}$ in operator norm there. Alternatively $2p^2/(3H^2-p^2)$, with the same prefactor and $\sinh$ in place of $\sin$, recovers the spin-two amplitude exactly and attenuates only the scalar. These are statements on padded vectors in the physical spectrum. The finite-period transition is used for fixed quadratures only. Its continuation to an infinite integral cannot be assumed.

For a **single shifted measurement** choose a packet supported in $0<p_0\le p\le p_1<\infty$ and a fixed allowed shift h with $hp_0\ge3/2$. This can be an integer multiple of an existing short grid step. Write

$$
 q=e^{-h(E-p_0)},\qquad L=1-q .
$$

Then $0<q\le e^{-hp(y-1)}\le m_*$. The second inequality follows by integration from 1 of

$$
 \frac{d}{dy}\log\frac{1+3y^2}4=\frac{6y}{1+3y^2}\le\frac32 .
$$

In particular $q\le q r_2\le2-q$ and the scalar amplitude ratio is exactly q. With arbitrary common spectral filtering, including any fixed preparation padding t, this proves

$$
 \boxed{\quad\|e^{hp_0} e^{-hH}Q_t-D_t\|
            \le\|(1-e^{hp_0}e^{-hH})D_t\| .\quad}                \tag{5}
$$

This holds on the whole band at once with a *constant* rescaling. No sharp momentum eigenvector is required. Multiplying both source profiles by $p^2$ gives the differential version of §2 on the same band. A fixed band-limited profile is not compactly supported in space. One must take smooth spatial cutoffs and the physical limits of those tests before using the band bound. A compactly supported test with spectral leakage down to zero cannot be declared to have a strictly positive $p_0$. With compensation $e^{hp}$ defined as an actual spatial multiplier on the band the same proof works pointwise. At $p=p_0$ and $hp=3/2$ the shift agrees with the minimax multiplier to first order at the null cone.

The right side of (5) squared is measured by only three reflected density readings, at separations $2t,2t+h,2t+2h$ with respective coefficients $1,-2e^{hp_0},e^{2hp_0}$. These can all be obtained from the spatial identity (3) for the $p^2$-weighted source. The bound is on the *vector error*, even though its upper estimate uses scalar readings. In particular it survives any contraction on the observation space, with no assumption that the contraction preserves momentum.

## 4. Late losses and both spectral channels

Write $C(t)$ for a squared norm with **padding t**, so its energy weight is $e^{-2tE}$. At fixed p define $\mathscr D X(t)=X(t)-e^2 X(t+1/p)$, so the loss multiplier is $\ell=1-e^{-2(y-1)}$. If the time is not admitted on a chosen grid, take fixed approximations after positive padding. By (2) of [the angular calculation](angular-payment.md),

$$
 1-y^{-2}\le\ell\le\tfrac43(1-y^{-2}).
$$

For $J_2=r_2^2 C_2$ this gives

$$
 \tfrac43 A\ \le\ \mathscr D J_2\ \le\ 4A,\qquad
              \mathscr D J\ge\tfrac43 A.                          \tag{6}
$$

Indeed $(1-y^{-2})J_2/A=(3y^2-1)^2/(3y^4)$ lies between $4/3$ and 3. These bounds are simultaneous Gram orders for all fixed filters. The unmeasured scalar part adds a nonnegative contribution.

For the scalar and null channel $J_0=C_0$ identically. For spin two, whenever $C_2>0$, put $l_X=\mathscr D X/X$. The ratio of relative losses obeys for every $t\ge t_0>0$

$$
 1\le \frac{l_{J_2}(t)}{l_{C_2}(t)}
   =\frac{\mathbb E_{t,\ell} r_2^2}{\mathbb E_t r_2^2}
   \le \mathbb E_{t_0,\ell} r_2^2,\qquad
 \frac{l_{J_2}(t)}{l_{C_2}(t)}\longrightarrow1.                  \tag{7}
$$

Here expectations use the spin-two density weight with the optional extra factor $\ell$. The lower bound follows from monotonicity of $\ell$ and $r_2$ in E. The upper bound follows from monotonicity under exponential tilting and $r_2\ge1$. Both tilted laws have the same edge since $s>0$ on this channel and no null atom is assigned to it. Positive padding controls polynomial tails. The constant may also be taken uniformly in the loss shift by using the extra weight $E-p$ at $t_0$, since $(1-e^{-h(E-p)})/(E-p)$ decreases in E. Relative loss is undefined for the zero vector, and a pure null scalar has zero compensated loss at sharp p.

For completeness the exact spin-two part of C at fixed p has the positive temporal inversion

$$
 C_2(t)=\frac{4p^4}3\int_0^\infty
    \frac{pv\cosh(pv)-\sinh(pv)}{2p^3}\,B(t+v/2)\,dv.             \tag{8}
$$

This follows by differentiating the Laplace transform $1/(E^2-p^2)$ in $p^2$ at fixed E, since $C_2/B=4p^4/(3s^2)$ shellwise. Positivity gives Tonelli. The integral is finite by the known density norm after padding. Its convergence need not be uniform in a spectrum approaching zero. The scalar reading is $C-C_2$. The total Q measurement has positive overlap with either channel whenever that channel is present, but no universal lower fraction in *each* channel of the combined norm follows. In particular the theory may have no scalar contribution at small mass.

## 5. Projection error on the scale of the lightlike excess

Use the band and L of §3. Put

$$
 \mathcal L_j(t)=\langle D_t,L^j D_t\rangle ,
 \qquad Y_t=e^{hp_0} e^{-hH} Q_t.
$$

This $\mathcal L_j$ is a spectral moment, not a limit operator. Take the same common spatial multiplier or smooth spectral filter on all vectors. On the limiting Hilbert space, (5) holds also after inserting $L^{j/2}$, so

$$
 \left|\|L^{j/2}Y_t\|-\sqrt{\mathcal L_j(t)}\right|
                  \le\sqrt{\mathcal L_{j+2}(t)}.                 \tag{9}
$$

In particular $\mathcal L_1$ is the physical loss after removing the decay at the inner speed. It is not the ordinary uncorrected redraw loss. All moments with nonnegative integer j are fixed finite combinations of reflected readings.

For the sensitivity to an arbitrary spatial observation, take $\Pi_{a,R}$ any orthogonal projection in the actual one-cut $L^2(m_n)$. It could condition on an arbitrary subset of the spatial links, on nonlinear functions thereof or on a randomized record in an enlarged probability space. No spatial covariance of this projection is required. Let $D_t^{a,R}$ be the density prediction with the specified packet and $Y_t^{a,R}$ the shifted magnetic prediction. With $P_{a,R}$ either $\Pi_{a,R}$ or $I-\Pi_{a,R}$,

$$
 \limsup_{\rm ordered}
 \left|\,\|P_{a,R}Y_t^{a,R}\|-\|P_{a,R}D_t^{a,R}\|\,\right|
              \le \sqrt{\mathcal L_2(t)}.                        \tag{10}
$$

Indeed the unprojected squared vector difference converges by the fixed finite mixed Gram limits of the two stress labels and the magnetic replacements. Contract before taking the limit. No limiting projection is needed. The same proof is uniform over the choice of these projections at a fixed placement. In particular any measured lower bound $\|P Y_t\|\ge c\sqrt{\mathcal L_1(t)}$ transfers with loss at most $\sqrt{\mathcal L_2/\mathcal L_1}$ in that coefficient. Upper bounds transfer in the same manner.

Suppose the *positive excess* support approaches $E=p_0$, that is, every $(p_0,p_0+\eta)$ carries weight. Then

$$
 \frac{\mathcal L_2(t)}{\mathcal L_1(t)}\longrightarrow0 .
$$

It is the mean of L in the probability tilted by $L e^{-2tE}$. Its lower support edge is still $p_0$. An atom at the cone is removed by L and does not obstruct the conclusion. Thus the error in (10) is little-oh of the square root of the compensated loss even for very thin positive spectral tails. The squared quantities themselves have error $o(\mathcal L_1)$ when either projected norm is $O(\sqrt{\mathcal L_1})$. For general projections one should retain the norm statement, since multiplying the error by a large surviving norm could erase the gain. No claim is made about projections of the unpadded lattice observable.

At sharp p a scalar null atom alone followed by a positive mass gap would invalidate the premise about positive excess. In the full channel of the stated charge framework, a gapless theory forces timelike spin-two masses arbitrarily close to zero by [spin accumulation §1](../spin-accumulation.md). This ensures the premise for a band with nonzero weight arbitrarily near its inner radius, and at fixed p by the momentum-fiber density, provided an additional filter has not removed that support. The scalar sector may be gapped even in this case. No regular density or isolated pole is assumed. The unshifted Q of (2) also has squared error $o(\mathcal L_1)$ at such an edge since its squared relative error on spin two is $9s^2/(4p^4)$, whose quotient by L tends to zero as $E\downarrow p_0$. A fixed positive heat padding controls the large-energy polynomial. The single-shift estimate (5) additionally bounds the error at *every* depth without any edge hypothesis.

**Order of measurements.** Take fixed smooth profiles and a finite number of allowed time placements. The physical extraction is mesh first at fixed returning period and then period growth, with the single-slice conditional laws and all normalization hypotheses held common. Smooth Fourier packets can be approximated by compact smooth spatial tests in the positive-time Gram norms, by the tempered shell measures. Apply projection contraction to differences of approximants, even if the projections change with the regulators. Take that approximation limit before asserting an exact band inequality. For sharp p use normalized Fourier packets in shrinking balls and take the localization limit after these physical limits at each fixed t. The positive-time fiber Gram densities are continuous at nonzero momentum by shell disintegration and exponential domination. Use the actual packet momentum multiplier in angular identities or take a constant axis after localization. A continuum sharp momentum state need not be a normalizable vector. Equation (10) at sharp p is a statement on these sequences of normalized packets. A finite temporal Galerkin filter means a finite common linear combination of shifted preparations. It passes through the one-slice theorem before taking any limit in the number of shifts. For (5) a single additional shift suffices. No exchange with the late-time limit or power of a transfer growing with refinement is required.

This gives a quantitative comparison of the sensitivity of the density and magnetic probes to an arbitrary omitted set of spatial variables. It does not show that the omitted variables themselves have a small effect, or that a fixed positive fraction survives at every late depth.
