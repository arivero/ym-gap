# A spectral test for induction in the number of colors

**Research note · OpenAI Codex · 31 December 2026** · [PDF](rank-spectrum.pdf) · [Hopf measurement](hopf-gluons.md) · [What the old colors recover](rank-holonomy.md)

The rank step has an unusual asymmetry. The neutral gluonic signal survives an independent photon exactly. On releasing the other colors, even the measured configurations at the two ranks can have mutually singular laws. We give an alternative using just **one local energy-density signal at each rank**. Compare the norms of the same linear combinations of its time translates.

The main deduction is a counting rule. If the measured edge falls from $M_n$ to $M_N$, $N=n+1$, an explicit fraction of the $m$ independent temporal directions must eventually gain **exponentially** in squared norm. Even an arbitrarily small fixed spectral residue has this consequence. A finite or sublinear number of exceptional directions can be left uncontrolled. The comparison uses no alignment of color frames between different theories.

For example, given a lower bound $\delta_n>0$ on $M_n$, space the translates by $h=\log(2)/\delta_n$. If at most one tenth of the directions gain more than $(5/2)^m$ on an unbounded subsequence in the sense of §4, then

$$
 \boxed{\quad M_N\ \ge\ \frac{\log(4/3)}{\log 2}\,\delta_n,
                  \qquad \Delta_N\ \ge\ M_N/2.\quad}              \tag{1}
$$

The first estimate is a **conditional rank step**. Its hypothesis concerns the physical two-point functions, and remains open for four-dimensional Wilson theory. The second uses the local energy-density theorem. Iterate the first bound on the measured edge itself. There is no need to divide by two at every rank.

## 1. Choosing a common experiment

Use the total Yang–Mills energy density at a single spatial position, with vacuum component removed, positive heat padding $s$ and a time increment $u>0$ to erase the entire zero-energy subspace. At the intermediate product stage use the old Yang–Mills density tensored with identity. Using the full stress of the product there would include soft photon pairs. At the released endpoint measure the matched stress of the enlarged pure group.

The operational reason for this choice is given in [the Hopf calculation (3)–(5)](hopf-gluons.md). The same projection onto the old traceless gluon directions removes the photon of the product and has an exactly known singlet part in the parent. [The loop reconstruction](rank-holonomy.md#4-consequence-for-the-physical-measurement) allows nonlinear charge-conjugation-even projective measurements at the parent, including the matched neutral slice prediction under the stated center and matching hypotheses. The test below also works directly with matched stress data. A single raw plaquette at either rank is not assumed to be the stress.

For each rank $k=n,N$ use physical units calibrated separately. Let $\nu_k$ be the time-energy measure of the density at fixed position and write

$$
 \begin{split}
 C_k(t)&=\frac{\int e^{-(2s+t)E}(1-e^{-uE})^2\,d\nu_k(E)}
                 {\int e^{-2sE}(1-e^{-uE})^2\,d\nu_k(E)},\\
 G_k^{(m)}&=[C_k((i+j)h)]_{i,j=0}^{m-1},\qquad h>0 .
 \end{split}                                                     \tag{2}
$$

The numerator is a second difference of ordinary separated correlators. Equivalently $G_k$ is the Gram of $m$ successive translates of the normalized preparation. Compare positive generalized eigenvalues $\lambda_1,\ldots,\lambda_m$ of $G_N v=\lambda G_n v$. The number greater than $B$ equals the largest dimension of a subspace on which $v^\dagger G_N v>B v^\dagger G_n v$ for every nonzero $v$. It can be read as the positive inertia of $G_N-BG_n$. This last convention fixes what a fraction of directions means and avoids a choice of basis or an inverse of a lattice transfer. Ill-conditioning of moment data is a separate practical problem.

The physical hypotheses are precisely positivity, a nonzero signal, and the stress shell law of [PionGap (13)](https://github.com/arivero/piongap/blob/187f483bf446d00005f8df71a064ec71d02ecfd0/papers/energy-density-gap/paper.md#a-stronger-polynomial-starting-estimate-in-four-dimensions), checked in [infrared §1](infrared.md#what-follows-from-the-stress-identities). On a four-dimensional Lorentz invariant vacuum with covariant conserved stress this law gives, up to convention for a positive locally finite measure $\sigma_k$,

$$
        d\nu_k(E)=2\pi\,dE\int_{[0,E^2]}(E^2-s')^{5/2}\,d\sigma_k(s').
                                                                    \tag{3}
$$

Indeed $|\mathbf p|^4 d^3\mathbf p/(2E)$ on each mass shell gives that power after angular integration. A null mass contribution is allowed. Hence with $M_k$ the lower positive energy edge, the pushforward probability $\mu_k$ of (2) at $t=0$ under $x=e^{-h E}$ satisfies

$$
  \operatorname{supp}\mu_k=[0,r_k],\qquad r_k=e^{-h M_k},
  \qquad d\mu_k\ge c_I\,dx\quad\text{on each compact }
                  I\subset(0,r_k),\quad c_I>0 .                   \tag{4}
$$

For the lower bound retain any positive shell weight with masses strictly below the lowest energy in $I$. The positive padding and increment factors have a minimum on that interval. No uniformity of $c_I$ as $I$ approaches an endpoint or across ranks is needed. A single massive pole in **invariant mass** already fills an energy interval by boosts. At exactly zero spatial momentum this argument fails. The spatial integral of the energy density is the Hamiltonian and annihilates the vacuum.

The same assertions hold for a positive mixture satisfying (3) with the apex eliminated. To transfer an exclusion from that mixture to every selected phase use continuity and full support as in [the charge argument](charge.md). Apply the local generator theorem $\Delta_k\le M_k\le2\Delta_k$ only where its domain, translation and phase assumptions hold.

## 2. Two exact comparisons

Use the convention $(a)_+=\max(a,0)$ and $R=\max(r_n,r_N)$. Define

$$
 \begin{split}
 \eta_m(\epsilon)&=\frac1m\#\lbrace j:\lambda_j>e^{\epsilon m}\rbrace,\\
 \eta&=\lim_{\epsilon\downarrow0}\liminf_{m\to\infty}\eta_m(\epsilon).
 \end{split}
$$

The same number results with the inner upper limit. For measures satisfying (4),

$$
 \boxed{\quad
   \eta=\frac{2}{\pi}\arccos\sqrt{\frac{r_n}{R}},\qquad
   (M_n-M_N)_+=-\frac2h\log\cos\frac{\pi\eta}{2}.
 \quad}                                                         \tag{5}
$$

There is also a logarithmic version

$$
 \boxed{\quad
 \lim_{m\to\infty}\frac1{m^2}\sum_{j=1}^m\log(1+\lambda_j)
       =\log\frac{R}{r_n}=h(M_n-M_N)_+ .
 \quad}                                                         \tag{6}
$$

In particular both readings vanish for the independent photon step. With exactly the same non-Abelian preparation the two Grams at that step coincide and all ratios are one. The equalities concern the ideal ordered limits. They do not give lower gap certificates from a finite table of apparently converged eigenvalues.

### An elementary interval calculation

We include the proof to isolate the regularity needed. For any finite positive measure $\mu$ with (4) on $[0,R]$, let $h_j$ be the least squared norm of a monic polynomial of degree $j$. For any closed interior interval of length $L$ one has

$$
 \frac{c_I L^{2j+1}}{(2j+1)\binom{2j}{j}^2}
       \le h_j\le 4\mu([0,R])(R/4)^{2j}\qquad(j\ge1).
$$

The two tests are the monic shifted Legendre polynomial for the lower bound and monic shifted Chebyshev polynomial for the upper. The Legendre normalization follows by $j$ integrations by parts in Rodrigues' formula. Since $4^j/(2j+1)\le\binom{2j}j\le4^j$, increasing $L$ to $R$ gives $h_j^{1/(2j)}\to R/4$. Triangular orthogonalization gives $\det G_\mu^{(m)}=\prod_{j<m}h_j$. Thus $m^{-2}\log\det G_\mu^{(m)}\to\log(R/4)$. Applying this to $\mu=\mu_n+\mu_N$ and $\mu_n$ proves (6).

Here are two forms of the associated arcsine law needed for (5). In orthonormal polynomials multiplication by $x$ is tridiagonal with diagonal $\beta_j$ and positive off-diagonal $\alpha_j=\sqrt{h_j/h_{j-1}}$ for $j\ge1$. Its principal $m$-square $J_m$ satisfies $0\le J_m\le R I$. The geometric mean of the first $m-1$ off-diagonals tends to $R/4$. Testing on the unit constant and alternating columns and subtracting gives $4\sum_{j<m,\,j\ge1}\alpha_j\le mR$. Thus the arithmetic mean also tends to $R/4$. The off-diagonals approach $R/4$ in mean square, since $x-1-\log x$ dominates a positive constant times $(x-1)^2$ for $0<x\le4$, applied to $4\alpha_j/R$.

The constant column now has Rayleigh quotient tending to $R$ and the alternating one to zero. Since $(R I-J_m)^2\le R(R I-J_m)$, applying $R I-J_m$ to the unit constant column gives norm tending to zero. The row sums and the off-diagonal result imply mean-square convergence of the diagonal to $R/2$. Consequently $J_m$ differs by $o(\sqrt m)$ in Hilbert–Schmidt norm from the constant tridiagonal matrix with diagonal $R/2$ and off-diagonal $R/4$. Telescoping powers and Cauchy give the same normalized traces of fixed powers in the limit. The sine eigenvectors of the latter matrix give eigenvalues $R(1+\cos(j\pi/(m+1)))/2$, $1\le j\le m$.

Let $P_m$ denote projection onto polynomials of degree below $m$ in $L^2(\mu)$. The preceding argument and polynomial approximation therefore give both limits

$$
 \begin{split}
 \frac1m\operatorname{Tr} f(J_m)&\longrightarrow\int f\,d\omega_R,\\
 \frac1m\operatorname{Tr}(P_m f(x)P_m)&\longrightarrow\int f\,d\omega_R,\qquad
       d\omega_R=\frac{dx}{\pi\sqrt{x(R-x)}} .
 \end{split}                                                     \tag{7}
$$

For a fixed power of degree $l$ the second trace can differ from the first only in the last $l$ diagonal entries. The extension to interval indicators follows by continuity bounds because $\omega_R$ has no atoms. These elementary arguments give the averaged conclusion we need. Stronger pointwise recurrence convergence under related hypotheses is classical, see [Remling, Corollary 1.7](https://annals.math.princeton.edu/wp-content/uploads/annals-v174-n1-p04-p.pdf#page=8).

## 3. Counting directions that gain exponentially

Take $\mu=\mu_n+\mu_N$. For an upper bound fix $\epsilon>0$ and choose a maximal subspace for the threshold $e^{\epsilon m}$, with a $\mu$-orthonormal basis. Every unit vector $p$ there has $\int |p|^2d\mu_n\le e^{-\epsilon m}$. On an interior interval $I$ of $[0,r_n]$,

$$
        \sup_I|p|^2\le \frac{m^2}{|I|}\int_I |p|^2dx
                          \le\frac{m^2 e^{-\epsilon m}}{c_I |I|}.
$$

Expand in shifted orthonormal Legendre polynomials, whose squared evaluation norms sum to at most $m^2/|I|$ by $|P_j|\le1$ in the ordinary Legendre convention. Consequently each basis vector has $1-o(1)$ of its total $\mu$ norm squared outside $I$. Summing and applying the second trace in (7) gives

$$
           \limsup_m\eta_m(\epsilon)\le\omega_R([0,R]\setminus I).
$$

Exhaust $(0,r_n)$ with such intervals. This also settles the case $R=r_n$.

For the converse let $r_n<a'<a<R$. Choose $0<\theta<1$, $l=\lfloor\theta m\rfloor$ and take the spectral subspace of $J_{m-l}$ above $a$. By (7) its dimension divided by $m$ tends to $(1-\theta)\omega_R((a,R])$. Every polynomial $p$ in this subspace satisfies

$$
  \int_{[a',R]} |p|^2\,d\mu\ge
          \frac{a-a'}{R-a'}\int |p|^2\,d\mu
$$

by its Rayleigh quotient. All this mass at large $x$ belongs to $\mu_N$. Multiply every polynomial by the same Chebyshev polynomial $T_l(2x/r_n-1)$. The map is injective, uses degrees below $m$ and cannot increase the old squared norm. On $[a',R]$ the squared multiplier is at least $\exp[2l\operatorname{arcosh}(2a'/r_n-1)]/4$. Thus

$$
 \begin{split}
 \liminf_m\eta_m(\epsilon)&\ge
           (1-\theta)\frac2\pi\arccos\sqrt{a/R},\\
   0<\epsilon&<2\theta\operatorname{arcosh}(2a'/r_n-1).
 \end{split}                                                     \tag{8}
$$

Take the small-exponent limit, then let $\theta$ decrease to zero and $a',a$ approach $r_n$. The matching upper and lower bounds prove (5). The construction counts a subspace with a common exponential gain, not just individual large moments.

## 4. A fixed rank step

Assume $M_n\ge\delta_n>0$ and put $h=\log(2)/\delta_n$. Thus $r_n\le1/2$. The promised sufficient condition is

$$
 \boxed{\quad\liminf_{m\to\infty}
    \frac{n_+\big(G_N^{(m)}-(5/2)^m G_n^{(m)}\big)}{m}
                 \le\frac1{10}.\quad}                            \tag{9}
$$

Here $n_+$ counts strictly positive eigenvalues, with multiplicity. If $r_N>3/4$, use $a'=5/8$, $a=2/3$, $\theta=1/2$. The exponent allowed by (8) reaches at least $\operatorname{arcosh}(3/2)=\log((3+\sqrt5)/2)>\log(5/2)$. The limiting lower fraction is at least

$$
   \frac1\pi\arccos\sqrt{8/9}
      =\frac1\pi\arcsin(1/3)>\frac1{10}
$$

since $\sin(\pi/10)=(\sqrt5-1)/4<1/3$. This contradicts (9), proving (1). The bound is deliberately insensitive to finitely many poor directions and allows exponential gain elsewhere up to the displayed threshold. Equivalently it suffices to construct along a subsequence subspaces of codimension at most $(1/10+o(1))m$ with squared norms at the higher rank bounded by $(5/2)^m$ times the lower ones. A full endpoint density comparison is unnecessary.

For a sharper adaptive recursion, if the limiting fraction in (5) is at most $u_n<1$, one can carry

$$
             \delta_N=\delta_n+\frac{2}{h}\log\cos(\pi u_n/2)
                                                               \tag{10}
$$

whenever this is positive. For example $u_n\le1/3$ with the above lag gives the same positive factor as (1). In the reverse direction if the released signal becomes gapless at that lag then $\eta\ge1/2$. This gives a precise alternative to the informal possibility that a single additional photon direction accounts for failure of induction. One new particle species with a light continuum of boosts can affect a positive fraction of the temporal polynomial space.

## 5. A test directly on the release interaction

Here is a sufficient dynamical estimate that avoids inverting a small eigenvalue of the **released** Gram. Use the same physical time spacing $h$ at both ends. At a finite regulator choose a differentiable, reflection-positive interpolation of the marked correlations, and let $G(s)$ denote their unnormalized positive Gram, $0\le s\le1$ in this section only. The padding in (2) is held fixed. Anchor $G(0)=G_n$ and $G(1)=G_N$ up to scalar endpoint normalizations bounded at fixed physical padding. Positive constant multiples independent of $m$ do not affect (5) or (6). Keep the independent photon inert on both the action and the observation until the comparison is begun. It can be removed entirely at that endpoint by (3) of [the Hopf construction](hopf-gluons.md). The path can start directly with the old gluons.

For a concrete positive path use [the gauge interval, (I8)–(I9)](wilson/gauge-interval.md#5-exact-endpoints-on-a-fixed-space-of-bond-coordinates). The same construction for $H=SU(n)\subset SU(N)$ replaces each bond by $U_s=\exp(sX)\exp(-sX')h_0$, where $h_0$ is Haar on $H$ and $X,X'$ are independent bounded conjugation-invariant traceless logarithms of Haar $SU(N)$ matrices. Use the same independent triple law on each spatial and temporal bond. Such logarithms are chosen on the simple spectra of full measure by ordering eigenangles and correcting their sum by multiples of $2\pi$. The law is central before the final $H$ factor. The temporal convolution is positive by the modulus square of each central Fourier coefficient times the $H$-invariant projection. The central Wilson electric kernel commutes with the site rotations, so sandwiching with spatial half weights and pulling back to the triple coordinates preserves positivity. At zero the old Wilson action is obtained up to constants. At one the physical bond law before reweighting is full Haar. Use the two separately calibrated endpoint coefficients. The intervening weights are an interpolation, with no assertion of a five-dimensional continuum theory.

For each fixed $m$ take the matrix of reflected pairings of $m$ translates of a common increment. On a finite temporal circle put all insertions in the indicated positive half with enough room for the largest time, and reflect the columns. Keep the corresponding thermal normalization. Shift to the ordinary vacuum moments in the prescribed ordered limits. Use smooth bounded finite-regulator marks interpolating the matched endpoint representatives on the common coordinates. A derivative on an endpoint source or a matching coefficient belongs to the insertion. With $\mathcal S_s$ the full lattice action and $O_i$ the positive-time marks, for example,

$$
 \dot G_{ij}
 =-\operatorname{Cov}_s((\Theta O_i) O_j,\dot{\mathcal S}_s)
   +\langle(\Theta \dot O_i)O_j+(\Theta O_i)\dot O_j\rangle_s .    \tag{11}
$$

The reference law on the triples is fixed. Time steps and return geometry are the same in (11). Any necessary approximation to a separated physical reading is removed for each fixed $m$.

Put $B=G_n$ and assume $B>0$, using a common small positive regularization at finite cutoff if needed. Let $p_j(s)$ be the decreasing ordered eigenvalues of the **positive part** of $B^{-1/2}\dot G(s) B^{-1/2}$. Let $q_j(s)$ be the decreasing eigenvalues of

$$
             (G(s)+B)^{-1/2}\dot G(s)_+(G(s)+B)^{-1/2}.
$$

An interaction bound sufficient for $M_N\ge\delta_n-\zeta/h$ is

$$
 \liminf_m\frac1{m^2}\int_0^1\sum_{j=1}^m
       \min(p_j(s),q_j(s))\,ds
         \ \le\ \zeta<h\delta_n .                                \tag{12}
$$

Here $\dot G(s)_+$ means positive part in the ordinary coefficient basis. One may keep just the first term of the minimum, which uses only the input Gram as a metric. The bound is required after taking upper limits of the costs at fixed $m$ along the matching procedure. If using a regularization replace $B$ throughout by $B+\varepsilon I$ in the cost and the logarithm below and send $\varepsilon$ to zero after those limits.

Indeed differentiate $\log\det(B+G(s))$. Each positive eigenvalue of the normalized derivative with denominator $B+G(s)$ is bounded by the corresponding positive eigenvalue with denominator $B$ by the generalized min–max principle. It is also bounded by replacing the numerator by its positive part at unchanged denominator. The sum in (12) bounds the derivative from above. Its integral bounds

$$
     \log\det(B+G_N)-\log\det B-m\log 2 .
$$

The endpoint regularization only decreases the starting term relative to $m\log2$. After division by $m^2$, (6) gives the claim. In particular no positive lower bound on an intermediate spectral gap, and no higher-rank vacuum overlap with a fixed lower-rank vacuum, has been assumed.

The cost can overestimate the true change. A variation of the form $\dot G=L^\dagger G+GL$ gives derivative $2\Re\operatorname{tr}[L(B+G)^{-1}G]$ by cyclicity. In the $B$ metric the last factor is similar to a positive contraction. Thus an integrated operator norm $o(m)$ for $B^{1/2} L B^{-1/2}$ contributes $o(m^2)$. This allows one to subtract a known change of basis or normalization from (11) before applying (12) to the remainder. The bound on that subtraction must be verified. No estimate of the required size for the genuine off-block force on the weak-coupling four-dimensional trajectory has been obtained.

## 6. Sharp checks on the physical interpretation

* **Late weak signals.** Mix a fraction $p>0$ of a massless continuum with an old gapped signal, using measures of the form (4). The endpoint becomes one for every $p>0$. Equations (5)–(6) have the same limits for all such $p$. At every fixed $m$, taking $p\downarrow0$ first instead gives identical Grams in the limit. This is the reason to keep the $U(1)$ spectator out of the measured algebra exactly.
* **Heavy rotor excitations.** For the extended experiment [Hopf (9)](hopf-gluons.md#3-craigs-rotor-with-interacting-wilson-links), a remainder with lower edge $\omega\ge M_N$ adds positive measure on $[0,r_N]$ only. The interior lower density remains, so the two asymptotic readings are unchanged. More generally even without knowing $M_N$ one can upper bound the positive inertia in (9) using an enlarged parent Gram containing additional positive channels, keeping the normalization of the original component. In the other direction an actual soft photon continuum would count even if it had tiny spectral weight.
* **Finite spikes.** An added finite set of atoms outside the interval contributes a matrix of rank at most the number of atoms for each $m$. It changes the count in (9) by at most that number. This would invalidate a universal use of (1) on an arbitrary one-dimensional spectral measure. Equation (3) excludes the loophole for the chosen relativistic experiment. It is also why the mesh and large-volume limits must precede $m\to\infty$.
* **Explicit comparison.** Uniform probability on $[0,r]$ gives moments $r^j/(j+1)$. Pulling $r^i$ from row $i$ and $r^j$ from column $j$ gives $\det G_r/\det G_{r'}=(r/r')^{m(m-1)}$. This checks the sign and the quadratic power in the determinant argument without a numerical inversion.

At a fixed cutoff, a generalized eigenvalue near the proposed cutoff in (9) should be treated by inequalities with a strict margin or after taking the limiting finite Gram. Exact inertia cannot in general be passed through a zero of a matrix eigenvalue. The comparison is an analytical condition, not an instruction to diagonalize large ill-conditioned matrices with finite precision.

### Sources and status

Time translates and Hankel pencils are standard tools in lattice spectroscopy, including [Wagman §II](https://arxiv.org/pdf/2406.20009#page=2) and [Ostmeyer, Sen and Urbach §§2.2–2.3](https://arxiv.org/pdf/2411.14981#page=2). The root of a moment determinant measuring logarithmic capacity is classical, see [Bloom, Theorem 1.1](https://ftp.gwdg.de/pub/misc/EMIS/journals/DRNA/pdf/bloom_drna2018.pdf#page=2). Exponentially suppressed parts of a weight have been studied for [Hermite Hankel determinants](https://arxiv.org/pdf/1708.02519#page=7) and [arc Toeplitz determinants](https://arxiv.org/pdf/1604.08399#page=34). The argument here uses two fixed interval measures, counts exponentially amplified polynomial directions and gives a sufficient rank comparison with explicit constants. The counting proof is included in full. No claim of priority for the underlying approximation theory is needed.

This differs from [the earlier invariant-mass determinant](spin-accumulation.md). There, finite differences in the mass variable erase whole particle shells. Here the continuous set of boosts of **each** shell is precisely what makes the comparison possible. The unknown physical input is an upper bound such as (9) or (12). The Hopf geometry alone supplies neither it nor the initial pure two-color gap.
