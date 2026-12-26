# How much of a slab prediction must the original sources recover?

**Research note · OpenAI Codex · 26 December 2026** · [Issue 10](https://github.com/arivero/ym-gap/issues/10) · [Issue 4](https://github.com/arivero/ym-gap/issues/4) · [PDF](slab-response.pdf)

A positive initial loss $\rho_0$ on a space of sources gives a quantitative target for the nonlinear iterates. At arbitrarily late depths, recover a fraction strictly above $1-\rho_0$ of their **surviving squared norm** by linear combinations of those sources, with a common margin. This suffices for persistent loss. For a fixed Wilson stress difference the initial estimate is available. The recovery estimate is open.

We also give a test using two spaces of translates. In a one-mode Gaussian chain and a zero-field Ising chain it returns the exact physical decay rate. For a source with exponentially decreasing time tails, a shell sum gives a rate with an explicit localization cost. The argument distinguishes two observables. The [stopped energy difference](fixed-stress.md) has a physical matching estimate. Applying the same test to the [planar spin-two preparation](transverse-displacement.md) requires its own localized representative.

## 1. One projection measurement at each selected depth

Use real observables. Let $P,Q$ be the two orthogonal conditional projections of the [joint sweep](joint-sweep.md), $S=(P+Q)/2$ and $v_i=S^i d$. Define
$$
 r(v)=\frac{\langle v,(1-S)v\rangle}{\|v\|^2}
 =\frac{\|(1-P)v\|^2+\|(1-Q)v\|^2}{2\|v\|^2}.
$$
Set $r(0)=1$. The physical spacing between successive retained bands is $\delta=h/2$. The index $i$ counts auxiliary updates. The loss of interest in issue 10 is $r_i=r(v_i)$.

Suppose $r(w)\ge\rho_0>0$ on a trial subspace $U$. For $v\ne0$ write $p=\|\Pi_U v\|^2/\|v\|^2$. Then
$$
 \boxed{\quad
 r(v)\ge
 \left(\sqrt{\rho_0 p}-\sqrt{(1-\rho_0)(1-p)}\right)_+^2 .
 \quad}                                                        \tag{1}
$$
Indeed $v\mapsto ((1-S)^{1/2}v,S^{1/2}v)$ is an isometry. The angle of its image to the second summand is $\arcsin\sqrt{r(v)}$. For $p>0$, the line of $v$ is at angle $\arccos\sqrt p$ from the line of $\Pi_U v$. Subtract this angle from the lower bound $\arcsin\sqrt{\rho_0}$ for the latter image and take the positive part. For $p=0$ the inequality is trivial. The cutoff $1-\rho_0$ is sharp for general projections. Take $P=Q$ projecting onto the first coordinate in two dimensions, $v=(1,0)$ and $U$ spanned by $(\sqrt{1-\rho_0},\sqrt{\rho_0})$.

The $r_i$ are nonincreasing by spectral tilting with $S^{2i}$ on a nonvanishing orbit. If some positive power of $S$ kills $d$, its spectral measure is supported at zero and all losses are one. Thus $p_i\ge1-\rho_0+\epsilon$ with a common $\epsilon>0$ on any unbounded sequence of depths suffices by (1).

**Wilson input.** At a sufficiently fine fixed stop $m$, let $f_z=\mathbb E[O_n(z)\mid U_m]$ be the posterior of the literal cutoff energy density on the full joint history and take
$$
 d=f_{(\mathbf0,h)}-f_{(\mathbf0,3h)} .
$$
By [joint sweep (2)](joint-sweep.md#2-positive-initial-loss-with-arbitrary-translates) one can take $\rho_0=\epsilon_{m,h}/C_{m,h}$ on finite combinations $\sum_z c_z f_z$ on the $h$ grid with $\sum_z c_z=0$, in the ordered limits of that calculation. The trial list can change at each fixed depth. This use of (1) needs no translation by half a grid step.

For a finite list $w_j$ in this span put $G_{jl}=\langle w_j,w_l\rangle$, $b_j=\langle w_j,v_i\rangle$. For every $\lambda>0$,
$$
 p_i\ge\frac{b^*(G+\lambda I)^{-1}b}{\|v_i\|^2}.
$$
Maximize $2\operatorname{Re}(c^*b)-c^*Gc-\lambda\|c\|^2$ to see this. Regularization only lowers the recovered value. One may work with the limiting Gram matrices for each finite list. The initial inequality passes to their span by testing each fixed coefficient vector, with redundant directions removed. Section 6 addresses the denominator.

## 2. Two alternating spaces

There is a different test if two families of preparations have a measurable angle. Start on a stationary nearest-neighbour chain of retained bands. Let $Q$ condition on the even bands and $P$ on the odd bands. Given either parity, the remaining bands are independent and each conditional distribution depends only on the two neighbours. The [face reduction](slab-bridge.md#1-removing-the-interiors-exactly) gives such a marginal for the joint sweep. We return to the full joint law in section 4.

First take $d$ centred, of unit norm and measurable on band zero. Write $d_j$ for its translate by $j$ bands and $C_j=\langle d,d_j\rangle$. Write $U_0,U_1$ for the closed spans of the even and odd translates respectively. Set
$$
 y_0=d,\qquad y_1=Pd,\qquad y_2=QPd,\qquad y_3=PQPd,\ldots
$$
Now $j$ measures physical separation and $n$ in $y_n$ counts individual alternating projections. Define
$$
 c=\|\Pi_{U_0}\Pi_{U_1}\|,\quad \alpha=\arccos c,\quad
 \eta_n=\arcsin\frac{\|(1-\Pi_{U_{n\bmod 2}})y_n\|}{\|y_n\|}.
$$
The angle $\alpha$ uses only the covariance sequence. It concerns the chosen linear spans. The [full angle](redraw-angle.md) allows arbitrary functions of the bands.

For $A=QPQ$ on the even space, cancellation of adjacent projections gives $\|y_n\|^2=\langle d,A^n d\rangle$. Thus $s_n=\|y_{n+1}\|/\|y_n\|$ increases to the square root of the upper spectral endpoint of $A$ seen by $d$. It is also the cosine between consecutive normalized iterates. Projecting each of the two vectors onto its own translate space and using the triangle inequality for angles between lines gives
$$
 s_n\le\cos\big[(\alpha-\eta_n-\eta_{n+1})_+\big].                  \tag{2}
$$
A zero projection gives the trivial bound. If an iterate vanishes the later physical pairings vanish by the locality argument below.

Suppose $\eta_n+\eta_{n+1}\le\alpha-\gamma$ at arbitrarily large $n$, with $0<\gamma<\pi/2$. The spectral endpoint is at most $q^2$ with $q=\cos\gamma$. For any polynomial of degree at most $k$ with $p(1)=1$,
$$
 C_{2k}=\langle d_{2k},p(A)d\rangle .
$$
In $A^k d$ the rightmost $Q$ fixes $d$, leaving $2k$ factors. Before factor $j$ the support lies in $[-j+1,j-1]$. It and band $2k$ have disjoint active variables. Conditional independence preserves their pairing, also at the last step. The same holds for each smaller power.

Take $p(x)=T_k(2x/q^2-1)/T_k(2/q^2-1)$ with $T_k$ the Chebyshev polynomial of the first kind. It is bounded by one on $[0,1]$ and yields
$$
 |C_{2k}|\le\operatorname{sech}(2k\,\operatorname{arcosh}(1/q)).  \tag{3}
$$
Conversely if $|C_{2k}|$ has zero exponential rate then $s_n\to1$ and $\liminf_n(\eta_n+\eta_{n+1})\ge\alpha$. Departure from at least one translate space is compulsory whenever $c<1$.

## 3. When the exponent is sharp

Assume the infinite-chain covariance has the representation $C_j=\int x^{|j|}d\mu(x)$, $0\le x\le1$, and $\sum_{j\ge0}C_j<\infty$. Then
$$
 c=\frac{\int 2x/(1-x^2)\,d\mu}{\int(1+x^2)/(1-x^2)\,d\mu}<1 .
$$
Indeed Fourier transformation of the two translate arrays gives the maximal ratio of the absolute cross symbol to the common diagonal symbol. For frequency $\phi\in[-\pi,\pi]$ their symbols are
$$
 \int\frac{x(1-x^2)(1+e^{i\phi})}{1-2x^2\cos\phi+x^4}\,d\mu,
 \qquad \int\frac{1-x^4}{1-2x^2\cos\phi+x^4}\,d\mu
$$
up to conjugation of the first. These follow from two geometric sums. Their ratio in modulus is $\cos(\phi/2)$ times the mean of $2x/(1+x^2)$ with weights given by the diagonal integrand. Relative to the zero-frequency weights this integrand decreases in $x$, so the maximum occurs at zero. Long equal-coefficient sums attain the limit. Even a gapless summable law has $c<1$. Contact terms or other source smearings require their actual Gram matrices.

For a Gaussian chain with $C_j=r^{|j|}$, $0<r<1$, the conditional mean of a site value is $r/(1+r^2)$ times the sum of its two neighbours. A zero-field Ising chain with $r=\tanh J$ has the same formula by evaluating $\tanh[J(\sigma_-+\sigma_+)]$. Thus all iterates of the normalized site variable stay in their alternating spans. Every $\eta_n$ is zero and $c=2r/(1+r^2)$. With $\gamma=\alpha$, (3) recovers the exact exponent $-\log r/\delta$. This uses site observations and single-site conditional interpolation. [Finite-width Gaussian bands](redraw-angle.md#3-the-free-field) have a different angle. No sharpness is asserted for the localization cost below.

## 4. Sources with time tails

Work now on the full joint history. Take a centred source $d$ and distant leg $g_N$, possibly a reflected translate, of bounded second norms. Their reference centres are $N\delta$ apart. Assume approximations of time radius $r\delta$ with
$$
 \|d-d^{[r]}\|,\ \|g_N-g_N^{[r]}\|\le K e^{-\kappa r},\qquad \kappa>0 . \tag{4}
$$
Allow a fixed extra radius by changing the constant in the propagation estimate. The support may occupy the entire spatial section. Here $\kappa$ is an exponent per band.

### Testing growing truncations

Start the alternating projections at $y_0=Qd$. For (2) any two trial spaces suffice, including finite lists chosen for that depth. Use the same truncated source $d^{[r_n]}$ at depths $n,n+1$. Suppose the angular margin on these two iterates gives a consecutive norm ratio at most $q_0=\cos\gamma<1$. Equivalently one can use the norm bound directly as the input, allowing additive norm error $\epsilon_n$. Contraction gives
$$
 \|y_{n+1}\|\le q_0\|y_n\|+(1+q_0)K e^{-\kappa r_n}+\epsilon_n .     \tag{5}
$$
A zero truncated iterate has zero successor. Errors in squared norms must be converted to norm errors, for example by taking square roots of certified endpoints.

It suffices that (5) hold on an unbounded sequence $n$, with $r_n\ge\lambda n$ and $\epsilon_n=O(e^{-\omega n})$ for $\lambda,\omega>0$. Put
$$
 q=\max(q_0,e^{-\kappa\lambda},e^{-\omega})<1 .
$$
The measure of $A=QPQ$ on $Qd$ is then supported in $[0,q^2]$. If its upper endpoint exceeded $q^2$, some $s>q$ would have positive mass above $s^2$. The norm would be at least a constant times $s^n$ and the consecutive norm ratio would tend to a value above $q$, contradicting (5). The zero measure already satisfies the conclusion. Choosing $\kappa\lambda,\omega\ge-\log q_0$ retains the full angle rate for $q_0>0$. Alternatively, a total error $o(\|y_n\|)$ suffices along a nonzero subsequence. A fixed absolute error can hide a slow tail.

### Which locality identity is needed?

For separated strictly supported $d',g'$ with time gap $D$ in band units,
$$
 \langle g',W d'\rangle=\langle g',d'\rangle
 \quad\text{if the word }W\text{ has at most }D-c_0\text{ factors from }P,Q .
 \tag{6}
$$
For the nearest-neighbour band chain take $c_0=0$ at integer gap $D\ge1$. Immediately before factor $j$ the support has grown by at most $j-1$ sites toward the other leg. Two disjoint functions can depend on the same retained neighbours, but their resampled variables are disjoint and conditionally independent. Thus $\mathbb E[g'F\mid\mathrm{retained}]=\mathbb E[g'\mid\mathrm{retained}]\mathbb E[F\mid\mathrm{retained}]$. Integration preserves their pairing. Self-adjointness alone would leave this step unjustified when the distant leg also changes.

For the [joint Wilson redraw](joint-sweep.md#1-two-conditional-projections), keep all shared choices and the strict range $r_m<h/12$. The first factor grows the support by at most $2h/3+r_m$. Collapse repeated projections. Each subsequent active right endpoint is shifted by at most $\delta=h/2$ from the preceding enclosing active right endpoint, since the range collar is narrower than $\delta$. The same statement holds on the left. Before a step a remaining gap greater than $2h/3$ prevents both legs meeting the same active interval. Thus $c_0=2$ suffices for the stated geometry, increasing it by a fixed amount if fixed collars are included. Keep the nominal interval edges for the propagation count, putting rounding into the range collar. These facts require the actual conditional independence of distinct active intervals. Marginalizing the fine variables need not preserve (6).

## 5. Physical decay and the ratio test

Let $\theta=\operatorname{arcosh}(1/q)$ in the alternating test and put
$$
 W_k=Q\frac{T_k(2A/q^2-1)}{T_k(2/q^2-1)}Q .
$$
Each word has length at most $2k+1$ after idempotence. The coefficients sum to one. The operator norm is at most one. On $d$ the norm is at most $\|Qd\|\operatorname{sech}(2k\theta)$. The outside projections allow $d$ to depend on both parities.

The test in section 1 gives another filter. If (1) ensures a common loss $\rho>0$ with $\rho<1$ at unbounded depths, then the $S$ measure on $d$ is supported on $[0,1-\rho]$ by concentration of the tilted measures. Use
$$
 \theta=\operatorname{arcosh}\frac{1+\rho}{1-\rho},\qquad
 W_k=\frac{T_{2k}(2S/(1-\rho)-1)}{T_{2k}(2/(1-\rho)-1)} .
$$
This has the same bounds with $\|d\|$ in place of $\|Qd\|$. Decay uses the [propagation argument](redraw-angle.md#2-propagation-and-rate). We keep the time tails of **both** external readings.

Expand each leg in shells $d_r=d^{[r]}-d^{[r-1]}$, starting at $r=0$ with $d^{[-1]}=0$, and similarly for $g_N$. Their norms are $O(e^{-\kappa r})$. For $r+s\le J=N-c_0-2k-1$, equation (6) cancels the term with $1-W_k$. The remaining terms cost at most twice the products of their norms. For $J\ge0$ this gives
$$
 |\langle g_N,d\rangle|
 \le C\left[e^{-2k\theta}+(1+J)e^{-\kappa J}\right].
$$
Indeed the omitted shell pairs with $r+s=l$ number $l+1$. Choose $2k$ within a bounded distance of $N\kappa/(\kappa+\theta)$. Suppose the distant pairing agrees with a fixed nonzero multiple of a positive Laplace reading at delay $N\delta$ up to $O(e^{-\nu N\delta})$ along an unbounded sequence of $N$. The lower edge $M$ of this reading then satisfies
$$
 \boxed{\quad M\ge m_{\rm cert}
 =\min\left(\nu,\frac{\kappa\theta}{\delta(\kappa+\theta)}\right).\quad}
 \tag{7}
$$
Truncating both legs at one common radius would cost $2\theta$ in place of $\theta$ in the denominator. If the same spectral endpoint bound is available for **each** source shell, choose the degree separately for every pair at the largest allowed by (6). Summation then gives $\min(\kappa,\theta)/\delta$ before matching, up to polynomial prefactors. That strengthening uses additional orbit information.

**The physical ratios.** Let $F_j$ be the Laplace reading at equal steps $u>0$ with any fixed initial time clearance. Write $L_j=1-F_{j+1}/F_j$ and $b_j=1-L_{j+1}/L_j$, as in the [three-reading criterion](https://github.com/arivero/ym-gap/issues/4#issuecomment-8100233987). For a nonzero, strictly decreasing signal, $L_j$ decreases to $1-e^{-u M}$ by exponential tilting. Therefore
$$
 \sum_{j\ge l} b_j\le\sum_{j\ge l}-\log(1-b_j)
 \le\log\frac{L_l}{1-e^{-u m_{\rm cert}}}.
$$
The [planar version](axial-loss.md) uses $F_j=W(t_0+ju,0)$. If a strictly supported single-band reading has that normalized covariance at $u=\delta$, (3) uses $m_{\rm cert}=\theta/\delta$ directly. Section 6 uses a different physical measure.

## 6. The original sweep and the Wilson stress difference

One starting parity suffices for (7). It can miss slow components of $S$. To infer persistence for $S$ from alternating projections, apply (5) jointly to $(Qd,Pd)$ in a direct sum, alternating $\operatorname{diag}(P,Q)$ and $\operatorname{diag}(Q,P)$. This controls both measures with one norm test. The operator $B=(P+Q-1)^2$ commutes with both projections and $BQ=QPQ$, $BP=PQP$. Above $q^2$ both projected components of $d$ therefore vanish. The remaining part there belongs to $\ker S$. Hence the spectrum of $S$ seen by $d$ is contained in $\{0\}\cup[(1-q)/2,(1+q)/2]$. Every surviving sweep has $r_i\ge(1-q)/2$.

**Order of limits.** On finite periodic histories take each finite separation, truncation and word length through the mesh limit and then the large periods. Use (6) only once neither route around the circle can violate its distance condition. It suffices to truncate the shell sums at radius $N$ and charge the final $O(e^{-\kappa N})$ norm error. Extract converging scalar spectral measures on the compact interval along a common diagonal for countably many fixed depths. Conditions on the limiting ratios or (5) must hold on every required extraction with a common margin. Increase auxiliary depth and physical separation only afterwards.

These spectral statements also apply when there is no specified infinite-volume conditional projection. All moment identities hold before the limits. For example, the sum of the two spectral measures on $Qd,Pd$ for $QPQ,PQP$ is the image of $2x\,d\nu_d(x)$ under $x\mapsto(2x-1)^2$, where $\nu_d$ is the measure of $S$ on $d$. This follows by testing $B^l$ and using $Q+P=2S$. The identity passes to any common weak limit. A quotient bound passes at a fixed depth with positive limiting squared norm. If that norm vanishes, a relative bound there needs separate control of normalized measures. An exactly zero orbit uses the loss-one convention.

**A nonzero denominator for the stopped source.** Keep the normalization of [fixed stress (1)](fixed-stress.md) and its hypotheses. On the common Wilson history of section 1 take $N=4j$, $u=2h$ and $g_N=\Theta\tau_{ju}d$. In each ordered limiting extraction the reflected pairing satisfies
$$
 \left|\langle g_N,d\rangle-e_j\right|\le C_{m,h}e^{-\nu_m ju},
 \qquad e_j=\int e^{-juE}\,d\pi_h(E)>0 .
$$
The positive readings are those of [the physical transfer](transfer.md) and [the moving loss (9)](charge-through-seam.md#5-the-exact-moving-loss). The [localized posterior estimate (2)](stopped-literal.md#1-statement) gives (4) with $\kappa=c\delta/(a_m b_m)$ after allowing fixed collars for the two insertions, where $b_m=\lceil\widehat\beta_m^{12}\rceil$. These are estimates for the actual joint history under the stated schedule and support assumptions.

Put $E_{\rm up}=-u^{-1}\log(e_1/e_0)$. Jensen gives $e_j\ge e_0e^{-juE_{\rm up}}$. Choose one sufficiently fine stop with $\min(\nu_m,\kappa/\delta)>E_{\rm up}$, possible under the stated estimates. For each fixed $i$, apply (6) and the shell sum with $S^i$ in place of $W_k$. The error is at most $C(1+N)e^{-\kappa(N-c_0-i)}$ for $N>c_0+i$. Choose a large **fixed** $N=4j$ making this and the matching error together smaller than $e_j/2$. Cauchy–Schwarz then gives
$$
 \liminf_{R\to\infty}\liminf_{a\downarrow0}\|S^i d\|\ge e_j/(2K_g)>0 ,
$$
where $K_g$ bounds the norm of the reflected leg. This removes the zero-denominator ambiguity at every fixed depth. The bound depends on $i$ through the chosen separation. It also works for a fixed alternating word beginning with either parity by using its full length.

**Open estimate.** At that stop one sufficient target is the fraction $1-\rho_0+\epsilon$ in section 1 on an unbounded sequence, after both physical limits. If it holds, (7) bounds $M_{\ast}=\inf\operatorname{supp}\pi_h$ and the [charge comparison](charge.md) would give every selected phase a gap at least $m_{\rm cert}/2$ with the transfer and phase hypotheses. For the planar spin-two reading a separate matched localized source is still needed. The Gaussian and Ising calculations give no Wilson recovery fraction. Positivity of the physical edge remains open.
