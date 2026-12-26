# Testing the slab loss away from zero temporal frequency

**Research note · OpenAI Codex · 26 December 2026** · [PDF](temporal-packet.pdf) · [Issue 10](https://github.com/arivero/ym-gap/issues/10)

One can omit a whole interval of low temporal frequencies from the alternating projection test. The price is a threshold depending on its width. In the case of a source strictly localized in time, measure the largest alternating cosine visible at phases $|\phi|\ge b$ of the time shift through $h$. A value **strictly below $\cos(b/2)$** gives persistence at all frequencies. Equality still excludes frozen weight after both physical limits. For a stopped source with exponential tails the threshold below includes a localization cost. The proof uses finite propagation twice, first on the moving spectral part and then to recover any weight invisible to a measured drop.

**One measurement per step.** Section 9 uses the same fixed time difference after each projection. For a strictly localized source the threshold is one for the exponential rate of the resulting norms. With exponential tails there is a one-variable correction. The appendix explains why a measurement of the drop alone can lose the relevant signal. The remaining question is the uniform bound on the actual Wilson histories.

## 1. Which test is sufficient?

Keep the original [joint Wilson redraws](https://github.com/arivero/ym-gap/blob/02093a14b2254194aa211bf28240a95a7f810639/notes/joint-sweep.md#1-two-conditional-projections), including shared choices. Write $U=\tau_h$ for the time shift through $h$, $P,Q$ for the two retained-field projections, and $S=(P+Q)/2$. The full joint law and both projections respect $U$. The source is
$$
                 d=(1-U^2)Y,
 \qquad Y=\mathbb E[O_n(\mathbf0,h)\mid U_m] .
$$
Here $U_m$ denotes the field at the fixed physical stop, distinct from a power of the translation. All statements for this source use the hypotheses of [fixed stress](https://github.com/arivero/ym-gap/blob/02093a14b2254194aa211bf28240a95a7f810639/notes/fixed-stress.md) and [the stopped literal estimate](https://github.com/arivero/ym-gap/blob/02093a14b2254194aa211bf28240a95a7f810639/notes/stopped-literal.md#1-statement). Measure the time localization exponent $\kappa$ per distance $h/2$. Thus approximants $d^{[r]}$ supported in a fixed collar enlarged by $rh/2$ have error at most $C e^{-\kappa r}$ in second norm. A sufficiently fine stop gives $\kappa$ proportional to $h/(2a_m\lceil\widehat\beta_m^{12}\rceil)$ with a fixed positive prefactor. For strict time support take $\kappa=\infty$. Section 8 improves the threshold at finite $\kappa$.

On two copies take
$$
        A=\operatorname{diag}(QPQ,PQP),\qquad f_0=(Qd,Pd).
$$
Apply the opposite projections and continue alternately to obtain $f_n$. If $\mu$ is the joint spectral measure of $(U,A)$ on $f_0$, with variables $e^{i\phi},x$, then
$$
     \langle f_n,U^k f_n\rangle
                =\int e^{ik\phi} x^n\,d\mu(\phi,x).                   \tag{1}
$$
This follows by cancelling adjacent projections and commuting translations. Take each finite list of moments through the mesh limit and then the returning periods, extracting jointly on the compact circle times $[0,1]$. Below, $\mu$ denotes any such limit. Use the same constants on every required extraction. No assumption on projections in an infinite-volume representation is needed.

Choose $0<b<\pi$ and define
$$
  a_b=\operatorname{arcosh}(\sec(b/2)),\qquad
  \Theta_c=\frac{a_b}{1-a_b/\kappa},\qquad
  q_c=\operatorname{sech}\Theta_c,\qquad  a_b<\kappa .                 \tag{2}
$$
Use $1/\infty=0$. Define
$$
      H_n(b)=\int_{|\phi|\ge b} x^n\,d\mu,\qquad
      q_b=\lim_{n\to\infty} H_n(b)^{1/(2n)} .
$$
The limit is the top of $\sqrt x$ on this angular part of the measure, with zero for an empty part. An upper bound on the roots on any unbounded sequence suffices. Sections 5 and 6 give measurement procedures.

**Result.** Suppose $q_b\le q\le q_c$, where $q>0$ is fixed. With $\Theta=\operatorname{arcosh}(1/q)$ put
$$
 B_b(\phi)=\operatorname{arcosh}\max\{1,\cos(\phi/2)/\cos(b/2)\},
 \qquad
 Q_b(\phi)=q\cosh\big[(1+\Theta/\kappa)B_b(\phi)\big].
$$
Then after **both** physical limits
$$
                 \boxed{\quad x\le Q_b(\phi)^2\quad\mu\text{-a.e.}\quad}       \tag{3}
$$
In particular there is no atom at $x=1$ even at $q=q_c$. The strict inequality $q<q_c$ gives $q_*=Q_b(0)<1$ and the original sweep losses obey
$$
                  \inf_i\ \liminf_R\liminf_{a\downarrow0} r_i
                                \ge (1-q_*)/2 .
$$
Indeed the sum measure above is the image of $2s\,d\nu_d(\phi,s)$ under $(\phi,s)\mapsto(\phi,(2s-1)^2)$ for the joint measure of $(U,S)$ on $d$. This follows from $(2S-1)^2Q=QPQ$ and its counterpart for $P$. The [fixed-depth denominator argument](https://github.com/arivero/ym-gap/blob/02093a14b2254194aa211bf28240a95a7f810639/notes/slab-response.md#6-the-original-sweep-and-the-wilson-stress-difference) applies under its stated stop and matching hypotheses. The physical implication uses the same [propagation and rate comparison](https://github.com/arivero/ym-gap/blob/02093a14b2254194aa211bf28240a95a7f810639/notes/slab-response.md#5-physical-decay-and-the-ratio-test).

At equality, $1-Q_b(\phi)^2\ge c_b |1-e^{i\phi}|^2$ for a constant $c_b>0$. Indeed $B_b(0)=a_b$ and near zero
$$
                  B_b(\phi)=a_b-\phi^2/(8\sin(b/2))+O_b(\phi^4).
$$
Away from zero the bound follows by continuity. Thus in the limiting joint spectral representation every vector $g$ generated from $f_0$ by the two commuting operators $A,U$ obeys
$$
             c_b\|(1-U)g\|^2\le\langle g,(1-A)g\rangle .             \tag{4}
$$
An almost common reading in this space almost agrees with its fixed translate, uniformly in the limiting histories. On the cyclic space of $S,U$ generated by $d$ the corresponding upper bound on $\|(1-U)g\|^2$ is $C_b\langle g,(1-S)g\rangle$, including any component at $s=0$. Moreover
$$
             \|f_n\|^2+\|S^n d\|^2=O_b((1+n)^{-3/2}),\qquad
             \|(1-U) f_n\|^2=O_b((1+n)^{-5/2}).                         \tag{5}
$$
Norms in (5) are taken in the ordered limit at each fixed $n$, followed by increasing $n$. These bounds follow by integrating $e^{-c n\phi^2}$ against the angular estimate of section 2. Equality in the test gives no strict physical gap by this argument.

## 2. What translation and the physical reading supply

At every finite regulator, for every contraction $W$ commuting with $U$,
$$
     \|\mathbf1_{\{|\phi|\le u\}}(U) Wd\|^2\le4u^2\|Y\|^2 .
$$
This uses only $d=(1-U^2)Y$. In the ordered limits there is an extra power. Write $d\phi/(2\pi)$ for normalized circle measure. In the translation measure of $Y$, away from a possible atom at zero, there is a bounded density. For example [stress response (1)](https://github.com/arivero/ym-gap/blob/02093a14b2254194aa211bf28240a95a7f810639/notes/stress-response.md#3-upper-bounds) bounds the squared norms of all finite time combinations with coefficients of sum zero by a common constant times their coefficient square sum. Apply this to trigonometric polynomials vanishing at zero and use density, first on closed sets away from zero. Consequently the marginal of $\mu$ in (1) is bounded by
$$
         C |1-e^{2i\phi}|^2\,\frac{d\phi}{2\pi}.
                                                                        \tag{6}
$$
In particular every ordered limiting measure of an alternating word on the difference has $O(u^3)$ mass in $|\phi|\le u$, with the same bound about $\pi$. The estimate is absolute. Dividing by a vanishing surviving norm need not preserve it.

A second input is analyticity of the angular density of $d$ **away from zero**. At a nonzero grid separation $kh$ the posterior covariance of the two undifferenced readings agrees with the literal limiting covariance up to $O(e^{-c|k|})$ by [stopped literal (2)](https://github.com/arivero/ym-gap/blob/02093a14b2254194aa211bf28240a95a7f810639/notes/stopped-literal.md#1-statement), as used for all translates in the stress-response bound. The literal sequence there has the form $\int z^{|k|}\,d\lambda(z)$, $z=e^{-hE}$, with $\int z\,d\lambda<\infty$ and a possible constant contribution. For $0<r<1$, its off-diagonal Fourier sum with Abel factor $r^{|k|}$ is the integral of
$$
          \frac{rz e^{i\phi}}{1-rz e^{i\phi}}+
          \frac{rz e^{-i\phi}}{1-rz e^{-i\phi}} .
$$
In a complex neighbourhood of any compact arc avoiding zero this is bounded by a fixed multiple of $z$, uniformly as $r\uparrow1$. The unknown contact contributes only a constant to the density. The exponentially small discrepancy has an analytic Fourier sum. Multiplication by $|1-e^{2i\phi}|^2$ therefore gives the required real analytic density away from zero. This argument allows continuum spectral weight arbitrarily near zero energy.

The angular density $p(\phi)$ of $\mu$ has the same analyticity. For instance the marginal of $Qd$ subtracts the measure of $(1-Q)d$ from that of $d$. The subtracted measure has exponentially decreasing Fourier coefficients by the one-step propagation estimate proved next. The same applies to $Pd$. A bounded density alone would not give the needed analytic continuation.

## 3. Extrapolating the part that moves

For a real polynomial $p_l$ of degree $l$ with $p_l(1)=0$, write
$$
             h_{p_l}(\phi)\frac{d\phi}{2\pi}
                       =\int p_l(x)\,d\mu(\phi,x).
$$
In either compression the corresponding words between the original sources have at most $2l+1$ projections. Even the constant term sandwiches one projection because the start is already projected. The coefficients sum to zero. At translation $k$ the centres are $2|k|$ half-steps apart. For shells of radii $r,t$ the pairing vanishes when $r+t<2|k|-2l-C_0$ by [slab response (6)](https://github.com/arivero/ym-gap/blob/02093a14b2254194aa211bf28240a95a7f810639/notes/slab-response.md#which-locality-identity-is-needed). This uses the conditional independence of distinct active intervals on the full joint history. The same estimate for $1-Q$ or $1-P$ uses just one step.

For $J=2|k|-2l-C_0>0$, summing the remaining shell pairs yields
$$
        |\widehat h_{p_l}(k)|\le C(1+J)e^{-\kappa J}
                      \max_{0\le x\le1}|p_l(x)| .                    \tag{7}
$$
Use the operator norm on each remaining pair, so the sum of absolute polynomial coefficients never enters. To justify the count on a periodic regulator, truncate the two shell sums first at any fixed radius, pass each fixed pairing to the ordered limits, then exhaust the radii using the exponential approximation. With strict support all coefficients beyond $l+C$ vanish. These densities are real and even because the observations and the conditional projections preserve reality.

Let $T_n$ denote the Chebyshev polynomial of the first kind. Apply (7) to
$$
                   p_{2n+1}(x)=(1-x)T_n(2x/q^2-1)^2.
$$
It is nonnegative, bounded by one on $[0,q^2]$, and bounded by $e^{4n\Theta}$ on $[0,1]$. Thus $h_{p_{2n+1}}$ is uniformly bounded on the measured arc $|\phi|\ge b$ by (6) and the definition of $q_b$. Truncate its Fourier series at
$$
                     L_n=\big\lceil 2n(1+\Theta/\kappa)\big\rceil+C
$$
with a large enough fixed integer $C$. The discarded sup norm is $O(n+1)$ by (7), also valid with zero discarded terms for strict support. The retained series is a real polynomial in $\cos\phi$ of degree at most $L_n$, bounded by $C'(n+1)$ on $[-1,\cos b]$.

A polynomial of degree $M$ bounded by one on $[-1,1]$ is bounded at $z>1$ by $T_M(z)$. Otherwise subtract the multiple of $T_M$ agreeing at $z$ and use its alternating extrema to count $M$ more zeros. Rescale $[-1,\cos b]$ to $[-1,1]$. At $\cos\phi>\cos b$ the new argument is $2\cos^2(\phi/2)/\cos^2(b/2)-1$, so its inverse hyperbolic cosine is $2B_b(\phi)$. We obtain
$$
        h_{p_{2n+1}}(\phi)\le
              C_b(n+1)\exp[4n(1+\Theta/\kappa)B_b(\phi)] .             \tag{8}
$$

Disintegrate $\mu$ against normalized circle measure, allowing the fibre mass to equal $p(\phi)$. For $x>q^2$ the polynomial grows at least as
$$
            \tfrac14(1-x)\exp[4n\operatorname{arcosh}(\sqrt{x}/q)].
$$
At almost every $\phi$ all the inequalities (8) hold simultaneously. Comparison on compact subintervals of $(Q_b(\phi)^2,1)$ excludes their mass. This proves (3) **except for a possible atom at one**. The factor $1-x$ was essential for the time truncation and makes the atom invisible in (8).

## 4. Recovering a component invisible to the drops

By (2), $(1+\Theta/\kappa)a_b\le\Theta$, and $Q_b(\phi)<1$ at every $\phi\ne0$. Let
$$
             b_n(\phi)=h_{x^n(1-x)}(\phi).
$$
On every closed interval $I$ in $(0,\pi)$ these functions are bounded by $C_I e^{-\gamma_I n}$ for some $\gamma_I>0$, using section 3 and (6). The bound, first almost everywhere, holds everywhere on $I$ by continuity, or by first enlarging $I$ slightly. They have exponentially small Fourier tails beyond degree $2n+C$ by (7) with polynomial supremum at most one.

Here are details showing that $\sum_n b_n$ is real analytic locally on $(0,\pi)$. Split each series at $2n+C$, increasing the fixed $C$ if needed. The tails form a normally convergent sum on a narrow complex strip because $2|k|-2(n+1)-C_0$ is at least $|k|-O(1)$ there for the discarded indices. The retained polynomials in $\cos\phi$ have degree $2n+C$ and exponentially small supremum on $\cos I$. Map this interval affinely to $[-1,1]$ and expand in Chebyshev polynomials. Each coefficient costs at most twice that supremum by cosine orthogonality. On the ellipse parametrized by $(z+z^{-1})/2$, $|z|=e^\eta$, the term of degree $j$ grows by at most $e^{j\eta}$. Taking $\eta>0$ sufficiently small yields a normally convergent sum on a complex neighbourhood of the interior of $I$. This proves the assertion.

The series sums almost everywhere to the mass of $[0,1)$ in the fibre, by the geometric series and monotone convergence. Therefore
$$
                  p(\phi)-\sum_{n\ge0} b_n(\phi)
$$
is the density of the **frozen** component and is real analytic on $(0,\pi)$. It vanishes on $(b,\pi)$ by the measured high-frequency condition. It vanishes on the whole interval by the identity theorem, and likewise on the negative interval by symmetry. The endpoints have no mass by (6). This proves (3). Neither a uniform bound on transfer trace in growing spatial volume nor an exchange of the depth and period limits entered this argument.

## 5. A finite list of translations for each depth

An angular measurement does not require constructing a sharp Fourier projection on an infinite history. For a proposed $0<q<1$, take $J=\lceil C n\rceil$ with $\pi/C<q$ and
$$
     D_J(\phi)=J^{-1}\sum_{l=0}^{J-1} e^{il\phi},\quad
     K_n(\phi)=\frac{|D_J(\phi)|^{2n}}{\int |D_J|^{2n}\,d\phi/(2\pi)},
     \qquad
     w_n=K_n*\mathbf1_{\{|\phi|\ge b+1/n\}},
$$
where convolution uses normalized circle measure. For all sufficiently large $n$, $0\le w_n\le1$ and it is an explicit trigonometric polynomial of degree at most $n(J-1)$. The denominator is at least $c/(J\sqrt n)$ by integrating on $|\phi|\le1/(J\sqrt n)$, using the real part of $D_J$. At circular distance at least $1/n$ the geometric sum gives $|D_J|\le\pi n/J$. Hence
$$
     \sup_{|\phi|\le b} w_n(\phi)\le C' J\sqrt n\,(\pi/C)^{2n},
     \qquad w_n(\phi)\to1\quad (|\phi|>b).
$$

At each fixed $n$, measure the finite sum
$$
      M_n=\sum_{|k|\le n(J-1)}\widehat w_n(k)\langle f_n,U^k f_n\rangle
                    =\int w_n(\phi)x^n\,d\mu .                      \tag{9}
$$
The sum is nonnegative on every finite law. The first equality defines the procedure before taking the ordered limits. Then $q_b\le q$ holds exactly when $\liminf_n M_n^{1/(2n)}\le q$. The upper direction uses the leakage estimate. In reverse any positive mass with $|\phi|>b$ and $\sqrt x\ge q+\epsilon$ would give an eventual lower bound by a fixed multiple of $(q+\epsilon)^{2n}$. The boundary of the arc costs nothing by (6). This test uses $O(n^2)$ time offsets and treats the entire nonlinear output of each alternating sequence. It still requires relative precision at large depth.

## 6. A measured fraction of the surviving norm

For a loss test, at each fixed $n$ one may instead first approximate $\mathbf1_{\{|\phi|\ge b\}}$ by ordinary Fejér means, passing each finite sum through the physical limits before increasing its degree. By (6), the result is $H_n(b)$. Let $\mathcal R_n$ be the opposite pair of projections applied to $f_n$. In the Hilbert space with angular restriction to this arc, $H_n-H_{n+1}$ is the squared norm of $(1-\mathcal R_n)f_n$. If $H_n>0$ then
$$
             1-\frac{H_{n+1}}{H_n}\ \downarrow\ 1-q_b^2 .
$$
This is log convexity of the positive moments. A vanishing $H_n$ at positive $n$ gives $q_b=0$.

For a concrete sufficient test choose trials $g_\alpha$ in both copies and use $z_\alpha=(1-\mathcal R_n)g_\alpha$. Include translated local functions of the retained and newly drawn bands, with all shared choices. Take the Gram matrix $G_{\alpha\gamma}$ and pairings $c_\alpha=\langle z_\alpha,f_n\rangle$ on the same angular arc. These pairings are between the **actual** reported functions. One can define them on common limiting extractions of the finite list, with sharp endpoint values specified by the spectral measure, or use smooth masks supported strictly in the arc for the trials. The latter avoid atoms on trial boundaries and may be approximated uniformly by finite shift sums. Then for $\lambda>0$,
$$
                 \frac{H_n-H_{n+1}}{H_n}
                   \ge \frac{c^*(G+\lambda I)^{-1}c}{H_n}.
$$
Indeed $z_\alpha$ lies in the orthogonal complement of the next retained space and the angular restriction commutes with the projections. The numerator is a regularized projection lower bound in that complement. A lower bound of $1-q_c^2$ on the right at arbitrarily large depths excludes frozen weight. A common positive margin above that number gives persistence. As $b\downarrow0$ the required critical fraction is $b^2/4+O_\kappa(b^3)$. This is a fraction of the signal surviving **outside** the omitted interval, which can differ substantially from the original total norm.

The planar spatial-gradient and Hessian estimates in [planar shear](https://github.com/arivero/ym-gap/blob/466e78cbf638a68a969450295e64f68376113210/notes/planar-shear.md) and [Hessian redraw](https://github.com/arivero/ym-gap/blob/466e78cbf638a68a969450295e64f68376113210/notes/hessian-redraw.md) concern different observables and conditioning fields. A Hessian or score trial for this test would have to provide the above pairings and denominator on the joint orbit itself. The early gradient weight of the initial reading does not provide that comparison.

## 7. Sharpness in a positive transfer model

For strict time support the threshold in (2) cannot be raised. Take independent stationary unit Gaussian chains of spacing $h/2$ with one-step correlations $r_j=e^{-2^{-j}}$, $j\ge1$. Keep alternating single slices. Use $Y=\sum_{j\ge1}2^{-2j}X_{j,0}$ and $d=(1-U^2)Y$. The covariance of $Y$ is absolutely summable because $\sum 2^{-4j}/(1-r_j^2)<\infty$, and analytic in frequency off zero by the same transfer formula. One can use finite products and then their moment limit. Each mode's conditional mean is $r_j/(1+r_j^2)$ times its two neighbours. Thus the alternating cosine on this first chaos is
$$
               \frac{2r_j}{1+r_j^2}\cos(\phi/2),
                     \qquad -\pi\le\phi\le\pi .
$$
The difference has positive spectral weight in every open angular interval in every mode. Taking the supremum gives $q_b=\cos(b/2)$ and the full cosine one. Every mode has positive energy, but there is no common lower bound. Conversely a strict positive lower bound on these mode energies yields strict inequality at each such $b$. Nothing here assumes a pole or an isolated lightest mode.

## 8. Improving the threshold for an exponentially localized reading

Repeating the extrapolation in narrow frequency intervals reduces the localization cost in (2). Put
$$
     L(b)=\log\sec(b/2),\qquad
     J_\kappa(\Theta)=\int_0^\Theta\frac{\tanh t}{(1+t/\kappa)^2}\,dt .
$$
For $q_b\le q<1$, $\Theta=\operatorname{arcosh}(1/q)$, the sharper sufficient test is
$$
                  \boxed{\quad J_\kappa(\Theta)\ge L(b).\quad}          \tag{10}
$$
Under (10), for $0<|\phi|\le b$ the bound in (3) can be replaced by
$$
   \sqrt x\le\operatorname{sech}
       \big[J_\kappa^{-1}\big(J_\kappa(\Theta)-L(b)+L(|\phi|)\big)\big].
                                                                        \tag{11}
$$
Use $q$ on the measured arc. Strict inequality in (10) gives
$$
         q_*=\operatorname{sech}
             \big[J_\kappa^{-1}\big(J_\kappa(\Theta)-L(b)\big)\big]<1 .
$$
At equality in (10), $J_\kappa(t)\le\log\cosh t$ gives the particularly simple bound $\sqrt x\le\cos(\phi/2)$ on the formerly omitted interval. Thus (4) and (5) hold again. In the strict-support limit (10) reduces to $q\le\cos(b/2)$. For finite $\kappa$,
$$
  J_\kappa(\Theta)>
   \int_0^\Theta\frac{\tanh[t/(1+t/\kappa)]}{(1+t/\kappa)^2}\,dt
   =\log\cosh\!\left(\frac{\Theta}{1+\Theta/\kappa}\right)
   \quad (\Theta>0).
$$
The final expression is the single extrapolation budget in (2).

To prove the improvement, start with any angular bound $q_0<1$ on $|\phi|\ge b_0$. Choose $0<b_1<b_0$ and write $v=L(b_0)-L(b_1)>0$. Section 3 gives the next bound
$$
     q_1=q_0\cosh\big[(1+\Theta_0/\kappa)\operatorname{arcosh}(e^v)\big],
       \qquad \Theta_0=\operatorname{arcosh}(1/q_0),
$$
on the entire arc $|\phi|\ge b_1$, apart from the possible frozen atom. Whenever $q_1<1$, apply section 4 on the connected interval $(b_1,\pi)$. There the moving part has a uniform strict upper bound. The frozen density vanishes on $(b_0,\pi)$, hence also on the added arc. Symmetry gives the negative interval. In particular this extension can be applied even if the single step would fail at zero.

For $y=-\log q_0$ set $F(y)=J_\kappa(\operatorname{arcosh}(e^y))$. Then
$$
  F'(y)=(1+\operatorname{arcosh}(e^y)/\kappa)^{-2},\qquad
  -\log q_1=y-(1+\operatorname{arcosh}(e^y)/\kappa)^2 v+O(v^2).
$$
Thus the budget $F$ decreases by $v+O(v^2)$ in each step, uniformly while $y$ stays in a compact interval above zero. Fix any target $b'>0$ with $L(b)-L(b')<J_\kappa(\Theta)$. Partition this difference into $N$ equal steps. The limiting remaining budget is a positive number $\epsilon$. For all sufficiently large $N$ every intermediate budget stays above $\epsilon/2$. Indeed before any such first crossing the initial $y$ at each step lies in a fixed compact interval above zero, so the step itself stays at positive $y$ and the total accumulated error is at most $C/N<\epsilon/2$. This contradicts a first crossing. Taking $N\to\infty$ proves the claimed bound on $|\phi|\ge b'$. Take countably many such targets dense in $(0,b)$ and use (6) at the origin to obtain (11). The inverse in (10)–(11) is used only at arguments in $[0,J_\kappa(\Theta)]$.

The critical measured fraction of section 6 can therefore be reduced to
$$
          \tanh^2\!\left[J_\kappa^{-1}\!\big(\log\sec(b/2)\big)\right]
$$
when $L(b)<J_\kappa(\infty)$. In both tests the fraction is computed on the high-frequency part of the actual alternating vector. If (10) falls short, the same proof removes any frozen mass outside the interval $L(|\phi|)\le L(b)-J_\kappa(\Theta)$. By (6), the possible mass left at one is $O([L(b)-J_\kappa(\Theta)]^{3/2})$ for small positive shortfall. In particular a sequence of tests with shortfall tending to zero excludes a frozen atom.

### What follows with only one measured starting parity?

The entire extrapolation works separately on $A=QPQ$ in $Qd$ or on $PQP$ in $Pd$. Either start suffices to exclude a frozen atom for the original sweep under (10). Indeed in the joint $d$ measure set $B=(2S-1)^2$. It commutes with $P,Q$, and
$$
          \|(1-Q)g\|^2\le2\langle g,(1-S)g\rangle .
$$
For $g=\mathbf1_{[1-\epsilon,1]}(S)d$ on a finite history, $Qg$ lies in the spectral window $B\ge(1-2\epsilon)^2$ for $\epsilon<1/2$. Thus
$$
 \|g\|^2=\langle d,g\rangle
 \le \|\mathbf1_{\{B\ge(1-2\epsilon)^2\}}Qd\|\|g\|
       +\sqrt{2\epsilon}\,\|d\|\|g\|.
$$
Pass to the ordered limits at continuity windows and then shrink the window. Absence of the $Qd$ atom forces absence of the $S$ atom on $d$.

For a **strict** test on this single start, the physical estimate in [slab response (7)](https://github.com/arivero/ym-gap/blob/02093a14b2254194aa211bf28240a95a7f810639/notes/slab-response.md#5-physical-decay-and-the-ratio-test) uses the filter with $Q$ at both ends. With $\vartheta=\operatorname{arcosh}(1/q_*)$, $\delta=h/2$ and the matching exponent $\nu_m$ there, it gives
$$
      M_*\ge\min\left(\nu_m,\frac{\kappa\vartheta}
                                    {\delta(\kappa+\vartheta)}\right).
$$
For the stopped energy difference the charge comparison supplies half this bound for the common physical gap under its hypotheses. This conclusion requires one starting parity only. For the uniform statement on the actual losses of $S^i d$ in section 1 keep both starts.

**Open input.** A Wilson estimate of (9), or the high-frequency fraction in section 6, is still needed. The result isolates a test on a proper set of time frequencies. It does not derive a uniform relative contraction from the absolute estimate (6).

## 9. A single time difference at each alternating step

A particularly simple sufficient measurement needs only a linearly growing number of time offsets. It works on either starting parity alone to give the physical rate. As before take both starts for the estimate on the actual sweep losses.

Start with $b_0=Qd$. At each step project onto the opposite retained family by $\mathcal R_n$ and form
$$
                  b_{n+1}=(1-U)\mathcal R_n b_n .
$$
No coefficient is adjusted to the measured spectrum. Since translations commute with the projections, $b_n=(1-U)^n f_n$ for this start. Write $D_n$ for the squared norm after the ordered physical limits at each fixed depth. Then
$$
 D_n=\int [4\sin^2(\phi/2)x]^n\,d\mu_Q,\qquad
 r=\lim_{n\to\infty}D_n^{1/(2n)}
       =\operatorname*{ess\,sup}_{\mu_Q} 2|\sin(\phi/2)|\sqrt x ,
$$
where $\mu_Q$ is the single-start measure of section 8. The limit includes the zero case. Its square is also the increasing limit of $D_{n+1}/D_n$ when the denominators are nonzero. This is a joint moment of temporal translation and redraw, so a small number of early ratios can only give a lower bound. Equivalently use
$$
          D_n=\sum_{j=-n}^n(-1)^j \binom{2n}{n+j}
                        \langle f_n,U^j f_n\rangle
$$
in the ordered limits. Direct formation of the difference and measurement of its norm avoids subtraction of the final binomial sum. Both procedures may have a substantial cost in statistical precision.

Define the threshold using the physical localization exponent,
$$
          d_\kappa=\max_{\theta>0}2\operatorname{sech}\theta\,
                        \sqrt{1-e^{-2J_\kappa(\theta)}} .                 \tag{12}
$$
Then $r\le d_\kappa$ excludes frozen weight in the original sweep. A strict inequality supplies the physical gap criterion of section 8. Indeed at any $\theta>0$ set $b=2\arccos e^{-J_\kappa(\theta)}$. On $|\phi|\ge b$ the single-start cosine is at most $r/(2\sin(b/2))$. At a maximizer this is at most $\operatorname{sech}\theta$, with the same strictness, so (10) applies. The maximizer is unique. The derivative of the logarithm in (12) has the sign of
$$
              1-(1+\theta/\kappa)^2(e^{2J_\kappa(\theta)}-1).
$$
The second term increases from zero to infinity. For $\kappa=\infty$ read the factor in parentheses as one and $J_\infty=\log\cosh$.

**For strict time support the threshold is exactly one.** The optimum is $b=\pi/2$, $\cosh\theta=\sqrt2$. On this arc the test gives $q_b\le r/\sqrt2$. Equation (11) then gives the full bound $\sqrt x\le r$ almost everywhere for $r<1$. If $r=0$ the measure away from $\phi=0$ is already supported at $x=0$. In the Gaussian example of section 7 the multiplier is $2|\sin(\phi/2)|\cos(\phi/2)$ times the first-chaos zero-frequency cosine. The sine product has maximum one, so $r$ recovers the full cosine exactly there. The gapless example reaches $r=1$.

The measurement is on the **surviving vector**, including any component invisible to a single-step drop. The nonlocal section example in the appendix has frozen weight arbitrarily close to phase $\pi$ and hence $r=2$, despite its rapidly decaying drops. Deriving $r<d_\kappa$ for the actual Wilson source on the physical trajectory is open.

## Appendix. Why the trace and translations can leave frozen weight

This control tests a proposed implication from positive transfer, fixed-time trace bounds, locality of the reading, and regular time correlations. It gives a reversible chain of spatial sections with translation symmetry and an elementary bounded one-site reading. The corresponding time difference has strictly positive initial redraw loss on its full translation span. All its ordinary temporal correlations decay exponentially. Nevertheless a nonzero part survives every alternating depth in the ordered limits, even at temporal frequencies separated from zero. The squared-norm drops in those limits decay geometrically.

The model uses increasing blocks with nonlocal interactions inside and between spatial sections. It does not have the Wilson plaquette action, the complete Wilson sampling rules or a continuum stress tensor. It isolates why an additional dynamical estimate matters for the temporal frequency test in section 9.

### A1. A section and its transfer

Use physical period and spatial side $R=6m^{12}$ for integers $m\to\infty$ and a spatial unit lattice. Put $h=6$. The even bands have centres at multiples of $h$, the odd ones at their translates by $h/2$. Both have half-width one. The full section is observed in each band. At any fixed $R$, sample a continuous-time chain at mesh $a=1/k$, and use its positive transfer around the time circle.

Set $N=m^3$. A block state is $(u,z)$ with binary entries $u_i$, $1\le i\le N$, and $z_{ij}$ for $i<j$. Define multiplication, over the field of two elements, by
$$
      (u,z)(v,w)=\big(u+v,z+w+(u_i v_j)_{i<j}\big).
$$
Bilinearity gives associativity, the zero state is the identity and the inverse is $(u,z+(u_i u_j)_{i<j})$. In particular $a_i=(e_i,0)$ is an involution. Let $G$ denote this finite group. An ordered product of distinct $a_i$ records its selected set in $u$ and records in $z_{ij}$ whether the selected $i$ preceded the selected $j$. Thus the product determines the entire ordered list whenever there are no repeats. This encoding is used only for the following stochastic process.

In each block right-multiply at rate $m$ by a uniformly chosen $a_i$, and independently redraw the whole block uniformly at rate $\rho=1/m$. Transitions are reversible for uniform probability. The continuous-time transfer is positive as an operator because it is the exponential of a self-adjoint generator. The reset gives a strictly positive transition density at every positive time.

Use blocks of side $\ell=m^2$ in space, one copy of this chain per block, conditionally independent given a common spatial offset in $(\mathbb Z/\ell)^3$. Hold the offset fixed except at a global reset, also at rate $\rho$, which draws both the offset and all block states uniformly. A spatial translation acts by moving the offset and relabelling the blocks. All the above generators preserve the product of uniform probabilities with uniform offset and are self-adjoint there. Finally add independent rate-one uniform redraws of a sign $\sigma_x$ at every spatial site, independent of all block dynamics. The full transfer is again reversible, strictly positive, with spectrum in $(0,1]$ at every positive time. Its unit top eigenfunction is constant. A periodic path with density given by the cyclic product of transitions has the usual reflection positivity by splitting the two arcs at the reflection planes.

Write $B=(R/\ell)^3$ for the number of blocks. The dimension of a spatial section is $\ell^3 |G|^B 2^{R^3}$ in counting coordinates, and $\log |G|=(N+\binom{N}{2})\log2=O(m^6)$. Thus for every fixed positive $H$ one has
$$
                    \log\operatorname{Tr}T_H\le C R^3 .
$$
No constant depends on the time mesh.

In fact the complementary arc of any fixed physical observation window is asymptotically stationary. To see it let $s=R-O(1)$ and use kernels in the invariant probability. The transition density of a block after time $s$ lies in $[1-e^{-\rho s},1+|G|e^{-\rho s}]$ by the probability of a reset. Given no global reset the whole block-and-offset kernel is bounded above by
$$
             \ell^3(1+|G|e^{-\rho s})^B=\ell^3(1+o(1)).
$$
The global reset replaces this kernel by one except for weight $e^{-\rho s}$. The sign kernel has factors between $1-e^{-s}$ and $1+e^{-s}$. Hence the complete complementary kernel tends to one uniformly, since $\rho s$ grows like $6m^{11}$ while $\log|G|=O(m^6)$. Dividing the closed-path density by $\operatorname{Tr}T_R=1+o(1)$ shows that every fixed time window agrees in total variation with the stationary open chain up to $o(1)$. This comparison includes all the spatial data in that window.

### A2. A local reading

Choose for each position $j$ in a block a different subset $I_j$ of $\{1,\ldots,N\}$ of size $m^2$. There are far more such subsets than $\ell^3$ for large $m$. In the block containing $x$ with its corresponding position $j$, the displayed sign at $x$ is
$$
           W_x=(-1)^{\sum_{i\in I_j}u_i}.
$$
It may be included as a redundant coordinate at site $x$ of the section, together with the local sign $\sigma_x$. The reading is $Y_x=W_x+\epsilon\sigma_x$, with fixed $\epsilon>0$. It uses just these two displayed signs at one site and one time and has all moments uniformly bounded. The realization of the displayed signs through large spatial blocks is an important limitation of this example.

At stationarity distinct sites have zero cross covariance at all times. In a block with no reset this follows by orthogonality of distinct binary characters under translation by the initial $u$. Block or global resets kill the correlation. For a fixed $x$, a jump changes its sign with probability $1/m$. The stationary covariance of $W_x$ at time $t$ is therefore $e^{-(2+2\rho)|t|}$, including the two reset rates. In the ordered limits the covariance of $Y_x$ at lattice times $kh$ is
$$
                        e^{-2|k|h}+\epsilon^2 e^{-|k|h}.
$$
In particular all finite spacetime sums satisfy the upper variance estimate by a constant times the sum of coefficient squares. The constants are independent of the finite pattern in the ordered limits.

Also the projection conditioning on the odd bands leaves a strictly positive variance at each intervening even centre from the independent sign chain alone. Given the two closest fixed signs at times $\pm2$ about this centre, its two conditional probabilities are proportional to $(1+\sigma_-\sigma e^{-2})(1+\sigma\sigma_+e^{-2})$. The variance is bounded below by an absolute $c>0$. The free intervals at distinct centres and the sign chains at distinct sites are conditionally independent. Thus the loss form of $1-S$ on any finite sum of readings at even centres is at least $c\epsilon^2/2$ times the sum of coefficient squares, including sums with coefficients of total zero. This statement even holds on the finite periodic laws for distinct sites and centres.

### A3. How the opposite bands recover the first sign

Consider the two odd centres at times $-h/2,h/2$ around an even centre. In the stationary open process, the probability of a global reset or a reset of the relevant block in this interval is at most $2\rho h$. The number of jumps is Poisson with mean $mh$, and the probability of a repeated index is at most $(mh)^2/(2N)=O(1/m)$. In the absence of these exceptions the two endpoint states give the ordered list by taking their group quotient. Predict the sign at the central time by applying exactly the first half of this list, rounded down, to the starting sign. On incompatible data use any sign.

Given $k$ jumps the true number before the centre has the binomial law $(k,1/2)$ and is independent of the index list before excluding repeats. Its mean absolute discrepancy from the guessed count is at most $1+\sqrt k/2$. The probability that any marked index occurs in this discrepancy is at most $(1+\sqrt k/2)/m$ by the union bound on the original independent indices. Adding the previous exceptional probabilities and averaging gives total error probability $O(m^{-1/2})$. The periodic correction tends to zero by section 1. Because the displayed sign is bounded and conditional expectation is the optimal predictor,
$$
               \|(1-P)W_x(0)\|_2^2\longrightarrow0,\qquad
               QW_x(0)=W_x(0).
$$
The estimate uses only the two actual odd centres, at every admitted mesh.

In contrast, with $U$ the shift through $h$, the limiting squared norm of $(1-U^2)W_x(0)$ is $2(1-e^{-4h})>0$. This translated difference also becomes common, since $P,Q$ commute with $U$. Its discrepancy under another shift through $h$ stays positive. More precisely the limiting angular density in normalized circle measure is
$$
         |1-e^{2i\phi}|^2\,
         \frac{1-e^{-4h}}{1-2e^{-2h}\cos\phi+e^{-4h}} .
$$
It is positive on every open arc apart from isolated zeros. Every fixed alternating word changes this difference by $o(1)$ by telescoping contractions. It follows that its full angular density survives at alternating spectral value one after both physical limits.

### A4. A geometric drop need not reveal the surviving weight

The sign and block laws are independent. The projections preserve the two centred summands of the reading difference separately. The sign skeleton on the integer times is the zero-field nearest-neighbour Ising chain with one-step parameter $r=e^{-1}$. On the paths of thickness two and gap one the full sign cosine is at most
$$
                        c_\sigma=\frac{r(1+r^2)}{1+r^4}<1 .
$$
This follows from the [two-face computation](https://github.com/arivero/ym-gap/blob/02093a14b2254194aa211bf28240a95a7f810639/notes/bridge-angle.md#4-two-exact-controls-and-a-genuinely-nonlinear-one) with $w=d=1$, followed by tensorization over the independent sites. The extra mesh times inside retained bands drop out by conditioning on the faces.

Consequently after the ordered limits, each alternating squared-norm drop at depth $n$ on $(1-U^2)Y_x$ is bounded by $C\epsilon^2 c_\sigma^{2n}$. The first summand has zero limiting drop at every fixed depth. Its frozen mass remains positive. This example separates a geometric estimate on the drops from a geometric estimate on the surviving vectors in a measured frequency arc. At each fixed $R$ there is no such frozen sign in the mesh limit since the finite-state face law at this physical spacing is strictly positive.

Unreviewed by people.
